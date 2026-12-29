# bash look.sh <out sheet> <keys> <n per shot> <pct> [cols] [cell width]     quick stills of some shots
cd "$(dirname "$0")"; T=D:/studio/sh2/look_$RANDOM$RANDOM; blender -b --factory-startup -P shadow/film.py -- $T shots $4 $2 $3 2>&1 | grep -E "Error|line |DONE" | head; python ../../scripts/sheet.py ../../out/qc-sh2/$1.jpg ${5:-8} ${6:-240} $T/f_*.jpg
