"""Last touch on the voice files of a film: cuts off slivers of a neighbouring word at the edges and gives chosen moments a longer pause. No word is changed.
  D:/studio/venvs/audio/Scripts/python -X utf8 studio/voice/polish.py <film> [--from-now]
Pauses come from script.json: "beats": {"<line id>": [["<word>", seconds to add after it], ...]}   (first place where the word stands; "word#2" = the second one)
Always works from the untouched copies in D:/studio/voice/<film>/plain, so it can be run again. --from-now takes the files in public/voice as the new untouched copies (after new takes); "--from-now=i3b,i4a" only these lines."""
import json, os, shutil, sys, numpy as np, soundfile as sf
film = sys.argv[1]; R = os.path.abspath(f"{os.path.dirname(os.path.abspath(__file__))}/../.."); FD = f"{R}/src/films/{film}"; S = json.load(open(f"{FD}/script.json", encoding="utf8")); P = f"D:/studio/voice/{film}/plain"; now = next((a for a in sys.argv if a.startswith("--from-now")), None); ids = [g["id"] for g in S["segments"]]; pub = lambda i: f"{R}/public/voice/{S['prefix']}-{i}.wav"
V = json.load(open(f"{FD}/voice.json", encoding="utf8"))
if now or not os.path.isdir(P):
    os.makedirs(P, exist_ok=True); some = now.split("=")[1].split(",") if now and "=" in now else ids; old = json.load(open(f"{P}/voice.json", encoding="utf8")) if os.path.exists(f"{P}/voice.json") else {}
    for i in some: shutil.copy(pub(i), f"{P}/{i}.wav"); old[i] = V[i]
    json.dump(old, open(f"{P}/voice.json", "w", encoding="utf8"))
who = {g["id"]: g.get("who", "narrator") for g in S["segments"]}  # a breath before a character speaks is acting and stays
O = json.load(open(f"{P}/voice.json", encoding="utf8")); B = S.get("beats", {}); h_ = .01
for i in ids:
    v = json.loads(json.dumps(O[i])); y, sr = sf.read(f"{P}/{i}.wav"); m = y if y.ndim == 1 else y.mean(1); h = int(sr * h_); e = np.array([np.sqrt(np.mean(m[k:k + h] ** 2)) + 1e-7 for k in range(0, len(m), h)]); on = 20 * np.log10(e / np.percentile(e, 95)) > -36; I = []; k = 0
    while k < len(on):  # islands of sound; gaps under 60 ms belong together
        if on[k]:
            j = k
            while j < len(on) and on[j:j + 6].any(): j += 1
            I.append((k, j)); k = j
        else: k += 1
    a, b = 0, len(m); w0 = v["words"][0][1]
    if who[i] == "narrator" and len(I) > 1 and (I[0][1] - I[0][0]) * h_ < .16 and (I[1][0] - I[0][1]) * h_ > .14: a = max(0, int((I[1][0] * h_ - .05) * sr)); print(i, "sliver at the start", round(I[0][0] * h_, 2), round(I[0][1] * h_, 2))
    if who[i] == "narrator" and len(I) > 1 and (I[-1][1] - I[-1][0]) * h_ < .10 and (I[-1][0] - I[-2][1]) * h_ > .16: b = int((I[-2][1] * h_ + .06) * sr); print(i, "sliver at the end", round(I[-1][0] * h_, 2))
    y = y[a:b].copy(); f = int(.008 * sr); r = np.linspace(0, 1, f).reshape((-1,) + (1,) * (y.ndim - 1)); y[:f] *= r; f = int((.008 if who[i] == "narrator" else .06) * sr); y[-f:] *= np.linspace(1, 0, f).reshape((-1,) + (1,) * (y.ndim - 1)); W = [[w, max(0., t - a / sr)] for w, t in v["words"]]; m = y if y.ndim == 1 else y.mean(1)
    for name, sec in B.get(i, []):
        word, nth = (name.split("#") + ["1"])[:2]; k = [q for q, w in enumerate(W) if w[0] == word][int(nth) - 1]; assert k + 1 < len(W), (i, name); t0, t1 = W[k][1] + .20, W[k + 1][1] + .12; z = np.array([np.sqrt(np.mean(m[int(t * sr):int(t * sr) + h * 2] ** 2)) for t in np.arange(t0, t1, .01)]); low = np.where(z < z.min() * 1.7 + 1e-5)[0]; tight = len(low) < 5; c = int((t0 + (int(z.argmin()) if tight else low[len(low) // 2]) * .01 + (0 if tight else .01)) * sr); print(i, name, 'cut at', round(c / sr, 2), 'next word', round(W[k + 1][1], 2)); n = int(sec * sr); f = int((.045 if tight else .012) * sr); r = np.linspace(0, 1, f).reshape((-1,) + (1,) * (y.ndim - 1)); L_, R_ = y[:c].copy(), y[c:].copy(); L_[-f:] *= r[::-1]; f = int(.008 * sr); R_[:f] *= np.linspace(0, 1, f).reshape((-1,) + (1,) * (y.ndim - 1)); y = np.concatenate([L_, np.zeros((n,) + y.shape[1:]), R_]); m = y if y.ndim == 1 else y.mean(1); W = [[w, t + sec if q > k else t] for q, (w, t) in enumerate(W)]
        if z.min() > .02: print(i, name, "no quiet place, level", round(float(z.min()), 3))
    n = int(np.ceil(len(m) / sr * 30)); env = [float(np.sqrt(np.mean(m[int(j * sr / 30):int((j + 1) * sr / 30)] ** 2) + 1e-9)) for j in range(n)]; top = max(env); v.update(dur=round(len(m) / sr, 3), words=[[w, round(t, 2)] for w, t in W], env=[round(min(1, q / top * 1.25), 2) for q in env]); V[i] = v; sf.write(pub(i), y, sr)
json.dump(V, open(f"{FD}/voice.json", "w", encoding="utf8")); print("speech", round(sum(V[i]["dur"] for i in ids), 1), "s")
