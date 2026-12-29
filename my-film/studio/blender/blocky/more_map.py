"""A small world seen from above with two sides and a border between them.  Part of more.py (needs its line in world.py too):
  import more
  from more_map import *
  worldmap("map")                                               left green, right desert, a river between them (for wide pictures and for a camera that flies over it)
  worldmap("map", split="y", kinds=("snow", "lava"), border="crack")     one side above the other: for tall pictures.  first kind = left or near, second = right or far
kinds: green desert snow lava candy night     border: river crack wall line      The map is 26 x 18 m (split y: 16 x 28), its top is at height 0, a house is 1.1 m high; people of the film would stand on it like giants.
Little people of its own: more.walkers("map", 10, MAPWALK["map"], size=(.42, .50), kids=0, speed=.6, gap=.40)
Camera: hold((0, -9, 25), (0, .4, 0), 38) wide, hold((0, -10, 34), (0, .6, 0), 38) for split y.  parts: glow (0..1) = the border shines"""
from places import *
import places, math, random
from people import shade
MAPWALK = {}
KIND = dict(green=("#6fb344", "#5fa23a", "#8a5c3a", "#e8d8b0"), desert=("#e8c27a", "#deb568", "#a8703c", "#c89a5a"), snow=("#eef4fa", "#dfe9f4", "#7a8aa8", "#b8c8dc"), lava=("#4a4048", "#3e363e", "#2a2228", "#7a6a68"), candy=("#ffb8d8", "#ffa8cc", "#b86a94", "#fff0f6"), night=("#4a4f8a", "#40457c", "#2a2c50", "#8a8fc8"))
def _house(g, x, y, k, wall, roof, a=0.):
    M = TR((x, y, 0)) @ RZ(a) @ Matrix.Scale(k, 4); g.box((1.5, 1.2, 1.0), (0, 0, 0), wall, "block", .03, rot=M @ TR((0, 0, .5))); g.box((.34, .05, .56), (0, 0, 0), shade(roof, .7), "wood", .02, rot=M @ TR((0, -.61, .28))); [g.box((.26, .05, .26), (0, 0, 0), "#ffe9a8", "glass", .01, a=.8, rot=M @ TR((q * .48, -.61, .60))) for q in (-1, 1)]; [g.box((1.75 - .02 * i, 1.5 - .36 * i, .17), (0, 0, 0), shade(roof, .92 + .1 * (i % 2)), "block", .03, rot=M @ TR((0, 0, 1.06 + .15 * i))) for i in range(4)]
def _thing(g, kind, x, y, R):
    k = R.uniform(.8, 1.15)
    if kind == "green": h = .55 * k; g.box((.14, .14, h), (x, y, h / 2), "#6d4a34", "wood", .02); [g.box((.75 * k * q, .75 * k * q, .5 * k * q), (x, y, h + z * k), shade("#4f8f34", f), "leaf", .06) for q, z, f in ((1, .2, 1.), (.62, .55, 1.15))]
    elif kind == "desert": c = "#4f9a5a"; g.box((.24, .24, 1.1 * k), (x, y, .55 * k), c, "leaf", .05); [g.box(s, p, c, "leaf", .04) for s, p in (((.36, .17, .17), (x + .24, y, .50 * k)), ((.17, .17, .40), (x + .36, y, .66 * k)), ((.30, .16, .16), (x - .22, y, .36 * k)), ((.16, .16, .30), (x - .32, y, .48 * k)))]
    elif kind == "snow": g.box((.14, .14, .3), (x, y, .15), "#5d4030", "wood", .02); [g.box((.8 * k * q, .8 * k * q, .3 * k), (x, y, (.36 + .28 * i) * k), "#f4f9ff" if i == 2 else "#4a8a78", "leaf", .05) for i, q in enumerate((1, .72, .42))]
    elif kind == "lava": [g.box((.5 * k * q, .45 * k * q, .7 * k * q), (x + d, y - d, .33 * k * q), "#2e282e", "stone", .06, R.uniform(0, 1)) for q, d in ((1, 0), (.6, .34))]; g.box((.16, .16, .05), (x, y, .70 * k), "#ff7a20", "lampg", .01, a=.8)
    elif kind == "candy": g.box((.09, .09, .8 * k), (x, y, .4 * k), "#ffffff", "plastic", .02); g.box((.62 * k, .20, .62 * k), (x, y, 1.0 * k), R.choice(("#ff5a8a", "#8f6fe0", "#4ab8ff")), "plastic", .10, R.uniform(-.5, .5)); g.box((.30 * k, .22, .30 * k), (x, y, 1.0 * k), "#ffffff", "plastic", .06)
    else: h = .7 * k; g.box((.16, .16, h), (x, y, h / 2), "#7a6a9a", "wood", .02); g.box((.85 * k, .85 * k, .34 * k), (x, y, h), R.choice(("#8f6fe0", "#5fc8d8", "#e07ac8")), "leaf", .09, a=.18)
def worldmap(name, split="x", kinds=("green", "desert"), border="river", seed=3):
    R = random.Random(seed); ax = split == "x"; L, W = (26., 18.) if ax else (28., 16.); half = L / 2; bw = dict(river=1.5, crack=1.1, wall=.7, line=.35)[border]; P = (lambda u, v: (u, v)) if ax else (lambda u, v: (v, u)); st = 1.; wind = lambda v: .75 * math.sin(v * .42 + 1.) + .35 * math.sin(v * .95) if border in ("river", "crack") else 0.
    with Room(name):
        g = Big(); V = np.arange(-W / 2 + st / 2, W / 2, st); MAPWALK[name] = []
        for sd, kind in ((-1, kinds[0]), (1, kinds[1])):
            c, c2, soil, way = KIND[kind]; X, S, C = [], [], []
            for v in V:
                e0 = wind(v) + sd * bw / 2; u = half
                while u > sd * e0 + .001: a = max(u - st, sd * e0); X.append((*P(sd * (u + a) / 2, v), -.3)); S.append((*(P(u - a - .015, st - .015)), .6)); C.append(lin(shade(c if (round(u) + round(v)) % 2 else c2, R.uniform(.97, 1.03)))); u -= st
            g.many(places.g_box((1, 1, 1), .02, 1), X, S, np.zeros(len(X)), C, "grass" if kind in ("green", "candy") else "sand" if kind in ("desert", "snow") else "stone")
            m = (half + 1.1 + bw / 2) / 2; mid = lambda v: sd * (m + .2)
            for v in np.arange(-W / 2 + .5, W / 2, .5): q = P(sd * (m + .2), v); g.box((*P(.95, .47), .03), (*q, .012), shade(way, R.uniform(.94, 1.04)), "stone", .008)   # a path along the side
            MAPWALK[name].append((*P(sd * (m + .2), -W / 2 + 1.4), *P(sd * (m + .2), W / 2 - 1.4)))
            roofs = dict(green="#c2543c", desert="#3f8a9a", snow="#5a7ac0", lava="#a83a2a", candy="#8f6fe0", night="#e0a040")[kind]; walls = dict(green="#f0d9a8", desert="#f2e2c0", snow="#c8a080", lava="#8a8088", candy="#fff6fa", night="#b8b0d8")[kind]; put = [];
            for i, v in enumerate(np.linspace(-W / 2 + 2.2, W / 2 - 2.6, 4)):
                for o in (-2.1, 2.1):
                    if (i + (o > 0)) % 2 == 0: u = m + .2 + o + R.uniform(-.15, .15); q = P(sd * u, v + R.uniform(-.4, .4)); _house(g, *q, 1.0, shade(walls, R.uniform(.92, 1.05)), roofs, R.uniform(-.12, .12)); put.append(q)
            for _ in range(400):
                if len(put) > 24: break
                u = R.uniform(bw / 2 + 1.3, half - .6); v = R.uniform(-W / 2 + .6, W / 2 - .6); q = P(sd * u, v)
                if abs(u - m - .2) < 1.05 or any(math.dist(q, z) < (1.75 if i < 4 else 1.05) for i, z in enumerate(put)): continue
                _thing(g, kind, *q, R); put.append(q)
            [g.box((*P(half - .05, W), t), (*P(sd * half / 2, 0), z), c_, "stone", .05) for t, z, c_ in ((.9, -1.0, soil), (.8, -1.8, shade(soil, .8)))] if border != "crack" else [g.box((*P(half - 1.3, W), t), (*P(sd * (half + 1.3) / 2, 0), z), c_, "stone", .05) for t, z, c_ in ((.9, -1.0, soil), (.8, -1.8, shade(soil, .8)))]
        gl = Big(); hot = dict(river="#4ab8f0", crack="#ff6a18", wall="#ffd84a", line="#ff4a4a")[border]
        for v in np.arange(-W / 2 + .25, W / 2, .5):
            q = P(wind(v), v)
            if border == "river": g.box((*P(bw + .5, .52), .1), (*q, -.24), "#3a9ad8" if round(v * 2) % 3 else "#58b4ea", "glass", .01, a=.25); round(v * 2) % 4 == 0 and g.box((*P(.5, .12), .02), (*P(wind(v) + R.uniform(-.4, .4), v), -.18), "#ffffff", "block", .005)
            if border == "crack": g.box((*P(bw + .5, .52), .1), (*q, -1.2), "#ff7a20", "lampg", .01, a=.7)
            if border == "wall": g.box((*P(.6, .485), .95), (*q, .40), shade("#a8a4b0", R.uniform(.92, 1.05)), "stone", .03); round(v * 2) % 2 and g.box((*P(.62, .485), .25), (*q, .98), "#8d8a98", "stone", .03)
            if border == "line": g.box((*P(.33, .49), .6), (*q, -.29), "#ffffff" if round(v * 2) % 2 else "#e2483c", "block", .01)
            gl.box((*P(.16, .5), .05), (*P(wind(v), v), dict(river=-.14, crack=-1.1, wall=1.13, line=.03)[border]), hot, "lampg", .01, a=1.6)
        if border == "river":   # two bridges
            for v in (-W * .22, W * .27): [g.box((*P(.30, 1.1), .08), (*P(wind(v) + (i - 4) * .31, v), .06 + .05 * math.cos((i - 4) * .35)), "#a8693c" if i % 2 else "#b97a48", "wood", .02) for i in range(9)]; [g.box((*P(2.9, .08), .30), (*P(wind(v), v + s * .55), .22), "#8a5438", "wood", .02) for s in (-1, 1)]
        ob = gl.make("border light"); ob.visible_shadow = False; part("glow", [ob], lambda k: (setattr(ob, "scale", (1, 1, 1) if k > .01 else (0, 0, 0)), setattr(ob, "location", (0, 0, .12 * k - .12)))); g.box((300, 300, .2), (0, 0, -40), "#7ab4e0", "cloud", .01); g.make("map")
        for i in range(9): a = i * .7 + .4; cloud((L if ax else W) * .62 * math.cos(a) * 1.15, (W if ax else L) * .62 * math.sin(a) * 1.1, -4.5 - (i % 3), 1.3 + .3 * (i % 2), .15)
