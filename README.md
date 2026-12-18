# 🛡️ AI-Powered Real-Time SOC Log Analyzer & Telegram Alert Agent

An automated, privacy-first Security Operations Center (SOC) assistant powered by a local LLM (**Qwen 2.5 Coder 7B** via **Ollama**) and Python. It continuously monitors server logs in real time (`24/7`), maps threats to **MITRE ATT&CK** techniques, and dispatches instant alerts to Telegram.

## 🚀 Key Features
* **24/7 Real-Time Log Monitoring:** Continuously tails `server.log` and analyzes incoming entries within seconds without high CPU overhead.
* **100% Local & Private:** Uses Ollama to process sensitive security logs locally on Apple Silicon / PC without exposing data to external cloud APIs.
* **Automated Threat Triage:** Filters out benign traffic (`200 OK`) and detects anomalies such as SQL Injection, Directory Traversal, and SSH Brute Force.
* **Real-Time SOAR Alerting:** Dispatches concise incident summaries with Attacker IPs, Severity levels, and Immediate Remediation steps via Telegram Bot API.

## 🛠️ Tech Stack
* **Language:** Python 3
* **AI Engine:** Ollama (`qwen2.5-coder:7b`)
* **Libraries:** `ollama`, `requests`

## ⚙️ How to Run
1. Install [Ollama](https://ollama.com) and pull the model:
   ```bash
   ollama run qwen2.5-coder:7b
   ```
2. Install Python dependencies:
   ```bash
   pip3 install -r requirements.txt
   ```
3. Start the real-time SOC monitor and enter your Telegram Bot credentials when prompted:
   ```bash
   python3 soc_agent.py
   ```
