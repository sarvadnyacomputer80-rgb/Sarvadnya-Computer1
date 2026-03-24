# Sarvadnya Computer WhatsApp Bot

A production-ready WhatsApp AI customer support bot for "Sarvadnya Computer" - Maharashtra's trusted computer retail chain.

## Features
- AI-powered responses using Gemini 1.5 Flash (5 keys round-robin)
- DeepSeek fallback if all Gemini limits are reached
- Real-time fetching of products from Google Sheets
- Hardcoded handling of branches, services, finance, policies, and business info
- Multi-language intent detection and support (English, Hindi, Hinglish, Marathi)
- 5s SLA target

## Tech Stack
- Python 3.11+
- Flask & Gunicorn
- Meta WhatsApp Cloud API
- Google Generative AI (Gemini) & OpenAI (DeepSeek)
- Google Sheets API via `gspread`

## Setup

1. **Clone Repo**
   ```bash
   git clone <repo-url>
   cd sarvadnya-whatsapp-bot
   ```

2. **Virtual Environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # on Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables**
   ```bash
   cp .env.example .env
   # Open .env and fill in all the keys
   ```

5. **Run Locally**
   ```bash
   python app.py
   ```

6. **Test Health Endpoint**
   ```bash
   curl http://localhost:5000/health
   ```

## Google Sheets Setup
- Create a spreadsheet with a "Products" tab.
- Set up column headers exactly as expected.
- Share the spreadsheet with the service account email.

## API Keys
- Gemini: Create 5 keys from https://aistudio.google.com/app/apikey.
- DeepSeek: Create a key from https://platform.deepseek.com.
- Meta / WhatsApp Cloud API: Follow Meta's official docs to generate tokens.

## Deployment to Render
- Create Web Service.
- Connect repo.
- Configure Environment variables.
- Set webhook URL in Meta portal: `https://your-bot.onrender.com/webhook`
