"""Fair narrator benchmark: the same script, the same pauses, the same loudness and sample rate for every engine.
  D:/studio/venvs/audio/Scripts/python -I studio/voice/benchmark.py <film> name=<folder of <id>.wav> | name=<whole take .wav> ...
Writes D:/studio/voice/<film>/bench/<name>.wav and bench.json (words right, pace, liveliness of pitch, loudness steps between lines). Then let Gemini listen blind: studio/tools/listen.mjs.
These numbers are measurements. Which voice sounds human is decided by the blind listening rounds."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "../tools")]
import librosa, numpy as np, soundfile as sf
from assemble import tighten, ROOT
from speech_check import transcribe, norm
import difflib
film = sys.argv[1]; S = json.load(open(f"{ROOT}/src/films/{film}/script.json", encoding="utf8")); O = f"D:/studio/voice/{film}/bench"; os.makedirs(O, exist_ok=True); FF = "D:/studio/tools/ffmpeg/bin/ffmpeg"; SR = 24000; rep = {}
def trim(y): e = librosa.effects.trim(y, top_db=38, frame_length=1024, hop_length=256)[1]; return y[max(0, e[0] - 400):e[1] + 1200]
for a in sys.argv[2:]:
    n, src = a.split("=", 1); P = []
    if os.path.isdir(src):
        for g in S["segments"]: y, _ = librosa.load(f"{src}/{g['id']}.wav", sr=SR); P.append(tighten(trim(y), SR, .42))
    else: raise SystemExit("give a folder with one wav per segment")
    rms = [20 * np.log10(np.sqrt(np.mean(y ** 2)) + 1e-9) for y in P]; gap = np.zeros(int(.35 * SR), np.float32); y = np.concatenate([q for p in P for q in (p, gap)]); raw = f"{O}/{n}-raw.wav"; dst = f"{O}/{n}.wav"; sf.write(raw, y, SR)
    subprocess.run([FF, "-y", "-v", "error", "-i", raw, "-af", "loudnorm=I=-18:TP=-2:LRA=11", "-ar", str(SR), "-ac", "1", dst], check=True); os.remove(raw)
    A, B = norm(" ".join(l for g in S["segments"] for l in g["lines"])), ["sixty" if x == "60" else x for x in norm(" ".join(w["word"] for w in transcribe(dst)[0]))]; bad = [(A[i:j], B[k:l]) for o, i, j, k, l in difflib.SequenceMatcher(None, A, B, False).get_opcodes() if o != "equal"]; err = sum(max(len(p), len(q)) for p, q in bad)
    f0 = librosa.pyin(librosa.load(dst, sr=16000)[0], fmin=65, fmax=420, sr=16000)[0]; f0 = f0[~np.isnan(f0)]; sp = sum(map(len, P)) / SR
    rep[n] = dict(word_errors=err, words=len(A), wrong=[f"{' '.join(p)} -> {' '.join(q)}" for p, q in bad], words_per_second=round(len(A) / sp, 2), pitch_spread_semitones=round(float(np.std(12 * np.log2(f0 / np.median(f0)))), 2), loudness_spread_db=round(float(np.std(rms)), 2), seconds=round(sp, 1)); print(n, rep[n], flush=True)
json.dump(rep, open(f"{O}/bench.json", "w"), indent=1)
