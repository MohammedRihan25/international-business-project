#!/usr/bin/env python3
"""
Jarvis - Human-in-the-Loop Approval Queue System
Author: Md Rihan & AI Executive Co-Founder
"""

import os
import time
import json
from typing import Dict, Any, List, Optional

QUEUE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tasks_queue.json")

class ApprovalQueue:
    def __init__(self):
        self.tasks: Dict[str, Dict[str, Any]] = self._load()

    def _load(self) -> Dict[str, Dict[str, Any]]:
        if os.path.exists(QUEUE_FILE):
            try:
                with open(QUEUE_FILE, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                return {}
        return {}

    def _save(self):
        try:
            with open(QUEUE_FILE, "w", encoding="utf-8") as f:
                json.dump(self.tasks, f, indent=2)
        except Exception as e:
            print(f"[!] Warning saving queue: {e}")

    def create_task(self, task_type: str, title: str, summary: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Creates a pending task waiting for Commander confirmation."""
        task_id = f"ACT-{int(time.time() * 1000) % 1000000}"
        task = {
            "id": task_id,
            "type": task_type,
            "title": title,
            "summary": summary,
            "payload": payload,
            "status": "PENDING", # PENDING, APPROVED, REJECTED, EXECUTED, FAILED
            "created_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            "result": None
        }
        self.tasks[task_id] = task
        self._save()
        return task

    def get_pending(self) -> List[Dict[str, Any]]:
        return [t for t in self.tasks.values() if t.get("status") == "PENDING"]

    def get_task(self, task_id: str) -> Optional[Dict[str, Any]]:
        return self.tasks.get(task_id)

    def set_status(self, task_id: str, status: str, result: Optional[str] = None):
        if task_id in self.tasks:
            self.tasks[task_id]["status"] = status
            if result:
                self.tasks[task_id]["result"] = result
            self._save()

def format_confirmation_card(task: Dict[str, Any]) -> str:
    """Formats an executive confirmation card for Telegram."""
    msg = f"🚨 *CONFIRMATION REQUIRED [{task['id']}]*\n"
    msg += "━━━━━━━━━━━━━━━━━━━━━\n"
    msg += f"📋 *Action:* `{task['title']}`\n"
    msg += f"🕒 *Time:* {task['created_at']}\n\n"
    msg += f"📝 *Details & Proposed Content:*\n{task['summary']}\n\n"
    msg += "━━━━━━━━━━━━━━━━━━━━━\n"
    msg += "⚡ *Autonomous Co-Pilot is paused.* Tap an action below to proceed:"
    return msg

def get_confirmation_keyboard(task_id: str) -> Dict[str, Any]:
    return {
        "inline_keyboard": [
            [
                {"text": "✅ Approve & Execute", "callback_data": f"approve_{task_id}"},
                {"text": "❌ Reject & Dismiss", "callback_data": f"reject_{task_id}"}
            ]
        ]
    }

approval_queue = ApprovalQueue()

if __name__ == "__main__":
    t = approval_queue.create_task(
        task_type="POST_LINKEDIN",
        title="Publish Daily LinkedIn Authority Post",
        summary="Topic: Zero-Bounce Guarantee for B2B Agencies",
        payload={"content": "Sample post content..."}
    )
    print(format_confirmation_card(t))
