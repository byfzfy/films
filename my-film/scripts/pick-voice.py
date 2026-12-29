"""Pick and clean Chatterbox takes for any film, then write word timings and loudness (lip-sync).
  D:/studio/venvs/audio/Scripts/python -I scripts/pick-voice.py <film folder>      e.g. lies
Reads D:/studio/voice/<film>/<id>_t<k>.wav and src/films/<film>/cast.json; writes public/voice/<prefix>-<id>.wav and src/films/<film>/voice.json."""
import difflib, glob, importlib.util, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..")
sys.path[:0] = [HERE, os.path.join(ROOT, "studio", "tools")]
import numpy as np, soundfile as sf
from speech_check import check
spec = importlib.util.spec_from_file_location("life_voice", os.path.join(HERE, "life-voice.py")); lv = importlib.util.module_from_spec(spec); spec.loader.exec_module(lv)
film = sys.argv[1]; D = f"D:/studio/voice/{film}"; F = os.path.join(ROOT, "src/films", film); C = json.load(open(f"{F}/cast.json", encoding="utf8")); out = {}
def f0(y, s):
    o = []
    for i in range(0, len(y) - 2048, 512):
        w = y[i:i + 2048] - y[i:i + 2048].mean()
        if np.sqrt((w ** 2).mean()) < .03: continue
        a = np.correlate(w, w, "full")[2047:]; lo, hi = int(s / 500), int(s / 75); k = lo + int(np.argmax(a[lo:hi]))
        if a[k] > .45 * a[0]: o.append(s / k)
    return float(np.median(o)) if o else 180.
def younger(p, target):
    """raise a take to a younger pitch (never more than a third), used when a cast line has "target" in Hz"""
    y, s = sf.read(p); y = y if y.ndim == 1 else y.mean(1); up = min(1.34, max(1, target / f0(y, s))); n = int(len(y) / up); q = p.replace(D, D + "-up"); os.makedirs(D + "-up", exist_ok=True); sf.write(q, np.interp(np.arange(n) * up, np.arange(len(y)), y), s); return q
def script_words(text, heard):
    """the script's own words with the times of the heard ones (numbers, names and commas come out as written)"""
    W = text.split(); n = lambda q: "".join(c for c in q.lower() if c.isalnum())
    if len(W) == len(heard): return [[w, h[1]] for w, h in zip(W, heard)]
    if not heard: return [[w, 0.] for w in W]
    o = [None] * len(W)
    for a, b, k in difflib.SequenceMatcher(None, [n(w) for w in W], [n(h[0]) for h in heard], False).get_matching_blocks():
        for i in range(k): o[a + i] = heard[b + i][1]
    kn = [(-1, 0.)] + [(i, t) for i, t in enumerate(o) if t is not None] + [(len(W), heard[-1][1] + .25)]
    for (i, a), (j, b) in zip(kn, kn[1:]):
        for m in range(i + 1, j): o[m] = round(a + (b - a) * (m - i) / (j - i), 2) if i >= 0 else round(b * m / j, 2)
    return [[w, t] for w, t in zip(W, o)]
for ln in C["lines"]:
    best = None
    for p in sorted(glob.glob(f"{D}/{ln['id']}_t*.wav")):
        p = younger(p.replace("\\", "/"), ln["target"]) if ln.get("target") else p
        r = check(p, ln["text"]); cps = len(ln["text"]) / max(r["duration_s"], .1); bad = sum(i["type"] in ("missing_words", "no_speech_detected") for i in r["issues"])
        s = r["wer"] + .4 * bad + (.3 if (cps < 9 or cps > 22) and len(ln["text"]) > 14 else 0) + (.4 if r["duration_s"] > 1.5 + len(ln["text"]) / 8 else 0)
        if best is None or s < best[0]: best = (s, p, r)
    dst = os.path.join(ROOT, "public/voice", f"{C['prefix']}-{ln['id']}.wav"); dur, off = lv.clean(best[1], dst)
    words = script_words(ln["text"], [[w.get("word", w.get("text", "")).strip(), round(max(0, w["start"] - off), 2)] for w in best[2]["words"]])
    y, sr = sf.read(dst); n = int(np.ceil(len(y) / sr * 30)); env = [float(np.sqrt(np.mean(y[int(i * sr / 30):int((i + 1) * sr / 30)] ** 2) + 1e-9)) for i in range(n)]; m = max(env)
    out[ln["id"]] = {"dur": round(dur, 3), "text": ln["text"], "words": words, "env": [round(min(1, e / m * 1.25), 2) for e in env]}
    print(ln["id"], os.path.basename(best[1]), f"score {best[0]:.2f} {dur:.2f}s heard: {best[2]['heard']}", flush=True)
json.dump(out, open(f"{F}/voice.json", "w")); print("total speech", round(sum(v["dur"] for v in out.values()), 1), "s")
