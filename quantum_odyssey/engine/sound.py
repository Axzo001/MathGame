#!/usr/bin/env python3
"""
engine/sound.py — Quantum Odyssey Sound Engine
================================================
Handles non-blocking playing of game sound effects across platforms.
Looks for sound files in a local `sounds/` directory.
"""

import os
import sys
import subprocess

# Determine platform
IS_WIN = os.name == 'nt'
IS_MAC = sys.platform == 'darwin'
IS_LIN = sys.platform.startswith('linux')

if IS_WIN:
    try:
        import winsound
    except ImportError:
        winsound = None
else:
    winsound = None

# Audio folder path
_SOUNDS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'sounds')

def play_sound(sound_name: str) -> None:
    """Play a sound effect from the sounds/ directory asynchronously.
    
    Expected file: sounds/{sound_name}.wav
    """
    file_path = os.path.join(_SOUNDS_DIR, f"{sound_name}.wav")
    if not os.path.exists(file_path):
        return  # Fail silently if user hasn't downloaded the audio files yet

    try:
        if IS_WIN and winsound:
            winsound.PlaySound(file_path, winsound.SND_ASYNC | winsound.SND_FILENAME)
        elif IS_MAC:
            subprocess.Popen(['afplay', file_path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        elif IS_LIN:
            # Try pw-play (PipeWire), paplay (PulseAudio), and aplay (ALSA) sequentially
            for cmd in ['pw-play', 'paplay', 'aplay']:
                try:
                    subprocess.Popen([cmd, file_path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    break
                except FileNotFoundError:
                    continue
    except Exception:
        # Prevent game from crashing if sound system or driver fails
        pass

