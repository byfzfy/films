"""Places, things and effects of "Everyone Picked Him Last. Until Today." FINISHED: the animators use it and do not change it (every change here draws all scenes again).
PLACES  court (evening, wet)   final (the same evening, stadium lights, crowd)   memory (years ago, warm sun, dry, new paint)
  x to the right, y away from us. Gate in the back fence x -6, y 4.2 (left). Rim RIM = (6, 0, 3.05) (right), board behind it x 6.42. Three-point line: circle of 6.0 round the rim, it crosses y 0 at x 0. Bench x -3.4, y 3.3. PUD = puddles (x, y, radius x, radius y)
FIELDS a scene may carry (seconds of the scene; keys = [(s, value), ...], soft in between; a number alone = always)
  ball=[(s, place), (s, place, how long, arc height), ...]      the one basketball. place = (x, y, z)  or  ("G", "both" | "onL" | "onR" (lies on the palm) | "underL" | "underR" (hand on top) | "byL" | "byR" (at the end of the fingers)[, (dx, dy, dz)])
  dribble=[(s0, s1, "G", "R", seconds of one bounce), ...]      in this time the ball jumps between that hand and the ground
  ballspin=keys in turns, ballaxis=(x, y, z)                     turn of the ball. axis (0, 1, 0): + rolls to the right, - is backspin of a throw to the right
  jersey=("G", "P")   violet for G P, dark red for R B            band=("P",) worn band on the left wrist         newband={"p": keys}  the new one, there when > .5
  bandglow=keys 0..1  the band of P shines                        mouth={"P": [(s, (bend -1..1, open 0..1))]}     a mouth, only when given: (1, 0) smile, (1, 1) laugh
  eyelight={"G": keys 0..1}  burning eyes (G gold, P violet)      row=1  board PICK 1 and the row of players      cheer=keys 0..1  the crowd of "final" jumps with arms up
  fingers=[dict(who="G", hand="R", on="bball" | None, k=keys 0..1 or four keys (index, middle, ring, little))]    real fingers. On the ball they lie on it; k = curl when they are free (0 straight, 1 fist)
  net=[(s, strength)]  the net is hit at s (1 = a clean swish)    glow=[dict(at=(x, y, z) | ("G", "chest" | "feet" | "L" | "R"), k=keys, col="#ffb52e")]   up to two lamps for light of energy on people and ground
EFFECTS  fx=[dict(k=...)] besides those of stick_fx.py. Everything of Purple goes IN, everything of Gold goes OUT
  mist     n, box, at, a, push=(s, x, y)      low mist that drifts; from s on it is pushed away from (x, y)
  drops    at, t, n, size, col                water thrown up from a point        ripple  at, t, dur, size, col      rings on a puddle (every=.3 repeats)
  smoke    who, t, dur, n, col, a, pull       low smoke behind somebody who runs; pull=(s, seconds): from then on it runs into the hand "L"
  inflow   at=("P", "L"), t, dur, n, r, col   sparks that spiral into a point     vortex  at, t, dur, r, col         flat swirl on the ground
  bolts    a=(..) or None, b=(..), t, dur, n, r, col, w      thin lightning; without a from around the point b inwards; out=1: from b outwards
  wave     at, t, dur, r, col, a              a wave of light over the ground     embers2 at, t, dur, n, v, col      sparks that fly outwards and up
  ribbons  who, t, dur, col, a                bands of light that rise round the body
  after    who, t, dur, v=(x, y), col, a      the double: his picture of the moment t moves away with speed v and fades. It never has a ball
  trail2   who, t, dur, col, a                thin light behind the feet          drift  n, box, at, sp              dust in the air"""
import math, random
import bpy, numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
from stick_places import *
import stick_places as PL, stick_fx, stick_looks, stick_people as SP, stick_build
from stick_looks import mood
Fx = stick_fx.Fx; BALLG = stick_fx.BALL
GOLD, VIOLET, INDIGO, MAGENTA = "#ffc238", "#a65cff", "#3d2f9c", "#ff5ad6"
RIM = Vector((6., 0., 3.05)); RB = .125; RIMR = .235
PUD = [(-1.55, -.75, .75, .34), (1.25, .95, .62, .30), (3.3, -.95, .85, .36), (-3.9, .55, .70, .32), (.10, -2.3, .60, .30), (-5.6, 2.5, .70, .30), (5.0, 1.6, .7, .3)]
GRADE = ("#8088c8", "#fff0dc", 1.03, 1.02)
LOOKS = dict(
    dusk=mood("rain", low="#8a6f96", high="#26346a", sky=1.25, stars=.0, sun=.55, suncol="#a9b8ff", dir=(.45, .5, -.75), key=120, keycol="#a9b4e6", rimc="#ffc890", rimk=85, rim=.75, fog="#4b5484", fogat=7., foglen=30., fogk=.80, mist=.22, lamps=1.25, flat=.52, tint="#e8e6f6", lit=1.5, exp=.75),
    lights=mood("stage", low="#3a3f6c", high="#0d1230", sky=1.2, stars=.0, sun=.0, key=130, keycol="#c2ccff", rimc="#e6edff", rimk=150, rim=.9, fog="#2c3260", fogat=8., foglen=30., fogk=.72, mist=.20, lamps=1.0, flat=.56, tint="#f2f2ff", lit=1.5, exp=.55),
    sun=mood("sunset", low="#ffc27a", high="#7f86b8", sky=1.0, stars=0., sun=3.0, suncol="#ffc486", dir=(.80, .38, -.36), key=70, keycol="#ffe0b8", rimc="#ffe2a8", rimk=80, rim=.8, fog="#e8a878", fogat=9., foglen=38., fogk=.72, mist=.18, lamps=.0, flat=.80, tint="#fff0d8", lit=1.0, exp=.12))
stick_looks.DEFAULT.update(court="dusk", final="lights", memory="sun")

def tube(pts, r, n=8):
    P = []; k = len(pts); pts = [Vector(p) for p in pts]; r = r if isinstance(r, (list, tuple)) else [r] * k
    for i, p in enumerate(pts):
        d = (pts[min(k - 1, i + 1)] - pts[max(0, i - 1)]); d = d.normalized() if d.length > 1e-6 else Vector((0, 0, 1)); u = d.cross(Vector((.13, .21, .97))).normalized(); v = d.cross(u); P += [tuple(p + (u * math.cos(2 * PI * j / n) + v * math.sin(2 * PI * j / n)) * r[i]) for j in range(n)]
    return P, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(k - 1) for j in range(n)] + [tuple(range(n))[::-1], tuple((k - 1) * n + j for j in range(n))]

# ------------------------------------------------------------------ parts of the court
def wires(g, x0, x1, z0, z1, y, c="#8b93a8", s=.17, r=.0065):
    """chain-link: two families of slanted wires, cut to the panel"""
    for sg in (1, -1):
        q = x0 - (z1 - z0)
        while q < x1:
            q += s; a, b = q, q + (z1 - z0); u0 = max(0., (x0 - a) / (b - a)); u1 = min(1., (x1 - a) / (b - a))
            if u1 - u0 > .02: z = lambda u: z0 + (z1 - z0) * (u if sg > 0 else 1 - u); g.rod((mix(a, b, u0), y, z(u0)), (mix(a, b, u1), y, z(u1)), r, c, "metal", nu=4)
def fig(g, x, y, z, k, deg, col, arms="down", ball=False, lean=0.):
    """a still person made of the same shapes as our people: only for rows and crowds far away"""
    a = math.radians(deg); c, s = math.cos(a), math.sin(a); L = lambda p: (x + k * (c * (p[0] + lean * p[2] * .1) - s * p[1]), y + k * (s * (p[0] + lean * p[2] * .1) + c * p[1]), z + k * p[2]); R = lambda p, q, r, r2=None: g.rod(L(p), L(q), r * k, col, "cloth", r2=None if r2 is None else r2 * k, nu=10); B = lambda p, r, sc=(1, 1, 1): g.ball(r * k, L(p), col, "cloth", sc, nu=14)
    for sy in (1, -1): R((.02 * sy, .10 * sy, .05), (0, .07 * sy, .90), .058, .078); B((.05 * sy, .10 * sy, .05), .066)
    R((0, 0, .86), (0, 0, 1.36), .100, .112); B((0, 0, 1.37), .108); B((0, 0, .88), .100); B((.01, 0, 1.68), .205)
    H = dict(down=((-.02, .22, 1.06), (.05, .20, .80)), up=((.02, .30, 1.62), (.05, .34, 1.90)), fists=((.02, .32, 1.52), (.10, .22, 1.80)), hips=((-.10, .32, 1.14), (.02, .15, 1.00)), ball=((.10, .22, 1.10), (.28, .10, 1.08)))[arms]
    for sy in (1, -1): e, h = [(q[0], q[1] * sy, q[2]) for q in H]; R((0, .11 * sy, 1.35), e, .062, .056); R(e, h, .056, .054); B(e, .056); B(h, .066)
    if ball: g.ball(.12 * k / .9, L((.36, 0, 1.08)), "#d97a3a", "rubber", nu=16)
def hoop(g, new):
    X = 7.5; g.rod((X, 0, 0), (X, 0, 3.2), .085, "#3b4766" if not new else "#4f7fae", "metal"); g.rod((X, 0, 3.2), (6.50, 0, 3.52), .06, "#3b4766" if not new else "#4f7fae", "metal"); g.rod((X, 0, 2.7), (6.50, 0, 3.30), .035, "#3b4766" if not new else "#4f7fae", "metal"); g.on((.55, .55, .22), X, 0, 0, "#565e74", "concrete")
    g.box((.05, 1.80, 1.08), (6.45, 0, 3.52), "#e9e6dc" if not new else "#fffaf0", "plain", .015); [g.box((.012, w, h), (6.418, y, z), "#c8402f", "plain", .003) for y, z, w, h in ((0, 3.72, .62, .05), (0, 3.26, .62, .05), (.29, 3.49, .05, .50), (-.29, 3.49, .05, .50))]; [g.box((.06, w, h), (6.45, y, z), "#2f4d8a", "metal", .008) for y, z, w, h in ((0, 4.07, 1.86, .06), (0, 2.97, 1.86, .06), (.92, 3.52, .06, 1.1), (-.92, 3.52, .06, 1.1))]
    n = 28; [g.rod((RIM.x + RIMR * math.cos(2 * PI * i / n), RIMR * math.sin(2 * PI * i / n), RIM.z), (RIM.x + RIMR * math.cos(2 * PI * (i + 1) / n), RIMR * math.sin(2 * PI * (i + 1) / n), RIM.z), .017, "#f0642c", "metal", nu=8) for i in range(n)]; g.box((.20, .14, .05), (6.33, 0, 3.05), "#f0642c", "metal", .01)
def lines(g, c, w=.075):
    B = lambda x0, y0, x1, y1: g.box((math.hypot(x1 - x0, y1 - y0) + .01, w, .004), ((x0 + x1) / 2, (y0 + y1) / 2, .003), c, "track", .001, rz=math.atan2(y1 - y0, x1 - x0), n=1)
    n = 60; Q = [(6 + 6 * math.cos(math.radians(a)), 6 * math.sin(math.radians(a))) for a in np.linspace(128, 232, n)]; [B(*p, *q) for p, q in zip(Q, Q[1:])]
    [B(6 + 6 * math.cos(math.radians(128)), sg * 6 * math.sin(math.radians(128)), 7.2, sg * 6 * math.sin(math.radians(128))) for sg in (1, -1)]; B(7.2, -4.75, 7.2, 4.75); [B(2.6, sg * 1.2, 7.2, sg * 1.2) for sg in (1, -1)]; B(2.6, -1.2, 2.6, 1.2)
    Q = [(2.6 + 1.2 * math.cos(math.radians(a)), 1.2 * math.sin(math.radians(a))) for a in np.linspace(90, 270, 24)]; [B(*p, *q) for p, q in zip(Q, Q[1:])]; B(-4.9, -4.75, -4.9, 3.9)
def skyline(g, day):
    R = random.Random(12)
    for r, (y, n, h0, h1, c) in enumerate(((15, 13, 5, 10, "#3a4470"), (22, 13, 9, 17, "#323a66"), (31, 12, 13, 25, "#3a3f74"))):
        c = c if not day else ("#b98a78", "#a8829a", "#b893a4")[r]
        for i in range(n):
            w = R.uniform(2.6, 4.6) * (1 + .3 * r); h = R.uniform(h0, h1); x = -26 + 52 * (i + .5) / n * (1 + .18 * r) - 4 * r + R.uniform(-.7, .7); g.on((w, 2.5, h), x, y, 0, vary(c, .10), "concrete", r=.03); g.on((w * .4, 1.2, R.uniform(.4, 1.3)), x + R.uniform(-.5, .5), y, h, shade(c, .85), "concrete", r=.03)
            if R.random() < .35: g.rod((x, y, h), (x, y, h + R.uniform(1., 2.4)), .05, shade(c, .7), "metal", nu=5)
            if day: continue
            m = int(w / .8)
            for a in range(m):
                for b in range(int(h / 1.15)):
                    if R.random() < .33: g.box((.34, .03, .52), (x - w / 2 + (a + .5) * w / m, y - 1.27, .9 + b * 1.15), R.choice(("#ffcf8a", "#ffdca6", "#9fc4ff")), "glow", .004, n=1, a=R.uniform(.45, 1.1))
def mast(g, x, y, h, on):
    g.rod((x, y, 0), (x, y, h), .13, "#4a5270", "metal", r2=.08); g.box((2.3, .22, 1.35), (x, y, h + .55), "#2c3350", "metal", .03)
    for a in range(4):
        for b in range(2): g.box((.42, .10, .46), (x - .84 + .56 * a, y - .15, h + .25 + .60 * b), "#f4f6ff" if on else "#4a5270", "glow" if on else "metal", .02, a=9. if on else 0.)
def court_(kind):
    new, fin = kind == "memory", kind == "final"; g = Big()
    g.box((70, 46, .06), (0, 9, -.036), "#59607c" if not new else "#a98a72", "wet" if not new else "concrete", .004, n=1); g.make("ground", ink=0)
    g = Big(); g.box((12.4, 9.7, .02), (1.1, 0, -.008), "#2f5474" if not new else "#3f86a8", "wet" if not new else "track", .002, n=1); g.box((4.6, 2.4, .02), (4.9, 0, -.0066), "#8c4a3e" if not new else "#d8694a", "wet" if not new else "track", .002, n=1); g.make("paint", ink=0)
    g = Big(); lines(g, "#c9cbd2" if not new else "#fff8e6"); g.make("lines", ink=0)
    if not new:
        g = Big()
        for i, (x, y, a, b) in enumerate(PUD): n = 34; P = np.array([(x, y, .0065)] + [(x + a * (1 + .16 * math.sin(3 * t + i) + .10 * math.sin(5 * t + 2 * i)) * math.cos(t), y + b * (1 + .16 * math.sin(2 * t + i)) * math.sin(t), .0065) for t in np.linspace(0, 2 * PI, n, endpoint=False)]); F = [(0, 1 + j, 1 + (j + 1) % n) for j in range(n)]; g.put(P, np.tile((0, 0, 1.), (n + 1, 1)), np.array([q for f in F for q in f], np.int32), np.full(n, 3, np.int32), np.tile(np.array(rgb("#1a2542")), (n + 1, 1)), "water")
        g.make("puddles", ink=0)
    # fence with the open gate
    g = Big(); c = "#7d86a0" if not new else "#b9c2c8"; Y = 4.2; T = 3.4; post = lambda x, y=Y: g.rod((x, y, 0), (x, y, T + .05), .035, c, "metal", nu=8)
    wires(g, -11.8, -6.6, .05, T, Y, c); wires(g, -5.4, 9.6, .05, T, Y, c); wires(g, -6.6, -5.4, 2.25, T, Y, c); [post(x) for x in (-11.8, -9.2, -6.6, -5.4, -2.9, -.4, 2.1, 4.6, 7.1, 9.6)]; [g.rod((a, Y, z), (b, Y, z), .026, c, "metal", nu=8) for a, b, z in ((-11.8, 9.6, T), (-6.6, -5.4, 2.25), (-11.8, -6.6, .08), (-5.4, 9.6, .08))]; g.make("fence", ink=.005)
    g = Big(); wires(g, 0, 1.16, .10, 2.15, 0, c); [g.rod(p, q, .028, c, "metal", nu=8) for p, q in (((0, 0, .06), (0, 0, 2.2)), ((1.16, 0, .06), (1.16, 0, 2.2)), ((0, 0, .08), (1.16, 0, .08)), ((0, 0, 2.18), (1.16, 0, 2.18)), ((0, 0, 1.1), (1.16, 0, 1.1)))]; g.box((.10, .05, .12), (1.08, -.02, 1.08), "#c9a24a", "metal", .01); o = g.make("gatedoor", ink=.005); o.matrix_world = TR((-6.6, Y, 0)) @ RZ(math.radians(98))
    g = Big(); hoop(g, new); g.make("hoop")
    g = Big(); bx, by = -3.4, 3.3; g.on((1.7, .40, .06), bx, by, .44, "#8a6240" if not new else "#c08a54", "wood", r=.015); g.box((1.7, .05, .30), (bx, by + .20, .80), "#8a6240" if not new else "#c08a54", "wood", .015, rot=RX(-.12)); [g.on((.06, .38, .44), bx + a * .68, by, 0, "#2f3650", "metal") for a in (1, -1)]; g.rod((-1.7, 3.75, 0), (-1.7, 3.75, .78), .26, "#46506e" if not new else "#6a8a72", "metal", nu=18); g.rod((-1.7, 3.75, .78), (-1.7, 3.75, .84), .285, "#59648a" if not new else "#7fa088", "metal", nu=18); g.make("bench")
    g = Big(); skyline(g, new); g.make("city", ink=0)
    g = Big(); [mast(g, x, 8.2, 8.0, fin) for x in (-5.4, 9.2)] if not new else None; not new and g.make("masts", ink=.012)
    if not new:
        sign("CHAMPIONSHIP", (-1.05, 4.09, 2.72), .40, "#472a86", "#ffd15a", 3.9, .74)
        g = Big(); g.box((3.5, .28, 1.55), (2.6, 4.75, 4.55), "#161a2c", "metal", .04); g.box((3.3, .02, 1.36), (2.6, 4.60, 4.55), "#0b0e1a", "plain", .02); [g.box((.10, .10, 4.0), (2.6 + a * 1.5, 4.86, 2.0), "#39415e", "metal", .01) for a in (1, -1)]; g.box((.10, .02, .56), (2.6, 4.585, 4.86), "#39415e", "plain", .003); g.make("scoreboard"); w = words("HOME", .20, "#8f9ad0", (1.85, 4.58, 5.12)); w["name"] = "sbtext"; w = words("AWAY", .20, "#8f9ad0", (3.35, 4.58, 5.12)); w["name"] = "sbtext"
        g = Big(); g.rod((-4.55, 4.55, 0), (-4.55, 4.55, 4.0), .06, "#2b3048", "metal", r2=.045); g.rod((-4.55, 4.55, 4.0), (-5.15, 4.05, 4.12), .035, "#2b3048", "metal"); g.rod((-5.15, 4.05, 4.16), (-5.15, 4.05, 3.98), .07, "#2b3048", "metal", r2=.20); g.ball(.10, (-5.15, 4.05, 3.95), "#ffdf9c", "glow", a=9. if not fin else 5.); g.make("lamp"); lamp("SPOT", (-5.15, 4.0, 3.9), 900 if not fin else 420, "#ffc27a", (-4.9, 2.4, 0), .5, 125); glow((-5.15, 3.98, 3.95), 1.0, "#ffd08a", .5); shaft((-5.15, 4.0, 3.95), (-4.9, 2.8, .05), .4, 3.4, "#ffcf8a", .16)
        lamp("AREA", (3.5, 6.5, 6.0), 200 if not fin else 60, "#8fa4ff", (2, 0, 0), 5)
    if kind == "court":   # the selection: only with row=1
        sign("PICK 1", (1.95, 3.55, 2.38), .46, "#5a2db0", "#fffaf0", 2.0, .80); [o.__setitem__("name", "row") for o in stick_build.MADE[-2:]]; [o.__setitem__("name", "row") for o in stick_build.MADE[-3:] if o.get("line")]
        g = Big(); [g.rod((1.95 + a * .85, 3.60, 0), (1.95 + a * .85, 3.60, 2.7), .035, "#2f3650", "metal") for a in (1, -1)]; [fig(g, x, 2.75 + .10 * (i % 2), 0, .95 + .03 * (i % 3), d, cc, ar) for i, (x, d, cc, ar) in enumerate(((-.35, 262, "#7f869c", "hips"), (.55, 268, "#6d7488", "down"), (1.45, 275, "#8b90a2", "down"), (3.05, 280, "#6d7488", "hips"), (3.85, 275, "#7f869c", "down")))]; g.make("row")
    if fin:
        for x, tx in ((-5.4, -1.5), (9.2, 4.5)): lamp("SPOT", (x, 8.0, 8.4), 5200, "#e6edff", (tx, .2, 0), 1.2, 74, blend=.5); [shaft((x + a, 7.8, 8.4), (tx + 2.2 * a, .8, .1), .5, 2.6, "#dfe8ff", .13) for a in (-.8, 0, .8)]; glow((x, 7.7, 8.5), 2.6, "#e6edff", .5)
        lamp("SPOT", (1.5, -7.5, 8.5), 2100, "#dfe6ff", (1.5, 0, .6), 2., 72, blend=.7)
        [lamp("AREA", (x, 4.4, 5.6), 520, "#cdd8ff", (x, 6.4, 1.2), 3.) for x in (-3.8, 5.6)]   # light on the crowd
        g = Big(); [g.box((17, .72, .42 * (r + 1)), (1.0, 5.55 + .72 * r, .21 * (r + 1)), "#3a4262", "concrete", .02) for r in range(3)]; g.make("stands", ink=.006); R = random.Random(5)
        for k in range(6):
            for ar in ("down", "up"):
                g = Big(); S = random.Random(40 + k)
                for r in range(3):
                    for i in range(17):
                        if (i + r * 2) % 6 != k or 1.0 < -7 + i < 1.0: continue
                        fig(g, -7.2 + i * 1.0 + S.uniform(-.2, .2), 5.5 + .72 * r, .42 * (r + 1), S.uniform(.88, 1.04), -90 + S.uniform(-18, 18), S.choice(("#5f6680", "#737a94", "#525a76", "#868ca2")), ar if ar == "down" else S.choice(("up", "fists", "up")))
                o = g.make(f"crowd_{ar}", ink=.010); o["ph"] = k
    if new:   # the others with the ball, all backs
        for k in range(5): g = Big(); x, y, d, cc, ar = ((.75, 2.3, 80, "#c9685a", "down"), (1.25, 2.75, 130, "#5a9a8a", "ball"), (.35, 2.9, 40, "#d8b25a", "hips"), (1.75, 2.35, 100, "#7a86b8", "down"), (2.2, 2.9, 170, "#b8749a", "hips"))[k]; fig(g, 0, 0, 0, .62, d, cc, ar, ball=ar == "ball"); o = g.make("group"); o.matrix_world = TR((x, y, 0)); moving(o, lambda m, T, k=k: m @ RZ(.10 * math.sin(T * 1.7 + k * 1.9)) @ RY(.03 * math.sin(T * 3.1 + k)))
        for i, x in enumerate((-9, -3.8, 11)): g = Big(); g.rod((x, 7.5, 0), (x + .1, 7.5, 2.2), .16, "#7a5a44", "woodz", r2=.10); [g.rock((1.9, 1.7, 1.5), (x + math.cos(a) * .8, 7.5 + math.sin(a) * .4, 2.9 + .5 * math.sin(a * 2 + i)), vary("#c9a04e", .12), "leaf", seed=i * 7 + int(a * 3), nu=16) for a in (0, 1.3, 2.6, 3.9, 5.2)]; g.make("tree", ink=.010)
        haze(9, "#ffd9a0", .42, (-30, 30), (0, 8)); haze(18, "#ffce9a", .45, (-40, 40), (0, 14)); glow((-13, 29, 7), 11, "#ffe0a0", .8)
    else: haze(11, "#8f8fc4" if not fin else "#5a66a8", .26, (-30, 30), (0, 6)); haze(19, "#8a7fb0" if not fin else "#4a5492", .34, (-40, 40), (0, 11)); not fin and glow((9, 34, 5), 17, "#ff9f7a", .5)
    WIND[kind] = (.12, 0)
@place("court")
def court(): court_("court")
@place("final")
def final(): court_("final")
@place("memory")
def memory(): court_("memory")

# ------------------------------------------------------------------ things
def t_bball(g):
    g.ball(RB, (0, 0, 0), "#e8772e", "rubber", nu=40); n = 40; r = RB * 1.004; c = "#2a1410"
    C = [[(math.cos(a), math.sin(a), 0) for a in np.linspace(0, 2 * PI, n + 1)], [(math.cos(a), 0, math.sin(a)) for a in np.linspace(0, 2 * PI, n + 1)]]
    for s in (1, -1): C.append([Vector((math.cos(a) * .80, s * (.60 + .16 * math.cos(2 * a)), math.sin(a) * .80)).normalized() for a in np.linspace(0, 2 * PI, n + 1)])
    for L in C: [g.rod(Vector(p) * r, Vector(q) * r, .0042, c, "glow", nu=5) for p, q in zip(L, L[1:])]
def t_pack(g):
    """backpack, origin = the point of the chest it hangs on. hold={"pack": [(s, ("G", "back"))]}"""
    g.box((.17, .30, .42), (-.215, 0, -.01), "#3f7d6e", "cloth", .07); g.box((.08, .23, .19), (-.315, 0, -.09), "#336659", "cloth", .035); g.box((.05, .24, .03), (-.30, 0, .10), "#d9b25a", "cloth", .01); g.rope([(-.20, -.05, .20), (-.20, -.03, .25), (-.20, .03, .25), (-.20, .05, .20)], .010, "#336659")
    for s in (1, -1): g.rope([(-.14, s * .085, .17), (-.05, s * .088, .225), (.05, s * .088, .195), (.105, s * .092, .09), (.100, s * .105, -.05), (.02, s * .150, -.14), (-.13, s * .125, -.17)], .019, "#336659", nu=8)
def clip(F, ok):
    """keeps the part of the faces where ok > 0 and cuts exactly on the edge. -> points as a mix of two old ones (i, j, share of j), faces"""
    at, X, ids = {}, [], []
    def vid(i, j):
        i, j = min(i, j), max(i, j)
        if (i, j) not in at: at[i, j] = len(X); X.append((i, j, 0. if i == j else float(ok[i] / (ok[i] - ok[j]))))
        return at[i, j]
    for f in F:
        if max(ok[i] for i in f) <= 0: continue
        q = []
        for a, b in zip(f, (*f[1:], f[0])):
            if ok[a] > 0: q.append(vid(a, a))
            if (ok[a] > 0) != (ok[b] > 0): q.append(vid(a, b))
        if len(q) > 2: ids.append(tuple(q))
    return np.array([q[0] for q in X]), np.array([q[1] for q in X]), np.array([q[2] for q in X])[:, None], ids
def t_shirt(g):
    """the violet jersey as a loose cloth, flat in x-z, origin in the middle, .62 wide and .74 high"""
    n, m = 40, 48; X, Z = np.meshgrid(np.linspace(-.31, .31, n), np.linspace(-.37, .37, m), indexing="ij"); Y = .028 * np.sin(X * 17 + Z * 5) + .020 * np.sin(Z * 13 - X * 7) + .012 * np.sin(X * 34 + 1); P = np.stack([X, Y, Z], -1).reshape(-1, 3)
    ok = np.minimum(np.hypot(P[:, 0] / .13, (P[:, 2] - .37) / .15), np.hypot((np.abs(P[:, 0]) - .33) / .11, (P[:, 2] - .27) / .20)) - 1
    i, j, u, I = clip([(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n - 1) for j in range(m - 1)], ok); P = P[i] * (1 - u) + P[j] * u
    ix = np.array([q for f in I for q in f], np.int32); T = np.array([len(f) for f in I], np.int32); C = np.tile(np.array(rgb("#6a35c4")), (len(P), 1)); C[(P[:, 2] < -.31) & (P[:, 2] > -.345)] = np.array(rgb("#fff3d0")); g.put(P, stick_build.normals(P, ix, T), ix, T, C, "cloth")
def bandgeo(new, R1=.066, n=72):
    """the golden band: rings of thread that go over and under each other. Axis y, middle 0. -> [(points, faces, colour)]"""
    O = []; H = .030; rows = 9
    for q in range(rows):
        y = -H + 2 * H * q / (rows - 1); ph = PI * (q % 2); fray = 0 if new else .0022; pts = [((R1 + .0030 * math.sin(a * 18 + ph) + fray * math.sin(a * 5 + q * 2.1)) * math.cos(a), y + (0 if new else .0016 * math.sin(a * 3 + q)), (R1 + .0030 * math.sin(a * 18 + ph) + fray * math.sin(a * 5 + q * 2.1)) * math.sin(a)) for a in np.linspace(0, 2 * PI, n * 2 + 1)]; P, F = tube(pts, .0048, 6); O.append((P, F, q % 2))
    for q in range(36): a = 2 * PI * (q + .5) / 36; pts = [((R1 + .0030 * math.sin(PI * i / 4 + PI * (q % 2) + .8)) * math.cos(a), -H + 2 * H * i / 16, (R1 + .0030 * math.sin(PI * i / 4 + PI * (q % 2) + .8)) * math.sin(a)) for i in range(17)]; P, F = tube(pts, .0036, 5); O.append((P, F, 1 - q % 2))
    for s in (1, -1): P, F = tube([(R1 + .004, .006 * s, 0), (R1 + .020, .014 * s, -.010), (R1 + .024, .022 * s, -.034), (R1 + .018, .030 * s, -.056 - (.0 if new else .012 * (s > 0)))], [.0085, .0085, .0075, .0060], 7); O.append((P, F, 0))
    P, F = tube([(R1 + .006, -.012, 0), (R1 + .012, 0, .002), (R1 + .006, .012, 0)], [.009, .013, .009], 8); O.append((P, F, 1)); return O
def t_band(g):
    """the new band lying open in a hand. Axis y"""
    for P, F, c in bandgeo(True): ix = np.array([i for f in F for i in f], np.int32); T = np.array([len(f) for f in F], np.int32); P = np.array(P); g.put(P, stick_build.normals(P, ix, T), ix, T, np.tile(np.array(rgb(("#f2a81e", "#ffd766")[c], .22)), (len(P), 1)), "track")   # no ink: the threads are thinner than a line
for f in (t_bball, t_pack, t_shirt, t_band): setattr(PL, f.__name__, f)

# ------------------------------------------------------------------ own effects
def disc(s, p, r, right, upv, col, a, n=14, rings=5):
    U = [i / rings for i in range(rings + 1)]; s.put("soft", [tuple(p + right * math.cos(2 * PI * j / n) * r * u + upv * math.sin(2 * PI * j / n) * r * u) for u in U for j in range(n)], [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(rings) for j in range(n)], col, [a * (1 - u) ** 1.7 for u in U for j in range(n)])
def band_(s, pts, w, col, al, cam, kind="soft"):
    """a line with soft edges through points; w and al may be lists"""
    N = len(pts); P, A = [], []; W = w if isinstance(w, (list, tuple)) else [w] * N; L = al if isinstance(al, (list, tuple)) else [al] * N
    for j, p in enumerate(pts): d = pts[min(j + 1, N - 1)] - pts[max(j - 1, 0)]; o = d.cross(cam - p); o = o.normalized() if o.length > 1e-6 else Vector((0, 0, 1)); P += [tuple(p + o * W[j]), tuple(p), tuple(p - o * W[j])]; A += [0, L[j], 0]
    s.put(kind, P, [(3 * j + a, 3 * j + a + 1, 3 * j + a + 4, 3 * j + a + 3) for j in range(N - 1) for a in (0, 1)], col, A)
def life(t, D, a=.15, b=.3): return ss(t / a) * (1 - ss((t - D + b) / b))
def place_of(CAST, a): c = CAST[a[0]]; return {"L": c.hw[0], "R": c.hw[1], "head": c.headP, "feet": c.root.translation, "chest": c.CH @ Vector((0, 0, .06))}[a[1]].copy()
def f_mist(s, e, t, tr, R, at, K, cam, right, upv, vd, _):
    n = e.get("n", 16); b = e.get("box", (6, 3)); c = e.get("at") or (cam.x + vd.x * 5, cam.y + vd.y * 5, 0); U = R.uniform(-1, 1, (n, 2)); W = R.uniform(0, 1, (n, 3)); pu = e.get("push")
    for q in range(n):
        x = c[0] - b[0] + ((U[q][0] + 1) * b[0] + tr * .16 * (.5 + W[q][0])) % (2 * b[0]); y = c[1] + U[q][1] * b[1]; r = (.5 + .6 * W[q][1]) * K; a = e.get("a", .16) * (.6 + .4 * math.sin(tr * .7 + q)); z = .16 + .22 * W[q][2]
        if pu and tr > pu[0]: u = tr - pu[0]; d = Vector((x - pu[1], y - pu[2], 0)); L = max(d.length, .2); m = 2.6 * (1 - math.exp(-u * 3.2)) / (1 + .25 * L); x += d.x / L * m; y += d.y / L * m; r *= 1 + .5 * ss(u); a *= 1 - .55 * ss(u / .7)
        p = Vector((x, y, z)); near = clamp(((p - cam).length - 1.0) / 1.2); near > 0 and disc(s, p, r, Vector((right.x, right.y, 0)), Vector((0, 0, .45)), e.get("col", "#b9c2ee"), a * near)
def f_drops(s, e, t, tr, R, at, K, cam, right, upv, vd, _):
    for q in range(e.get("n", 18)):
        a = R.uniform(0, 2 * PI); v = Vector((math.cos(a) * R.uniform(.5, 1.6), math.sin(a) * R.uniform(.5, 1.6), R.uniform(1.2, 3.0))) * math.sqrt(K); p = Vector(at) + v * t + Vector((0, 0, -4.9 * t * t)); r = R.uniform(.008, .020) * K
        if p.z > 0 and t < e.get("dur", 1.2): d = (v + Vector((0, 0, -9.8 * t))).normalized(); s.streak("soft", p - d * r * 3.2, p + d * r * 2., r, e.get("col", "#cfe0ff"), cam, .9)
def ring_(s, c, r, w, col, a, n=56): s.put("soft", [(c[0] + math.cos(2 * PI * j / n) * q, c[1] + math.sin(2 * PI * j / n) * q, c[2]) for q in (max(0, r - w), r, r + w) for j in range(n)], [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in (0, 1) for j in range(n)], col, [0.] * n + [a] * n + [0.] * n)
def f_ripple(s, e, t, tr, R, at, K, *_):
    D = e.get("dur", 1.2); ev = e.get("every", .28)
    for q in range(e.get("n", 4)):
        u = (t - q * ev) / D
        if 0 < u < 1: ring_(s, (at[0], at[1], at[2] + .012 + .001 * q), .75 * K * u ** .8, .022 * K, e.get("col", "#cfdcff"), .55 * (1 - u))
def f_smoke(s, e, t, tr, R, at, K, cam, right, upv, vd, CAST):
    D = e.get("dur", 9)
    if t > D: return
    c = CAST[e["who"]]; n = e.get("n", 26); T = .95; pu = e.get("pull"); goal = c.hw[0]; col = e.get("col", INDIGO)
    for q in range(n):
        u = ((t / T) + q / n) % 1.; age = u * T; born = tr - age
        if born < e.get("t", 0) - .001 and e.get("t", 0) >= 0: continue
        p0 = c.at(max(0, born * 30))[0].translation; k = random.Random(q * 31 + int(t / T + q / n) * 7); p = p0 + Vector((k.uniform(-.25, .25), k.uniform(-.28, .28), .06 + .20 * u + k.uniform(0, .10))); r = K * (.16 + .30 * u); a = e.get("a", .42) * ss(u / .12) * (1 - u) ** .8
        if pu and tr > pu[0]: g = ss((tr - pu[0] - .35 * k.random()) / pu[1]); p = p.lerp(goal, g ** 1.4); r *= 1 - .88 * g; a *= 1 - ss((g - .85) / .15)
        disc(s, p, r, right, upv, col if q % 3 else e.get("col2", "#6a3fd0"), a)
def f_inflow(s, e, t, tr, R, at, K, cam, right, upv, vd, _):
    D = e.get("dur", 1.2)
    if t > D: return
    C = Vector(at); r0 = e.get("r", 1.1); n = e.get("n", 26)
    for q in range(n):
        T = R.uniform(.35, .75); o = R.uniform(0, 1); u = (t / T + o) % 1.; a, z = R.uniform(0, 2 * PI), R.uniform(-.7, .9); f = lambda v: C + Vector((math.cos(a + 2.6 * v), math.sin(a + 2.6 * v), z * .8)) * r0 * (1 - v) ** 1.5; p, m = f(u), f(max(0, u - .10)); near = (p - cam).length; near > .5 and s.streak("glow" if q % 2 else "soft", m, p, .008 * K, e.get("col", (VIOLET, MAGENTA)[q % 2]), cam, .9 * life(t, D) * ss(u / .2))
def f_vortex(s, e, t, tr, R, at, K, cam, *_):
    D = e.get("dur", 2.)
    if t > D: return
    r1 = e.get("r", 1.1); sp = e.get("sp", 5.); al = e.get("a", .6) * life(t, D, .3, .4)
    for q in range(5): pts = []; a0 = 2 * PI * q / 5 + tr * sp; m = 16; [pts.append(Vector((at[0] + math.cos(a0 - i / m * 2.4) * r1 * (.16 + .84 * i / m), at[1] + math.sin(a0 - i / m * 2.4) * r1 * (.16 + .84 * i / m) * .9, .02 + .002 * q))) for i in range(m + 1)]; P, A = [], []; [(P.extend([(p.x + (p.x - at[0]) * w, p.y + (p.y - at[1]) * w, p.z) for w in (-.10, 0, .10)]), A.extend([0, al * (1 - i / m) * ss(i / 3 + .3), 0])) for i, p in enumerate(pts)]; s.put("soft", P, [(3 * j + a, 3 * j + a + 1, 3 * j + a + 4, 3 * j + a + 3) for j in range(m) for a in (0, 1)], e.get("col", VIOLET), A)
def zig(a, b, R, k, n=9): d = b - a; o = d.orthogonal().normalized(); w = d.cross(o).normalized(); return [a.lerp(b, i / n) + (o * R.normal(0, 1) + w * R.normal(0, 1)) * k * d.length * math.sin(PI * i / n) for i in range(n + 1)]
def f_bolts(s, e, t, tr, R, at, K, cam, right, upv, vd, CAST):
    D = e.get("dur", .8)
    if t > D: return
    b = e["b"]; b = place_of(CAST, b) if isinstance(b[0], str) else Vector(b); S = np.random.default_rng(int(tr * 18) * 13 + e.get("seed", 0) + 3)
    for q in range(e.get("n", 3)):
        if S.random() < .25: continue
        a = e.get("a"); r = e.get("r", .8); a = place_of(CAST, a) if a and isinstance(a[0], str) else Vector(a) if a else b + Vector((S.normal(), S.normal() * .6, S.normal() * .8)).normalized() * r * S.uniform(.6, 1.); a.z = max(.03, a.z); z = zig(b, a, S, .07) if e.get("out") else zig(a, b, S, .07); w = e.get("w", .010) * K; col = e.get("col", MAGENTA); band_(s, z, w * 3.2, col, .55, cam); [s.streak("glow", p, o, w * .42, col, cam) for p, o in zip(z, z[1:])]
def f_wave(s, e, t, tr, R, at, K, cam, *_):
    D = e.get("dur", .9); u = t / D
    if u > 1: return
    r = e.get("r", 5.) * (1 - (1 - u) ** 2.2); a = e.get("a", .85) * (1 - u) ** 1.2; c = (at[0], at[1], .016); col = e.get("col", GOLD); ring_(s, c, r, .16 + .5 * u, col, a, 72); ring_(s, (c[0], c[1], .020), r * .78, .10 + .2 * u, "#fff0b8", a * .6, 72); n = 40; [s.put("soft", [(c[0] + math.cos(q) * x + y * -math.sin(q), c[1] + math.sin(q) * x + y * math.cos(q), .018) for x, y in ((r * .25, 0), (r * .8, .018), (r * 1.02, 0), (r * .8, -.018))], [(0, 1, 2, 3)], col, a * .7) for q in (R.uniform(0, 2 * PI) for _ in range(26))]
def f_embers2(s, e, t, tr, R, at, K, cam, right, upv, vd, _):
    D = e.get("dur", 1.2); v0 = e.get("v", 2.2)
    for q in range(e.get("n", 40)):
        d = R.uniform(0, e.get("spread", .2)); T = R.uniform(.5, 1.) * D; u = t - d; a = R.uniform(0, 2 * PI); v = Vector((math.cos(a), math.sin(a) * .8, R.uniform(.15, 1.1))) * v0 * R.uniform(.4, 1.)
        if 0 < u < T: f = lambda x: Vector(at) + v * (1 - math.exp(-2.2 * x)) / 2.2 + Vector((0, 0, .35 * x * x)); p = f(u); (p - cam).length > .7 and s.streak("glow", f(max(0, u - .035)), p, .009 * K * (1 - u / T), (e.get("col", GOLD), "#ff9a2a", "#fff2c0")[q % 3], cam)
def f_ribbons(s, e, t, tr, R, at, K, cam, right, upv, vd, CAST):
    D = e.get("dur", 2.)
    if t > D: return
    c = CAST[e["who"]]; O = c.root.translation; h = Vector(c.root @ Vector(c.p["hip"])); al = e.get("a", .6) * life(t, D)
    for q in range(4):
        u = (t * 1.1 + q / 4) % 1.; a0 = q * 1.7 + t * 3.4; m = 12; pts = [Vector((mix(O.x, h.x, .6) + math.cos(a0 + i * .20) * (.30 + .10 * i / m) * K * (1 + .5 * u), mix(O.y, h.y, .6) + math.sin(a0 + i * .20) * .30 * K * (1 + .5 * u), .08 + 1.9 * u * .8 + .035 * i)) for i in range(m + 1)]; band_(s, pts, [.030 * math.sin(PI * i / m) + .002 for i in range(m + 1)], e.get("col", GOLD), al * math.sin(PI * u), cam)
def f_after(s, e, t, tr, R, at, K, cam, right, upv, vd, CAST):
    D = e.get("dur", .7)
    if t > D: return
    c = CAST[e["who"]]; q = c.at(max(0, (e["t"] + min(t, D) * e.get("live", .6)) * 30)); q0 = c.at(max(0, e["t"] * 30)); J = c.bones(*q)["J"]; S = J[2]; v = e.get("v", (-3, 0)); o = q0[0].translation - q[0].translation + Vector((v[0], v[1], 0)) * t; al = e.get("a", .75) * (1 - ss((t - D * .45) / (D * .55))) * ss(t / .05); col = e.get("col", GOLD); w = lambda p: S @ Vector(p) + o; hip = w((J[3] @ Vector((0, 0, 0)))); nk = w(J[4]); L = [[w(p) for p in l] for l in (*J[0], *J[1])]
    for pts, r in ((L[0], .085), (L[1], .085), (L[2], .075), (L[3], .075), ([hip, hip.lerp(nk, .5), nk], .145)): P = [pts[0].lerp(pts[1], i / 4) for i in range(4)] + [pts[1].lerp(pts[2], i / 4) for i in range(5)]; band_(s, P, r * 1.5 * c.k, col, al, cam); band_(s, P, r * .5 * c.k, "#fff3c4", al * .8, cam)
    hd = nk + (nk - hip).normalized() * .27 * c.k; disc(s, hd, .30 * c.k, right, upv, col, al, 20, 5); n = 28; r = .215 * c.k; band_(s, [hd + right * math.cos(2 * PI * j / n) * r + upv * math.sin(2 * PI * j / n) * r for j in range(n + 1)], .03, "#fff3c4", al, cam)
def f_trail2(s, e, t, tr, R, at, K, cam, right, upv, vd, CAST):
    D = e.get("dur", 9)
    if t > D: return
    c = CAST[e["who"]]; N = 12; Q = [c.at(max(0, (tr - .022 * j) * 30)) for j in range(N)]; J = [c.bones(*q)["J"] for q in Q]; [band_(s, [j[2] @ j[0][i][2] for j in J], [.045 * K * (1 - j / N) for j in range(N)], e.get("col", GOLD), [e.get("a", .6) * life(t, D) * (1 - j / (N - 1)) ** 1.3 for j in range(N)], cam) for i in (0, 1)]
def f_drift(s, e, t, tr, R, at, K, cam, right, upv, vd, _):
    n = e.get("n", 40); b = e.get("box", (4, 3, 2.5)); c = e.get("at") if e.get("at", (0, 0, 0)) != (0, 0, 0) else tuple(cam + vd * 3.5); U = R.uniform(0, 1, (n, 4)); sp = e.get("sp", .35)
    for q in range(n):
        x = c[0] - b[0] + (U[q][0] * 2 * b[0] + tr * sp * (.6 + .8 * U[q][3])) % (2 * b[0]); p = Vector((x, c[1] + (U[q][1] * 2 - 1) * b[1], c[2] + (U[q][2] * 2 - 1) * b[2] + .12 * math.sin(tr * 1.1 + q))); L_ = (p - cam).length
        if L_ > .7 and p.z > .02: r = (.004 + .008 * U[q][3]) * K; s.put("soft", [tuple(p + right * r), tuple(p + upv * r), tuple(p - right * r), tuple(p - upv * r)], [(0, 1, 2, 3)], e.get("col", "#dfe6ff"), .55 * min(1, (L_ - .7) / .6))
for f in (f_mist, f_drops, f_ripple, f_smoke, f_inflow, f_vortex, f_bolts, f_wave, f_embers2, f_ribbons, f_after, f_trail2, f_drift): setattr(Fx, f.__name__, f)

# ------------------------------------------------------------------ what the scene fields do
OWN, G_ = [], {}
SHIRT = dict(G=("#6430bd", "1"), P=("#4a2296", "7"), R=("#7c1420", "9"), B=("#7c1420", "4"))
def own(o, mat=None):
    if isinstance(o, bpy.types.Mesh): o = bpy.data.objects.new("own", o); bpy.context.scene.collection.objects.link(o)
    if mat: o.data.materials.clear(); o.data.materials.append(mat)
    o.visible_shadow = False; o.hide_render = True; OWN.append(o); return o
def redo(me, P, F): me.clear_geometry(); me.from_pydata([tuple(p) for p in P], [], F); me.polygons.foreach_set("use_smooth", [True] * len(F)); me.update()
def lightmat(nm, col, k): m = SP.ink(nm, col); m.use_backface_culling = False; m.node_tree.nodes["E"].inputs[1].default_value = k; return m
SEG = {"0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd", "6": "afgedc", "7": "abc", "8": "abcdefg", "9": "abcdfg"}
def digits(t, h):
    """numbers of a scoreboard as flat bars: points (x, z) middle at 0"""
    w = h * .52; b = h * .115; X = 0; Q = []
    for ch in t:
        if ch in ":.": s_ = h * .07; [Q.append((X + s_, z, s_, s_)) for z in ((h * .18, -h * .18) if ch == ":" else (-h / 2 + s_,))]; X += h * .28; continue
        for q in SEG[ch]: cx, cz, a, c = dict(a=(w / 2, h / 2, w / 2 - b * .3, b / 2), g=(w / 2, 0, w / 2 - b * .3, b / 2), d=(w / 2, -h / 2, w / 2 - b * .3, b / 2), f=(0, h / 4, b / 2, h / 4 - b * .3), b=(w, h / 4, b / 2, h / 4 - b * .3), e=(0, -h / 4, b / 2, h / 4 - b * .3), c=(w, -h / 4, b / 2, h / 4 - b * .3))[q]; Q.append((X + cx, cz, a, c))
        X += w + h * .24
    X -= h * .24; P, F = [], []
    for x, z, a, c in Q: i = len(P); P += [(x - a - X / 2, 0, z - c), (x + a - X / 2, 0, z - c), (x + a - X / 2, 0, z + c), (x - a - X / 2, 0, z + c)]; F.append((i, i + 1, i + 2, i + 3))
    return P, F
def skinned(c, nm, P, F, W, mat):
    me = bpy.data.meshes.new(nm); me.from_pydata([tuple(p) for p in P], [], F); me.polygons.foreach_set("use_smooth", [True] * len(F)); me.update(); o = own(me, mat)
    for k, w in W.items():
        ix = np.nonzero(w > .004)[0]
        if len(ix): g = o.vertex_groups.new(name=k); [g.add([int(i)], float(w[i]), "REPLACE") for i in ix]
    q = o.modifiers.new("arm", "ARMATURE"); q.object = c.arm; q.use_deform_preserve_volume = True; return o
def shirt(n, c):
    """a jersey cut out of his own body, a little larger, with a light seam and a number on both sides"""
    P, F, W = SP.body(c.K["build"]); T = W["pelvis"] + W["spine"] + W["chest"]; me = c.body.data; N = np.empty(len(P) * 3, np.float32); me.vertices.foreach_get("normal", N); N = N.reshape(-1, 3); H = SP.HIPZ; z = P[:, 2]; col, num = SHIRT[n]; O = []
    def cut(ok, grow, mat, flip=False):
        i, j, u, ids = clip(F, ok); S = P + N * grow; v = u[:, 0]; O.append(skinned(c, "shirt", S[i] * (1 - u) + S[j] * u, [f[::-1] for f in ids] if flip else ids, {k: w[i] * (1 - v) + w[j] * v for k, w in W.items()}, mat))
    y = np.abs(P[:, 1]); on = np.minimum.reduce([z - H + .055, H + SP.SPINE - .004 - z, (T - .30) * .2, np.maximum.reduce([H + .40 - z, y - .040 - .5 * (z - H - .40), -P[:, 0]])]); m = SP.skin("shirt_" + n, col, .9); light = SP.skin("seam_" + n, "#fff0c8" if n in "GP" else "#ffb0a0", .9)
    cut(on, .018, m); cut(on, .040, c.ink, True); cut(np.minimum(on, H - .022 - z), .0215, light); tree = BVHTree.FromPolygons([tuple(p) for p in P + N * .021], F); Q, G = digits(num, .150); V, K, R = [], [], []
    for sd in (1, -1):
        for f in G:   # every bar in small pieces, so that it lies on the round chest
            a, b = Vector(Q[f[0]]), Vector(Q[f[2]]); nx, nz = max(1, round((b.x - a.x) / .012)), max(1, round((b.z - a.z) / .012)); i0 = len(V); good = True
            for i in range(nx + 1):
                for j in range(nz + 1): yy, zz = mix(a.x, b.x, i / nx) * -sd * -1, H + .285 + mix(a.z, b.z, j / nz); h = tree.ray_cast(Vector((sd, yy, zz)), Vector((-sd, 0, 0)))[0]; good = good and h is not None; V.append(tuple((h or Vector((0, yy, zz))) + Vector((sd * .003, 0, 0)))); R.append(int(np.argmin(np.linalg.norm(P - np.array((h or Vector((0, yy, zz)))), axis=1))))
            if good: K += [(i0 + i * (nz + 1) + j, i0 + (i + 1) * (nz + 1) + j, i0 + (i + 1) * (nz + 1) + j + 1, i0 + i * (nz + 1) + j + 1) for i in range(nx) for j in range(nz)]
    O.append(skinned(c, "number", V, K, {k: w[R] for k, w in W.items()}, light)); return O
def init(CAST):
    G_.update(ok=1, fing={}, shirt={}, mouth={}, seen={}); C = bpy.context.scene.collection
    for n, c in CAST.items():
        if "brow0" in c.ob: m = c.ob["brow0"].data.materials[0].copy(); [c.ob[f"brow{i}"].data.materials.__setitem__(0, m) for i in (0, 1)]
        for h in "LR": G_["fing"][n, h] = (own(bpy.data.meshes.new("fing"), c.headm), own(bpy.data.meshes.new("fingink"), c.ink))
        G_["mouth"][n] = own(bpy.data.meshes.new("mouth"), lightmat("mouth_" + n, "#1a0b14", 1.))
        if n in SHIRT: G_["shirt"][n] = shirt(n, c)
    y = SP.SHY + SP.UA + SP.FA - .050; z = SP.HIPZ + SP.SHZ
    for k, new, cols in (("band", False, ("#c98a1c", "#e8b448")), ("newband", True, ("#f2a81e", "#ffd766"))):
        for q in (0, 1):
            P, F = [], []
            for p, f, c in bandgeo(new):
                if c == q: i = len(P); P += [(a[0], y + a[1], z + a[2]) for a in p]; F += [tuple(i + j for j in g) for g in f]
            me = bpy.data.meshes.new(k); redo(me, P, F); G_[k, q] = own(me, SP.skin(f"{k}{q}", cols[q], .9)); G_[k, q].visible_shadow = True
    P, F = tube([(0.066 * math.cos(a), y, z + .066 * math.sin(a)) for a in np.linspace(0, 2 * PI, 41)], .001, 4); P = []; n = 40; [P.extend([(.0755 * math.cos(2 * PI * i / n), y + s * .037, z + .0755 * math.sin(2 * PI * i / n)) for s in (-1, 1)]) for i in range(n)]; me = bpy.data.meshes.new("bandink"); redo(me, P, [(2 * i, 2 * ((i + 1) % n), 2 * ((i + 1) % n) + 1, 2 * i + 1) for i in range(n)]); G_["bandink"] = own(me, SP.ink("band")); G_["bandink"]["flip"] = 1
    G_["net"] = own(bpy.data.meshes.new("net"), SP.skin("net", "#f4f0e4", .9)); amber, red = lightmat("amber", "#ffb03a", 2.6), lightmat("redled", "#ff4a38", 2.6)
    for k, m in (("home", amber), ("away", amber), ("clock", red)): G_[k] = own(bpy.data.meshes.new(k), m)
    for i in range(3): d = bpy.data.lights.new("own", "POINT"); d.energy = 0; d.shadow_soft_size = .35; o = bpy.data.objects.new("own", d); C.objects.link(o); G_[f"lamp{i}"] = own(o)
CLOCK = [(17.18, 20.), (21.476, 15.7), (22.909, 14.8), (25.056, 14.5), (34.361, 5.2), (38.657, 1.6), (40.8, .5), (41.40, .2), (42.10, 0.)]
def clock(t):
    v = CLOCK[0][1]
    for (a, x), (b, y) in zip(CLOCK, CLOCK[1:]): v = y if t >= b else mix(x, y, (t - a) / (b - a)) if t > a else v
    return v
def netgeo(t, hits):
    """the net at second t: hangs, or was hit at s: it is pulled down, whips up and swings out"""
    e = y = b = 0.
    for s, k in hits:
        if t >= s: u = t - s; e += k * math.exp(-u * 3.4) * math.sin(u * 15.); b += k * math.exp(-((u - .05) / .07) ** 2)
    P, F = [], []; m, L = 12, 6
    def pt(i, l): u = l / L; a = 2 * PI * (i + .5 * (l % 2)) / m; r = mix(RIMR * .96, .115, u ** .8) + b * .05 * math.sin(PI * u) - .05 * e * u + .02 * u * abs(e); z = -.44 * u * (1 - .42 * max(0, -e)) * (1 + .22 * max(0, e)); return Vector((RIM.x + r * math.cos(a) + .05 * e * u * u, r * math.sin(a), RIM.z + z))
    for i in range(m):
        for d in (0, 1):
            pts = []; j = i
            for l in range(L + 1): pts.append(pt(j, l)); j = j + (1 if l % 2 else 0) if d else j - (0 if l % 2 else 1)
            p, f = tube(pts, .0075, 4); n = len(P); P += p; F += [tuple(n + q for q in g) for g in f]
    return P, F
def hand_frame(c, i):
    """palm point, along the fingers, out of the palm, to the thumb"""
    W = c.bones(c.root, c.p, c.m); k = "hand" + "LR"[i]; M = (W[k] @ c.inv[k]).to_3x3(); y = 1 - 2 * i; return W[k].translation, (M @ Vector((0, y, 0))).normalized(), (M @ Vector((0, 0, -1))).normalized(), (M @ Vector((1, 0, 0))).normalized()
def fingers(c, i, ks, C, k):
    """five fingers of one hand. C: middle of a ball under the palm or None"""
    w, d, n, th = hand_frame(c, i); palm = w + d * .055 * k; P, F, Q, G = [], [], [], []; on = 0.
    if C is not None: u = palm - C; on = 1 - clamp((u.length - (RB + .055) * 1.) / .10)
    for j, (off, ln, fan) in enumerate(((.040, .95, .20), (.014, 1.05, .05), (-.014, 1., -.08), (-.040, .84, -.24), (.045, .66, .95))):
        thumb = j == 4; q = ks[j] if j < 4 else ks[0] * .6; seg = .108 * ln * k / 6; p = palm + th * off * k + d * (.030 if not thumb else -.020) * k; di = (d * math.cos(fan) + th * math.sin(fan)).normalized(); free = [p]; an = 0.
        for h in range(6): an += q * 2.9 / 6; free.append(free[-1] + (di * math.cos(an) + n * math.sin(an)) * seg)
        if on > 0:
            u0 = (p - C).normalized(); t = di - u0 * di.dot(u0); t = t.normalized() if t.length > .05 else u0.orthogonal(); rr = RB + .020 * k; ball = [C + (u0 * math.cos(h * seg / rr) + t * math.sin(h * seg / rr)) * rr for h in range(7)]; free = [a.lerp(b, on) for a, b in zip(free, ball)]
        for X, Y, r in ((P, F, .0205), (Q, G, .0300)): V, f = tube(free, [r * k * (1 - .03 * h) for h in range(7)], 9); m0 = len(X); X += V; Y += [tuple(m0 + a for a in (z if X is P else z[::-1])) for z in f]
    return P, F, Q, G
def ballplace(w, CAST):
    if not isinstance(w[0], str): return Vector(w[:3])
    c = CAST[w[0]]; h = w[1]; o = c.root.to_quaternion() @ (Vector(w[2]) * c.k) if len(w) > 2 else Vector(); a, b = c.hw
    if h == "both": return (a + b) / 2 + o
    i = "LR".index(h[-1]); p = c.hw[i]; g = (RB + .052 * c.k); return p + o + (Vector((0, 0, g)) if h[:2] == "on" else Vector((0, 0, -g)) if h[:5] == "under" else hand_frame(c, i)[1] * (g + .02))
def ballat(s, tr, CAST, kv):
    K = s["ball"]; i = max((j for j, q in enumerate(K) if q[0] <= tr), default=0); q = K[i]; p = ballplace(q[1], CAST); d = q[2] if len(q) > 2 else 0
    if i and d and tr < q[0] + d: u = (tr - q[0]) / d; h = q[3] if len(q) > 3 else 0.; p = ballplace(K[i - 1][1], CAST).lerp(p, u if h or d > .25 else ss(u)) + Vector((0, 0, 4 * h * u * (1 - u)))
    for a, b, n, h, per in s.get("dribble", ()):
        if a <= tr < b: t = ballplace((n, "under" + h), CAST); u = ((tr - a) / per) % 1.; p = Vector((t.x, t.y, t.z - (t.z - RB) * (1 - abs(2 * u - 1)) ** 1.35))
    ax = Vector(s.get("ballaxis", (0, 1, 0))).normalized(); return TR(p) @ Matrix.Rotation(2 * PI * kv(s.get("ballspin"), tr, 0.), 4, ax) @ RX(.5) @ RZ(.4)
def move(s, tr, T, CAST, kv):
    """called by the engine for every picture"""
    if not G_: init(CAST)
    for o in OWN: o.hide_render = True
    ab = s["f0"] / 30 + tr; st = s["set"]; fin = st == "final"; ch = kv(s.get("cheer"), tr, 0.)
    for o in SETS[st]:   # the row and the crowd
        m = o.parent if o.get("line") else o; nm = m.get("name") if m else None
        if nm == "row": o.hide_render = not s.get("row")
        elif nm and nm.startswith("crowd_"):
            o.hide_render = (nm == "crowd_up") != (ch > .04)
            if not o.get("line"): p = m["ph"]; o.matrix_world = TR((0, 0, .20 * ch * abs(math.sin(T * 7.4 + p * 1.05)) + .008 * math.sin(T * 1.6 + p)))
    me = G_["net"]; H = s.get("net") or (); key = (st, round(tr * 60) if any(-.02 < tr - h < 1.6 for h, _ in H) else -1); me.hide_render = False
    if G_["seen"].get("net") != key: G_["seen"]["net"] = key; redo(me.data, *netgeo(tr, H if key[1] >= 0 else ()))
    if fin:
        for k, t, x, z, h in (("home", "21" if ab >= 43.668 else "18", 1.85, 4.70, .44), ("away", "18", 3.35, 4.70, .44), ("clock", f"0:{math.ceil(clock(ab) * 10 - 1e-6) / 10:04.1f}", 2.6, 4.17, .40)):
            o = G_[k]; o.hide_render = False; o.matrix_world = TR((x, 4.575, z))
            if G_["seen"].get(k) != t: G_["seen"][k] = t; redo(o.data, *digits(t, h))
    if s.get("ball"): PL.THINGS["bball"].matrix_world = ballat(s, tr, CAST, kv)
    li = 0
    def shine(at, e, col):
        nonlocal li
        if e > .01 and li < 3: o = G_[f"lamp{li}"]; o.hide_render = False; o.location = at; o.data.energy = e; o.data.color = lin(col)[:3]; li += 1
    for n in s["act"]:
        c = CAST[n]; W = None
        if n in (s.get("jersey") or ()) and n in G_["shirt"]:
            for o in G_["shirt"][n]: o.hide_render = False
        for k, on in (("band", n in (s.get("band") or ())), ("newband", kv((s.get("newband") or {}).get(n), tr, 0.) > .5)):
            if on:
                W = W or c.bones(c.root, c.p, c.m); M = W["foreL"] @ c.inv["foreL"]; b = kv(s.get("bandglow"), tr, 0.) if k == "band" else 0.
                for q in (0, 1): o = G_[k, q]; o.hide_render = False; o.matrix_world = M; o.data.materials[0].node_tree.nodes["own"].outputs[0].default_value = (1.25 if k == "band" else .85) + 2.6 * b
        mo = (s.get("mouth") or {}).get(n)
        if mo:
            be, op = kv(mo, tr, (0., 0.)) if isinstance(mo, list) else mo; R = c.HR * 1.004; up, lo = [], []
            def on_(a, z): y = R * math.sin(a) * .98; x = math.sqrt(max(0, R * R - y * y - z * z)); return Vector((x, y, z))
            A = np.linspace(-.34, .34, 15); up = [on_(a, -.072 + be * .030 * ((a / .34) ** 2 - .35)) for a in A]; lo = [on_(a, -.072 + be * .030 * ((a / .34) ** 2 - .35) - .085 * op * (1 - (a / .34) ** 2) ** .6) for a in A]; P, F = tube(up, .0075, 6)
            if op > .03: p, f = tube(lo, .0075, 6); m = len(P); P += p; F += [tuple(m + q for q in g) for g in f]; m = len(P); P += [tuple(q * 1.004) for q in up] + [tuple(q * 1.004) for q in lo]; F += [(m + i, m + i + 1, m + 16 + i, m + 15 + i) for i in range(14)]
            o = G_["mouth"][n]; redo(o.data, P, F); o.matrix_world = c.HD; o.hide_render = False
        if "eye0" not in c.ob: continue
        e = kv((s.get("eyelight") or {}).get(n), tr, 0.); m = c.ob["eye0"].data.materials[0].node_tree.nodes["E"]; hc = VIOLET if n == "P" else "#ffb21e"; a, b = lin("#0d0a16")[:3], lin("#c27aff" if n == "P" else "#ffd23a")[:3]; m.inputs[0].default_value = (*(mix(x, y, clamp(e * 1.6)) for x, y in zip(a, b)), 1); m.inputs[1].default_value = 1 + 2.2 * e
        for i in (0, 1): c.ob[f"eye{i}"].matrix_world = c.ob[f"eye{i}"].matrix_world @ Matrix.Diagonal((1.2, 1.35, 1.35, 1)); c.ob[f"brow{i}"].matrix_world = TR((0, 0, .012 * c.k)) @ c.ob[f"brow{i}"].matrix_world @ Matrix.Diagonal((1.15, 1.15, 1.25, 1))
        if e > .02: shine(c.headP + (c.HD.to_3x3() @ Vector((1, 0, 0))).normalized() * .42 * c.k, 6. * e, hc)
    for g in s.get("glow") or (): at = g["at"]; at = place_of(CAST, at) + Vector((0, -.25, .12)) if isinstance(at[0], str) else Vector(at); shine(at, 60. * kv(g.get("k", 1.), tr, 0.), g.get("col", "#ffb52e"))
    for f in s.get("fingers") or ():
        c = CAST[f["who"]]; i = "LR".index(f["hand"]); k = f.get("k", .25); ks = [kv(q, tr, 0.) for q in k] if isinstance(k, (list, tuple)) and len(k) == 4 and (isinstance(k[0], (int, float)) or isinstance(k[0], list)) and not isinstance(k[0], tuple) else [kv(k, tr, 0.)] * 4
        C = PL.THINGS["bball"].matrix_world.translation if f.get("on") == "bball" and s.get("ball") else None; P, F, Q, G = fingers(c, i, ks, C, c.k); o, q = G_["fing"][f["who"], f["hand"]]; redo(o.data, P, F); redo(q.data, Q, G)
        for x in (o, q): x.matrix_world = Matrix(); x.hide_render = False
