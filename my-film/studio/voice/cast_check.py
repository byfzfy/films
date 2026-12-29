"""Hears every audition with whisper and compares it with the text.  D:/studio/venvs/audio/Scripts/python studio/voice/cast_check.py <voices.json> <folder> [more folders]
Prints words missed, length, longest silence, loudest breath-like stretch is not judged here. File names: <character>-<anything>.wav"""
import glob, json, os, re, sys, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
sys.path.append(os.path.dirname(os.path.abspath(__file__))); from spoken import spoken
J = json.load(open(sys.argv[1], encoding="utf8"))["cast"]; w = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=8); N = lambda t: re.findall(r"[a-z0-9']+", spoken(t).lower().replace("-", " "))
def wer(a, b):
    d = np.arange(len(b) + 1)
    for i, x in enumerate(a, 1):
        p, d[0] = d[0], i
        for j, y in enumerate(b, 1): p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (x != y))
    return d[-1] / max(1, len(a))
out = {}
for d in sys.argv[2:]:
    for f in sorted(glob.glob(f"{d}/*.wav")):
        c = os.path.basename(f).split("-")[0]
        if c not in J: continue
        s, _ = w.transcribe(f, language="en", beam_size=5); t = " ".join(x.text.strip() for x in s); y, sr = sf.read(f); y = y if y.ndim == 1 else y.mean(1); e = np.sqrt(np.convolve(y ** 2, np.ones(sr // 50) / (sr // 50), "same"))[::sr // 100]; q = e < e.max() * .02; run = m = 0
        for x in q: run = run + 1 if x else 0; m = max(m, run)
        out[os.path.basename(f)] = dict(wer=round(wer(N(J[c]["audition"]), N(t)), 2), sec=round(len(y) / sr, 1), gap=m / 100, text=t); print(os.path.basename(f), out[os.path.basename(f)]["wer"], out[os.path.basename(f)]["sec"], "s gap", m / 100, "|", t if out[os.path.basename(f)]["wer"] > .05 else "ok", flush=True)
json.dump(out, open(f"{sys.argv[2]}/check.json", "w"), indent=1)
