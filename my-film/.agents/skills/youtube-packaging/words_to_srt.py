"""Build SRT subtitles from one or more speech_check.py --words files placed on the film timeline.
Usage: python words_to_srt.py out.srt words1.json@12.5 [words2.json@40.0 ...]
  @seconds = where that clip starts in the final film. Cues: <=42 chars per line, <=2 lines,
  1.0-6.0 s on screen, split at sentence punctuation or pauses > 0.4 s.
ASR text can be wrong: diff the SRT against the script before publishing (names, numbers)."""
import json, sys

def ts(t):
    h, r = divmod(max(0.0, t), 3600); m, s = divmod(r, 60)
    return f"{int(h):02}:{int(m):02}:{int(s):02},{int((s % 1) * 1000):03}"

cues, cur = [], []
def flush():
    if cur:
        cues.append([cur[0]["start"], max(cur[-1]["end"], cur[0]["start"] + 1.0), " ".join(w["word"] for w in cur)])
        cur.clear()

for spec in sys.argv[2:]:
    path, off = (spec.rsplit("@", 1) + ["0"])[:2]
    for w in json.load(open(path, encoding="utf8"))["words"]:
        w = {"word": w["word"], "start": w["start"] + float(off), "end": w["end"] + float(off)}
        text = " ".join(x["word"] for x in cur + [w])
        if cur and (len(text) > 84 or w["start"] - cur[-1]["end"] > 0.4 or w["end"] - cur[0]["start"] > 6.0):
            flush()
        cur.append(w)
        if w["word"][-1:] in ".!?":
            flush()
    flush()

with open(sys.argv[1], "w", encoding="utf8") as f:
    for i, (a, b, t) in enumerate(cues, 1):
        if len(t) > 42:                                 # break into two balanced lines at a space
            sp = [k for k, c in enumerate(t) if c == " "]
            k = min(sp, key=lambda k: abs(k - len(t) / 2)) if sp else len(t)
            t = t[:k] + "\n" + t[k + 1:]
        b = min(b, cues[i][0] - 0.05) if i < len(cues) else b
        f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{t}\n\n")
print(f"{len(cues)} cues -> {sys.argv[1]}")
