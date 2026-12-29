"""The sound of an edited film: the four stems of mix.py cut like the picture, with the volume of every track.
  D:/studio/venvs/audio/Scripts/python -I studio/editor/edit_sound.py <job.json>     job = the "sound" part of studio/render/edit_plan.mjs
Cuts are exact to the sample. Every piece fades over the next one for a few milliseconds around the cut, so nothing clicks: voice and effects 6 ms, the quiet background 60 ms. The mix keeps its loudness, so a muted track is really missing and nothing else gets louder."""
import json, os, subprocess, sys
import numpy as np, soundfile as sf
from scipy.ndimage import maximum_filter1d
J = json.load(open(sys.argv[1], encoding="utf8")); SR = 48000; db = lambda x: 0. if x <= -100 else 10 ** (x / 20); C = J["cuts"]; at = lambda t: round(t * SR / 30); N = sum(at(b - a) for a, b in C); mix = np.zeros((2, N + int(.02 * SR)))
for track, stems, half in (("voice", ["dialogue"], .003), ("sound", ["sfx"], .003), ("sound", ["ambience"], .03), ("music", ["music"], .006)):
    g = db(J["gain"][track])
    if not g: continue
    for s in stems:
        p = f"D:/studio/{J['film']}/stems/{s}.wav"
        if not os.path.exists(p): sys.exit(f"The {track} track was not found ({p}). Mix the sound of this film first.")
        x = sf.read(p, always_2d=True)[0].T; o = 0
        for i, (a, b) in enumerate(C):
            n = at(b - a); h = int(half * SR); l = h if i else 0; r = h if i + 1 < len(C) else mix.shape[1] - o - n; w = np.ones(l + n + r)  # the piece with a little of what comes before and after it in the film
            if l: w[:2 * l] = np.sin(np.linspace(0, np.pi / 2, 2 * l)[:len(w)]) ** 2
            if i + 1 < len(C): w[-2 * r:] *= np.cos(np.linspace(0, np.pi / 2, 2 * r)[-len(w):]) ** 2
            q = np.arange(at(a) - l, at(a) + n + r); ok = (q >= 0) & (q < x.shape[1]); y = np.zeros((2, len(q))); y[:, ok] = x[:, q[ok]]; k = o - l; c = max(0, -k); mix[:, k + c:k + len(q)] += (y * w * g)[:, c:]; o += n
mix[:, :480] *= np.linspace(0, 1, 480)
# the same limiter as mix.py
pk = np.abs(mix).max(0); h = int(.003 * SR); m = maximum_filter1d(pk, 2 * h + 1); r = np.minimum(1, db(-1.6) / np.maximum(m, 1e-6)); r = np.minimum(r, np.convolve(np.pad(r, h, mode="edge"), np.ones(2 * h + 1) / (2 * h + 1), "valid")); mix *= r
os.makedirs(os.path.dirname(J["wav"]), exist_ok=True); t = f"{J['wav']}.{os.getpid()}"; sf.write(t + ".wav", mix.T.astype(np.float32), SR, subtype="PCM_24"); subprocess.run(["D:/studio/tools/ffmpeg/bin/ffmpeg", "-y", "-v", "error", "-i", t + ".wav", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", t + ".mp4"], check=True, creationflags=0x08000000); os.replace(t + ".mp4", J["mp4"]); os.replace(t + ".wav", J["wav"]); print(J["wav"], f"{mix.shape[1] / SR:.3f} s")
