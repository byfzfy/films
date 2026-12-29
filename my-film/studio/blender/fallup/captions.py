"""D:/studio/venvs/audio/Scripts/python -X utf8 studio/blender/fallup/captions.py     run after `film.py data`
A word after a pause was marked where the pause ends too early, so its caption came 0.2 to 0.4 s before the voice. This moves such a word to the moment the voice really starts. Only film.json (captions) changes, not the pictures."""
import json, os
import numpy as np, soundfile as sf
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../..")); P = f"{R}/src/films/fallup/film.json"; d = json.load(open(P, encoding="utf8"))
moved = []
for l in d["lines"]:
    f = f"{R}/public/voice/fup-{l['id']}.wav"; x, sr = sf.read(f); x = x.mean(1) if x.ndim > 1 else x; n = int(.01 * sr); e = 20 * np.log10(np.sqrt((x[:len(x) // n * n].reshape(-1, n) ** 2).mean(1)) + 1e-6); th = np.percentile(e, 90) - 22
    W = l["words"]
    for i, w in enumerate(W):
        a = int(w[1] * 100); b = int((W[i + 1][1] if i + 1 < len(W) else w[1] + .6) * 100) - 3
        q = next((j for j in range(a, a + 15) if j + 8 < len(e) and e[j:j + 8].max() <= th), None)   # silence that starts here or right after the end of the last word
        if q is None or not i or W[i - 1][0][-1] not in ",.?!": continue   # only after a comma or a full stop: quiet letters inside a phrase are not a pause
        k = next((j for j in range(q, min(b, len(e))) if e[j] > th), None)
        if k and k - a >= 12: moved.append((l["id"], w[0], round((k - a) / 100, 2))); w[1] = round(k / 100 - .03, 3)
json.dump(d, open(P, "w", encoding="utf8"), ensure_ascii=False); print(len(moved), "captions moved", moved)
