import ollama
import requests

BOT_TOKEN = input("1. BotFather берген TOKENди бул жерге чаптап Enter басыңыз: ").strip()
CHAT_ID = input("2. @userinfobot берген ID санын бул жерге чаптап Enter басыңыз: ").strip()

with open("server.log", "r", encoding="utf-8") as f:
    log_data = f.read()

print("\nЛогдор текшерилип, Telegram'га жиберилүүдө, күтө туруңуз...\n")

response = ollama.chat(model='qwen2.5-coder:7b', messages=[
    {
        'role': 'system',
        'content': (
            'You are a Senior SOC Analyst. Analyze the logs and write a short, urgent '
            'security alert summary (under 1500 characters) for Telegram. List Attacker IPs, '
            'Attack Types, Severity, and 2 immediate actions.'
        )
    },
    {
        'role': 'user',
        'content': f'Analyze this log:\n\n{log_data}'
    }
])

alert_text = "🚨 SOC SECURITY ALERT 🚨\n\n" + response['message']['content']
print(alert_text)

base_url = "https://api." + "telegram.org/bot"
url = base_url + BOT_TOKEN + "/sendMessage"
res = requests.post(url, data={"chat_id": CHAT_ID, "text": alert_text})

if res.status_code == 200:
    print("\n[SUCCESS] Telegram'ыңызга билдирүү ийгиликтүү жиберилди!")
else:
    print("\n[ERROR] Ката кетти:", res.text)
