"""Kid takes for the lies film: raise each take to a child's pitch, keep the best one that still fits the locked timeline.
  D:/studio/venvs/audio/Scripts/python -I -X utf8 scripts/kid-voices.py    (takes come from D:/studio/voice/lies-kid)"""
import glob, importlib.util, json, math, os, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, ".."); sys.path[:0] = [H, os.path.join(R, "studio", "tools")]
import numpy as np, soundfile as sf
from speech_check import check
sp = importlib.util.spec_from_file_location("lv", os.path.join(H, "life-voice.py")); lv = importlib.util.module_from_spec(sp); sp.loader.exec_module(lv)
def f0(y, s):
    o = []
    for i in range(0, len(y) - 2048, 512):
        w = y[i:i + 2048] - y[i:i + 2048].mean()
        if np.sqrt((w ** 2).mean()) < .03: continue
        a = np.correlate(w, w, "full")[2047:]; lo, hi = int(s / 500), int(s / 75); k = lo + int(np.argmax(a[lo:hi]))
        if a[k] > .45 * a[0]: o.append(s / k)
    return float(np.median(o)) if o else 180.
C = json.load(open("D:/studio/voice/lies-kid.json", encoding="utf8")); F = f"{R}/src/films/lies"; V = json.load(open(f"{F}/voice.json")); T = json.load(open(f"{F}/timeline.json")); L = {x["id"]: x for x in T["lines"]}; done = []
for ln in C["lines"]:
    i = ln["id"]; best = None; room = L[i]["dur"] - 4
    for p in sorted(glob.glob(f"D:/studio/voice/lies-kid/{i}_t*.wav")):
        y, s = sf.read(p); y = y if y.ndim == 1 else y.mean(1); g = f0(y, s); up = min(1.34, max(1, ln["target"] / g)); n = int(len(y) / up); z = np.interp(np.arange(n) * up, np.arange(len(y)), y); q = p.replace("lies-kid", "lies-kid-up"); os.makedirs(os.path.dirname(q), exist_ok=True); sf.write(q, z, s)
        r = check(q, ln["text"]); d = r["duration_s"]; bad = r["wer"] + max(0, d * 30 - room - 6) * .05 + abs(g * up / ln["target"] - 1) * .5
        if best is None or bad < best[0]: best = (bad, q, r, g * up)
    dst = f"{R}/public/voice/lie-{i}.wav"; dur, off = lv.clean(best[1], dst); y, s = sf.read(dst); n = math.ceil(len(y) / s * 30)
    env = [float(np.sqrt(np.mean(y[int(a * s / 30):int((a + 1) * s / 30)] ** 2) + 1e-9)) for a in range(n)]; m = max(env); w = [[x.get("word", x.get("text", "")).strip(), round(max(0, x["start"] - off), 2)] for x in best[2]["words"]]
    V[i] = dict(dur=round(dur, 3), text=ln["text"], words=w, env=[round(min(1, e / m * 1.25), 2) for e in env]); L[i].update(n=n, env=V[i]["env"], words=w); done.append([L[i]["from"], L[i]["from"] + L[i]["dur"]])
    print(i, os.path.basename(best[1]), f"{best[0]:.2f} {best[3]:.0f}Hz n={n} room={room} heard: {best[2]['heard']}", flush=True)
json.dump(V, open(f"{F}/voice.json", "w")); json.dump(T, open(f"{F}/timeline.json", "w")); json.dump(done, open("D:/studio/voice/lies-redo.json", "w"))
