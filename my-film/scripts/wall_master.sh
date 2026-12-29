# usage: bash scripts/gate_master.sh   (two-pass loudnorm to -14 LUFS, TP -1.5)
set -e
RAW=D:/studio/renders/wall_raw.mp4; OUT=out/wall-deliver/FINAL_SHORT.mp4
J=$(ffmpeg -hide_banner -i $RAW -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$J" | grep "\"$1\"" | sed 's/.*: "\(.*\)".*/\1/'; }
ffmpeg -y -loglevel error -i $RAW -c:v libx264 -preset slow -crf 21 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
 -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true" \
 -c:a aac -b:a 192k -ar 48000 -movflags +faststart $OUT
