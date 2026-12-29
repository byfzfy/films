"""python studio/roblox/check.py <folder of pictures> <total> <film.json> [since-file]: names runs of 6 or more pictures that do not move at all (a stuck player) and pictures that are missing. Look at every run: a held moment may be wanted, exact zeros are not."""
import json, os, sys
import numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
D, N, F = sys.argv[1], int(sys.argv[2]), json.load(open(sys.argv[3], encoding="utf8"))["shots"]
miss = [i for i in range(N) if not os.path.exists(f"{D}/{i:05d}.jpg")]
if miss: sys.exit(f"missing {len(miss)}: {miss[:20]}")
g = lambda i: np.asarray(Image.open(f"{D}/{i:05d}.jpg").convert("L").resize((216, 384)), np.int16)
with ThreadPoolExecutor(8) as ex: A = list(ex.map(g, range(N)))
name = lambda i: [x["k"] for x in F if x["f"] * 2 <= i][-1]
run, bad = None, []
for i in range(1, N + 1):
    still = i < N and (np.abs(A[i] - A[i - 1]) > 6).mean() < .0004
    if still: run = run or i
    else:
        if run and i - run >= 6: bad.append((run, i - 1))
        run = None
for a, b in bad: print("still", name(a), a, b, "moved over the run:", round(float((np.abs(A[b] - A[a - 1]) > 6).mean() * 100), 2), "%")
print("pictures", N, "still runs", len(bad))
