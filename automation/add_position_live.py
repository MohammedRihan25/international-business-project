#!/usr/bin/env python3
"""
Adds official Position: Founder & Head of Outbound Architecture @ ApexLeads AI
to Md Rihan's LinkedIn profile.
"""

import os
import sys
import time
from playwright.sync_api import sync_playwright

ENV_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
SCREENSHOT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "debug_screens")
os.makedirs(SCREENSHOT_DIR, exist_ok=True)

def load_env():
    env_vars = {}
    with open(ENV_FILE, "r", encoding="utf-8") as f:
        for line in f:
            if "=" in line:
                k, v = line.strip().split("=", 1)
                env_vars[k.strip()] = v.strip().strip('"').strip("'")
    return env_vars

env = load_env()
li_at = env.get("LINKEDIN_LI_AT")
profile_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "linkedin_profile_data")

title_val = "Founder & Head of Outbound Architecture"
org_val = "ApexLeads AI"
location_val = "Bengaluru, Karnataka, India"
highlights_val = (
    "At ApexLeads AI, we build turnkey outbound pipeline infrastructure for B2B Agencies, SaaS, and High-Ticket Services across the US, UK, and Canada.\n\n"
    "Key Outcomes & Systems Delivered:\n"
    "• 500 Verified Decision-Maker Leads (Direct CEO, Founder, VP/Director emails verified with live DNS & MX record handshakes)\n"
    "• 3 Tailored Cold Email Sequences engineered with high-converting pattern-interrupt hooks\n"
    "• Zero-Bounce Guarantee (<3% bounce rate with 2-for-1 replacement on any invalid contacts)\n"
    "• Outbound Infrastructure Stack: Clay, Smartlead, Instantly, Apollo, DNS SPF/DKIM/DMARC deliverability setup"
)

print("[*] Starting automated Experience Position creation...")

with sync_playwright() as p:
    context = p.chromium.launch_persistent_context(
        user_data_dir=profile_dir,
        headless=True,
        channel="chrome",
        viewport={"width": 1280, "height": 900}
    )
    context.add_cookies([
        {"name": "li_at", "value": li_at, "domain": ".linkedin.com", "path": "/", "httpOnly": True, "secure": True, "sameSite": "None"}
    ])
    page = context.new_page()

    # Navigate directly to the form URL
    print("[1] Opening Add Position form: https://www.linkedin.com/in/mdrihan25/edit/forms/position/new/")
    page.goto("https://www.linkedin.com/in/mdrihan25/edit/forms/position/new/", timeout=45000)
    time.sleep(4)

    # 1. Fill Job Title
    print(f"[2] Filling Job Title: {title_val}")
    title_input = page.locator("input[placeholder*='Product Manager'], input[aria-label*='Job title'], input[id*='title']").first
    if not title_input.is_visible():
        title_input = page.locator("div.artdeco-modal input[type='text'], [role='dialog'] input[type='text']").first
    title_input.click()
    title_input.fill(title_val)
    time.sleep(1)

    # 2. Fill Organization
    print(f"[3] Filling Organization: {org_val}")
    org_input = page.locator("input[placeholder*='Microsoft'], input[aria-label*='Organization'], input[id*='company']").first
    if not org_input.is_visible():
        # Fallback to second text input
        org_input = page.locator("div.artdeco-modal input[type='text'], [role='dialog'] input[type='text']").nth(1)
    org_input.click()
    org_input.fill(org_val)
    time.sleep(1)

    # 3. Fill Location
    print(f"[4] Filling Location: {location_val}")
    loc_input = page.locator("input[placeholder*='City or region'], input[aria-label*='Location'], input[id*='location']").first
    if loc_input.is_visible():
        loc_input.click()
        loc_input.fill(location_val)
        time.sleep(1)

    # 4. Select Location Type -> Remote
    print("[5] Selecting Location Type -> Remote...")
    loc_type_select = page.locator("select").filter(has_text="Remote").first
    if not loc_type_select.is_visible():
        loc_type_select = page.locator("select[id*='locationType'], select[aria-label*='Location type']").first
    if loc_type_select.is_visible():
        try:
            loc_type_select.select_option(label="Remote")
        except Exception as e:
            print("Location type select error:", e)

    # 5. Select Employment Type -> Self-employed
    print("[6] Selecting Employment Type -> Self-employed...")
    emp_type_select = page.locator("select").filter(has_text="Self-employed").first
    if not emp_type_select.is_visible():
        emp_type_select = page.locator("select[id*='employmentType'], select[aria-label*='Employment type']").first
    if emp_type_select.is_visible():
        try:
            emp_type_select.select_option(label="Self-employed")
        except Exception as e:
            print("Employment type select error:", e)

    # 6. Fill Highlights / Description
    print("[7] Filling Highlights / Description...")
    desc_input = page.locator("textarea, div[role='textbox']").first
    if desc_input.is_visible():
        desc_input.click()
        desc_input.fill(highlights_val)
        time.sleep(1)

    page.screenshot(path=os.path.join(SCREENSHOT_DIR, "position_form_filled.png"))
    print("[+] Form filled screenshot saved: position_form_filled.png")

    # 7. Click Save
    print("[8] Clicking Save button...")
    save_btn = page.locator("button:has-text('Save'), button.artdeco-button--primary").last
    if save_btn.is_visible():
        save_btn.click()
        time.sleep(6)
        print("[✓] Save clicked! Waiting for LinkedIn to persist...")
        page.screenshot(path=os.path.join(SCREENSHOT_DIR, "after_position_save.png"))

    # 8. Check if skills prompt or next step modal appears
    skills_skip_or_save = page.locator("button:has-text('Save'), button:has-text('Done'), button:has-text('Skip'), button:has-text('Not now')").first
    if skills_skip_or_save.is_visible():
        print(f"[+] Dismissing intermediate prompt ({skills_skip_or_save.inner_text()})...")
        skills_skip_or_save.click()
        time.sleep(3)

    # 9. Verify on Profile page
    print("[9] Navigating to profile to verify Experience section...")
    page.goto("https://www.linkedin.com/in/mdrihan25/", timeout=45000)
    time.sleep(4)
    page.screenshot(path=os.path.join(SCREENSHOT_DIR, "PROFILE_WITH_EXPERIENCE_SECTION.png"))

    body = page.inner_text("body")
    print("Does profile contain 'Founder & Head of Outbound Architecture'?:", "Founder & Head of Outbound Architecture" in body)
    print("Does profile contain 'ApexLeads AI'?:", "ApexLeads AI" in body)

    context.close()
    print("[✓] Experience Position creation finished successfully!")
