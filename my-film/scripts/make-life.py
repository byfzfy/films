# Builds the cast file for the life film from src/films/life/scenes.json (narration + voiced bubbles + chapter titles).
#   tools/piper/venv/Scripts/python scripts/make-life.py  -> writes out/speech/life-*.wav via make-cast logic
import json, os, sys
ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.dirname(__file__))
sc = json.load(open(os.path.join(ROOT, "src/films/life/scenes.json"), encoding="utf8"))
NUM = ["zero","one","two","three","four","five","six","seven","eight","nine"]
lines = []
for i, s in enumerate(sc):
    if "ch" in s:
        lines.append({"id": f"c{i:03d}", "role": "narrator", "text": f"Chapter {NUM[int(s['ch'][0])]}. {s['ch'][1].title()}."})
    lines.append({"id": f"n{i:03d}", "role": "narrator", "text": s["t"]})
    b = s.get("b")
    if b and len(b) > 2 and b[2]:
        lines.append({"id": f"b{i:03d}", "role": b[0], "text": b[1]})
cast = {"prefix": "life", "roles": {"narrator": ["bm_george", 0.9], "you": ["am_michael", 0.94], "twin": ["bm_fable", 1.02],
        "mom": ["af_heart", 0.95], "doc": ["af_bella", 0.95], "coach": ["am_fenrir", 0.95], "scout": ["am_puck", 1.0], "maya": ["af_bella", 1.0]},
        "lines": lines}
out = os.path.join(ROOT, "out", "life-cast.json")
json.dump(cast, open(out, "w", encoding="utf8"), indent=1)
w = sum(len(s["t"].split()) for s in sc)
print(len(sc), "scenes,", len(lines), "lines,", w, "narration words ->", out)
