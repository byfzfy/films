"""Studio finish for narration, same length in and out (safe after lip-sync).  Keeps an untouched copy in out/voice-raw/.
  D:/studio/venvs/audio/Scripts/python -I scripts/voice-master.py one frz pen falls      (file prefixes in public/voice)
Chain: rumble cut, warmth, softer top, de-ess, gentle levelling, a hint of room, soft limit.
Tested blind (2026-12-22): a brighter "broadcast" version lost to the raw voice twice (6.5 v 8, 6 v 8), so this one only warms."""
import glob, os, shutil, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); V = f"{R}/public/voice"; RAW = f"{R}/out/voice-raw"; os.makedirs(RAW, exist_ok=True)
def bell(y, sr, f, q, db):
    A = 10 ** (db / 40); w = 2 * np.pi * f / sr; a = np.sin(w) / (2 * q); c = np.cos(w)
    b = np.array([1 + a * A, -2 * c, 1 - a * A]); d = np.array([1 + a / A, -2 * c, 1 - a / A]); return sosfilt(np.array([[*(b / d[0]), *(d / d[0])]]), y)
def env(x, sr, atk, rel):
    n = max(1, int(sr * .002)); m = np.abs(x[:len(x) // n * n]).reshape(-1, n).max(1); o = np.zeros_like(m); e = 0; a, r = np.exp(-.002 / atk), np.exp(-.002 / rel)
    for i, v in enumerate(m): e = a * e + (1 - a) * v if v > e else r * e + (1 - r) * v; o[i] = e
    return np.interp(np.arange(len(x)), np.arange(len(o)) * n, o)
def comp(y, sr, th, ratio, atk, rel):
    db = 20 * np.log10(env(y, sr, atk, rel) + 1e-6); return y * 10 ** (-np.maximum(0, db - th) * (1 - 1 / ratio) / 20)
def master(y, sr):
    rms0 = np.sqrt(np.mean(y[np.abs(y) > .02] ** 2) + 1e-9)
    y = sosfilt(butter(2, 70, "highpass", fs=sr, output="sos"), y); y = bell(y, sr, 160, .7, 1.6); y = bell(y, sr, 6800, .8, -1.6); y = bell(y, sr, 11000, .7, -1.2)
    s = sosfiltfilt(butter(2, [5200, 9500], "bandpass", fs=sr, output="sos"), y); e = env(s, sr, .001, .04); t = np.percentile(e, 80) * .6; y = y - s * (1 - np.minimum(1, t / (e + 1e-6)) ** .7)
    y = comp(y, sr, -20, 1.5, .02, .25)
    rng = np.random.default_rng(3); n = int(.11 * sr); ir = rng.standard_normal(n) * np.exp(-np.arange(n) / (.022 * sr)); ir = sosfilt(butter(1, [250, 4200], "bandpass", fs=sr, output="sos"), ir); ir /= np.sqrt(np.sum(ir ** 2))
    y = y + .02 * fftconvolve(y, ir)[:len(y)]
    y *= rms0 / (np.sqrt(np.mean(y[np.abs(y) > .02] ** 2)) + 1e-9); return np.tanh(y * 1.05) / np.tanh(1.05) * .92
for p in sys.argv[1:]:
    k = 0
    for f in sorted(glob.glob(f"{V}/{p}-*.wav")):
        raw = f"{RAW}/{os.path.basename(f)}"
        if not os.path.exists(raw) or os.path.getmtime(f) > os.path.getmtime(raw) + 1 and "--again" not in sys.argv: shutil.copy2(f, raw)
        y, sr = sf.read(raw); z = master(y, sr); assert len(z) == len(y); sf.write(f, z, sr, subtype="PCM_16"); os.utime(f, (os.path.getmtime(raw), os.path.getmtime(raw))); k += 1
    print(p, k, "lines")
