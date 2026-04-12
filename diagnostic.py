import os
from dotenv import load_dotenv
import telebot
import google.genai as genai
import time

load_dotenv()

TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN")
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")

print("=" * 60)
print("🔍 DIAGNOSTIC: Newton Bot API Test")
print("=" * 60)

# Test 1: Check environment variables
print("\n1. ✓ Environment Variables:")
print(f"   TELEGRAM_TOKEN: {TELEGRAM_TOKEN[:20]}..." if TELEGRAM_TOKEN else "   TELEGRAM_TOKEN: ❌ NOT FOUND")
print(f"   GEMINI_API_KEY: {GEMINI_API_KEY[:20]}..." if GEMINI_API_KEY else "   GEMINI_API_KEY: ❌ NOT FOUND")

if not TELEGRAM_TOKEN or not GEMINI_API_KEY:
    print("\n❌ Missing environment variables!")
    exit(1)

# Test 2: Check Telegram API
print("\n2. Testing Telegram API:")
try:
    bot = telebot.TeleBot(TELEGRAM_TOKEN)
    me = bot.get_me()
    print(f"   ✅ Bot connected: @{me.username}")
    print(f"   Bot ID: {me.id}")
    print(f"   Bot Name: {me.first_name}")
except Exception as e:
    print(f"   ❌ Telegram Error: {type(e).__name__}: {e}")

# Test 3: Check Gemini API
print("\n3. Testing Gemini API:")
try:
    client = genai.Client(api_key=GEMINI_API_KEY)
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[{"role": "user", "parts": [{"text": "Halo, siapa namamu?"}]}]
    )
    print(f"   ✅ Gemini API working!")
    print(f"   Response: {response.text[:50]}...")
except Exception as e:
    print(f"   ❌ Gemini Error: {type(e).__name__}: {e}")

# Test 4: Check for active polling sessions
print("\n4. Checking Telegram polling state:")
try:
    # Try to get updates with a timeout to see if polling is stuck
    print("   Attempting getUpdates with offset=-1...")
    import telebot.util
    # This will make a single request to get any pending updates
    updates = bot.get_updates(offset=-1, timeout=5)
    print(f"   ✅ getUpdates successful (pending updates: {len(updates)})")
except Exception as e:
    error_str = str(e)
    if "409" in error_str:
        print(f"   ⚠️   409 Conflict: Another bot instance is still registered with Telegram")
        print(f"      This is normal if you just stopped the bot. Try again in 30-60 seconds.")
    else:
        print(f"   ❌ Error: {type(e).__name__}: {error_str[:100]}")

print("\n" + "=" * 60)
print("Diagnostic complete!")
print("=" * 60)
