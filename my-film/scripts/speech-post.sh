#!/usr/bin/env bash
# Cleans the raw Windows speech in out/speech and writes it to out/speech-tmp (then copy to public/voice).
# Name pattern picks the voice:  voices differ by model (see make-piper.py); this only cleans, trims and levels.
set -e
cd "$(dirname "$0")/.."
mkdir -p out/speech-tmp
for f in out/speech/*.wav; do
  b=$(basename "$f")
  case "$b" in
    *-h-*) fx="aresample=44100,highpass=f=80,acompressor=threshold=-20dB:ratio=3" ;;
    *)     fx="aresample=44100,highpass=f=70,acompressor=threshold=-20dB:ratio=3" ;;
  esac
  # first sound and last sound, from silencedetect on the raw file
  info=$(ffmpeg -hide_banner -i "$f" -af silencedetect=n=-45dB:d=0.08 -f null - 2>&1 | grep -oE "silence_(start|end): [0-9.]+" || true)
  dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
  first=$(echo "$info" | head -2 | awk 'NR==1 && /silence_start/ && $2 < 0.02 {z=1} NR==2 && z {print $2}')
  last=$(echo "$info" | awk -v d="$dur" '/silence_start/{s=$2; open=1} /silence_end/{open=0; if ($2 >= d-0.05) t=s} END{if(open) t=s; print t}')
  first=${first:-0}; last=${last:-$dur}
  rate=1
  s=$(awk -v a="$first" -v r="$rate" 'BEGIN{print (a-0.03)/r<0?0:(a-0.03)/r}')
  e=$(awk -v a="$last" -v r="$rate" 'BEGIN{print (a+0.08)/r}')
  ffmpeg -y -loglevel error -i "$f" -af "$fx,atrim=$s:$e,asetpts=N/SR/TB,loudnorm=I=-16:TP=-1.5" -ar 44100 -ac 1 "out/speech-tmp/$b"
done
