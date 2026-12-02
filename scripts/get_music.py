#!/usr/bin/env python3
"""Prepare the repository's configured free/CC0 soundtrack for cinematic templates."""
from pathlib import Path
import json, re, shutil, subprocess, sys
ROOT=Path(__file__).resolve().parents[1]
subprocess.run([sys.executable,str(ROOT/"scripts/fetch_music.py")],cwd=ROOT,check=True)
src=ROOT/"assets/music.mp3"; dst=ROOT/"assets/current-music.mp3"
if not src.is_file() or src.stat().st_size<10000: raise SystemExit("No usable soundtrack was produced")
shutil.copy2(src,dst)
meta=json.loads((ROOT/"assets/music-meta.json").read_text(encoding="utf-8"))
bpm=float(meta.get("bpm") or 120)
target=ROOT/"out/video.html"
if target.exists():
    page=target.read_text(encoding="utf-8")
    page=re.sub(r'data-bpm="[^"]+"',f'data-bpm="{bpm:g}"',page,count=1)
    target.write_text(page,encoding="utf-8")
print(f"Prepared assets/current-music.mp3; soundtrack BPM metadata={bpm:g}")
