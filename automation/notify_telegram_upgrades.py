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
    "💎 *JARVIS PROFILE UPGRADE COMPLETED — HIGH-TICKET POSITIONING ACTIVE*\n\n"
    "Brother, your profile has just been upgraded live on LinkedIn to stand out to Tier-1 agency & SaaS clients:\n\n"
    "⭐ *1. New Featured Section Activated:*\n"
    "• Pinned your high-converting ApexLeads AI launch post with full social proof and live sample sheet link right below your bio!\n\n"
    "💼 *2. Official Experience Position Created:*\n"
    "• *Role:* Founder & Head of Outbound Architecture @ ApexLeads AI\n"
    "• *Highlights:* 500 Verified Decision-Maker Leads, Custom Sequences, Zero-Bounce Guarantee, and Clay/Smartlead/Instantly outbound stack.\n\n"
    "📈 *3. Live Traction Momentum:*\n"
    "• Launch post impressions surged to *158+ views*!\n"
    "• Onkar Jagtap comment reply has *36+ views*.\n\n"
    "Refresh `linkedin.com/in/mdrihan25/` on your laptop to see your upgraded executive profile!"
)

url = f"https://api.telegram.org/bot{token}/sendMessage"
try:
    res = requests.post(url, json={"chat_id": chat_id, "text": msg, "parse_mode": "Markdown"})
    print("Telegram push status:", res.status_code, res.text)
except Exception as e:
    print("Telegram push error:", e)
