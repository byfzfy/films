"""Records a dialogue film with the permanent cast voices, start to finish: the one command the website uses.
  python -X utf8 studio/voice/cast_record.py <film> [line,line] [--fresh]
Only lines that are new, that say something else, or whose character got another voice are recorded (--fresh or named lines: these again). Kept lines keep their take.
Every new line gets eight takes; only takes in which whisper hears every word count, and of those the one that sounds most like the character wins. Nobody listens here: listen afterwards."""
import json, os, re, shutil, subprocess, sys, time
sys.path.insert(0, "studio/tools")
from models import gpu
film = sys.argv[1]; fresh = "--fresh" in sys.argv; named = next((a.split(",") for a in sys.argv[2:] if not a.startswith("--")), None); assert re.fullmatch(r"[a-z][\w-]*", film)
QW, AU = "D:/studio/venvs/qwen/Scripts/python.exe", "D:/studio/venvs/audio/Scripts/python.exe"; D, FD = f"D:/studio/voice/{film}", f"src/films/{film}"; os.makedirs(D, exist_ok=True)
load = lambda p, d: json.load(open(p, encoding="utf8")) if os.path.exists(p) else d
S = load(f"{FD}/script.json", None); assert S and S.get("prefix"), "script.json needs a prefix"; C = load(S.get("voices", "studio/series/mommy/voices.json"), {})["cast"]; G = {g["id"]: g for g in S["segments"]}; text = lambda g: " ".join(g["lines"])
assert not any(g.get('who') == 'narrator' for g in G.values()), 'a story with a narrator: use studio/voice/story_record.py'
bad = {g.get("who") for g in G.values()} - set(C); assert not bad, f"no voice for {', '.join(map(str, bad))}: make it first (skill mommy-shorts, section 3)"
V, R, made = load(f"{FD}/voice.json", {}), load(f"{D}/takes.json", {}), load(f"{D}/made_with.json", {}); now = {k: C[k].get("chosen_take") or C[k]["chosen"] for k in {g["who"] for g in G.values()}}
if named: assert set(named) <= set(G), "this line is not in the script"
keep = lambda i, g: i in V and V[i]["text"] == text(g) and V[i]["who"] == g["who"] and V[i]["file"] in R and os.path.exists(f"{D}/{V[i]['file']}") and made.get(g["who"], now[g["who"]]) == now[g["who"]]
todo = [i for i, g in G.items() if (named and i in named) or (not named and (fresh or not keep(i, g)))]; print(f"{len(todo)} of {len(G)} lines to record", flush=True)
def run(exe, *a, **env):
    p = subprocess.run([exe, "-X", "utf8", *a], creationflags=0x08000000, env={**os.environ, **env}, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf8", errors="replace"); print(p.stdout[-1500:], flush=True)
    if p.returncode: sys.exit(f"{os.path.basename(a[0])} stopped")
norm = lambda f: R[f].get("wer", 1) <= .01 and len(R[f].get("words", [])) == len(text(G[R[f]["line"]]).split())
good = lambda i: sorted((f for f, r in R.items() if r["line"] == i and norm(f)), key=lambda f: -R[f].get("like", 0))
if todo:
    old = [f for f, r in R.items() if r["line"] in todo or r["line"] not in G]  # takes of other words are put aside, never deleted
    if old:
        o = f"{D}/old-{time.strftime('%Y%m%d-%H%M%S')}"; os.makedirs(o)
        for f in old:
            if os.path.exists(f"{D}/{f}"): shutil.move(f"{D}/{f}", f"{o}/{f}")
            R.pop(f)
        json.dump(R, open(f"{D}/takes.json", "w", encoding="utf8"), indent=1)
    left = todo
    for n in range(3):
        with gpu("qwen3-tts-voicedesign"): run(QW, "studio/voice/cast_lines.py", film, "design", "4", ",".join(left), TAKE_ROUND=str(n))
        with gpu("qwen3-tts-voicedesign"): run(QW, "studio/voice/cast_lines.py", film, "clone", "4", ",".join(left), TAKE_ROUND=str(n))
        run(AU, "studio/voice/cast_pick.py", film, "check"); R = load(f"{D}/takes.json", {}); left = [i for i in left if not good(i)]
        if not left: break
    if left: sys.exit("These lines were not spoken clearly in 24 tries, so change their words a little: " + "; ".join(f'"{text(G[i])}"' for i in left))
P = {i: (V[i]["file"] if i not in todo else good(i)[0]) for i in G}; run(AU, "studio/voice/cast_pick.py", film, "make", ",".join(f"{i}={f}" for i, f in P.items()))
json.dump(now, open(f"{D}/made_with.json", "w", encoding="utf8")); print("recorded", ", ".join(todo) or "nothing new: every line is up to date")
