#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
OUT="assets/current-music.mp3"
DURATION=12
# A hard low-frequency transient every 0.4s creates a real 150 BPM beat grid.
ffmpeg -hide_banner -loglevel error -y \
  -f lavfi -i "aevalsrc=0.95*sin(2*PI*55*t)*exp(-mod(t\\,0.4)*16):s=44100:d=$DURATION" \
  -f lavfi -i "sine=frequency=55:sample_rate=44100:duration=$DURATION" \
  -f lavfi -i "anoisesrc=color=white:sample_rate=44100:duration=$DURATION" \
  -filter_complex "[0:a]volume=0.72[kick];[1:a]volume=0.16,lowpass=f=120[sub];[2:a]highpass=f=8500,volume=0.012,tremolo=f=10:d=0.85[hat];[kick][sub][hat]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.92,afade=t=out:st=10.8:d=1.2[out]" \
  -map "[out]" -t "$DURATION" -c:a libmp3lame -b:a 192k "$OUT"
echo "Energetic impact soundtrack generated: $OUT (150 BPM transient kick grid, 12 seconds)"
