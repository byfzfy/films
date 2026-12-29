"""Where do the words of a cover fit without covering anybody? python studio/covers/free_place.py picture.jpg width height [centre x] -> the best top edge, all as shares of the picture.
People are the strongly coloured, bright shapes and their ink lines. The place the caller asked for ("top" or "bottom") wins when it is as free as the best one."""
import sys, json, numpy as np
from PIL import Image
p, w, h = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); cx = float(sys.argv[4]) if len(sys.argv) > 4 else .5; want = sys.argv[5] if len(sys.argv) > 5 else "top"
im = Image.open(p).convert("RGB"); W, H = 270, round(270 * im.height / im.width); a = np.asarray(im.resize((W, H), Image.LANCZOS)).astype(float) / 255
mx, mn = a.max(2), a.min(2); sat = (mx - mn) / np.maximum(mx, 1e-3); warm = (a[..., 0] > a[..., 2] + .3) & (a[..., 1] > a[..., 2] + .25)   # yellow things are props, not people
who = ((sat > .5) & (mx > .55) & ~warm).astype(float); g = a.mean(2); edge = np.hypot(*np.gradient(g)); cost = who * 6 + np.clip(edge * 6, 0, 1)
x0, x1 = max(0, int((cx - w / 2) * W)), min(W, int((cx + w / 2) * W)); n = max(1, int(h * H)); L = []
for y in range(int(.07 * H), int(.80 * H) - n, 2): m = int(.025 * H); near_ = who[max(0, y - m):y + n + m, x0:x1].mean(); L.append((cost[y:y + n, x0:x1].mean() + 8 * near_, near_, y / H))   # a little air around every person
best = min(c for c, _, _ in L); near = [q for q in L if q[0] <= best + .03]; pick = (min if want == "top" else max)(near, key=lambda q: q[2])
print(json.dumps(dict(y=round(pick[2], 3), covers=round(100 * pick[1], 1))))
