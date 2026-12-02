#!/usr/bin/env python3
"""Generate/select soundtrack by mood. energetic is synthesized at 150 BPM for impact-drop edits."""
import os, sys, random, shutil, subprocess
from pathlib import Path

MOOD = sys.argv[1] if len(sys.argv) > 1 else "warm"
OUT = Path("assets/current-music.mp3")
OUT.parent.mkdir(parents=True, exist_ok=True)

def from_library():
    mood_dir = Path("assets/music") / MOOD
    files = sorted(p for p in mood_dir.glob("*") if p.suffix.lower() in {".mp3", ".wav", ".m4a"}) if mood_dir.is_dir() else []
    if files:
        chosen = random.choice(files)
        shutil.copy2(chosen, OUT)
        print(f"[{MOOD}] selected: {chosen} -> {OUT}")
        return True
    return False

def generate_energetic():
    subprocess.run(["bash", "scripts/make_energetic_music.sh"], check=True)
    return True

def generate_warm():
    subprocess.run(["bash", "scripts/make_warm_music.sh"], check=True)
    return True

if __name__ == "__main__":
    if MOOD == "energetic":
        generate_energetic()
    elif not from_library():
        print(f"No {MOOD} library track found; generating fallback.")
        if MOOD == "warm":
            generate_warm()
        else:
            generate_energetic()
    if not OUT.is_file() or OUT.stat().st_size == 0:
        raise SystemExit("Soundtrack generation failed: output is missing or empty")
