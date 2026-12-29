"""Opening check for a finished Short. Fails the openings that lost viewers on this channel (YouTube Studio, 2026-12-21).
  python -X utf8 -I scripts/hook-check.py video.mp4 [more.mp4 ...]     (needs ffmpeg on PATH)
1 first frame not washed out or near-black  2 something moves within 0.5 s  3 no flash or dark dip in the first 5 s
A pass means the known mistakes are absent. It does not predict views."""
import subprocess, sys
import numpy as np
W, H, FPS = 90, 160, 30
def load(p):
    b = subprocess.run(["D:/studio/tools/ffmpeg/bin/ffmpeg", "-v", "error", "-t", "6", "-i", p, "-vf", f"fps={FPS},scale={W}:{H},format=rgb24", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(b, np.uint8).reshape(-1, H, W, 3).astype(np.float32) / 255
bad = 0
for p in sys.argv[1:]:
    v = load(p); y = v @ np.array([.2126, .7152, .0722], np.float32); m = y.mean((1, 2)); med = float(np.median(m))
    lo, hi = np.percentile(y[0], [3, 97]); f = []
    if lo > .25: f.append(f"first frame is washed out (darkest areas {lo:.2f})")
    if hi < .25: f.append(f"first frame is almost black (brightest areas {hi:.2f})")
    mv = float(np.abs(np.diff(y[:16], axis=0)).mean())
    if mv < .003: f.append(f"almost nothing moves in the first 0.5 s ({mv:.4f})")
    n = 5 * FPS; dip = np.where(m[:n] < med * .5)[0]
    # a flash is much brighter than the rest and either washes out the whole picture or is gone again within a third of a second. A cut to a lit room is neither
    up = m > med * 1.9; fl = []; i = 0
    while i < n and i < len(m):
        if not up[i]: i += 1; continue
        j = i
        while j < len(m) and up[j]: j += 1
        if (j - i <= FPS // 3 and j < len(m)) or np.percentile(y[i:j], 3) > .25: fl.append(i)
        i = j
    if len(dip) > 5: f.append(f"goes dark at {dip[0] / FPS:.1f} s")
    if len(fl): f.append(f"white flash at {fl[0] / FPS:.1f} s")
    bad += bool(f); print(("FAIL " if f else "PASS ") + p + f"  motion {mv:.4f}" + "".join("\n   - " + x for x in f))
sys.exit(bool(bad))
