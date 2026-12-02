#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
OUT="assets/current-music.mp3"
DURATION=12
# 150 BPM = 0.4s beat interval. Heavy sub-bass + punchy pulse + restrained high-end.
ffmpeg -hide_banner -loglevel error -y \
  -f lavfi -i "sine=frequency=55:sample_rate=44100:duration=$DURATION" \
  -f lavfi -i "sine=frequency=110:sample_rate=44100:duration=$DURATION" \
  -f lavfi -i "anoisesrc=color=white:sample_rate=44100:duration=$DURATION" \
  -filter_complex "[0:a]volume=0.58,tremolo=f=2.5:d=0.95,lowpass=f=120[bass];[1:a]volume=0.18,tremolo=f=5:d=0.8[body];[2:a]highpass=f=8500,volume=0.025,tremolo=f=10:d=0.9[hat];[bass][body][hat]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.92,afade=t=in:st=0:d=0.08,afade=t=out:st=10.8:d=1.2[out]" \
  -map "[out]" -t "$DURATION" -c:a libmp3lame -b:a 192k "$OUT"
echo "Energetic impact soundtrack generated: $OUT (150 BPM, 12 seconds)"
