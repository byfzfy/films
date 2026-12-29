"""hollow_probe.py - doors whose side opens onto a hollow shell (no floor / no roof just behind the door)."""
import json, sys, collections
from door_probe import World, DIR
def nonair(n): b = n.split("[")[0].split(":")[1]; return b not in ("air", "cave_air", "void_air")
def side_stats(W, x, y, z, sx, sz):
    px, pz = -sz, sx; void = roofless = 0; n = 0
    for d in range(1, 7):
        for w in range(-2, 3):
            cx, cz = x + sx * d + px * w, z + sz * d + pz * w; n += 1
            if not any(nonair(W.get(cx, y - k, cz)) for k in (1, 2, 3)): void += 1
            if not any(nonair(W.get(cx, y + k, cz)) for k in range(2, 8)): roofless += 1
    return void / n, roofless / n
if __name__ == "__main__":
    W = World(sys.argv[1]); r = json.load(open("out/door_probe_after.json")); out = []
    for d in r:
        dx, dz = DIR[d["facing"]]; x, y, z = d["x"], d["y"], d["z"]
        f = side_stats(W, x, y, z, dx, dz); b = side_stats(W, x, y, z, -dx, -dz)
        out.append({**d, "hollow_front": f, "hollow_back": b})
    json.dump(out, open("out/hollow_probe.json", "w"))
    c = collections.Counter()
    for o in out:
        for s in ("front", "back"):
            v, rf = o["hollow_" + s]
            c[s + (" HOLLOW" if v >= 0.3 or rf >= 0.5 else " ok")] += 1
    print(c)
    both = sum(1 for o in out if max(o["hollow_front"][0], o["hollow_front"][1] - 0.2) >= 0.3 and max(o["hollow_back"][0], o["hollow_back"][1] - 0.2) >= 0.3)
    print("doors with ANY hollow side:", sum(1 for o in out if any(o["hollow_" + s][0] >= 0.3 or o["hollow_" + s][1] >= 0.5 for s in ("front", "back"))), " both sides hollow:", both)
