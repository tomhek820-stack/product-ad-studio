#!/bin/bash
# يولّد موسيقى خلفية دافئة (chord progression) لمدة 25 ثانية
# النغمة: Am - F - C - G (دافئة، حنينية، مناسبة للقهوة)
cd "$(dirname "$0")/.."
OUT="assets/current-music.mp3"
DURATION=25

ffmpeg -y -f lavfi -i "sine=frequency=220:duration=6.25"   \
       -f lavfi -i "sine=frequency=261.63:duration=6.25"   \
       -f lavfi -i "sine=frequency=329.63:duration=6.25"   \
       -f lavfi -i "sine=frequency=174.61:duration=6.25"   \
       -f lavfi -i "sine=frequency=220:duration=6.25"      \
       -f lavfi -i "sine=frequency=261.63:duration=6.25"   \
       -f lavfi -i "sine=frequency=196:duration=6.25"      \
       -f lavfi -i "sine=frequency=246.94:duration=6.25"   \
       -filter_complex "\
         [0][1][2]amix=inputs=3:duration=longest,volume=0.12,afade=t=in:st=0:d=1.5,afade=t=out:st=4.75:d=1.5[a]; \
         [3][4][5]amix=inputs=3:duration=longest,volume=0.12,afade=t=in:st=0:d=1.5,afade=t=out:st=4.75:d=1.5[b]; \
         [6][7]amix=inputs=2:duration=longest,volume=0.12,afade=t=in:st=0:d=1.5,afade=t=out:st=4.75:d=1.5[c]; \
         [a][b][c]concat=n=3:v=0:a=1[out]" \
       -map "[out]" -t $DURATION -c:a libmp3lame -q:a 6 "$OUT"

echo "موسيقى دافئة وُلّدت: $OUT"
