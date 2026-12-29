"""One command for a narration.  python -X utf8 studio/voice/narrate.py <film> [takes=3, a 4th only when it is needed] [parts=1]
Needs src/films/<film>/script.json: {prefix, segments: [{id, mood, lines}]}. Moods and the narrator are in studio/voice/director.json.
1 records whole-story takes (Qwen3-TTS, one heavy model at a time)  2 checks every word, cuts them into lines  3 blind listening test by Gemini  4 writes the winner into public/voice and voice.json
Stop and restart any time: finished takes are kept. Then look at studio/voice/README.md for replacing one line."""
import glob, json, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(f"{H}/../.."); sys.path.insert(0, f"{R}/studio/tools"); from models import gpu; from doing import doing
film = sys.argv[1]; ASKED = len(sys.argv) > 2; takes = int(sys.argv[2]) if ASKED else 3; GOOD = 8;  # three takes fit on the graphics card at once; a fourth one needs a second round of the same length (measured 2026-12-23: 261 s)
parts = int(sys.argv[3]) if len(sys.argv) > 3 else 1; B = f"D:/studio/voice/{film}/whole"; AU, QW = "D:/studio/venvs/audio/Scripts/python", "D:/studio/venvs/qwen/Scripts/python"; run = lambda *a: subprocess.run(a, cwd=R, check=True)
doing("Recording the narration", film)
WORDS = sum(len(l.split()) for g in json.load(open(f"{R}/src/films/{film}/script.json", encoding="utf8"))["segments"] if g.get("who", "narrator") == "narrator" for l in g["lines"]); SAME = parts == 1 and (WORDS > 200 or os.path.exists(f"{R}/src/films/{film}/voice_ref.json"))   # a chosen narrator is always followed, also for a few extra lines
if SAME: parts = min(9, -(-WORDS // 100)); print(f"{WORDS} words in {parts} parts (one take ends after 112 seconds), every part by the same person")
def reference():
    """the recording that says who speaks. src/films/<film>/voice_ref.json {"film": "other film"} = the narrator of that film; otherwise our main narrator"""
    q = f"{R}/src/films/{film}/voice_ref.json"
    if os.path.exists(q):
        o = json.load(open(q, encoding="utf8"))
        if o.get("teller"): c = json.load(open(f"{R}/studio/series/{o.get('series', 'town')}/voices.json", encoding="utf8"))["chosen"][o["teller"]]; os.makedirs(B, exist_ok=True); return c["wav"], c["txt"]   # one of our own storytellers, for example {"teller": "boy"} (Roblox Style town stories); "speed": 1.15 speaks faster without changing the pitch
        o = o["film"]; w = json.load(open(f"{R}/src/films/{o}/voice_choice.json"))["parts"]["0"]["chosen"]; d = f"D:/studio/voice/{o}/whole/{w}"; ids = json.load(open(d.rsplit("_t", 1)[0] + ".json")); G = json.load(open(f"{R}/src/films/{o}/script.json", encoding="utf8"))["segments"]; os.makedirs(B, exist_ok=True)
        open(f"{B}/reference.txt", "w", encoding="utf8").write(" ".join(l for g in G if g["id"] in ids for l in g["lines"])); return d + ".wav", f"{B}/reference.txt"
    return "D:/studio/voice/fallup/refs/A.wav", "D:/studio/voice/fallup/refs/A.txt"
def record():
    have = [k for k in range(takes) if all(os.path.exists(f"{B}/w{parts}{p}_t{k}.wav") for p in range(parts))]
    if len(have) < takes:
        with gpu("qwen3-tts-voicedesign"): run(QW, "studio/voice/gen_same.py", film, B, *reference(), str(takes), str(parts)) if SAME else run(QW, "studio/voice/gen_whole.py", f"src/films/{film}/script.json", B, str(takes - len(have)), str(parts), str(len(have)))
    run(AU, "-I", "studio/voice/cut_whole.py", film)
HEARD = {}
def tell(p, heard, **more): HEARD[p] = {"heard": heard, "by": "Gemini, blind" if heard else "measured by a program, nobody listened", **more}; json.dump({"parts": HEARD, "heard": all(x["heard"] for x in HEARD.values())}, open(f"{R}/src/films/{film}/voice_choice.json", "w"), indent=1)
def measured(f, p):
    """Gemini is away (no answer or no credits): the video goes on with the take that measures best, and the file says that nobody listened. Wrong words count most, then melody and loudness that move, then a normal pace."""
    code = """import sys, json, difflib, numpy as np, soundfile as sf, librosa
S, *F = sys.argv[1:]; sys.path.insert(0, "studio/tools"); from speech_check import norm; o = []; G = json.load(open(S, encoding="utf8"))["segments"]
for f in F:
    y, sr = sf.read(f, dtype="float32"); y = y if y.ndim == 1 else y.mean(1); y = librosa.resample(y, orig_sr=sr, target_sr=16000); q = librosa.yin(y, fmin=65, fmax=400, sr=16000, frame_length=1024, hop_length=256); r = librosa.feature.rms(y=y, frame_length=1024, hop_length=256)[0][:len(q)]; q = q[:len(r)][r > r.max() * .12]; b = f.replace("-tight.wav", ""); ids = json.load(open(b.rsplit("_t", 1)[0] + ".json")); A = norm(" ".join(" ".join(g["lines"]) for g in G if g["id"] in ids)); W = norm(" ".join(w["word"] for w in json.load(open(b + ".words.json")))); W = ["sixty" if x == "60" else x for x in W]
    miss = sum(max(i2 - i1, j2 - j1) for t, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, W, False).get_opcodes() if t != "equal") / max(1, len(A)); o.append(dict(file=f, wrong=round(miss, 3), melody=round(float(np.std(12 * np.log2(q / np.median(q)))), 2), loud=round(float(np.std(20 * np.log10(r[r > r.max() * .05]))), 2), pace=round(len(A) / (len(y) / 16000) * 60)))
print(json.dumps(o))"""
    r = subprocess.run([AU, "-c", code, f"src/films/{film}/script.json", *f], cwd=R, check=True, capture_output=True, text=True, encoding="utf8", creationflags=0x08000000); L = json.loads(r.stdout.strip().splitlines()[-1]); mid = sorted(x["pace"] for x in L)[len(L) // 2]; K_ = json.load(open(f"{B}/like.json")) if SAME and os.path.exists(f"{B}/like.json") else {}; [x.update(like=K_.get(re.sub("-tight.wav$", "", os.path.basename(x["file"])))) for x in L if K_]; top = max((x.get("like") or 0 for x in L), default=0); L = [x for x in L if (x.get("like") or top) >= top - .06]   # a take that sounds like somebody else is out
    best = min(L, key=lambda x: (x["wrong"] > .03, round(x["wrong"], 2), -min(x["melody"], 4.5) - .3 * min(x["loud"], 9) + abs(x["pace"] - mid) / 25)); name = re.sub("-tight.wav$", "", os.path.basename(best["file"])); tell(p, False, takes=[{**x, "file": os.path.basename(x["file"])} for x in L], chosen=name); print("Gemini is away. Nobody listened: the take was chosen by measuring", L, "->", name); return name
def choose():
    doing("Choosing the best narration", film); win = []; low = 10
    for p in range(parts):
        f = sorted(glob.glob(f"{B}/w{parts}{p}_t?-tight.wav")); o = f"{B}/blind{p}.json"
        if os.environ.get("STUDIO_EAR"): win.append(measured(f, p)); continue   # nobody can listen: the measured take, and the file says so
        run("node", "studio/tools/listen.mjs", o, "3", *f); J = json.load(open(o)); tell(p, bool(J["rounds_ok"]))
        if not J["rounds_ok"]: win.append(measured(f, p)); continue
        best = min(J["results"], key=lambda r: r["rank"]); win.append(re.sub("-tight.wav$", "", os.path.basename(best["file"]))); H_ = best.get("human"); H_ = [x for x in (H_ if isinstance(H_, list) else [H_]) if isinstance(x, (int, float))]; low = min(low, sum(H_) / len(H_) if H_ else 0)
    return win, low
record(); win, low = choose()
if not ASKED and low < GOOD: print(f"the best of three sounds human to only {low:.1f} of 10: a fourth take is recorded"); takes = 4; doing("Recording one more narration", film); record(); win, low = choose()
FAST = json.load(open(f"{R}/src/films/{film}/voice_ref.json", encoding="utf8")).get("speed") if os.path.exists(f"{R}/src/films/{film}/voice_ref.json") else None
print("winner:", win); run(AU, "-I", "studio/voice/cut_whole.py", film, "--final", ",".join(win), *(["--speed", str(FAST)] if FAST else []))
