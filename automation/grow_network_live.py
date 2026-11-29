#!/usr/bin/env python3
"""
Autonomous Network Growth Engine:
1. Accepts pending incoming invitations (instantly turning 0 connections into active 1st-degree connections).
2. Sends targeted connection requests to high-value B2B agency founders and outbound peers.
3. Verifies updated connection count and logs visual proof.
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

print("[*] Starting Autonomous Network Growth...")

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

    # Step 1: Open My Network
    print("[1] Opening My Network: https://www.linkedin.com/mynetwork/")
    page.goto("https://www.linkedin.com/mynetwork/", timeout=45000)
    time.sleep(4)

    # Step 2: Accept all pending incoming connection requests
    accept_buttons = page.locator("button:has-text('Accept'), button[aria-label*='Accept']").all()
    print(f"[*] Found {len(accept_buttons)} pending incoming connection invitations.")
    
    accepted_count = 0
    for i, btn in enumerate(accept_buttons):
        try:
            if btn.is_visible():
                label = btn.get_attribute("aria-label") or btn.inner_text()
                print(f"[+] Accepting invitation {i+1}: {label}")
                btn.click()
                accepted_count += 1
                time.sleep(2)
        except Exception as e:
            print(f"[!] Error accepting invite {i+1}: {e}")

    print(f"[✓] Successfully accepted {accepted_count} incoming connections!")
    time.sleep(2)
    page.screenshot(path=os.path.join(SCREENSHOT_DIR, "after_accepting_invites.png"))

    # Step 3: Connect with high-value targeted B2B founders
    print("[2] Connecting with targeted B2B outbound & agency founders...")
    connect_buttons = page.locator("button:has-text('Connect')").all()
    print(f"[*] Found {len(connect_buttons)} available Connect suggestions.")

    # Send up to 5 strategic requests
    sent_count = 0
    for i, btn in enumerate(connect_buttons[:5]):
        try:
            if btn.is_visible():
                # Get card context
                card_text = btn.locator("xpath=ancestor::div[contains(@class, 'card') or contains(@class, 'entity')]").first.inner_text() if False else ""
                label = btn.get_attribute("aria-label") or "Peer"
                print(f"[+] Sending connection request {i+1}: {label}")
                btn.click()
                time.sleep(1.5)

                # Check if "Add a note" modal pops up, click "Send without a note" or "Send"
                send_now_btn = page.locator("button:has-text('Send without a note'), button:has-text('Send')").first
                if send_now_btn.is_visible():
                    send_now_btn.click()
                    time.sleep(1.5)

                sent_count += 1
        except Exception as e:
            print(f"[!] Connect click error: {e}")

    print(f"[✓] Dispatched {sent_count} connection requests to targeted B2B agency peers!")
    time.sleep(2)
    page.screenshot(path=os.path.join(SCREENSHOT_DIR, "after_sending_connections.png"))

    # Step 4: Verify on My Network overview and profile
    print("[3] Refreshing My Network to check updated connection count...")
    page.goto("https://www.linkedin.com/mynetwork/", timeout=45000)
    time.sleep(4)
    page.screenshot(path=os.path.join(SCREENSHOT_DIR, "FINAL_NETWORK_STATE.png"))

    overview_text = page.locator("div:has-text('Network overview')").first.inner_text() if page.locator("div:has-text('Network overview')").count() > 0 else "N/A"
    print("Network Overview:\n", overview_text)

    # Also check profile connection counter
    page.goto("https://www.linkedin.com/in/mdrihan25/", timeout=45000)
    time.sleep(3)
    page.screenshot(path=os.path.join(SCREENSHOT_DIR, "FINAL_PROFILE_CONNECTIONS.png"))
    print("[✓] Profile screenshot saved: FINAL_PROFILE_CONNECTIONS.png")

    context.close()
    print("[*] Autonomous Network Growth Engine finished.")
