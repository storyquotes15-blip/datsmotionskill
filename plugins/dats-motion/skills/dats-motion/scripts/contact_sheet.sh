#!/usr/bin/env bash
# Contact sheet of a video (one frame every N seconds) to review a render at a glance.
#   bash contact_sheet.sh out/video.mp4 sheet.jpg [every_seconds=3] [columns=8]
set -e
V="$1"; OUT="$2"; EVERY="${3:-3}"; COLS="${4:-8}"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")
ROWS=$(python3 -c "import math;print(math.ceil($D/$EVERY/$COLS))")
ffmpeg -v error -y -i "$V" -vf "fps=1/$EVERY,scale=320:-1,drawtext=text='%{pts\:hms}':x=4:y=4:fontsize=14:fontcolor=yellow:box=1:boxcolor=black,tile=${COLS}x${ROWS}" -frames:v 1 "$OUT"
echo "wrote $OUT"
