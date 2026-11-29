#!/usr/bin/env python3
"""
Jarvis - Autopilot Background Supervisor
Runs daily scheduled workflows and queues actions for Commander Rihan's confirmation.
Author: Md Rihan & AI Executive Co-Founder
"""

import os
import sys
import time
import logging
from typing import Dict, Any

try:
    from approval_queue import approval_queue, format_confirmation_card, get_confirmation_keyboard
    from lead_engine import discover_leads
    from content_engine import get_scheduled_post
    from pitch_engine import generate_cold_pitch
except ImportError:
    from automation.approval_queue import approval_queue, format_confirmation_card, get_confirmation_keyboard
    from automation.lead_engine import discover_leads
    from automation.content_engine import get_scheduled_post
    from automation.pitch_engine import generate_cold_pitch

logger = logging.getLogger("AutopilotSupervisor")

def trigger_daily_linkedin_post_task() -> Dict[str, Any]:
    """Generates today's authority post and queues it for Telegram confirmation."""
    draft = get_scheduled_post()
    task = approval_queue.create_task(
        task_type="POST_LINKEDIN",
        title="Publish Daily LinkedIn Authority Post",
        summary=f"**Topic:** {draft['topic']}\n\n```\n{draft['post'][:250]}...\n```",
        payload={"content": draft["post"], "topic": draft["topic"]}
    )
    return task

def trigger_prospect_outreach_task() -> Dict[str, Any]:
    """Discovers a verified agency founder and queues outreach for Telegram confirmation."""
    leads = discover_leads(niche="Digital Marketing Agency", location="United States", limit=1)
    if not leads:
        return {}
    lead = leads[0]
    pitch = generate_cold_pitch(
        prospect_name=lead["decision_maker"],
        company_name=lead["company"],
        niche=lead["niche"],
        city=lead["city"]
    )
    
    summary = (
        f"**Target:** {lead['decision_maker']} ({lead['title']})\n"
        f"**Company:** {lead['company']} ({lead['city']}, {lead['country']})\n"
        f"**Email:** `{lead['email']}` ({lead['status']})\n\n"
        f"**Proposed DM Note:**\n_{pitch['linkedin_dm']}_"
    )
    
    task = approval_queue.create_task(
        task_type="CONNECT_PROSPECT",
        title=f"Send Connection & 15-Lead Value Pitch to {lead['company']}",
        summary=summary,
        payload={
            "profile_url": lead["website"],
            "note": pitch["linkedin_dm"],
            "email": lead["email"],
            "decision_maker": lead["decision_maker"]
        }
    )
    return task

if __name__ == "__main__":
    print("[+] Autopilot Supervisor initialized.")
    t1 = trigger_daily_linkedin_post_task()
    print(f"[+] Queued Post Task: {t1['id']}")
    t2 = trigger_prospect_outreach_task()
    print(f"[+] Queued Outreach Task: {t2['id']}")
