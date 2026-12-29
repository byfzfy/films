"""build_null_prison_pack.py - datapack that makes Unstable's null_prison map playable for the episode.

  python -X utf8 build_null_prison_pack.py                      -> out/np-datapack-server  (dimension minecraft:map_null_prison)
  python -X utf8 build_null_prison_pack.py --dim minecraft:overworld --out out/np-datapack-local
Never edits the map files: every change is a re-runnable function (/function np:setup), so it survives Unstable
re-opening the map and can be undone by removing the datapack.

What it does (all measured in a headless 1.21.11 - see tests/):
- The 8 banner gates of the tunnel maze (hopper/comparator/copper-bulb toggles built by the map author) only fire when
  their filter hopper holds 5 banners; on the live map those hoppers are empty, so every gate is dead. setup refills
  them with the gate's named key, so a key goes in -> gate toggles -> an identical key comes back out.
- The locks accept ANY banner. np:tick spits wrong items back out of the insert dropper ("needs the X Key").
- Bots (or anyone) holding the right key in their main hand next to a lock button trigger it automatically.
- Cell key: anyone holding it next to a cell flips that cell's real lever (the cells are lever-operated).
- Containers that had items in the original map (armory netherite, potions, arrows...) can be restored: np:loot/restore.
"""
import argparse, io, json, os, pathlib, struct, zlib, shutil

HERE = pathlib.Path(__file__).resolve().parent

KEYS = {  # id: (banner item, name, colour, lore, patterns)
    "cell":   ("light_gray_banner", "Cell Key",   "gray",      "Opens cell doors (flips the lever)", [("minecraft:border", "black"), ("minecraft:stripe_center", "black")]),
    "block":  ("gray_banner",       "Block Key",  "dark_gray", "Gates G4 + G6: side passages", [("minecraft:border", "black"), ("minecraft:cross", "light_gray")]),
    "warden": ("brown_banner",      "Warden Key", "gold",      "Gates G1 + G3: the warden's wing", [("minecraft:border", "yellow"), ("minecraft:circle", "yellow")]),
    "armory": ("black_banner",      "Armory Key", "dark_red",  "Gates G7 + G8: the armory (lock is inside)", [("minecraft:border", "red"), ("minecraft:flower", "red")]),
    "exit":   ("red_banner",        "Exit Key",   "red",       "Gates G5 + G2: the west tunnel out", [("minecraft:border", "black"), ("minecraft:skull", "black")]),
}

# gate: key, copper bulb (lit = open, measured), sides [(insert dropper, button, button state)]
GATES = {
    "g1": ("warden", (10000798, 117, 9999958),  [((10000796, 111, 9999961), (10000796, 111, 9999962), "face=wall,facing=south"),
                                                  ((10000800, 111, 9999961), (10000800, 111, 9999962), "face=wall,facing=south")]),
    "g2": ("exit",   (10000762, 117, 9999985),  [((10000760, 111, 9999987), (10000760, 111, 9999988), "face=wall,facing=south"),
                                                  ((10000764, 111, 9999987), (10000764, 111, 9999988), "face=wall,facing=south")]),
    "g3": ("warden", (10000798, 117, 10000009), [((10000796, 111, 10000011), (10000796, 111, 10000012), "face=wall,facing=south"),
                                                  ((10000800, 111, 10000011), (10000800, 111, 10000012), "face=wall,facing=south")]),
    "g4": ("block",  (10000877, 117, 10000056), [((10000875, 111, 10000054), (10000875, 111, 10000053), "face=wall,facing=north"),
                                                  ((10000879, 111, 10000054), (10000879, 111, 10000053), "face=wall,facing=north")]),
    "g5": ("exit",   (10000720, 117, 10000107), [((10000722, 111, 10000105), (10000723, 111, 10000105), "face=wall,facing=east"),
                                                  ((10000722, 111, 10000109), (10000723, 111, 10000109), "face=wall,facing=east")]),
    "g6": ("block",  (10000877, 117, 10000134), [((10000875, 111, 10000132), (10000875, 111, 10000131), "face=wall,facing=north"),
                                                  ((10000879, 111, 10000132), (10000879, 111, 10000131), "face=wall,facing=north")]),
    "g7": ("armory", (10000763, 117, 10000144), [((10000761, 111, 10000146), (10000761, 111, 10000147), "face=wall,facing=south"),
                                                  ((10000765, 111, 10000146), (10000765, 111, 10000147), "face=wall,facing=south")]),
    "g8": ("armory", (10000797, 117, 10000171), [((10000795, 111, 10000169), (10000795, 111, 10000168), "face=wall,facing=north"),
                                                  ((10000799, 111, 10000169), (10000799, 111, 10000168), "face=wall,facing=north")]),
}
# a block of each gate's piston door: smooth_stone when CLOSED, air when OPEN (measured in tests/gate_state.py:
# walkable reach + block diff between the two toggle states, on the real chunks). The copper bulbs are not used to
# read the state because their lit value is not a reliable open/closed signal.
DOOR_CELL = {'g1': (10000798, 111, 9999962), 'g2': (10000762, 111, 9999989), 'g3': (10000798, 111, 10000013), 'g4': (10000877, 111, 10000052), 'g5': (10000724, 111, 10000107), 'g6': (10000877, 111, 10000130), 'g7': (10000763, 111, 10000148), 'g8': (10000797, 111, 10000167)}
GATE_AREA = (10000700, 9999940, 10000900, 10000190)   # x0 z0 x1 z1 (forceloaded during setup)

HERO_CELL = {"door": (10000906, 110, 9999950), "lever": (10000907, 112, 9999950), "inside": (10000902.5, 110, 9999950.5)}
ALLY_CELL = {"door": (10000906, 110, 9999958), "lever": (10000907, 112, 9999958), "inside": (10000902.5, 110, 9999958.5)}
KEY_CHESTS = {"exit": (10000820, 112, 9999913), "armory": (10000820, 112, 9999914)}   # warden's wing, reached through G3
SPAWN = (10001073, 110, 9999835)
# story trigger points, all on the walking route measured by tests/route_points.py
STORY = {"hub_key": (10000838, 110, 10000086), "g3": (10000796, 110, 10000012), "chest": (10000821, 112, 9999913),
         "g5": (10000723, 110, 10000105), "past_g5": (10000721, 110, 10000119), "tunnel": (10000640, 110, 10000065),
         "cell_out": (10000908, 110, 9999950)}
ROOK = "Rook"
BOOK = ('minecraft:written_book[minecraft:written_book_content={title:"Warden Log",author:"R.",pages:['
        '"Day 212. Subject 47 still talks to the wall.","He trusts Rook. Good. Let him find the red banner. Let him run.",'
        '"Every lock in Null Prison is mine. Every way out is mine. - R."]}]')

# spectator camera positions: name -> (x y z yaw pitch, note)
CAMS = {  # spots taken from the verified walking route (tests/route_keys.py)
    "hero_cell":      (10000900.5, 111.2, 9999950.5, -90, 5, "inside the hero cell, looking at the door"),
    "hero_door_out":  (10000913.5, 111.5, 9999950.5, 90, 10, "outside the hero cell: door + lever"),
    "cell_walkway":   (10000909.5, 111.6, 9999990.5, 180, 5, "walkway along the cell wall"),
    "cube_overview":  (10001148.5, 205.0, 10000090.5, 0, 75, "top-down over the whole cell cube (establishing)"),
    "hub":            (10000824.5, 111.6, 10000087.5, 90, 0, "main tunnel towards the gates"),
    "gate_g3":        (10000797.5, 111.6, 10000017.5, 180, 10, "G3 lock (Warden Key) - insert + button"),
    "warden_chest":   (10000824.5, 113.5, 9999919.5, 145, 25, "warden's wing chest (Exit + Armory keys)"),
    "gate_g5":        (10000730.5, 111.6, 10000104.5, 90, 5, "G5 lock (Exit Key), the last gate"),
    "west_tunnel":    (10000640.5, 111.6, 10000065.5, 90, 0, "the long tunnel out"),
    "market":         (10001505.5, 12.0, 10000005.5, 90, 10, "Cindercrest smugglers' market"),
}


def key_item(k, count=None):
    item, name, col, lore, pats = KEYS[k]
    p = ",".join(f'{{pattern:"{a}",color:"{b}"}}' for a, b in pats)
    s = (f'minecraft:{item}[minecraft:custom_name={{text:"{name}",color:"{col}",italic:false}},minecraft:custom_data={{nkey:"{k}"}},'
         f'minecraft:banner_patterns=[{p}],minecraft:lore=[{{text:"{lore}",color:"gray",italic:false}},{{text:"Null Prison",color:"dark_gray",italic:false}}]]')
    return s + (f" {count}" if count else "")


def pred(k):
    return f'*[minecraft:custom_data~{{nkey:"{k}"}}]'


def xyz(p):
    return " ".join(str(v) for v in p)


def hoppers(d, b):
    up = (2 * d[0] - b[0], d[1], 2 * d[2] - b[2]); return up, (up[0], up[1] - 1, up[2])


AREAS = [(10000700, 9999900, 10000912, 10000070), (10000700, 10000071, 10000912, 10000240)]   # <=256 chunks each


def door_fills(E, box, open_):
    """Commands changing iron doors inside box (absolute, or relative '~' strings) - levers changed by command
    do not update the doors they power, so the doors are switched explicitly."""
    x0, y0, z0, x1, y1, z1 = box
    out = []
    for f in ("north", "south", "east", "west"):
        for h in ("lower", "upper"):
            for hg in ("left", "right"):
                for pw in (("false",) if open_ else ("true", "false")):
                    a = f"minecraft:iron_door[facing={f},half={h},hinge={hg},open={'false' if open_ else 'true'},powered={pw}]"
                    b = f"minecraft:iron_door[facing={f},half={h},hinge={hg},open={'true' if open_ else 'false'},powered=false]"
                    out.append(f"{E + 'run ' if E else ''}fill {x0} {y0} {z0} {x1} {y1} {z1} {b} replace {a}")
    return out


def cell_cmds(E, cell, open_):
    d, l = cell["door"], cell["lever"]
    return ([f"{E}run setblock {xyz(l)} minecraft:lever[face=wall,facing=east,powered={'true' if open_ else 'false'}]"] +
            door_fills(E, (d[0], d[1], d[2], d[0], d[1] + 1, d[2]), open_))


def original_loot(world):
    """{(x,y,z): Items SNBT} for every container with items in the original map (gate hoppers excluded)."""
    import nbtlib
    gate_blocks = set()
    for _, _, sides in GATES.values():
        for d, b, _ in sides:
            up, lo = hoppers(d, b); gate_blocks |= {d, up, lo, (d[0], d[1] - 1, d[2])}
    out = {}
    rd = os.path.join(world, "region")
    for fn in sorted(os.listdir(rd)):
        b = open(os.path.join(rd, fn), "rb").read()
        for i in range(1024):
            off = struct.unpack(">I", b[4 * i:4 * i + 4])[0]
            if not off:
                continue
            s = (off >> 8) * 4096; ln = struct.unpack(">I", b[s:s + 4])[0]
            c = nbtlib.File.parse(io.BytesIO(zlib.decompress(b[s + 5:s + 4 + ln])))
            for be in c.get("block_entities", []):
                p = (int(be["x"]), int(be["y"]), int(be["z"]))
                if "Items" in be and len(be["Items"]) and p not in gate_blocks:
                    out[p] = be["Items"].snbt()
    return out


FACING = {(0, 1): "south", (0, -1): "north", (1, 0): "east", (-1, 0): "west"}
POST_LOOT = [
    '{Slot:0b,id:"minecraft:bread",count:4},{Slot:4b,id:"minecraft:arrow",count:12},{Slot:13b,id:"minecraft:iron_ingot",count:3}',
    '{Slot:1b,id:"minecraft:cooked_beef",count:3},{Slot:10b,id:"minecraft:torch",count:8},{Slot:22b,id:"minecraft:iron_sword",count:1}',
    '{Slot:2b,id:"minecraft:golden_carrot",count:3},{Slot:11b,id:"minecraft:shield",count:1},{Slot:20b,id:"minecraft:string",count:5}',
    '{Slot:3b,id:"minecraft:baked_potato",count:5},{Slot:12b,id:"minecraft:bow",count:1},{Slot:21b,id:"minecraft:arrow",count:16}',
    '{Slot:0b,id:"minecraft:bread",count:3},{Slot:9b,id:"minecraft:iron_helmet",count:1},{Slot:18b,id:"minecraft:golden_apple",count:1}',
]
KEY_NAMES = ("cell", "block", "armory", "warden", "exit")


def iron_posts(fn, run, E):
    """The 3x3 iron-block 'doors' on the prison's outer wall: each gets a guard post built behind it (np:iron/build, once)
    and opens for anyone - or any kitted guard - holding a Null key next to it, then shuts once the doorway is clear."""
    posts = json.load(open(HERE / "iron_posts.json"))
    build_steps = []
    for i, p in enumerate(posts):
        cx, cy, cz = p["c"]; ox, oz = p["out"]; lx, lz = abs(oz), abs(ox)   # lateral axis
        P = lambda a, o, y: (cx + lx * a + ox * o, y, cz + lz * a + oz * o)
        def box(a0, o0, y0, a1, o1, y1):
            p0, p1 = P(a0, o0, y0), P(a1, o1, y1)
            return f"{min(p0[0], p1[0])} {min(y0, y1)} {min(p0[2], p1[2])} {max(p0[0], p1[0])} {max(y0, y1)} {max(p0[2], p1[2])}"
        at = lambda a, o, y: "%d %d %d" % P(a, o, y)
        inward = FACING[(-ox, -oz)]
        side_bars = "east=true,west=true" if lx else "north=true,south=true"
        back_bars = "north=true,south=true" if lx else "east=true,west=true"
        b = [
            f"fill {box(-4, 1, 108, 4, 8, 115)} minecraft:deepslate_tiles keep",
            f"fill {box(-3, 1, 110, 3, 7, 114)} minecraft:air replace minecraft:deepslate_tiles",
            f"fill {box(-3, 1, 109, 3, 7, 109)} minecraft:polished_blackstone_bricks replace minecraft:deepslate_tiles",
            f"fill {box(-4, 1, 115, 4, 8, 115)} minecraft:polished_blackstone_bricks replace minecraft:deepslate_tiles",
            f"fill {box(-1, 8, 111, 1, 8, 112)} minecraft:iron_bars[{back_bars}] replace minecraft:deepslate_tiles",
            f"fill {box(-4, 3, 111, -4, 5, 112)} minecraft:iron_bars[{side_bars}] replace minecraft:deepslate_tiles",
            f"fill {box(4, 3, 111, 4, 5, 112)} minecraft:iron_bars[{side_bars}] replace minecraft:deepslate_tiles",
        ]
        # the wall the panel sits in: in the original map the panel stood alone (no floor under it, no wall beside it) -> seal round it
        seal = [
            f"fill {box(-1, 0, 109, 1, 0, 109)} minecraft:polished_blackstone_bricks keep",
            f"fill {box(-4, 0, 108, 4, 0, 109)} minecraft:deepslate_tiles keep",
            f"fill {box(-4, 0, 113, 4, 0, 115)} minecraft:deepslate_tiles keep",
            f"fill {box(-4, 0, 110, -2, 0, 112)} minecraft:deepslate_tiles keep",
            f"fill {box(2, 0, 110, 4, 0, 112)} minecraft:deepslate_tiles keep",
        ]
        b += seal
        for a, o in ((-4, 8), (4, 8), (-4, 1), (4, 1)):
            b.append(f"fill {box(a, o, 104, a, o, 107)} minecraft:polished_basalt[axis=y] keep")
        b += [
            f"setblock {at(-2, 4, 114)} minecraft:soul_lantern[hanging=true] keep",
            f"setblock {at(2, 4, 114)} minecraft:soul_lantern[hanging=true] keep",
            f"setblock {at(-3, 7, 110)} minecraft:chest[facing={inward}]{{Items:[{POST_LOOT[i % len(POST_LOOT)]}]}} keep",
            f"setblock {at(3, 7, 110)} minecraft:barrel[facing=up]{{Items:[{{Slot:0b,id:\"minecraft:coal\",count:6}},{{Slot:5b,id:\"minecraft:leather\",count:2}}]}} keep",
            f"setblock {at(3, 5, 110)} minecraft:anvil[facing={FACING[(lx, lz)]}] keep",
            f"setblock {at(-3, 4, 110)} minecraft:crafting_table keep",
            f"fill {box(-1, 2, 110, 1, 6, 110)} minecraft:red_carpet keep",
        ]
        # forceload the post's chunks for a moment, then build (a schedule'd function runs at world spawn: absolute coords only)
        x0, _, z0, x1, _, z1 = map(int, box(-4, 0, 104, 4, 8, 115).split())
        fl = f"{x0} {z0} {x1} {z1}"
        nxt = f"schedule function np:iron/load_{i + 1} 2t" if i + 1 < len(posts) else "function np:iron/built"
        fn(f"iron/load_{i}", [E + f"run forceload add {fl}", f"schedule function np:iron/make_{i} 20t"])
        fn(f"iron/make_{i}", [E + "run " + c for c in b] + [E + f"run forceload remove {fl}", nxt])
        snxt = f"schedule function np:iron/sload_{i + 1} 2t" if i + 1 < len(posts) else "tellraw @a {text:\"[Null Prison] iron door walls sealed\",color:\"green\"}"
        fn(f"iron/sload_{i}", [E + f"run forceload add {fl}", f"schedule function np:iron/smake_{i} 20t"])
        fn(f"iron/smake_{i}", [E + "run " + c for c in seal] + [E + f"run forceload remove {fl}", snxt])
        # the door: open / hold / shut
        blocks = p["blocks"]
        inside = P(0, -2, 110)
        bx0 = min(q[0] for q in blocks); bz0 = min(q[2] for q in blocks)
        dw = (bx0 - abs(ox), 110, bz0 - abs(oz))   # doorway volume: the panel plus one block each side
        dspan = "dx=2,dy=2,dz=2"
        fn(f"iron/open_{i}", [f"setblock {q[0]} {q[1]} {q[2]} minecraft:air" for q in blocks] + [
            f"playsound minecraft:block.piston.extend block @a {cx} {cy} {cz} 1 0.8",
            f"scoreboard players set #ir{i} np 30"])
        fn(f"iron/shut_{i}", [f"fill {q[0]} {q[1]} {q[2]} {q[0]} {q[1]} {q[2]} minecraft:iron_block replace minecraft:air" for q in blocks] + [
            f"playsound minecraft:block.piston.contract block @a {cx} {cy} {cz} 1 0.8"])
        keytry = [f"execute if items entity @s weapon.mainhand *[minecraft:custom_data~{{nkey:\"{k}\"}}] run return run function np:iron/open_{i}" for k in KEY_NAMES]
        fn(f"iron/try_{i}", keytry + ["title @s[type=player] actionbar {text:\"This iron door opens for anyone holding a Null key\",color:\"gray\"}"])
        ip = "%.1f %d %.1f" % (inside[0] + 0.5, inside[1], inside[2] + 0.5)
        op = "%.1f %d %.1f" % (P(0, 2, 110)[0] + 0.5, 110, P(0, 2, 110)[2] + 0.5)
        run.append(f"execute unless score #ir{i} np matches 1.. if score #t4 np matches 0 positioned {ip} as @e[type=!item,tag=!np_kit,distance=..2.5] run function np:iron/try_{i}")
        run.append(f"execute unless score #ir{i} np matches 1.. if score #t4 np matches 0 positioned {op} as @e[type=!item,tag=!np_kit,distance=..2.5] run function np:iron/try_{i}")
        run.append(f"execute unless score #ir{i} np matches 1.. if score #t4 np matches 0 positioned {ip} if entity @e[tag=np_kit,distance=..2.5] run function np:iron/open_{i}")
        run.append(f"execute if score #t4 np matches 0 if score #ir{i} np matches 2.. run scoreboard players remove #ir{i} np 1")
        run.append(f"execute if score #ir{i} np matches 1 positioned {dw[0]} {dw[1]} {dw[2]} if entity @e[type=!item,{dspan}] run scoreboard players set #ir{i} np 6")
        run.append(f"execute if score #ir{i} np matches 1 run function np:iron/shut_{i}")
        run.append(f"execute if score #ir{i} np matches 1 run scoreboard players set #ir{i} np 0")
    fn("iron/build", ["function np:iron/load_0", f"tellraw @a {{text:\"[Null Prison] building {len(posts)} guard posts behind the iron doors...\",color:\"gray\"}}"])
    fn("iron/seal", ["function np:iron/sload_0"])
    fn("iron/built", [f"tellraw @a {{text:\"[Null Prison] {len(posts)} guard posts built\",color:\"green\"}}"])


def build(dim, out, world, hero="@a"):
    root = out / "null_prison_np"
    if root.exists():
        shutil.rmtree(root)
    F = root / "data/np/function"
    def fn(name, lines):
        p = F / f"{name}.mcfunction"; p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("\n".join(lines) + "\n", encoding="utf8")
    (root / "data/minecraft/tags/function").mkdir(parents=True)
    json.dump({"pack": {"description": "Null Prison: banner keys, bot-usable gates, cameras", "min_format": [94, 1], "max_format": [94, 1]}}, open(root / "pack.mcmeta", "w"))
    json.dump({"values": ["np:load"]}, open(root / "data/minecraft/tags/function/load.json", "w"))
    json.dump({"values": ["np:tick"]}, open(root / "data/minecraft/tags/function/tick.json", "w"))
    E = f"execute in {dim} "

    fn("load", ["scoreboard objectives add np dummy", "scoreboard players add #ready np 0",
                "execute unless score #autokit np matches -1.. run scoreboard players set #autokit np 1"])
    # tick: only work while a player is in the map
    fn("tick", [E + "if entity @a[distance=0..] run function np:run"])
    run = ["scoreboard players add #t np 1"]
    for g, (k, bulb, sides) in GATES.items():
        run.append(f"execute if score #cd_{g} np matches 1.. run scoreboard players remove #cd_{g} np 1")
        for si, (d, b, bs) in enumerate(sides):
            n = f"{g}_{si}"
            # wrong item in the insert dropper -> spit it back out
            run.append(f"execute if items block {xyz(d)} container.* *[!minecraft:custom_data~{{nkey:\"{k}\"}}] run function np:gate/reject_{n}")
            # a bot / anyone holding the key at the button -> insert + press
            bx, by, bz = b[0] + 0.5, b[1] - 1, b[2] + 0.5
            story = "unless score #beat np matches 1..9 " if g in ("g3", "g5") else ""   # during the story only the hero opens G3 / G5
            run.append(f"execute if score #cd_{g} np matches 0 unless block {xyz(DOOR_CELL[g])} minecraft:air positioned {bx} {by} {bz} as @e[type=!item,tag=!np_manual,tag=!np_kit,distance=..2.3] if items entity @s weapon.mainhand {pred(k)} run function np:gate/auto_{n}")
            run.append(f"execute if score #cd_{g} np matches 0 {story}unless block {xyz(DOOR_CELL[g])} minecraft:air positioned {bx} {by} {bz} as @e[tag=np_kit,distance=..2.3,limit=1] run function np:gate/auto_{n}")   # a kitted guard carries every key: no hand swap, sword + shield stay
            run.append(f"execute if score #cd_{g} np matches 28 if score #side_{g} np matches {si} run setblock {xyz(b)} minecraft:polished_blackstone_button[{bs},powered=false]")
            run.append(f"execute if score #cd_{g} np matches 1..30 if score #side_{g} np matches {si} positioned {bx} {by} {bz} run kill @e[type=item,distance=..3,tag=!np_keep,nbt={{Item:{{components:{{\"minecraft:custom_data\":{{nkey:\"{k}\"}}}}}}}}]")
            fn(f"gate/reject_{n}", [
                f"summon item {bx} {by + 0.2} {bz} {{Item:{{id:\"minecraft:stone\",count:1}},PickupDelay:10,Tags:[\"np_new\"]}}",
                f"data modify entity @e[type=item,tag=np_new,limit=1] Item set from block {xyz(d)} Items[0]",
                "tag @e[tag=np_new] remove np_new",
                f"data remove block {xyz(d)} Items[0]",
                f"playsound minecraft:block.iron_door.close block @a {bx} {by} {bz} 1 0.6",
                f"title @a[distance=..6] actionbar {{text:\"This lock needs the {KEYS[k][1]}\",color:\"{KEYS[k][2]}\"}}" if False else
                f"execute positioned {bx} {by} {bz} run title @a[distance=..6] actionbar {{text:\"This lock needs the {KEYS[k][1]}\",color:\"{KEYS[k][2]}\"}}",
            ])
            fn(f"gate/auto_{n}", [
                f"item replace block {xyz(d)} container.0 with {key_item(k)}",
                f"setblock {xyz(b)} minecraft:polished_blackstone_button[{bs},powered=true]",
                f"playsound minecraft:block.stone_button.click_on block @a {bx} {by} {bz} 1 1",
                f"scoreboard players set #cd_{g} np 40", f"scoreboard players set #side_{g} np {si}",
            ])
    # cell key: flip the lever of the cell you stand at (every 4 ticks); levers are on the wall above the door, outside
    run.append("execute if score #t np matches 0.. run scoreboard players operation #t4 np = #t np")
    run.append("scoreboard players set #four np 4")
    run.append("scoreboard players operation #t4 np %= #four np")
    run.append("execute if score #beat np matches 1.. run function np:story/tick")
    run.append(f"execute if score #t4 np matches 0 as @e[type=!item] if items entity @s weapon.mainhand {pred('cell')} at @s run function np:cells/open_here")
    run.append("execute if score #t4 np matches 0 as @e[tag=np_kit_cell] at @s run function np:cells/open_here")
    run.append("execute if score #autokit np matches 1 if score #t np matches 0.. run scoreboard players operation #t100 np = #t np")
    run.append("scoreboard players set #hund np 100")
    run.append("execute if score #autokit np matches 1 run scoreboard players operation #t100 np %= #hund np")
    SH = "minecraft:shield[minecraft:base_color=gray]"
    GUARD = "if items entity @s weapon.offhand minecraft:shield[minecraft:base_color=gray]"   # a Null guard = whoever carries the Gray Shield; cellmates never do
    run.append(f"execute if score #autokit np matches 1 if score #t100 np matches 0 as @a[distance=0..] at @s as @e[type=!player,tag=!np_kit,tag=!np_nokit,tag=!np_hero,distance=..64] {GUARD} run function np:bots/kit_self")
    run.append(f"execute if score #t100 np matches 0 as @e[tag=np_kit,tag=!np_manualkit] unless entity @s[type=armor_stand] unless items entity @s weapon.offhand minecraft:shield[minecraft:base_color=gray] run function np:bots/unkit_self")
    iron_posts(fn, run, E)
    fn("run", run)
    # a lever changed by command does not update the door below the block it powers, so open the doors too
    fn("cells/open_here", [f"fill ~-2 ~-1 ~-2 ~2 ~3 ~2 minecraft:lever[face=wall,facing={f},powered=true] replace minecraft:lever[face=wall,facing={f},powered=false]" for f in ("north", "south", "east", "west")] +
                          ["scoreboard players set #opened np 0"] +
                          [c for f in ("north", "south", "east", "west") for h in ("lower", "upper") for hg in ("left", "right") for c in (
                              f"execute store result score #n np run fill ~-2 ~-1 ~-2 ~2 ~2 ~2 minecraft:iron_door[facing={f},half={h},hinge={hg},open=true,powered=false] replace minecraft:iron_door[facing={f},half={h},hinge={hg},open=false,powered=false]",
                              "scoreboard players operation #opened np += #n np")] +
                          ["execute if score #opened np matches 1.. run playsound minecraft:block.iron_door.open block @a ~ ~ ~ 1 1"])
    fn("cells/close_here", [f"fill ~-3 ~-2 ~-3 ~3 ~4 ~3 minecraft:lever[face=wall,facing={f},powered=false] replace minecraft:lever[face=wall,facing={f},powered=true]" for f in ("north", "south", "east", "west")] +
                           door_fills("", ("~-3", "~-2", "~-3", "~3", "~3", "~3"), False))

    # keys
    for k in KEYS:
        fn(f"keys/{k}", [f"give @s {key_item(k)}"])
        fn(f"keys/hand_{k}", [f"item replace entity @s weapon.mainhand with {key_item(k)}"])
    fn("keys/all", [f"give @s {key_item(k)}" for k in KEYS])
    # ---- bot key kits: a kitted bot carries every gate key (the right one goes into its hand at each lock) ----
    (root / "data/np/tags/entity_type").mkdir(parents=True, exist_ok=True)
    json.dump({"values": [{"id": "minecraft:" + t, "required": False} for t in ("player", "item", "item_frame", "glow_item_frame", "painting", "marker", "interaction",
               "text_display", "item_display", "block_display", "experience_orb", "arrow", "spectral_arrow", "trident", "falling_block",
               "tnt", "snowball", "egg", "ender_pearl", "splash_potion", "lingering_potion", "wind_charge", "fireball", "small_fireball", "leash_knot", "lightning_bolt", "area_effect_cloud",
               "minecart", "chest_minecart", "hopper_minecart", "furnace_minecart", "tnt_minecart", "command_block_minecart", "spawner_minecart")]},
              open(root / "data/np/tags/entity_type/not_bot.json", "w"))
    json.dump({"values": [{"id": "minecraft:" + t, "required": False} for t in ("mannequin", "armor_stand", "villager", "vindicator", "pillager", "evoker",
               "iron_golem", "zombie", "husk", "drowned", "zombie_villager", "skeleton", "stray", "wither_skeleton", "piglin_brute", "witch", "illusioner")]},
              open(root / "data/np/tags/entity_type/guard.json", "w"))
    fn("bots/kit_self", ["tag @s add np_kit", "tag @s remove np_nokit",
                         # player-type guards (Unstable bots): all 5 keys in the inventory, hands untouched
                         *[f"item replace entity @s[type=player] inventory.{i} with {key_item(k)}" for i, k in enumerate(("exit", "armory", "warden", "block", "cell"))],
                         *[f"item replace entity @s[type=villager] villager.{i} with {key_item(k)}" for i, k in enumerate(("exit", "armory", "warden", "block", "cell"))],
                         # mobs: keys only go in EMPTY slots, so a guard keeps its sword and its gray shield
                         f"execute if entity @s[type=!player] unless items entity @s weapon.mainhand * run item replace entity @s weapon.mainhand with {key_item('block')}",
                         f"execute if entity @s[type=!player] unless items entity @s weapon.offhand * run item replace entity @s weapon.offhand with {key_item('cell')}",
                         f"execute if entity @s[type=!player] unless items entity @s armor.head * run item replace entity @s armor.head with {key_item('warden')}",
                         "execute if entity @s[type=!player,type=!armor_stand] if items entity @s armor.head #minecraft:banners run data merge entity @s {drop_chances:{head:2.0f}}",
                         "execute if entity @s[type=!player,type=!armor_stand] if items entity @s weapon.mainhand #minecraft:banners run data merge entity @s {drop_chances:{mainhand:2.0f}}",
                         "execute if entity @s[type=!player,type=!armor_stand] if items entity @s weapon.offhand #minecraft:banners run data merge entity @s {drop_chances:{offhand:2.0f}}",
                         "data merge entity @s[type=!armor_stand,type=!player] {PersistenceRequired:1b}",
                         "particle minecraft:happy_villager ~ ~1.5 ~ 0.3 0.4 0.3 0 8"])
    # a Null guard (Gray Shield in the off hand) killed by a player drops all 5 keys at the player's feet.
    # No NBT predicate: on Paper an nbt check on a mannequin fails to serialize and the trigger never fires
    # (seen in the server log on 2026-12-20), so the guard is matched by its equipment instead.
    (root / "data/np/advancement").mkdir(parents=True, exist_ok=True)
    guard = [{"condition": "minecraft:entity_properties", "entity": "this", "predicate": {"equipment": {"offhand": {
        "items": "minecraft:shield", "components": {"minecraft:base_color": "gray"}}}}}]
    json.dump({"criteria": {"kill": {"trigger": "minecraft:player_killed_entity", "conditions": {"entity": guard}}},
        "rewards": {"function": "np:bots/guard_killed"}}, open(root / "data/np/advancement/guard_keys.json", "w"))
    fn("bots/guard_killed", ["advancement revoke @s only np:guard_keys", "execute at @s run function np:bots/guard_drop_here"])
    drop = ["tag @s add np_dropped"]
    for k in ("exit", "armory", "warden", "block", "cell"):
        drop += [f"summon item ~ ~0.5 ~ {{Item:{{id:\"minecraft:stone\",count:1}},Tags:[\"np_newkey\"],PickupDelay:10s}}",
                 f"item replace entity @e[type=item,tag=np_newkey,limit=1,sort=nearest] contents with {key_item(k)}",
                 "tag @e[type=item,tag=np_newkey] remove np_newkey"]
    drop += ["playsound minecraft:entity.item.pickup player @a ~ ~ ~ 1 0.6",
             'tellraw @a[distance=..16] {"text":"The guard dropped all 5 keys.","color":"gold"}']
    fn("bots/guard_drop", drop)
    fn("bots/guard_drop_here", drop[1:])
    keypred = "#minecraft:banners[minecraft:custom_data~{nkey:\"%s\"}]"
    unk = ["tag @s remove np_kit"]
    for slot in ("weapon.mainhand", "weapon.offhand", "armor.head"):
        for k in ("exit", "armory", "warden", "block", "cell"):
            unk.append(f"execute if items entity @s {slot} {keypred % k} run item replace entity @s {slot} with minecraft:air")
    fn("bots/unkit_self", unk)
    fn("bots/fix_cellmates", ["scoreboard players set #k np 0",
                              E + f"as @e[tag=np_kit,tag=!np_manualkit,type=!armor_stand] unless items entity @s weapon.offhand {SH} run scoreboard players add #k np 1",
                              E + f"as @e[tag=np_kit,tag=!np_manualkit,type=!armor_stand] unless items entity @s weapon.offhand {SH} run function np:bots/unkit_self",
                              'tellraw @a [{"text":"[Null Prison] keys taken back from ","color":"yellow"},{"score":{"name":"#k","objective":"np"}},{"text":" cellmates (only Gray Shield guards keep keys)."}]'])
    fn("bots/kit", ["scoreboard players set #k np 0",
                    "execute as @e[type=!#np:not_bot,distance=..10] run scoreboard players add #k np 1",
                    "execute as @e[type=!#np:not_bot,distance=..10] at @s run function np:bots/kit_self",
                    "tag @e[tag=np_kit,distance=..10] add np_manualkit",
                    'tellraw @s [{"text":"[Null Prison] key kit given to ","color":"green"},{"score":{"name":"#k","objective":"np"},"color":"green"},{"text":" bots within 10 blocks. They open every banner gate.","color":"green"}]'])
    fn("bots/kit_all", ["scoreboard players set #k np 0",
                        E + "as @e[type=!#np:not_bot] run scoreboard players add #k np 1",
                        E + "as @e[type=!#np:not_bot] at @s run function np:bots/kit_self",
                        'tellraw @s [{"text":"[Null Prison] key kit given to ","color":"green"},{"score":{"name":"#k","objective":"np"},"color":"green"},{"text":" bots in loaded chunks.","color":"green"}]'])
    fn("bots/kit_cells_on", ["tag @e[tag=np_kit,distance=..10] add np_kit_cell", "tellraw @s {text:\"Kitted bots within 10 blocks now also open cell doors they walk past.\",color:\"green\"}"])
    fn("bots/kit_cells_off", ["tag @e[tag=np_kit_cell] remove np_kit_cell"])
    fn("bots/unkit", ["item replace entity @e[tag=np_kit,distance=..10] weapon.mainhand with minecraft:air",
                      "item replace entity @e[tag=np_kit,distance=..10] weapon.offhand with minecraft:air",
                      "tag @e[tag=np_kit,distance=..10] add np_nokit", "tag @e[tag=np_kit_cell,distance=..10] remove np_kit_cell",
                      "tag @e[tag=np_kit,distance=..10] remove np_kit", "tellraw @s {text:\"Key kits taken from bots within 10 blocks.\",color:\"gray\"}"])
    fn("bots/auto_on", ["scoreboard players set #autokit np 1", "tellraw @s {text:\"Auto kit ON (default): every guard (Unstable bot / mannequin, villager, illager, zombie, skeleton, iron golem, armor stand) within 64 blocks of a player gets every key.\",color:\"green\"}"])
    fn("bots/auto_off", ["scoreboard players set #autokit np -1", "tellraw @s {text:\"Auto kit OFF.\",color:\"gray\"}"])
    fn("bots/count", ["scoreboard players set #k np 0", E + "as @e[tag=np_kit] run scoreboard players add #k np 1",
                      'tellraw @s [{"text":"kitted bots loaded: "},{"score":{"name":"#k","objective":"np"}}]'])
    fn("keys/slide_block_key", [E + f"run summon item {xyz(HERO_CELL['inside'])} {{Item:{{id:\"minecraft:gray_banner\",count:1}},Tags:[\"np_slide\",\"np_keep\"],Motion:[-0.18d,0.05d,0.0d]}}",
                                E + f"run data modify entity @e[type=item,tag=np_slide,limit=1] Item set value {{id:\"minecraft:gray_banner\",count:1}}",
                                E + f"run item replace entity @e[type=item,tag=np_slide,limit=1] contents with {key_item('block')}",
                                E + "run tag @e[tag=np_slide] remove np_slide",
                                E + f"run playsound minecraft:item.armor.equip_leather block @a {xyz(HERO_CELL['inside'])} 1 0.8"])

    # setup: forceload, then (20 ticks later, chunks loaded) fill filters/keys, close gates, verify
    fn("setup", [E + f"run forceload add {a[0]} {a[1]} {a[2]} {a[3]}" for a in AREAS] +
                ["schedule function np:setup_fill 20t", "tellraw @a {text:\"[Null Prison] setup: loading the gate area...\",color:\"gray\"}"])
    fl = []
    for g, (k, bulb, sides) in GATES.items():
        fl.append(f"scoreboard players set #cd_{g} np 0")
        for d, b, bs in sides:
            up, lo = hoppers(d, b)
            fl += [E + f"run data remove block {xyz(up)} Items", E + f"run item replace block {xyz(up)} container.4 with {key_item(k, 5)}",
                   E + f"run data remove block {xyz(lo)} Items", E + f"run item replace block {xyz(lo)} container.0 with {key_item(k, 1)}",
                   E + f"run data remove block {xyz(d)} Items", E + f"run data remove block {xyz((d[0], d[1] - 1, d[2]))} Items",
                   E + f"run setblock {xyz(b)} minecraft:polished_blackstone_button[{bs},powered=false]"]
    fl += cell_cmds(E, HERO_CELL, False) + cell_cmds(E, ALLY_CELL, False)
    for k, p in KEY_CHESTS.items():
        fl += [E + f"run data remove block {xyz(p)} Items", E + f"run item replace block {xyz(p)} container.13 with {key_item(k)}"]
    fl += [E + f"run item replace block {xyz(KEY_CHESTS['exit'])} container.11 with {BOOK}"]
    fl += ["schedule function np:setup_close 10t", "tellraw @a {text:\"[Null Prison] setup: filters loaded, gates closing...\",color:\"gray\"}"]
    fn("setup_fill", fl)
    cl = [E + f"if block {xyz(DOOR_CELL[g])} minecraft:air run function np:gate/auto_{g}_0" for g in GATES]
    cl += ["schedule function np:setup_done 60t"]
    fn("setup_close", cl)
    done = ["scoreboard players set #fail np 0"]
    def fail(cond, msg):
        done.append(E + f"{cond} run scoreboard players add #fail np 1")
        done.append(E + f"{cond} run tellraw @a {{text:\"[Null Prison] {msg}\",color:\"red\"}}")
    for g, (k, bulb, sides) in GATES.items():
        fail(f"if block {xyz(DOOR_CELL[g])} minecraft:air", f"gate {g.upper()} is still OPEN - run /function np:setup again")
        for si, (d, b, bs) in enumerate(sides):
            up, lo = hoppers(d, b)
            fail(f"unless items block {xyz(up)} container.4 {pred(k)}", f"{g.upper()} lock {si + 1}: filter not loaded - run /function np:setup again")
    fail(f"unless items block {xyz(KEY_CHESTS['exit'])} container.* {pred('exit')}", "Exit Key missing from the warden chest - run /function np:setup again")
    fail(f"unless block {xyz(HERO_CELL['door'])} minecraft:iron_door[open=false]", "hero cell door is not closed")
    done += [E + f"run kill @e[type=item,x={AREAS[0][0]},y=100,z={AREAS[0][1]},dx=212,dy=25,dz=340,tag=!np_keep]"]
    done += [E + f"run forceload remove {a[0]} {a[1]} {a[2]} {a[3]}" for a in AREAS]
    done += ["execute if score #fail np matches 0 run tellraw @a {text:\"[Null Prison] ready: all 8 gates closed, 16 locks loaded, keys placed.\",color:\"green\"}"]
    fn("setup_done", done)
    fn("gates/status", [E + f"if block {xyz(DOOR_CELL[g])} minecraft:air run tellraw @s {{text:\"{g.upper()} ({KEYS[k][1]}): OPEN\",color:\"yellow\"}}" for g, (k, bulb, _) in GATES.items()] +
                       [E + f"unless block {xyz(DOOR_CELL[g])} minecraft:air run tellraw @s {{text:\"{g.upper()} ({KEYS[k][1]}): closed\",color:\"gray\"}}" for g, (k, bulb, _) in GATES.items()])
    for g in GATES:
        fn(f"gates/toggle_{g}", [E + f"run function np:gate/auto_{g}_0"])


    # ---- story beats (one real player; Rook is the voice from the next cell) ----
    H = hero  # "@a" on the server; tests use "@e" so an armor stand can walk the story
    def say(txt): return f'tellraw @a [{{"text":"<{ROOK}> ","color":"gray"}},{{"text":"{txt}","color":"white"}}]'
    def near(pt, r): return f"positioned {pt[0] + 0.5} {pt[1]} {pt[2] + 0.5} if entity {H}[tag=np_hero,distance=..{r}]"
    fn("story/start", [f"tag {H} remove np_hero", "tag @s add np_hero", "tag @s add np_manual", "gamemode adventure @s", "clear @s", "effect clear @s",
                       E + f"run tp @s {xyz(HERO_CELL['inside'])} -90 0", "function np:rec/hero_cell_close",
                       E + "run kill @e[type=item,tag=np_story]",
                       "scoreboard players set #beat np 1", "scoreboard players set #bt np 0",
                       "tellraw @a {text:\"[Null Prison] story started - just play, the beats trigger by themselves.\",color:\"dark_gray\"}"])
    fn("story/stop", ["scoreboard players set #beat np 0", f"tag {H} remove np_hero"])
    st = ["scoreboard players add #bt np 1"]
    def at(n, t, cmd): st.append(f"execute if score #beat np matches {n} if score #bt np matches {t} run {cmd}")
    def when(n, cond, cmd): st.append(f"execute if score #beat np matches {n} {cond} run {cmd}")
    go = lambda n: f"function np:story/next_{n}"
    HK = STORY["hub_key"]
    # 1 cell
    at(1, 60, f'title @a[tag=np_hero] title {{"text":"NULL PRISON","color":"dark_red"}}')
    at(1, 60, f'title @a[tag=np_hero] subtitle {{"text":"Day 1","color":"gray"}}')
    at(1, 200, say("Psst. New guy. Over here. The wall."))
    at(1, 260, say("Nobody gets out of Null Prison."))
    at(1, 320, say("...unless they listen to me. Call me Rook."))
    at(1, 400, say("Check under your door."))
    at(1, 400, "function np:keys/slide_cell_key")
    at(1, 401, go(2))
    # 2 wait until the hero is out of the cell
    when(2, near(STORY["cell_out"], 2), go(3))
    # 3 walk; the Warden Key appears when the hero is within 24 blocks of it (chunk loaded, no time for bots)
    at(3, 20, say("You're out. Don't run, guards notice running."))
    at(3, 80, say("Walkway south, then the big tunnel west. I left you a present."))
    when(3, "if score #bt np matches 81.. " + near(HK, 24), go(4))
    at(4, 1, E + f"run summon item {HK[0] + 0.5} {HK[1] + 0.2} {HK[2] + 0.5} {{Item:{{id:\"minecraft:brown_banner\",count:1}},Age:-32768s,Glowing:1b,Tags:[\"np_story\",\"np_keep\",\"np_new\"]}}")
    at(4, 1, E + f"run item replace entity @e[type=item,tag=np_new,limit=1] contents with {key_item('warden')}")
    at(4, 1, E + "run tag @e[tag=np_new] remove np_new")
    when(4, "if score #bt np matches 2.. " + near(HK, 3), go(5))
    # 5 key in hand (fallback: hand it over if a bot took it)
    at(5, 1, f"execute as @a[tag=np_hero] unless items entity @s container.* {pred('warden')} run give @s {key_item('warden')}")
    at(5, 10, say("The warden's own key. Gate three, north side."))
    when(5, "if score #bt np matches 10.. " + near(STORY["g3"], 4), go(6))
    at(6, 10, say("Banner in the slot. Then the button."))
    when(6, near(STORY["chest"], 4), go(7))
    at(7, 10, say("The red banner. That one is your way out."))
    at(7, 70, say("Gate five. All the way west. Go."))
    when(7, "if score #bt np matches 70.. " + near(STORY["g5"], 4), go(8))
    at(8, 10, say("Almost there. Don't look back."))
    when(8, near(STORY["past_g5"], 3), go(9))
    # 9 betrayal
    at(9, 1, "function np:rec/alarm")
    at(9, 40, say("Thank you for testing my locks, Subject 47."))
    at(9, 60, E + f"if block {xyz(DOOR_CELL['g5'])} minecraft:air run function np:gate/auto_g5_0")
    at(9, 100, say("Every prisoner who trusted Rook... is still here."))
    when(9, "if score #bt np matches 100.. " + near(STORY["tunnel"], 6), go(10))
    # 10 cliffhanger
    at(10, 20, say("You didn't escape. You reached floor two."))
    at(10, 80, f'title @a[tag=np_hero] title {{"text":"TO BE CONTINUED","color":"white"}}')
    at(10, 80, f'title @a[tag=np_hero] subtitle {{"text":"Null Prison - Episode 2","color":"dark_red"}}')
    at(10, 200, "scoreboard players set #beat np 0")
    fn("story/tick", st)
    for n in range(1, 11):
        fn(f"story/next_{n}", [f"scoreboard players set #beat np {n}", "scoreboard players set #bt np 0"])
        fn(f"story/jump_{n}", [f"function np:story/next_{n}"])
    fn("story/beat", ["tellraw @s [{\"text\":\"beat \"},{\"score\":{\"name\":\"#beat\",\"objective\":\"np\"}}]"])
    fn("keys/slide_cell_key", [E + f"run summon item {HERO_CELL['inside'][0] + 2.5} 110.2 {HERO_CELL['inside'][2]} {{Item:{{id:\"minecraft:light_gray_banner\",count:1}},Tags:[\"np_slide\",\"np_keep\",\"np_story\"],Motion:[-0.25d,0.05d,0.0d],Age:-32768s}}",
                               E + f"run item replace entity @e[type=item,tag=np_slide,limit=1] contents with {key_item('cell')}",
                               E + "run tag @e[tag=np_slide] remove np_slide",
                               E + f"run playsound minecraft:item.armor.equip_leather block @a {xyz(HERO_CELL['inside'])} 1 0.8"])

    # cameras + recording helpers
    for n, (x, y, z, yaw, pitch, note) in CAMS.items():
        fn(f"cam/{n}", ["gamemode spectator @s", E + f"run tp @s {x} {y} {z} {yaw} {pitch}", f"title @s actionbar {{text:\"cam: {n}\",color:\"gray\"}}"])
    fn("rec/hero_start", ["gamemode adventure @s", E + f"run tp @s {xyz(HERO_CELL['inside'])} -90 0", "clear @s", "effect clear @s"])
    fn("rec/manual_on", ["tag @s add np_manual", "tellraw @s {text:\"Keys in your hand no longer auto-open locks: put them in the dropper and press the button.\",color:\"gray\"}"])
    fn("rec/manual_off", ["tag @s remove np_manual"])
    fn("rec/hero_cell_open", cell_cmds(E, HERO_CELL, True))
    fn("rec/hero_cell_close", cell_cmds(E, HERO_CELL, False))
    fn("rec/ally_cell_open", cell_cmds(E, ALLY_CELL, True))
    fn("rec/ally_cell_close", cell_cmds(E, ALLY_CELL, False))
    fn("rec/alarm", [E + "as @a[distance=0..] at @s run playsound minecraft:block.bell.use master @s ~ ~ ~ 1 0.5",
                     E + "as @a[distance=0..] at @s run playsound minecraft:block.bell.resonate master @s ~ ~ ~ 1 0.6",
                     "schedule function np:rec/alarm_ring 20t append", "schedule function np:rec/alarm_ring 40t append", "schedule function np:rec/alarm_ring 60t append",
                     E + "run title @a[distance=0..] title {text:\"LOCKDOWN\",color:\"dark_red\"}",
                     E + "run title @a[distance=0..] subtitle {text:\"a prisoner is out of his cell\",color:\"gray\"}"])
    fn("rec/alarm_ring", [E + "as @a[distance=0..] at @s run playsound minecraft:block.bell.use master @s ~ ~ ~ 1 0.5"])
    fn("rec/clean_items", ["kill @e[type=item,distance=..40,tag=!np_keep]"])

    # loot restore: batches of <=256 chunks, each forceloaded 20 ticks before writing; counts what really restored
    if world:
        loot = original_loot(world)
        tiles = {}
        for p, snbt in loot.items():
            tiles.setdefault((p[0] // 256, p[2] // 256), []).append((p, snbt))
        tl = sorted(tiles.items())
        fn("loot/restore", ["scoreboard players set #restored np 0", "function np:loot/load_0",
                            f"tellraw @a {{text:\"[Null Prison] restoring loot in {len(tl)} batches...\",color:\"gray\"}}"])
        for i, (key, items) in enumerate(tl):
            xs = [p[0] for p, _ in items]; zs = [p[2] for p, _ in items]
            bnd = f"{min(xs)} {min(zs)} {max(xs)} {max(zs)}"
            fn(f"loot/load_{i}", [E + f"run forceload add {bnd}", f"schedule function np:loot/fill_{i} 20t"])
            body = []
            for p, snbt in sorted(items):
                body += [E + f"run data remove block {xyz(p)} Items",
                         E + f"store success score #s np run data modify block {xyz(p)} Items set value {snbt}", "scoreboard players operation #restored np += #s np"]
            body += [E + f"run forceload remove {bnd}"]
            body += [f"schedule function np:loot/load_{i + 1} 2t" if i + 1 < len(tl) else "function np:loot/done"]
            fn(f"loot/fill_{i}", body)
        fn("loot/done", [f'tellraw @a [{{"text":"[Null Prison] loot restored in ","color":"green"}},{{"score":{{"name":"#restored","objective":"np"}},"color":"green"}},{{"text":" of {len(loot)} containers","color":"green"}}]'])
        print("loot containers:", len(loot), "batches:", len(tl))
    print("datapack ->", root, "dim", dim)
    return root


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--dim", default="minecraft:map_null_prison")
    ap.add_argument("--out", default=str(HERE / "out/np-datapack-server"))
    ap.add_argument("--world", default=str(HERE / "source/null_prison/null_prison"))
    a = ap.parse_args()
    build(a.dim, pathlib.Path(a.out), a.world)
