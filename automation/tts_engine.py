#!/usr/bin/env python3
"""
Jarvis - Neural Voice Synthesizer Engine (v2.0)
Multi-tier voice generation:
1. Edge Neural TTS (en-GB-RyanNeural / en-US-GuyNeural - sounds like real Jarvis)
2. Windows Native SAPI System.Speech (local fallback)
3. Graceful fallback to text if audio hardware is unavailable.
Author: Md Rihan & AI Executive Co-Founder
"""

import os
import sys
import time
import tempfile
import subprocess
import logging
from typing import Optional

logger = logging.getLogger("TTSEngine")

def get_audio_dir() -> str:
    target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "temp_audio")
    try:
        os.makedirs(target, exist_ok=True)
        return target
    except Exception:
        return tempfile.gettempdir()

def clean_text_for_speech(text: str) -> str:
    """Strips markdown and formatting so voice output sounds natural."""
    clean = text.replace("*", "").replace("#", "").replace("`", "").replace("_", "")
    clean = clean.replace("━━━━━━━━━━━━━━━━━━━━━", "")
    clean = clean.replace("•", "").replace("→", "to")
    lines = [l.strip() for l in clean.split("\n") if l.strip()]
    condensed = " ".join(lines[:4])
    return condensed[:350]

def synthesize_speech(text: str, output_path: Optional[str] = None) -> Optional[str]:
    """Generates an audio voice note response."""
    spoken_text = clean_text_for_speech(text)
    if not spoken_text:
        return None

    if output_path is None:
        filename = f"jarvis_voice_{int(time.time() * 1000)}.mp3"
        output_path = os.path.join(get_audio_dir(), filename)

    # Strategy 1: Edge-TTS (Jarvis British Neural Voice)
    try:
        cmd = [
            sys.executable, "-m", "edge_tts",
            "--voice", "en-GB-RyanNeural",
            "--text", spoken_text,
            "--write-media", output_path
        ]
        res = subprocess.run(cmd, capture_output=True, timeout=12)
        if os.path.exists(output_path) and os.path.getsize(output_path) > 100:
            logger.info(f"Synthesized neural voice: {output_path}")
            return output_path
    except Exception:
        pass

    # Strategy 2: Windows Native SAPI
    wav_path = output_path.replace(".mp3", ".wav")
    try:
        safe_text = spoken_text.replace("'", "''").replace('"', '`"')
        ps_script = (
            f"Add-Type -AssemblyName System.Speech; "
            f"$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
            f"$s.SetOutputToWaveFile('{wav_path}'); "
            f"$s.Speak('{safe_text}'); "
            f"$s.Dispose();"
        )
        res = subprocess.run(
            ["powershell", "-NoProfile", "-NonInteractive", "-Command", ps_script],
            capture_output=True,
            timeout=10
        )
        if os.path.exists(wav_path) and os.path.getsize(wav_path) > 500:
            logger.info(f"Synthesized SAPI voice: {wav_path}")
            return wav_path
    except Exception:
        pass

    return None

if __name__ == "__main__":
    print("[+] Voice Engine ready.")
