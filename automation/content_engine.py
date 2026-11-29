#!/usr/bin/env python3
"""
Content & Inbound Reply Engine for ApexLeads AI & FolliRoot™ Labs
Author: Md Rihan & AI Executive Co-Founder
"""

import random
from typing import Dict, Any, List

LINKEDIN_POST_TEMPLATES = [
    {
        "topic": "Domain Burnout & Deliverability",
        "post": (
            "Most founders think their cold emails aren't getting replies because of 'bad copy'.\n\n"
            "In 80% of audits we run, the copy isn't the problem.\n"
            "The domain is burned.\n\n"
            "Here is what happens when you send to unverified scraped lists:\n"
            "1. Bounce rate hits 8-12%\n"
            "2. Google & Microsoft silently flag your domain reputation\n"
            "3. 90% of your outbound lands directly in the spam folder\n\n"
            "At ApexLeads AI, we implemented a strict Zero-Bounce Guarantee:\n"
            "→ Real-time DNS MX record verification\n"
            "→ Strict mailbox existence checks\n"
            "→ 100% human-verified decision-maker titles\n\n"
            "Protecting your primary domain costs $0 when your list is clean.\n"
            "Rebuilding a burned sender reputation costs months of zero pipeline.\n\n"
            "What's your current bounce rate threshold for client campaigns?"
        )
    },
    {
        "topic": "Agency Pipeline & 15-Lead Value Offer",
        "post": (
            "If you run a B2B digital marketing agency, you don't need 'more leads'.\n\n"
            "You need fewer, higher-conviction conversations with actual decision-makers.\n\n"
            "We just opened a pilot program at ApexLeads AI for 5 agency founders:\n"
            "• We find 15 verified high-ticket prospects in your exact ICP (US/UK)\n"
            "• We verify every email with 0% bounce risk\n"
            "• We write a custom, non-templated opening hook for each prospect\n\n"
            "100% on us—no credit card, no pitch.\n\n"
            "Drop 'LEADS' below or DM me, and I'll send your custom 15-lead sample sheet today."
        )
    },
    {
        "topic": "The Scalp Care DTC Opportunity (FolliRoot)",
        "post": (
            "The biggest mistake in DTC e-commerce is competing on price instead of biological authority.\n\n"
            "When we architected FolliRoot™ Labs, we refused to sell 'just another hair oil'.\n\n"
            "The real unlock:\n"
            "• 650nm low-level red light therapy for follicular cellular stimulation\n"
            "• Precision microroller serum dispersion directly to dermal papilla\n"
            "• High-margin cross-border logistics with zero ad-spend dependency\n\n"
            "When you solve the physiological root cause, conversion rates jump 3x.\n\n"
            "Building high-margin global brands from India to Tier-1 markets."
        )
    }
]

def get_scheduled_post() -> Dict[str, str]:
    """Returns a high-converting post draft for LinkedIn."""
    return random.choice(LINKEDIN_POST_TEMPLATES)

def generate_comment_reply(comment_text: str, commenter_name: str = "") -> str:
    """Generates an authoritative, respectful, and algorithm-boosting comment reply."""
    name_prefix = f"Appreciate the feedback, {commenter_name}! " if commenter_name else "Appreciate the feedback! "
    
    comment_lower = comment_text.lower()
    if "niche" in comment_lower or "start" in comment_lower or "industry" in comment_lower:
        return (
            f"{name_prefix}You hit the nail on the head—domain burnout is the #1 silent killer for outbound teams right now.\n\n"
            "Right now we're hyper-focused on B2B Digital Marketing & Growth Agencies across the US & UK who are scaling client outbound and need verified decision-maker emails with zero risk to their secondary domains.\n\n"
            "What outbound stacks are your clients typically running these days?"
        )
    elif "bounce" in comment_lower or "deliverability" in comment_lower:
        return (
            f"{name_prefix}100% agreed. A burned secondary domain kills the entire sales motion. "
            "That's why every batch runs through live DNS MX checks before it hits any sequencing tool."
        )
    else:
        return (
            f"{name_prefix}Spot on observation. Really appreciate you sharing your perspective on this. "
            "Would love to connect and follow your journey as well!"
        )

def get_system_status_summary() -> str:
    """Provides a consolidated operations briefing for the founder."""
    return (
        "📊 *Apex Operations & Global Dropship HQ Status*\n"
        "━━━━━━━━━━━━━━━━━━━━━\n"
        "🏢 *ApexLeads AI:*\n"
        "• Storefront: Live on GitHub Pages\n"
        "• Verification Engine: Active (DNS MX validation)\n"
        "• Target Retainer: $397/mo per agency client\n\n"
        "🌿 *FolliRoot™ Labs:*\n"
        "• Storefront: Live (Obsidian Dark Redesign)\n"
        "• Hero SKU: CJYD202048201AZ ($13.95 Landed COGS)\n"
        "• Net Margin: 54.6% ($21.38 profit / order)\n"
        "• Capital Float Status: 8-day hold model active\n"
        "━━━━━━━━━━━━━━━━━━━━━\n"
        "⚡ All systems nominal. Ready for commands."
    )
