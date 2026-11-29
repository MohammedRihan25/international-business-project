#!/usr/bin/env python3
"""
Jarvis - Dual-Engine Voice Transcription (Local Whisper AI + Gemini Multimodal Fallback)
Author: Md Rihan & AI Executive Co-Founder
"""

import os
import json
import base64
import logging
import urllib.request
from typing import Optional

logger = logging.getLogger("VoiceEngine")

_whisper_model = None

def get_whisper_model():
    """Lazy loads the Whisper model on first voice note to save startup memory."""
    global _whisper_model
    if _whisper_model is None:
        try:
            from faster_whisper import WhisperModel
            logger.info("Initializing local Whisper AI model (base)...")
            _whisper_model = WhisperModel("base", device="cpu", compute_type="int8")
        except Exception as e:
            logger.error(f"Failed to load WhisperModel: {e}")
            return None
    return _whisper_model

def transcribe_with_gemini(audio_path: str, api_key: Optional[str] = None) -> Optional[str]:
    """Transcribes audio using Gemini's native multimodal audio model."""
    if not os.path.exists(audio_path):
        return None
        
    key = api_key or os.environ.get("GEMINI_API_KEY", "")
    if not key or key == "YOUR_GEMINI_API_KEY":
        return None

    try:
        with open(audio_path, "rb") as f:
            audio_b64 = base64.b64encode(f.read()).decode("utf-8")
        
        mime_type = "audio/ogg" if audio_path.endswith((".oga", ".ogg")) else "audio/mp3"
        payload = {
            "contents": [
                {
                    "parts": [
                        {"text": "Transcribe this audio message accurately. Return ONLY the exact spoken words, nothing else."},
                        {
                            "inlineData": {
                                "mimeType": mime_type,
                                "data": audio_b64
                            }
                        }
                    ]
                }
            ]
        }
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={key}"
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"}
        )
        with urllib.request.urlopen(req, timeout=15) as res:
            data = json.loads(res.read().decode())
            candidates = data.get("candidates", [])
            if candidates:
                text = candidates[0].get("content", {}).get("parts", [])[0].get("text", "").strip()
                logger.info(f"Gemini transcribed audio: '{text}'")
                return text
    except Exception as e:
        logger.error(f"Gemini audio transcription error: {e}")
    return None

def transcribe_voice_file(audio_path: str, api_key: Optional[str] = None) -> Optional[str]:
    """Transcribes an audio file into text using Whisper or Gemini fallback."""
    if not os.path.exists(audio_path):
        return None
    
    # 1. Try local Whisper
    try:
        model = get_whisper_model()
        if model:
            segments, info = model.transcribe(audio_path, beam_size=3)
            transcribed_text = " ".join([seg.text for seg in segments]).strip()
            if transcribed_text:
                logger.info(f"Whisper transcribed voice: '{transcribed_text}'")
                return transcribed_text
    except Exception as e:
        logger.warning(f"Whisper engine note: {e}, falling back to Gemini audio model...")

    # 2. Seamless fallback to Gemini native audio intelligence
    return transcribe_with_gemini(audio_path, api_key)

def route_voice_intent(text: str) -> str:
    """
    Intelligently maps spoken natural language into Jarvis commands.
    """
    t = text.lower().strip()
    if any(k in t for k in ["lead", "prospect", "agency", "agencies", "client"]):
        return f"/leads {text}"
    elif any(k in t for k in ["post", "linkedin", "write content", "article"]):
        return "/post"
    elif any(k in t for k in ["pitch", "cold email", "outreach", "sequence"]):
        return f"/pitch {text}"
    elif any(k in t for k in ["cogs", "float", "profit", "margin", "economics"]):
        return "/cogs 5"
    elif any(k in t for k in ["status", "overview", "dashboard", "metrics"]):
        return "/status"
    elif any(k in t for k in ["briefing", "morning", "today"]):
        return "/briefing"
    else:
        return text

if __name__ == "__main__":
    print("[+] Dual-Engine Voice Intelligence Ready.")
