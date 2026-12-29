"""Real surroundings for places that are built from pieces (28 Dec 2026). Before, every built wall, gap or stair stood on a bare floor in front of a grey sky.
The floor stays flat at z 0 where people act (x -9 .. 10, y -4 .. 4). Everything here lies behind, so it never touches a person or a piece.
  scenery("snow" | "city" | "forest" | "canyon")      facade(x0, x1, y, H, col, kind, left)  = stones or panels on a big plain wall, 1 to 3 cm thick
Every surrounding has its own light in LIGHT (stick_looks): the world is dark and coloured, people and the goal are bright."""
import math, random
import numpy as np
from stick_places import *
import stick_places as PL
def _far(R_, n, y, h, cols, seed, step=8.2, x0=-46, ink=0, name="far"):
    g = Big()
    for i in range(n): a = R_.uniform(*h); g.rock((R_.uniform(9, 15), 8, a * 1.7), (x0 + i * step, y + (i % 3) * 9, a * .2 - 2), cols[i % len(cols)], seed=seed + i, nu=26, edgy=1.2, rough=.5)
    g.make(name, ink=ink)
def _hills(R_, amp=1.1, start=4.2):
    return lambda X, Y: np.clip((Y - start) / 7, 0, 1) ** 1.4 * (amp + .55 * noise(np.stack([X.ravel() * .35, Y.ravel() * .35, X.ravel() * 0], 1), 4).reshape(X.shape)) - .012
def _pine(g, R_, x, y, h, col, z=0.): g.rod((x, y, z - .2), (x, y, z + h * .3), h * .035, "#3b3346", "wood", nu=7); [g.rod((x, y, z + h * k * .24), (x, y, z + h * (k * .24 + .42)), h * (.25 - .055 * k), vary(col, .10), "plain", r2=.02, nu=9) for k in range(3)]
def snow(R_):
    g = Big(); g.land((-26, 28), (-9, 20), _hills(R_, 1.5), "#d3e0f6", "snow", (110, 70)); g.make("snowfield", ink=0); g = Big()
    for i in range(15): x = -13 + i * 1.95; h = R_.uniform(1.6, 3.6) + (1.6 if abs(x - 2) > 6 else 0); g.rock((R_.uniform(1.9, 3.0), 2, h * 1.5), (x, 6.6 + R_.uniform(-.3, 1.3), h * .3), vary(R_.choice(("#5d79a8", "#4f6897", "#6d8bba")), .08), seed=30 + i, nu=22, edgy=1.1, rough=.4)
    g.make("rocks", ink=.010); g = Big()
    for i in range(26): x = -19 + i * 1.6 + R_.uniform(-.5, .5); y = R_.uniform(8.5, 14); _pine(g, R_, x, y, R_.uniform(2.6, 5.4), "#33557a", .7)
    for x, y, h in ((-5.2, 5.4, 3.4), (-6.6, 6.1, 4.4), (8.2, 5.6, 3.8), (9.7, 6.4, 4.8)): _pine(g, R_, x, y, h, "#2c4a70", .1)
    g.make("pines", ink=.008); _far(R_, 13, 34, (9, 19), ("#5a6c9c", "#4b5c8b", "#6c7fae"), 200); g = Big()
    for i in range(14): x = R_.choice((R_.uniform(-7.5, -3.2), R_.uniform(6.6, 9.5))); g.ball(R_.uniform(.14, .34), (x, R_.uniform(2.6, 4.6), -.06), "#e6effd", "snow", (1.3, 1.1, .6))
    g.make("drift", ink=0); haze(9, "#8ea4d6", .28, (-30, 30), (-1, 8)); return (.16, .03)
def city(R_):
    g = Big(); g.on((44, 13.6, .3), 0, -1.8, -.3, "#3b3f66", "wet", r=.01, n=1); g.make("roof", ink=0); g = Big()
    for i in range(23): g.box((.018, 13, .006), (-20 + i * 1.8, -1.8, .001), "#2b2e52", "plain", .002, n=1)
    for i in range(7): g.box((42, .018, .006), (0, -7.5 + i * 1.8, .001), "#2b2e52", "plain", .002, n=1)
    g.make("joints", ink=0); g = Big(); g.on((44, .34, .72), 0, 5.05, 0, "#4a4f7e", "concrete", r=.03); g.on((44, .46, .10), 0, 5.05, .72, "#6a70a6", "concrete", r=.02)
    for x in (-7.6, 8.6): g.on((1.5, .9, .95), x, 4.1, 0, "#565c8a", "metal", r=.04); [g.box((1.3, .02, .05), (x, 3.64, .2 + .16 * k), "#33375c", "metal", .008, n=1) for k in range(5)]
    X = -10.4; [g.rod((X + a, 6.3 + b, 0), (X + a * .9, 6.3 + b * .9, 2.2), .07, "#3a3350", "metal") for a in (-.8, .8) for b in (-.7, .7)]; g.rod((X, 6.3, 2.1), (X, 6.3, 4.3), 1.15, "#5b4a62", "wood", nu=18); g.rod((X, 6.3, 4.3), (X, 6.3, 5.0), 1.25, "#403650", "metal", r2=.06, nu=18)
    g.make("edge", ink=.010); g = Big(); w = Big()
    for row, (y, n, st, h0, h1, col) in enumerate(((11, 11, 3.9, 1.5, 5.2, "#2d2c5c"), (18, 11, 5.4, 6, 11.5, "#292a5a"), (30, 12, 8, 11, 21, "#34356c"))):
        for i in range(n):
            x = (i - n / 2 + .5) * st + R_.uniform(-.6, .6); W = st * R_.uniform(.72, .95); H = R_.uniform(h0, h1); c = vary(col, .12); g.on((W, 3, H + 9), x, y, -9, c, "concrete", r=.03); R_.random() < .5 and g.on((W * .4, 1.4, .8), x, y, H, c, "concrete", r=.03); s = .42 + .22 * row
            for a in range(int(W / s / 1.6)):
                for b in range(int((H + 2) / s / 1.7)):
                    if R_.random() < .36: w.box((s * .62, .02, s * .8), (x - W / 2 + s * (1.1 + a * 1.6), y - 1.52, H - s * (1.2 + b * 1.7)), R_.choice(("#ffcf7a", "#ffb95e", "#ffe2a8", "#8fb4ff")), "glow", .004, n=1, a=1.25)
    g.make("houses", ink=0); w.make("windows", ink=0); PTS = [(-9 + i * 1.5, 4.9, 3.1 - .55 * math.sin((i % 6) / 6 * PI)) for i in range(14)]; g = Big(); g.rope(PTS, .012, "#1c1d38"); [g.ball(.065, (x, y, z - .09), "#ffc56a", "glow", a=5.) for x, y, z in PTS]; [g.rod((x, 4.95, .7), (x, 4.95, 3.15), .03, "#33375c", "metal") for x in (-9, 0, 9)]; g.make("bulbs", ink=0)
    glow((11, 44, 21), 2.6, "#f3ecd2", .95); glow((11, 45, 21), 6, "#b9b4ff", .28); haze(13, "#6d5fae", .42, (-34, 34), (-4, 7)); haze(26, "#7a5fae", .4, (-50, 50), (-6, 14)); return (.10, .02)
def forest(R_):
    g = Big(); g.land((-26, 28), (-9, 20), _hills(R_, 1.0), "#4a6b4a", "grass", (110, 70)); g.make("ground", ink=0); g = Big()
    for i in range(330):
        x = R_.uniform(-13, 14); y = R_.choice((R_.uniform(3.4, 7), R_.uniform(3.4, 7), R_.uniform(-3.2, -1.6))); h = R_.uniform(.12, .42) * (1 if y > 0 else .45); g.rod((x, y, 0), (x + R_.uniform(-.10, .10), y, h), .012, vary("#5f8a4e", .2), "leaf", r2=.002, nu=4)
    g.make("grass", ink=0); g = Big()
    for i in range(30):
        y = 5.0 + (i % 3) * 3.4 + R_.uniform(-.7, .7); x = -20 + i * 1.42 + R_.uniform(-.5, .5); r = R_.uniform(.20, .42); h = R_.uniform(8, 12); g.rod((x, y, -.2), (x + R_.uniform(-.5, .5), y, h), r, vary(("#4a3d4c", "#3b3650", "#2f3152")[i % 3], .1), "wood", r2=r * .6, nu=11); [g.rod((x, y, z), (x + s * R_.uniform(.9, 1.9), y - .1, z + R_.uniform(.5, 1.2)), r * .3, "#3b3650", "wood", r2=.02, nu=7) for z, s in ((h * .42, 1), (h * .55, -1))]
    g.make("trunks", ink=.010); g = Big()
    for i in range(44): y = 6 + R_.uniform(0, 8); x = R_.uniform(-19, 20); g.ball(R_.uniform(1.1, 2.1), (x, y, R_.uniform(6.6, 10)), vary(("#2f5a58", "#2a4f5a", "#3b6b58")[i % 3], .12), "leaf", (1.35, 1, .8), nu=14)
    for i in range(20): x = R_.choice((R_.uniform(-13, -4.6), R_.uniform(7, 14))); g.ball(R_.uniform(.35, .75), (x, R_.uniform(4.3, 6.2), .2), vary("#3f6f50", .14), "leaf", (1.3, 1, .85), nu=13)
    g.make("leaves", ink=.008); g = Big(); [g.ball(R_.uniform(.016, .032), (R_.uniform(-8, 9), R_.uniform(2.6, 6.5), R_.uniform(.4, 4.6)), "#ffe88a", "glow", a=7.) for _ in range(46)]; g.make("fireflies", ink=0)
    haze(8.4, "#6fb3a8", .36, (-26, 26), (-1, 7)); haze(15, "#7fc7c0", .42, (-34, 34), (-2, 11)); return (.22, .05)
def canyon(R_):
    g = Big(); g.land((-28, 30), (-9, 22), _hills(R_, 1.2), "#b9744e", "earth", (110, 70)); g.make("ground", ink=0); g = Big()
    for i in range(14): x = -15 + i * 2.35; h = R_.uniform(2.6, 5.4) + (2 if abs(x - 1) > 7 else 0); [g.rock((R_.uniform(2.3, 3.4) * (1 - .13 * k), 2.3, h * .5), (x + R_.uniform(-.15, .15), 8 + R_.uniform(-.4, .9), h * (.16 + .36 * k)), vary(("#a4553f", "#b8654a", "#8b4540")[k], .08), seed=60 + i * 3 + k, nu=20, edgy=.9, rough=.3) for k in range(3)]
    for i in range(18): x = R_.choice((R_.uniform(-9, -3.6), R_.uniform(6.8, 11))); s = R_.uniform(.25, .8); g.rock((s, s * .8, s * .7), (x, R_.uniform(3.2, 5.6), s * .2), vary("#9a5743", .12), seed=130 + i, nu=14)
    for x, y, h in ((-6.4, 5.2, 2.3), (8.8, 5.4, 2.8)): g.rod((x, y, 0), (x, y, h), .19, "#5e7a4a", "leaf", nu=12); [(g.rod((x, y, h * a), (x + s * .52, y, h * a), .11, "#5e7a4a", "leaf"), g.rod((x + s * .52, y, h * a - .02), (x + s * .52, y, h * a + .62), .11, "#5e7a4a", "leaf")) for a, s in ((.38, 1), (.52, -1))]
    g.make("rocks", ink=.010); _far(R_, 13, 36, (9, 20), ("#a0567a", "#84497a", "#c06a6a"), 320, name="mesas"); glow((-9, 60, 9), 9, "#ffd08a", .95); glow((-9, 62, 9), 24, "#ff9a5a", .4); haze(12, "#ff9a6a", .34, (-30, 30), (-3, 6)); return (.35, .06)
def scenery(kind): WIND[CUR[0]] = dict(snow=snow, city=city, forest=forest, canyon=canyon)[kind](random.Random(sum(map(ord, kind))))
def facade(x0, x1, y, H, col, kind="stone", left=True, deep=1.9):
    """blocks of stone in rows on the front of a big wall and on its left side: a flat grey surface tells nothing about size"""
    R_ = random.Random(int(H * 100)); g = Big(); z = 0.; row = 0
    while z < H - .16:
        h = min(R_.uniform(.36, .52), H - .13 - z); x = x0 - (row % 2) * .35
        while x < x1: w = R_.uniform(.55, 1.05); a, b = max(x0, x), min(x1, x + w); b - a > .1 and g.box((b - a - .035, .05, h - .035), ((a + b) / 2, y - R_.uniform(.0, .012), z + h / 2), vary(col, .13), kind, .014, n=1); x += w
        if left:
            q = y - (row % 2) * .3
            while q < y + deep: w = R_.uniform(.5, .9); a, b = max(y, q), min(y + deep, q + w); b - a > .1 and g.box((.05, b - a - .035, h - .035), (x0 - R_.uniform(.0, .012), (a + b) / 2, z + h / 2), vary(col, .13), kind, .014, n=1); q += w
        z += h; row += 1
    g.make("stones", ink=0)
