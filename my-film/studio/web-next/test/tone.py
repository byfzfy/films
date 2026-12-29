"""Test signals for test/music.mjs, made here and never music of anybody: python tone.py <out.wav> <seconds> <bpm> <drop second> [quiet]
A click on every beat, louder on the bar; before the drop a rising noise, after it a low thump on every beat."""
import sys, wave, numpy as np
out, dur, bpm, drop = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]); sr = 44100; n = int(dur * sr); t = np.arange(n) / sr; b = 60 / bpm; r = np.random.default_rng(int(dur * 10 + bpm)); y = .05 * np.sin(2 * np.pi * 220 * t) * (1 + .5 * np.sin(2 * np.pi * .13 * t))
def put(s, a):
    i = int(s * sr); m = min(len(a), n - i)
    if m > 0: y[i:i + m] += a[:m]
k = np.arange(int(.06 * sr)) / sr; c = np.sin(2 * np.pi * 1800 * k) * np.exp(-k * 90); h = np.arange(int(.28 * sr)) / sr; th = np.sin(2 * np.pi * (52 * h + 14 * (1 - np.exp(-h * 30)))) * np.exp(-h * 9)
j = 0
while j * b < dur:
    s = j * b; put(s, c * (.42 if j % 4 == 0 else .2))
    if drop <= s + 1e-6 and s < drop + (dur - drop) * .8: put(s, th * (.95 if j % 4 == 0 else .7)); put(s + b / 2, r.normal(0, .12, int(.03 * sr)))
    j += 1
u = (t > drop - 8 * b) & (t < drop); y[u] += r.normal(0, 1, u.sum()) * .16 * ((t[u] - drop + 8 * b) / (8 * b)) ** 2
y = np.clip(y / np.abs(y).max() * .9, -1, 1); w = wave.open(out, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((y * 32767).astype("<i2").tobytes()); w.close()
