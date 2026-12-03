#!/usr/bin/env python3
"""Preflight and postflight validation for the 28s MIRROR mixed-styles video."""
from __future__ import annotations
import json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "out/video.html"
VIDEO = ROOT / "out/video.mp4"
MAX_BYTES = 25_000_000

def need(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)

def preflight() -> None:
    html = HTML.read_text(encoding="utf-8")
    need(re.search(r'data-width=["\']1080["\']', html) is not None, "Canvas width must be 1080")
    need(re.search(r'data-height=["\']1920["\']', html) is not None, "Canvas height must be 1920")
    need(re.search(r'data-fps=["\']30["\']', html) is not None, "Frame rate must be 30")
    need(re.search(r'data-duration=["\']28["\']', html) is not None, "Duration must be 28 seconds")
    for token in ("scene-kinetic", "scene-flat", "scene-data", "scene-3d", "scene-particles", "scene-sting"):
        need(token in html, f"Missing required scene: {token}")
    for token in (".layer-back", ".layer-mid", ".layer-front", "perspective:", "translateZ(", "filter:blur(", "cubic-bezier"):
        need(token in html, f"Missing cinematic depth/motion requirement: {token}")
    for token in ("MORPH", "MATCH CUT", "CAMERA PAN", "Bookend", "requestAnimationFrame", "getContext('2d')"):
        need(token.lower() in html.lower(), f"Missing transition/particle/bookend feature: {token}")
    need("NEURA" not in html, "Stale NEURA branding remains in the MIRROR composition")
    need("fade" not in html.lower(), "Plain fade transition or fade effect is not permitted in this composition")
    print("PASS: MIRROR preflight — six styles, 28s, 9:16, 30fps, depth, no fade, particle canvas and Bookend")

def postflight() -> None:
    need(VIDEO.is_file() and VIDEO.stat().st_size > 0, "out/video.mp4 is missing or empty")
    size = VIDEO.stat().st_size
    need(size < MAX_BYTES, f"MP4 exceeds 25MB: {size:,} bytes")
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,r_frame_rate",
         "-show_entries", "format=duration,size", "-of", "json", str(VIDEO)],
        check=True, capture_output=True, text=True)
    data = json.loads(probe.stdout)
    streams = data.get("streams", [])
    v = next((s for s in streams if s.get("codec_name") == "h264"), None)
    a = next((s for s in streams if s.get("codec_name") == "aac"), None)
    need(v is not None, "Video codec must be H.264")
    need(a is not None, "Audio codec must be AAC")
    need((v.get("width"), v.get("height"), v.get("r_frame_rate")) == (1080, 1920, "30/1"), f"Unexpected video stream: {v}")
    duration = float(data.get("format", {}).get("duration", 0))
    need(27.95 <= duration <= 28.05, f"Expected 28 seconds, got {duration:.3f}s")
    need(int(data.get("format", {}).get("size", size)) < MAX_BYTES, "ffprobe size exceeds 25MB")
    print(f"PASS: MIRROR postflight — H.264/AAC · 1080x1920 · 30fps · {duration:.2f}s · {size:,} bytes")

if __name__ == "__main__":
    try:
        phase = sys.argv[1] if len(sys.argv) > 1 else "preflight"
        if phase in ("preflight", "all"): preflight()
        if phase in ("postflight", "all"): postflight()
        if phase not in ("preflight", "postflight", "all"): raise ValueError("phase must be preflight, postflight or all")
    except (ValueError, OSError, subprocess.CalledProcessError, json.JSONDecodeError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
