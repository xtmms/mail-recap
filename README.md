# 📧 AI Mail Recap Agent

Questo è un agente in Python che si connette alla tua casella di posta Gmail, legge le ultime email non lette, e utilizza l'intelligenza artificiale di **Google Gemini** per generare un recap intelligente. Il risultato è un file Markdown, ottimizzato e pronto per essere incollato o importato in **Notion**, contenente le sintesi principali e una To-Do List delle azioni richieste.

## 🚀 Requisiti

- Python 3.9 o superiore
- Un account Google (Gmail)
- Una chiave API gratuita di Google Gemini

## 🛠️ Installazione

1. Clona questo repository o scarica i file.
2. Apri un terminale nella cartella del progetto e crea un ambiente virtuale (consigliato):
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # (Su Windows: venv\Scripts\activate)
   ```
3. Installa le dipendenze necessarie:
   ```bash
   pip install -r requirements.txt
   ```

## ⚙️ Configurazione (Il file `.env`)

Copia il file di esempio `.env.example` e rinominalo in `.env`:
```bash
cp .env.example .env
```

Il file `.env` dovrà contenere:
```env
EMAIL_ADDRESS=tua_email@gmail.com
EMAIL_PASSWORD=tua_password_per_le_app
GEMINI_API_KEY=tua_chiave_api_gemini
```

### 1. Come configurare l'account Gmail
Google non permette l'accesso ad app esterne con la tua password standard a meno che tu non utilizzi OAuth2 o generi una password specifica per le app.

**Attiva l'accesso IMAP:**
1. Apri Gmail dal browser.
2. Vai su **Impostazioni (⚙️) > Visualizza tutte le impostazioni > Inoltro e POP/IMAP**.
3. Nella sezione "Accesso IMAP", seleziona **"Attiva IMAP"** e salva le modifiche.

**Genera una "Password per le App":**
1. Vai su [myaccount.google.com/security](https://myaccount.google.com/security).
2. Assicurati di avere attivata la **"Verifica in due passaggi"**.
3. Cerca **"Password dell'app"** nella barra di ricerca.
4. Crea una nuova password nominandola (es. "Python Bot") e clicca su "Crea".
5. Google ti rilascerà una password segreta di 16 lettere (es: `abcd efgh ijkl mnop`).
6. **Incolla questa password di 16 lettere nel file `.env` alla voce `EMAIL_PASSWORD`.**

### 2. Come ottenere l'API di Gemini
1. Vai su [Google AI Studio](https://aistudio.google.com/).
2. Accedi con il tuo account Google.
3. Clicca su **"Get API key"** nel menu di sinistra e genera una nuova chiave.
4. **Incolla la chiave nel file `.env` alla voce `GEMINI_API_KEY`.**

## ▶️ Utilizzo

Dopo aver configurato l'ambiente e il file `.env`, puoi eseguire l'agente digitando a terminale:

```bash
python agent.py
```

L'agente cercherà le ultime email non lette e le elaborerà. Al termine, troverai un nuovo file Markdown all'interno della cartella `recaps/` con il tuo resoconto giornaliero!

---
*Progetto creato come prova per l'automazione delle comunicazioni personali tramite AI.*
