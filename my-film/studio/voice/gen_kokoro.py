"""Kokoro takes of a script, one file per segment, for studio/voice/benchmark.py.
  tools/piper/venv/Scripts/python -X utf8 studio/voice/gen_kokoro.py <script.json> <outdir> <voice,voice,...>"""
import json, os, sys, time
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../..")); S = json.load(open(sys.argv[1], encoding="utf8")); out = sys.argv[2]; K = Kokoro(f"{R}/tools/kokoro/kokoro-v1.0.int8.onnx", f"{R}/tools/kokoro/voices-v1.0.bin")
SPEED = dict(mystery=.98, grief=.86, menace=1.0, urgent=1.12, action=1.05, relief=.98, dread=.92, terror=.95, wonder=.94, discovery=.86, tender=.92, rising=1.04, payoff=.90)  # Kokoro has no emotion control: speed does the acting
for v in sys.argv[3].split(","):
    os.makedirs(f"{out}/{v}", exist_ok=True); t = time.time(); d = 0
    for g in S["segments"]: y, sr = K.create(" ".join(g["lines"]), voice=v, speed=SPEED.get(g["mood"], 1.0), lang="en-gb" if v[0] == "b" else "en-us"); sf.write(f"{out}/{v}/{g['id']}.wav", y, sr); d += len(y) / sr
    json.dump(dict(seconds_to_make=round(time.time() - t, 1), audio_seconds=round(d, 1)), open(f"{out}/{v}/time.json", "w")); print(v, f"{d:.1f}s of speech in {time.time() - t:.1f}s", flush=True)
