import os
import requests
import time
from flask import Flask

app = Flask(__name__)

TOKEN = os.environ['TELEGRAM_BOT_TOKEN']

def send_message(chat_id, text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    data = {"chat_id": chat_id, "text": text}
    requests.post(url, json=data)
    print(f"✅ تم الإرسال: {text}")

@app.route('/')
def home():
    return "🟢 البوت العربي شغال على Render!"

def process_messages():
    print("🔍 بدأ مراقبة الرسائل...")
    last_update_id = 0
    
    while True:
        try:
            url = f"https://api.telegram.org/bot{TOKEN}/getUpdates?offset={last_update_id+1}"
            response = requests.get(url)
            data = response.json()
            
            if data.get("ok") and data["result"]:
                for update in data["result"]:
                    last_update_id = update["update_id"]
                    msg = update["message"]
                    chat_id = msg["chat"]["id"]
                    user_name = msg["from"]["first_name"]
                    text = msg.get("text", "").lower()
                    
                    print(f"📩 {user_name}: {text}")
                    
                    if "/start" in text:
                        send_message(chat_id, f"مرحباً {user_name}! 🌸")
                    elif "مرحبا" in text or "اهلا" in text:
                        send_message(chat_id, f"أهلاً وسه
