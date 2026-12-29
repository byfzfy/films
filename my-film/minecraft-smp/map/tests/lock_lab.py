"""lock_lab.py - copy a box of the real null_prison world into a GameTest structure, run a scripted action sequence
in a headless Minecraft 1.21.11, snapshot the box at given ticks, and report which blocks changed.

  python -X utf8 tests/lock_lab.py --box x0 y0 z0 x1 y1 z1 --script script.txt [--ticks 5,30,80,200]
script.txt: lines "<tick> <command with {X},{Y},{Z} offsets as ~ relative to the box origin>", e.g.
  3 item replace block ~6 ~8 ~9 container.0 with minecraft:brown_banner
Commands run 'at' the box origin (min corner).
"""
import argparse, json, os, pathlib, re, shutil, subprocess, sys, tempfile
import nbtlib
from nbtlib import Compound, List, Int, String, Double, Byte
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent))
from worldbox import Box
from run_gametests import classpath, find_java
from mcworld import to_nbt

WORLD = str(HERE.parent / "source/null_prison/null_prison")
SNAP_Y = 150


def parse_state(s):
    name, _, props = s.partition("[")
    c = Compound({"Name": String(name)})
    if props:
        c["Properties"] = Compound({k: String(v) for k, v in (p.split("=") for p in props[:-1].split(","))})
    return c


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--box", nargs=6, type=int, required=True); ap.add_argument("--script", required=True)
    ap.add_argument("--ticks", default="2,20,40,80,160"); ap.add_argument("--world", default=WORLD); ap.add_argument("--keep", action="store_true"); ap.add_argument("--cells", default="")
    a = ap.parse_args()
    x0, y0, z0, x1, y1, z1 = a.box; bx = Box(a.world, *a.box)
    sx, sy, sz = x1 - x0 + 1, y1 - y0 + 2, z1 - z0 + 1   # one extra layer at the bottom for the test block
    pal, palidx, blocks = [], {}, []
    def pid(s):
        if s not in palidx: palidx[s] = len(pal); pal.append(parse_state(s))
        return palidx[s]
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            for z in range(z0, z1 + 1):
                s = bx.get(x, y, z); e = {"pos": List[Int]([Int(x - x0), Int(y - y0 + 1), Int(z - z0)]), "state": Int(pid(s))}
                be = bx.be(x, y, z)
                if be is not None:
                    nb = Compound({k: v for k, v in be.items() if k not in ("x", "y", "z")}); e["nbt"] = nb
                blocks.append(Compound(e))
    for x in range(sx):
        for z in range(sz):
            if (x, z) == (0, 0):
                blocks.append(Compound({"pos": List[Int]([Int(0), Int(0), Int(0)]), "state": Int(pid("minecraft:test_block[mode=start]")),
                                        "nbt": Compound({"id": String("minecraft:test_block"), "mode": String("start"), "message": String("")})}))
            elif (x, z) == (sx - 1, sz - 1):
                blocks.append(Compound({"pos": List[Int]([Int(x), Int(0), Int(z)]), "state": Int(pid("minecraft:test_block[mode=accept]")),
                                        "nbt": Compound({"id": String("minecraft:test_block"), "mode": String("accept"), "message": String("")})}))
            else:
                blocks.append(Compound({"pos": List[Int]([Int(x), Int(0), Int(z)]), "state": Int(pid("minecraft:bedrock"))}))
    ents = List[Compound]([Compound({"pos": List[Double]([Double(0.5), Double(1.0), Double(0.5)]), "blockPos": List[Int]([Int(0), Int(1), Int(0)]),
                                     "nbt": Compound({"id": String("minecraft:marker"), "Tags": List[String]([String("lab_origin")])})})])
    work = pathlib.Path(tempfile.mkdtemp(prefix="locklab_")); P = work / "packs/lab"
    for sub in ("structure", "test_instance", "function"):
        (P / "data/lab" / sub).mkdir(parents=True)
    (work / "packs/lab/data/minecraft/tags/function").mkdir(parents=True)
    json.dump({"pack": {"description": "lab", "min_format": [94, 1], "max_format": [94, 1]}}, open(P / "pack.mcmeta", "w"))
    nbtlib.File(Compound({"DataVersion": Int(4671), "size": List[Int]([Int(sx), Int(sy), Int(sz)]), "palette": List[Compound](pal),
                          "blocks": List[Compound](blocks), "entities": ents}), gzipped=True).save(P / "data/lab/structure/box.nbt")
    json.dump({"type": "minecraft:block_based", "environment": "minecraft:default", "structure": "lab:box", "max_ticks": max(int(t) for t in a.ticks.split(",")) + 20}, open(P / "data/lab/test_instance/box.json", "w"))
    json.dump({"values": ["lab:tick"]}, open(P / "data/minecraft/tags/function/tick.json", "w"))
    snaps = [int(t) for t in a.ticks.split(",")]
    script = [l.split(" ", 1) for l in open(a.script, encoding="utf8").read().splitlines() if l.strip() and not l.startswith("#")]
    tick = ["scoreboard objectives add lab dummy", "execute unless entity @e[tag=lab_origin] run return 0", "scoreboard players add #t lab 1"]
    for i, t in enumerate(snaps):
        tick.append(f"execute if score #t lab matches {t} at @e[tag=lab_origin,limit=1] positioned ~ ~ ~ run clone ~ ~ ~ ~{sx-1} ~{sy-2} ~{sz-1} {i*(sx+4)} {SNAP_Y} 0")
        tick.append(f"execute if score #t lab matches {t} run say SNAP {i} at tick {t}")
    for t, cmd in script:
        tick.append(f"execute if score #t lab matches {t} at @e[tag=lab_origin,limit=1] align xyz run {cmd}")
    tick.insert(1, f"forceload add 0 0 {len(snaps)*(sx+4)} {sz}")
    (P / "data/lab/function/tick.mcfunction").write_text("\n".join(tick) + "\n", encoding="utf8")
    r = subprocess.run([find_java(), "-Xmx3G", "-cp", classpath(), "net.minecraft.gametest.Main", "--universe", str(work / "u"), "--packs", str(work / "packs")],
                       cwd=work, capture_output=True, text=True, timeout=600)
    log = r.stdout + r.stderr; (HERE / "last_locklab.log").write_text(log, encoding="utf8")
    for l in log.splitlines():
        if re.search(r"SNAP|ERROR|Failed|Unknown|lab:", l): print(l[-200:])
    W = [d for d in (work / "u").iterdir() if (d / "region").exists()][0]
    shots = [Box(str(W), i * (sx + 4), SNAP_Y, 0, i * (sx + 4) + sx - 1, SNAP_Y + sy - 2, sz - 1) for i in range(len(snaps))]
    base = shots[0]
    for i in range(1, len(snaps)):
        print(f"\n== changes from tick {snaps[0]} to tick {snaps[i]} (real coords)")
        n = 0
        for dx in range(sx):
            for dy in range(sy - 1):
                for dz in range(sz):
                    p0 = base.get(dx, SNAP_Y + dy, dz); p1 = shots[i].get(i * (sx + 4) + dx, SNAP_Y + dy, dz)
                    if p0 != p1:
                        n += 1
                        if n <= 80: print(x0 + dx, y0 + dy, z0 + dz, p0.replace("minecraft:", ""), "->", p1.replace("minecraft:", ""))
        print("changed blocks:", n)
    if a.cells:
        for c in a.cells.split(";"):
            cx, cy, cz = map(int, c.split(","))
            print("CELL", c, " | ".join(shots[i].get(i * (sx + 4) + cx - x0, SNAP_Y + cy - y0, cz - z0).replace("minecraft:", "").split("[")[0] for i in range(len(snaps))))
    if not a.keep: shutil.rmtree(work, ignore_errors=True)
    else: print("kept", work)


if __name__ == "__main__":
    main()
