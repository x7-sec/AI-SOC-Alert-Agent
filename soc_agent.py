import time
import os
import ollama
import requests

BOT_TOKEN = input("1. Enter your Telegram Bot TOKEN: ").strip()
CHAT_ID = input("2. Enter your Telegram CHAT_ID: ").strip()
LOG_FILE = "server.log"

def send_telegram_alert(message):
    base_url = "https://api." + "telegram.org/bot"
    url = base_url + BOT_TOKEN + "/sendMessage"
    try:
        res = requests.post(url, data={"chat_id": CHAT_ID, "text": message}, timeout=10)
        if res.status_code == 200:
            print("[ALERT SENT] Security alert successfully dispatched to Telegram!\n")
        else:
            print("[ERROR] Telegram API error:", res.text)
    except Exception as e:
        print("[ERROR] Connection failed:", e)

def analyze_new_logs(new_lines):
    print(f"\n[DETECTED] New log entries found ({len(new_lines)} line(s)). Analyzing with AI...")
    logs_text = "".join(new_lines)
    
    try:
        response = ollama.chat(model='qwen2.5-coder:7b', messages=[
            {
                'role': 'system',
                'content': (
                    'You are a Senior SOC Analyst monitoring real-time logs. '
                    'Analyze the new log lines. If ALL lines represent normal traffic (e.g., 200 OK), '
                    'reply with ONLY the exact word: SAFE. '
                    'If ANY line indicates a cyberattack or suspicious activity, write an urgent '
                    'Telegram alert (under 1500 chars) including Attacker IP, Attack Type (with MITRE ATT&CK ID), '
                    'Severity, and 2 Immediate Remediation steps.'
                )
            },
            {
                'role': 'user',
                'content': f'Analyze these real-time log lines:\n\n{logs_text}'
            }
        ])
        
        result = response['message']['content'].strip()
        if "SAFE" in result.upper() and len(result) < 15:
            print("[OK] Normal traffic detected. No threats found.")
        else:
            alert_text = "🚨 REAL-TIME SOC ALERT 🚨\n\n" + result
            print(alert_text)
            send_telegram_alert(alert_text)
            
    except Exception as e:
        print("[ERROR] Ollama AI engine error (is Ollama running?):", e)

def monitor_log_file():
    if not os.path.exists(LOG_FILE):
        open(LOG_FILE, "w").close()
        
    print(f"\n🛡️ Real-Time Monitoring Active! Watching '{LOG_FILE}' 24/7...")
    print("Press Ctrl + C to stop.\n")
    
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        f.seek(0, os.SEEK_END)
        while True:
            new_lines = f.readlines()
            if new_lines:
                analyze_new_logs(new_lines)
            time.sleep(2)

if __name__ == "__main__":
    monitor_log_file()
