"""build_prison.py - "I Escaped Minecraft's Most Secure Prison" recording map (Java 1.21.11 / Paper).

  python -X utf8 build_prison.py --world "<saves>/SMP Prison - Recording Map" [--dim minecraft:overworld]
  python -X utf8 build_prison.py --schem-only

Builds: terrain (plateau, mountain ring, river canyon, forest), the prison (outer wall + patrol walkway, 4 guard
towers, gatehouse, 32-cell block with catwalks, solitary block, cafeteria + secret piston passage, guard HQ with
surveillance room, armory and warden's office, underground vault with trap corridor, sewer escape to the canyon),
the cliffhanger overlook and the half-built "Prison II". Writes a datapack (banner keys, redstone doors, vault,
grate, gate, trap, alarm, camera teleports) and LOCATIONS.md with every scene and camera coordinate.
Deterministic: same code -> same world.
"""
from __future__ import annotations
import argparse, json, math, pathlib, shutil, sys
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from mcworld import Canvas, write_world, write_schem

HERE = pathlib.Path(__file__).parent
G = 64  # ground level (top block)
R = 192  # half size of the generated area (384 x 384 blocks = 24 x 24 chunks)

# ---------------------------------------------------------------- materials
WALL, WALL_C, TRIM, TRIM_W = "deepslate_bricks", "cracked_deepslate_bricks", "polished_blackstone_bricks", "polished_blackstone_wall"
FLOOR, IN_WALL, IN_WALL2 = "polished_deepslate", "stone_bricks", "cracked_stone_bricks"
CONC = "gray_concrete"

DOORS: list[dict] = []      # keyed iron doors -> datapack
CAMS: list[dict] = []       # camera / recording positions
SCENES: list[dict] = []     # scripted-scene locations
CHESTS: dict[str, tuple] = {}  # named containers filled by prison:setup
BOT_ROUTES: dict[str, list] = {}
MECH: dict = {}


def cam(name, x, y, z, yaw, pitch, note):
    CAMS.append(dict(name=name, x=x, y=y, z=z, yaw=yaw, pitch=pitch, note=note))


def scene(name, x, y, z, note):
    SCENES.append(dict(name=name, x=x, y=y, z=z, note=note))


def keyed_door(cv: Canvas, name, x, y, z, facing, key, floor=FLOOR, hinge="left"):
    """Iron door whose floor block (y-1) is the 'power slot': the datapack swaps it to a redstone block."""
    cv.door(x, y, z, facing, hinge=hinge)
    cv.set(x, y - 1, z, floor)
    DOORS.append(dict(name=name, x=x, y=y, z=z, key=key, slot=(x, y - 1, z), floor=floor))


def chest(cv: Canvas, name, x, y, z, facing="north", kind="chest"):
    cv.set(x, y, z, f"{kind}[facing={facing}]" if kind != "barrel" else f"barrel[facing={facing}]", {"id": f"minecraft:{kind}", "Items": []})
    CHESTS[name] = (x, y, z)


def banner(cv: Canvas, x, y, z, facing, color, patterns):
    cv.set(x, y, z, f"{color}_wall_banner[facing={facing}]", {"id": "minecraft:banner", "patterns": [{"pattern": f"minecraft:{p}", "color": c} for p, c in patterns]})


def sign(cv: Canvas, x, y, z, facing, lines, wood="dark_oak"):
    msgs = (list(lines) + ["", "", "", ""])[:4]
    cv.set(x, y, z, f"{wood}_wall_sign[facing={facing}]", {"id": "minecraft:sign", "is_waxed": True,
           "front_text": {"messages": msgs, "color": "white", "has_glowing_text": True},
           "back_text": {"messages": ["", "", "", ""], "color": "black", "has_glowing_text": False}})


# ---------------------------------------------------------------- noise
def value_noise(shape, scale, seed):
    rng = np.random.default_rng(seed)
    gx, gz = int(shape[0] / scale) + 3, int(shape[1] / scale) + 3
    grid = rng.random((gx, gz))
    xs = np.arange(shape[0]) / scale; zs = np.arange(shape[1]) / scale
    xi, zi = xs.astype(int), zs.astype(int)
    xf, zf = xs - xi, zs - zi
    xf = xf * xf * (3 - 2 * xf); zf = zf * zf * (3 - 2 * zf)
    a = grid[xi][:, zi]; b = grid[xi + 1][:, zi]; c = grid[xi][:, zi + 1]; d = grid[xi + 1][:, zi + 1]
    top = a + (b - a) * xf[:, None]; bot = c + (d - c) * xf[:, None]
    return top + (bot - top) * zf[None, :]


def fbm(shape, seed):
    return sum(value_noise(shape, s, seed + i) * w for i, (s, w) in enumerate([(64, 0.55), (28, 0.28), (12, 0.12), (5, 0.05)]))


def river_x(z):
    return 100 + 6 * np.sin(z / 40.0)


# ---------------------------------------------------------------- terrain
def terrain(cv: Canvas):
    n = 2 * R
    xs = np.arange(-R, R)[:, None]; zs = np.arange(-R, R)[None, :]
    d = np.sqrt(xs ** 2 + zs ** 2)
    nz = fbm((n, n), 11)
    ridge = 1 - np.abs(fbm((n, n), 29) * 2 - 1)
    rise = np.clip((d - 92) / 90, 0, 1) ** 1.4
    H = G + rise * (34 + 42 * ridge) + (nz - 0.5) * (4 + rise * 18)
    H[d < 88] = G  # build plateau stays flat
    # river canyon: x = river_x(z), banks fall to the water at y=48
    rx = river_x(np.arange(-R, R))[None, :]
    dist = np.abs(xs - rx)
    canyon = np.clip(1 - (dist - 6) / 10, 0, 1)
    H = H * (1 - canyon) + 44 * canyon
    H = np.round(H).astype(int)
    H = np.clip(H, 40, 185)
    self_H = H
    Y = np.arange(cv.sy)[None, :, None] + cv.y0
    Hb = H[:, None, :]
    stone, deep, dirt, grass, snow, gravel, coarse, podzol, sand, bedrock = (cv.id(s) for s in (
        "stone", "deepslate", "dirt", "grass_block", "snow_block", "gravel", "coarse_dirt", "podzol", "sand", "bedrock"))
    cv.a[:] = 0
    cv.a[(Y < Hb)] = stone
    cv.a[(Y < 0) & (Y < Hb)] = deep
    cv.a[(Y >= Hb - 3) & (Y < Hb)] = dirt
    top = np.where(H > 134, snow, np.where(H > 124, cv.id("stone"), grass))
    # patches on the plateau
    patch = fbm((n, n), 77)
    top = np.where((d < 120) & (patch > 0.62), coarse, top)
    top = np.where((d > 96) & (d < 170) & (patch < 0.33), podzol, top)
    top = np.where(canyon > 0.35, gravel, top)
    ii, kk = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
    cv.a[ii, H - cv.y0, kk] = top
    cv.a[:, 0, :] = bedrock
    # steep mountain faces become stone, snow caps
    gy, gx = np.gradient(H.astype(float))
    steep = np.hypot(gx, gy) > 1.6
    cv.a[ii[steep], H[steep] - cv.y0, kk[steep]] = cv.id("stone")
    cv.a[ii[steep & (H > 132)], H[steep & (H > 132)] - cv.y0, kk[steep & (H > 132)]] = cv.id("snow_block")
    # river water y 45..48 (floor 44)
    wmask = canyon > 0.55
    for y in range(45, 49):
        sl = cv.a[:, y - cv.y0, :]
        sl[wmask & (H < y + 1)] = cv.id("water")
    cv.H = H
    return H


def trees(cv: Canvas, H):
    rng = np.random.default_rng(5)
    placed = 0
    for _ in range(9000):
        x, z = int(rng.integers(-R + 4, R - 4)), int(rng.integers(-R + 4, R - 4))
        d = math.hypot(x, z)
        if d < 82 or abs(x - river_x(z)) < 18:
            continue
        h = int(H[x + R, z + R])
        if h > 138 or cv.get(x, h, z) not in ("minecraft:grass_block", "minecraft:podzol", "minecraft:coarse_dirt"):
            continue
        dens = 0.55 if d < 150 else 0.3
        if rng.random() > dens:
            continue
        tall = int(rng.integers(7, 13))
        cv.fill(x, h + 1, z, x, h + tall, z, "spruce_log")
        for i, y in enumerate(range(h + 3, h + tall + 2)):
            rad = max(0, int((tall + 2 - (y - h)) / 3.2)) if (y - h) % 2 == 0 else max(0, int((tall + 2 - (y - h)) / 4.5))
            for dx in range(-rad, rad + 1):
                for dz in range(-rad, rad + 1):
                    if abs(dx) + abs(dz) <= rad + 1 and cv.get(x + dx, y, z + dz) == "minecraft:air":
                        cv.set(x + dx, y, z + dz, "spruce_leaves[persistent=true]")
        cv.set(x, h + tall + 1, z, "spruce_leaves[persistent=true]"); cv.set(x, h + tall + 2, z, "spruce_leaves[persistent=true]")
        placed += 1
    return placed


# ---------------------------------------------------------------- prison: outer wall + towers + gatehouse
W0 = 64  # outer wall half size


def outer_wall(cv: Canvas):
    # yard floor
    cv.fill(-W0, G, -W0, W0, G, W0, "gravel")
    cv.sprinkle((-W0, G, -W0, W0, G, W0), "minecraft:gravel", "coarse_dirt", 0.25, 3)
    cv.sprinkle((-W0, G, -W0, W0, G, W0), "minecraft:gravel", "dirt_path", 0.1, 4)
    # 3-thick ring, y 60..82, walkway on top at y=82 (stand at 83)
    for (x0, z0, x1, z1) in ((-W0, -W0, W0, -W0 + 2), (-W0, W0 - 2, W0, W0), (-W0, -W0, -W0 + 2, W0), (W0 - 2, -W0, W0, W0)):
        cv.fill(x0, 58, z0, x1, 82, z1, WALL)
    cv.sprinkle((-W0, 58, -W0, W0, 82, W0), "minecraft:deepslate_bricks", "cracked_deepslate_bricks", 0.08, 7)
    cv.sprinkle((-W0, 58, -W0, W0, 82, W0), "minecraft:deepslate_bricks", "deepslate_tiles", 0.06, 8)
    # trim bands
    for y in (66, 76):
        for (x0, z0, x1, z1) in ((-W0, -W0, W0, -W0), (-W0, W0, W0, W0), (-W0, -W0, -W0, W0), (W0, -W0, W0, W0)):
            cv.fill(x0, y, z0, x1, y, z1, TRIM)
    # walkway surface + crenellations (outer edge) + inner railing
    for i in range(-W0, W0 + 1):
        for (x, z, ox, oz) in ((i, -W0, 0, -1), (i, W0, 0, 1), (-W0, i, -1, 0), (W0, i, 1, 0)):
            cv.set(x, 82, z, "polished_blackstone_bricks")
            if i % 2 == 0:
                cv.set(x, 83, z, TRIM); cv.set(x, 84, z, TRIM)
            else:
                cv.set(x, 83, z, TRIM)
            ix, iz = x - ox * 2, z - oz * 2
            cv.set(ix, 83, iz, TRIM_W)
    for i in range(-W0 + 8, W0 - 7, 12):  # lanterns on the walkway rail
        for (x, z) in ((i, -W0 + 2), (i, W0 - 2), (-W0 + 2, i), (W0 - 2, i)):
            cv.set(x, 84, z, "lantern")
    # 4 corner towers 11x11, y 58..100
    for sx in (-1, 1):
        for sz in (-1, 1):
            cx, cz = sx * W0, sz * W0
            cv.hollow(cx - 5, 58, cz - 5, cx + 5, 98, cz + 5, WALL, ceil=TRIM)
            cv.sprinkle((cx - 5, 58, cz - 5, cx + 5, 98, cz + 5), "minecraft:deepslate_bricks", "cracked_deepslate_bricks", 0.1, 9 + sx + sz)
            cv.fill(cx - 4, 82, cz - 4, cx + 4, 82, cz + 4, "spruce_planks")       # guard room floor (stand 83)
            cv.fill(cx - 4, 90, cz - 4, cx + 4, 90, cz + 4, "spruce_planks")       # upper lookout floor
            for y in (85, 86, 93, 94):                                             # windows
                for t in (-2, 0, 2):
                    for (x, z) in ((cx - 5, cz + t), (cx + 5, cz + t), (cx + t, cz - 5), (cx + t, cz + 5)):
                        cv.set(x, y, z, "black_stained_glass_pane")
            # doorways from the walkway (inner faces)
            for (x, z) in ((cx - sx * 5, cz - sz * 3), (cx - sx * 3, cz - sz * 5)):
                cv.fill(x, 83, z, x, 84, z, None)
            cv.fill(cx + 3, 83, cz + 3, cx + 3, 89, cz + 3, "ladder[facing=north]")
            cv.set(cx + 3, 83, cz + 4, WALL)
            cv.fill(cx + 3, 90, cz + 3, cx + 3, 90, cz + 3, "spruce_trapdoor[half=top,facing=south]")
            # roof: crown + searchlight (sea lantern core in a lamp cage) + alarm lamp with power slot under it
            for i in range(-5, 6, 2):
                for (x, z) in ((cx + i, cz - 5), (cx + i, cz + 5), (cx - 5, cz + i), (cx + 5, cz + i)):
                    cv.set(x, 99, z, TRIM)
            cv.set(cx, 99, cz, "sea_lantern"); cv.set(cx, 100, cz, "glass"); cv.set(cx, 101, cz, "daylight_detector")
            cv.set(cx + 2, 99, cz, "redstone_lamp"); cv.set(cx + 2, 98, cz, TRIM)
            MECH.setdefault("alarm_slots", []).append((cx + 2, 98, cz))  # redstone block here lights the lamp above
            cv.set(cx - 2, 99, cz, "redstone_lamp"); cv.set(cx - 2, 98, cz, TRIM)
            MECH["alarm_slots"].append((cx - 2, 98, cz))
            cv.set(cx, 84, cz, "lantern"); cv.set(cx - 3, 83, cz - 3, "barrel[facing=up]"); cv.set(cx - 2, 83, cz - 3, "crafting_table")
            banner(cv, cx + sx * 6, 92, cz, "east" if sx > 0 else "west", "black", [("rhombus", "red"), ("border", "gray")])
            banner(cv, cx, 92, cz + sz * 6, "south" if sz > 0 else "north", "black", [("rhombus", "red"), ("border", "gray")])
            BOT_ROUTES.setdefault("wall_patrol", []).append((cx - sx * 4, 83, cz - sz * 4))
    # gatehouse on the south wall (z=+64): opening x -4..4, y 65..73 filled with iron bars (the main gate)
    for gx in (-9, 9):
        cv.hollow(gx - 3, 58, W0 - 4, gx + 3, 92, W0 + 3, WALL, ceil=TRIM)
        for i in range(-3, 4, 2):
            cv.set(gx + i, 93, W0 - 4, TRIM); cv.set(gx + i, 93, W0 + 3, TRIM)
        cv.set(gx, 86, W0 + 3, "black_stained_glass_pane"); cv.set(gx, 87, W0 + 3, "black_stained_glass_pane")
        banner(cv, gx, 80, W0 + 4, "south", "black", [("rhombus", "red"), ("skull", "white"), ("border", "gray")])
    cv.fill(-5, 58, W0 - 3, 5, 82, W0, WALL)
    cv.fill(-4, 65, W0 - 3, 4, 73, W0, None)
    cv.fill(-4, 65, W0 - 1, 4, 73, W0 - 1, "iron_bars")
    MECH["gate"] = [(x, y, W0 - 1) for y in range(73, 64, -1) for x in range(-4, 5)]
    cv.fill(-5, 74, W0, 5, 74, W0, TRIM)
    sign(cv, 0, 76, W0 + 1, "south", ["IRONHOLD", "MAXIMUM", "SECURITY", ""])
    cv.fill(-4, G, W0 - 3, 4, G, W0 + 12, "polished_andesite")  # approach road outside
    for z in range(W0 + 1, W0 + 13, 3):
        cv.set(-5, G + 1, z, "polished_blackstone_wall"); cv.set(-5, G + 2, z, "lantern")
        cv.set(5, G + 1, z, "polished_blackstone_wall"); cv.set(5, G + 2, z, "lantern")
    # yard floodlights
    for (x, z) in ((-40, -2), (40, -2), (-20, 48), (20, 48), (0, 2)):
        cv.fill(x, G + 1, z, x, G + 7, z, TRIM_W); cv.set(x, G + 8, z, "sea_lantern"); cv.set(x, G + 9, z, "polished_blackstone_slab")
    scene("Main gate (final gate / establishing)", 0, 65, W0 - 1, "Iron-bar gate 9x9. /function prison:gate/open lifts it row by row.")
    cam("gate_wide_low", 0, 66, W0 + 24, 180, -12, "Low wide on the gate from the road: establishing shot, gate opening.")
    cam("tower_nw_lookout", -W0, 91, -W0, -45, 20, "Inside the NW tower lookout, over the guard's shoulder onto the yard.")
    cam("wall_patrol_track", -W0 + 1, 84, -20, 0, 5, "On the west walkway: tracking a patrolling guard bot (walk +z).")


# ---------------------------------------------------------------- yard features: panopticon tower, exercise yard, turrets
def yard(cv: Canvas):
    tx, tz = 0, 18
    # octagonal-ish panopticon tower, y 64..112, observation ring of black glass at 100..104
    for y in range(G, 113):
        r = 6 if y < 98 else 8
        for dx in range(-r, r + 1):
            for dz in range(-r, r + 1):
                if abs(dx) + abs(dz) > r + r // 2:
                    continue
                edge = abs(dx) == r or abs(dz) == r or abs(dx) + abs(dz) == r + r // 2
                if y in (G, 97, 98, 112) or edge:
                    st = TRIM if y in (97, 98, 112) or y % 12 == 0 else WALL
                    if 100 <= y <= 104 and edge:
                        st = "black_stained_glass"
                    cv.set(tx + dx, y, tz + dz, st)
                else:
                    cv.set(tx + dx, y, tz + dz, None)
    cv.sprinkle((tx - 8, G, tz - 8, tx + 8, 112, tz + 8), "minecraft:deepslate_bricks", "cracked_deepslate_bricks", 0.08, 61)
    for y in range(G + 1, 97):            # ladder core
        cv.set(tx, y, tz + 1, "ladder[facing=south]")
    cv.fill(tx, G + 1, tz, tx, 97, tz, TRIM)
    cv.set(tx, 98, tz + 1, "air"); cv.set(tx, 97, tz + 1, "ladder[facing=south]")
    cv.fill(tx - 1, G + 1, tz + 6, tx, G + 2, tz + 6, None)   # doorway (south)
    keyed_door(cv, "panopticon_door", tx, G + 1, tz + 6, "south", "block")
    cv.set(tx - 1, G + 1, tz + 6, WALL); cv.set(tx - 1, G + 2, tz + 6, WALL)
    for (dx, dz) in ((3, 0), (-3, 0), (0, -3), (3, 3), (-3, 3)):
        cv.set(tx + dx, 99, tz + dz, "lantern")
    for (dx, dz) in ((0, 0), (5, 0), (-5, 0), (0, 5), (0, -5)):
        cv.set(tx + dx, 113, tz + dz, "sea_lantern")
    for (dx, dz) in ((3, 3), (-3, -3)):
        cv.set(tx + dx, 113, tz + dz, "redstone_lamp"); MECH["alarm_slots"].append((tx + dx, 112, tz + dz)); cv.set(tx + dx, 112, tz + dz, TRIM)
    banner(cv, tx, 95, tz + 7, "south", "black", [("rhombus", "red"), ("skull", "white"), ("border", "gray")])
    scene("Panopticon tower", tx, 99, tz, "Central watchtower: black-glass ring sees every building (surveillance setup, rule 5).")
    cam("panopticon_ring", tx + 6, 101, tz, 90, 30, "Inside the glass ring: guard silhouette over the yard.")
    cam("panopticon_low_hero", tx + 3, 65.2, tz + 14, 165, -38, "Ground, extreme low angle up the tower (title / threat shot).")
    cam("yard_crane_top", -30, 105, 30, -125, 32, "High over the yard: whole prison, tower centre frame (establishing aerial).")
    # exercise yard (SW): fenced with iron bars, pull-up bars, benches, a weights corner
    ex0, ex1, ez0, ez1 = -56, -24, 44, 58
    cv.fill(ex0, G, ez0, ex1, G, ez1, "smooth_stone")
    cv.walls(ex0, G + 1, ez0, ex1, G + 3, ez1, "iron_bars")
    cv.fill(ex1, G + 1, 50, ex1, G + 2, 51, None)
    for x in range(ex0 + 4, ex1 - 2, 6):
        cv.set(x, G + 1, ez0 + 3, "polished_blackstone_wall"); cv.set(x, G + 2, ez0 + 3, "polished_blackstone_wall")
        cv.set(x + 2, G + 1, ez0 + 3, "polished_blackstone_wall"); cv.set(x + 2, G + 2, ez0 + 3, "polished_blackstone_wall")
        cv.fill(x, G + 3, ez0 + 3, x + 2, G + 3, ez0 + 3, "iron_bars")
        cv.fill(x, G + 1, ez1 - 3, x + 3, G + 1, ez1 - 3, "spruce_slab[type=bottom]")
    cv.fill(ex0 + 2, G + 1, ez0 + 7, ex0 + 4, G + 1, ez0 + 9, "anvil[facing=north]")
    scene("Exercise yard", -40, 65, 51, "Day scenes, meeting the ally, the guard drill comedy beat.")
    cam("exercise_yard_fence", -22, 66, 49, 100, 2, "Through the fence bars: prisoners in the yard (voyeur framing).")
    # wall-midpoint turrets (N, E, W)
    for (cx, cz) in ((0, -W0), (W0, 0), (-W0, 0)):
        cv.hollow(cx - 3, 58, cz - 3, cx + 3, 92, cz + 3, WALL, ceil=TRIM)
        cv.fill(cx - 2, 82, cz - 2, cx + 2, 82, cz + 2, "spruce_planks")
        for i in range(-3, 4, 2):
            for (x, z) in ((cx + i, cz - 3), (cx + i, cz + 3), (cx - 3, cz + i), (cx + 3, cz + i)):
                cv.set(x, 93, z, TRIM)
        for (x, z) in ((cx - 3, cz), (cx + 3, cz), (cx, cz - 3), (cx, cz + 3)):
            cv.fill(x, 83, z, x, 84, z, None)
            cv.set(x, 87, z, "black_stained_glass_pane"); cv.set(x, 88, z, "black_stained_glass_pane")
        cv.set(cx, 93, cz, "sea_lantern"); cv.set(cx, 84, cz, "lantern")
    # cafeteria chimneys with campfires (visible smoke at night)
    for (x, z) in ((-50, 36), (-30, 36)):
        cv.fill(x, G + 1, z, x + 1, 80, z + 1, "bricks")
        cv.set(x, 81, z, "campfire[lit=true,signal_fire=true]"); cv.set(x + 1, 81, z + 1, "campfire[lit=true,signal_fire=true]")
        cv.set(x, 80, z, "hay_block"); cv.set(x + 1, 80, z + 1, "hay_block")


# ---------------------------------------------------------------- cell block
CB = dict(x0=-16, x1=16, z0=-54, z1=-8)
TIERS = [(1, G), (2, 70), (3, 76)]
ROOF = 83
HERO_CELL = None


def cell_block(cv: Canvas):
    global HERO_CELL
    x0, x1, z0, z1 = CB["x0"], CB["x1"], CB["z0"], CB["z1"]
    cv.hollow(x0, G, z0, x1, ROOF, z1, WALL, floor=FLOOR, ceil=TRIM)
    cv.sprinkle((x0, G, z0, x1, ROOF, z1), "minecraft:deepslate_bricks", "cracked_deepslate_bricks", 0.07, 21)
    cv.fill(x0 + 1, G, z0 + 1, x1 - 1, G, z1 - 1, FLOOR)
    cv.fill(-3, ROOF, z0 + 4, 3, ROOF, z1 - 4, "glass")       # skylight over the atrium
    for z in range(z0 + 5, z1 - 4, 6):
        cv.fill(-3, ROOF, z, 3, ROOF, z, TRIM)
    # outer window slits + buttresses
    for z in range(z0 + 3, z1 - 1, 5):
        for x in (x0, x1):
            for _, fy in TIERS:
                cv.set(x, fy + 3, z, "iron_bars")
    for z in range(z0, z1 + 1, 10):
        for x in (x0 - 1, x1 + 1):
            cv.fill(x, G + 1, z, x, ROOF - 2, z, TRIM)
    # upper floors over cells + catwalks; atrium void |x|<=3; rails; bridges
    for _, fy in TIERS[1:]:
        cv.fill(x0 + 1, fy, z0 + 1, -4, fy, z1 - 1, FLOOR)
        cv.fill(4, fy, z0 + 1, x1 - 1, fy, z1 - 1, FLOOR)
        cv.fill(-4, fy + 1, z0 + 1, -4, fy + 1, z1 - 1, "iron_bars"); cv.fill(4, fy + 1, z0 + 1, 4, fy + 1, z1 - 1, "iron_bars")
        for zb in ((-40, -24) if fy == 70 else (-32,)):
            cv.fill(-3, fy, zb - 1, 3, fy, zb + 1, "polished_blackstone_bricks")
            cv.fill(-3, fy + 1, zb - 1, 3, fy + 1, zb - 1, "iron_bars"); cv.fill(-3, fy + 1, zb + 1, 3, fy + 1, zb + 1, "iron_bars")
            cv.set(-4, fy + 1, zb, "air"); cv.set(4, fy + 1, zb, "air")
    # ladders tier 2 -> 3 at the north end of both catwalks
    for sx_ in (-6, 6):
        cv.fill(sx_, 71, z0 + 1, sx_, 76, z0 + 1, "ladder[facing=south]")
        cv.set(sx_, 76, z0 + 1, "ladder[facing=south]")
    # stairs at the north end of the atrium, y 65 -> 70 going north
    for i in range(5):
        cv.fill(-2, G + 1 + i, z0 + 7 - i, 2, G + 1 + i, z0 + 7 - i, "polished_deepslate_stairs[facing=north]")
        cv.fill(-2, G + 1, z0 + 7 - i, 2, G + i, z0 + 7 - i, FLOOR)
    cv.fill(-3, 70, z0 + 1, 3, 70, z0 + 2, FLOOR)
    cv.set(-4, 71, z0 + 2, "air"); cv.set(4, 71, z0 + 2, "air")
    cv.set(-4, 71, z0 + 1, "air"); cv.set(4, 71, z0 + 1, "air")
    # cells: fronts at x=-8 and x=+8, 8 cells per side per tier, pitch 5 along z
    n = 0
    for tier, fy in TIERS:
        for side in (-1, 1):
            fx = side * 8
            for k in range(8):
                wz = z0 + 2 + k * 5          # cell wall line
                zi0, zi1 = wz + 1, wz + 4    # interior
                xa, xb = sorted((side * 9, side * 15))
                # side walls
                cv.fill(xa, fy + 1, wz, xb, fy + 5, wz, IN_WALL)
                cv.fill(xa, fy + 1, wz + 5, xb, fy + 5, wz + 5, IN_WALL)
                cv.fill(xa, fy + 1, zi0, xb, fy + 5, zi1, None)
                cv.fill(xa, fy, zi0, xb, fy, zi1, "smooth_stone")
                if tier == len(TIERS):
                    cv.fill(xa, fy + 6, zi0, xb, fy + 6, zi1, "smooth_stone")
                # front: bars + keyed door in the middle
                cv.fill(fx, fy + 1, wz, fx, fy + 5, wz + 5, IN_WALL)
                cv.fill(fx, fy + 1, zi0, fx, fy + 3, zi1, "iron_bars")
                cv.fill(fx, fy + 4, zi0, fx, fy + 5, zi1, IN_WALL)
                letter = "A" if side < 0 else "B"
                num = (tier - 1) * 8 + k + 1
                cid = f"{letter}-{num:02d}"
                keyed_door(cv, f"cell_{cid}", fx, fy + 1, zi0 + 1, "east" if side < 0 else "west", "cell", floor=FLOOR)
                # interior: bed against the back wall, lantern, sink (cauldron), barrel
                bx = side * 14
                bf = "west" if side < 0 else "east"
                cv.set(bx, fy + 1, zi1, f"white_bed[facing={bf},part=head]")
                cv.set(bx - side, fy + 1, zi1, f"white_bed[facing={bf},part=foot]")
                cv.set(bx, fy + 1, zi0, "cauldron"); cv.set(side * 13, fy + 1, zi0, "barrel[facing=up]")
                cv.set(side * 12, fy + 4, zi0 + 1, "lantern[hanging=true]"); cv.set(side * 12, fy + 5, zi0 + 1, "chain")
                sign(cv, fx + side * -1, fy + 5, wz + 1, "east" if side < 0 else "west", [cid, "", "", ""], wood="spruce")
                n += 1
                if tier == 1 and side < 0 and k == 3:
                    HERO_CELL = dict(id=cid, x0=xa, x1=xb, z0=zi0, z1=zi1, y=fy + 1, door=(fx, fy + 1, zi0 + 1))
                if tier == 1 and side > 0 and k == 3:
                    MECH["ally_cell"] = dict(id=cid, x=side * 12, y=fy + 1, z=zi0 + 2)
    # atrium: guard post at the south end, raised, with lectern + lamp
    cv.fill(-3, G + 1, z1 - 6, 3, G + 1, z1 - 3, "polished_blackstone_bricks")
    cv.fill(-3, G + 2, z1 - 6, 3, G + 2, z1 - 6, TRIM_W)
    cv.set(0, G + 2, z1 - 4, "lectern[facing=north]"); cv.set(2, G + 2, z1 - 4, "lantern")
    # big entrance (two keyed doors, block key) on the south face
    cv.fill(-1, G + 1, z1, 0, G + 3, z1, None)
    keyed_door(cv, "cellblock_entrance_L", -1, G + 1, z1, "south", "block", hinge="left")
    keyed_door(cv, "cellblock_entrance_R", 0, G + 1, z1, "south", "block", hinge="right")
    banner(cv, -3, G + 5, z1 + 1, "south", "black", [("rhombus", "red"), ("border", "gray")])
    banner(cv, 2, G + 5, z1 + 1, "south", "black", [("rhombus", "red"), ("border", "gray")])
    sign(cv, -1, G + 4, z1 + 1, "south", ["CELL BLOCK", "A / B", "", ""])
    for z in range(z0 + 4, z1 - 2, 6):    # hanging chains + lanterns down the atrium
        cv.fill(0, 72, z, 0, ROOF - 1, z, "chain"); cv.set(0, 71, z, "lantern[hanging=true]")
    # hero cell: hidden trapdoor in the corner -> decoy tunnel (dug, unfinished) that breaks into solitary
    h = HERO_CELL
    tx, tz = h["x0"] + 1, h["z0"]
    cv.set(tx, G, tz, "spruce_trapdoor[half=top,facing=east,open=false]")
    cv.set(h["x0"] + 2, G + 1, tz, "white_carpet")
    cv.fill(tx, 52, tz, tx, G - 1, tz, None)
    cv.fill(tx, 52, tz, tx, G - 1, tz, "ladder[facing=east]")
    cv.fill(tx - 1, 52, tz, tx - 1, G - 1, tz, "stone")
    # decoy tunnel at y 52..53 heading east to x=-8, scrappy (dirt/gravel walls, torches)
    cv.fill(tx + 1, 52, tz, -8, 53, tz, None)
    for x in range(tx + 1, -7, 4):
        cv.set(x, 53, tz + 1 if x % 8 else tz - 1, "wall_torch[facing=north]" if x % 8 else "wall_torch[facing=south]")
    cv.fill(tx + 1, 51, tz, -8, 51, tz, "dirt")
    scene("Hero cell " + h["id"], (h["x0"] + h["x1"]) // 2, h["y"], (h["z0"] + h["z1"]) // 2, "Opening scene. Trapdoor (corner) = decoy tunnel.")
    cam("hero_cell_through_bars", -6, 66, h["z0"] + 2, 90, 8, "Outside the hero cell looking in through the bars (guard POV).")
    cam("hero_cell_inside", h["x0"] + 1, 66.5, h["z1"], -150, 10, "Inside the hero cell, back corner, low: hero on the bed, door behind.")
    cam("atrium_high_wide", 0, 81, -10, 180, 28, "High wide down the atrium from the south: both tiers, patrols, skylight.")
    cam("catwalk_track", -6, 71, -50, 0, 0, "Tier-2 catwalk, tracking a guard bot walking south.")
    BOT_ROUTES["cellblock_patrol"] = [(0, 65, z1 - 8), (0, 65, z0 + 9), (-6, 71, z0 + 3), (-6, 71, z1 - 3), (6, 71, z1 - 3), (6, 71, z0 + 3), (0, 65, z0 + 9)]
    return n


# ---------------------------------------------------------------- solitary (under the cell block)
def solitary(cv: Canvas):
    z0, z1 = -50, -14
    cv.hollow(-9, 50, z0 - 1, 9, 57, z1 + 1, "deepslate_tiles", floor="polished_deepslate", ceil="deepslate_tiles")
    cv.fill(-2, 51, z0, 2, 55, z1, None)
    cells = 0
    for side in (-1, 1):
        for i, z in enumerate(range(z0, z1 - 2, 4)):
            xa, xb = sorted((side * 4, side * 7))
            cv.fill(xa, 51, z + 1, xb, 53, z + 3, None)
            cv.set(side * 3, 51, z + 2, "air")
            keyed_door(cv, f"solitary_{'W' if side < 0 else 'E'}{i + 1}", side * 3, 51, z + 2, "east" if side < 0 else "west", "block", floor="polished_deepslate")
            cv.set(side * 6, 52, z + 2, "soul_lantern[hanging=false]") if i % 2 == 0 else None
            cells += 1
    for z in range(z0 + 2, z1, 6):
        cv.set(0, 55, z, "soul_lantern[hanging=true]")
    # the decoy tunnel breaks in here (west side, at the hero cell's z)
    tz = HERO_CELL["z0"]
    cv.fill(-9, 52, tz, -8, 53, tz, None)
    cv.fill(-8, 51, tz, -7, 53, tz, None)
    # ladder up to the atrium guard post (south end)
    cv.fill(0, 51, z1 + 1, 0, G, z1 + 1, None)
    cv.fill(0, 51, z1 + 1, 0, G, z1 + 1, "ladder[facing=north]")
    cv.fill(-1, 51, z1 + 2, 1, G, z1 + 2, "deepslate_tiles")
    cv.set(0, G + 1, z1 + 1, "iron_trapdoor[half=bottom,facing=south]")
    cv.fill(0, G + 1, z1 + 1, 0, G + 1, z1 + 1, "iron_trapdoor[half=bottom,facing=south]")
    scene("Solitary block", 0, 51, -30, "Failed-escape payoff: the decoy tunnel ends in solitary (rule 3).")
    cam("solitary_corridor", 0, 52.5, -16, 180, 0, "Soul-lantern corridor, long lens down the cell doors.")
    return cells


# ---------------------------------------------------------------- cafeteria + secret piston passage
def cafeteria(cv: Canvas):
    x0, x1, z0, z1 = -56, -24, 4, 38
    cv.hollow(x0, G, z0, x1, 73, z1, WALL, floor="polished_andesite", ceil=TRIM)
    cv.sprinkle((x0, G, z0, x1, 73, z1), "minecraft:deepslate_bricks", "cracked_deepslate_bricks", 0.06, 31)
    cv.fill(x0 + 1, G, z0 + 1, x1 - 1, G, z1 - 1, "polished_andesite")
    cv.sprinkle((x0 + 1, G, z0 + 1, x1 - 1, G, z1 - 1), "minecraft:polished_andesite", "andesite", 0.2, 32)
    for z in range(z0 + 3, z1 - 2, 4):
        cv.set(x1, 68, z, "iron_bars"); cv.set(x0, 68, z, "iron_bars")
    # entrance arch from the yard (east face)
    cv.fill(x1, G + 1, 19, x1, G + 4, 22, None)
    # tables: 4 rows x 3 tables (spruce slabs on fence posts, stair benches)
    for row in range(4):
        z = z0 + 5 + row * 5
        for t in range(3):
            xa = x0 + 6 + t * 8
            cv.fill(xa, G + 1, z, xa + 5, G + 1, z, "spruce_fence")
            cv.fill(xa, G + 2, z, xa + 5, G + 2, z, "spruce_slab[type=bottom]")
            cv.fill(xa, G + 1, z - 1, xa + 5, G + 1, z - 1, "spruce_stairs[facing=south]")
            cv.fill(xa, G + 1, z + 1, xa + 5, G + 1, z + 1, "spruce_stairs[facing=north]")
    # serving counter + kitchen at the north... (z1 side = south) -> counter at z=z1-7
    cz = z1 - 7
    cv.fill(x0 + 1, G + 1, cz, x1 - 6, G + 1, cz, "smooth_stone")
    cv.fill(x0 + 1, G + 2, cz, x1 - 6, G + 2, cz, "smooth_stone_slab[type=bottom]")
    for x in range(x0 + 3, x1 - 6, 3):
        cv.set(x, G + 2, cz, "cauldron")
    for x in range(x0 + 6, x1 - 2, 2):
        cv.set(x, G + 1, z1 - 1, "smoker[facing=north,lit=false]" if x % 4 else "furnace[facing=north,lit=false]")
        cv.set(x, G + 2, z1 - 1, "polished_andesite")
    chest(cv, "kitchen_barrel", x0 + 4, G + 1, z1 - 1, "north", kind="barrel")
    for x in range(x0 + 4, x1 - 3, 6):
        cv.fill(x, 70, 12, x, 72, 12, "chain"); cv.set(x, 69, 12, "lantern[hanging=true]")
        cv.fill(x, 70, 26, x, 72, 26, "chain"); cv.set(x, 69, 26, "lantern[hanging=true]")
    # pantry in the SW corner (x0+1..x0+6, z1-5..z1-1), walled off from the kitchen with a normal door
    px0, px1, pz0, pz1 = x0 + 1, x0 + 6, z1 - 6, z1 - 1
    cv.fill(px1 + 1, G + 1, pz0, px1 + 1, 72, pz1, IN_WALL)
    cv.fill(px0, G + 1, pz0 - 1, px1, 72, pz0 - 1, IN_WALL)
    cv.door(px1 + 1, G + 1, pz0 + 2, "east", kind="spruce_door")
    for z in range(pz0, pz1 + 1):
        cv.set(px0 + 3, G + 1, z, "barrel[facing=up]"); cv.set(px0 + 3, G + 2, z, "barrel[facing=up]")
    cv.set(px0 + 1, G + 3, pz0 + 2, "lantern")
    # --- secret passage in the pantry's west wall (x=x0): sticky pistons pull one 2-high block column sideways.
    # wall line x=x0 at z: [gz block][gz+1 piston head][gz+2 sticky piston facing north][gz+3 power slot]
    gz = pz0 + 1
    cv.fill(x0 - 1, G + 1, pz0 - 1, x0 + 0, 72, pz1 + 1, WALL)   # thick section
    for y in (G + 1, G + 2):
        cv.set(x0, y, gz, "chiseled_stone_bricks")
        cv.set(x0, y, gz + 1, "piston_head[facing=north,type=sticky,short=false]")
        cv.set(x0, y, gz + 2, "sticky_piston[facing=north,extended=true]")
        cv.set(x0, y, gz + 3, "redstone_block")
        cv.set(x0 - 1, y, gz, "air")              # the passage continues west behind the moving block
    MECH["passage"] = dict(slots=[(x0, G + 1, gz + 3), (x0, G + 2, gz + 3)], fill=WALL, button=(px0, G + 2, pz1 - 1))
    cv.set(px0, G + 2, pz1 - 1, "polished_blackstone_button[face=wall,facing=east]")   # hidden button among the barrels
    # behind: shaft room x x0-5..x0-2 with a ladder down to the sewer at y=52
    sx = x0 - 3
    cv.hollow(x0 - 5, 51, gz - 2, x0 - 1, G + 3, gz + 2, "mossy_stone_bricks", floor="mossy_stone_bricks", ceil=WALL)
    cv.fill(x0 - 1, G + 1, gz, x0 - 1, G + 2, gz, None)
    cv.fill(sx, 52, gz, sx, G + 1, gz, None)
    cv.fill(sx, 52, gz + 1, sx, G + 1, gz + 1, "mossy_stone_bricks")
    cv.fill(sx, 52, gz, sx, G, gz, "ladder[facing=north]")
    cv.fill(x0 - 4, G, gz - 1, x0 - 2, G, gz + 1, "mossy_stone_bricks"); cv.set(sx, G, gz, "ladder[facing=north]")
    cv.set(x0 - 4, G + 2, gz - 1, "soul_lantern")
    MECH["shaft"] = (sx, 52, gz)
    scene("Cafeteria", -40, 65, 20, "Lunch scene, ally conversation, the cafeteria fight. Hidden button behind the pantry barrels.")
    scene("Secret passage (pantry)", x0, 65, gz, "Button -> sticky pistons pull the wall block -> ladder shaft to the sewer.")
    cam("cafeteria_wide", x1 - 2, 69, z0 + 2, 135, 22, "High corner wide over the tables.")
    cam("pantry_reveal", px0 + 4, 66, pz0 + 1, 120, 5, "Pantry: framed on the wall block as the pistons pull it away.")
    BOT_ROUTES["cafeteria_guard"] = [(x1 - 3, 65, 8), (x1 - 3, 65, 30), (x0 + 8, 65, 30), (x0 + 8, 65, 8)]


# ---------------------------------------------------------------- guard HQ, surveillance, armory, warden office, vault
def guard_hq(cv: Canvas):
    x0, x1, z0, z1 = 24, 56, 4, 38
    cv.hollow(x0, G, z0, x1, 79, z1, WALL, floor=FLOOR, ceil=TRIM)
    cv.sprinkle((x0, G, z0, x1, 79, z1), "minecraft:deepslate_bricks", "cracked_deepslate_bricks", 0.06, 41)
    cv.fill(x0 + 1, 71, z0 + 1, x1 - 1, 71, z1 - 1, "dark_oak_planks")     # upper floor (stand 72)
    # entrance (west face, block key)
    cv.fill(x0, G + 1, 20, x0, G + 3, 21, None)
    keyed_door(cv, "hq_entrance_L", x0, G + 1, 20, "west", "block", hinge="right")
    keyed_door(cv, "hq_entrance_R", x0, G + 1, 21, "west", "block", hinge="left")
    sign(cv, x0 - 1, G + 4, 19, "west", ["GUARD HQ", "AUTHORISED", "ONLY", ""])
    # ground floor partitions: guard room (x 25..40), surveillance (x 42..55, z 5..19), armory (x 42..55, z 22..37)
    cv.fill(41, G + 1, z0 + 1, 41, 70, z1 - 1, IN_WALL)
    cv.fill(42, G + 1, 20, x1 - 1, 70, 21, IN_WALL)
    keyed_door(cv, "surveillance_door", 41, G + 1, 12, "east", "block")
    keyed_door(cv, "armory_door", 41, G + 1, 29, "east", "armory")
    # guard room furniture
    for z in (8, 14, 26, 32):
        cv.fill(29, G + 1, z, 34, G + 1, z, "dark_oak_fence"); cv.fill(29, G + 2, z, 34, G + 2, z, "dark_oak_slab[type=bottom]")
    chest(cv, "guard_room_chest", 26, G + 1, 6, "south")
    for z in range(6, 37, 5):
        cv.set(40, G + 1, z, "barrel[facing=west]")
    cv.set(26, G + 2, 8, "lantern")
    # surveillance room: wall of 'monitors' (black glass + powered redstone lamps), desk
    for z in range(6, 19):
        for y in range(G + 2, G + 6):
            cv.set(x1 - 1, y, z, "black_stained_glass" if (z + y) % 3 else "sea_lantern")
    cv.fill(48, G + 1, 7, 48, G + 1, 17, "polished_blackstone_bricks"); cv.fill(48, G + 2, 7, 48, G + 2, 17, "polished_blackstone_slab[type=bottom]")
    chest(cv, "surveillance_desk", 48, G + 2, 12, "east", kind="barrel")
    cv.set(46, G + 1, 12, "dark_oak_stairs[facing=east]")
    # armory: iron blocks, anvils, chains as racks, vault stair entrance in the SE corner
    for z in range(23, 36, 3):
        cv.set(x1 - 1, G + 1, z, "anvil[facing=north]"); cv.fill(x1 - 1, G + 2, z, x1 - 1, G + 4, z, "chain")
    cv.fill(43, G + 1, 23, 43, G + 1, 35, "iron_block")
    chest(cv, "armory_chest", 44, G + 1, 24, "east")
    # stairs down to the vault: from (50, 64, 34) going north (-z) to y 45
    # spiral-free straight stair: x 50..52, z 35 -> 16 descending
    for i in range(20):
        z = 35 - i; y = G - i
        if y < 45:
            break
        cv.fill(50, y, z, 52, y + 4, z, None)
        cv.fill(50, y, z, 52, y, z, "polished_deepslate_stairs[facing=north]") if i else None
        cv.fill(50, y - 1, z, 52, y - 1, z, "polished_deepslate")
        cv.fill(49, y - 1, z, 49, min(y + 4, G - 1), z, "deepslate_tiles"); cv.fill(53, y - 1, z, 53, min(y + 4, G - 1), z, "deepslate_tiles")
    cv.fill(49, G + 1, 16, 49, G + 1, 35, TRIM_W); cv.fill(53, G + 1, 16, 53, G + 1, 35, TRIM_W); cv.fill(50, G + 1, 16, 52, G + 1, 16, TRIM_W)
    # upper floor: warden office
    for i in range(7):  # stairs up along the west wall, z 37 -> 30
        cv.fill(25, G + 1 + i, 37 - i, 27, G + 1 + i, 37 - i, "dark_oak_stairs[facing=north]")
        cv.fill(25, G + 1, 37 - i, 27, G + i, 37 - i, "dark_oak_planks")
    cv.fill(25, 71, 32, 27, 71, 37, None)
    cv.fill(25, 71, 29, 27, 71, 29, "dark_oak_planks")
    cv.fill(28, 72, 26, 28, 78, 37, IN_WALL)                  # office separated from the landing
    keyed_door(cv, "warden_office_door", 28, 72, 28, "east", "block", floor="dark_oak_planks")
    cv.fill(29, 72, z0 + 1, x1 - 1, 72, z1 - 1, None)
    cv.fill(31, 72, 8, 53, 72, 34, "red_carpet")
    cv.fill(29, 72, 8, 30, 72, 34, "black_carpet")
    for z in range(6, 37):                                     # big window over the yard (west wall upper half)
        if z % 4:
            cv.fill(x0, 74, z, x0, 77, z, "black_stained_glass_pane")
    cv.fill(x1 - 1, 72, 6, x1 - 1, 77, 36, "bookshelf")
    for z in range(8, 35, 6):
        cv.fill(x1 - 1, 72, z, x1 - 1, 77, z, "dark_oak_log[axis=y]")
    cv.fill(46, 72, 16, 46, 72, 24, "dark_oak_planks"); cv.fill(46, 73, 16, 46, 73, 24, "dark_oak_slab[type=bottom]")
    cv.set(48, 72, 20, "dark_oak_stairs[facing=west]")
    chest(cv, "warden_chest", 46, 73, 20, "west", kind="barrel")
    cv.fill(46, 72, 14, 46, 72, 14, "gold_block"); cv.fill(46, 72, 26, 46, 72, 26, "gold_block")
    cv.set(46, 73, 14, "lantern"); cv.set(46, 73, 26, "lantern")
    banner(cv, 52, 76, z0 + 1, "south", "black", [("rhombus", "red"), ("skull", "white"), ("border", "yellow")])
    banner(cv, 52, 76, z1 - 1, "north", "black", [("rhombus", "red"), ("skull", "white"), ("border", "yellow")])
    for x in range(32, 55, 5):
        cv.fill(x, 78, 20, x, 78, 20, "chain"); cv.set(x, 77, 20, "lantern[hanging=true]")
    scene("Surveillance room", 48, 65, 12, "Monitor wall: the warden 'sees everything' (rule 5). Armory key in the desk barrel.")
    scene("Warden office", 40, 72, 20, "Warden scenes, big window over the yard. Vault key in the desk barrel.")
    scene("Armory", 48, 65, 29, "Red armory key. Stairs in the corner go down to the vault.")
    cam("surveillance_monitors", 44, 66.5, 12, -90, 5, "Over the desk onto the monitor wall.")
    cam("warden_window_ots", 27, 73.5, 20, -90, 15, "Behind the warden at the window, yard below (power framing).")
    cam("warden_desk_low", 50, 72.6, 20, 90, -5, "Low hero-angle on the warden behind the desk.")
    BOT_ROUTES["hq_guard"] = [(30, 65, 20), (30, 65, 34), (38, 65, 34), (38, 65, 6), (30, 65, 6)]
    vault(cv)


def vault(cv: Canvas):
    # stair bottom at (50..52, 45, 16). Corridor x 50..52 from z 16 -> 2 with the trap floor, vault room west of it.
    cv.hollow(49, 43, -10, 53, 50, 17, "deepslate_tiles", floor="polished_deepslate", ceil="deepslate_tiles")
    cv.fill(50, 45, -9, 52, 49, 16, None)
    cv.fill(50, 44, -9, 52, 44, 16, "polished_deepslate")
    # trap: iron trapdoors over a 6-deep pit (water at the bottom: no damage) at z 4..10
    cv.fill(50, 37, 4, 52, 43, 10, None)
    cv.walls(49, 36, 3, 53, 43, 11, "deepslate_tiles")
    cv.fill(50, 36, 4, 52, 36, 10, "deepslate_tiles"); cv.fill(50, 37, 4, 52, 37, 10, "water")
    traps = []
    for x in range(50, 53):
        for z in range(4, 11):
            cv.set(x, 44, z, "iron_trapdoor[facing=north,half=top,open=false]"); traps.append((x, 44, z))
    MECH["trap"] = dict(doors=traps, zone=(50, 45, 4, 52, 47, 10))
    for z in range(-8, 16, 4):
        cv.set(51, 49, z, "soul_lantern[hanging=true]")
    # vault door: 5x5 iron blocks in the corridor's west wall at x=49, z -7..-3, y 45..49
    cv.hollow(30, 43, -12, 49, 52, 2, "obsidian", floor="polished_blackstone_bricks", ceil="obsidian")
    cv.fill(31, 44, -11, 48, 44, 1, "polished_blackstone_bricks")
    cv.fill(49, 45, -7, 49, 49, -3, "iron_block")
    MECH["vault_door"] = [(49, y, z) for z in range(-7, -2) for y in range(49, 44, -1)]
    MECH["vault_plate"] = (51, 45, -5)
    # vault interior: gold, chests, lamps, a central pedestal with the exit key chest
    for x in range(32, 48, 3):
        cv.fill(x, 45, -11, x, 47, -11, "gold_block"); cv.fill(x, 45, 1, x, 47, 1, "gold_block")
    cv.fill(38, 45, -6, 40, 45, -4, "polished_blackstone_bricks")
    chest(cv, "vault_pedestal", 39, 46, -5, "east")
    for z in (-9, -1):
        for x in (34, 44):
            cv.set(x, 45, z, "chest[facing=east]", {"id": "minecraft:chest", "Items": []})
    for x in range(33, 47, 4):
        for z in (-9, -1):
            cv.set(x, 51, z, "sea_lantern")
    cv.set(39, 51, -5, "glowstone")
    scene("Vault corridor + trap", 51, 45, 7, "Pressure-free trap: armed with /function prison:trap/arm; anyone without the vault key drops into the water pit.")
    scene("High-security vault", 39, 45, -5, "Vault key opens the 5x5 iron door column by column. Exit key + master key in the pedestal chest.")
    cam("vault_corridor_long", 51, 46.5, 15, 180, 4, "Down the corridor over the trap floor to the vault door (betrayal staging).")
    cam("vault_door_reveal", 36, 46.5, -5, -90, 0, "Inside the vault facing the door: the door opens column by column toward camera.")


# ---------------------------------------------------------------- sewer + outfall to the canyon (final escape)
def sewer(cv: Canvas):
    sx, sy, sz = MECH["shaft"]
    zc = 40  # sewer centre line
    # link from the shaft (z=gz) to the sewer
    cv.fill(sx - 1, 52, min(sz, zc), sx + 1, 55, max(sz, zc), None)
    cv.walls(sx - 2, 51, min(sz, zc) - 1, sx + 2, 56, max(sz, zc) + 1, "mossy_stone_bricks")
    cv.fill(sx - 1, 52, min(sz, zc), sx + 1, 55, max(sz, zc), None)
    cv.set(sx, 52, sz, "ladder[facing=north]")
    end = int(round(float(river_x(zc)))) - 8
    cv.fill(sx - 2, 50, zc - 3, end, 57, zc + 3, "stone_bricks")
    cv.sprinkle((sx - 2, 50, zc - 3, end, 57, zc + 3), "minecraft:stone_bricks", "mossy_stone_bricks", 0.35, 51)
    cv.sprinkle((sx - 2, 50, zc - 3, end, 57, zc + 3), "minecraft:stone_bricks", "cracked_stone_bricks", 0.12, 52)
    cv.fill(sx - 1, 52, zc - 2, end + 8, 55, zc + 2, None)
    cv.fill(sx - 1, 51, zc, end + 8, 51, zc, "water")        # water channel in the floor
    cv.fill(sx - 1, 51, zc - 2, end + 8, 51, zc - 1, "mossy_stone_bricks"); cv.fill(sx - 1, 51, zc + 1, end + 8, 51, zc + 2, "mossy_stone_bricks")
    cv.fill(sx - 1, 50, zc, end + 8, 50, zc, "stone_bricks")
    for x in range(sx + 4, end, 9):
        cv.set(x, 55, zc, "lantern[hanging=true]") if x % 2 else cv.set(x, 55, zc, "soul_lantern[hanging=true]")
        cv.set(x, 52, zc - 2, "cobweb") if x % 27 == 0 else None
    # grate under the outer east wall (x = 61): iron bars (exit key)
    gx = W0 - 3
    cv.fill(gx, 52, zc - 2, gx, 55, zc + 2, "iron_bars")
    MECH["grate"] = [(gx, y, z) for y in range(55, 51, -1) for z in range(zc - 2, zc + 3)]
    MECH["grate_plate"] = (gx - 2, 52, zc)
    # the outfall: tunnel opens onto the canyon wall, 4 blocks above the river
    cv.fill(end, 52, zc - 2, end + 8, 55, zc + 2, None)
    cv.fill(end, 51, zc - 2, end + 8, 51, zc + 2, "mossy_stone_bricks")
    for i in range(3):
        cv.fill(end + 5 + i, 51 - i, zc - 1, end + 5 + i, 51 - i, zc + 1, "mossy_cobblestone")
    scene("Sewer", (sx + end) // 2, 52, zc, "Real escape route (rule 6). Water channel, lanterns every 9 blocks.")
    scene("Sewer grate", gx, 52, zc, "Exit key raises the bars row by row. Flash-forward opening shot here (rule 2).")
    scene("Outfall / river jump", end + 6, 52, zc, "Tunnel mouth over the river canyon. Jump into the water = escape.")
    cam("grate_flashforward", gx - 6, 53, zc - 1, -90, -3, "Flash-forward: hero at the grate, guards' torches behind (open the film here).")
    cam("outfall_exterior", end + 18, 53, zc + 10, 130, 0, "From across the canyon: the hero bursts out of the tunnel mouth.")
    cam("river_aerial", end + 8, 96, zc + 30, 160, 55, "Aerial over the river looking back at the prison wall.")
    MECH["outfall"] = (end + 6, 52, zc)


# ---------------------------------------------------------------- cliffhanger overlook + Prison II teaser
def overlook(cv: Canvas, H):
    ox, oz = -128, -118
    h = int(H[ox + R, oz + R])
    cv.fill(ox - 4, h - 2, oz - 4, ox + 4, h, oz + 4, "stone_bricks")
    cv.fill(ox - 4, h + 1, oz - 4, ox + 4, h + 12, oz + 4, None)
    cv.fill(ox - 1, h + 1, oz - 1, ox + 1, h + 1, oz + 1, "polished_blackstone_bricks")
    cv.set(ox, h + 2, oz, "polished_blackstone_stairs[facing=south]")
    cv.set(ox - 1, h + 2, oz, "polished_blackstone_wall"); cv.set(ox + 1, h + 2, oz, "polished_blackstone_wall")
    cv.set(ox + 2, h + 1, oz + 2, "campfire[lit=true]")
    scene("Overlook (cliffhanger)", ox, h + 1, oz, "The warden's stone seat above the valley. Final shot: he watches the escape and smiles.")
    cam("overlook_ots", ox - 2, h + 3, oz - 3, -40, 18, "Behind the warden's seat looking down on the prison (final shot).")
    # Prison II: a half-built obsidian frame far to the north-east with scaffolding (new threat, rule 10)
    px, pz = 150, -150
    ph = int(H[px + R, pz + R])
    cv.fill(px - 16, ph - 4, pz - 16, px + 16, ph, pz + 16, "stone")
    for (x, z) in ((px - 15, pz - 15), (px + 15, pz - 15), (px - 15, pz + 15), (px + 15, pz + 15)):
        cv.fill(x - 1, ph + 1, z - 1, x + 1, ph + 44, z + 1, "obsidian")
    for y in (ph + 14, ph + 28):
        for (x0, z0, x1, z1) in ((px - 15, pz - 15, px + 15, pz - 15), (px - 15, pz + 15, px + 15, pz + 15), (px - 15, pz - 15, px - 15, pz + 15), (px + 15, pz - 15, px + 15, pz + 15)):
            cv.fill(x0, y, z0, x1, y, z1, "crying_obsidian")
    cv.fill(px - 15, ph + 1, pz - 15, px + 15, ph + 13, pz - 15, "obsidian")
    for i in range(-12, 13, 6):
        cv.fill(px + i, ph + 1, pz + 16, px + i, ph + 30, pz + 16, "scaffolding[bottom=false,distance=0,waterlogged=false]")
    scene("Prison II (teaser)", px, ph + 1, pz, "Half-built obsidian megaprison seen from the overlook: the next episode's threat.")
    cam("prison2_reveal", ox + 2, h + 3, oz + 1, -135, 3, "From the overlook, rack over to Prison II on the horizon.")


# ---------------------------------------------------------------- datapack
def key_item(key):
    K = {
        "cell": ("light_gray_banner", "Cell Key", "gray", [("stripe_center", "black"), ("stripe_middle", "black"), ("border", "black")], "Opens cell doors"),
        "block": ("blue_banner", "Block Key", "aqua", [("cross", "white"), ("border", "black")], "Cell block, solitary, HQ and office doors"),
        "armory": ("red_banner", "Armory Key", "red", [("flower", "black"), ("border", "black")], "Opens the armory"),
        "vault": ("yellow_banner", "Vault Key", "gold", [("rhombus", "black"), ("circle", "yellow"), ("border", "black")], "Opens the high-security vault"),
        "exit": ("black_banner", "Exit Key", "dark_red", [("skull", "white"), ("border", "red")], "Sewer grate and main gate"),
        "master": ("purple_banner", "Warden's Master Key", "light_purple", [("gradient", "black"), ("rhombus", "yellow"), ("border", "black")], "Opens everything"),
    }
    item, name, color, pats, lore = K[key]
    p = ",".join(f'{{pattern:"minecraft:{a}",color:"{b}"}}' for a, b in pats)
    return (f'minecraft:{item}[minecraft:custom_name={{text:"{name}",color:"{color}",italic:false}},'
            f'minecraft:custom_data={{pkey:"{key}"}},minecraft:banner_patterns=[{p}],'
            f'minecraft:lore=[{{text:"{lore}",color:"gray",italic:false}}],minecraft:max_stack_size=1]')


KEYS = ["cell", "block", "armory", "vault", "exit", "master"]


def write_datapack(root: pathlib.Path, dim: str):
    dp = root / "ironhold_prison"
    if dp.exists():
        shutil.rmtree(dp)
    fn = dp / "data" / "prison" / "function"
    (dp / "data" / "minecraft" / "tags" / "function").mkdir(parents=True)
    fn.mkdir(parents=True)
    (dp / "pack.mcmeta").write_text(json.dumps({"pack": {"description": "Ironhold prison: banner keys, redstone doors, vault, trap, alarm, cameras", "min_format": [94, 0], "max_format": [94, 1], "pack_format": 94}}, indent=1))
    (dp / "data" / "minecraft" / "tags" / "function" / "load.json").write_text('{"values":["prison:load"]}')
    (dp / "data" / "minecraft" / "tags" / "function" / "tick.json").write_text('{"values":["prison:tick"]}')
    W = lambda name, lines: ((fn / name).parent.mkdir(parents=True, exist_ok=True), (fn / name).write_text("\n".join(lines) + "\n", encoding="utf8"))
    W("load.mcfunction", [
        "scoreboard objectives add pk dummy",
        "scoreboard players add #t pk 0", "scoreboard players add #passage pk 0", "scoreboard players add #vault pk 0",
        "scoreboard players add #grate pk 0", "scoreboard players add #gate pk 0", "scoreboard players add #trap pk 0",
        "scoreboard players add #trapt pk 0", "scoreboard players add #alarm pk 0", "scoreboard players add #hold pk 0",
        'tellraw @a[tag=prison_dev] {"text":"[prison] datapack loaded","color":"gray"}',
    ])
    # tick: tag key holders every tick, doors every 2 ticks, timers
    tick = ["scoreboard players add #t pk 1"]
    for k in KEYS:
        tick.append(f"tag @e[tag=pk_{k}] remove pk_{k}")
    for k in KEYS:
        tags = KEYS if k == "master" else [k]
        for t in tags:
            tick.append(f'execute as @e[type=!item,type=!experience_orb] if items entity @s weapon.mainhand *[minecraft:custom_data~{{pkey:"{k}"}}] run tag @s add pk_{t}')
    tick.append(f"execute in {dim} run function prison:world")
    W("tick.mcfunction", tick)
    world = ["execute store result score #m2 pk run scoreboard players get #t pk", "scoreboard players operation #m2 pk %= #two pk",
             "execute if score #m2 pk matches 0 run function prison:doors"]
    # passage
    bx, by, bz = MECH["passage"]["button"]
    world += [f"execute if score #passage pk matches 0 if block {bx} {by} {bz} minecraft:polished_blackstone_button[powered=true] run function prison:passage/open",
              "execute if score #passage pk matches 1.. run scoreboard players remove #passage pk 1",
              "execute if score #passage pk matches 1 run function prison:passage/close"]
    # vault door
    vx, vy, vz = MECH["vault_plate"]
    world += [f"execute if score #vault pk matches 0 positioned {vx} {vy} {vz} if entity @e[tag=pk_vault,distance=..3] run function prison:vault/open",
              "execute if score #vault pk matches 1..40 run function prison:vault/step"]
    gxp, gyp, gzp = MECH["grate_plate"]
    world += [f"execute if score #grate pk matches 0 positioned {gxp} {gyp} {gzp} if entity @e[tag=pk_exit,distance=..3] run function prison:grate/open",
              "execute if score #grate pk matches 1..40 run function prison:grate/step"]
    world += ["execute positioned 0 65 61 if score #gate pk matches 0 if entity @e[tag=pk_exit,distance=..4] run function prison:gate/open",
              "execute if score #gate pk matches 1..60 run function prison:gate/step"]
    zx0, zy0, zz0, zx1, zy1, zz1 = MECH["trap"]["zone"]
    world += [f"execute if score #trap pk matches 1 if score #trapt pk matches 0 if entity @e[type=!item,tag=!pk_vault,x={zx0},y={zy0},z={zz0},dx={zx1 - zx0},dy={zy1 - zy0},dz={zz1 - zz0}] run function prison:trap/spring",
              "execute if score #trapt pk matches 1.. run scoreboard players remove #trapt pk 1",
              "execute if score #trapt pk matches 1 run function prison:trap/reset",
              "execute if score #alarm pk matches 1 run function prison:alarm/pulse"]
    W("world.mcfunction", world)
    load_extra = ["scoreboard players set #two pk 2", "scoreboard players set #twenty pk 20"]
    W("load.mcfunction", (fn / "load.mcfunction").read_text().splitlines() + load_extra)
    # doors
    dl = []
    for d in DOORS:
        x, y, z = d["x"], d["y"], d["z"]; sx_, sy_, sz_ = d["slot"]
        sel = f"@e[tag=pk_{d['key']},distance=..2.6]"
        dl.append(f"execute positioned {x + 0.5} {y} {z + 0.5} if entity {sel} unless block {sx_} {sy_} {sz_} minecraft:redstone_block run setblock {sx_} {sy_} {sz_} minecraft:redstone_block")
        dl.append(f"execute unless score #hold pk matches 1 positioned {x + 0.5} {y} {z + 0.5} unless entity {sel} if block {sx_} {sy_} {sz_} minecraft:redstone_block run setblock {sx_} {sy_} {sz_} minecraft:{d['floor']}")
    W("doors.mcfunction", dl)
    W("doors/open_all.mcfunction", ["scoreboard players set #hold pk 1"] + [f"setblock {d['slot'][0]} {d['slot'][1]} {d['slot'][2]} minecraft:redstone_block" for d in DOORS])
    W("doors/close_all.mcfunction", ["scoreboard players set #hold pk 0"] + [f"setblock {d['slot'][0]} {d['slot'][1]} {d['slot'][2]} minecraft:{d['floor']}" for d in DOORS])
    hero = next(d for d in DOORS if d["name"] == f"cell_{HERO_CELL['id']}")
    W("doors/hero_cell_open.mcfunction", [f"execute in {dim} run setblock {hero['slot'][0]} {hero['slot'][1]} {hero['slot'][2]} minecraft:redstone_block"])
    W("doors/hero_cell_close.mcfunction", [f"execute in {dim} run setblock {hero['slot'][0]} {hero['slot'][1]} {hero['slot'][2]} minecraft:{hero['floor']}"])
    # passage
    ps = MECH["passage"]["slots"]
    W("passage/open.mcfunction", ["scoreboard players set #passage pk 200"] + [f"execute in {dim} run setblock {x} {y} {z} minecraft:{MECH['passage']['fill']}" for x, y, z in ps]
      + [f"execute in {dim} positioned {ps[0][0]} {ps[0][1]} {ps[0][2]} run playsound minecraft:block.piston.contract block @a ~ ~ ~ 1 0.7"])
    W("passage/close.mcfunction", ["scoreboard players set #passage pk 0"] + [f"execute in {dim} run setblock {x} {y} {z} minecraft:redstone_block" for x, y, z in ps])
    # stepped reveals (vault door, grate, gate)
    def stepped(name, blocks, per, every, sound, restore, score):
        steps = [blocks[i:i + per] for i in range(0, len(blocks), per)]
        lines = [f"scoreboard players add {score} pk 1"]
        for i, grp in enumerate(steps):
            t = 1 + i * every + 1
            lines += [f"execute if score {score} pk matches {t} run setblock {x} {y} {z} minecraft:air" for x, y, z in grp]
            x, y, z = grp[0]
            lines.append(f"execute if score {score} pk matches {t} positioned {x} {y} {z} run playsound {sound} block @a ~ ~ ~ 1.2 0.6")
        last = 1 + len(steps) * every + 1
        lines.append(f"execute if score {score} pk matches {last}.. run scoreboard players set {score} pk 99")
        W(f"{name}/step.mcfunction", lines)
        W(f"{name}/open.mcfunction", [f"scoreboard players set {score} pk 1"])
        W(f"{name}/close.mcfunction", [f"scoreboard players set {score} pk 0"] + [f"execute in {dim} run setblock {x} {y} {z} minecraft:{restore}" for x, y, z in blocks])
        return last
    stepped("vault", MECH["vault_door"], 5, 7, "minecraft:block.piston.extend", "iron_block", "#vault")
    stepped("grate", MECH["grate"], 5, 8, "minecraft:block.chain.break", "iron_bars", "#grate")
    stepped("gate", MECH["gate"], 9, 6, "minecraft:block.chain.place", "iron_bars", "#gate")
    # trap + alarm
    tr = MECH["trap"]["doors"]
    W("trap/arm.mcfunction", ["scoreboard players set #trap pk 1"])
    W("trap/disarm.mcfunction", ["scoreboard players set #trap pk 0"])
    W("trap/spring.mcfunction", ["scoreboard players set #trapt pk 80", "scoreboard players set #alarm pk 1"] +
      [f"setblock {x} {y} {z} minecraft:iron_trapdoor[facing=north,half=top,open=true]" for x, y, z in tr] +
      [f"playsound minecraft:block.iron_trapdoor.open block @a {tr[0][0]} {tr[0][1]} {tr[0][2]} 2 0.6"])
    W("trap/reset.mcfunction", [f"setblock {x} {y} {z} minecraft:iron_trapdoor[facing=north,half=top,open=false]" for x, y, z in tr])
    slots = MECH["alarm_slots"]
    pulse = ["execute store result score #a pk run scoreboard players get #t pk", "scoreboard players operation #a pk %= #twenty pk"]
    pulse += [f"execute if score #a pk matches 0 run setblock {x} {y} {z} minecraft:redstone_block" for x, y, z in slots]
    pulse += [f"execute if score #a pk matches 10 run setblock {x} {y} {z} minecraft:polished_blackstone_bricks" for x, y, z in slots]
    pulse += ["execute if score #a pk matches 0 as @a at @s run playsound minecraft:block.bell.use block @s ~ ~ ~ 0.6 0.5"]
    W("alarm/pulse.mcfunction", pulse)
    W("alarm/on.mcfunction", ["scoreboard players set #alarm pk 1"])
    W("alarm/off.mcfunction", ["scoreboard players set #alarm pk 0"] + [f"execute in {dim} run setblock {x} {y} {z} minecraft:polished_blackstone_bricks" for x, y, z in slots])
    # keys
    for k in KEYS:
        W(f"keys/{k}.mcfunction", [f"give @s {key_item(k)} 1"])
        W(f"keys/hand_{k}.mcfunction", [f"item replace entity @s weapon.mainhand with {key_item(k)} 1"])
    W("keys/all.mcfunction", [f"function prison:keys/{k}" for k in KEYS])
    # setup: story items into containers (chest contents are not copied by schematic pastes)
    story = {"guard_room_chest": ["block", "cell"], "surveillance_desk": ["armory"], "warden_chest": ["vault"], "vault_pedestal": ["exit", "master"]}
    setup = []
    for cname, keys in story.items():
        x, y, z = CHESTS[cname]
        for i, k in enumerate(keys):
            setup.append(f"execute in {dim} run item replace block {x} {y} {z} container.{i * 2 + 4} with {key_item(k)} 1")
    kx, ky, kz = CHESTS["kitchen_barrel"]
    setup += [f"execute in {dim} run item replace block {kx} {ky} {kz} container.{i} with minecraft:bread 16" for i in range(3)]
    setup += [f"execute in {dim} run function prison:{f}" for f in ("doors/close_all", "passage/close", "vault/close", "grate/close", "gate/close", "trap/reset", "trap/disarm", "alarm/off")]
    setup += [
              'tellraw @s {"text":"[prison] reset: keys in place, all doors/vault/grate/gate closed, trap disarmed","color":"green"}']
    W("setup.mcfunction", setup)
    # cameras: spectator + exact pose
    for c in CAMS:
        W(f"cam/{c['name']}.mcfunction", ["gamemode spectator @s", f"execute in {dim} run tp @s {c['x']} {c['y']} {c['z']} {c['yaw']} {c['pitch']}",
                                          f'tellraw @s {{"text":"[cam] {c["name"]}: {c["note"]}","color":"gray"}}'])
    h = HERO_CELL
    W("rec/hero_start.mcfunction", [f"execute in {dim} run tp @s {(h['x0'] + h['x1']) / 2 + 0.5} {h['y']} {(h['z0'] + h['z1']) / 2 + 0.5} -90 0", "gamemode adventure @s", "clear @s"])
    W("rec/night.mcfunction", [f"execute in {dim} run time set 18000", "weather clear"])
    return dp


# ---------------------------------------------------------------- docs
def write_locations(path: pathlib.Path, stats):
    L = ["# Ironhold prison: locations, cameras, routes (generated by build_prison.py; do not edit by hand)", "",
         "Minecraft Java 1.21.11 (Paper). Yaw: 0 = south (+z), 90 = west, 180 = north, -90 = east. Pitch + = down.", "",
         "Run `/function prison:setup` once after loading (puts the banner keys in their containers, closes everything).", "",
         f"Stats: {stats}", "", "## Scripted scene locations", "", "| Scene | X Y Z | Use |", "|---|---|---|"]
    L += [f"| {s['name']} | {s['x']} {s['y']} {s['z']} | {s['note']} |" for s in SCENES]
    L += ["", "## Camera / recording positions (`/function prison:cam/<name>` puts you there in spectator)", "", "| Name | X Y Z | Yaw Pitch | Shot |", "|---|---|---|---|"]
    L += [f"| `{c['name']}` | {c['x']} {c['y']} {c['z']} | {c['yaw']} {c['pitch']} | {c['note']} |" for c in CAMS]
    L += ["", "## Keyed doors (walk up holding the banner key in your main hand; bots too)", "", "| Door | X Y Z | Key |", "|---|---|---|"]
    L += [f"| {d['name']} | {d['x']} {d['y']} {d['z']} | {d['key']} |" for d in DOORS]
    L += ["", "## Bot patrol routes (waypoints, walk in order and loop)", ""]
    for k, v in BOT_ROUTES.items():
        L.append(f"- **{k}**: " + " -> ".join(f"({x} {y} {z})" for x, y, z in v))
    L += ["", "## Story key chain", "",
          "Cell key (the ally gives it) -> Block key (guard room chest) -> Armory key (surveillance desk barrel) -> Vault key (warden's desk barrel) -> Exit key + Master key (vault pedestal chest) -> sewer grate -> river.", ""]
    path.write_text("\n".join(L), encoding="utf8")


# ---------------------------------------------------------------- main
def build():
    cv = Canvas(-R, -64, -R, 2 * R, 256, 2 * R)
    print("terrain"); H = terrain(cv)
    print("trees", trees(cv, H))
    print("outer wall"); outer_wall(cv)
    print("cell block", cell_block(cv), "cells")
    print("yard"); yard(cv)
    print("solitary", solitary(cv), "cells")
    print("cafeteria"); cafeteria(cv)
    print("guard HQ + vault"); guard_hq(cv)
    print("sewer"); sewer(cv)
    print("overlook + prison II"); overlook(cv, H)
    return cv, H


def biome_at(cx, sy, cz):
    d = math.hypot(cx * 16 + 8, cz * 16 + 8)
    if sy >= 8 and d > 150:
        return "minecraft:snowy_slopes"
    if d > 100:
        return "minecraft:old_growth_spruce_taiga"
    return "minecraft:taiga"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--world", help="output world folder (a NEW folder; refuses to overwrite one it did not make)")
    ap.add_argument("--template", default=None, help="a 1.21.11 level.dat to copy settings from")
    ap.add_argument("--dim", default="minecraft:overworld", help="dimension id the datapack targets")
    ap.add_argument("--schem", default=str(HERE / "out" / "ironhold_prison.schem"))
    ap.add_argument("--schem-only", action="store_true")
    ap.add_argument("--server-dim", default="minecraft:map_ironhold_prison", help="dimension id of the map world on the server")
    a = ap.parse_args()
    cv, H = build()
    out = HERE / "out"; out.mkdir(exist_ok=True)
    W_, H_, L_, P_ = write_schem(cv, a.schem, (-W0 - 6, 36, -W0 - 6, W0 + 6, 101, W0 + 13), metadata={"Author": "minecraft-smp/map/build_prison.py"})
    stats = f"{len(DOORS)} keyed doors, {len(CAMS)} cameras, {len(SCENES)} scene locations, schematic {W_}x{H_}x{L_} ({P_} block states)"
    print(stats)
    write_locations(HERE / "LOCATIONS.md", stats)
    write_datapack(out / "datapack-server", a.server_dim)
    if a.schem_only or not a.world:
        sys.exit(0)
    import nbtlib
    from nbtlib import Byte, Int, Long, String, Compound, List, IntArray, Float
    wd = pathlib.Path(a.world)
    marker = wd / ".built_by_build_prison"
    if wd.exists() and not marker.exists():
        sys.exit(f"refusing to touch existing world {wd} (not made by this script)")
    if wd.exists():
        shutil.rmtree(wd)
    (wd / "datapacks").mkdir(parents=True)
    marker.write_text("generated")
    print("writing chunks...")
    write_world(cv, wd / "region", biome_at=biome_at, log=lambda m: None)
    write_datapack(wd / "datapacks", a.dim)
    tpl = nbtlib.load(a.template)
    d = tpl["Data"]
    d["LevelName"] = String("Ironhold Prison - Recording Map")
    d.pop("Player", None)
    d["GameType"] = Int(1); d["allowCommands"] = Byte(1); d["DayTime"] = Long(18000); d["Time"] = Long(18000)
    d["raining"] = Byte(0); d["thundering"] = Byte(0); d["clearWeatherTime"] = Int(999999)
    d["spawn"] = Compound({"pos": IntArray([0, 65, 50]), "pitch": Float(0.0), "dimension": String("minecraft:overworld"), "yaw": Float(180.0)})
    d["DataPacks"] = Compound({"Enabled": List[String]([String("vanilla"), String("file/ironhold_prison")]), "Disabled": List[String]()})
    gr = d.get("game_rules")
    if gr is not None:
        for k in list(gr.keys()):
            if k.endswith("do_daylight_cycle") or k.endswith("advance_time"):
                gr[k] = Byte(0)
            if k.endswith("do_weather_cycle") or k.endswith("advance_weather"):
                gr[k] = Byte(0)
            if k.endswith("do_mob_spawning") or k.endswith("spawn_mobs"):
                gr[k] = Byte(0)
    ow = d["WorldGenSettings"]["dimensions"]["minecraft:overworld"]
    ow["generator"] = Compound({"type": String("minecraft:flat"), "settings": Compound({
        "layers": List[Compound]([Compound({"block": String("minecraft:air"), "height": Int(1)})]),
        "biome": String("minecraft:the_void"), "features": Byte(0), "lakes": Byte(0), "structure_overrides": List[String]()})})
    d["WorldGenSettings"]["bonus_chest"] = Byte(0)
    tpl.save(wd / "level.dat")
    print("world written:", wd)
