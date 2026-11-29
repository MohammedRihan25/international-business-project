#!/usr/bin/env python3
"""
Jarvis - Autonomous LinkedIn Playwright Engine (v1.0 Stealth)
Executes LinkedIn actions safely using persistent browser sessions and human-like typing delays.
Author: Md Rihan & AI Executive Co-Founder
"""

import os
import sys
import time
import random
import logging
from typing import Optional, Dict, Any, List

logger = logging.getLogger("LinkedInEngine")

PROFILE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "linkedin_profile_data")

ENV_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")

def load_env() -> Dict[str, str]:
    env_vars = {}
    if os.path.exists(ENV_FILE):
        try:
            with open(ENV_FILE, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        k, v = line.split("=", 1)
                        env_vars[k.strip()] = v.strip().strip('"').strip("'")
        except Exception:
            pass
    return env_vars

def ensure_profile_dir():
    try:
        os.makedirs(PROFILE_DIR, exist_ok=True)
    except Exception:
        pass

def random_delay(min_sec: float = 1.5, max_sec: float = 3.5):
    time.sleep(random.uniform(min_sec, max_sec))

class LinkedInPlaywrightEngine:
    def __init__(self, headless: bool = True):
        self.headless = headless
        self.profile_dir = PROFILE_DIR

    def _get_context(self, p, headless: Optional[bool] = None):
        ensure_profile_dir()
        is_headless = self.headless if headless is None else headless
        context = p.chromium.launch_persistent_context(
            user_data_dir=self.profile_dir,
            headless=is_headless,
            channel="chrome", # Uses real installed Chrome if available, falls back to chromium
            viewport={"width": 1280, "height": 800},
            args=[
                "--disable-blink-features=AutomationControlled",
                "--no-sandbox"
            ]
        )
        li_at = os.environ.get("LINKEDIN_LI_AT")
        if not li_at:
            env = load_env()
            li_at = env.get("LINKEDIN_LI_AT")
        if li_at:
            try:
                context.add_cookies([
                    {
                        "name": "li_at",
                        "value": li_at.strip(),
                        "domain": ".linkedin.com",
                        "path": "/",
                        "httpOnly": True,
                        "secure": True,
                        "sameSite": "None"
                    },
                    {
                        "name": "li_at",
                        "value": li_at.strip(),
                        "domain": ".www.linkedin.com",
                        "path": "/",
                        "httpOnly": True,
                        "secure": True,
                        "sameSite": "None"
                    }
                ])
            except Exception as e:
                logger.warning(f"Error adding li_at cookie: {e}")
        return context

    def interactive_login_setup(self):
        """
        Launches a visible browser window so the founder can log in to LinkedIn once.
        Cookies and session tokens persist in linkedin_profile_data/ indefinitely.
        """
        try:
            from playwright.sync_api import sync_playwright
            print("\n[+] Launching visible browser for LinkedIn setup...")
            print("[+] Please log in to your LinkedIn account in the browser window.")
            print("[+] Once your feed appears, return here and press Enter.\n")
            
            with sync_playwright() as p:
                context = p.chromium.launch_persistent_context(
                    user_data_dir=self.profile_dir,
                    headless=False,
                    viewport={"width": 1280, "height": 800}
                )
                page = context.new_page()
                page.goto("https://www.linkedin.com/login", timeout=60000)
                
                input("[PRESS ENTER ONCE LOGGED IN TO SAVE SESSION] >> ")
                print("[+] Session saved successfully in: linkedin_profile_data/")
                context.close()
            return True
        except Exception as e:
            logger.error(f"Login setup error: {e}")
            return False

    def is_logged_in(self) -> bool:
        """Verifies if the saved persistent session is active."""
        try:
            from playwright.sync_api import sync_playwright
            with sync_playwright() as p:
                context = self._get_context(p, headless=True)
                page = context.new_page()
                page.goto("https://www.linkedin.com/feed/", timeout=30000)
                random_delay(2, 4)
                
                # Check for feed indicator or login form
                current_url = page.url
                context.close()
                return "feed" in current_url or "checkpoint" not in current_url
        except Exception as e:
            logger.warning(f"Session check warning: {e}")
            return False

    def publish_post(self, content: str) -> Dict[str, Any]:
        """Publishes an authority post to the user's LinkedIn feed."""
        try:
            from playwright.sync_api import sync_playwright
            with sync_playwright() as p:
                context = self._get_context(p, headless=self.headless)
                page = context.new_page()
                logger.info("Opening LinkedIn feed...")
                page.goto("https://www.linkedin.com/feed/", timeout=45000)
                random_delay(3, 5)

                # Click "Start a post" button
                start_post_selector = "button:has-text('Start a post'), div.share-box-feed-entry__top-bar button"
                page.wait_for_selector(start_post_selector, timeout=15000)
                page.click(start_post_selector)
                random_delay(2, 3)

                # Locate editor area
                editor_selector = "div[role='textbox'], div.ql-editor"
                page.wait_for_selector(editor_selector, timeout=10000)
                page.click(editor_selector)
                
                # Human-like typing with random jitter
                logger.info("Typing post content with human-like jitter...")
                page.keyboard.type(content, delay=15)
                random_delay(2, 4)

                # Click Post button
                post_button = "button:has-text('Post'), button.share-actions__primary-action"
                page.wait_for_selector(post_button, timeout=10000)
                page.click(post_button)
                random_delay(4, 6)

                context.close()
                return {"success": True, "message": "Post published to LinkedIn successfully!"}
        except Exception as e:
            logger.error(f"Failed to publish post: {e}")
            return {"success": False, "error": str(e)}

    def send_connection_request(self, profile_url: str, note: Optional[str] = None) -> Dict[str, Any]:
        """Navigates to a profile and sends a personalized connection invite."""
        try:
            from playwright.sync_api import sync_playwright
            with sync_playwright() as p:
                context = self._get_context(p, headless=self.headless)
                page = context.new_page()
                logger.info(f"Navigating to prospect: {profile_url}")
                page.goto(profile_url, timeout=45000)
                random_delay(4, 7)

                # Find Connect button (either direct or under 'More')
                connect_btn = "button:has-text('Connect'), button[aria-label*='Invite']"
                if page.is_visible(connect_btn):
                    page.click(connect_btn)
                else:
                    more_btn = "button:has-text('More'), button[aria-label*='More actions']"
                    if page.is_visible(more_btn):
                        page.click(more_btn)
                        random_delay(1, 2)
                        page.click("div[role='button']:has-text('Connect'), span:has-text('Connect')")
                
                random_delay(2, 3)

                # Add note if modal appears and note provided
                if note and page.is_visible("button:has-text('Add a note')"):
                    page.click("button:has-text('Add a note')")
                    random_delay(1, 2)
                    page.fill("textarea[name='message'], textarea", note[:300]) # LinkedIn 300 char limit
                    random_delay(1, 2)
                
                # Click Send
                send_btn = "button:has-text('Send'), button:has-text('Send invitation')"
                if page.is_visible(send_btn):
                    page.click(send_btn)
                    random_delay(3, 4)

                context.close()
                return {"success": True, "message": f"Connection request sent to {profile_url}"}
        except Exception as e:
            logger.error(f"Failed to send connection request: {e}")
            return {"success": False, "error": str(e)}

    def reply_to_comment(self, post_url: str, reply_text: str) -> Dict[str, Any]:
        """Automatically navigates to a LinkedIn post and replies to the top comment."""
        try:
            from playwright.sync_api import sync_playwright
            with sync_playwright() as p:
                context = self._get_context(p, headless=self.headless)
                page = context.new_page()
                logger.info(f"Opening LinkedIn post: {post_url}")
                page.goto(post_url, timeout=45000)
                random_delay(4, 6)

                reply_selector = "button[aria-label*='Reply'], button:has-text('Reply'), button[aria-label*='Comment']"
                try:
                    if page.is_visible(reply_selector):
                        page.click(reply_selector)
                        random_delay(1, 2)
                except Exception:
                    pass

                editor = None
                for sel in ["div.ql-editor", "div[role='textbox']", "div.editor-content", "p"]:
                    try:
                        if page.is_visible(sel):
                            editor = sel
                            break
                    except Exception:
                        continue

                if not editor:
                    editor = "div[role='textbox']"
                    page.wait_for_selector(editor, timeout=12000)

                page.click(editor)
                page.keyboard.type(reply_text, delay=20)
                random_delay(2, 4)

                submit_btn = "button.comments-comment-box__submit-button, button:has-text('Reply'), button:has-text('Comment')"
                page.wait_for_selector(submit_btn, timeout=10000)
                page.click(submit_btn)
                random_delay(4, 6)

                context.close()
                return {"success": True, "message": "Reply posted to LinkedIn comment successfully!"}
        except Exception as e:
            logger.error(f"Failed to post comment reply: {e}")
            return {"success": False, "error": str(e)}

    def update_profile_intro_and_link(self, custom_url: str, custom_text: str) -> Dict[str, Any]:
        """Automatically updates LinkedIn custom button link on the founder's profile."""
        try:
            from playwright.sync_api import sync_playwright
            with sync_playwright() as p:
                context = self._get_context(p, headless=self.headless)
                page = context.new_page()
                logger.info("Opening LinkedIn profile edit intro...")
                page.goto("https://www.linkedin.com/in/me/overlay/edit/intro/", timeout=45000)
                random_delay(3, 5)

                link_radio = "input[value='LINK'], label:has-text('Link')"
                if page.is_visible(link_radio):
                    page.click(link_radio)
                    random_delay(1, 2)

                url_input = "input[name='customWebsiteUrl'], input[aria-label*='URL'], input[placeholder*='http']"
                if page.is_visible(url_input):
                    page.fill(url_input, custom_url)
                    random_delay(1, 2)

                text_input = "input[name='customWebsiteText'], input[aria-label*='Text'], input[placeholder*='text']"
                if page.is_visible(text_input):
                    page.fill(text_input, custom_text)
                    random_delay(1, 2)

                save_btn = "button:has-text('Save'), button.artdeco-button--primary"
                if page.is_visible(save_btn):
                    page.click(save_btn)
                    random_delay(3, 5)

                context.close()
                return {"success": True, "message": f"Custom button updated to '{custom_text}' ({custom_url})"}
        except Exception as e:
            logger.error(f"Failed to update profile custom button: {e}")
            return {"success": False, "error": str(e)}

linkedin_engine = LinkedInPlaywrightEngine(headless=True)

if __name__ == "__main__":
    print("[+] LinkedIn Engine loaded.")
    if len(sys.argv) > 1 and sys.argv[1] == "setup":
        linkedin_engine.interactive_login_setup()
    else:
        print("[+] Run 'python linkedin_engine.py setup' to log in once to LinkedIn.")
