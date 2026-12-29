"""closets.py - a small closet behind every iron door that opens onto the thin floorless gap inside a wall.
Everything is placed strictly inside the gap (between the door and the far wall of the gap), so the outside
of the building never changes. Only AIR is ever replaced.
  python -X utf8 closets.py <world> <bake datapack root>   -> bake:closet/w0 ... ; report in out/closet_report.json"""
import json, sys, os, collections
from door_probe import World, DIR

def bn(n): return n.split("[")[0].split(":")[1]
def air(n): return bn(n) in ("air", "cave_air", "void_air")
FAC = {(1, 0): "east", (-1, 0): "west", (0, 1): "south", (0, -1): "north"}
LOOT = [["bread 4", "torch 6", "paper 3"], ["iron_ingot 2", "bread 2", "string 5"], ["cooked_cod 3", "stick 4", "flint 2"],
        ["apple 3", "torch 4", "coal 5"], ["bone 3", "rotten_flesh 2", "paper 2"], ["baked_potato 4", "iron_nugget 9", "book 1"],
        ["cooked_beef 2", "leather 3", "string 2"], ["carrot 5", "wheat 6", "bowl 2"]]
SKIP = {(10000906, 110, 9999950), (10000906, 110, 9999958)}   # hero + ally story cells

def plan(W, doors):
    placed = {}; rep = collections.Counter(); chests = []; OWNER.clear()
    for i, d in enumerate(doors):
        if d["hollow_back"][0] < 0.3: continue
        x, y, z = d["x"], d["y"], d["z"]
        if (x, y, z) in SKIP: rep["skip story cell"] += 1; continue
        dx, dz = DIR[d["facing"]]; sx, sz = -dx, -dz; px, pz = -sz, sx
        P = lambda dd, w, h: (x + sx * dd + px * w, y + h, z + sz * dd + pz * w)
        gap = next((k for k in range(1, 6) if not air(W.get(*P(k, 0, 0))) or not air(W.get(*P(k, 0, 1)))), None)
        if gap is None or gap < 2: rep["skip: gap missing or 0 deep"] += 1; continue
        depth = gap - 1
        # width: grow sideways while the far wall continues and the 2-high space is air
        ws = [0]
        for side in (1, -1):
            w = side
            while abs(w) <= 2 and all(air(W.get(*P(dd, w, h))) for dd in range(1, depth + 1) for h in (0, 1)) and \
                    not air(W.get(*P(gap, w, 0))) and not air(W.get(*P(gap, w, 1))):
                ws.append(w); w += side
        ws.sort(); wmin, wmax = ws[0], ws[-1]
        inner = {P(dd, w, h) for dd in range(1, depth + 1) for w in ws for h in (0, 1)}
        if not all(air(W.get(*c)) for c in inner): rep["skip: something already inside"] += 1; continue
        new = {}
        for dd in range(1, depth + 1):
            for w in ws:
                new[P(dd, w, -1)] = "polished_deepslate"          # floor
                new[P(dd, w, 2)] = "deepslate_bricks"             # ceiling
            for w in (wmin - 1, wmax + 1):                        # side walls close the slot
                for h in (-1, 0, 1, 2): new[P(dd, w, h)] = "deepslate_bricks"
        new[P(max(1, depth // 2 + (depth > 1)), 0, 2)] = "sea_lantern"
        new = {c: b for c, b in new.items() if air(W.get(*c)) and c not in placed}
        if any(c in placed for c in inner): rep["skip: overlaps another closet"] += 1; continue
        placed.update(new)
        for c in new: OWNER[c] = i
        # chest in the far corner, facing the door; only if it leaves the door square free
        if depth >= 2 or len(ws) >= 2:
            cw = wmax if wmax != 0 else wmin
            cd = depth if cw == 0 else depth
            c = P(cd, cw, 0)
            if (cd, cw) != (1, 0):
                chests.append((c, FAC[(-sx, -sz)], LOOT[i % len(LOOT)], i)); placed[c] = "chest"
        for c in inner: placed.setdefault(("in",) + c, 1)
        rep["closet built"] += 1; rep[f"depth {depth} width {len(ws)}"] += 1
    return placed, chests, rep

FRONT = set(); OWNER = {}
def exposure(W, placed):
    """a placed block is EXPOSED when one of its faces touches air that connects (within 48 blocks, through air only)
    to the walkway in FRONT of any door, i.e. where a player can stand and look. Air inside the sealed hollow of the
    building does not count: nobody can see in there except through the closet's own door."""
    inside = {k[1:] for k in placed if k[0] == "in"}; solid = {k for k in placed if k[0] != "in"}
    cache = {}; exposed = []
    def seen_from_walkway(a):
        if a in cache: return cache[a]
        seen = {a}; q = collections.deque([a]); ok = False
        while q and len(seen) < 20000:
            c = q.popleft()
            if c in FRONT: ok = True; break
            for e in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)):
                n = (c[0]+e[0], c[1]+e[1], c[2]+e[2])
                if n in seen or n in solid or n in inside or abs(n[0]-a[0]) > 48 or abs(n[1]-a[1]) > 48 or abs(n[2]-a[2]) > 48: continue
                if air(W.get(*n)): seen.add(n); q.append(n)
        for c in seen: cache[c] = ok
        return ok
    for b in solid:
        for e in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)):
            n = (b[0]+e[0], b[1]+e[1], b[2]+e[2])
            if n in solid or n in inside or not air(W.get(*n)): continue
            if seen_from_walkway(n): exposed.append(b); break
    return exposed

if __name__ == "__main__":
    W = World(sys.argv[1]); doors = json.load(open("out/hollow_probe_before.json"))
    for d in doors:
        dx, dz = DIR[d["facing"]]
        for h in (0, 1): FRONT.add((d["x"] + dx, d["y"] + h, d["z"] + dz))
    placed, chests, rep = plan(W, doors)
    blocks = {k: v for k, v in placed.items() if k[0] != "in" and v != "chest"}
    ex = set(exposure(W, placed)) if "--noexp" not in sys.argv else set()
    rep["blocks placed"] = len(blocks); rep["blocks exposed to open space"] = len(ex)
    if "--drop-exposed" in sys.argv:
        bad = {OWNER[b] for b in ex if b in OWNER}
        blocks = {k: v for k, v in blocks.items() if OWNER.get(k) not in bad}
        chests = [c for c in chests if c[3] not in bad]
        rep["closets dropped (a block would be visible)"] = len(bad); rep["closets kept"] = rep["closet built"] - len(bad)
    json.dump({"rep": dict(rep), "exposed_sample": sorted(ex)[:20]}, open("out/closet_report.json", "w"), indent=1)
    print(dict(rep))
    if len(sys.argv) > 2 and not sys.argv[2].startswith("--"):
        tiles = collections.defaultdict(list)
        for (bx, by, bz), b in blocks.items(): tiles[(bx >> 7, bz >> 7)].append(f"setblock {bx} {by} {bz} minecraft:{b} keep")
        for (cx, cy, cz), f, L, _ in chests:
            t = tiles[(cx >> 7, cz >> 7)]; t.append(f"setblock {cx} {cy} {cz} minecraft:chest[facing={f}] keep")
            t += [f"item replace block {cx} {cy} {cz} container.{k*4+10} with minecraft:{it.split()[0]} {it.split()[1]}" for k, it in enumerate(L)]
        F = os.path.join(sys.argv[2], "data/bake/function/closet"); os.makedirs(F, exist_ok=True)
        keys = sorted(tiles)
        for n, (tx, tz) in enumerate(keys):
            x0, z0, x1, z1 = tx*128 - 16, tz*128 - 16, tx*128 + 143, tz*128 + 143
            nxt = f"schedule function bake:closet/w{n+1} 20t" if n + 1 < len(keys) else "schedule function bake:closet/done 20t"
            open(os.path.join(F, f"w{n}.mcfunction"), "w").write(f"forceload add {x0} {z0} {x1} {z1}\nschedule function bake:closet/a{n} 50t\n")
            open(os.path.join(F, f"a{n}.mcfunction"), "w").write("\n".join(tiles[(tx, tz)]) + f"\nforceload remove {x0} {z0} {x1} {z1}\ntellraw @a {{text:\"[BAKE] closet tile {n+1}/{len(keys)}\",color:\"gray\"}}\n{nxt}\n")
        open(os.path.join(F, "done.mcfunction"), "w").write("tellraw @a {text:\"[BAKE] CLOSETS DONE\",color:\"green\"}\nschedule function bake:s6 40t\n")
        print("tiles", len(keys), "commands", sum(len(v) for v in tiles.values()))
