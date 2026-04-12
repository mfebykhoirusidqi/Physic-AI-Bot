<<<<<<< HEAD
<div align="center">

# ⚛️ NewtonBot — Physics AI Assistant

**A Multimodal Telegram Bot powered by Google Gemini 2.5 Flash**

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Gemini](https://img.shields.io/badge/Google%20Gemini-2.5%20Flash-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://ai.google.dev/)
[![Telegram](https://img.shields.io/badge/Telegram%20Bot-API-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)](https://core.telegram.org/bots)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://docker.com)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

> 🤖 An intelligent physics tutor bot that understands text questions **and** analyzes physics diagrams/problems from images using state-of-the-art multimodal LLM.

</div>

---

## 🚀 Overview

**NewtonBot** is a production-ready AI chatbot built on the Telegram platform, integrating Google's Gemini 2.5 Flash model to deliver real-time physics explanations, formula breakdowns, and visual diagram analysis. It supports context-aware multi-turn conversations and multimodal inputs (text + image).

This project demonstrates key competencies in:
- **LLM Integration** — Google Gemini API with structured prompt engineering
- **Multimodal AI** — Vision + text understanding via inline_data
- **Stateful Conversation** — In-memory chat history with context windowing
- **Production Architecture** — Retry logic, exponential backoff, and daemon process management
- **Containerization** — Docker-ready with environment-based config

---

## 🧠 Architecture

```
User (Telegram)
       │
       ▼
┌──────────────────┐
│  Telegram Bot    │  ← pyTelegramBotAPI (polling mode)
│  (app.py)        │
└────────┬─────────┘
         │ text / photo
         ▼
┌──────────────────────────────────────┐
│         LLM Orchestration Layer      │
│                                      │
│  ┌─────────────────┐                 │
│  │  Chat History   │ ← context mgmt  │
│  │  (per user_id)  │   (max 20 msgs) │
│  └─────────────────┘                 │
│                                      │
│  ┌─────────────────────────────────┐ │
│  │  Google Gemini 2.5 Flash API    │ │
│  │  - Text generation              │ │
│  │  - Vision / image analysis      │ │
│  └─────────────────────────────────┘ │
└──────────────────────────────────────┘
         │
         ▼
   Structured Response
   (chunked at 4096 chars)
```

---

## ✨ Features

| Feature | Description |
|---|---|
| 💬 **Multi-turn Chat** | Persistent per-user conversation context with sliding window |
| 🖼️ **Image Analysis** | Send a physics diagram or problem photo for instant analysis |
| 🔁 **Auto Retry** | Exponential backoff (up to 5 retries) for resilient uptime |
| 📦 **Long Message Support** | Auto-splits responses exceeding Telegram's 4096-char limit |
| 🧹 **Memory Management** | Keeps last 20 messages per user to stay within context limits |
| 🐳 **Docker Ready** | Containerized for easy server deployment |
| ⚙️ **12-Factor Config** | All secrets managed via environment variables |

---

## 🛠️ Tech Stack

```yaml
Language:     Python 3.11
LLM:          Google Gemini 2.5 Flash (google-genai SDK)
Bot Framework: pyTelegramBotAPI
Image Processing: Pillow (PIL)
Config:       python-dotenv
Deployment:   Docker / cPanel (polling mode)
```

---

## ⚡ Quick Start

### Prerequisites

- Python 3.9+
- A Telegram Bot Token → get from [@BotFather](https://t.me/BotFather)
- A Google Gemini API Key → get from [Google AI Studio](https://aistudio.google.com/app/apikey)

### 1. Clone the repository

```bash
git clone https://github.com/mfebykhoirusidqi/Physic-AI-Bot.git
cd Physic-AI-Bot
```

### 2. Set up virtual environment

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux / macOS
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
# Copy the template
cp .env.example .env

# Edit .env with your actual credentials
nano .env
```

```env
TELEGRAM_TOKEN=your_telegram_bot_token
GEMINI_API_KEY=your_gemini_api_key
```

### 5. Run the bot

```bash
python app.py
```

Expected output:
```
============================================================
🚀 Menjalankan NewtonBot dengan Gemini 2.5 Flash...
📡 Mode: POLLING (cocok untuk cPanel)
🤖 Model AI: gemini-2.5-flash
============================================================
✅ NewtonBot Siap! Mendengarkan pesan dari Telegram...
```

---

## 🐳 Docker Deployment

```bash
# Build the image
docker build -t newtonbot .

# Run with environment variables
docker run -d \
  --name newtonbot \
  --env-file .env \
  --restart unless-stopped \
  newtonbot
```

---

## 🖥️ cPanel / VPS Deployment

For detailed cPanel setup with systemd service, monitoring scripts, and cron-based health checks, see:

📄 **[CPANEL_SETUP.md](CPANEL_SETUP.md)**

---

## 🔐 Security

This project follows security best practices for LLM-integrated applications:

- ✅ **No hardcoded secrets** — all credentials loaded from environment variables
- ✅ **`.env` excluded from version control** via `.gitignore`
- ✅ **`.env.example` provided** as a safe template for contributors
- ✅ **Graceful startup check** — bot exits immediately if credentials are missing

> ⚠️ Never commit your `.env` file. Rotate your API keys if they are ever accidentally exposed.

---

## 📡 Bot Commands

| Command | Description |
|---|---|
| `/start` | Show welcome message and usage guide |
| `/hello` | Alternative greeting command |
| `[any text]` | Ask a physics question in conversational style |
| `[photo]` | Send a physics diagram or written problem for analysis |

---

## 🧩 Prompt Engineering

The bot uses a structured system instruction injected at the start of every conversation:

```python
SYSTEM_INSTRUCTION = """
Kamu adalah NewtonBot, asisten AI ahli Fisika.
- Jawaban terstruktur menggunakan Heading & List
- Rumus ditulis dengan Unicode superscript/subscript (v², m³)
- Analisis gambar step-by-step
"""
```

Context management follows a **sliding window** approach — always preserving the system instruction (first 2 messages) and keeping the last 18 user-model exchanges.

---

## 📁 Project Structure

```
Physic-AI-Bot/
├── app.py                      # Main bot application
├── diagnostic.py               # Connectivity & config diagnostic tool
├── requirements.txt            # Python dependencies
├── Dockerfile                  # Container configuration
├── .env.example                # Environment variable template (safe to commit)
├── .gitignore                  # Excludes secrets & venv from git
├── CPANEL_SETUP.md             # Deployment guide for cPanel/VPS
├── HUGGING_FACE_SETUP.md       # Hugging Face Spaces setup guide
└── HUGGING_FACE_SETUP_ARCHIVED.md  # Archived HF configuration
```

---

## 🗺️ Roadmap

- [ ] Webhook mode support (for faster response on dedicated servers)
- [ ] Redis-backed persistent conversation history
- [ ] Rate limiting per user
- [ ] Inline LaTeX rendering for math formulas
- [ ] Admin dashboard for usage analytics

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Commit your changes
4. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

---

<div align="center">

**Built with ❤️ using Google Gemini & pyTelegramBotAPI**

*Empowering students with AI-driven physics education*

</div>
=======
=
>>>>>>> 15978cd773a53fdd6786377ab910e916e6531499
