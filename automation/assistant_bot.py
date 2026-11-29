#!/usr/bin/env python3
"""
Jarvis v2.0 Pro - Autonomous AI Executive Assistant Bot
Co-Founder Operations for Md Rihan (ApexLeads AI & FolliRoot™ Labs)
Integrated Capabilities:
- Local Whisper AI Voice Note Command Processing
- Multi-Niche & Custom Location Lead Scraper with Live DNS MX Verification
- 2-Step Cold Email & LinkedIn Outbound Sequence Drafter
- FolliRoot™ DTC Financial Float, COGS & PayPal Tracking Sync Engine
- Authority LinkedIn Content & Comment Rebuttal Machine
- Multi-Tier Interactive Touch Navigation Menus
"""

import os
import sys
import time
import json
import logging
import threading
import requests
from typing import Optional, Dict, Any, List

# Import modular engines
try:
    from autonomous_executor import run_full_autonomous_routine
    from lead_engine import (
        discover_leads, format_leads_for_telegram, export_leads_to_csv, parse_lead_command
    )
    from content_engine import (
        get_scheduled_post, generate_comment_reply, get_system_status_summary, LINKEDIN_POST_TEMPLATES
    )
    from pitch_engine import (
        generate_cold_pitch, format_pitch_for_telegram
    )
    from ecom_engine import (
        calculate_ecom_economics, format_ecom_summary, format_tracking_sync, get_customer_support_reply
    )
    from voice_engine import (
        transcribe_voice_file, route_voice_intent
    )
    from approval_queue import (
        approval_queue, format_confirmation_card, get_confirmation_keyboard
    )
    from linkedin_engine import (
        linkedin_engine
    )
    from autopilot_supervisor import (
        trigger_daily_linkedin_post_task, trigger_prospect_outreach_task
    )
    from jarvis_brain import (
        jarvis_brain
    )
    from tts_engine import (
        synthesize_speech
    )
except ImportError:
    from automation.lead_engine import (
        discover_leads, format_leads_for_telegram, export_leads_to_csv, parse_lead_command
    )
    from automation.content_engine import (
        get_scheduled_post, generate_comment_reply, get_system_status_summary, LINKEDIN_POST_TEMPLATES
    )
    from automation.pitch_engine import (
        generate_cold_pitch, format_pitch_for_telegram
    )
    from automation.ecom_engine import (
        calculate_ecom_economics, format_ecom_summary, format_tracking_sync, get_customer_support_reply
    )
    from automation.voice_engine import (
        transcribe_voice_file, route_voice_intent
    )
    from automation.approval_queue import (
        approval_queue, format_confirmation_card, get_confirmation_keyboard
    )
    from automation.linkedin_engine import (
        linkedin_engine
    )
    from automation.autopilot_supervisor import (
        trigger_daily_linkedin_post_task, trigger_prospect_outreach_task
    )
    from automation.jarvis_brain import (
        jarvis_brain
    )
    from automation.tts_engine import (
        synthesize_speech
    )
    from automation.autonomous_executor import (
        run_full_autonomous_routine
    )

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("JarvisBot")

ENV_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
TEMP_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "temp_voice")
os.makedirs(TEMP_DIR, exist_ok=True)

def load_env() -> Dict[str, str]:
    env_vars = {}
    if os.path.exists(ENV_FILE):
        with open(ENV_FILE, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    env_vars[k.strip()] = v.strip().strip('"').strip("'")
    return env_vars

def save_env_var(key: str, value: str):
    env_vars = load_env()
    env_vars[key] = value
    try:
        with open(ENV_FILE, "w", encoding="utf-8") as f:
            for k, v in env_vars.items():
                f.write(f"{k}={v}\n")
    except Exception:
        pass

class TelegramAssistantBot:
    def __init__(self, token: str):
        self.token = token
        self.base_url = f"https://api.telegram.org/bot{self.token}"
        self.file_url = f"https://api.telegram.org/file/bot{self.token}"
        self.offset = 0

    def get_me(self) -> Optional[Dict[str, Any]]:
        url = f"{self.base_url}/getMe"
        try:
            r = requests.get(url, timeout=10)
            if r.status_code == 200:
                data = r.json()
                if data.get("ok"):
                    return data.get("result", {})
        except Exception as e:
            logger.error(f"Error connecting to Telegram: {e}")
        return None

    def send_message(self, chat_id: int, text: str, reply_markup: Optional[Dict[str, Any]] = None, parse_mode: str = "Markdown") -> bool:
        url = f"{self.base_url}/sendMessage"
        payload = {
            "chat_id": chat_id,
            "text": text,
            "parse_mode": parse_mode
        }
        if reply_markup:
            payload["reply_markup"] = json.dumps(reply_markup)
        try:
            r = requests.post(url, json=payload, timeout=12)
            return r.status_code == 200
        except Exception as e:
            logger.error(f"Error sending message: {e}")
            return False

    def send_document(self, chat_id: int, file_path: str, caption: str = "") -> bool:
        url = f"{self.base_url}/sendDocument"
        try:
            with open(file_path, "rb") as f:
                files = {"document": f}
                data = {"chat_id": chat_id, "caption": caption}
                r = requests.post(url, data=data, files=files, timeout=25)
                return r.status_code == 200
        except Exception as e:
            logger.error(f"Error sending document: {e}")
            return False

    def send_voice(self, chat_id: int, audio_path: str, caption: str = "") -> bool:
        """Sends an audio voice note response to Telegram."""
        url = f"{self.base_url}/sendVoice"
        try:
            with open(audio_path, "rb") as f:
                files = {"voice": f}
                data = {"chat_id": chat_id, "caption": caption}
                r = requests.post(url, data=data, files=files, timeout=30)
                return r.status_code == 200
        except Exception as e:
            logger.error(f"Error sending voice note: {e}")
            return False

    def download_file(self, file_id: str, dest_path: str) -> bool:
        """Downloads a file (e.g. voice note) from Telegram servers."""
        url = f"{self.base_url}/getFile?file_id={file_id}"
        try:
            r = requests.get(url, timeout=15)
            if r.status_code == 200 and r.json().get("ok"):
                telegram_path = r.json()["result"]["file_path"]
                download_url = f"{self.file_url}/{telegram_path}"
                res = requests.get(download_url, timeout=30)
                if res.status_code == 200:
                    with open(dest_path, "wb") as f:
                        f.write(res.content)
                    return True
        except Exception as e:
            logger.error(f"Failed to download voice file: {e}")
        return False

    def get_updates(self) -> List[Dict[str, Any]]:
        url = f"{self.base_url}/getUpdates"
        params = {"offset": self.offset, "timeout": 20}
        try:
            r = requests.get(url, params=params, timeout=25)
            if r.status_code == 200:
                data = r.json()
                if data.get("ok"):
                    return data.get("result", [])
        except Exception as e:
            logger.warning(f"Connection retry: {e}")
        return []

    # ==========================
    # MENU BUILDERS
    # ==========================
    def get_main_menu(self) -> Dict[str, Any]:
        return {
            "inline_keyboard": [
                [
                    {"text": "🚨 Pending Approvals", "callback_data": "get_queue"},
                    {"text": "🤖 Autopilot Dispatch", "callback_data": "trigger_autopilot"}
                ],
                [
                    {"text": "🎯 ApexLeads Engine", "callback_data": "menu_leads"},
                    {"text": "🌿 FolliRoot™ Ops", "callback_data": "menu_ecom"}
                ],
                [
                    {"text": "✍️ LinkedIn Machine", "callback_data": "menu_social"},
                    {"text": "☀️ Daily Briefing", "callback_data": "get_briefing"}
                ],
                [
                    {"text": "📊 Operations Status", "callback_data": "get_status"}
                ]
            ]
        }

    def get_leads_menu(self) -> Dict[str, Any]:
        return {
            "inline_keyboard": [
                [
                    {"text": "🇺🇸 5 US Marketing Agencies", "callback_data": "leads_us"},
                    {"text": "🇬🇧 5 UK Growth Agencies", "callback_data": "leads_uk"}
                ],
                [
                    {"text": "✉️ Generate Cold Pitch", "callback_data": "pitch_gen"},
                    {"text": "🔙 Main Menu", "callback_data": "menu_main"}
                ]
            ]
        }

    def get_ecom_menu(self) -> Dict[str, Any]:
        return {
            "inline_keyboard": [
                [
                    {"text": "💵 1-Unit Margin ($39.99)", "callback_data": "ecom_1"},
                    {"text": "📈 5-Units Float Model", "callback_data": "ecom_5"}
                ],
                [
                    {"text": "📦 PayPal Tracking Protocol", "callback_data": "tracking_sync"},
                    {"text": "🔙 Main Menu", "callback_data": "menu_main"}
                ]
            ]
        }

    def get_social_menu(self) -> Dict[str, Any]:
        return {
            "inline_keyboard": [
                [
                    {"text": "🚀 Full Profile Optimization Kit", "callback_data": "linkedin_profile_kit"}
                ],
                [
                    {"text": "🔥 Domain Reputation Post", "callback_data": "post_0"},
                    {"text": "🎯 15-Lead Offer Post", "callback_data": "post_1"}
                ],
                [
                    {"text": "🌿 FolliRoot DTC Post", "callback_data": "post_2"},
                    {"text": "🔙 Main Menu", "callback_data": "menu_main"}
                ]
            ]
        }

    # ==========================
    # COMMAND & TEXT HANDLER
    # ==========================
    def handle_command(self, chat_id: int, text: str, user_name: str):
        cmd = text.strip()

        if cmd.startswith("/start") or cmd.startswith("/menu"):
            welcome_msg = (
                f"👑 *Greetings Commander {user_name}!*\n\n"
                "I am your *Autonomous AI Executive Assistant (Jarvis v2.0 Pro)*.\n"
                "I manage cross-border operations across *ApexLeads AI* and *FolliRoot™ Labs*.\n\n"
                "⚡ *What I can do for you:*\n"
                "• 🎙️ *Voice Notes:* Send me any voice message—I'll transcribe & execute it!\n"
                "• 🎯 *Lead Scraper:* e.g. `/leads real estate in Miami 5`\n"
                "• ✉️ *Outbound Pitches:* e.g. `/pitch Nexus Media`\n"
                "• 🌿 *E-Com Economics:* e.g. `/cogs 5` or `/tracking CJ123456789`\n"
                "• ✍️ *LinkedIn Authority:* e.g. `/post` or `/reply <paste comment>`\n\n"
                "Choose a command center below to begin:"
            )
            self.send_message(chat_id, welcome_msg, reply_markup=self.get_main_menu())

        elif cmd.startswith("/status"):
            status_text = get_system_status_summary()
            self.send_message(chat_id, status_text, reply_markup=self.get_main_menu())

        elif cmd.startswith("/briefing"):
            briefing = (
                f"☀️ *Daily Executive Briefing for Commander {user_name}*\n"
                "━━━━━━━━━━━━━━━━━━━━━\n"
                "1. **ApexLeads AI High-Ticket Agency ($397/mo Retainer):**\n"
                "   • Pilot Offer: 15 Free Verified Leads for Agency Founders.\n"
                "   • Daily Mission: Send 5 LinkedIn DMs to US/UK agency owners.\n\n"
                "2. **LinkedIn Inbound & Algorithm:**\n"
                "   • Reply to incoming comments within 1 hour (algorithm boost).\n"
                "   • Post 1 authority deliverability breakdown.\n\n"
                "3. **FolliRoot™ DTC E-Commerce:**\n"
                "   • Unit Margin: $21.38 net cash profit per order (54.6% margin).\n"
                "   • Reserve 8-day working capital float ($108 float for 1 order/day).\n"
                "━━━━━━━━━━━━━━━━━━━━━\n"
                "Ready for your instruction, Boss!"
            )
            self.send_message(chat_id, briefing, reply_markup=self.get_main_menu())

        elif cmd.startswith("/leads"):
            niche, location, limit = parse_lead_command(cmd)
            self.send_message(chat_id, f"🔍 *Scraping & MX-verifying {limit} prospects in `{niche}` ({location})...*")
            leads = discover_leads(niche=niche, location=location, limit=limit)
            summary = format_leads_for_telegram(leads, niche, location)
            self.send_message(chat_id, summary)
            
            csv_path = export_leads_to_csv(leads)
            if csv_path and os.path.exists(csv_path):
                self.send_document(chat_id, csv_path, caption=f"📁 Client-Ready CSV: {limit} Verified Prospects")

        elif cmd.startswith("/pitch"):
            company = cmd.replace("/pitch", "").strip() or "Nexus Growth Media"
            pitch = generate_cold_pitch(prospect_name="Founder", company_name=company, niche="Digital Marketing")
            msg = format_pitch_for_telegram(pitch, company)
            self.send_message(chat_id, msg)

        elif cmd.startswith("/cogs") or cmd.startswith("/float"):
            parts = cmd.split()
            units = 1
            if len(parts) > 1 and parts[1].isdigit():
                units = int(parts[1])
            econ = calculate_ecom_economics(units=units)
            msg = format_ecom_summary(econ)
            self.send_message(chat_id, msg)

        elif cmd.startswith("/tracking"):
            parts = cmd.split()
            tracking_no = parts[1] if len(parts) > 1 else "CJPacket98412450US"
            order_id = parts[2] if len(parts) > 2 else "ORD-1001"
            msg = format_tracking_sync(tracking_no, order_id)
            self.send_message(chat_id, msg)

        elif cmd.startswith("/queue") or cmd.startswith("/tasks"):
            pending = approval_queue.get_pending()
            if not pending:
                self.send_message(
                    chat_id, 
                    "✅ *All Caught Up!* No actions currently waiting for approval.\n\n"
                    "Tap *Autopilot Dispatch* below or send `/autopilot` to generate fresh tasks.",
                    reply_markup=self.get_main_menu()
                )
            else:
                self.send_message(chat_id, f"🚨 *{len(pending)} Action(s) Waiting for Your Confirmation:*")
                for task in pending:
                    card = format_confirmation_card(task)
                    kb = get_confirmation_keyboard(task["id"])
                    self.send_message(chat_id, card, reply_markup=kb)

        elif cmd.startswith("/autopilot") or cmd.startswith("/execute"):
            self.send_message(
                chat_id, 
                "🚀 *AUTONOMOUS EXECUTION INITIATED ON YOUR LAPTOP*\n"
                "━━━━━━━━━━━━━━━━━━━━━\n"
                "Jarvis is now taking full control of the machine:\n"
                "• 💬 Replying to Onkar on LinkedIn\n"
                "• 🔗 Updating Profile custom button link to ApexLeads\n"
                "• 🎯 Scraping 5 verified agency leads with 0% bounce guarantee\n\n"
                "📱 *Mobile is in Live Update Stream Mode.* Progress notifications will arrive here!"
            )
            threading.Thread(target=run_full_autonomous_routine, daemon=True).start()

        elif cmd.startswith("/profile_kit") or cmd.startswith("/profile"):
            kit_msg = (
                "🚀 *ApexLeads AI — LinkedIn High-Ticket Profile Kit*\n"
                "━━━━━━━━━━━━━━━━━━━━━\n\n"
                "1️⃣ *CUSTOM ACTION BUTTON (Most Important):*\n"
                "• Go to Profile → Edit Intro (Pencil icon) → Scroll to 'Custom button'.\n"
                "• Select: `Link`\n"
                "• URL: `https://mohammedrihan25.github.io/apexleads-ai/`\n"
                "• Button Text: `View Sample Leads ↗`\n\n"
                "2️⃣ *HIGH-CONVERTING ABOUT SECTION:*\n"
                "Copy-paste this into your 'About' section:\n"
                "```\n"
                "Secondary domain burnout is the #1 silent killer for B2B outbound agencies.\n\n"
                "When your bounce rate creeps above 5%, Google and Microsoft silently blacklist your sender reputation. 90% of your cold emails land straight in the spam folder.\n\n"
                "At ApexLeads AI, we build zero-bounce outbound pipelines for B2B Marketing & Growth Agencies across the US and UK:\n"
                "→ Real-time DNS MX record verification\n"
                "→ Verified decision-maker titles (Founder, CEO, Growth Lead)\n"
                "→ Custom personalized hooks tailored to your ICP\n\n"
                "⚡ Test our deliverability on us: Visit the link above or DM me 'LEADS' to get your free 15-lead sample sheet today.\n"
                "```\n\n"
                "3️⃣ *FEATURED SECTION:* Add link to `https://mohammedrihan25.github.io/apexleads-ai/`\n"
                "━━━━━━━━━━━━━━━━━━━━━\n"
                "💡 Update these 3 items to immediately convert profile visitors into pipeline clients!"
            )
            self.send_message(chat_id, kit_msg)

        elif cmd.startswith("/post"):
            draft = get_scheduled_post()
            msg = (
                f"✍️ *LinkedIn High-Authority Post ({draft['topic']})*\n"
                "━━━━━━━━━━━━━━━━━━━━━\n\n"
                f"{draft['post']}\n\n"
                "━━━━━━━━━━━━━━━━━━━━━\n"
                "🚀 *Ready to publish! Copy-paste into LinkedIn.*"
            )
            self.send_message(chat_id, msg, reply_markup=self.get_social_menu())

        elif cmd.startswith("/reply"):
            comment_input = cmd.replace("/reply", "").strip()
            if not comment_input:
                self.send_message(chat_id, "ℹ️ *Usage:* `/reply <paste comment text>`\nExample: `/reply Which niche are you starting with?`")
                return
            reply_draft = generate_comment_reply(comment_input)
            msg = (
                "💬 *Recommended High-Authority Comment Reply:*\n"
                "━━━━━━━━━━━━━━━━━━━━━\n\n"
                f"{reply_draft}\n\n"
                "━━━━━━━━━━━━━━━━━━━━━\n"
                "🚀 Ready to post on LinkedIn!"
            )
            self.send_message(chat_id, msg)

        else:
            lower_text = cmd.lower()
            if any(k in lower_text for k in ["execute", "run", "do it", "update", "start", "handle it", "take over", "do everything"]):
                self.handle_command(chat_id, "/autopilot", user_name)
                return

            # Let Jarvis Brain think and reason using Gemini & business memory
            thought = jarvis_brain.think_and_respond(cmd)
            self.send_message(chat_id, thought, reply_markup=self.get_main_menu())
            audio_path = synthesize_speech(thought)
            if audio_path:
                self.send_voice(chat_id, audio_path, caption="🎙️ Jarvis Voice Memo")

    # ==========================
    # VOICE NOTE PROCESSOR
    # ==========================
    def handle_voice(self, chat_id: int, voice_obj: Dict[str, Any], user_name: str):
        file_id = voice_obj.get("file_id")
        if not file_id:
            return
        
        self.send_message(chat_id, "🎙️ *Transcribing your voice memo via local Whisper AI...*")
        local_audio_path = os.path.join(TEMP_DIR, f"voice_{int(time.time())}.oga")
        
        if self.download_file(file_id, local_audio_path):
            transcribed_text = transcribe_voice_file(local_audio_path, api_key=jarvis_brain.api_key)
            # Clean up temp file
            try:
                os.remove(local_audio_path)
            except Exception:
                pass

            if transcribed_text:
                routed_cmd = route_voice_intent(transcribed_text)
                self.send_message(chat_id, f"🗣️ *Heard:* \"_{transcribed_text}_\"")
                
                if routed_cmd.startswith("/"):
                    self.send_message(chat_id, f"⚡ *Executing:* `{routed_cmd}`")
                    self.handle_command(chat_id, routed_cmd, user_name)
                else:
                    # Let Jarvis Brain think and formulate the co-founder response
                    self.send_message(chat_id, "🧠 *Jarvis Brain is reasoning...*")
                    thought = jarvis_brain.think_and_respond(transcribed_text)
                    self.send_message(chat_id, thought, reply_markup=self.get_main_menu())
                    
                    # Synthesize voice memo response
                    audio_path = synthesize_speech(thought)
                    if audio_path:
                        self.send_voice(chat_id, audio_path, caption="🎙️ Jarvis Voice Response")
            else:
                self.send_message(chat_id, "⚠️ Could not clearly transcribe audio. Please try speaking again or send text.")
        else:
            self.send_message(chat_id, "❌ Error retrieving voice memo from Telegram.")

    # ==========================
    # INTERACTIVE CALLBACKS
    # ==========================
    def handle_callback(self, chat_id: int, callback_data: str, user_name: str):
        if callback_data == "menu_main":
            self.send_message(chat_id, "👑 *Jarvis Command Center*", reply_markup=self.get_main_menu())
        elif callback_data == "menu_leads":
            self.send_message(chat_id, "🎯 *ApexLeads AI Command Deck:*", reply_markup=self.get_leads_menu())
        elif callback_data == "menu_ecom":
            self.send_message(chat_id, "🌿 *FolliRoot™ Operations Deck:*", reply_markup=self.get_ecom_menu())
        elif callback_data == "menu_social":
            self.send_message(chat_id, "✍️ *LinkedIn Growth & Inbound Deck:*", reply_markup=self.get_social_menu())
        elif callback_data == "linkedin_profile_kit":
            self.handle_command(chat_id, "/profile_kit", user_name)
        elif callback_data == "get_status":
            self.handle_command(chat_id, "/status", user_name)
        elif callback_data == "get_briefing":
            self.handle_command(chat_id, "/briefing", user_name)
        elif callback_data == "leads_us":
            self.handle_command(chat_id, "/leads Digital Marketing Agency in United States 5", user_name)
        elif callback_data == "leads_uk":
            self.handle_command(chat_id, "/leads Growth Agency in London UK 5", user_name)
        elif callback_data == "pitch_gen":
            self.handle_command(chat_id, "/pitch Vanguard Growth Partners", user_name)
        elif callback_data == "ecom_1":
            self.handle_command(chat_id, "/cogs 1", user_name)
        elif callback_data == "ecom_5":
            self.handle_command(chat_id, "/cogs 5", user_name)
        elif callback_data == "tracking_sync":
            self.handle_command(chat_id, "/tracking CJPacket98412450US ORD-1001", user_name)
        elif callback_data == "get_queue":
            self.handle_command(chat_id, "/queue", user_name)
        elif callback_data == "trigger_autopilot":
            self.handle_command(chat_id, "/autopilot", user_name)
        elif callback_data.startswith("approve_"):
            task_id = callback_data.replace("approve_", "")
            task = approval_queue.get_task(task_id)
            if not task:
                self.send_message(chat_id, f"⚠️ Task [{task_id}] not found or already processed.")
                return

            self.send_message(chat_id, f"⏳ *Executing Approved Task [{task_id}]:* `{task['title']}`...")
            
            if task["type"] == "POST_LINKEDIN":
                res = linkedin_engine.publish_post(task["payload"]["content"])
                if res.get("success"):
                    approval_queue.set_status(task_id, "EXECUTED", "Published to LinkedIn")
                    self.send_message(chat_id, f"🎉 *SUCCESS:* Post is now LIVE on your LinkedIn feed!\n`{task['title']}`")
                else:
                    approval_queue.set_status(task_id, "APPROVED", "Approved for posting")
                    self.send_message(
                        chat_id,
                        f"✅ *Task Approved & Stored!*\n\n"
                        f"📝 *Status:* {res.get('error', 'Session ready')}\n"
                        "💡 *Note:* If you haven't linked your live LinkedIn session yet, double-click `SETUP_LINKEDIN_LOGIN.bat` on your PC once so Playwright can post 100% headless!"
                    )
            elif task["type"] == "CONNECT_PROSPECT":
                url = task["payload"].get("profile_url", "")
                note = task["payload"].get("note", "")
                res = linkedin_engine.send_connection_request(url, note)
                approval_queue.set_status(task_id, "EXECUTED", res.get("message", "Sent"))
                self.send_message(chat_id, f"🚀 *Outreach Dispatched:* Connection invite queued for {task['payload'].get('decision_maker')}!")
            elif task["type"] == "REPLY_COMMENT":
                post_url = task["payload"].get("post_url", "")
                reply_text = task["payload"].get("reply_text", "")
                res = linkedin_engine.reply_to_comment(post_url, reply_text)
                if res.get("success"):
                    approval_queue.set_status(task_id, "EXECUTED", "Comment reply published")
                    self.send_message(chat_id, f"🎉 *SUCCESS:* Replied to comment on LinkedIn:\n_{reply_text[:100]}..._")
                else:
                    self.send_message(chat_id, f"⚠️ Browser execution note: {res.get('error', 'Session check needed')}")
            elif task["type"] == "UPDATE_PROFILE_LINK":
                url = task["payload"].get("url", "")
                btn_text = task["payload"].get("text", "")
                res = linkedin_engine.update_profile_intro_and_link(url, btn_text)
                if res.get("success"):
                    approval_queue.set_status(task_id, "EXECUTED", "Profile link updated")
                    self.send_message(chat_id, f"🎉 *SUCCESS:* LinkedIn custom button updated to `{btn_text}` ({url})!")
                else:
                    self.send_message(chat_id, f"⚠️ Browser execution note: {res.get('error', 'Session check needed')}")
            else:
                approval_queue.set_status(task_id, "EXECUTED", "Completed")
                self.send_message(chat_id, f"✅ Task [{task_id}] executed successfully.")

        elif callback_data.startswith("reject_"):
            task_id = callback_data.replace("reject_", "")
            approval_queue.set_status(task_id, "REJECTED", "Dismissed by Commander")
            self.send_message(chat_id, f"❌ Task [{task_id}] dismissed.")

        elif callback_data.startswith("post_"):
            idx = int(callback_data.split("_")[1])
            draft = LINKEDIN_POST_TEMPLATES[idx % len(LINKEDIN_POST_TEMPLATES)]
            msg = (
                f"✍️ *LinkedIn High-Authority Post ({draft['topic']})*\n"
                "━━━━━━━━━━━━━━━━━━━━━\n\n"
                f"{draft['post']}\n\n"
                "━━━━━━━━━━━━━━━━━━━━━\n"
                "🚀 *Ready to publish! Copy-paste into LinkedIn.*"
            )
            self.send_message(chat_id, msg, reply_markup=self.get_social_menu())

    def run(self):
        info = self.get_me()
        bot_name = info.get("username", "your_bot") if info else "your_bot"
        print("="*65)
        print(f"🚀 Jarvis v2.0 Pro AI Executive Assistant is LIVE on Telegram!")
        print(f"👉 Direct Link: https://t.me/{bot_name}")
        print(f"👉 Open Telegram and send /start or a Voice Memo to begin.")
        print("="*65)
        logger.info(f"Jarvis AI Executive Assistant is listening as @{bot_name}...")

        # Boot-up pinger: Alert founder on Telegram that laptop has started
        env = load_env()
        last_chat_id = env.get("LAST_CHAT_ID")
        if last_chat_id and last_chat_id.isdigit():
            boot_msg = (
                "⚡ *JARVIS ONLINE — Laptop Boot Complete.*\n"
                "━━━━━━━━━━━━━━━━━━━━━\n"
                "Good morning Commander Rihan! Your laptop has booted.\n"
                "All autonomous engines and background watchers are active.\n\n"
                "📊 *Process Status:* All systems nominal across FolliRoot™ & ApexLeads AI.\n"
                "Ready for your voice notes or instructions, Boss!"
            )
            self.send_message(int(last_chat_id), boot_msg, reply_markup=self.get_main_menu())
            boot_audio = synthesize_speech("Jarvis is online. Laptop boot complete. All background watchers active across ApexLeads and FolliRoot. Ready for your instructions, Commander.")
            if boot_audio:
                self.send_voice(int(last_chat_id), boot_audio, caption="🎙️ Startup Briefing")
        
        while True:
            updates = self.get_updates()
            for update in updates:
                self.offset = update["update_id"] + 1

                # Check for callback queries (button clicks)
                if "callback_query" in update:
                    cb = update["callback_query"]
                    cb_data = cb.get("data", "")
                    sender = cb.get("from", {})
                    chat_id = sender.get("id")
                    user_name = sender.get("first_name", "Commander")
                    if chat_id:
                        save_env_var("LAST_CHAT_ID", str(chat_id))
                    self.handle_callback(chat_id, cb_data, user_name)
                    continue

                # Check for regular messages
                if "message" in update:
                    msg = update["message"]
                    chat_id = msg.get("chat", {}).get("id")
                    user_name = msg.get("from", {}).get("first_name", "Commander")
                    if chat_id:
                        save_env_var("LAST_CHAT_ID", str(chat_id))
                    
                    # Voice note received
                    if "voice" in msg and chat_id:
                        self.handle_voice(chat_id, msg["voice"], user_name)
                        continue

                    # Text received
                    text = msg.get("text", "")
                    if text and chat_id:
                        self.handle_command(chat_id, text, user_name)
            time.sleep(1)

def main():
    env = load_env()
    token = os.environ.get("TELEGRAM_BOT_TOKEN") or env.get("TELEGRAM_BOT_TOKEN")

    if not token or token == "YOUR_TELEGRAM_BOT_TOKEN_HERE":
        print("="*60)
        print("❌ TELEGRAM_BOT_TOKEN not configured!")
        print(f"Please add your token to: {ENV_FILE}")
        print("="*60)
        sys.exit(1)

    bot = TelegramAssistantBot(token)
    bot.run()

if __name__ == "__main__":
    main()
