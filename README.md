# 🛡️ AI-Powered SOC Log Analyzer & Telegram Alert Agent

An automated, privacy-first Security Operations Center (SOC) assistant powered by a local LLM (**Qwen 2.5 Coder 7B** via **Ollama**) and Python. It analyzes server logs for malicious activity, maps threats to **MITRE ATT&CK** techniques, generates incident reports, and dispatches real-time alerts to Telegram.

## 🚀 Key Features
* **100% Local & Private:** Uses Ollama to process sensitive security logs locally without sending data to external cloud APIs.
* **Automated Threat Triage:** Filters out benign traffic (`200 OK`) and detects anomalies such as Directory Traversal, SSH Brute Force, and unauthorized API calls.
* **Real-Time SOAR Alerting:** Automatically sends concise incident summaries with Attacker IPs, Severity levels, and Immediate Remediation steps via Telegram Bot API.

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
3. Run the SOC agent and enter your Telegram Bot credentials when prompted:
   ```bash
   python3 soc_agent.py
   ```
