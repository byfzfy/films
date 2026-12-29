"""expand_hollow.py - a real cell behind every door that opens onto void (hollow facade), plus loot in every empty chest.
  python -X utf8 expand_hollow.py <world> <bake datapack root>
Cells are built only into AIR (fill ... keep through a structure_void marker), so nothing that exists is ever replaced.
Each cell: 5x6x3 room, floor/walls/ceiling, sea lantern, bed, chest with prison loot, pressure plate to open the door.
Skipped near redstone machinery (pistons, observers, hoppers, droppers, comparators, repeaters, bulbs) and on the
episode route box."""
import json, sys, os, io, struct, zlib, collections
import nbtlib
from door_probe import World, DIR

LOOT = [["bread 4", "torch 6", "paper 3"], ["iron_ingot 2", "bread 2", "string 5"], ["cooked_cod 3", "stick 4", "flint 2"],
        ["apple 3", "torch 4", "coal 5"], ["bone 3", "rotten_flesh 2", "paper 2"], ["baked_potato 4", "iron_nugget 9", "book 1"],
        ["cooked_beef 2", "leather 3", "string 2"], ["carrot 5", "wheat 6", "bowl 2"], ["iron_shovel 1", "bread 3", "torch 8"],
        ["stone_pickaxe 1", "cobblestone 16", "torch 4"], ["writable_book 1", "feather 2", "ink_sac 2"], ["golden_carrot 2", "milk_bucket 1", "cookie 6"]]
MACH = ("piston", "observer", "hopper", "dropper", "dispenser", "comparator", "repeater", "copper_bulb", "redstone_torch", "daylight", "sculk_sensor", "tripwire")
FAC = {(1, 0): "east", (-1, 0): "west", (0, 1): "south", (0, -1): "north"}
OPP = {"east": "west", "west": "east", "south": "north", "north": "south"}
EPISODE = (10000690, 9999890, 10000930, 10000250, 100, 125)

def bname(n): return n.split("[")[0].split(":")[1]

def main():
    world, dp = sys.argv[1], sys.argv[2]
    W = World(world); doors = json.load(open("out/hollow_probe.json"))
    claimed = set(); jobs = []; rep = collections.Counter()
    if "--loot-only" in sys.argv: doors = []   # cells were built into the open atrium (2026-12-20): never again
    for i, d in enumerate(doors):
        fv, bv = d["hollow_front"][0], d["hollow_back"][0]
        if fv < 0.3 and bv < 0.3: continue
        if bv < 0.3:
            rep["skip: only the front (walkway) side is open"] += 1; continue
        sgn = -1
        x, y, z = d["x"], d["y"], d["z"]
        if (x, y, z) in ((10000906, 110, 9999950), (10000906, 110, 9999958)):
            rep["skip: hero / ally story cell"] += 1; continue
        dx, dz = DIR[d["facing"]]; sx, sz = dx * sgn, dz * sgn; px, pz = -sz, sx
        C = lambda dd, w, h: (x + sx * dd + px * w, y + h, z + sz * dd + pz * w)
        box = [C(dd, w, h) for dd in range(0, 8) for w in range(-3, 4) for h in range(-1, 4)]
        inner = [C(dd, w, h) for dd in range(1, 7) for w in range(-2, 3) for h in range(0, 3)]
        if any(c in claimed for c in inner):
            rep["skip: overlaps another new cell"] += 1; continue
        near = {C(dd, w, h) for dd in range(-1, 9) for w in range(-4, 5) for h in range(-2, 5)}
        if any(any(m in bname(W.get(*c)) for m in MACH) for c in near):
            rep["skip: redstone machinery nearby"] += 1; continue
        claimed.update(box)
        def rng(cs):
            xs = [c[0] for c in cs]; ys = [c[1] for c in cs]; zs = [c[2] for c in cs]
            return f"{min(xs)} {min(ys)} {min(zs)} {max(xs)} {max(ys)} {max(zs)}"
        floor = [C(dd, w, -1) for dd in range(0, 8) for w in range(-3, 4)]
        fac_in = FAC[(-sx, -sz)]; fac_bed = FAC[(sx, sz)]
        L = LOOT[i % len(LOOT)]
        ch = C(6, -2, 0); bf = C(5, 2, 0); bh = C(6, 2, 0); pl = C(1, 0, 0); lamp = C(3, 0, 3)
        cmds = [f"fill {rng(box)} minecraft:structure_void keep",
                f"fill {rng(inner)} minecraft:air replace minecraft:structure_void",
                f"fill {lamp[0]} {lamp[1]} {lamp[2]} {lamp[0]} {lamp[1]} {lamp[2]} minecraft:sea_lantern replace minecraft:structure_void",
                f"fill {rng(floor)} minecraft:polished_deepslate replace minecraft:structure_void",
                f"fill {rng(box)} minecraft:deepslate_bricks replace minecraft:structure_void",
                f"fill {pl[0]} {pl[1]} {pl[2]} {pl[0]} {pl[1]} {pl[2]} minecraft:polished_blackstone_pressure_plate replace minecraft:air",
                f"fill {bf[0]} {bf[1]} {bf[2]} {bf[0]} {bf[1]} {bf[2]} minecraft:gray_bed[facing={fac_bed},part=foot] replace minecraft:air",
                f"fill {bh[0]} {bh[1]} {bh[2]} {bh[0]} {bh[1]} {bh[2]} minecraft:gray_bed[facing={fac_bed},part=head] replace minecraft:air",
                f"fill {ch[0]} {ch[1]} {ch[2]} {ch[0]} {ch[1]} {ch[2]} minecraft:chest[facing={fac_in}] replace minecraft:air"]
        for k, it in enumerate(L):
            iid, n = it.split()
            cmds.append(f"item replace block {ch[0]} {ch[1]} {ch[2]} container.{k * 4 + 10} with minecraft:{iid} {n}")
        jobs.append(((x >> 4, z >> 4), cmds)); rep["cell built"] += 1

    # every chest / barrel that is empty gets loot (not next to hoppers/comparators: those may be machines)
    rd = os.path.join(world, "region"); empty = []
    for fn in sorted(os.listdir(rd)):
        b = open(os.path.join(rd, fn), "rb").read()
        if len(b) < 8192: continue
        for k in range(1024):
            off = struct.unpack(">I", b[4 * k:4 * k + 4])[0]
            if not off: continue
            s = (off >> 8) * 4096; ln = struct.unpack(">I", b[s:s + 4])[0]
            c = nbtlib.File.parse(io.BytesIO(zlib.decompress(b[s + 5:s + 4 + ln])))
            for be in c.get("block_entities", []):
                bid = str(be.get("id", ""))
                if bid in ("minecraft:chest", "minecraft:barrel", "minecraft:trapped_chest") and len(be.get("Items", [])) == 0 and "LootTable" not in be:
                    empty.append((int(be["x"]), int(be["y"]), int(be["z"])))
    filled = 0
    for j, (cx, cy, cz) in enumerate(empty):
        if any(any(m in bname(W.get(cx + a, cy + b2, cz + c2)) for m in ("hopper", "comparator", "dropper"))
               for a in (-1, 0, 1) for b2 in (-1, 0, 1) for c2 in (-1, 0, 1)):
            rep["chest skipped (machine next to it)"] += 1; continue
        L = LOOT[(j * 7) % len(LOOT)]
        jobs.append(((cx >> 4, cz >> 4), [f"item replace block {cx} {cy} {cz} container.{k * 4 + 10} with minecraft:{it.split()[0]} {it.split()[1]}" for k, it in enumerate(L)]))
        filled += 1
    rep["empty chests filled"] = filled; rep["empty chests found"] = len(empty)

    tiles = collections.defaultdict(list)
    for (cx, cz), cmds in jobs: tiles[(cx >> 3, cz >> 3)].extend(cmds)
    F = os.path.join(dp, "data/bake/function/hollow"); os.makedirs(F, exist_ok=True)
    keys = sorted(tiles)
    for n, (tx, tz) in enumerate(keys):
        x0, z0, x1, z1 = tx * 128 - 16, tz * 128 - 16, tx * 128 + 143, tz * 128 + 143
        nxt = f"schedule function bake:hollow/w{n + 1} 20t" if n + 1 < len(keys) else "schedule function bake:hollow/done 20t"
        open(os.path.join(F, f"w{n}.mcfunction"), "w").write(f"forceload add {x0} {z0} {x1} {z1}\nschedule function bake:hollow/a{n} 50t\n")
        open(os.path.join(F, f"a{n}.mcfunction"), "w").write("\n".join(tiles[(tx, tz)]) + f"\nforceload remove {x0} {z0} {x1} {z1}\ntellraw @a {{text:\"[BAKE] hollow tile {n + 1}/{len(keys)}\",color:\"gray\"}}\n{nxt}\n")
    open(os.path.join(F, "done.mcfunction"), "w").write("tellraw @a {text:\"[BAKE] HOLLOW DONE\",color:\"green\"}\nschedule function bake:s6 40t\n")
    json.dump(dict(rep), open("out/hollow_report.json", "w"), indent=1)
    print(dict(rep), "tiles", len(keys), "commands", sum(len(v) for v in tiles.values()), "max per tile", max(len(v) for v in tiles.values()))
main()
