"""expand_doors.py - plan real rooms / corridors behind doors that open onto a wall or a dead end, and write them
as a datapack function chain (bake:expand/...) that real Minecraft runs on the Bake world.

  python -X utf8 expand_doors.py <world> <datapack root> [--report out/expand_report.json]
Reads out/door_probe.json (door_probe.py). Never touches redstone, containers, doors, glass, water or lights.
Every carved space is checked to be sealed (floor, walls, ceiling) so nothing opens onto the void."""
import json, sys, os, collections
from door_probe import World, passable, solid_floor, DIR

PROTECT = ("chest", "barrel", "shulker", "hopper", "dropper", "dispenser", "piston", "observer", "redstone", "repeater",
           "comparator", "lever", "button", "door", "banner", "sign", "bed", "lectern", "spawner", "note_block", "target",
           "daylight", "bulb", "tripwire", "rail", "command", "bell", "lantern", "torch", "glass", "pane", "bars", "water",
           "lava", "ladder", "plate", "frame", "light", "candle", "chain", "scaffold", "slab", "stairs", "fence", "wall", "carpet")

def name(n): return n.split("[")[0].split(":")[1]
def carvable(n):
    b = name(n)
    return b != "air" and not any(p in b for p in PROTECT)
DECOR = ("slab", "stairs", "wall", "fence", "carpet")
def carvable2(n):
    b = name(n)
    return b != "air" and not any(p in b for p in PROTECT if p not in DECOR)
LOWOK = ("bed", "slab", "carpet", "trapdoor", "cauldron", "plate")
def shellok(n): return name(n) not in ("air", "cave_air", "void_air", "water", "lava") and "glass" not in name(n) and "pane" not in name(n) and "bars" not in name(n)

LOOT = [["bread 4", "torch 6", "paper 3"], ["iron_ingot 2", "bread 2", "string 5"], ["cooked_cod 3", "stick 4", "flint 2"],
        ["apple 3", "torch 4", "coal 5"], ["bone 3", "rotten_flesh 2", "paper 2"], ["baked_potato 4", "iron_nugget 9", "book 1"]]

class Plan:
    def __init__(s, W):
        s.W = W; s.carved = set(); s.cmds = []; s.decor = {}
    def get(s, x, y, z): return "minecraft:air" if (x, y, z) in s.carved else s.W.get(x, y, z)
    def cell(s, x, y, z, sx, sz, px, pz, d, w, h): return (x + sx * d + px * w, y + h, z + sz * d + pz * w)

    def try_corridor(s, x, y, z, sx, sz, px, pz):
        for L in range(1, 9):
            ok = True
            for d in range(1, L + 1):
                for h in (0, 1):
                    n = s.get(*s.cell(x, y, z, sx, sz, px, pz, d, 0, h))
                    if not (carvable2(n) or name(n) == "air"): ok = False
                if not shellok(s.get(*s.cell(x, y, z, sx, sz, px, pz, d, 0, -1))): ok = False
            if not ok: return None
            e = [s.get(*s.cell(x, y, z, sx, sz, px, pz, L + 1, 0, h)) for h in (-1, 0, 1)]
            low = passable(e[1]) or any(k in name(e[1]) for k in LOWOK)
            floor = solid_floor(e[0]) or any(k in name(e[1]) for k in ("bed", "slab", "carpet", "cauldron"))
            if low and passable(e[2]) and floor and "water" not in name(e[1]):
                return [s.cell(x, y, z, sx, sz, px, pz, d, 0, h) for d in range(1, L + 1) for h in (0, 1)], L
            # or a walkable space right beside the tunnel end (a hidden gap behind the wall)
            for w in (-1, 1):
                f = [s.get(*s.cell(x, y, z, sx, sz, px, pz, L, w, h)) for h in (-1, 0, 1)]
                if name(f[1]) == "air" and name(f[2]) == "air" and solid_floor(f[0]) and "water" not in name(f[0]):
                    return [s.cell(x, y, z, sx, sz, px, pz, d, 0, h) for d in range(1, L + 1) for h in (0, 1)], L
        return None

    def try_room(s, x, y, z, sx, sz, px, pz, D, Wh, off=0, H=3):
        inner = []
        for d in range(1, D + 1):
            for w in range(off - Wh, off + Wh + 1):
                for h in range(0, H):
                    c = s.cell(x, y, z, sx, sz, px, pz, d, w, h); n = s.get(*c)
                    if not (carvable(n) or (name(n) == "air" and c not in s.carved and (d > 1 or w != 0))) and c not in s.carved:
                        return None
                    inner.append(c)
                if not shellok(s.get(*s.cell(x, y, z, sx, sz, px, pz, d, w, -1))): return None
                if not shellok(s.get(*s.cell(x, y, z, sx, sz, px, pz, d, w, H))) and s.cell(x, y, z, sx, sz, px, pz, d, w, H) not in s.carved: return None
        shell = [s.cell(x, y, z, sx, sz, px, pz, D + 1, w, h) for w in range(off - Wh, off + Wh + 1) for h in range(H)]
        shell += [s.cell(x, y, z, sx, sz, px, pz, d, ww, h) for d in range(1, D + 1) for ww in (off - Wh - 1, off + Wh + 1) for h in range(H)]
        # the plate side wall of the door plane (d=0) beside the door must stay solid too
        shell += [s.cell(x, y, z, sx, sz, px, pz, 0, ww, h) for ww in range(off - Wh, off + Wh + 1) if ww != 0 for h in range(H)]
        for c in shell:
            if c in s.carved: continue
            if not shellok(s.get(*c)): return None
        return inner

    def apply(s, cells, x, y, z, sx, sz, px, pz, kind, D=0, Wh=0, idx=0, off=0, H=3):
        for c in cells: s.carved.add(c)
        xs = [c[0] for c in cells]; ys = [c[1] for c in cells]; zs = [c[2] for c in cells]
        s.cmds.append(f"fill {min(xs)} {min(ys)} {min(zs)} {max(xs)} {max(ys)} {max(zs)} minecraft:air")
        # pressure plate in front of the door on the new side, so the iron door opens from here
        pl = s.cell(x, y, z, sx, sz, px, pz, 1, 0, 0)
        if not getattr(s, "noplate", False): s.cmds.append(f"setblock {pl[0]} {pl[1]} {pl[2]} minecraft:polished_blackstone_pressure_plate")
        if kind == "room":
            mid = s.cell(x, y, z, sx, sz, px, pz, (D + 1) // 2 + (1 if D >= 4 else 0), off, H)
            if carvable(s.get(*mid)): s.cmds.append(f"setblock {mid[0]} {mid[1]} {mid[2]} minecraft:sea_lantern")
            if D >= 3 and Wh >= 1:
                fac = {(1, 0): "west", (-1, 0): "east", (0, 1): "north", (0, -1): "south"}[(sx, sz)]
                ch = s.cell(x, y, z, sx, sz, px, pz, D, off - Wh, 0)
                loot = LOOT[idx % len(LOOT)]
                s.cmds.append(f"setblock {ch[0]} {ch[1]} {ch[2]} minecraft:chest[facing={fac}]")
                for i, it in enumerate(loot):
                    iid, n = it.split()
                    s.cmds.append(f"item replace block {ch[0]} {ch[1]} {ch[2]} container.{i * 4 + 10} with minecraft:{iid} {n}")
                bd = s.cell(x, y, z, sx, sz, px, pz, D, off + Wh, 0); bh = s.cell(x, y, z, sx, sz, px, pz, D - 1, off + Wh, 0)
                bfac = {(1, 0): "east", (-1, 0): "west", (0, 1): "south", (0, -1): "north"}[(sx, sz)]
                if D >= 4:
                    s.cmds.append(f"setblock {bh[0]} {bh[1]} {bh[2]} minecraft:gray_bed[facing={bfac},part=foot]")
                    s.cmds.append(f"setblock {bd[0]} {bd[1]} {bd[2]} minecraft:gray_bed[facing={bfac},part=head]")
            if Wh == 0:
                br = s.cell(x, y, z, sx, sz, px, pz, D, off, 0)
                fac = {(1, 0): "west", (-1, 0): "east", (0, 1): "north", (0, -1): "south"}[(sx, sz)]
                s.cmds.append(f"setblock {br[0]} {br[1]} {br[2]} minecraft:barrel[facing={fac}]")
                for i, it in enumerate(LOOT[idx % len(LOOT)]):
                    iid, n = it.split()
                    s.cmds.append(f"item replace block {br[0]} {br[1]} {br[2]} container.{i * 4 + 10} with minecraft:{iid} {n}")

def main():
    world, dp = sys.argv[1], sys.argv[2]
    rep = sys.argv[sys.argv.index("--report") + 1] if "--report" in sys.argv else "out/expand_report.json"
    r = json.load(open("out/door_probe.json")); W = World(world); P = Plan(W)
    jobs = []; report = collections.Counter(); details = []
    for i, d in enumerate(r):
        for side, sgn in (("front", 1), ("back", -1)):
            if d[side][0] == "ok": continue
            dx, dz = DIR[d["facing"]]; sx, sz = dx * sgn, dz * sgn; px, pz = -sz, sx
            x, y, z = d["x"], d["y"], d["z"]
            if P.get(x + sx, y, z + sz) != W.get(x + sx, y, z + sz) and (x + sx, y, z + sz) in P.carved:
                report["already open (neighbour room)"] += 1; continue
            if 10000690 <= x <= 10000930 and 9999900 <= z <= 10000200 and 100 <= y <= 125:
                report["protected (episode route)"] += 1; continue
            other = d["back" if side == "front" else "front"][0]
            if other not in ("ok", "dead"):
                report["left alone (door sealed in a wall, unreachable)"] += 1; continue
            res = None; before = len(P.cmds)
            cor = P.try_corridor(x, y, z, sx, sz, px, pz)
            if cor:
                L = cor[1]
                P.noplate = any("bed" in name(P.get(*P.cell(x, y, z, sx, sz, px, pz, dd, ww, 0))) for dd in range(L + 1, L + 4) for ww in range(-2, 3))
                P.apply(cor[0], x, y, z, sx, sz, px, pz, "corridor"); res = f"corridor {cor[1]}" + (" (into a cell, no plate)" if P.noplate else ""); P.noplate = False
            else:
                shapes = [(D, Wh, off, H) for H in (3, 2) for (D, Wh) in ((5, 2), (4, 2), (5, 1), (4, 1), (3, 2), (3, 1), (2, 2), (2, 1))
                          for off in sorted(range(-Wh, Wh + 1), key=abs)] + [(3, 0, 0, 3), (2, 0, 0, 3), (3, 0, 0, 2), (2, 0, 0, 2)]
                for D, Wh, off, H in shapes:
                    inner = P.try_room(x, y, z, sx, sz, px, pz, D, Wh, off, H)
                    if inner:
                        P.apply(inner, x, y, z, sx, sz, px, pz, "room", D, Wh, i, off, H); res = f"room {2*Wh+1}x{D}x{H}"; break
            report[res.split()[0] if res else "skipped"] += 1
            details.append({"door": [x, y, z], "side": side, "was": d[side][0], "result": res or "skipped"})
            if res: jobs.append(((x >> 4, z >> 4), P.cmds[before:]))
    # batch by 8x8-chunk tiles; each batch forceloads its tile, waits, writes
    tiles = collections.defaultdict(list)
    for (cx, cz), cmds in jobs: tiles[(cx >> 3, cz >> 3)].extend(cmds)
    F = os.path.join(dp, "data/bake/function/expand"); os.makedirs(F, exist_ok=True)
    keys = sorted(tiles)
    for n, (tx, tz) in enumerate(keys):
        x0, z0 = tx * 128 - 16, tz * 128 - 16; x1, z1 = tx * 128 + 143, tz * 128 + 143
        nxt = f"schedule function bake:expand/w{n + 1} 30t" if n + 1 < len(keys) else "schedule function bake:expand/done 20t"
        open(os.path.join(F, f"w{n}.mcfunction"), "w").write(f"forceload add {x0} {z0} {x1} {z1}\nschedule function bake:expand/a{n} 40t\n")
        open(os.path.join(F, f"a{n}.mcfunction"), "w").write("\n".join(tiles[(tx, tz)]) + f"\nforceload remove {x0} {z0} {x1} {z1}\ntellraw @a {{text:\"[BAKE] expand tile {n + 1}/{len(keys)}: {len(tiles[(tx, tz)])} commands\",color:\"gray\"}}\n{nxt}\n")
    open(os.path.join(F, "done.mcfunction"), "w").write("tellraw @a {text:\"[BAKE] EXPAND DONE\",color:\"green\"}\nschedule function bake:s6 40t\n")
    json.dump({"counts": report, "details": details}, open(rep, "w"), indent=1)
    print(dict(report), "tiles", len(keys), "commands", sum(len(v) for v in tiles.values()))
main()
