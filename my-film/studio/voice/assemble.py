"""Pick the best take of every segment, tidy it, and build the narration.
  D:/studio/venvs/audio/Scripts/python -I studio/voice/assemble.py <film> [engine cbx|design] [--final] [id=take ...]
Scores each take by what can be measured: right words, likeness to the narrator reference, speed inside the range of its mood, liveliness of the pitch.  These are measurements, not listening.
Without --final: D:/studio/voice/<film>/<engine>.wav (for the blind listening test).  With --final: public/voice/<prefix>-<id>.wav, src/films/<film>/voice.json and voice_report.json."""
import glob, importlib.util, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../..")); sys.path[:0] = [os.path.join(ROOT, "studio/tools"), os.path.join(ROOT, "scripts")]
import numpy as np, soundfile as sf, librosa
from speech_check import check
spec = importlib.util.spec_from_file_location("life_voice", f"{ROOT}/scripts/life-voice.py"); lv = importlib.util.module_from_spec(spec); spec.loader.exec_module(lv)
def script_words(text, heard):
    import difflib
    W = text.split(); n = lambda q: "".join(c for c in q.lower() if c.isalnum())
    if len(W) == len(heard) and all(b.a == b.b for b in difflib.SequenceMatcher(None, [n(w) for w in W], [n(h[0]) for h in heard], False).get_matching_blocks() if b.size > 1): return [[w, h[1]] for w, h in zip(W, heard)]  # same number AND same places: one word heard as two plus two heard as one gives equal counts but shifted words
    o = [None] * len(W)
    for a, b, k in difflib.SequenceMatcher(None, [n(w) for w in W], [n(h[0]) for h in heard], False).get_matching_blocks():
        for i in range(k): o[a + i] = heard[b + i][1]
    kn = [(-1, 0.)] + [(i, t) for i, t in enumerate(o) if t is not None] + [(len(W), (heard[-1][1] if heard else 1) + .25)]
    for (i, a), (j, b) in zip(kn, kn[1:]):
        for m in range(i + 1, j): o[m] = round(a + (b - a) * (m - i) / (j - i), 2)
    return [[w, t] for w, t in zip(W, o)]
def tighten(y, sr, keep):
    """shorten pauses inside a take that are longer than `keep` seconds; breaths up to that length stay"""
    h = int(sr * .01); r = np.array([np.sqrt(np.mean(y[i:i + h] ** 2) + 1e-12) for i in range(0, len(y), h)]); q = 20 * np.log10(r) < 20 * np.log10(r.max()) - 34; out = []; i = 0; pos = 0
    while i < len(q):
        if q[i]:
            j = i
            while j < len(q) and q[j]: j += 1
            L = (j - i) * .01
            if i > 0 and j < len(q) and L > keep: a = i * h + int(keep / 2 * sr); b = j * h - int(keep / 2 * sr); f = int(.01 * sr); s1 = y[pos:a].copy(); s1[-f:] *= np.linspace(1, 0, f); out.append(s1); y[b:b + f] *= np.linspace(0, 1, f); pos = b
            i = j
        else: i += 1
    out.append(y[pos:]); return np.concatenate(out)
if __name__ == "__main__":
    film = sys.argv[1]; eng = sys.argv[2] if len(sys.argv) > 2 else "cbx"; FIN = "--final" in sys.argv; force = dict(a.split("=") for a in sys.argv[3:] if "=" in a); S = json.load(open(f"{ROOT}/src/films/{film}/script.json", encoding="utf8")); D = json.load(open(f"{HERE}/director.json", encoding="utf8")); base = f"D:/studio/voice/{film}"; same = json.load(open(f"{base}/same.json")); rep = {}; parts = []; V = {}; tmp = f"{base}/tidy"; os.makedirs(tmp, exist_ok=True)
    cache = f"{base}/measure.json"; M = json.load(open(cache)) if os.path.exists(cache) else {}
    for g in S["segments"]:
        text = " ".join(g["lines"]); m = D["moods"][g["mood"]]; best = None; rows = []
        for p in sorted(glob.glob(f"{base}/{eng}/{g['id']}_t*.wav")):
            p = p.replace("\\", "/"); k = p.split("_t")[-1][:-4]
            if p not in M:
                r = check(p, text); y, sr = librosa.load(p, sr=16000); f, vo, _ = librosa.pyin(y, fmin=70, fmax=420, sr=sr, frame_length=1024); f = f[vo]; st = 12 * np.log2(f / np.median(f)) if len(f) > 5 else np.zeros(1); M[p] = dict(wer=r["wer"], heard=r["heard"], dur=r["duration_s"], span=(r["words"][-1]["end"] - r["words"][0]["start"]) if r["words"] else 9, pitch=float(np.percentile(st, 90) - np.percentile(st, 10)), f0=float(np.median(f)) if len(f) else 0, words=r["words"]); json.dump(M, open(cache, "w"))
            q = M[p]; w = len(text.split()) / max(.3, q["span"]); lo, hi = m["wps"]; off = max(0, lo - w, w - hi); sc = 3 * q["wer"] + .6 * off + 1.6 * max(0, .92 - same.get(p, .8)) - .03 * min(q["pitch"], 10); rows.append((round(sc, 3), k, q["wer"], round(w, 2), round(q["pitch"], 1), same.get(p)))
            if force.get(g["id"], k) == k and (best is None or sc < best[0]): best = (sc, p, k)
        print(g["id"], g["mood"], "->", best[2], "| score take wer wps pitch likeness", rows, "" if M[best[1]]["wer"] == 0 else "HEARD " + M[best[1]]["heard"], flush=True)
        src = f"{tmp}/{eng}-{g['id']}.wav"; y, sr = sf.read(best[1], dtype="float32"); y = y if y.ndim == 1 else y.mean(1); sf.write(src, tighten(y.copy(), sr, .75 if g["mood"] in ("terror", "discovery", "tender") else .42), sr); dst = f"{ROOT}/public/voice/{S['prefix']}-{g['id']}.wav" if FIN else f"{tmp}/{eng}-{g['id']}-c.wav"; dur, o = lv.clean(src, dst); y, sr = sf.read(dst); parts += [y, np.zeros(int(sr * (m["gap"] + .12)))]
        if FIN:
            r = check(dst, text); words = script_words(text, [[w["word"], round(max(0, w["start"]), 2)] for w in r["words"]]); n = int(np.ceil(len(y) / sr * 30)); env = [float(np.sqrt(np.mean(y[int(i * sr / 30):int((i + 1) * sr / 30)] ** 2) + 1e-9)) for i in range(n)]; mx = max(env); V[g["id"]] = dict(dur=round(dur, 3), text=text, words=words, env=[round(min(1, e / mx * 1.25), 2) for e in env]); rep[g["id"]] = dict(take=os.path.basename(best[1]), engine=eng, wer_final=r["wer"], heard=r["heard"], likeness=same.get(best[1]), pitch_range_semitones=round(M[best[1]]["pitch"], 1), seconds=round(dur, 2))
    y = np.concatenate(parts); sf.write(f"{base}/{eng}.wav", y, sr); print("total", round(len(y) / sr, 1), "s ->", f"{base}/{eng}.wav")
    if FIN: json.dump(V, open(f"{ROOT}/src/films/{film}/voice.json", "w")); json.dump(rep, open(f"{ROOT}/src/films/{film}/voice_report.json", "w"), indent=1)
