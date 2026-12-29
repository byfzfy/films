"""Recording of one scene from Roblox Studio -> one picture for every 1/60 s of the scene, exactly in order.
  python -X utf8 studio/roblox/take.py <video.mp4> <folder> <number of pictures>
The player writes the number of the picture into 16 fields at the bottom edge (director.luau). The middle one of the pictures of a number is kept, the fields are cut off, the rest becomes 1080x1920. Says which numbers are missing."""
import sys, os, subprocess, json
import numpy as np
from PIL import Image
V, OUT, N = sys.argv[1], sys.argv[2], int(sys.argv[3]); FF = "D:/studio/tools/ffmpeg/bin/"; W32 = dict(creationflags=0x08000000); os.makedirs(OUT, exist_ok=True)
w, h = map(int, subprocess.run([FF + "ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0", V], capture_output=True, text=True, **W32).stdout.strip().split(",")[:2]); STRIP = 26
p = subprocess.Popen([FF + "ffmpeg", "-v", "fatal", "-i", V, "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, bufsize=w * h * 3, **W32); best, n, bad = {}, 0, 0
def number(a):
    b = [a[h - 17:h - 7, int((i + .3) * w / 16):int((i + .7) * w / 16)].mean() for i in range(16)]
    if any(70 < x < 185 for x in b): return None
    v = int("".join("1" if x > 127 else "0" for x in b), 2); q = v >> 4; return q if (q + (q >> 4) + (q >> 8) + 5) % 16 == v & 15 else None
def keep(k, a):
    if k is None or k >= N: return
    H = h - STRIP; cw = round(H * 1080 / 1920); x = max(0, (w - cw) // 2); im = Image.fromarray(a[:H, x:x + min(cw, w)]).resize((1080, 1920), Image.LANCZOS); im.save(f"{OUT}/{k:05d}.jpg", quality=97, subsampling=0); best[k] = 1
run, now = [], -1   # the pictures of one number; the middle one is kept: at the edges the neighbour can shine through
while True:
    r = p.stdout.read(w * h * 3)
    if len(r) < w * h * 3: break
    a = np.frombuffer(r, np.uint8).reshape(h, w, 3); k = number(a); n += 1; bad += k is None
    if k != now:
        if run: keep(now, run[len(run) // 2])
        run, now = [], k
    if k is not None: run.append(a); run = run[-12:]
if run: keep(now, run[len(run) // 2])
miss = [i for i in range(N) if i not in best]; print(json.dumps(dict(size=[w, h], recorded=n, unreadable=bad, kept=len(best), missing=miss)))
