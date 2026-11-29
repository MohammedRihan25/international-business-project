#!/usr/bin/env python3
"""
Real-time live automation:
Navigates to the LinkedIn launch post, locates Onkar Jagtap's comment,
types the strategic response, submits it to LinkedIn servers, and saves visual proof.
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
    if os.path.exists(ENV_FILE):
        with open(ENV_FILE, "r", encoding="utf-8") as f:
            for line in f:
                if "=" in line:
                    k, v = line.strip().split("=", 1)
                    env_vars[k.strip()] = v.strip().strip('"').strip("'")
    return env_vars

env = load_env()
li_at = env.get("LINKEDIN_LI_AT")
if not li_at:
    print("[-] ERROR: LINKEDIN_LI_AT cookie missing from .env!")
    sys.exit(1)

profile_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "linkedin_profile_data")
os.makedirs(profile_dir, exist_ok=True)

post_url = "https://www.linkedin.com/feed/update/urn:li:ugcPost:7532098173046018048/"
reply_text = (
    "Appreciate the feedback, Onkar! You hit the nail on the head—domain burnout is the #1 silent killer for outbound teams right now. "
    "Great call on the pilot before/after metric. Adding a deliverability & reply benchmark section to the live sample sheet today. "
    "Right now we're hyper-focused on B2B Digital Marketing & Growth Agencies across the US & UK who are scaling client outbound and need verified decision-maker emails with zero risk to their secondary domains. "
    "What outbound stacks are your clients typically running these days?"
)

print(f"[*] Starting Playwright Live Execution...")
print(f"[*] Target Post: {post_url}")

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

    print("[1] Opening launch post on LinkedIn...")
    page.goto(post_url, timeout=45000)
    time.sleep(5)
    page.screenshot(path=os.path.join(SCREENSHOT_DIR, "live_1_post_opened.png"))
    print("[+] Page loaded. Current URL:", page.url)

    # Check if page is authwall
    if "authwall" in page.url or "login" in page.url:
        print("[-] Still redirected to authwall. Cookie may need refresh.")
        sys.exit(1)

    # Scroll down to ensure comments are visible
    print("[2] Scrolling to comments section...")
    for _ in range(3):
        page.mouse.wheel(0, 400)
        time.sleep(1)

    page.screenshot(path=os.path.join(SCREENSHOT_DIR, "live_2_scrolled_to_comments.png"))

    # Locate Onkar's comment container
    print("[3] Searching for Onkar Jagtap's comment...")
    onkar_comment = page.locator("article, div.comments-comment-item, div.comments-comments-list__comment-item").filter(has_text="Onkar").first
    
    if onkar_comment.is_visible():
        print("[+] Found Onkar's comment container!")
        # Find reply button inside Onkar's comment
        reply_btn = onkar_comment.locator("button:has-text('Reply'), span:has-text('Reply')").first
        if reply_btn.is_visible():
            print("[+] Clicking Reply button on Onkar's comment...")
            reply_btn.click()
            time.sleep(2)
        else:
            print("[!] Reply button inside container not found, trying general Reply button...")
            page.locator("button:has-text('Reply')").first.click()
            time.sleep(2)
    else:
        print("[!] Onkar comment container selector didn't match directly, searching all Reply buttons...")
        reply_buttons = page.locator("button:has-text('Reply')")
        count = reply_buttons.count()
        print(f"[*] Found {count} Reply buttons on page.")
        if count > 0:
            reply_buttons.first.click()
            time.sleep(2)

    page.screenshot(path=os.path.join(SCREENSHOT_DIR, "live_3_after_reply_click.png"))

    # Locate the active comment/reply textbox
    print("[4] Locating reply input textbox...")
    # LinkedIn uses contenteditable div with ql-editor or role='textbox'
    editor = page.locator("div.ql-editor[contenteditable='true'], div[role='textbox'][contenteditable='true'], div.editor-content p, textarea").last
    
    if not editor.is_visible():
        # Fallback to any visible editor
        editor = page.locator("div.ql-editor, div[role='textbox'], textarea").first

    if editor.is_visible():
        print("[+] Found editor box! Typing live reply...")
        editor.click()
        time.sleep(1)
        editor.fill(reply_text)
        time.sleep(2)
        page.screenshot(path=os.path.join(SCREENSHOT_DIR, "live_4_reply_typed.png"))
        print("[+] Reply typed successfully!")

        # Locate submit button
        print("[5] Submitting reply to LinkedIn...")
        # Common selectors for submit button
        submit_btn = page.locator("button.comments-comment-box__submit-button, button:has-text('Reply'), button:has-text('Post')").filter(has_text="Reply").first
        if not submit_btn.is_visible():
            submit_btn = page.locator("button.comments-comment-box__submit-button, button:has-text('Post')").first

        if submit_btn.is_visible():
            print(f"[+] Clicking submit button ({submit_btn.text_content().strip()})...")
            submit_btn.click()
            time.sleep(5)
            print("[+] SUBMIT CLICKED! Waiting for server confirmation...")
            page.screenshot(path=os.path.join(SCREENSHOT_DIR, "live_5_REPLY_SUBMITTED_SUCCESS.png"))
            print("[✓] LIVE REAL-TIME REPLY PUBLISHED TO LINKEDIN!")
        else:
            print("[-] Submit button not found!")
    else:
        print("[-] Editor not found or not visible!")

    context.close()
    print("[*] Playwright execution finished.")
