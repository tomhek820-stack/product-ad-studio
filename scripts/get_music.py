#!/usr/bin/env python3
"""يجلب موسيقى حسب النبرة. الاستخدام: python3 scripts/get_music.py [warm|tech|energetic]"""
import os, sys, random, shutil, subprocess

MOOD = sys.argv[1] if len(sys.argv) > 1 else "warm"
OUT = "assets/current-music.mp3"
DURATION = 25

def from_library():
    mood_dir = f"assets/music/{MOOD}"
    if os.path.isdir(mood_dir):
        files = [f for f in os.listdir(mood_dir) if f.endswith((".mp3",".wav",".m4a"))]
        if files:
            chosen = os.path.join(mood_dir, random.choice(files))
            shutil.copy(chosen, OUT)
            print(f"[{MOOD}] استخدمت: {chosen} -> {OUT}")
            return True
    return False

def generate_warm():
    subprocess.run(["bash", "scripts/make_warm_music.sh"], check=True)
    return True

def generate_fallback():
    cmd = ["ffmpeg","-y","-f","lavfi","-i",f"sine=frequency=220:duration={DURATION}",
           "-af",f"volume=0.12,afade=t=in:st=0:d=2,afade=t=out:st={DURATION-3}:d=3",
           "-c:a","libmp3lame","-q:a","9",OUT]
    subprocess.run(cmd, check=True, capture_output=True)
    print(f"نغمة بديلة: {OUT}")
    return True

if __name__ == "__main__":
    if not from_library():
        print(f"لا توجد موسيقى في assets/music/{MOOD}/ — أولّد موسيقى دافئة")
        generate_warm()
