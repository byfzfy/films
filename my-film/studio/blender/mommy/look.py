"""Starts an episode. Same work as engine.Film(...).run(), plus single pictures for the website ("look" and "strip").  Kept out of engine.py on purpose: a change there makes every scene count as new.
  film.py -- <out> <first tick> <tick after the last> [scale %]      one picture per tick
  film.py -- <out> shots [scale %] [scene,scene|all] [pictures]      pictures spread over each scene
Both write <out>/f_<tick>.jpg."""
import os, sys, re
import bpy, engine
def run(film, here):
    i = sys.argv.index("--") + 1; a = sys.argv[i:]
    if a[1].isdigit():
        t0, t1, pct = int(a[1]), int(a[2]), a[3] if len(a) > 3 else "50"; sys.argv[i:] = [a[0], "shots", pct]; F = engine.Film(film, here); F.build(); os.makedirs(F.out, exist_ok=True)
        for t in range(t0, min(t1, F.total)): F.set(t); F.sc.render.filepath = f"{F.out}/f_{t:05d}.jpg"; bpy.ops.render.render(write_still=True)
        return
    F = engine.Film(film, here); F.run()
    if a[1] != "shots": return
    m = int(a[4]) if len(a) > 4 else 2
    for x in os.listdir(F.out):
        g = re.fullmatch(r"(\d\d)_(\w+)_(\d+)\.jpg", x)
        if g: s = F.S[int(g[1])]; j = int(g[3]); t = round(s["f0"] + (s["f1"] - s["f0"] - 1) * (.5 if m == 1 else .04 + .92 * j / (m - 1))); os.replace(f"{F.out}/{x}", f"{F.out}/f_{t:05d}.jpg")
