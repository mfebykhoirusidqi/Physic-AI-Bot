# 🗂️ ARSIP: Setup NewtonBot di Hugging Face Spaces (Versi Lama)

> **Status:** ❌ TIDAK LAGI DIGUNAKAN  
> Dokumentasi ini disimpan sebagai referensi. Bot telah dipindahkan ke cPanel dengan mode polling.

---

## 📋 Dokumentasi Versi Lama

Konfigurasi ini menggunakan **webhook mode** untuk Hugging Face Spaces. Tidak lagi direkomendasikan karena:
- ❌ Perlu Flask server tambahan
- ❌ DNS resolution issues di HF Spaces
- ❌ Port 7860 harus terbuka
- ✅ Diganti dengan polling mode yang lebih stabil

---

## 🔴 Kode Lama (JANGAN DIGUNAKAN)

### Bagian yang Dihapus dari app.py (HF Webhook)

```python
import threading
from flask import Flask

# ================= SERVER UNTUK HUGGING FACE (WEBHOOK MODE) =================
app = Flask(__name__)
WEBHOOK_PATH = f"/webhook/{TELEGRAM_TOKEN}"

@app.route('/')
def home():
    return "🚀 NewtonBot sedang berjalan dan siap melayani pertanyaan Fisika!"

@app.route(WEBHOOK_PATH, methods=['POST'])
def webhook():
    """Endpoint untuk menerima update dari Telegram via webhook"""
    from flask import request
    try:
        json_data = request.get_json()
        update = telebot.types.Update.de_json(json_data)
        bot.process_new_updates([update])
    except Exception as e:
        print(f"❌ Webhook error: {e}")
    return "OK"

def run_web():
    # Hugging Face Spaces mengharuskan aplikasi berjalan di port 7860
    app.run(host="0.0.0.0", port=7860)
```

### Main Section Lama (HF)

```python
# ================= JALANKAN BOT & WEB SERVER (WEBHOOK MODE) =================
if __name__ == "__main__":
    HUGGING_FACE_SPACE_URL = os.environ.get("HUGGING_FACE_SPACE_URL", "")
    
    # Jika di Hugging Face, set webhook
    if HUGGING_FACE_SPACE_URL:
        try:
            print("🔗 Mengatur webhook untuk Telegram...")
            webhook_url = f"{HUGGING_FACE_SPACE_URL}{WEBHOOK_PATH}"
            
            bot.remove_webhook()
            time.sleep(1)
            
            bot.set_webhook(url=webhook_url, drop_pending_updates=True)
            print(f"✅ Webhook berhasil diatur: {webhook_url}")
        except Exception as e:
            print(f"⚠️ Error setting webhook: {e}")
    
    run_web()
```

### requirements.txt Lama (dengan Flask)

```
pyTelegramBotAPI
google-genai
Pillow
requests
flask
```

### Dockerfile Lama (masih kompatibel)

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "app.py"]
```

---

## 📚 Referensi Hugging Face

- [Telegram Webhook Docs](https://core.telegram.org/bots/api#setwebhook)
- [Hugging Face Spaces](https://huggingface.co/docs/hub/spaces)
- [pyTelegramBotAPI Webhook](https://github.com/eternnoir/pyTelegramBotAPI)

---

## ✅ Migrasi ke cPanel

Untuk setup terbaru, lihat: **CPANEL_SETUP.md**
