from flask import Flask, request
import requests
import os

TOKEN = os.getenv("BOT_TOKEN")
URL = f"https://api.telegram.org/bot{TOKEN}"

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return "Bot ishlayapti!"

@app.route(f"/{TOKEN}", methods=["POST"])
def webhook():
    data = request.get_json()
    
    if "message" in data:
        chat_id = data["message"]["chat"]["id"]
        text = data["message"].get("text", "")
        
        requests.post(f"{URL}/sendMessage", json={
            "chat_id": chat_id,
            "text": f"Siz yozdingiz: {text}"
        })
    
    return "ok"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
