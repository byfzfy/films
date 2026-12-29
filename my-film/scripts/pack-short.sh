# usage: bash scripts/pack-short.sh <CompositionId> <deliver-dir>   renders, exports for YouTube at -14 LUFS, checks the opening
export PATH="$PATH:/d/studio/tools/ffmpeg/bin"; S=/d/studio/$1.mp4; O=$2/FINAL_SHORT.mp4; mkdir -p $2
npx remotion render $1 D:/studio/$1.mp4 --concurrency=4 > /d/studio/$1.log 2>&1 || { tail -5 /d/studio/$1.log; exit 1; }
G=$(ffmpeg -hide_banner -i $S -vn -af ebur128 -f null - 2>&1 | grep "I:" | tail -1 | awk '{print -14-$2}')
ffmpeg -y -loglevel error -i $S -vf "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p" -c:v libx264 -preset slow -crf 17 -profile:v high -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -af "volume=${G}dB,aresample=192000,alimiter=limit=0.72:level=false:attack=3:release=80,aresample=48000" -c:a aac -b:a 320k -movflags +faststart $O
echo "$1 $(ffmpeg -hide_banner -i $O -vn -af ebur128=peak=true -f null - 2>&1 | grep -E 'I:|Peak:' | tail -2 | tr '\n' ' ') $(ffprobe -v error -show_entries format=duration -of csv=p=0 $O)s"
python -X utf8 -I scripts/hook-check.py $O
