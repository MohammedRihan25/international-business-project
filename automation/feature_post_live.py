#!/usr/bin/env python3
"""
Features the high-converting ApexLeads AI launch post to the top of Md Rihan's LinkedIn profile.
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
post_url = "https://www.linkedin.com/feed/update/urn:li:ugcPost:7532098173046018048/"

print("[*] Featuring post on profile...")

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

    page.goto(post_url, timeout=45000)
    time.sleep(4)

    # 1. Open control menu
    print("[1] Opening post control menu...")
    menu_btn = page.locator("button[aria-label='Open control menu for post by Md Rihan']").first
    menu_btn.click()
    time.sleep(2)

    # 2. Click "Feature on top of my profile"
    print("[2] Clicking 'Feature on top of my profile'...")
    feature_btn = page.locator("div, li, span, button").filter(has_text="Feature on top of my profile").last
    feature_btn.click()
    time.sleep(3)

    page.screenshot(path=os.path.join(SCREENSHOT_DIR, "after_feature_click.png"))

    # Check for confirmation modal button like "Feature" or "Done"
    confirm_btn = page.locator("button:has-text('Feature'), button:has-text('Done'), button:has-text('Save')").first
    if confirm_btn.is_visible():
        print(f"[3] Clicking confirmation button ({confirm_btn.inner_text()})...")
        confirm_btn.click()
        time.sleep(3)

    # 3. Verify on profile page
    print("[4] Navigating to profile to verify Featured section...")
    page.goto("https://www.linkedin.com/in/mdrihan25/", timeout=45000)
    time.sleep(4)
    page.screenshot(path=os.path.join(SCREENSHOT_DIR, "PROFILE_WITH_FEATURED_SECTION.png"))

    # Check if 'Featured' is in page text
    body = page.inner_text("body")
    print("Is 'Featured' on profile now?:", "Featured" in body)

    context.close()
    print("[✓] Feature post automation complete.")
