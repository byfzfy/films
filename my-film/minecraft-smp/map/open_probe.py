"""open_probe.py - a door side is OPEN if you can walk from the door to a drop into void (no floor 3 deep)
within 10 blocks. Writes out/hollow_probe.json in the format expand_hollow.py reads."""
import json, sys, collections
from door_probe import World, DIR, passable
def nonair(n): return n.split("[")[0].split(":")[1] not in ("air", "cave_air", "void_air")
def open_side(W, x, y, z, sx, sz):
    px, pz = -sz, sx
    if not (passable(W.get(x + sx, y, z + sz)) and passable(W.get(x + sx, y + 1, z + sz))): return 0.0
    seen = {(1, 0)}; q = collections.deque([(1, 0)])
    while q:
        d, w = q.popleft(); cx, cz = x + sx * d + px * w, z + sz * d + pz * w
        if not any(nonair(W.get(cx, y - k, cz)) for k in (1, 2, 3)): return 1.0
        for dd, ww in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nd, nw = d + dd, w + ww
            if (nd, nw) in seen or not (1 <= nd <= 10 and -5 <= nw <= 5): continue
            nx, nz = x + sx * nd + px * nw, z + sz * nd + pz * nw
            if passable(W.get(nx, y, nz)) and passable(W.get(nx, y + 1, nz)):
                seen.add((nd, nw)); q.append((nd, nw))
    return 0.0
if __name__ == "__main__":
    W = World(sys.argv[1]); r = json.load(open("out/door_probe_after.json")); out = []
    for d in r:
        dx, dz = DIR[d["facing"]]; x, y, z = d["x"], d["y"], d["z"]
        out.append({**d, "hollow_front": [open_side(W, x, y, z, dx, dz), 0], "hollow_back": [open_side(W, x, y, z, -dx, -dz), 0]})
    json.dump(out, open("out/hollow_probe.json", "w"))
    c = collections.Counter(("F" if o["hollow_front"][0] else "-") + ("B" if o["hollow_back"][0] else "-") for o in out)
    print("open-to-void sides:", c)
