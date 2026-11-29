#!/usr/bin/env python3
"""
ApexLeads AI - High-Converting Outbound Pitch & Sequence Drafter
Author: Md Rihan & AI Executive Co-Founder
"""

from typing import Dict, Any

def generate_cold_pitch(
    prospect_name: str = "Founder",
    company_name: str = "your agency",
    niche: str = "B2B Outbound",
    city: str = "US"
) -> Dict[str, str]:
    """
    Generates a full 2-step cold email sequence + LinkedIn DM 
    with zero spam triggers and high deliverability.
    """
    first_name = prospect_name.split()[0] if prospect_name else "there"
    
    email_1_subject = f"15 free verified leads for {company_name}?"
    email_1_body = (
        f"Hey {first_name},\n\n"
        f"Loved {company_name}'s recent work in {niche} across {city}—really clean execution.\n\n"
        f"Quick question: are you guys currently taking on new clients for your {niche} offers next month?\n\n"
        "We built an autonomous intelligence pipeline at ApexLeads AI that scrapes decision-makers and runs live DNS MX-record checks to guarantee a strict 0% bounce rate.\n\n"
        f"I put together a pilot batch of 15 verified decision-maker leads in your exact ICP (including emails, LinkedIn profiles, and custom hooks).\n\n"
        "Mind if I send the Google Sheet over? 100% free, no call or credit card required.\n\n"
        "Best,\n"
        "Md Rihan\n"
        "Founder, ApexLeads AI"
    )

    email_2_subject = f"Re: 15 free verified leads for {company_name}?"
    email_2_body = (
        f"Hey {first_name} — quick bump on this.\n\n"
        "I know secondary domain burnout is the #1 headache for agencies running cold outbound right now. "
        "The 15-lead sample sheet is already verified and ready to review.\n\n"
        "Should I drop the link here, or is this not on your radar right now?\n\n"
        "— Rihan"
    )

    linkedin_dm = (
        f"Hey {first_name}, saw your work with {company_name} in {niche}. "
        "Curated a sample list of 15 verified, zero-bounce agency decision-makers for your team. "
        "Free to check it out if you're exploring outbound pipeline expansion?"
    )

    return {
        "email_1_subject": email_1_subject,
        "email_1_body": email_1_body,
        "email_2_subject": email_2_subject,
        "email_2_body": email_2_body,
        "linkedin_dm": linkedin_dm
    }

def format_pitch_for_telegram(pitch: Dict[str, str], company_name: str) -> str:
    msg = f"✉️ *ApexLeads AI — Outreach Campaign ({company_name})*\n"
    msg += "━━━━━━━━━━━━━━━━━━━━━\n\n"
    msg += f"📧 *Email #1 (Initial Value Hook)*\n"
    msg += f"*Subject:* `{pitch['email_1_subject']}`\n\n"
    msg += f"{pitch['email_1_body']}\n\n"
    msg += "━━━━━━━━━━━━━━━━━━━━━\n"
    msg += f"⏳ *Email #2 (Bump — 48h Later)*\n"
    msg += f"{pitch['email_2_body']}\n\n"
    msg += "━━━━━━━━━━━━━━━━━━━━━\n"
    msg += f"💬 *LinkedIn DM Alternative:*\n"
    msg += f"_{pitch['linkedin_dm']}_\n"
    return msg

if __name__ == "__main__":
    p = generate_cold_pitch("Oliver Sterling", "Nexus Media", "Performance Marketing", "London")
    print(format_pitch_for_telegram(p, "Nexus Media"))
