"""Finds the breaths between the words of a narration and turns them down. Nothing moves in time and no word is touched.
D:/studio/venvs/audio/Scripts/python -X utf8 studio/voice/breaths.py <film> <out folder> [db=-12]    then compare old and new blind before using it
A breath here = a sound without a pitch, 90 to 600 ms long, with a short quiet moment before it, that ends before the next word starts."""
import json, os, sys, numpy as np, soundfile as sf, librosa
R = os.path.abspath(f"{os.path.dirname(os.path.abspath(__file__))}/../.."); film, out = sys.argv[1:3]; cut = float(sys.argv[3]) if len(sys.argv) > 3 else -12.; os.makedirs(out, exist_ok=True)
V = json.load(open(f"{R}/src/films/{film}/voice.json", encoding="utf8")); P = json.load(open(f"{R}/src/films/{film}/script.json", encoding="utf8"))["prefix"]; n = 0
for k, v in V.items():
    x, sr = sf.read(f"{R}/public/voice/{P}-{k}.wav"); m = x if x.ndim == 1 else x.mean(1); h = int(sr * .005); w = int(sr * .02)
    e = librosa.feature.rms(y=m, frame_length=w, hop_length=h)[0]; db = 20 * np.log10(e + 1e-7); top = np.percentile(db, 95); f0, vo, _ = librosa.pyin(m, fmin=60, fmax=400, sr=sr, frame_length=int(sr * .05), hop_length=h); L = min(len(db), len(vo)); db, vo = db[:L], vo[:L]
    on = db > top - 42; i = 0; g = np.ones(L)
    while i < L:
        if not on[i]: i += 1; continue
        j = i
        while j < L and on[j]: j += 1
        a, b = i, j; i = j; q = a                      # one stretch of sound: does it start with, or is it, a voiceless piece?
        while q < b and not vo[q]: q += 1
        seg = db[a:q]; T = (q - a) * h / sr
        if T < .09: continue
        z = q
        if q < b:                                        # the breath runs into the next word: stop at the quietest moment before it
            c = a + int(np.argmin(np.convolve(seg, np.ones(5) / 5, "same")[8:])) + 8 if len(seg) > 16 else a; z = c if db[c] < seg.max() - 7 else a
        nxt = [t for _, t in v["words"]]; T0, T1 = a * h / sr, z * h / sr
        if not .09 <= T1 - T0 <= .6 or db[a:z].max() > top - 8: continue
        if not any(t >= T1 - .3 for t in nxt): continue   # after the last word it is the end of that word
        if any(T0 + .03 < t < T1 - .05 for t in nxt): continue
        g[a:z] = 10 ** (cut / 20); n += 1; print(k, f"{T0:.2f}-{T1:.2f} s", f"{db[a:z].max() - top:.0f} dB under the voice", "before", next((w_ for w_, t in v["words"] if t >= T1 - .06), "the end"))
    g = np.convolve(np.pad(g, 6, "edge"), np.hanning(9) / np.hanning(9).sum(), "same")[6:-6]; G = np.interp(np.arange(len(m)), np.arange(L) * h, g); sf.write(f"{out}/{P}-{k}.wav", x * (G if x.ndim == 1 else G[:, None]), sr, subtype="PCM_24")
print(n, "breaths turned down by", -cut, "dB")
