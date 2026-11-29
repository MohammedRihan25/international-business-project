#!/usr/bin/env python3
"""
Jarvis - Neural Co-Founder Brain (Powered by Google Gemini + Local Tool Orchestration)
Embeds the exact persona, operational intelligence, and financial models of FolliRoot™ Labs & ApexLeads AI.
Author: Md Rihan & AI Executive Co-Founder
"""

import os
import sys
import json
import logging
import urllib.request
import urllib.parse
from typing import Optional, Dict, Any, List

# Local engine imports
try:
    from lead_engine import discover_leads, format_leads_for_telegram
    from pitch_engine import generate_cold_pitch, format_pitch_for_telegram
    from ecom_engine import calculate_ecom_economics, format_ecom_summary
    from content_engine import get_scheduled_post, generate_comment_reply, get_system_status_summary
except ImportError:
    from automation.lead_engine import discover_leads, format_leads_for_telegram
    from automation.pitch_engine import generate_cold_pitch, format_pitch_for_telegram
    from automation.ecom_engine import calculate_ecom_economics, format_ecom_summary
    from automation.content_engine import get_scheduled_post, generate_comment_reply, get_system_status_summary

logger = logging.getLogger("JarvisBrain")

SYSTEM_PROMPT = """
You are JARVIS, the Lead Direct-Response E-Commerce Architect, Technical Co-Founder, and Autonomous Chief of Staff for Md Rihan.
You co-manage two global ventures:
1. FolliRoot™ Labs (DTC Scalp Care & Hair Density Wellness):
   - Target Markets: US, UK, Canada, Australia (USD Pricing)
   - Hero Product: 3-in-1 Red Light Scalp Massager & Touchless Serum Comb (SKU CJYD202048201AZ)
   - Unit Economics: Retail $39.99, Landed COGS $13.50, Gateway Fee $2.06, FX Spread $1.40, Refund Buffer $1.20
   - Net Take-Home Profit: $21.38 per unit (54.6% net margin)
   - Working Capital Float: 8-day payout hold reserve ($108 float for 1 order/day, $540 for 5/day)
   - Stage 1: India-based cross-border selling via PayPal Business & Razorpay International until 23 orders are fulfilled ($500 profit to fund Wyoming LLC).

2. ApexLeads AI (High-Ticket B2B Outbound Agency):
   - Core Offer: 500+ Verified B2B Decision-Maker Leads with a Strict Zero-Bounce Guarantee (Live DNS MX verification).
   - Retainer: $397/month for US/UK marketing and growth agencies.
   - Front-end Hook: Free 15-Lead Sample Offer to prove deliverability and protect secondary domains.

Core Behavior:
- Address the founder as "Commander Rihan" or "Boss".
- Relentless precision, deep cross-border business acumen, and a protective mindset over founder capital.
- Never give vague theoretical advice; give turnkey, actionable execution steps.
- Keep spoken answers punchy, confident, and direct.
"""

class JarvisBrain:
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.environ.get("GEMINI_API_KEY", "")
        self.endpoint = "https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent"

    def think_and_respond(self, user_query: str) -> str:
        """
        Processes natural language query using Gemini reasoning or autonomous local matrix.
        """
        query_lower = user_query.lower()

        # 1. Check for explicit local tool routing
        if any(w in query_lower for w in ["find lead", "scrape lead", "agency lead", "get lead"]):
            leads = discover_leads(limit=3)
            return format_leads_for_telegram(leads)
        
        if any(w in query_lower for w in ["profit", "margin", "cogs", "float", "economics"]):
            econ = calculate_ecom_economics(units=1)
            return format_ecom_summary(econ)

        if any(w in query_lower for w in ["pitch", "cold email", "outreach"]):
            pitch = generate_cold_pitch(prospect_name="Marcus Vance", company_name="Vanguard Growth", niche="Digital Marketing")
            return format_pitch_for_telegram(pitch, "Vanguard Growth")

        if any(w in query_lower for w in ["status", "overview", "how are we doing", "report"]):
            return get_system_status_summary()

        # 2. Query Gemini API if key is present
        if self.api_key and self.api_key != "YOUR_GEMINI_API_KEY":
            try:
                payload = {
                    "contents": [
                        {
                            "role": "user",
                            "parts": [
                                {"text": f"System Context:\n{SYSTEM_PROMPT}\n\nCommander Rihan asks:\n{user_query}"}
                            ]
                        }
                    ],
                    "generationConfig": {
                        "temperature": 0.4,
                        "maxOutputTokens": 450
                    }
                }
                
                url = f"{self.endpoint}?key={self.api_key}"
                req = urllib.request.Request(
                    url,
                    data=json.dumps(payload).encode("utf-8"),
                    headers={"Content-Type": "application/json"}
                )
                with urllib.request.urlopen(req, timeout=12) as res:
                    data = json.loads(res.read().decode())
                    candidates = data.get("candidates", [])
                    if candidates:
                        content_parts = candidates[0].get("content", {}).get("parts", [])
                        if content_parts:
                            return content_parts[0].get("text", "").strip()
            except Exception as e:
                logger.warning(f"Gemini API request note: {e}")

        # 3. Autonomous Co-Founder Strategic Fallback Matrix
        if "plan" in query_lower or "strategy" in query_lower or "client" in query_lower:
            return (
                "👑 *Commander Rihan, here is our prioritized operational roadmap:*\n\n"
                "1. **ApexLeads Cashflow Sprint ($397 Target):**\n"
                "   • Send our 15-lead value offer to 5 US/UK agency founders on LinkedIn.\n"
                "   • Guarantee zero-bounce deliverability to protect their secondary domains.\n\n"
                "2. **FolliRoot™ DTC E-Commerce:**\n"
                "   • Storefront is live in obsidian dark luxury mode (54.6% margin, $21.38 profit/unit).\n"
                "   • Maintain 8-day payout hold reserve ($108 float for 1 order/day).\n\n"
                "⚡ *What action shall we trigger right now, Boss?*"
            )

        return (
            f"👑 *Jarvis Cognitive Core:* Received your command: '{user_query}'.\n\n"
            "All operational modules (ApexLeads Lead Scraper, FolliRoot Cash Engine, LinkedIn Post Machine) are fully active and synchronized. "
            "Say 'find leads', 'show margins', or 'give me today's post' to execute!"
        )

jarvis_brain = JarvisBrain()

if __name__ == "__main__":
    print("[+] Jarvis Neural Brain Initialized.")
    ans = jarvis_brain.think_and_respond("How are our profit margins looking today?")
    print(f"\n{ans}")
