import telebot
import google.genai as genai
from PIL import Image
import requests
from io import BytesIO
import time
import sys
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# ================= DATA RAHASIA (MENGGUNAKAN ENVIRONMENT VARIABLES) =================
# Untuk cPanel: Set di WHM/cPanel atau di .env file
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")

if not TELEGRAM_TOKEN or not GEMINI_API_KEY:
    print("ERROR: Token Telegram atau API Key Gemini tidak ditemukan di Environment Variables!")
    print("Setup environment variables di cPanel atau file konfigurasi terlebih dahulu!")
    sys.exit()

# ================= SETUP AI (Gemini 2.5 Flash) =================
MODEL_NAME = "gemini-2.5-flash"

SYSTEM_INSTRUCTION = r"""
Kamu adalah NewtonBot, asisten AI ahli Fisika. Gaya bicaramu rapi, santai, dan cerdas.

Tugasmu:
1. Menjawab pertanyaan atau menganalisis soal/diagram FISIKA.
2. Jawaban harus **terstruktur menggunakan Heading** dan **List** yang jelas.
3. Untuk RUMUS MATEMATIKA: **Tulis di baris terpisah** dan gunakan **Unicode** untuk Superscript/Subscript (contoh: ² atau ₃). **HINDARI** simbol bintang (*), tilde (~), kurung, atau backslash (\) yang tidak perlu dalam rumus.
   - Contoh penulisan:
     Hukum Ohm: V = I * R
     Energi Kinetik: Ek = 1/2 * m * v²

4. Jika menganalisis gambar, jelaskan langkah-langkah penyelesaiannya secara berurutan.
"""

# Setup Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)

# ================= SETUP BOT TELEGRAM =================
bot = telebot.TeleBot(TELEGRAM_TOKEN)
chat_sessions = {}

def send_long_message(chat_id, text, bot, parse_mode=None):
    max_length = 4096
    while len(text) > 0:
        chunk = text[:max_length]
        bot.send_message(chat_id, chunk, parse_mode=parse_mode)
        text = text[max_length:]

@bot.message_handler(commands=['start', 'hello'])
def send_welcome(message):
    welcome_text = (
        "⚛️ **Halo! Saya NewtonBot Bertenaga AI.**\n\n"
        "Saya siap membantumu belajar Fisika.\n"
        "1. **Kirim Teks:** Tanyakan konsep atau rumus.\n"
        "2. **Kirim Foto:** Foto soal atau diagram Fisika, saya akan menganalisisnya!\n\n"
        "Silakan mulai tanya!.. BTW jangan lupa belajar ya...."
    )
    bot.reply_to(message, welcome_text, parse_mode="Markdown")

@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    user_id = message.chat.id
    user_name = message.from_user.first_name or "User"
    print(f"\n📷 Foto dari {user_name} (ID: {user_id})")
    bot.send_chat_action(user_id, 'typing')
    bot.reply_to(message, "⏳ Gambar diterima! Saya sedang menganalisis soal Fisika ini...")

    try:
        file_info = bot.get_file(message.photo[-1].file_id)
        downloaded_file = bot.download_file(file_info.file_path)
        img = Image.open(BytesIO(downloaded_file))
        print(f"   ✅ Foto berhasil diunduh, ukuran piksel: {img.size}")

        prompt = f"{SYSTEM_INSTRUCTION}\n\nGambar ini adalah soal atau diagram Fisika. Tolong analisis, jelaskan konsep, dan berikan langkah-langkah penyelesaiannya dengan rapi dan terstruktur."
        print(f"   🤖 Mengirim ke Gemini API dengan analisis gambar...")
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=[
                {
                    "role": "user",
                    "parts": [
                        {"text": prompt},
                        {"inline_data": {"mime_type": "image/jpeg", "data": img}}
                    ]
                }
            ]
        )
        print(f"   ✅ Response diterima dari Gemini")
        send_long_message(user_id, response.text, bot, parse_mode=None)
        print(f"   ✅ Response ke foto terkirim!")

    except Exception as e:
        print(f"   ❌ Error terjadi pada pemrosesan foto: {type(e).__name__}: {e}")
        bot.reply_to(message, "Maaf, saya gagal memproses gambar ini. Coba kirim foto yang lebih jelas atau stabil.")

@bot.message_handler(func=lambda msg: True)
def handle_message(message):
    user_id = message.chat.id
    user_name = message.from_user.first_name or "User"
    message_text = message.text[:100] if message.text else "[no text]"
    
    print(f"\n📨 Chat dari {user_name} (ID: {user_id}): {message_text}...")
    
    try:
        bot.send_chat_action(user_id, 'typing')
        print(f"   ⏱️ Mengirim typing action...")
        
        if user_id not in chat_sessions:
            # Initialize dengan system instruction
            print(f"   📝 Membuat session baru untuk user")
            chat_sessions[user_id] = [
                {
                    "role": "user",
                    "parts": [{"text": SYSTEM_INSTRUCTION}]
                },
                {
                    "role": "model",
                    "parts": [{"text": "Oke, saya siap membantu Anda dengan pertanyaan Fisika!"}]
                }
            ]
        
        # Add user message to history
        chat_sessions[user_id].append({
            "role": "user",
            "parts": [{"text": message.text}]
        })
        
        # Keep only last 20 messages for context (termasuk system instruction)
        if len(chat_sessions[user_id]) > 20:
            # Selalu keep system instruction (2 first messages)
            chat_sessions[user_id] = chat_sessions[user_id][:2] + chat_sessions[user_id][-18:]
            print(f"   🗂️ Chat history dipangkas ke 20 pesan terakhir")
        
        # Send to Gemini
        print(f"   🤖 Mengirim ke Gemini API...")
        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=chat_sessions[user_id]
            )
            print(f"   ✅ Response diterima dari Gemini")
        except Exception as gemini_error:
            error_msg = f"{type(gemini_error).__name__}: {str(gemini_error)[:100]}"
            print(f"   ❌ Gemini API Error: {error_msg}")
            raise gemini_error
        
        # Add assistant response to history
        chat_sessions[user_id].append({
            "role": "model",
            "parts": [{"text": response.text}]
        })
        
        print(f"   💬 Mengirim response ke Telegram...")
        send_long_message(user_id, response.text, bot, parse_mode=None)
        print(f"   ✅ Response terkirim!")

    except Exception as e:
        error_msg = f"{type(e).__name__}: {str(e)[:200]}"
        print(f"❌ Error terjadi saat memproses pesan: {error_msg}")
        if user_id in chat_sessions:
            del chat_sessions[user_id]
            print(f"   🗑️ Session user dihapus")
        try:
            bot.reply_to(message, "Maaf, ada masalah koneksi. Coba tanya lagi ya!")
        except Exception as reply_error:
            print(f"   ⚠️ Error saat mengirim reply: {reply_error}")

# ================= JALANKAN BOT DENGAN POLLING MODE (CPANEL) =================
if __name__ == "__main__":
    print("=" * 60)
    print("🚀 Menjalankan NewtonBot dengan Gemini 2.5 Flash...")
    print(f"📡 Mode: POLLING (cocok untuk cPanel)")
    print(f"🤖 Model AI: {MODEL_NAME}")
    print("=" * 60)
    print("\n✅ NewtonBot Siap! Mendengarkan pesan dari Telegram...")
    print("💡 Tekan Ctrl+C untuk menghentikan bot\n")
    
    retry_count = 0
    max_retries = 5
    while retry_count < max_retries:
        try:
            # Polling mode - cocok untuk cPanel
            # Bot akan meng-check Telegram API setiap detik untuk pesan baru
            print(f"🔄 Attempt {retry_count + 1}/{max_retries}...")
            bot.infinity_polling(allowed_updates=["message"], skip_pending=True, timeout=30)
        except KeyboardInterrupt:
            print("\n\n❌ Bot dihentikan oleh user")
            break
        except Exception as e:
            retry_count += 1
            error_msg = f"{type(e).__name__}: {str(e)[:150]}"
            print(f"\n❌ Error (attempt {retry_count}/{max_retries}): {error_msg}")
            if retry_count < max_retries:
                wait_time = 10 * retry_count  # Exponential backoff: 10, 20, 30, 40, 50 seconds
                print(f"⏳ Menunggu {wait_time} detik sebelum retry...\n")
                time.sleep(wait_time)
            else:
                print("❌ Bot gagal setelah beberapa kali retry. Berhenti.")
                sys.exit(1)
