#!/bin/bash
# موسيقى إلكترونية بيس ثقيل، 120 BPM، 15 ثانية
cd "$(dirname "$0")/.."
OUT="assets/current-music.mp3"
DURATION=15

# بيس عميق + كيك كل 0.5s (120 BPM) + هاي هات
ffmpeg -y \
  -f lavfi -i "sine=frequency=55:duration=$DURATION" \
  -f lavfi -i "sine=frequency=110:duration=$DURATION" \
  -f lavfi -i "anoisesrc=d=$DURATION:c=white:a=0.3" \
  -filter_complex "\
    [0]volume=0.4,afade=t=in:st=0:d=0.5,afade=t=out:st=13:d=2[bass]; \
    [1]volume=0.15,tremolo=f=4:d=0.9[mid]; \
    [2]highpass=f=8000,volume=0.05,tremolo=f=8:d=0.95[hat]; \
    [bass][mid][hat]amix=inputs=3:duration=longest:normalize=0,volume=1.2[out]" \
  -map "[out]" -t $DURATION -c:a libmp3lame -q:a 4 "$OUT"

echo "موسيقى energetic وُلّدت: $OUT"
