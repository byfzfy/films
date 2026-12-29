"""Sets, props and cast of "What If You Had No Shadow?".  Imported by blank.py after setup()."""
from storykit import *
import paint, storykit, toonrig
paint.apply(.42); tn, slab, obj = paint.paint, toonrig.slab, toonrig.obj
from flat2d import Flat
rnd = random.Random(11)
def G(h, k=1): return glow("g" + h + str(k), h, k)
def at(o, x, y, z): o.location = (x, y, z); return o
def kids(o): return o + [c for q in o for c in q.children]
WARM = ["#f0d9a4", "#e8c88c", "#f4e0b4", "#dcb87c", "#ecd09a"]
def cobbles(x0, x1, y0, y1, a="#d8c090", b=("#c9ae7c", "#e2cc9e", "#cdb588")):
    S((x1 - x0, y1 - y0, .2), ((x0 + x1) / 2, (y0 + y1) / 2, -.1), a, hull=0); y = y0
    while y < y1:
        h = rnd.uniform(.55, .85); x = x0 + rnd.uniform(-.6, 0)
        while x < x1: w = rnd.uniform(.7, 1.5); S((w - .035, h - .035, .02), (x + w / 2, y + h / 2, .0), rnd.choice(b), hull=.006); x += w
        y += h
def window(x, y, z, w=.5, h=.85, ax="y", lit=None):
    """an arched dark window with a sill on a wall that faces -y (ax y) or +-x"""
    m = G(lit, 1.0) if lit else G("#2c2352", 1); d = .05
    if ax == "y": S((w, d, h), (x, y, z), m, hull=.03); S((w + .16, .16, .07), (x, y - .05, z - h / 2 - .05), "#fff0cc", hull=.02); S((w + .1, .1, .07), (x, y - .03, z + h / 2 + .06), "#c99a5c", hull=.02)
    else: S((d, w, h), (x, y, z), m, hull=.03); S((.16, w + .16, .07), (x + .05 * ax, y, z - h / 2 - .05), "#fff0cc", hull=.02)
def house(x, y, w, h, c, dep=2.0, cols=2, rows=3, z0=1.9, roof="#b8583c"):
    S((w, dep, h), (x, y + dep / 2, h / 2), c); S((w + .24, dep + .2, .18), (x, y + dep / 2, h), "#fff0cc", hull=.02); S((w + .06, dep + .05, .12), (x, y + dep / 2, 1.35), "#c99a5c", hull=.015)
    for i in range(cols):
        for j in range(rows):
            z = z0 + .55 + j * 1.5
            if z < h - .5: window(x + (i - (cols - 1) / 2) * w / cols, y - .02, z)
    if roof == "dome": at(ball("dm", w * .3, tn("#5a86c8"), .03, scale=(1, 1, .8)), x, y + dep / 2, h + .05)
    elif roof: S((w * .7, .9, .5), (x, y + 1.0, h + .3), roof, hull=.03)

with Set("plaza"):
    cobbles(-5, 5, -5.5, 6.5)
    house(-2.0, 6.0, 2.3, 5.2, WARM[0], cols=2, rows=3, roof="dome"); house(2.75, 6.4, 2.2, 6.2, WARM[1], cols=2, rows=4); house(-4.4, 7.5, 2.4, 7.4, WARM[3], cols=2, rows=4); house(4.9, 7.9, 2.4, 8.2, WARM[2], cols=2, rows=5)
    # clock tower: the countdown of the film
    S((1.7, 1.7, 7.4), (.45, 7.4, 3.7), WARM[4]); S((2.0, 2.0, .22), (.45, 7.4, 4.75), "#fff0cc", hull=.02); S((2.0, 2.0, .22), (.45, 7.4, 7.3), "#fff0cc", hull=.02); o = cone("tw", 1.35, 1.7, tn("#5a86c8"), .03); at(o, .45, 7.4, 7.4)
    o = cyl(.74, .1, "#3a2a5a"); at(o, .45, 6.5, 5.95); o.rotation_mode = "XYZ"; o.rotation_euler = (PI / 2, 0, 0); o = cyl(.64, .1, G("#fff8e0", 1)); at(o, .45, 6.44, 5.95); o.rotation_mode = "XYZ"; o.rotation_euler = (PI / 2, 0, 0)
    for i in range(12): a = i * PI / 6; S((.05, .03, .12 if i % 3 else .2), (.45 + .52 * math.sin(a), 6.37, 5.95 + .52 * math.cos(a)), G("#3a2a5a", 1), hull=0, rot=(0, a, 0))
    # side walls run toward the camera: depth in a tall frame
    for sx in (-1, 1):
        S((2, 5.6, 6.4 if sx < 0 else 5.4), (sx * 3.75, 2.6, 3.2 if sx < 0 else 2.7), WARM[1 if sx < 0 else 2]); S((2.2, 5.7, .18), (sx * 3.75, 2.6, 6.4 if sx < 0 else 5.4), "#fff0cc", hull=.02); S((2.08, 5.64, .12), (sx * 3.75, 2.6, 1.35), "#c99a5c", hull=.015)
        for y in (.9, 2.6, 4.3):
            for z in (2.5, 4.1): window(sx * 2.74, y, z, .5, .85, -sx)
    # fruit stall
    S((1.5, .8, .1), (-1.55, 3.6, .8), "#b8763a"); [S((.08, .08, .8), (x, y, .4), "#8a5430", hull=.012) for x in (-2.2, -.9) for y in (3.3, 3.9)]; [rod((x, 3.95, .8), (x, 3.95, 2.2), .035, "#8a5430") for x in (-2.2, -.9)]
    for i in range(6): S((.27, 1.1, .05), (-2.22 + i * .27, 3.5, 2.12), ["#e2483c", "#fff4dc"][i % 2], hull=.012, rot=(.32, 0, 0))
    for i in range(14): at(ball("ap", .1, tn(["#e2382f", "#ff6a3c", "#8ac84a"][i % 3]), .012), -2.15 + (i % 7) * .2, 3.4 + (i // 7) * .22, .93)
    for x, y, h in ((1.9, 3.7, .9), (2.35, 3.2, .75)): o = cyl(.32, h, "#a8683c", r2=.28); at(o, x, y, h / 2); [at(cyl(.325, .05, "#5a4a5a", .008), x, y, z) for z in (h * .25, h * .75)]
    for i in range(9): x = -2.6 + i * .65; o = cone("fl", .13, .24, tn(["#e2483c", "#5a86c8", "#ffd34a"][i % 3]), .012); at(o, x, 4.9, 4.3 - .35 * math.sin(i / 8 * PI)); o.rotation_mode = "XYZ"; o.rotation_euler = (PI, 0, 0)
HANDS = [S((.045, .03, .3), (0, 0, 0), G("#3a2a5a", 1), hull=0), S((.034, .03, .5), (0, 0, 0), G("#e2382f", 1), hull=0)]
with Set("tier"):  # the higher you live, the bigger your shadow
    S((9, 1.2, 14), (0, 2.2, 7), WARM[0]); cobbles(-4, 4, -4, 1.6)
    for j, z in enumerate((2.75, 5.6)):
        S((3.6, 1.5, .16), (0, 1.0, z), "#c99a5c"); [rod((x, .34, z + .05), (x, .34, z + .72), .03, "#fff0cc", .012) for x in (-1.6, -1.2, -.8, -.4, 0, .4, .8, 1.2, 1.6)]; S((3.6, .09, .08), (0, .34, z + .74), "#fff0cc", hull=.015); [S((.18, 1.1, .3), (x, 1.05, z - .2), "#a8743c", hull=.015) for x in (-1.3, 1.3)]
    for z in (1.5, 4.3, 7.4): [window(x, 1.58, z, .55, 1.0) for x in (-2.35, 2.35)]
    S((9, .5, .3), (0, 1.55, 9.1), "#fff0cc", hull=.02)
with Set("gate"):  # cross section of the city gate, the fire on the left, the road out on the right
    cobbles(-6, 0, -3.2, 7, "#8a6a5a", ("#7a5a50", "#947260", "#826056")); S((7, 11, .2), (3.6, 1.8, -.1), "#4a5a58", hull=0); [S((rnd.uniform(.3, .8), .1, .02), (rnd.uniform(.6, 5), rnd.uniform(-2, 5), .0), "#5c6e66", hull=0) for _ in range(18)]
    S((.95, 5, 8), (0, 4.6, 4), "#8a7088"); S((.95, 4.4, 4.2), (0, .2, 5.1), "#947a90"); S((1.15, 9, .2), (0, 1.8, 3.0), "#a88ea0", hull=.02)
    for x, y, w, h in ((-2.1, 5.2, 1.8, 3.8), (-3.9, 4.2, 1.7, 5.2), (-1.0, 6.4, 1.2, 5.0)): S((w, 1.4, h), (x, y, h / 2), "#4a2a40"); [S((.34, .04, .55), (x + q, y - .72, z), G("#ffb03a", 1.2), hull=.03) for q in (-w / 4, w / 4) for z in (1.4, 2.6, 3.8) if z < h - .4]
    S((14, .1, 9), (-6.2, 8.2, 4.5), G("#c8482c", 1), hull=0); S((9, .1, 9), (4.4, 8.2, 4.5), G("#232a5c", 1), hull=0); [at(ball("hl", 1, G("#1a2048", 1), 0, scale=(2.6, .4, 1.1)), x, 7.6, .2) for x in (1.8, 5)]; at(ball("mn", .5, G("#fff2c8", 1.1), .0), 1.9, 7.9, 4.6)
BARS = [rod((0, y, 0), (0, y, 2.9), .038, "#7a7498", .014) for y in (-1.5, -1.05, -.6, -.15, .3, .75, 1.2, 1.65)] + [S((.07, 3.5, .08), (0, .1, z), "#7a7498", hull=.014) for z in (.75, 1.7)]
def flame(h):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=.3)
    for v in bm.verts: q = clamp((v.co.z + .3) / .6); v.co.x *= (1 - q) ** .7 * 1.5 + .02; v.co.y *= .4; v.co.z = v.co.z * 1.2 + q * q * .5; v.co.x += .09 * math.sin(q * 5)
    return obj("fr", bm, G(h, 1.3), 0)
FIRE = [at(flame(h), 0, 0, 0) for h in ("#ff7a2c", "#ffc24a", "#ff5a2c", "#ffb03a", "#ff7a2c", "#ffd86a", "#ff5a2c", "#ffb03a", "#ff7a2c", "#ffc24a")]
with Set("beach"):
    S((20, 9, .2), (0, .5, -.1), "#f8e2ac", hull=0); [S((rnd.uniform(.4, 1.1), .06, .015), (rnd.uniform(-3, 3), rnd.uniform(-3, 3.5), .0), "#e8cc8c", hull=0) for _ in range(22)]; S((30, 14, .1), (0, 12, -.02), "#2f9fd8", hull=0); [S((rnd.uniform(1, 3), .1, .02), (rnd.uniform(-5, 5), 5.6 + i * .8, .05), "#bff0ff", hull=0) for i in range(9)]; S((30, .5, .03), (0, 5.1, .03), "#ffffff", hull=0)
    S((40, .1, 16), (0, 19, 7), G("#58c0f0", 1), hull=0); [at(ball("hl", 1, tn("#3f8f6a"), .02, scale=(4, .8, 1.6)), x, 17, 0) for x in (-5.5, 6.5)]
    for i in range(4): at(ball("cl", .6, G("#ffffff", 1), 0, scale=(2.2, .4, .55)), (-4, -2.6, 3.6, 5)[i], 18, (7.5, 7.9, 8.6, 8.2)[i])
    rod((0, 1, 0), (0, 1, 4.6), .05, "#ffffff", .018); at(ball("kn", .1, tn("#ffd34a"), .014), 0, 1, 4.66); at(cyl(.3, .16, "#c9c4d4"), 0, 1, .08)
    for px, py, ln in ((-1.75, 3.4, .3), (1.95, 4.1, -.35)):
        q = [Vector((px + ln * t * t, py, 3.1 * t)) for t in (0, .25, .5, .75, 1)]; [rod(q[i], q[i + 1], .1 - .012 * i, "#a87848") for i in range(4)]
        for k in range(8): a = k * PI / 4 + .2; tip = q[-1] + Vector((math.cos(a) * 1.05, math.sin(a) * .8, -.42)); m = q[-1] + Vector((math.cos(a) * .55, math.sin(a) * .42, .16)); rod(q[-1], m, .075, "#3fa85a"); rod(m, tip, .055, "#3fa85a")
FLAG = [S((.17, .03, .72), (0, 0, 0), h, hull=.012) for h in ("#ff5a4a", "#ff5a4a", "#ffd34a", "#ffd34a", "#ff5a4a", "#ff5a4a")]
# ---- props
APPLE = kids([ball("apl", .105, tn("#e2382f"), .014), S((.02, .02, .09), (0, 0, .13), "#5a3a20", hull=.006), S((.09, .02, .035), (.05, 0, .16), "#6ac84a", hull=.006)])
LAMP = [cyl(.13, .05, "#5a4668", .012), cyl(.095, .22, G("#ffd070", 1.5), .016), cyl(.13, .05, "#5a4668", .012), cone("lh", .13, .13, tn("#5a4668"), .012)]; LAMPS = kids(LAMP)
SHARD = kids([slab("sd", (rnd.uniform(.08, .22), rnd.uniform(.08, .2), rnd.uniform(.06, .14)), tn(rnd.choice(WARM)), .01) for _ in range(22)])
def sheet(name, h):
    """a flat dark shape that lies on the ground (the shadow of a thing)"""
    bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=.5); return obj(name, bm, G(h, 1), 0)
POLESH = [sheet("ps", "#8a6a8a"), sheet("ps2", "#8a6a8a")]
PROPS = dict(hands=HANDS, bars=kids(BARS), fire=FIRE, flag=kids(FLAG), apple=APPLE, lamp=LAMPS, shard=SHARD, pole=POLESH)
# ---- people.  Y you, M Magnus, G Ivy, their young selves, two neighbours, and the living shadows
BODY = "#150c26"
CAST = dict(Y=Flat("Y", "#f4efe2", "#5a5470", "#f6c9a2", "#4a2c1a", "neat", shoe="#8a6248", trim="#d8cfc0", off=34, scarf="#ffb52e"), M=Flat("M", "#3c2a6a", "#241c3c", "#eab890", "#3a3040", "slick", shoe="#1c1626", trim="#ffd34a", off=50, cape="#8a2448"),
 G=Flat("G", "#e8503c", "#3a4a6a", "#f0bf98", "#5a321c", "tails", shoe="#4a3a30", trim="#ffe14a", off=61), Yk=Flat("Yk", "#f4efe2", "#5a5470", "#f6c9a2", "#4a2c1a", "neat", shoe="#8a6248", trim="#d8cfc0", off=12, scarf="#ffb52e"), Gk=Flat("Gk", "#e8503c", "#3a4a6a", "#f0bf98", "#5a321c", "tails", shoe="#4a3a30", trim="#ffe14a", off=22),
 K1=Flat("K1", "#6aa87a", "#5a4a3a", "#cf966c", "#1c1216", "messy", trim="#e8d8a0", off=5), K3=Flat("K3", "#5a86c8", "#3a3a5a", "#94613f", "#1c1216", "flat", off=17),
 SM=Flat("SM", "#000000", "#000000", "#000000", "#000000", "slick", off=9, cape="#000000", dark=(BODY, "#8a4ae0", "#ff4a5c")), SY=Flat("SY", "#000000", "#000000", "#000000", "#000000", "neat", off=77, scarf="#000000", dark=(BODY, "#5a9ae8", "#e8f6ff")))
SIZE = dict(Y=.92, M=1.12, G=.8, Yk=.62, Gk=.48, K1=.9, K3=.94, SM=1.12, SY=.62)
