import os
import datetime
from dotenv import load_dotenv
from imap_tools import MailBox, AND
from google import genai

# Carica le variabili d'ambiente
load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Configura Gemini
client = genai.Client(api_key=GEMINI_API_KEY)

def get_unread_emails(limit=10):
    """Si connette a Gmail via IMAP e scarica le email non lette."""
    print(f"Connessione a Gmail per {EMAIL_ADDRESS}...")
    emails_data = []
    
    # Server IMAP per Gmail
    try:
        with MailBox('imap.gmail.com').login(EMAIL_ADDRESS, EMAIL_PASSWORD) as mailbox:
            # Cerca le email NON lette (UNSEEN). Puoi rimuovere seen=False se vuoi analizzare tutte le email.
            for msg in mailbox.fetch(AND(seen=False), limit=limit, reverse=True):
                emails_data.append({
                    "Mittente": msg.from_,
                    "Oggetto": msg.subject,
                    "Data": msg.date.strftime("%Y-%m-%d %H:%M:%S"),
                    # Prendiamo il testo plain dell'email, se non c'è prendiamo l'HTML ripulito
                    "Testo": msg.text or msg.html
                })
                # Segniamo l'email come letta (rimuovi questa riga se vuoi solo fare dei test senza segnarle lette)
                # mailbox.flag(msg.uid, imap_tools.MailMessageFlags.SEEN, True)
                
    except Exception as e:
        print(f"Errore di connessione a Gmail: {e}")
    
    return emails_data

def generate_recap_and_todo(emails_data):
    """Passa le email a Gemini e genera un recap in formato Markdown."""
    if not emails_data:
        return None

    print(f"Trovate {len(emails_data)} nuove email. Generazione recap con Gemini...")

    # Costruiamo il prompt per Gemini
    prompt = f"""
Sei un assistente virtuale altamente efficiente. Qui sotto troverai una lista di {len(emails_data)} recenti email non lette.
Il tuo compito è leggerle tutte e generare un report per l'utente strutturato in Markdown (ottimizzato per Notion).

Segui questa struttura per il report:
# 📧 Recap Quotidiano Email
**Data:** {datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## 📝 Sintesi Veloce
Scrivi 2 o 3 frasi riassuntive sullo stato della posta elettronica, menzionando le comunicazioni più urgenti o importanti.

## ✅ To-Do List (Azioni Richieste)
Basandoti *esclusivamente* sulle email che richiedono un'azione (rispondere a qualcuno, compilare un form, scadenze, approvazioni, meeting da confermare), crea una lista formattata come checkbox di Notion:
- [ ] Azione da compiere (Menziona chi l'ha chiesta e la scadenza se presente)

## 📌 Email Importanti (Dettagli)
Fai un elenco puntato delle email più rilevanti, specificando:
* **Oggetto:**
* **Mittente:**
* **Riassunto in 1 riga:**

Se non ci sono task o email importanti, modula la tua risposta di conseguenza senza inventare nulla.

---
Ecco i dati delle email:

"""
    for index, email in enumerate(emails_data, start=1):
        prompt += f"--- EMAIL {index} ---\n"
        prompt += f"Mittente: {email['Mittente']}\n"
        prompt += f"Oggetto: {email['Oggetto']}\n"
        prompt += f"Data: {email['Data']}\n"
        prompt += f"Testo:\n{email['Testo'][:1000]}...\n\n" # Limito a 1000 caratteri per non superare il limite di token

    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt
        )
        return response.text
    except Exception as e:
        print(f"Errore durante la generazione tramite Gemini: {e}")
        return None

def save_to_markdown(content):
    """Salva il testo generato in un file Markdown per Notion."""
    if not content:
        print("Nessun contenuto da salvare.")
        return

    # Crea la cartella dei recap se non esiste
    os.makedirs("recaps", exist_ok=True)
    
    filename = f"recaps/Recap_{datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.md"
    
    with open(filename, "w", encoding="utf-8") as file:
        file.write(content)
    
    print(f"\n✅ Successo! Il file di recap è stato salvato in: {filename}")
    print("Puoi copiare il contenuto di questo file o importare il file direttamente in Notion.")

def main():
    if not EMAIL_ADDRESS or not EMAIL_PASSWORD or not GEMINI_API_KEY:
        print("❌ ERRORE: Variabili d'ambiente mancanti. Controlla il file .env")
        return

    # 1. Recupera le email
    emails = get_unread_emails(limit=5) # Scarica le ultime 5 email non lette come test
    
    if not emails:
        print("Nessuna nuova email da leggere.")
        return
        
    # 2. Genera il recap con Gemini
    recap = generate_recap_and_todo(emails)
    
    # 3. Salva sul file Markdown compatibile con Notion
    save_to_markdown(recap)

if __name__ == "__main__":
    main()
