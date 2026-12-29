#!/usr/bin/env bash
# Clean, trim and level only the life film's voice lines (out/speech/life-*.wav -> public/voice/).
set -e
cd "$(dirname "$0")/.."
mkdir -p public/voice
for f in out/speech/life-[cnb]*.wav; do
  b=$(basename "$f")
  ffmpeg -y -loglevel error -i "$f" -af "aresample=44100,highpass=f=70,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.03,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse,acompressor=threshold=-20dB:ratio=3,loudnorm=I=-16:TP=-1.5" -ar 44100 -ac 1 "public/voice/$b"
done
ls public/voice/life-*.wav | wc -l
