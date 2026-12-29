"""furnish_cells.py - put a chest with loot, a lantern and a bed spot inside every lever cell.
The cell is the side the door FACES (lever is on the walkway side). Only enclosed rooms (flood fill from inside
the door stays under 120 cells and never reaches the lever side) are touched, and only air cells on a floor.
  python -X utf8 furnish_cells.py <world> [<bake datapack root>]"""
import json, sys, os, collections
from door_probe import World, DIR
def bn(n): return n.split("[")[0].split(":")[1]
def air(n): return bn(n) in ("air", "cave_air")
WALK = ("air", "cave_air", "light")
LOOT = [["bread 3", "torch 4", "paper 2"], ["iron_nugget 6", "bread 2", "string 3"], ["cooked_cod 2", "stick 4", "flint 1"],
        ["apple 2", "coal 4", "paper 1"], ["bone 2", "rotten_flesh 3", "book 1"], ["baked_potato 3", "iron_nugget 4", "bowl 1"],
        ["cooked_beef 1", "leather 2", "string 2"], ["carrot 4", "wheat 3", "candle 1"]]
SKIP = {(10000906, 110, 9999950), (10000906, 110, 9999958)}
FAC = {(1, 0): "east", (-1, 0): "west", (0, 1): "south", (0, -1): "north"}
W = World(sys.argv[1]); doors = json.load(open("out/hollow_probe_before.json"))
rep = collections.Counter(); jobs = []; used = set()
for i, d in enumerate(doors):
    X, Y, Z = d["x"], d["y"], d["z"]; fx, fz = DIR[d["facing"]]
    if (X, Y, Z) in SKIP: rep["story cell"] += 1; continue
    if "lever" not in W.get(X - fx, Y + 2, Z - fz): rep["no lever"] += 1; continue
    start = (X + fx, Z + fz)
    if not air(W.get(X + fx, Y, Z + fz)) or not air(W.get(X + fx, Y + 1, Z + fz)): rep["blocked inside"] += 1; continue
    seen = {start}; q = collections.deque([start]); bad = False; has_box = False
    while q:
        x, z = q.popleft()
        if len(seen) > 120: bad = True; break
        if (x, z) == (X - fx, Z - fz): bad = True; break
        for ex, ez in DIR.values():
            n = (x + ex, z + ez)
            if n in seen or n == (X, Z): continue
            b0, b1 = W.get(n[0], Y, n[1]), W.get(n[0], Y + 1, n[1])
            if any(k in bn(b0) for k in ("chest", "barrel", "shulker", "bed")): has_box = True
            if bn(b0) in WALK and bn(b1) in WALK: seen.add(n); q.append(n)
    if bad: rep["not enclosed"] += 1; continue
    if has_box: rep["already has a chest/bed"] += 1; continue
    if any((c[0], Y, c[1]) in used for c in seen): rep["shared room"] += 1; continue
    used |= {(c[0], Y, c[1]) for c in seen}
    floor = [c for c in seen if not air(W.get(c[0], Y - 1, c[1])) and c != start]
    # distance from the door along the facing axis; back row = furthest
    depth = lambda c: (c[0] - X) * fx + (c[1] - Z) * fz
    side = lambda c: (c[0] - X) * (-fz) + (c[1] - Z) * fx
    if len(floor) < 6: rep["too small"] += 1; continue
    dmax = max(depth(c) for c in floor); back = sorted([c for c in floor if depth(c) == dmax], key=side)
    if len(back) < 2: rep["too small"] += 1; continue
    chest, lamp = back[0], back[-1]
    bed = [c for c in floor if side(c) == side(back[-1]) and dmax - 2 <= depth(c) < dmax][:2]
    cmds = [f"setblock {chest[0]} {Y} {chest[1]} minecraft:chest[facing={FAC[(-fx, -fz)]}] keep",
            f"setblock {lamp[0]} {Y} {lamp[1]} minecraft:lantern keep"]
    L = LOOT[i % len(LOOT)]
    cmds += [f"item replace block {chest[0]} {Y} {chest[1]} container.{k*4+10} with minecraft:{it.split()[0]} {it.split()[1]}" for k, it in enumerate(L)]
    cmds += [f"setblock {c[0]} {Y} {c[1]} minecraft:white_carpet keep" for c in bed]
    jobs.append(((X, Y, Z), cmds)); rep["furnished"] += 1
print(dict(rep))
json.dump([[list(k), v] for k, v in jobs], open("out/furnish_plan.json", "w"))
if len(sys.argv) > 2:
    tiles = collections.defaultdict(list)
    for (X, Y, Z), c in jobs: tiles[(X >> 7, Z >> 7)] += c
    F = os.path.join(sys.argv[2], "data/bake/function/furnish"); os.makedirs(F, exist_ok=True)
    keys = sorted(tiles)
    for n, (tx, tz) in enumerate(keys):
        x0, z0, x1, z1 = tx*128 - 16, tz*128 - 16, tx*128 + 143, tz*128 + 143
        nxt = f"schedule function bake:furnish/w{n+1} 20t" if n + 1 < len(keys) else "schedule function bake:furnish/done 20t"
        open(os.path.join(F, f"w{n}.mcfunction"), "w").write(f"forceload add {x0} {z0} {x1} {z1}\nschedule function bake:furnish/a{n} 50t\n")
        open(os.path.join(F, f"a{n}.mcfunction"), "w").write("\n".join(tiles[(tx, tz)]) + f"\nforceload remove {x0} {z0} {x1} {z1}\ntellraw @a {{text:\"[BAKE] furnish tile {n+1}/{len(keys)}\",color:\"gray\"}}\n{nxt}\n")
    open(os.path.join(F, "done.mcfunction"), "w").write("tellraw @a {text:\"[BAKE] FURNISH DONE\",color:\"green\"}\n")
    print("tiles", len(keys))
