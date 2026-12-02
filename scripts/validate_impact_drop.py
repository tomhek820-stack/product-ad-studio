#!/usr/bin/env python3
"""Preflight and postflight quality gates for the Impact/Drop video pipeline."""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "out/video.html"
REPORT = ROOT / "SELECTION.md"
AUDIO_ANALYSIS = ROOT / "assets/music-analysis.txt"
MIX = ROOT / "assets/neura-mix.mp3"
WORKFLOW = ROOT / ".github/workflows/render.yml"
VIDEO = ROOT / "out/video.mp4"

EXPECTED_IMPACTS = [2.00, 3.20, 5.20, 5.60, 6.00, 8.00, 10.00]
EXPECTED_WHOOSH = [4.80, 7.60, 9.60]
EXPECTED_FPS = "30/1"
MAX_BYTES = 20_000_000


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def read(path: Path) -> str:
    require(path.is_file(), f"Required file is missing: {path.relative_to(ROOT)}")
    return path.read_text(encoding="utf-8")


def parse_report_impacts(report: str) -> list[float]:
    section = report.split("## Beat map", 1)
    require(len(section) == 2, "SELECTION.md is missing the ## Beat map section")
    rows = re.findall(r"^\|\s*([0-9]+(?:\.[0-9]+)?)s\s*\|\s*\d+\s*\|", section[1], re.M)
    return [float(value) for value in rows]


def parse_audio_grid(analysis: str) -> tuple[float, float, float]:
    tempo = re.search(r"tempo:\s*([0-9]+(?:\.[0-9]+)?)\s*BPM", analysis, re.I)
    beat = re.search(r"one beat\s*=\s*([0-9]+(?:\.[0-9]+)?)s", analysis, re.I)
    offset = re.search(r"first beat at\s*([0-9]+(?:\.[0-9]+)?)s", analysis, re.I)
    require(tempo and beat and offset, "Could not parse BPM, beat interval and first-beat offset from music-analysis.txt")
    return float(tempo.group(1)), float(beat.group(1)), float(offset.group(1))


def check_close_list(actual: list[float], expected: list[float], label: str, tolerance: float = 0.015) -> None:
    require(len(actual) == len(expected), f"{label}: expected {len(expected)} events, found {len(actual)}: {actual}")
    for index, (got, want) in enumerate(zip(actual, expected), 1):
        require(abs(got - want) <= tolerance, f"{label} event {index}: expected {want:.2f}s, found {got:.2f}s")


def preflight() -> None:
    html = read(HTML)
    report = read(REPORT)
    analysis = read(AUDIO_ANALYSIS)
    workflow = read(WORKFLOW)

    attrs = {
        "data-width": "1080",
        "data-height": "1920",
        "data-fps": "30",
        "data-duration": "12",
    }
    for key, value in attrs.items():
        require(re.search(rf"\b{key}=[\"']{value}[\"']", html) is not None, f"HTML must declare {key}={value}")

    required_html = {
        "three depth layers": [".layer-back", ".layer-mid", ".layer-front"],
        "3D perspective": ["perspective:", "translateZ("],
        "depth blur": ["filter:blur("],
        "impact flash": [".flash", "@keyframes flashSequence", "background:#fff"],
        "screen shake": ["@keyframes shakeSequence", "animation:shakeSequence"],
        "zoom punch": ["@keyframes zoomSequence", "animation:shakeSequence 12s linear both,zoomSequence 12s linear both"],
        "text slam": ["scale(3)", "blur(20px)", "cubic-bezier(.2,1.4,.4,1)", "@keyframes slam"],
        "RGB split": ["text-shadow:-3px 0 #ff2d2d,3px 0 #00d4ff"],
        "parallax depth": ["translateZ(-380px)", "translateZ(-140px)", "translateZ(35px)"],
    }
    for label, tokens in required_html.items():
        for token in tokens:
            require(token in html, f"HTML is missing {label} token: {token}")

    impact_times = parse_report_impacts(report)
    check_close_list(impact_times, EXPECTED_IMPACTS, "SELECTION.md impact map")
    bpm, interval, offset = parse_audio_grid(analysis)
    require(145 <= bpm <= 155, f"Expected energetic tempo around 150 BPM, got {bpm}")
    require(abs(interval - 60.0 / bpm) <= 0.015, f"Beat interval {interval:.3f}s disagrees with {bpm:.3f} BPM")
    for t in impact_times:
        nearest_beat = round((t - offset) / interval)
        beat_time = offset + nearest_beat * interval
        require(abs(t - beat_time) <= 0.035, f"Impact at {t:.2f}s misses nearest beat at {beat_time:.3f}s")

    require(MIX.is_file() and MIX.stat().st_size > 10_000, "Mixed soundtrack is missing or unexpectedly small")
    require((ROOT / "assets/sfx/click.mp3").is_file(), "Click SFX is missing")
    require((ROOT / "assets/sfx/whoosh.mp3").is_file(), "Whoosh SFX is missing")

    for t in EXPECTED_IMPACTS:
        delay = int(round(t * 1000))
        require(f"adelay={delay}|{delay}" in workflow, f"Click SFX is not mixed at impact {t:.2f}s")
    for t in EXPECTED_WHOOSH:
        delay = int(round(t * 1000))
        require(f"adelay={delay}|{delay}" in workflow, f"Whoosh SFX is not mixed at transition {t:.2f}s")

    print("PASS: Impact/Drop preflight")
    print(f"  Canvas: 1080x1920 · 30fps · 12s")
    print(f"  Tempo: {bpm:.3f} BPM · beat interval {interval:.3f}s · first beat {offset:.3f}s")
    print(f"  Beat-aligned impacts: {', '.join(f'{t:.2f}s' for t in impact_times)}")
    print("  Required visual effects, click/whoosh offsets and source assets: OK")


def postflight() -> None:
    require(VIDEO.is_file() and VIDEO.stat().st_size > 0, "Final MP4 is missing or empty")
    size = VIDEO.stat().st_size
    require(size < MAX_BYTES, f"Final MP4 exceeds 20MB: {size} bytes")
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "stream=codec_name,width,height,r_frame_rate",
         "-show_entries", "format=duration,size", "-of", "json", str(VIDEO)],
        check=True, capture_output=True, text=True,
    )
    data = json.loads(result.stdout)
    streams = data.get("streams", [])
    video = next((s for s in streams if s.get("codec_name") == "h264"), None)
    audio = next((s for s in streams if s.get("codec_name") == "aac"), None)
    require(video is not None, "MP4 does not contain an H.264 video stream")
    require(audio is not None, "MP4 does not contain an AAC audio stream")
    require((video.get("width"), video.get("height"), video.get("r_frame_rate")) == (1080, 1920, EXPECTED_FPS),
            f"Unexpected video stream: {video}")
    duration = float(data.get("format", {}).get("duration", 0))
    require(11.95 <= duration <= 12.05, f"Expected 12-second output, got {duration:.3f}s")
    require(int(data.get("format", {}).get("size", size)) < MAX_BYTES, "ffprobe reports MP4 over 20MB")
    print("PASS: Impact/Drop postflight")
    print(f"  H.264 + AAC · 1080x1920 · 30fps · {duration:.2f}s · {size:,} bytes")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", choices=("preflight", "postflight", "all"), default="preflight")
    args = parser.parse_args()
    try:
        if args.phase in ("preflight", "all"):
            preflight()
        if args.phase in ("postflight", "all"):
            postflight()
    except (ValueError, OSError, subprocess.CalledProcessError, json.JSONDecodeError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
