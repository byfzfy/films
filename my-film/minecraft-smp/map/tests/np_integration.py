"""np_integration.py - run the null_prison datapack against the REAL null_prison chunks in a headless 1.21.11.

  python -X utf8 tests/np_integration.py
Copies the map's region/entities/poi into a GameTest universe (as its overworld), installs the overworld build of
the datapack (out/np-datapack-local) and a driver pack that calls the pack's functions on a timeline, then reads
the saved world back and checks the results. Never touches the original map files.

Timeline (ticks):  40 np:setup | 200 snapshot A (all gates after setup) | 210 toggle every gate | 330 snapshot B
                   350 np:setup again | 460 bot armor stand with the Block Key at G4 | 600 wrong item into G6
                   640 cell-key stand at the hero cell | 700 loot restore | 760 end
"""
import json, os, pathlib, re, shutil, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(HERE))
from worldbox import Box
from run_gametests import classpath, find_java
import nbtlib
from nbtlib import Compound, List, Int, String
import build_null_prison_pack as P

SNAP_DY = 60
WORLD = ROOT / "source/null_prison/null_prison"


def gate_box(g):
    k, bulb, sides = P.GATES[g]
    xs = [d[0] for d, _, _ in sides] + [b[0] for _, b, _ in sides]; zs = [d[2] for d, _, _ in sides] + [b[2] for _, b, _ in sides]
    cx, cz = sum(xs) // len(xs), sum(zs) // len(zs)
    return cx - 9, 105, cz - 9, cx + 9, 118, cz + 9


def main():
    work = pathlib.Path(tempfile.mkdtemp(prefix="npint_"))
    gw = work / "u/gametestworld"
    packs = work / "packs"; packs.mkdir()
    P.build("minecraft:overworld", packs, str(WORLD), hero="@e")
    D = packs / "drv"
    for sub in ("structure", "test_instance", "function"):
        (D / "data/drv" / sub).mkdir(parents=True)
    (D / "data/minecraft/tags/function").mkdir(parents=True)
    json.dump({"pack": {"description": "driver", "min_format": [94, 1], "max_format": [94, 1]}}, open(D / "pack.mcmeta", "w"))
    # tiny test structure: start + accept block, so the test simply runs to max_ticks
    pal = [Compound({"Name": String("minecraft:test_block"), "Properties": Compound({"mode": String("start")})}),
           Compound({"Name": String("minecraft:test_block"), "Properties": Compound({"mode": String("accept")})})]
    blocks = [Compound({"pos": List[Int]([Int(0), Int(0), Int(0)]), "state": Int(0), "nbt": Compound({"id": String("minecraft:test_block"), "mode": String("start"), "message": String("")})}),
              Compound({"pos": List[Int]([Int(4), Int(0), Int(0)]), "state": Int(1), "nbt": Compound({"id": String("minecraft:test_block"), "mode": String("accept"), "message": String("")})})]
    nbtlib.File(Compound({"DataVersion": Int(4671), "size": List[Int]([Int(5), Int(1), Int(1)]), "palette": List[Compound](pal), "blocks": List[Compound](blocks),
                          "entities": List[Compound]([])}), gzipped=True).save(D / "data/drv/structure/t.nbt")
    json.dump({"type": "minecraft:block_based", "environment": "minecraft:default", "structure": "drv:t", "max_ticks": int(os.environ.get("END", "2350"))}, open(D / "data/drv/test_instance/t.json", "w"))
    json.dump({"values": ["drv:tick"]}, open(D / "data/minecraft/tags/function/tick.json", "w"))
    # the GameTest server wipes its world at start, so the real prison area is rebuilt from structure tiles
    RX0, RY0, RZ0, RX1, RY1, RZ1 = 10000700, 100, 9999900, 10000912, 122, 10000240
    src = Box(str(WORLD), RX0, RY0, RZ0, RX1, RY1, RZ1)
    tiles = []
    from lock_lab import parse_state
    for tx in range(RX0, RX1 + 1, 64):
        for tz in range(RZ0, RZ1 + 1, 64):
            pal, palidx, blocks = [], {}, []
            for (x, y, z), st in src.blocks.items():
                if not (tx <= x < tx + 64 and tz <= z < tz + 64) or st in ("minecraft:air", "minecraft:cave_air"): continue
                if st not in palidx: palidx[st] = len(pal); pal.append(parse_state(st))
                e = {"pos": List[Int]([Int(x - tx), Int(y - RY0), Int(z - tz)]), "state": Int(palidx[st])}
                be = src.be(x, y, z)
                if be is not None: e["nbt"] = Compound({k: v for k, v in be.items() if k not in ("x", "y", "z")})
                blocks.append(Compound(e))
            if not blocks: continue
            n = f"tile_{len(tiles)}"
            nbtlib.File(Compound({"DataVersion": Int(4671), "size": List[Int]([Int(64), Int(RY1 - RY0 + 1), Int(64)]), "palette": List[Compound](pal),
                                  "blocks": List[Compound](blocks), "entities": List[Compound]([])}), gzipped=True).save(D / f"data/drv/structure/{n}.nbt")
            tiles.append((n, tx, tz))
    print("tiles", len(tiles))
    T = []
    def at(t, cmd): T.append(f"execute if score #d drv matches {t} run {cmd}")
    T += ["scoreboard objectives add drv dummy", "scoreboard players add #d drv 1"]
    FL = [f"forceload add {RX0} {RZ0} {RX1} {RZ0 + 170}", f"forceload add {RX0} {RZ0 + 171} {RX1} {RZ1}"]
    def load_all(t): [at(t, c) for c in FL]
    load_all(3)
    for i, (n, tx, tz) in enumerate(tiles):
        at(8 + i // 8, f"place template drv:{n} {tx} {RY0} {tz}")
    # --- 1. setup with every chunk UNLOADED (as on the server when nobody stands there) ---
    at(20, "forceload remove all")
    at(25, "scoreboard objectives add np dummy")
    T.append("execute if score #d drv matches 26.. run function np:run")
    at(100, "function np:setup")
    load_all(290)          # driver loads everything again only to READ the result
    for g, (k, bulb, sides) in P.GATES.items():
        at(300, f"execute if block {P.xyz(P.DOOR_CELL[g])} minecraft:air run say OPEN_AFTER_SETUP {g}")
        for d, b, bs in sides:
            up, lo = P.hoppers(d, b)
            at(300, f"execute unless items block {P.xyz(up)} container.4 {P.pred(k)} run say FILTER_MISSING {g}")
    at(300, f"execute unless items block {P.xyz(P.KEY_CHESTS['exit'])} container.* {P.pred('exit')} run say EXITKEY_MISSING")
    at(300, f"execute if items block {P.xyz(P.KEY_CHESTS['exit'])} container.* minecraft:written_book run say BOOK_OK")
    at(300, "execute if score #fail np matches 0 run say SETUP_SELF_CHECK_OK")
    # --- 2. toggle every gate ---
    for g in P.GATES:
        at(310, f"function np:gates/toggle_{g}")
        at(430, f"execute if block {P.xyz(P.DOOR_CELL[g])} minecraft:air run say OPEN_AFTER_TOGGLE {g}")
    # --- 3. setup again (driver keeps loading after setup_done drops forceloads) ---
    at(450, "function np:setup")
    for t in range(545, 2400, 50): load_all(t)
    at(559, f"execute if block {P.xyz(P.DOOR_CELL['g4'])} minecraft:air run say BOT_BEFORE g4 open")
    at(560, "summon minecraft:armor_stand 10000875.5 110 10000052.5 {Tags:[\"bot\"],NoGravity:1b,Invulnerable:1b}")
    at(561, f"item replace entity @e[tag=bot,limit=1] weapon.mainhand with {P.key_item('block')}")
    at(660, f"execute if block {P.xyz(P.DOOR_CELL['g4'])} minecraft:air run say BOT_AFTER g4 OPEN")
    at(660, "execute positioned 10000875.5 110 10000052.5 if entity @e[type=item,distance=..4] run say BOT_DUPLICATE_KEY_LEFT")
    at(660, f"execute if items entity @e[tag=bot,limit=1] weapon.mainhand {P.pred('block')} run say BOT still holds key")
    at(662, "kill @e[tag=bot]")
    d6 = P.GATES["g6"][2][0][0]
    at(700, f"item replace block {P.xyz(d6)} container.0 with minecraft:white_banner")
    at(703, f"execute unless items block {P.xyz(d6)} container.* * run say REJECT dropper empty")
    at(703, f"execute positioned {d6[0]} {d6[1]} {d6[2]} if entity @e[type=item,distance=..3] run say REJECT item spat out")
    lv = P.HERO_CELL["lever"]; dr = P.HERO_CELL["door"]
    at(740, "summon minecraft:armor_stand 10000907.5 110 9999950.5 {Tags:[\"bot2\"],NoGravity:1b,Invulnerable:1b}")
    at(741, f"item replace entity @e[tag=bot2,limit=1] weapon.mainhand with {P.key_item('cell')}")
    at(760, f"execute if block {P.xyz(lv)} minecraft:lever[powered=true] run say CELL lever powered")
    at(760, f"execute if block {P.xyz(dr)} minecraft:iron_door[open=true] run say CELL door open")
    at(765, "kill @e[tag=bot2]")
    at(770, "function np:rec/hero_cell_close")
    at(775, f"execute if block {P.xyz(dr)} minecraft:iron_door[open=false] if block {P.xyz(lv)} minecraft:lever[powered=false] run say CELL closed again")
    # --- 4. loot restore with chunks UNLOADED ---
    at(800, "forceload remove all")
    at(805, "data remove block 10000725 110 10000169 Items")
    at(870, "function np:loot/restore")
    load_all(990)
    at(1000, "execute if items block 10000725 110 10000169 container.* * run say LOOT netherite chestplate in armory chest")
    for lo_, hi_ in ((0, 0), (1, 99), (100, 199), (200, 299), (300, 399), (400, 419), (421, 500)):
        at(1000, f"execute if score #restored np matches {lo_}..{hi_} run say LOOT_COUNT_RANGE {lo_}-{hi_}")
    loot = P.original_loot(str(WORLD))
    expect = sum(1 for p in loot if RX0 <= p[0] <= RX1 and RY0 <= p[1] <= RY1 and RZ0 <= p[2] <= RZ1)
    at(1000, f"execute if score #restored np matches {expect} run say LOOT_COUNT_OK {expect}")
    print("loot containers inside the test area:", expect)
    # --- 5. story walk-through with an armor stand as the hero ---
    at(1010, "summon minecraft:armor_stand 10000902.5 110 9999950.5 {Tags:[\"hst\"],Invulnerable:1b,NoGravity:1b}")
    at(1011, "execute as @e[tag=hst,limit=1] run function np:story/start")
    at(1012, f"execute if block {P.xyz(dr)} minecraft:iron_door[open=false] run say STORY cell closed at start")
    S0 = 1011
    def beat_is(t, n): at(t, f"execute if score #beat np matches {n} run say STORY_BEAT {n}")
    beat_is(S0 + 300, 1)
    at(S0 + 420, f"execute if entity @e[type=item,tag=np_story,distance=0..] run say STORY cell key slid in")
    beat_is(S0 + 425, 2)
    co = P.STORY["cell_out"]; hk = P.STORY["hub_key"]
    at(S0 + 430, f"tp @e[tag=hst] {co[0] + 0.5} {co[1]} {co[2] + 0.5}")
    beat_is(S0 + 440, 3)
    at(S0 + 540, f"tp @e[tag=hst] {hk[0] + 12.5} {hk[1]} {hk[2] + 0.5}")
    beat_is(S0 + 550, 4)
    at(S0 + 552, f"execute positioned {hk[0] + 0.5} {hk[1]} {hk[2] + 0.5} if entity @e[type=item,tag=np_story,distance=..2] run say STORY warden key spawned")
    at(S0 + 560, f"tp @e[tag=hst] {hk[0] + 0.5} {hk[1]} {hk[2] + 0.5}")
    beat_is(S0 + 570, 5)
    for n, key, t in ((6, "g3", 600), (7, "chest", 630)):
        pt = P.STORY[key]; at(S0 + t, f"tp @e[tag=hst] {pt[0] + 0.5} {pt[1]} {pt[2] + 0.5}"); beat_is(S0 + t + 10, n)
    g5 = P.STORY["g5"]; at(S0 + 720, f"tp @e[tag=hst] {g5[0] + 0.5} {g5[1]} {g5[2] + 0.5}"); beat_is(S0 + 730, 8)
    at(S0 + 735, "function np:gates/toggle_g5")
    at(S0 + 860, f"execute if block {P.xyz(P.DOOR_CELL['g5'])} minecraft:air run say STORY g5 opened by hero")
    pg = P.STORY["past_g5"]; at(S0 + 870, f"tp @e[tag=hst] {pg[0] + 0.5} {pg[1]} {pg[2] + 0.5}"); beat_is(S0 + 880, 9)
    at(S0 + 1000, f"execute unless block {P.xyz(P.DOOR_CELL['g5'])} minecraft:air run say STORY g5 slammed shut")
    at(S0 + 1000, "forceload add 10000620 10000045 10000660 10000085")   # outside the rebuilt area: keep the stand loaded
    tu = P.STORY["tunnel"]; at(S0 + 1010, f"tp @e[tag=hst] {tu[0] + 0.5} {tu[1]} {tu[2] + 0.5}"); beat_is(S0 + 1020, 10)
    (D / "data/drv/function/tick.mcfunction").write_text("\n".join(T) + "\n", encoding="utf8")
    r = subprocess.run([find_java(), "-Xmx4G", "-cp", classpath(), "net.minecraft.gametest.Main", "--universe", str(work / "u"), "--packs", str(packs)],
                       cwd=work, capture_output=True, text=True, timeout=900)
    log = r.stdout + r.stderr; (HERE / "last_npint.log").write_text(log, encoding="utf8")
    for l in log.splitlines():
        if re.search(r"\[Server\]|ERROR|Failed|Unknown|Null Prison|whilst|Exception", l): print(l[-220:])
    ok = lambda pat: bool(re.search(pat, log))
    checks = {
        "setup (chunks unloaded) closes all 8 gates": not ok(r"OPEN_AFTER_SETUP"),
        "setup (chunks unloaded) loads all 16 lock filters": not ok(r"FILTER_MISSING"),
        "setup (chunks unloaded) puts Exit Key + Warden Log in the chest": not ok(r"EXITKEY_MISSING") and ok(r"BOOK_OK"),
        "setup self-check reports no failure": ok(r"SETUP_SELF_CHECK_OK"),
        "toggle opens all 8 gates": len(set(re.findall(r"OPEN_AFTER_TOGGLE (g\d)", log))) == 8,
        "bot with Block Key opens G4": ok(r"BOT_AFTER g4 OPEN") and not ok(r"BOT_BEFORE g4 open"),
        "no duplicate key left after bot": not ok(r"BOT_DUPLICATE_KEY_LEFT"),
        "bot keeps its key": ok(r"BOT still holds key"),
        "wrong banner rejected from G6": ok(r"REJECT dropper empty") and ok(r"REJECT item spat out"),
        "cell key flips hero lever + opens door": ok(r"CELL lever powered") and ok(r"CELL door open"),
        "hero_cell_close really closes the door": ok(r"CELL closed again"),
        "loot restore (chunks unloaded) fills armory": ok(r"LOOT netherite chestplate"),
        "loot restore counts exactly what it restored": ok(r"LOOT_COUNT_OK"),
        "story: cell closed at start": ok(r"STORY cell closed at start"),
        "story: cell key slides in": ok(r"STORY cell key slid in"),
        "story: beats 1-10 advance in order": all(ok(rf"STORY_BEAT {n}\b") for n in range(1, 11)),
        "story: warden key spawns near the hero": ok(r"STORY warden key spawned"),
        "story: G5 slams shut behind the hero": ok(r"STORY g5 opened by hero") and ok(r"STORY g5 slammed shut"),
        "no function errors": not ok(r"Unknown|whilst|Failed to load"),
    }
    print()
    for k, v in checks.items(): print("PASS" if v else "FAIL", k)
    json.dump(checks, open(HERE / "npint_result.json", "w"), indent=1)
    print("kept", work) if os.environ.get("KEEP") else shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    main()
