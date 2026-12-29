"""Cut whole-story takes into segments, measure them and (with --final) write the voice files of the film.
  D:/studio/venvs/audio/Scripts/python -I studio/voice/cut_whole.py <film>                       table of all takes + D:/studio/voice/<film>/whole/<take>-tight.wav for listening tests
  ... <film> --final <take, or part0take,part1take> [--speed 1.0] [id=file.wav ...] [--only s13]              public/voice, voice.json, voice_report.json;  id=file replaces one segment by another recording"""
import glob, json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "../tools")]
import numpy as np, soundfile as sf, difflib
from assemble import script_words, tighten, lv, ROOT
from speech_check import transcribe, norm
film = sys.argv[1]; B = f"D:/studio/voice/{film}/whole"; S = json.load(open(f"{ROOT}/src/films/{film}/script.json", encoding="utf8")); G = {g["id"]: g for g in S["segments"]}; FIN = "--final" in sys.argv; SPEED = float(sys.argv[sys.argv.index("--speed") + 1]) if "--speed" in sys.argv else 1.0
def cut(p):
    ids = json.load(open(p.rsplit("_t", 1)[0] + ".json")); C = p[:-4] + ".words.json"
    if not os.path.exists(C): json.dump(transcribe(p)[0], open(C, "w"))
    W = json.load(open(C)); text = " ".join(" ".join(G[i]["lines"]) for i in ids); a, b = norm(text), norm(" ".join(w["word"] for w in W)); b = ["sixty" if x == "60" else x for x in b]; sm = difflib.SequenceMatcher(None, a, b, False); err = sum(max(i2 - i1, j2 - j1) for o, i1, i2, j1, j2 in sm.get_opcodes() if o != "equal"); T = script_words(text, [[w["word"], w["start"]] for w in W]); E = script_words(text, [[w["word"], w["end"]] for w in W]); out = {}; k = 0; y, sr = sf.read(p, dtype="float32"); h = int(sr * .01); r = np.array([np.sqrt(np.mean(y[i:i + h] ** 2) + 1e-12) for i in range(0, len(y), h)]); q = [0.]
    for i in ids[:-1]:  # cut at the quietest moment between two segments
        k += len(" ".join(G[i]["lines"]).split()); t0, t1 = E[k - 1][1] - .05, T[k][1] + .06; a_, b_ = int(t0 * 100), max(int(t0 * 100) + 3, int(t1 * 100)); z = r[a_:b_]; low = np.where(z < z.min() * 1.6)[0]; q.append((a_ + low[len(low) // 2]) / 100)
    q.append(len(y) / sr)
    for i, s, e in zip(ids, q, q[1:]): out[i] = y[int(s * sr):int(e * sr)]
    return out, sr, err / len(a), len(y) / sr, b if err else []
def build(sel):
    P = {}
    for p in sel: P.update(cut(p)[0]); sr = cut(p)[1]
    return P, sr
if not FIN:
    for p in sorted(glob.glob(f"{B}/w??_t?.wav")): p = p.replace("\\", "/"); o, sr, wer, d, b = cut(p); y = np.concatenate([np.concatenate([tighten(v.copy(), sr, .42), np.zeros(int(.12 * sr), np.float32)]) for v in o.values()]); sf.write(p[:-4] + "-tight.wav", y, sr); print(os.path.basename(p), f"wer {wer:.3f} length {d:.1f}s tight {len(y) / sr:.1f}s", {k: round(len(v) / sr, 1) for k, v in o.items()}, " ".join(b)[:900] if wer > .02 else "", flush=True)
else:
    sel = [f"{B}/{q}.wav" for q in sys.argv[sys.argv.index("--final") + 1].split(",")]; P, sr = build(sel); ONLY = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else None; J_ = lambda n: json.load(open(f"{ROOT}/src/films/{film}/{n}", encoding="utf8")) if ONLY else {}; rep = J_("voice_report.json"); V = J_("voice.json"); force = dict(a.split("=", 1) for a in sys.argv if "=" in a); tmp = f"{B}/tidy"; os.makedirs(tmp, exist_ok=True)
    for g in S["segments"]:
        if ONLY and g["id"] not in ONLY: continue
        i = g["id"]; text = " ".join(g["lines"]); assert i in P or i in force, f"{i}: no recording, give {i}=file.wav"; y = P.get(i); s_ = sr
        if i in force: y, s_ = sf.read(force[i], dtype="float32")
        a = f"{tmp}/{i}.wav"; b = f"{tmp}/{i}-s.wav"; sf.write(a, tighten(y.copy(), s_, .90 if g.get("who", "narrator") != "narrator" else .60 if g["mood"] in ("terror", "discovery", "tender", "payoff") else .32), s_)
        if SPEED != 1: subprocess.run(["D:/studio/tools/ffmpeg/bin/ffmpeg", "-y", "-loglevel", "error", "-i", a, "-af", f"rubberband=tempo={SPEED}:formant=preserved", b], check=True)
        else: b = a
        dst = f"{ROOT}/public/voice/{S['prefix']}-{i}.wav"; dur, _ = lv.clean(b, dst); W, _ = transcribe(dst); y, sr2 = sf.read(dst); n = int(np.ceil(len(y) / sr2 * 30)); env = [float(np.sqrt(np.mean(y[int(j * sr2 / 30):int((j + 1) * sr2 / 30)] ** 2) + 1e-9)) for j in range(n)]; m = max(env); V[i] = dict(dur=round(dur, 3), text=text, words=script_words(text, [[w["word"], round(w["start"], 2)] for w in W]), env=[round(min(1, e / m * 1.25), 2) for e in env]); rep[i] = dict(source=force.get(i, sel), heard=" ".join(w["word"] for w in W), seconds=round(dur, 2)); print(i, round(dur, 2), rep[i]["heard"], flush=True)
    json.dump(V, open(f"{ROOT}/src/films/{film}/voice.json", "w")); json.dump(rep, open(f"{ROOT}/src/films/{film}/voice_report.json", "w"), indent=1); print("speech", round(sum(v["dur"] for v in V.values()), 1), "s")
