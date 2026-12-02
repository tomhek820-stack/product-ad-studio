#!/usr/bin/env python3
"""Prepare soundtrack copies for both repository assets and givemotion's out/ page root."""
from pathlib import Path
import json, re, shutil, subprocess, sys

ROOT = Path(__file__).resolve().parents[1]
subprocess.run([sys.executable, str(ROOT / "scripts/fetch_music.py")], cwd=ROOT, check=True)

source = ROOT / "assets/music.mp3"
if not source.is_file() or source.stat().st_size < 10_000:
    raise SystemExit("No usable soundtrack was produced")

# Keep the canonical copy in assets for provenance and commit/artifact collection.
canonical = ROOT / "assets/current-music.mp3"
shutil.copy2(source, canonical)

# givemotion renders out/video.html with out/ as its document root.
# Therefore the relative URL assets/current-music.mp3 must exist under out/assets/.
render_assets = ROOT / "out/assets"
render_assets.mkdir(parents=True, exist_ok=True)
render_track = render_assets / "current-music.mp3"
shutil.copy2(source, render_track)

meta = json.loads((ROOT / "assets/music-meta.json").read_text(encoding="utf-8"))
bpm = float(meta.get("analyzed_bpm") or meta.get("bpm") or 120)
page_path = ROOT / "out/video.html"
if not page_path.is_file():
    raise SystemExit(f"Missing render composition: {page_path}")
page = page_path.read_text(encoding="utf-8")
page = re.sub(r'data-bpm="[^"]+"', f'data-bpm="{bpm:g}"', page, count=1)
page_path.write_text(page, encoding="utf-8")

print(f"Prepared {canonical.relative_to(ROOT)} and {render_track.relative_to(ROOT)} ({render_track.stat().st_size} bytes); BPM={bpm:g}")
