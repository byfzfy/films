"""Pick and clean the promo Short's Chatterbox takes, then write timings and lip-sync for it.
  D:/studio/venvs/audio/Scripts/python -I scripts/promo-voice.py
Reads D:/studio/voice/life/promo, writes public/voice/promo-<id>.wav and src/films/life-promo/voice.json."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path[:0] = [HERE, os.path.join(ROOT, "studio", "tools")]
import importlib.util
import numpy as np
import soundfile as sf
from speech_check import check
spec = importlib.util.spec_from_file_location("life_voice", os.path.join(HERE, "life-voice.py"))
lv = importlib.util.module_from_spec(spec); spec.loader.exec_module(lv)
D = "D:/studio/voice/life/promo"
out = {}
for ln in json.load(open(os.path.join(ROOT, "src/films/life-promo/cast.json"), encoding="utf8"))["lines"]:
    best = None
    for k in range(3):
        p = f"{D}/{ln['id']}_t{k}.wav"
        if not os.path.exists(p): continue
        r = check(p, ln["text"])
        cps = len(ln["text"]) / max(r["duration_s"], 0.1)
        bad = sum(i["type"] in ("missing_words", "no_speech_detected") for i in r["issues"])
        s = r["wer"] + 0.4 * bad + (0.3 if cps < 9 or cps > 22 else 0)
        if best is None or s < best[0]: best = (s, k, r)
    dst = os.path.join(ROOT, "public/voice", f"promo-{ln['id']}.wav")
    dur, off = lv.clean(f"{D}/{ln['id']}_t{best[1]}.wav", dst)
    words = [[w.get("word", w.get("text", "")).strip(), round(max(0, w["start"] - off), 2)] for w in best[2]["words"]]
    out[ln["id"]] = {"dur": round(dur, 3), "text": ln["text"], "words": words}
    print(ln["id"], f"take {best[1]} score {best[0]:.2f} {dur:.2f}s heard: {best[2]['heard']}")
json.dump(out, open(os.path.join(ROOT, "src/films/life-promo/voice.json"), "w"), indent=1)
print("total speech", round(sum(v["dur"] for v in out.values()), 1), "s")
