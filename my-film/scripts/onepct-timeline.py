"""Timeline for the 1% story from the measured voice files. Frames at 30 fps. Writes src/films/onepct/timeline.json."""
import json, os, wave
import numpy as np
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); F = f"{R}/src/films/onepct"
S = json.load(open(f"{F}/script.json", encoding="utf8")); V = json.load(open(f"{F}/voice.json", encoding="utf8"))
f = 0; out = []
for x in S:
    w = wave.open(f"{R}/public/voice/one-{x['id']}.wav"); sr = w.getframerate(); y = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768; w.close()
    n = int(np.ceil(len(y) / sr * 30)); env = [float(np.sqrt(np.mean(y[int(i * sr / 30):int((i + 1) * sr / 30)] ** 2) + 1e-9)) for i in range(n)]; m = max(env); env = [round(min(1, e / m * 1.25), 2) for e in env]
    lead = 5; dur = lead + n + x.get("gap", 6) + (4 if x["r"] == "narrator" else 6)
    out.append(dict(id=x["id"], r=x["r"], t=x["t"], **{"from": f}, say=f + lead, n=n, dur=dur, env=env if x["r"] != "narrator" else [], words=V[x["id"]]["words"])); f += dur
json.dump(dict(total=f, lines=out), open(f"{F}/timeline.json", "w")); print(f, "frames", f"{f / 30 / 60:.2f} min")
