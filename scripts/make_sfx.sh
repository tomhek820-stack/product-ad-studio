#!/bin/bash
cd "$(dirname "$0")/.."
mkdir -p assets/sfx

ffmpeg -y -f lavfi -i "sine=frequency=800:duration=0.3" \
  -af "volume=0.2,afade=t=in:st=0:d=0.05,afade=t=out:st=0.25:d=0.05" \
  -c:a libmp3lame assets/sfx/whoosh.mp3 2>/dev/null || true

ffmpeg -y -f lavfi -i "sine=frequency=1200:duration=0.08" \
  -af "volume=0.15,afade=t=out:st=0.05:d=0.03" \
  -c:a libmp3lame assets/sfx/click.mp3 2>/dev/null || true

echo "SFX generated in assets/sfx/"
