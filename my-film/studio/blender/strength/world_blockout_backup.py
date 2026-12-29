"""Sets and props of "What If You Had Superhuman Strength but Your Bones Stayed Normal?".  Imported by film.py after setup().
Sets: street (golden hour, one small parked car) and lab (the big arm that shows how a lever works).  The first helpers come from ../shadow/world.py."""
from storykit import *
import paint, storykit, toonrig, lib as L
paint.apply(.42); tn, slab, obj = paint.paint, toonrig.slab, toonrig.obj
rnd = random.Random(11); WALLY = 5.9; TR = Matrix.Translation
def G(h, k=1): return glow("g" + h + str(k), h, k)
def at(o, x, y, z): o.location = (x, y, z); return o
def rx(o, a=PI / 2): o.rotation_mode = "XYZ"; o.rotation_euler = (a, 0, 0); return o
def kids(o): return o + [c for q in o for c in q.children]
WARM = ["#e9c98e", "#d9ab6c", "#f0dcb0", "#c98f5a", "#e2b67c"]; TRIM, WOOD, DARK = "#fff0cc", "#8a5430", "#4a3044"
WIN = glow("winlit", "#2c2352", 1)   # every window shares it, so night can switch the lights on
def wmat(m, h, k): e = next(n for n in m.node_tree.nodes if n.type == "EMISSION"); e.inputs[0].default_value = (*lin(h), 1); e.inputs[1].default_value = k
def cobbles(x0, x1, y0, y1, a="#b3976a", b=("#c6ab7a", "#d6c093", "#bda06e", "#cbb084", "#b79a70")):
    S((x1 - x0, y1 - y0, .2), ((x0 + x1) / 2, (y0 + y1) / 2, -.11), a, hull=0); y = y0; j = 0
    while y < y1:
        h = rnd.uniform(.42, .62); x = x0 + rnd.uniform(-.6, 0); j += 1
        while x < x1:
            w = rnd.uniform(.48, 1.0); q = S((w - .05, h - .05, .03), (x + w / 2, y + h / 2, rnd.uniform(-.012, .004)), rnd.choice(b), hull=.004); q.rotation_mode = "XYZ"; q.rotation_euler = (rnd.uniform(-.012, .012), rnd.uniform(-.012, .012), rnd.uniform(-.02, .02)); x += w
        y += h
def shutter(x, y, z, w, h, c): [S((w * .46, .05, h), (x + g * (w * .5 + w * .25), y - .02, z), c, hull=.016) for g in (-1, 1)]; [S((w * .34, .03, .03), (x + g * (w * .75), y - .06, z + q * h), DARK, hull=0) for g in (-1, 1) for q in (-.3, -.1, .1, .3)]
def window(x, y, z, w=.5, h=.85, arch=True, box=None, sh=None):
    """dark arched window that faces the camera: frame, bars, sill, sometimes shutters or a flower box"""
    S((w + .13, .07, h + .12), (x, y + .02, z), TRIM, hull=.02); S((w, .06, h), (x, y - .03, z), WIN, hull=0); S((.035, .05, h), (x, y - .06, z), "#a87a4a", hull=0); S((w, .05, .035), (x, y - .06, z + h * .12), "#a87a4a", hull=0); S((w + .26, .2, .08), (x, y - .06, z - h / 2 - .08), TRIM, hull=.02)
    if arch: rx(at(cyl(w / 2 + .07, .07, TRIM, .02), x, y + .02, z + h / 2)); rx(at(cyl(w / 2, .06, WIN, 0), x, y - .03, z + h / 2))
    if sh: shutter(x, y, z, w, h, sh)
    if box: S((w + .2, .2, .16), (x, y - .18, z - h / 2 + .02), WOOD, hull=.02); [at(ball("fl", rnd.uniform(.06, .1), tn(rnd.choice(["#e2483c", "#ffd34a", "#ff8fb0", "#5fa84a", "#4c9440"])), .01, sub=2), x + (i - 3) * (w + .1) / 7, y - .2 + rnd.uniform(-.05, .05), z - h / 2 + .13 + rnd.uniform(0, .05)) for i in range(7)]
def sidewin(sx, y, z, w=.5, h=.9, sh=None):
    x = sx * 2.74; S((.07, w + .14, h + .12), (x + sx * .02, y, z), TRIM, hull=.02); S((.06, w, h), (x - sx * .03, y, z), WIN, hull=0); S((.05, .035, h), (x - sx * .06, y, z), "#a87a4a", hull=0); S((.05, w, .035), (x - sx * .06, y, z + .1), "#a87a4a", hull=0); S((.2, w + .24, .08), (x - sx * .06, y, z - h / 2 - .08), TRIM, hull=.02)
    if sh: [S((.05, w * .46, h), (x - sx * .02, y + g * w * .75, z), sh, hull=.016) for g in (-1, 1)]
def ivy(x, y, z0, z1, n, face="y", sx=1):
    for _ in range(n): q = rnd.random(); z = mix(z1, z0, q ** 1.3); d = rnd.gauss(0, .10 + .22 * (1 - q)); r = rnd.uniform(.05, .11); at(ball("iv", r, tn(rnd.choice(["#4c8a42", "#3c7440", "#64a24c"])), .008, sub=1), x + (d if face == "y" else -sx * rnd.uniform(0, .06)), y + (d if face != "y" else -rnd.uniform(0, .06)), z)
def lantern(x, y, z, sx):
    """wall lantern on an iron arm; the glass is switched on by the film"""
    rod((x + sx * .30, y, z + .30), (x, y, z + .30), .022, "#3a2e3c", .01); rod((x + sx * .30, y, z + .05), (x + sx * .1, y, z + .29), .016, "#3a2e3c", .008); at(cone("lt", .13, .12, tn("#3a2e3c"), .01), x, y, z + .10); at(cyl(.09, .22, LGLASS, .012, r2=.10, seg=6), x, y, z - .01); at(cyl(.07, .05, "#3a2e3c", .01), x, y, z - .15); LPOS.append((x, y, z))
LGLASS = glow("lglass", "#5a4a58", 1); LPOS = []
# ------------------------------------------------------------------ street
def tree(x, y, h=2.6, k=1.):
    rod((x, y, 0), (x + .05, y, h * .62), .11 * k, "#7a4a30", .02)
    for dx, dy, dz, r, c in ((0, 0, 0, .78, "#5f9a4c"), (-.52, -.1, -.22, .52, "#4c8a42"), (.55, .05, -.18, .56, "#6aa852"), (.1, -.25, .42, .56, "#78b45a"), (-.22, -.35, .05, .46, "#6aa852")): at(ball("tr", r * k, tn(c), .02), x + dx * k, y + dy * k, h * .82 + dz * k)
def house(x, y, w, h, c, roof, door, sh, floors=2):
    S((w, 3, h), (x, y + 1.5, h / 2), c, hull=.03); S((w + .1, 3.1, .34), (x, y + 1.5, .17), "#a98d72", hull=.02); S((w + .24, 3.2, .16), (x, y + 1.5, h), TRIM, hull=.02)
    b = bmesh.new(); V = [b.verts.new(q) for q in ((-w / 2 - .22, -.25, 0), (w / 2 + .22, -.25, 0), (w / 2 + .22, 3.2, 0), (-w / 2 - .22, 3.2, 0), (-w / 2 + .5, 1.4, 1.25), (w / 2 - .5, 1.4, 1.25))]
    for f in ((0, 1, 5, 4), (1, 2, 5), (2, 3, 4, 5), (3, 0, 4), (3, 2, 1, 0)): b.faces.new([V[q] for q in f])
    bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); at(obj("roof", b, tn(roof), .03, False), x, y, h + .08); S((.34, .34, .9), (x + w * .28, y + 1.0, h + 1.0), "#b06a4a", hull=.02)
    d = x - w * .26; S((.86, .1, 1.75), (d, y - .02, 1.05), TRIM, hull=.02); S((.68, .08, 1.62), (d, y - .07, 1.0), door, hull=.015); S((.40, .04, .34), (d, y - .12, 1.48), WIN, hull=.012); at(ball("kn", .04, tn("#ffd34a"), .01), d + .24, y - .13, .98); S((1.1, .6, .16), (d, y - .3, .08), "#c4ae92", hull=.018); S((1.15, .5, .08), (d, y - .22, 2.08), roof, hull=.02)
    window(x + w * .20, y, 1.32, .82, .95, False, box=True, sh=sh)
    for q in ((-.26, .20) if floors > 1 else ()): window(x + w * q, y, 3.05, .70, .92, False, sh=sh)
with Set("street"):
    S((26, 7.0, .2), (0, -1.5, -.115), "#5a5566", hull=0)            # road
    for i in range(70): x, y = rnd.uniform(-7, 9), rnd.uniform(-4.4, 1.7); S((rnd.uniform(.10, .34), rnd.uniform(.05, .13), .012), (x, y, -.012), rnd.choice(["#646073", "#524d5e", "#6a6678"]), hull=0, rot=(0, 0, rnd.uniform(-.2, .2)))
    for i in range(-5, 7): S((1.0, .13, .012), (i * 1.9 + .3, -2.7, -.006), "#f2e3b4", hull=0)
    S((26, .24, .30), (0, 2.02, .03), "#cbb79c", hull=.014); S((26, 1.7, .26), (0, 2.98, .02), "#b9a58c", hull=0)
    for i in range(-10, 14): S((.02, 1.66, .01), (i * .95, 2.98, .152), "#8f7d6a", hull=0)
    S((26, 6, .24), (0, 6.6, .03), "#7fa85a", hull=0); [at(cone("gr", .05, rnd.uniform(.12, .24), tn(rnd.choice(["#6a9a4c", "#8ab864", "#5f8c46"])), .006), rnd.uniform(-7, 9), rnd.uniform(3.9, 4.7), .14) for _ in range(110)]
    house(-4.7, 5.3, 3.7, 4.0, "#d98a64", "#7a4058", "#3f6f8a", "#4a5a86"); house(-.4, 5.5, 3.8, 4.3, "#efcf8e", "#4f6f9a", "#b0453c", "#4f8290"); house(4.0, 5.3, 3.8, 3.9, "#8fb8a8", "#a34a3c", "#6a4a7a", "#efe2c0"); house(8.4, 5.4, 3.7, 4.2, "#d6a0a0", "#5a4a70", "#3f7a6a", "#5a4a70")
    for x0, x1 in ((-6.8, -5.95), (-4.9, -2.05), (-.80, 2.35), (3.65, 6.8)):  # picket fences with a gap in front of every door
        [rod((x0, 4.05, z), (x1, 4.05, z), .028, "#fff2d8", .01) for z in (.42, .72)]; n = int((x1 - x0) / .21); [(S((.11, .045, .72), (x0 + (i + .5) * (x1 - x0) / n, 4.01, .50), "#fff2d8", hull=.012)) for i in range(n)]
    tree(-2.55, 3.35, 3.0); tree(5.6, 3.3, 3.3, 1.1)
    rod((2.55, 2.35, .1), (2.55, 2.35, 3.5), .05, "#3a3448", .014); rod((2.55, 2.35, 3.48), (2.0, 2.2, 3.62), .035, "#3a3448", .012); at(cone("ls", .2, .18, tn("#3a3448"), .014), 1.95, 2.18, 3.52); at(ball("lb", .11, LGLASS, .012), 1.95, 2.18, 3.50)
    rod((-1.25, 2.4, .1), (-1.25, 2.4, .95), .035, "#7a5a44", .012); S((.26, .42, .24), (-1.25, 2.36, 1.06), "#4a78bc", hull=.018); S((.03, .03, .2), (-1.09, 2.28, 1.24), "#e2483c", hull=.01)   # letter box
    at(cyl(.13, .52, "#e2483c", .02), 4.3, 2.35, .38); at(ball("hy", .13, tn("#e2483c"), .02, sub=2), 4.3, 2.35, .66); [rx(at(cyl(.055, .36, "#ffd34a", .014), 4.3, 2.35, .48), a) for a in (PI / 2,)]
    for x, c in ((-3.55, "#4c8a5a"), (-3.05, "#4a78bc")): S((.40, .42, .72), (x, 2.75, .50), c, hull=.02); S((.46, .48, .08), (x, 2.74, .90), c, hull=.018)
    [at(ball("hd", rnd.uniform(.24, .34), tn(rnd.choice(["#4c8a42", "#5f9a4c", "#437c40"])), .018, sub=2), 6.2 + i * .33, 3.9, .38) for i in range(8)]
merge_later = ("street",)

# ------------------------------------------------------------------ the car.  Origin: where the back wheel touches the road; the front points to -x
def extr(pts, y0, y1, h, hull=.03):
    """a side view (x, z) pushed through the width"""
    b = bmesh.new(); A = [b.verts.new((x, y0, z)) for x, z in pts]; B = [b.verts.new((x, y1, z)) for x, z in pts]; n = len(pts); b.faces.new(A); b.faces.new(B[::-1]); [b.faces.new((A[i], A[(i + 1) % n], B[(i + 1) % n], B[i])) for i in range(n)]
    bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); bmesh.ops.triangulate(b, faces=[f for f in b.faces if len(f.verts) > 4]); return obj("ex", b, h if not isinstance(h, str) else tn(h), hull, False)
def rnd_poly(P, r=.12, k=5):
    """round the corners of a side view"""
    o = []; n = len(P)
    for i in range(n):
        a, p, c = Vector(P[i - 1]), Vector(P[i]), Vector(P[(i + 1) % n]); q = min(r, (a - p).length * .45, (c - p).length * .45); u, v = p + (a - p).normalized() * q, p + (c - p).normalized() * q; o += [tuple((1 - t) ** 2 * u + 2 * t * (1 - t) * p + t * t * v) for t in [j / k for j in range(k + 1)]]
    return o
RED, GLS = "#e0503c", glow("glass", "#3f5f86", 1); HLT = glow("headl", "#fff2b8", 1.25); BUMP = dict(under=(-2.12, .26, .27), hood=(-2.33, .24, .74), bump=(-2.36, .24, .45)); WH = [(0, .30), (-1.72, .30)]
with Set("car"):
    W2 = .66; body = [(-2.28, .30), (-2.32, .72), (-2.10, .90), (-1.52, .98), (.38, 1.0), (.52, .86), (.52, .32)]; extr(rnd_poly(body, .14), -W2, W2, RED)
    extr(rnd_poly([(-1.62, .92), (-1.10, 1.50), (.12, 1.52), (.44, .94)], .16), -W2 + .07, W2 - .07, RED); extr(rnd_poly([(-1.06, 1.50), (-.98, 1.57), (.02, 1.58), (.12, 1.50)], .05), -W2 + .12, W2 - .12, "#fff0dc", .02)
    for sy in (-1, 1):
        y = sy * (W2 - .06); [extr(rnd_poly(q, .07), min(y, y + sy * .015), max(y, y + sy * .015), GLS, .018) for q in ([(-1.40, 1.00), (-1.02, 1.42), (-.62, 1.43), (-.62, 1.00)], [(-.52, 1.00), (-.52, 1.43), (.04, 1.43), (.28, 1.00)])]
        yy = sy * (W2 + .012); [rod((x, yy, .36), (x, yy, .94), .009, toonrig.INKM, 0) for x in (-1.28, -.57, .30)]; S((.17, .035, .045), (-.76, yy, .84), "#fff0dc", hull=.01); S((1.05, .03, .07), (-.80, yy, .52), "#b83a34", hull=0)
        [rx(at(cyl(.40, .05, "#2a2233", 0, seg=30), x, sy * (W2 - .005), z + .04)) for x, z in WH]
        for x, z in WH: rx(at(cyl(.30, .20, "#2c2836", .02, seg=30), x, sy * (W2 - .06), z)); rx(at(cyl(.17, .22, "#d8d4de", .012, seg=24), x, sy * (W2 - .055), z)); rx(at(cyl(.055, .24, "#8a8698", .008, seg=12), x, sy * (W2 - .05), z)); [S((.028, .02, .12), (x + .10 * math.sin(a), sy * (W2 + .062), z + .10 * math.cos(a)), "#6a6678", hull=0, rot=(0, a, 0)) for a in [i * PI / 2.5 for i in range(5)]]
        at(ball("hl", .115, HLT, .022, scale=(.5, 1, 1)), -2.27, sy * .43, .72); at(ball("tl", .08, tn("#ff8a3c"), .016, scale=(.5, 1, 1.3)), .52, sy * .48, .72); S((.10, .06, .10), (-1.30, sy * (W2 + .06), 1.02), RED, hull=.016)
    o = S((.03, 1.08, .56), (-1.36, 0, 1.20), GLS, hull=.012); o.rotation_mode = "XYZ"; o.rotation_euler = (0, .72, 0)
    S((.13, 1.36, .17), (-2.33, 0, .42), "#e8e4ee", hull=.022); S((.12, 1.34, .16), (.54, 0, .42), "#e8e4ee", hull=.022); [S((.03, .56, .035), (-2.31, 0, z), "#4a4054", hull=0) for z in (.60, .67, .74)]; S((.02, .36, .13), (-2.41, 0, .43), "#fff8e0", hull=.01)
    S((2.3, 1.1, .1), (-.86, 0, .27), "#2a2233", hull=0)

# ------------------------------------------------------------------ the kitten: small pieces around its own origin, looking at the camera (-y)
FUR, FUR2 = "#f2a04a", "#fff0d8"; KEY_ = glow("kiteye", "#eaff9a", 1.25); PUP = glow("kitpup", "#17121f", 1); PINK = tn("#ff9a9a")
KIT = {}
def piece(k, o, *loc): at(o, *loc); KIT.setdefault(k, []).append(o)
piece("body", ball("kb", .115, tn(FUR), .014, scale=(.95, 1.05, 1.05)), 0, .03, .125); piece("body", ball("kc", .075, tn(FUR2), .0, scale=(.85, .6, 1.1)), 0, -.055, .115); [piece("body", S((.012, .10, .035), (0, 0, 0), "#d07c2c", hull=0), sx * .108, .04, z) for sx in (-1, 1) for z in (.10, .16)]
piece("head", ball("kh", .118, tn(FUR), .014, scale=(1.12, .95, .95)), 0, -.03, .30); piece("head", ball("km", .05, tn(FUR2), 0, scale=(1.3, .7, .8)), 0, -.125, .268); piece("head", ball("kn", .015, PINK, .005), 0, -.165, .285)
for sx in (-1, 1): o = cone("ke", .050, .095, tn(FUR), .012); o.rotation_mode = "XYZ"; o.rotation_euler = (0, sx * .32, 0); piece("head", o, sx * .070, -.02, .375); piece("eyes", ball("ky", .034, KEY_, .009, scale=(1, .45, 1.1)), sx * .050, -.128, .315); piece("eyes", ball("kp", .017, PUP, 0, scale=(.8, .5, 1.25)), sx * .050, -.143, .315)
[piece("head", S((.014, .03, .05), (0, 0, 0), "#d07c2c", hull=0), x, -.118, .398) for x in (-.03, 0, .03)]
for i, (x, y) in enumerate(((-.055, -.06), (.055, -.06), (-.06, .08), (.06, .08))): piece(f"leg{i}", ball("kl", .038, tn(FUR2), .012, scale=(1, 1.15, .95)), x, y, .035)
for i in range(6): piece(f"tail{i}", ball("kt", .032 - .001 * i, tn(FUR if i < 5 else FUR2), .011, sub=2), 0, .12, .1)
KITO = kids([o for L_ in KIT.values() for o in L_])

# ------------------------------------------------------------------ the car jack: a low trolley, an arm that lifts and a long handle
JK = {}; BLU = "#3f8fd0"
JK["base"] = [S((.62, .24, .09), (.05, 0, .10), BLU, hull=.016), S((.16, .28, .10), (-.22, 0, .14), "#2f6fa8", hull=.014)] + [rx(at(cyl(.055, .05, "#2c2836", .010, seg=18), x, sy * .14, .055)) for x in (-.22, .30) for sy in (-1, 1)]
JK["arm"] = [limb("ja", .045, .035, tn("#ffd34a"), .012)]; JK["pad"] = [cyl(.085, .04, "#2c2836", .012, seg=18)]; JK["bar"] = [limb("jh", .026, .026, tn("#e8e4ee"), .011)]; JK["grip"] = [limb("jg", .036, .036, tn("#e2483c"), .011)]
JKO = kids([o for L_ in JK.values() for o in L_])

# ------------------------------------------------------------------ arrows and rings of light
def arrow(h):
    m = glow("ar" + h, h, 1.05); return [cyl(.05, 1, m, .016, seg=18), cone("ah", .13, .22, m, .016)]
ARR = {k: arrow(h) for k, h in dict(you="#ffd83c", car="#4fc3ff", big="#ff5a4a", small="#8dff9a", down="#ffd83c").items()}; ARRO = kids([o for L_ in ARR.values() for o in L_])
def ring(h):
    b = bmesh.new(); R, r, n, m = 1, .09, 44, 8; V = [[b.verts.new(((R + r * math.cos(q)) * math.cos(a), r * math.sin(q), (R + r * math.cos(q)) * math.sin(a))) for q in [2 * PI * j / m for j in range(m)]] for a in [2 * PI * i / n for i in range(n)]]
    [b.faces.new((V[i][j], V[(i + 1) % n][j], V[(i + 1) % n][(j + 1) % m], V[i][(j + 1) % m])) for i in range(n) for j in range(m)]; return obj("rg", b, glow("rg" + h, h, 1.15), 0)
RING = [ring("#ff5a4a") for _ in range(5)]
SWT = [ball("sw", .030, glow("sweat", "#bfeaff", 1.0), .008, scale=(.8, .8, 1.25), sub=2) for _ in range(8)]

# ------------------------------------------------------------------ lab: one big arm.  Elbow at EL, the hand holds the car
EL, FA, UA = Vector((-.62, 0, .95)), 1.50, 1.42; BONE, MUS, TEN = "#fff2d6", "#e2584a", "#fff8ff"; MUSH, MUSF = "#ff9a80", "#a8362a"
def bone(L_, r):
    """a cartoon bone along +z"""
    return [limb("bn", r, r, tn(BONE), .022)] + [ball("be", r * 1.35, tn(BONE), .022, sub=4) for _ in range(4)]
LABA = dict(upper=bone(1, .085), fore=bone(1, .075),
            mus=[ball("mu", 1, tn(MUS), .03, sub=5), ball("mu2", .68, tn(MUS, .62), .024, sub=4)],
            mush=[ball("muh", 1, tn(MUSH, .30), .010, sub=4, scale=(1, .30, 1))],
            fib=[limb("fb", .010, .008, tn(MUSF, .60), .010) for _ in range(3)],
            ten=[limb("te", .036, .030, tn(TEN), .016)], ten2=[limb("t2", .036, .036, tn(TEN), .016)],
            joint=[ball("jo", .15, tn("#ffcf5a"), .024, sub=4)],
            hand=[ball("hn", .15, tn("#f4c49c"), .024, scale=(1.05, .8, .9)), ball("th", .06, tn("#f4c49c"), .018, scale=(.8, .9, 1.5))] + [ball("fg", .055, tn("#f4c49c"), .018, scale=(.9, .9, 1.3)) for _ in range(3)],
            rope=[limb("rp", .014, .014, tn("#d8d4de"), .008)])
LABO = kids([o for L_ in LABA.values() for o in L_])
with Set("lab"):
    S((16, .1, 12), (0, 2.6, 3), glow("labw", "#1c2f66", 1), hull=0); S((16, 9, .1), (0, -1, -.05), glow("labf", "#16264f", 1), hull=0); g1, g2 = glow("lg1", "#2f4c94", 1), glow("lg2", "#4468bc", 1)
    for i in range(-14, 15): S((.018 if i % 4 else .034, .02, 12), (i * .45, 2.53, 3), g2 if i % 4 == 0 else g1, hull=0)
    for i in range(0, 20): S((13, .02, .018 if i % 4 else .034), (0, 2.53, i * .45), g2 if i % 4 == 0 else g1, hull=0)
    for i in range(-14, 15): S((.018, 8, .012), (i * .45, -1.4, .004), g1, hull=0)
    S((.9, .5, .16), (EL.x, .0, .08), "#4468bc", hull=.024); S((.14, .14, .62), (EL.x, .0, .45), "#4468bc", hull=.022)
