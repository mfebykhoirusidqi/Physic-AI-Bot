# 🚀 Panduan Setup NewtonBot di cPanel

**Status:** ✅ ACTIVE  
**Mode:** Polling (cocok untuk cPanel)  
**Kebutuhan:** SSH access ke server cPanel

---

## 📋 Prasyarat

- ✅ Hosting dengan cPanel (support Python 3.8+)
- ✅ SSH access ke server
- ✅ Telegram Bot Token (`/getme` di BotFather)
- ✅ Google Gemini API Key
- ✅ Python 3.8 atau lebih baru

---

## 🔧 Langkah-Langkah Setup

### 1. **Buat Direktori Bot di cPanel**

```bash
# Login via SSH ke server Anda
ssh username@your-domain.com

# Buat folder untuk bot
mkdir -p ~/public_html/newtonbot
cd ~/public_html/newtonbot

# Atau buat di home directory (lebih aman)
mkdir -p ~/newtonbot
cd ~/newtonbot
```

### 2. **Upload File Proyek**

**Opsi A: Via FTP/cPanel File Manager**
- Buka cPanel → File Manager
- Navigate ke `public_html/newtonbot` atau home directory
- Upload file:
  - `app.py`
  - `requirements.txt`
  - File lainnya (kecuali Dockerfile, tidak perlu)

**Opsi B: Via SCP/Git (SSH)**

```bash
# Dari komputer lokal (Windows PowerShell atau Terminal)
# Copy semua file ke server cPanel
scp -r "D:\Newton Bot\*" username@your-domain.com:~/newtonbot/

# Atau clone dari Git repository
cd ~/newtonbot
git clone https://your-repo.git .
```

### 3. **Setup Python Virtual Environment**

```bash
# Navigate ke direktori bot
cd ~/newtonbot

# Buat virtual environment
python3 -m venv venv

# Aktifkan virtual environment
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt
```

### 4. **Buat File Konfigurasi (.env)**

```bash
# Buat file .env di direktori bot
touch .env

# Edit dengan nano atau vim
nano .env
```

**Isi file .env:**

```
TELEGRAM_TOKEN=8282709556:xxxxxxxxxxxxxxxxxxxxxxxxxxxx
GEMINI_API_KEY=AIzaSyxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

**Catatan:**
- Ganti dengan token dan key Anda yang sebenarnya
- Jangan commit `.env` ke repository
- File ini bisa dibaca oleh app.py

### 5. **Test Bot Lokal**

```bash
# Pastikan venv masih aktif
source venv/bin/activate

# Jalankan bot untuk test
python app.py
```

**Output yang diharapkan:**
```
============================================================
🚀 Menjalankan NewtonBot dengan Gemini 2.5 Flash...
📡 Mode: POLLING (cocok untuk cPanel)
🤖 Model AI: gemini-2.5-flash
============================================================

✅ NewtonBot Siap! Mendengarkan pesan dari Telegram...
💡 Tekan Ctrl+C untuk menghentikan bot

```

Jika berhasil, bot siap! (Tekan Ctrl+C untuk stop)

---

## ⚙️ Menjalankan Bot sebagai Daemon/Background Process

### Opsi 1: Menggunakan `nohup` (Sederhana)

```bash
cd ~/newtonbot
nohup venv/bin/python app.py > bot.log 2>&1 &

# Lihat proses yang berjalan
ps aux | grep app.py

# Lihat log
tail -f bot.log

# Stop bot
pkill -f "python app.py"
```

### Opsi 2: Menggunakan systemd Service (Profesional) ⭐ RECOMMENDED

**1. Buat service file:**

```bash
sudo nano /etc/systemd/system/newtonbot.service
```

**Isi file:**

```ini
[Unit]
Description=NewtonBot Telegram Bot
After=network.target

[Service]
Type=simple
User=cpuser
WorkingDirectory=/home/cpuser/newtonbot
Environment="PATH=/home/cpuser/newtonbot/venv/bin"
ExecStart=/home/cpuser/newtonbot/venv/bin/python /home/cpuser/newtonbot/app.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

**Ganti:**
- `cpuser` dengan username cPanel Anda
- `/home/cpuser/newtonbot` dengan path absolut ke direktori bot

**2. Enable dan start service:**

```bash
# Reload systemd
sudo systemctl daemon-reload

# Enable service (autostart saat server reboot)
sudo systemctl enable newtonbot

# Start service
sudo systemctl start newtonbot

# Cek status
sudo systemctl status newtonbot

# Lihat log
sudo journalctl -u newtonbot -f
```

**Perintah Berguna:**

```bash
# Stop bot
sudo systemctl stop newtonbot

# Restart bot
sudo systemctl restart newtonbot

# Disable autostart
sudo systemctl disable newtonbot
```

### Opsi 3: Menggunakan `screen` (Terminal Session)

```bash
# Create new screen session
screen -S newtonbot

# Run bot
cd ~/newtonbot
source venv/bin/activate
python app.py

# Detach (Ctrl+A, then D)

# List sessions
screen -ls

# Reattach
screen -r newtonbot

# Kill session
screen -S newtonbot -X quit
```

---

## 🔍 Monitor & Troubleshooting

### Cek Apakah Bot Berjalan

```bash
# Check process
ps aux | grep "[p]ython app.py"

# Check port usage (jika ada yang listen)
netstat -tulpn | grep python

# Test Telegram API connectivity
curl https://api.telegram.org/bot[YOUR_TOKEN]/getMe
```

### Lihat Log

```bash
# Jika menggunakan nohup
tail -f bot.log

# Jika menggunakan systemd
sudo journalctl -u newtonbot -f --lines=50

# Lihat last 100 lines
sudo journalctl -u newtonbot -n 100
```

### Error: "ModuleNotFoundError: No module named 'telebot'"

**Solusi:**
```bash
# Pastikan virtual environment aktif
source venv/bin/activate

# Install dependencies lagi
pip install -r requirements.txt

# Restart bot
sudo systemctl restart newtonbot
```

### Error: "Token Telegram atau API Key Gemini tidak ditemukan"

**Solusi:**
1. Pastikan `.env` file ada dan ter-setup
2. Baca ulang file: `source .env` (optional, tapi helpful untuk debug)
3. Atau set sebagai environment variable:
   ```bash
   export TELEGRAM_TOKEN="your_token"
   export GEMINI_API_KEY="your_key"
   python app.py
   ```

### Bot Tidak Merespons Pesan

```bash
# Check if bot is still running
ps aux | grep "[p]ython app.py"

# Check recent logs
tail -50 bot.log

# Verify token is still valid (test di BotFather)
# Restart bot
sudo systemctl restart newtonbot
```

---

## 📊 Monitoring & Maintenance

### Script Monitoring (Optional)

Buat script `check_bot.sh`:

```bash
#!/bin/bash

# File untuk tracking
STATUS_FILE="/home/cpuser/newtonbot/bot_status.txt"

# Check if process is running
if pgrep -f "[p]ython app.py" > /dev/null; then
    echo "✅ Bot is running - $(date)" >> $STATUS_FILE
else
    echo "❌ Bot is NOT running - $(date)" >> $STATUS_FILE
    
    # Auto-restart jika tidak jalan
    cd /home/cpuser/newtonbot
    source venv/bin/activate
    nohup python app.py > bot.log 2>&1 &
    
    echo "🔄 Bot restarted - $(date)" >> $STATUS_FILE
fi
```

Jalankan setiap 5 menit via cron:

```bash
# Edit crontab
crontab -e

# Tambahkan:
*/5 * * * * /home/cpuser/newtonbot/check_bot.sh
```

---

## 🆘 Bantuan & Support

### Cek Konfigurasi

```bash
# Verifikasi Python version
python --version

# Cek installed packages
pip list

# Verify token (ganti dengan token Anda)
curl -s https://api.telegram.org/bot[TOKEN]/getMe | jq .
```

### Logs Penting

- Systemd logs: `journalctl -u newtonbot -f`
- Application logs: `tail -f bot.log`
- cPanel error logs: `/home/cpuser/public_html/error_log`

### Resources

- [pyTelegramBotAPI Docs](https://github.com/eternnoir/pyTelegramBotAPI)
- [Google Gemini API](https://ai.google.dev/)
- [cPanel Documentation](https://documentation.cpanel.net/)
- [Systemd Service Unit Files](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html)

---

## 📝 Quick Checklist

- ✓ Python 3.8+ terinstall
- ✓ Direktori bot dibuat
- ✓ Virtual environment aktif
- ✓ Dependencies ter-install
- ✓ `.env` file dikonfigurasi dengan token
- ✓ Bot di-test lokal (berhasil)
- ✓ Bot berjalan sebagai background process/service
- ✓ Logs dikonfigurasi
- ✓ Monitoring setup (optional)

---

## 📚 Migrasi dari Hugging Face

Jika ingin mengetahui konfigurasi lama (HF), lihat:  
→ [HUGGING_FACE_SETUP_ARCHIVED.md](HUGGING_FACE_SETUP_ARCHIVED.md)

---

**Last Updated:** March 22, 2026  
**Bot Version:** NewtonBot v2.0 (cPanel Edition)
