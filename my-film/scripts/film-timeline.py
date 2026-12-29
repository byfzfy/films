"""Timeline for any narrated 3D film from the measured voice files, 30 fps:  python scripts/film-timeline.py <film>
Reads src/films/<film>/script.json + voice.json (scripts/pick-voice.py), writes timeline.json."""
import json, math, os, sys
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../src/films", sys.argv[1])
S = json.load(open(f"{F}/script.json", encoding="utf8")); V = json.load(open(f"{F}/voice.json", encoding="utf8")); f = 0; out = []
for x in S:
    v = V[x["id"]]; n = math.ceil(v["dur"] * 30); lead = 4; dur = lead + n + x.get("gap", 5) + (3 if x["r"] == "narrator" else 5)
    out.append(dict(id=x["id"], r=x["r"], e=x.get("e"), t=x["t"], **{"from": f}, say=f + lead, n=n, dur=dur, env=v["env"] if x["r"] != "narrator" else [], words=v["words"])); f += dur
json.dump(dict(total=f, lines=out), open(f"{F}/timeline.json", "w")); print(f, "frames", f"{f / 30 / 60:.2f} min")
