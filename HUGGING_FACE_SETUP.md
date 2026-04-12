# ⚠️ PERHATIAN: Setup Sudah Dipindahkan ke cPanel!

**Update Status:** ✅ **Bot telah dipindahkan dari Hugging Face ke cPanel**

---

## 🎯 Setup Terbaru

Bot Newton kini menggunakan **polling mode** yang lebih stabil untuk cPanel hosting. 

### 📍 Dokumentasi Baru:
- **Setup untuk cPanel** → [CPANEL_SETUP.md](CPANEL_SETUP.md) ⭐ **MULAI DARI SINI**
- **Arsip kode Hugging Face** → [HUGGING_FACE_SETUP_ARCHIVED.md](HUGGING_FACE_SETUP_ARCHIVED.md)

---

## ❌ Apa yang Berubah?

### Dari Hugging Face (Webhook)
```
❌ Flask server + webhook
❌ Port 7860
❌ DNS resolution issues
❌ Environment variable khusus HF
```

### Ke cPanel (Polling)
```
✅ Lightweight polling mode
✅ Tidak perlu web server
✅ Lebih stabil
✅ Mudah di-monitor
✅ Support nohup/systemd
```

---

## 🚀 Quick Start untuk cPanel

**Baca dokumentasi lengkap di:** [CPANEL_SETUP.md](CPANEL_SETUP.md)

**Ringkas:**
1. Upload file ke server cPanel
2. Setup virtual environment
3. Set environment variables di `.env`
4. Test lokal: `python app.py`
5. Run as daemon: `nohup python app.py &` atau systemd service

---

## 📦 Perubahan pada File

### app.py
- ❌ Dihapus: Flask import & server
- ❌ Dihapus: Webhook route
- ✅ Ditambah: `bot.infinity_polling()` untuk mode polling

### requirements.txt
- ❌ Dihapus: `flask`
- ✅ Tetap: `pyTelegramBotAPI`, `google-genai`, `Pillow`, `requests`

### Dockerfile
- ✅ Tetap kompatibel (jika masih ingin docker, bisa di future)

---

## 🔗 Referensi Cepat

**Untuk Setup Baru:** [CPANEL_SETUP.md](CPANEL_SETUP.md)  
**Untuk Referensi HF Lama:** [HUGGING_FACE_SETUP_ARCHIVED.md](HUGGING_FACE_SETUP_ARCHIVED.md)  
**Kode Bot:** [app.py](app.py)  
**Dependencies:** [requirements.txt](requirements.txt)

---

**Diperbaharui:** March 22, 2026  
**Status:** Migration Complete ✅

