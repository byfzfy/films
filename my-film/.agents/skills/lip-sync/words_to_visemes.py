"""Turn speech_check.py --words output into a frame-by-frame viseme track for ToonFigure / Blender shape keys.
Usage: python words_to_visemes.py words.json out_visemes.json [--fps 30] [--lead 2] [--offset 0.0]
  --lead   frames the mouth shape appears BEFORE the sound (1-2 is natural; 0 looks late)
  --offset seconds where this clip starts in the film timeline
Viseme set: rest, AI, E, O, U, MBP, FV, L  (grapheme heuristic: good enough for cartoon mouths,
not phoneme-accurate; always eyeball M/B/P closures in a still sequence).
Output: {"fps":..,"keys":[{"frame":F,"viseme":V},...], "stats":{...}} with one key per change."""
import json, re, sys

def arg(k, d):
    return type(d)(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d

FPS, LEAD, OFF = arg("--fps", 30), arg("--lead", 2), arg("--offset", 0.0)
RULES = [("mb|bb|mm|pp|[mbp]", "MBP"), ("ph|[fv]", "FV"), ("ll|[l]", "L"), ("oo|ou|w|[u]", "U"),
         ("o", "O"), ("ee|ea|[ei]|y", "E"), ("a", "AI"), ("[a-z]", None)]

def word_visemes(w):
    w, out = re.sub(r"[^a-z]", "", w.lower()), []
    i = 0
    while i < len(w):
        for pat, vis in RULES:
            m = re.match(pat, w[i:])
            if m:
                if vis and (not out or out[-1] != vis):
                    out.append(vis)
                i += len(m.group(0)); break
    return out or ["E"]          # numbers/symbols -> generic open mouth

def main():
    words = json.load(open(sys.argv[1], encoding="utf8"))["words"]
    frames = {}
    def put(t, v):
        f = max(0, round((t + OFF) * FPS) - LEAD)
        frames[f] = v
    last_end = 0.0
    for wd in words:
        if wd["start"] - last_end > 0.15:            # pause -> close the mouth
            put(last_end + 0.05, "rest")
        vis = word_visemes(wd["word"]); dur = max(0.06, wd["end"] - wd["start"])
        step = max(2 / FPS, dur / len(vis))           # every shape held >= 2 frames or it flickers
        for k, v in enumerate(vis):
            t = wd["start"] + k * step
            if t < wd["end"]:
                put(t, v)
        last_end = wd["end"]
    put(last_end + 0.05, "rest")
    keys, prev = [], None
    for f in sorted(frames):
        if frames[f] != prev:
            keys.append({"frame": f, "viseme": frames[f]}); prev = frames[f]
    holds = [b["frame"] - a["frame"] for a, b in zip(keys, keys[1:])]
    stats = {"words": len(words), "keys": len(keys), "min_hold_frames": min(holds) if holds else 0,
             "flicker_keys_lt2f": sum(1 for h in holds if h < 2), "lead_frames": LEAD,
             "uses": {v: sum(1 for k in keys if k["viseme"] == v) for v in sorted({k["viseme"] for k in keys})}}
    json.dump({"fps": FPS, "keys": keys, "stats": stats}, open(sys.argv[2], "w"), indent=1)
    print(json.dumps(stats))

main()
