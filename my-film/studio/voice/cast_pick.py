"""Chooses the take of every line of a dialogue film and writes what the animation needs: word times, loudness and mouth shapes.
  D:/studio/venvs/audio/Scripts/python -X utf8 studio/voice/cast_pick.py <film> check            words heard in every take (whisper) -> takes.json
  ... <film> make [line=file,line=file]                                                         best takes (or the ones named) -> public/voice, voice.json
Mouth shapes: the sounds of each word come from espeak, spread inside the word's own time; lips that must close (m b p) stay closed for two pictures at least."""
import json, math, os, re, subprocess, sys, numpy as np, soundfile as sf, librosa
from difflib import SequenceMatcher
sys.path.append(os.path.dirname(os.path.abspath(__file__))); from spoken import spoken
film, mode = sys.argv[1], sys.argv[2]; D, FD = f"D:/studio/voice/{film}", f"src/films/{film}"; S = json.load(open(f"{FD}/script.json", encoding="utf8")); T = f"{D}/takes.json"; R = json.load(open(T, encoding="utf8")); G = {g["id"]: g for g in S["segments"]}; norm = lambda x: re.sub(r"[^a-z' ]", "", spoken(x).lower().replace("-", " ")).split()
def save(): json.dump(R, open(T + ".part", "w", encoding="utf8"), indent=1); os.replace(T + ".part", T)  # never a half-written list
def words(m, f): return [[w.word.strip(), round(w.start, 3), round(w.end, 3), round(w.probability, 2)] for s in m.transcribe(f, language="en", word_timestamps=True, beam_size=5, condition_on_previous_text=False)[0] for w in s.words]
def wer(a, b):
    d = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        p, d[0] = d[0], i
        for j, y in enumerate(b, 1): p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (x != y))
    return d[-1] / max(1, len(a))
if mode == "check":
    from faster_whisper import WhisperModel
    m = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=6)
    for f, r in sorted(R.items()):
        if "wer" in r: continue
        save(); w = words(m, f"{D}/{f}"); r["heard"] = " ".join(q[0] for q in w); r["wer"] = round(wer(norm(" ".join(G[r["line"]]["lines"])), norm(r["heard"])), 2); r["words"] = w; print(f, r["sec"], r.get("like"), r["wer"], r["heard"] if r["wer"] else "", flush=True)
    save(); sys.exit(0)
VIS = {**{c: "MBP" for c in "mbp"}, **{c: "FV" for c in "fv"}, **{c: "E" for c in "iɪeɛsztdnkgjŋhxʔɾ"}, **{c: "AI" for c in "aæɑʌɐəɜɚ"}, **{c: "O" for c in "oɔɒ"}, **{c: "U" for c in "uʊwʃʒɹr"}, **{c: "L" for c in "lθð"}}; VOW = set("iɪeɛaæɑʌɐəɜɚoɔɒuʊ")
SIZE = dict(MBP=1, FV=1, E=.95, AI=1.05, O=1, U=.95, L=.8)
def ipa(ws):
    exe = os.path.abspath("tools/piper/venv/Scripts/python.exe"); c = "import sys,json,espeakng_loader as e;from phonemizer.backend.espeak.wrapper import EspeakWrapper as W;W.set_library(e.get_library_path());hasattr(W,'set_data_path') and W.set_data_path(e.get_data_path());from phonemizer import phonemize;L=json.load(sys.stdin);print(json.dumps([phonemize(w,language='en-us',backend='espeak',strip=True) for w in L]))"
    p = subprocess.run([exe, "-X", "utf8", "-c", c], input=json.dumps(ws), capture_output=True, text=True, encoding="utf8", creationflags=0x08000000); assert p.returncode == 0, p.stderr[-600:]; return json.loads(p.stdout.strip().splitlines()[-1])
def mouth(W, env):
    """[[time, shape, how much]] : the moment each shape is reached"""
    P = ipa([re.sub(r"[^\w']", "", w[0]) for w in W]); O = []; loud = lambda t: env[max(0, min(len(env) - 1, int(t * 30)))]; ends = [w[2] for w in W]; end = len(env) / 30
    for n_, ((w, a, b, *_), ph) in enumerate(zip(W, P)):
        # the word finder often stops before the voice does: a word lasts as long as it can be heard, up to the next one
        nx = W[n_ + 1][1] if n_ + 1 < len(W) else end; b = min(b, nx) if nx > a + .06 else b; lim = min(nx, b + .40); u = b
        while u < lim and loud(u) > .10: u += 1 / 60
        b = max(b, min(u, lim)); lo = max(a - .14, ends[n_ - 1] if n_ else 0)
        while a > lo and loud(a - 1 / 30) > .10: a -= 1 / 60
        q = []
        for c in ph:
            if c == "ː" and q: q[-1][1] += .7
            elif c in VIS: q.append([VIS[c], 1.7 if c in VOW else .8, c in VOW])
        if not q: continue
        # consonants are short however slowly the word is spoken: the vowels get the time that is left
        c_ = min(.075, (b - a) / len(q)); vs = sum(x[1] for x in q if x[2]); left = max(0, (b - a) - c_ * sum(1 for x in q if not x[2])); t = a
        for i, (v, n, vo) in enumerate(q):
            d = left * n / vs if vo and vs else c_ if vs else (b - a) / len(q)
            if v == "E" and not vo and d < .07 and 0 < i < len(q) - 1: t += d; continue   # quick tongue sounds do not move the lips
            e = env[min(len(env) - 1, int((t + d / 2) * 30))]; O.append([round(t + d * (.35 if vo else .3), 3), v, round(SIZE[v] * (1 if v in ("MBP", "FV") else (.82 if vo else .62) + .36 * e), 2)])
            if v == "MBP": O.append([round(max(t + d * .3 + .055, t + d * .9), 3), v, 1])
            t += d
        O.append([round(b + .03, 3), "rest", 0])
    O.sort(key=lambda x: x[0]); o = []
    for x in O:
        if o and x[0] - o[-1][0] < .034:
            if o[-1][1] == "MBP" and x[1] != "MBP": x = [round(o[-1][0] + .034, 3), *x[1:]]
            elif x[1] == "rest": continue
            else: o.pop()
        o.append(x)
    return o
C = dict(x.split("=") for x in sys.argv[3].split(",")) if len(sys.argv) > 3 else {}; V = {}; pre = S["prefix"]; os.makedirs("public/voice", exist_ok=True)
for i, g in G.items():
    c = sorted((f for f, r in R.items() if r["line"] == i), key=lambda f: (R[f]["wer"] > .01, -R[f].get("like", 0))); f = C.get(i, c[0]); r = R[f]; y, sr = librosa.load(f"{D}/{f}", sr=48000, mono=True)
    n = librosa.feature.rms(y=y, frame_length=2048, hop_length=480)[0]; on = np.nonzero(n > .02 * n.max())[0]; a = max(0, on[0] * 480 - 1440); b = min(len(y), (on[-1] + 1) * 480 + 3840); y = y[a:b]; y[:480] *= np.linspace(0, 1, 480); y[-2400:] *= np.linspace(1, 0, 2400) ** 2; act = np.abs(y) > .05 * np.abs(y).max(); y *= g.get("level", .09) / np.sqrt(np.mean(y[act] ** 2)); k = np.abs(y).max(); y = np.tanh(y * 1.0) if k > .9 else y; sf.write(f"public/voice/{pre}-{i}.wav", y, 48000)
    e = librosa.feature.rms(y=y, frame_length=3200, hop_length=1600)[0]; e = [round(float(x), 2) for x in np.clip(e / np.percentile(e, 92), 0, 1)]; t0 = a / 48000; W = [[w, round(max(0, p - t0), 3), round(min(len(y) / 48000, max(p + .06, q - t0)), 3)] for w, p, q, _ in r["words"]]; own = " ".join(g["lines"]).split(); assert len(own) == len(W), (i, own, W); W = [[o, *w[1:]] for o, w in zip(own, W)]
    V[i] = dict(who=g["who"], file=f, like=r.get("like"), dur=round(len(y) / 48000, 2), text=" ".join(g["lines"]), words=[w[:2] for w in W], env=e, mouth=mouth(W, e)); print(i, f, V[i]["dur"], "alike", r.get("like"), "|", " ".join(f"{m[1]}" for m in V[i]["mouth"][:14]))
json.dump(V, open(f"{FD}/voice.json", "w", encoding="utf8"), indent=1, ensure_ascii=False)
