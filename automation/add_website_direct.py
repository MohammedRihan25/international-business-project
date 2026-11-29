#!/usr/bin/env python3
import os
import sys
import time
from playwright.sync_api import sync_playwright

ENV_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
SCREENSHOT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "debug_screens")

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
website_url = "https://mohammedrihan25.github.io/apexleads-ai/"

print("[*] Starting direct keyboard entry for website...")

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

    page.goto("https://www.linkedin.com/in/mdrihan25/", timeout=45000)
    time.sleep(4)

    # 1. Click Contact info
    print("[1] Opening Contact info...")
    page.locator("a[href*='overlay/contact-info'], a:has-text('Contact info')").first.click()
    time.sleep(2)

    # 2. Click Edit contact info
    print("[2] Opening Edit contact info...")
    page.locator("a[href*='edit/contact-info'], button:has-text('Edit contact info'), a:has-text('Edit contact info')").first.click()
    time.sleep(2)

    # 3. Check if 'Add website' is visible
    add_web = page.locator("button:has-text('Add website')").first
    if add_web.is_visible():
        print("[3] Clicking 'Add website'...")
        add_web.click()
        time.sleep(2)

    # 4. Type URL directly
    print("[4] Typing website URL...")
    # First click directly into any input under Website URL or use active element
    inputs = page.locator("input[type='text']")
    print(f"Total text inputs on page: {inputs.count()}")
    last_input = inputs.last
    last_input.click()
    time.sleep(1)
    last_input.fill(website_url)
    time.sleep(1)

    # Check active element and take screenshot
    page.screenshot(path=os.path.join(SCREENSHOT_DIR, "typed_website_direct.png"))

    # 5. Click Save button
    print("[5] Clicking Save button...")
    save_button = page.locator("button:has-text('Save')").first
    if save_button.is_visible():
        save_button.click()
        time.sleep(5)
        print("[✓] Save clicked successfully!")
    else:
        print("[-] Save button not visible!")

    # 6. Verify by opening contact info again
    print("[6] Verifying saved profile contact info...")
    page.goto("https://www.linkedin.com/in/mdrihan25/", timeout=45000)
    time.sleep(3)
    page.locator("a[href*='overlay/contact-info'], a:has-text('Contact info')").first.click()
    time.sleep(3)
    page.screenshot(path=os.path.join(SCREENSHOT_DIR, "FINAL_WEBSITE_CONFIRMED.png"))
    print("[✓] Saved screenshot: FINAL_WEBSITE_CONFIRMED.png")

    context.close()
    print("[*] Done.")
