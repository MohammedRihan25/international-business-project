#!/usr/bin/env python3
import os
import requests

ENV_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")

def load_env():
    env_vars = {}
    with open(ENV_FILE, "r", encoding="utf-8") as f:
        for line in f:
            if "=" in line:
                k, v = line.strip().split("=", 1)
                env_vars[k.strip()] = v.strip().strip('"').strip("'")
    return env_vars

env = load_env()
token = env.get("TELEGRAM_BOT_TOKEN")
chat_id = env.get("LAST_CHAT_ID", "5873358900")

msg = (
    "🤝 *JARVIS NETWORK EXPANSION — ZERO CONNECTIONS ELIMINATED*\n\n"
    "Brother, Jarvis has officially broken the zero-connection barrier:\n\n"
    "✅ *Accepted Incoming Connections:*\n"
    "• Dhiraj Manghani (Data Research Analyst @ Catalyst Partners)\n"
    "• Meet Pidhadiya\n\n"
    "🚀 *Current Live Status:*\n"
    "• *Connections:* Officially up from 0 to *2 Connections*!\n"
    "• *Invites Dispatched:* 5 connection requests sent to targeted B2B agency peers & founders.\n"
    "• *Impression Momentum:* Launch post impressions surged to *160 views*!\n\n"
    "Your 2nd-degree network is now populated with digital marketing and outbound agency founders!"
)

url = f"https://api.telegram.org/bot{token}/sendMessage"
try:
    res = requests.post(url, json={"chat_id": chat_id, "text": msg, "parse_mode": "Markdown"})
    print("Telegram push status:", res.status_code, res.text)
except Exception as e:
    print("Telegram push error:", e)
