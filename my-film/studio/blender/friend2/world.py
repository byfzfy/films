"""Places, things and effects of "Your Best Friend Just Cut Your Rope". FINISHED: the animators use it and do not change it (every change here draws all scenes again).
TWO PLACES, one cliff. x along the edge, y away from the drop, z up. The drop is at y < 0, the camera is mostly out there and looks to +y.
  cliff   snow ground at z 0, edge at y -.20.  Along the edge from left to right: Blue x -.1, the lip stone where the rope goes over x 0, the huge rock x 1.0 .. 3.7, Red x 4.5, Purple x 5.4.  Gold hangs at x 0, y -.42.  There is NO ledge in this place, only fog and a warm shine in it: nobody can give it away
  ledge   the same wall 5 m farther down: floor z 0, x -2.2 .. 1.8, y -1.45 .. -.05, wall behind it at y 0.  The edge is at z 5.0 (add EDGE_Z to every height of the cliff).  Lamp LAMP = (-.62, -.34), scraped marks on the wall at x -1.15
FIELDS a scene may carry (seconds of the scene; keys = [(s, value), ...], soft in between)
  crack=keys 0..1        ring of the crack round the rock, 1 = closed       sink=keys metres    the rock sinks       rocktime=s     the rock has been falling for s seconds when the scene begins (None = it stands). 1.145 = it strikes the wall
  strands=[(s, 3), (s, 2) ...]   strands of the rope at the blade, a strand bursts at that second. 0 = the rope is cut then           line=False  no rope on the cliff       gz=height of the end when Gold is not in the scene
  letgo=s                Red and Purple open their hands: their end falls into the snow        piece=keys (length, up, fly)   what Gold holds after the cut: length over his fist, up 1 .. -1 where it points, fly 1 = streams upwards
  knife=keys (bx, by, bz, ex, ey, ez)  knife in Blue's right fist: direction of the blade, direction of the edge, both in Blue's own directions (x forward, y to his left).  saw=keys metres   the blade lies in the rope, its handle that far to the left of the rope
  belt=1                 instead of knife=: the knife is in the belt on his right hip, both hands are free (or the direction of the blade: x forward, y to his left)        deep=keys metres    fog and shine of the cliff lie that much deeper
  onhook=s               from then on the lamp hangs on Blue's hook        lampsnow=keys 1..0   snow on the roof of the lamp          noloop=1  no loop round Gold's waist
  mouth={"G": keys (bend, open)}   bend 1 smile, -1 sad;  open 0..1.4       fingers=[dict(who, hand, on, k)]   on: "rope" "knife" "lamp" "hand" or a direction (x, y, z);  k = keys 0..1, 1 closed
  lamp: hold={"beacon": [(0, LAMPAT)]}, lit={"beacon": 1}   in his hand ("B", "hangL")
ALWAYS THERE, without a field: the empty brass hook on Blue's left hip, snow on both his knees and hands, the loop round Gold's waist
EFFECTS  storm  n, sp       snow that is blown from right to left            grit  t, at, n, dur      snow and crumbs that fall and never land            puff  t, at, size, n, dur, a       soft cloud of snow dust"""
import math, random
import bpy, numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
from stick_places import *
import stick_places as PL, stick_fx, stick_looks, stick_people, stick_build
from stick_looks import mood
Fx = stick_fx.Fx; BALL, TETRA = stick_fx.BALL, stick_fx.TETRA
EDGE_Z = 5.0; LIP = Vector((0, -.20, .27)); CUTP = Vector((0, -.262, .12)); HANG = (0., -.42); ROCK = Vector((2.35, .75, 2.36)); ROPEZ = -1.36
LAMP = (-.62, -.34); LAMPAT = (*LAMP, .44)
SNOW, SNOWD, ROCKC, WALLC, WARM = "#b9c8dc", "#8fa2bd", "#66738c", "#48546b", "#ffab4a"
GRADE = ("#8d9cc4", "#fff0dc", 1.04, .95)
LOOKS = dict(
    gale=mood("storm", low="#53617a", high="#232d42", sky=1.25, sun=.9, suncol="#b9ccf0", dir=(.45, .62, -.75), key=130, keycol="#a5b7da", rimc="#d4e2ff", rimk=70, rim=.7, fog="#4a5871", fogat=4., foglen=20., fogk=.86, mist=.10, lamps=1., flat=.52, tint="#e6ecf8", lit=1.6, exp=.75),
    galefar=mood("storm", low="#53617a", high="#232d42", sky=1.25, sun=1.0, suncol="#b9ccf0", dir=(.45, .62, -.75), key=300, keycol="#a5b7da", rimc="#d4e2ff", rimk=90, rim=.8, fog="#4a5871", fogat=12., foglen=26., fogk=.84, mist=.10, lamps=1., flat=.60, tint="#e6ecf8", lit=1.5, exp=.80),
    nook=mood("storm", low="#46546c", high="#20293c", sky=1.0, sun=.45, suncol="#b0c4ea", dir=(.45, .62, -.75), key=85, keycol="#93a8d2", rimc="#c4d6ff", rimk=55, rim=.6, fog="#3e4c64", fogat=5., foglen=18., fogk=.84, mist=.15, lamps=1., flat=.47, tint="#ece8ee", lit=1.6, exp=.75))
NOFLOOR.add("cliff")
G_, OWN = {}, []

# ------------------------------------------------------------------ shapes
def tube(pts, r, n=8):
    P = []; k = len(pts); pts = [Vector(p) for p in pts]; r = r if isinstance(r, (list, tuple)) else [r] * k; d0 = None
    for i, p in enumerate(pts):
        d = pts[min(k - 1, i + 1)] - pts[max(0, i - 1)]; d = d.normalized() if d.length > 1e-6 else Vector((0, 0, 1))
        u = d.cross(Vector((.13, .21, .97))) if d0 is None else d0 - d * d0.dot(d); u = u.normalized() if u.length > 1e-4 else d.orthogonal().normalized(); d0 = u; v = d.cross(u); P += [tuple(p + (u * math.cos(2 * PI * j / n) + v * math.sin(2 * PI * j / n)) * r[i]) for j in range(n)]
    return P, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(k - 1) for j in range(n)] + [tuple(range(n))[::-1], tuple((k - 1) * n + j for j in range(n))]
def join(L):
    P, F = [], []
    for p, f in L: m = len(P); P += p; F += [tuple(m + i for i in q) for q in f]
    return P, F
flip = lambda F: [f[::-1] for f in F]
def spread(pts, step=.045):
    """the same way with a point every few centimetres"""
    pts = [Vector(p) for p in pts]; O = [pts[0]]
    for a, b in zip(pts, pts[1:]): n = max(1, round((b - a).length / step)); O += [a.lerp(b, i / n) for i in range(1, n + 1)]
    return O
def soft(pts, n=2):
    for _ in range(n): pts = [pts[0]] + [a * .25 + b * .5 + c * .25 for a, b, c in zip(pts, pts[1:], pts[2:])] + [pts[-1]]
    return pts
def sheet(g, u, v, f, col, kind, n):
    """a surface given by f(U, V) -> x, y, z (arrays)"""
    U, V = np.meshgrid(np.linspace(*u, n[0]), np.linspace(*v, n[1]), indexing="ij"); P = np.stack(f(U, V), -1).reshape(-1, 3).astype(float); i = np.arange(n[0] * n[1]).reshape(n); q = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); I = q.ravel().astype(np.int32); T = np.full(len(q), 4, np.int32); N = normals(P, I, T)
    return g.put(P, N, I, T, np.concatenate([col(P, N), np.zeros((len(P), 1))], 1), kind)
LC = lambda h: np.array(lin(h)[:3])

# ------------------------------------------------------------------ the rock (one shape, used on both places)
def rockshape():
    g = Big(); g.rock((2.75, 2.35, 5.9), (0, 0, 0), ROCKC, seed=23, nu=54, rough=.30, edgy=1.5); P = g.P[0]; P[:, 2] = np.where(P[:, 2] < -2.2, -2.2 + (P[:, 2] + 2.2) * .05, P[:, 2]); s = 1 + .16 * np.clip((-P[:, 2] - .8) / 1.4, 0, 1); P[:, 0] *= s; P[:, 1] *= s; N = normals(P, g.I[0], g.T[0]); g.N[0] = N
    w = np.clip((N[:, 2] - .45 + .25 * noise(P * 2.2, 4)) / .18, 0, 1)[:, None]; k = (.86 + .24 * noise(P * 1.7, 9))[:, None]; g.C[0][:, :3] = (LC(ROCKC) * k) * (1 - w) + LC(SNOW) * w; return g, P, N
def ringpoint(a, z, out=.0):
    """point on the skin of the rock, in its own directions"""
    d = Vector((math.cos(a), math.sin(a), 0)); h = G_["bvh"].ray_cast(Vector((0, 0, z)) + d * 5, -d); return (h[0] if h[0] else d * 1.2 + Vector((0, 0, z))) + d * out
def rockmesh():
    if "bvh" in G_: return
    g, P, N = rockshape(); I, T = g.I[0], g.T[0]; s = np.concatenate([[0], np.cumsum(T)]); G_["bvh"] = BVHTree.FromPolygons([tuple(p) for p in P], [tuple(int(q) for q in I[s[i]:s[i + 1]]) for i in range(len(T))])
    G_["rockgeo"] = g; A = np.linspace(PI + .30, .42, 40); O = lambda L: [p + Vector((p.x, p.y, 0)).normalized() * .045 for p in L]; G_["ring"] = O(soft([ringpoint(a, ROPEZ + .05 * math.sin(3 * a), .03) for a in A], 2)); G_["turn"] = O(soft([ringpoint(a, ROPEZ + .075 + .05 * math.sin(3 * a), .03) for a in np.linspace(0, 2 * PI, 72)], 2))     # the rope goes round the back, from the left side to the right side, and once all the way round
    R0 = random.Random(5); G_["crackpts"] = [(a, ringpoint(math.radians(-50 + a), -1.74 + .07 * math.sin(a * .21) + R0.uniform(-.045, .045), .004)) for a in range(-184, 185, 4)]; up = [ringpoint(math.radians(-50 + 4 * math.sin(i * 1.3) + R0.uniform(-2, 2) - i * .6), -1.68 + i * .10, .004) for i in range(22)]; dn = [ringpoint(math.radians(24 + 4 * math.sin(i * 1.6) + i * 1.2), -1.70 + i * .10, .004) for i in range(13)]; G_["branch"] = (up, dn)
def rockat(u, sink=0., z=0.):
    """where the rock is, u seconds after it tore off. It strikes the wall at 1.145 s and jumps outwards"""
    C = ROCK + Vector((0, 0, z - sink))
    if u is None or u <= 0: return TR(C)
    e = ss((u - .06) / .80); T1 = 1.145; f = max(0., min(u, T1) - .20); p = Vector((mix(ROCK.x, .30, ss((u - .06) / .95)), mix(ROCK.y, -1.42, e), ROCK.z + z - sink - .06 * ss(u / .2) - 4.75 * f * f)); a = .10 * ss(u / .3) + 1.15 * ss((u - .15) / 1.) ; b = -.55 * e
    if u > T1: v = u - T1; p += Vector((-.4 * v, -7.2 * v, -6.2 * v - 4.9 * v * v)); a += 2.4 * v
    return TR(p) @ RX(a) @ RY(b)

# ------------------------------------------------------------------ wall, snow, fog
def wall(g, z0, z1, x=(-13, 15), seed=3, n=(150, 90)):
    def f(X, Z): Q = np.stack([X.ravel() * .55, Z.ravel() * .28, X.ravel() * 0], 1); a = noise(Q, seed, 4).reshape(X.shape); b = noise(Q * 3.1, seed + 4, 3).reshape(X.shape); near = np.exp(-(X / 2.6) ** 2); return X, .30 + .60 * np.abs(a) ** 1.0 * (1 - .75 * near) * np.sign(a) * -1 + .10 * np.abs(b) - .28 * near + .03, Z
    def col(P, N): k = (.92 + .40 * noise(P * np.array((1.3, 1.3, .5)), seed + 2))[:, None]; w = np.clip((N[:, 2] - .22 + .25 * noise(P * 2.5, 7)) / .20, 0, 1)[:, None]; return LC(WALLC) * k * (1 - w) + LC(SNOWD) * w
    U = sheet(g, x, (z0, z1), f, col, "rock", n)
def cornice(g, z, x=(-13, 15), seed=1, gap=None):
    R = random.Random(seed); q = x[0]
    while q < x[1]:
        w = R.uniform(.7, 1.3)
        if not (gap and gap[0] < q + w / 2 < gap[1]): g.rock((w * 1.35, .85, .34 + R.uniform(0, .12)), (q + w / 2, .20 + R.uniform(-.03, .05), z - .17), SNOW, "snow", seed=int(q * 31) % 997, nu=28, edgy=.0, rough=.10)
        q += w * .8
def lipstone(g, z=0.): g.rock((.34, .30, .52), (0, -.085, z + .02), "#59667e", seed=3, nu=18, edgy=.6, rough=.15); g.rock((.40, .26, .12), (-.02, .02, z + .24), SNOW, "snow", seed=8, nu=14, edgy=0)
def stump(g, z=0.):
    R = random.Random(2)
    for i in range(15): a = 2 * PI * i / 15; r = R.uniform(.55, .95); g.rock((.95, .85, .36 + R.uniform(0, .12)), (ROCK.x + math.cos(a) * 1.05 * r, ROCK.y + math.sin(a) * .88 * r, z + .02), "#3a4457", seed=60 + i, nu=12, edgy=.9)
    g.rock((2.0, 1.7, .34), (ROCK.x, ROCK.y, z + .02), "#333c4e", seed=80, nu=16, edgy=.9)
def scrapes(g, z0, z1, x=-1.15):
    """where Blue climbed: snow is gone, light scratches in pairs"""
    R = random.Random(9); z = z1; i = 0; H = random.Random(41)
    while z > z0:   # beside every step, on its outer side, a knob of stone for the hand: shots.b6_grip knows the same place   # a small step he kicked into the ice, snow still lies on it, and a slip of the boot under it
        s = 1 if i % 2 else -1; X = x + s * .16 + R.uniform(-.05, .05); w = R.uniform(.22, .34); g.rock((w, .26, .16), (X, .10, z), "#5d6c86", "rock", seed=i, nu=18, edgy=1.4, rough=.35); g.rock((w * .62, .16, .05), (X + R.uniform(-.03, .03), .06, z + .055), SNOWD, "snow", seed=i + 40, nu=18, edgy=0, rough=.35); g.rock((H.uniform(.19, .23), .32, .13), (X + (.22 if s > 0 else -.17), .03, z + .07), "#7f90ad", "rock", seed=i + 70, nu=18, edgy=1.2, rough=.25); z -= R.uniform(.34, .46); i += 1
def ribs(g, z0, z1, seed=6):
    """slabs of stone with snow on them and icicles: the wall is never a flat sheet. They stay clear of Gold and of the way Blue climbs"""
    R = random.Random(seed)
    for i in range(64):
        x = R.uniform(-7, 9); z = R.uniform(z0, z1 - .9); w = R.uniform(1.0, 2.8); y = .34; h = R.uniform(.7, 2.1)
        if -1.75 < x + w / 2 and x - w / 2 < .75: w = R.uniform(.5, .8); y = .38; h = R.uniform(.5, 1.)
        g.rock((w, .80, h), (x, y, z), shade(WALLC, R.uniform(.72, 1.1)), "rock", seed=200 + i, nu=22, edgy=1.8, rough=.30); i % 3 or g.rock((w * .52, .40, .13), (x, y - .06, z + h * .33), SNOWD, "snow", seed=300 + i, nu=20, edgy=0, rough=.25)
    for i in range(46):
        x = R.uniform(-7, 9)
        if not -.7 < x < .6: l = R.uniform(.18, .62); g.rod((x, -.10 + R.uniform(-.06, .06), z1 - .12), (x, -.10, z1 - .16 - l), .040, "#a9c0de", "tile", r2=.004, nu=8)
def fogdisc(at, sx, sz, col, a, flat=False, drift=.25, ph=0.):
    o = glow((0, 0, 0), 1, col, a); o.matrix_world = TR(at) @ (RX(PI / 2) if flat else Matrix()) @ Matrix.Diagonal((sx, 1, sz, 1)); moving(o, lambda m, T, ph=ph: TR((drift * math.sin(T * .35 + ph), 0, .05 * math.sin(T * .5 + ph * 2))) @ m); return o
def backdrop(z):
    """second wall far away, pale moon, dark towers in the snow"""
    g = Big(); [g.rock((w, 6, h), (x, y, z + h * .22), c, seed=s, nu=22, edgy=.8) for x, y, w, h, c, s in ((-13, 25, 14, 22, "#39455c", 31), (-2, 31, 16, 15, "#35415a", 32), (12, 28, 15, 27, "#39455c", 33), (25, 22, 14, 20, "#35415a", 34), (-24, 14, 12, 21, "#39455c", 35), (-27, -4, 9, 25, "#35415a", 36), (31, 2, 10, 24, "#39455c", 37))]; g.make("far", ink=0)
    o = glow((0, 0, 0), 9., "#a9bbda", .40); o.matrix_world = TR((-5.2, 40, z + 17)); o = glow((0, 0, 0), 2.5, "#dfe8f6", .95); o.matrix_world = TR((-5.2, 39.5, z + 17)); o = glow((0, 0, 0), 2.1, "#e6eefa", .95); o.matrix_world = TR((-5.2, 39, z + 17))
WIND["cliff"] = (-.85, .10); WIND["ledge"] = (-.45, .05)

@place("cliff")
def cliff():
    rockmesh(); g = Big(); wall(g, -13, -.12); g.make("wall", ink=0); g = Big(); ribs(g, -6.5, 0.); g.make("ribs", ink=.008)
    g = Big(); g.land((-14, 17), (-.16, 16), lambda X, Y: -.03 + .10 * noise(np.stack([X.ravel() * .5, Y.ravel() * .5, X.ravel() * 0], 1), 5).reshape(X.shape) * np.clip((Y - 2.2) / 2, 0, 1) + .07 * np.maximum(0, Y - 3) ** 1.3 - .05 * np.exp(-((Y + .16) / .10) ** 2), SNOW, "snow", (120, 90)); cornice(g, .02, gap=(-.5, .4)); g.rock((1.2, .75, .30), (-.05, .24, -.16), SNOW, "snow", seed=77, nu=18, edgy=0, rough=.1); g.make("snow", ink=0)
    g = Big(); lipstone(g); stump(g); [g.rock((s * 1.2, s, s * h), (x, y, s * .22), ROCKC, seed=i, nu=18, edgy=.7) for i, (x, y, s, h) in enumerate(((-3.6, 2.6, 1.3, .9), (-5.4, 4.8, 2.4, 1.3), (7.7, 3.2, 1.5, .9), (9.4, 5.2, 2.8, 1.2), (.4, 6.4, 1.6, .7), (4.6, 6.6, 2.1, 1.1)))]; g.make("stones", ink=.012)
    g = Big(); scrapes(g, -4.6, -.35); [g.rock((.20, .26, .05), (-1.15 + s * .13, .22 + .05 * s, -.012), "#7488a6", "snow", seed=5 + s, nu=12, edgy=0) for s in (-1, 1)]; [g.rock((.16, .22, .04), (-.95 + .22 * i, .55 + .10 * (i % 2), -.012), "#7488a6", "snow", seed=15 + i, nu=12, edgy=0) for i in range(4)]; g.make("marks", ink=0); backdrop(0)
    o = G_["rockgeo"].make("rock", ink=.016); o.matrix_world = TR(ROCK)
    # the fog in the drop. It hides everything below Gold's boots; one warm place shines in it (deep= pushes all of it further down)
    n0 = len(PL.MOVE["cliff"])
    for i, (y, z, sz, a) in enumerate(((-.62, -7.0, 2.6, .95), (-1.3, -6.9, 2.2, .9), (-2.4, -7.4, 2.4, .9), (-.35, -6.3, 1.9, .7))):
        for q in range(6): fogdisc((-11 + q * 4.6 + i * 1.1, y, z), 4.6, sz, ("#4d5c76", "#566580")[(i + q) % 2], a, ph=i * 2 + q)
    for i, (z, a) in enumerate(((-7.0, .97), (-6.3, .8), (-5.7, .55), (-5.25, .35))):
        for q in range(6): fogdisc((-9 + q * 3.8 + i * .7, -1.6 - .5 * (q % 2), z), 4.6, 4.0, ("#4d5c76", "#566580")[(i + q) % 2], a, True, ph=i + q * 1.7)
    for z, r, a, c in ((-4.86, 1.05, .42, "#e88a3c"), (-4.80, .50, .55, "#ffb45c"), (-4.78, .18, .80, "#ffdc9c")):fogdisc((LAMP[0] + .25, -.62, z), r, r, c, a, True, .02)
    for y, r, a, c in ((-.70, 1.05, .28, "#d98a4a"), (-.72, .45, .42, "#ffb45c"), (-.74, .16, .75, "#ffdc9c")):fogdisc((LAMP[0] + .25, y, -4.78), r, r * .8, c, a, False, .02)
    G_["fogs"] = [o for o, _, _ in PL.MOVE["cliff"][n0:]]; G_["foglight"] = lamp("POINT", (LAMP[0] + .25, -.75, -4.55), 26, WARM, size=.8)

@place("ledge")
def ledge():
    rockmesh(); g = Big(); wall(g, -8, EDGE_Z - .12); g.make("wall", ink=0); Z = EDGE_Z; g = Big(); ribs(g, -1.5, Z); g.make("ribs", ink=.008)
    g = Big(); R = random.Random(3)
    def top(X, Y): e = np.maximum(np.clip((np.abs(X + .2) - 1.75) / .45, 0, 1), np.clip((-Y - 1.12) / .33, 0, 1)); return -.012 - .30 * e ** 2.2 - .5 * (e >= 1)
    g.land((-2.45, 2.05), (-1.47, .35), top, SNOW, "snow", (70, 40)); [g.rock((R.uniform(.35, .7), .24, .16), (-2.1 + i * .33, -.03 + R.uniform(-.02, .03), .02), SNOW, "snow", seed=i, nu=26, edgy=0, rough=.10) for i in range(13) if abs(-2.1 + i * .33 - LAMP[0]) > .2]; g.make("floor", ink=0)
    g = Big(); [g.rock((R.uniform(.8, 1.2), 1.7, R.uniform(.55, 1.0)), (-1.9 + i * .52, -.55 + R.uniform(-.06, .06), -.62), WALLC, seed=100 + i, nu=18, edgy=.9) for i in range(8)]; [g.rock((R.uniform(.7, 1.), 1.2, 1.1), (-1.6 + i * .62, -.30, -1.25), "#414c62", seed=120 + i, nu=16, edgy=.9) for i in range(6)]; g.make("shelf", ink=.012)
    g = Big(); [g.rock((.15, .20, .035), (LAMP[0] + x, LAMP[1] + y, -.008), "#74879f", "snow", seed=i, nu=12, edgy=0) for i, (x, y) in enumerate(((-.42, -.05), (-.40, .16), (-.24, -.26), (-.20, .20), (-.66, -.02), (-.64, .18)))]; scrapes(g, .30, Z - .35); g.make("marks", ink=0); backdrop(Z)
    # the edge high above, the foot of the rock
    g = Big(); g.box((26, 5, .30), (1, 2.45, Z - .17), SNOWD, "snow", .10); cornice(g, Z + .02, gap=(-.5, .4)); g.rock((1.2, .75, .30), (-.05, .24, Z - .16), SNOW, "snow", seed=77, nu=18, edgy=0, rough=.1); g.make("snow", ink=0); g = Big(); lipstone(g, Z); stump(g, Z); g.make("stones", ink=.012)
    o = G_["rockgeo"].make("rock", ink=.016); o.matrix_world = TR(ROCK + Vector((0, 0, Z)))
    for i, (y, z, sz, a) in enumerate(((-1.7, -2.6, 1.7, .85), (-2.8, -3.0, 2.0, .9), (2.6, Z + .8, 1.6, .25))):
        for q in range(6): fogdisc((-11 + q * 4.6 + i * 1.1, y, z), 4.4, sz, ("#43516a", "#4d5c76")[(i + q) % 2], a, ph=i * 2 + q)
    for i, (z, a) in enumerate(((-3.4, .95), (-2.5, .7), (-1.7, .35))):
        for q in range(6): fogdisc((-9 + q * 3.8 + i * .7, -3.6, z), 4.6, 2.6, ("#43516a", "#4d5c76")[(i + q) % 2], a, True, ph=i + q * 1.7)

def t_beacon(g):
    """Blue's lamp. Origin = its ring, that is where a hand or the hook holds it; it stands .44 lower"""
    g.rod((0, 0, -.44), (0, 0, -.395), .115, "#8a5a24", "metal", nu=20); g.rod((0, 0, -.395), (0, 0, -.375), .100, "#c58a3a", "metal", nu=20); g.rod((0, 0, -.18), (0, 0, -.07), .125, "#8a5a24", "metal", r2=.030, nu=20); g.rod((0, 0, -.195), (0, 0, -.175), .118, "#c58a3a", "metal", nu=20); g.ball(.068, (0, 0, -.29), "#ffcf7a", "glow", (1, 1, 1.25), a=9.); g.ball(.088, (0, 0, -.285), "#ffb04a", "glow", (1, 1, .95), a=2.2)
    [g.rod((math.cos(a) * .098, math.sin(a) * .098, -.38), (math.cos(a) * .098, math.sin(a) * .098, -.185), .010, "#6d451a", "metal", nu=6) for a in (.4, 1.45, 2.49, 3.54, 4.59, 5.64)]; g.rope([(.052 * math.sin(2 * PI * i / 12), 0, -.030 - .046 * math.cos(2 * PI * i / 12)) for i in range(13)], .012, "#c58a3a", "metal", nu=6)
setattr(PL, "t_beacon", t_beacon)

# ------------------------------------------------------------------ effects
def f_storm(s, e, t, tr, R, at, K, cam, right, upv, vd, _):
    n = e.get("n", 150); sp = e.get("sp", 4.2); b = e.get("box", (4.5, 3.6, 4.5)); C = cam + vd * e.get("d", 4.2); U = R.uniform(0, 1, (n, 5)); dr = Vector((-1, .12, -.55)).normalized()
    for q in range(n):
        u = [(U[q][i] * 2 * b[i] + dr[i] * sp * (.75 + .5 * U[q][3]) * tr) % (2 * b[i]) - b[i] for i in range(3)]; p = C + Vector(u); p.z += .06 * math.sin(tr * 3 + q); d = (p - cam).length
        if d > 1.1:   # round flakes, a little drawn out along the wind
            r = (.004 + .008 * U[q][4]) * K; al = .80 * min(1, (d - 1.1) / .8); x = dr - vd * dr.dot(vd); x.normalize(); y = x.cross(vd); s.put("soft", [tuple(p + x * math.cos(2 * PI * j / 10) * r * 2.3 + y * math.sin(2 * PI * j / 10) * r) for j in range(10)], [tuple(range(10))], "#e8f0fc", al)
def f_grit(s, e, t, tr, R, at, K, cam, right, upv, vd, _):
    D = e.get("dur", 1.4); w = e.get("wide", .4)
    for q in range(e.get("n", 16)):
        u = t - R.uniform(0, D); v = (R.normal(0, .25), R.normal(-.25, .15), R.uniform(-.2, .3)); r = R.uniform(.010, .028) * K; o = (R.uniform(-w, w), R.uniform(-.05, .05), R.uniform(-.06, .06)); ax = Vector(R.normal(size=3))
        if not 0 < u < 1.3: continue
        p = [at[i] + o[i] + v[i] * u for i in range(3)]; p[2] -= 4.9 * u * u
        if (Vector(p) - cam).length > .5: s.lump(BALL if q % 3 else TETRA, p, (r, r, r * .8), ("#dce7f6", "#c4d3e8", "#5a6780")[q % 3], Matrix.Rotation(u * 6, 3, ax), .007)
def f_puff(s, e, t, tr, R, at, K, cam, right, upv, vd, _):
    """soft clouds of snow dust that open, drift with the wind and sink"""
    D = e.get("dur", 1.3)
    for q in range(e.get("n", 14)):
        a, v, r, T, h = R.uniform(0, 2 * PI), R.uniform(.3, 1.), R.uniform(.16, .36) * K, D * R.uniform(.55, 1.), R.uniform(0, .7); u = t / T
        if not 0 <= u < 1: continue
        d = (1 - (1 - u) ** 3) * v * K * .55; p = Vector((at[0] + math.cos(a) * d - .25 * t, at[1] + math.sin(a) * d * .5 - .05, at[2] + r * .35 + h * d * .5 - .12 * u * u)); r *= .45 + .75 * u; al = e.get("a", .13) * min(1, u * 12) * (1 - u) ** 1.3 * min(1, max(0, (p - cam).length - .8)); N, M = 18, 6
        s.put("soft", [tuple(p + (right * math.cos(2 * PI * j / N) + upv * math.sin(2 * PI * j / N) * .8) * r * i / M) for i in range(M + 1) for j in range(N)], [(i * N + j, i * N + (j + 1) % N, i * N + N + (j + 1) % N, i * N + N + j) for i in range(M) for j in range(N)], e.get("col", "#9fb4d2"), [al * (1 - ss(i / M)) for i in range(M + 1) for j in range(N)])
for f in (f_storm, f_grit, f_puff):setattr(Fx, f.__name__, f)

# ------------------------------------------------------------------ things that are worked out for every picture
def own(name, mat, shadow=False):
    o = bpy.data.objects.new(name, bpy.data.meshes.new(name)); bpy.context.scene.collection.objects.link(o); o.data.materials.append(mat); o.visible_shadow = shadow; o.hide_render = True; OWN.append(o); G_[name] = o; return o
def redo(o, P, F):
    me = o.data; me.clear_geometry(); me.from_pydata([tuple(p) for p in P], [], F); me.polygons.foreach_set("use_smooth", [True] * len(F)); me.update(); o.matrix_world = Matrix(); o.hide_render = False
def lumps(name, L, mat, inkmat, line=.016):
    """balls melted into one thing: [(place, sizes), ...], with an ink line"""
    B, F = stick_fx._ball(16, 10); a = join([([tuple(B[i][k] * z[k] + p[k] for k in range(3)) for i in range(len(B))], F) for p, z in L]); b = join([([tuple(B[i][k] * (z[k] + line) + p[k] for k in range(3)) for i in range(len(B))], flip(F)) for p, z in L]); o, q = own(name, mat, True), own(name + "_ink", inkmat); redo(o, *a); redo(q, *b); o.hide_render = q.hide_render = True
def show(name, M):
    for n in (name, name + "_ink"): G_[n].matrix_world = M; G_[n].hide_render = False
def init(CAST):
    G_["ok"] = 1; sk, ik_ = stick_people.skin, stick_people.ink; G_["ink"] = k = ik_("own"); dark = ik_("dark", "#0a0d16"); dark.use_backface_culling = False
    own("rope", sk("rope", "#d9a95c", .9), True); own("rope_ink", k); own("fresh", sk("fresh", "#fff0c8", .9)); own("crack", dark); own("loop", sk("loop", "#d9a95c", .9), True); own("loop_ink", k)
    snow = sk("snowbits", "#f3f8ff", .8); snow.node_tree.nodes["own"].outputs[0].default_value = 1.15; brass = sk("brass", "#ffc24d", .35); steel = sk("steel", "#dfe8f4", .3); steel.node_tree.nodes["own"].outputs[0].default_value = 1.2; grip = sk("griph", "#5b3420", .8)
    for i, sd in enumerate("LR"):
        y = 1 - 2 * i; A, B = stick_people.rest()["shin" + sd]; d = (B - A).normalized(); lumps("knee" + sd, [(A + d * .02 + Vector((.040, 0, 0)), (.046, .074, .080)), (A + d * .10 + Vector((.036, y * .022, 0)), (.034, .046, .062)), (A + d * .07 + Vector((.036, -y * .030, 0)), (.034, .038, .050))], snow, k)
        A, B = stick_people.rest()["leg" + sd]; d = (B - A).normalized(); lumps("thigh" + sd, [(B - d * .05 + Vector((.042, 0, 0)), (.040, .066, .078)), (B - d * .125 + Vector((.044, y * .024, 0)), (.030, .038, .044))], snow, k)
        h = stick_people.rest()["hand" + sd][0]; lumps("glove" + sd, [(h + Vector((.0, y * .020, .046)), (.052, .046, .030)), (h + Vector((-.030, y * .050, .036)), (.034, .032, .028)), (h + Vector((.022, -y * .030, .044)), (.032, .034, .026))], snow, k, .012)
    lumps("roof", [((0, 0, -.088), (.105, .105, .034)), ((.055, .02, -.110), (.072, .078, .032)), ((-.05, -.03, -.106), (.076, .070, .034))], snow, k, .012)
    # hook of brass: a ring on the belt and a big open J below it
    J = [Vector((0, 0, .035)), Vector((0, 0, -.02))] + [Vector((.036 - .036 * math.cos(a), 0, -.020 - .040 * math.sin(a))) for a in np.linspace(0, PI * 1.12, 10)]; P, F = join([tube(J, .0125, 8), tube([Vector((.0, .024 * math.sin(a), .046 + .024 * math.cos(a))) for a in np.linspace(0, 2 * PI, 14)], .010, 7)]); Q, H = join([tube(J, .024, 8), tube([Vector((.0, .024 * math.sin(a), .046 + .024 * math.cos(a))) for a in np.linspace(0, 2 * PI, 14)], .020, 7)]); redo(own("hook", brass, True), P, F); redo(own("hook_ink", k), Q, flip(H))
    def blade(g):   # x along the blade from the front of the handle, z = side of the edge
        X = np.linspace(-g, .37 + g, 14); P = []; w = lambda x: .088 * (1 - max(0, min(1, (x - .20) / .17)) ** 2.0) + .002
        for x in X: P += [(x, 0, w(x) + g), (x, .012 + g, .012), (x, 0, -.030 * (1 - max(0, min(1, (x - .24) / .13)) ** 2) - g), (x, -.012 - g, .012)]
        n = len(X); return P, flip([(i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j) for i in range(n - 1) for j in range(4)] + [(3, 2, 1, 0), tuple((n - 1) * 4 + j for j in range(4))])
    redo(own("blade", steel, True), *blade(0)); P, F = blade(.013); redo(own("blade_ink", k), P, flip(F)); H = [Vector((x, 0, .010)) for x in (-.150, -.140, -.07, -.01, .006)]; redo(own("handle", grip, True), *tube(H, [.020, .027, .024, .026, .022], 10)); P, F = tube(H, [.032, .039, .036, .038, .034], 10); redo(own("handle_ink", k), P, flip(F))
    G_["shine"] = o = cinema.disc((0, 0, 0), .85, "#ffa040", .26); bpy.context.scene.collection.objects.get(o.name) or bpy.context.scene.collection.objects.link(o); OWN.append(o); G_["shine2"] = o = cinema.disc((0, 0, 0), .36, "#ffd08a", .42); OWN.append(o)
    for n, c in CAST.items():
        if "brow0" in c.ob: m = c.ob["brow0"].data.materials[0].copy(); [c.ob[f"brow{i}"].data.materials.__setitem__(0, m) for i in (0, 1)]
        own("mouth" + n, dark)
        for h in "LR": own("fing" + n + h, c.headm); own("fing" + n + h + "_ink", c.ink)

def hand(c, i):
    """palm, along the hand, out of the palm"""
    k = "hand" + "LR"[i]; M = (c.W_[k] @ c.inv[k]).to_3x3(); y = 1 - 2 * i; J = c.W_["J"]; ha = J[2] @ J[1][i][2]; d = (M @ Vector((0, y, 0))).normalized(); return ha + d * .060 * c.k, d, (M @ Vector((0, 0, -1))).normalized()
def fist(c, i, a=None):
    """the middle of what this hand holds; a = direction of the thing"""
    p, d, n = hand(c, i)
    if a is not None: a = a.normalized(); n = n - a * n.dot(a); n = n.normalized() if n.length > .08 else d.cross(a).normalized()
    return p + n * .056 * c.k
def wrap(C, a, u, k, R0, ks, thumb):
    v = a.cross(u).normalized() * (-1 if thumb < 0 else 1); P, F, Q, G = [], [], [], []
    for j, (off, ln) in enumerate(((.054, .86), (.018, 1.), (-.018, .97), (-.054, .82), (-.045, .62))):
        q = ks[j] if j < 4 else ks[3]; w = v if j < 4 else -v; r = R0 * k; an = mix(.35, 3.5 * ln, q); seg = r * 3.5 * ln / 8; p = C + a * off * k + u * r + w * .02 * k; d0 = 0.; pts = [p]
        for h in range(8): d0 += an / 8; pts.append(pts[-1] + (w * math.cos(d0) - u * math.sin(d0)) * seg)
        for X, Y, rr in ((P, F, .0225), (Q, G, .0305)): V, f = tube(pts, [rr * k * (1 - .02 * h) for h in range(9)], 9); m0 = len(X); X += V; Y += [tuple(m0 + i for i in (z if X is P else z[::-1])) for z in f]
    return P, F, Q, G

class Rope:
    """three strands that wind round each other; bursts = [(index of the strand, seconds since it burst)] at one place of the rope"""
    def __init__(s): s.A, s.B, s.E = [], [], []
    def lay(s, pts, at=None, bursts=(), left=3, fresh=(0, 0), k=1.):
        pts = spread(pts); n = len(pts);
        if n < 2: return
        L = [0.]; [L.append(L[-1] + (b - a).length) for a, b in zip(pts, pts[1:])]; m = min(range(n), key=lambda i: (pts[i] - at).length) if at is not None else None; O = [[], [], []]; d0 = None; B = dict(bursts)
        for i, p in enumerate(pts):
            d = (pts[min(n - 1, i + 1)] - pts[max(0, i - 1)]).normalized(); u = d.orthogonal() if d0 is None else d0 - d * d0.dot(d); u = u.normalized() if u.length > 1e-4 else d.orthogonal().normalized(); d0 = u; v = d.cross(u); w = 0. if m is None else L[i] - L[m]; near = 1 - ss(abs(w) / .17) if m is not None else 0.
            for j in range(3):
                a = L[i] * 26 / k + 2 * PI * j / 3; o = (u * math.cos(a) + v * math.sin(a)) * (.0165 * k + .010 * near)
                if j in B: t = B[j]; g = ss(t / .07) * (1 + .25 * math.sin(t * 40) * math.exp(-t * 7)); out = (u * math.cos(2.1 * j + .6) + v * math.sin(2.1 * j + .6)); o = o + out * .115 * near ** 1.6 * g + d * (1 if w > 0 else -1) * .045 * near * g; O[j].append((p + o, w))
                else: O[j].append((p + o, None))
        for j in range(3):
            K = O[j]; parts = [[q for q, w in K if w < -.012], [q for q, w in K if w > .012]] if j in B else [[q for q, _ in K]]
            for q in parts:
                if len(q) > 1: s.A.append(tube(q, .0185 * k, 6)); s.B.append(tube(q, .0185 * k + .010, 6))
        for w, i, j in ((fresh[0], 0, 1), (fresh[1], -1, -2)):
            if w: d = (pts[i] - pts[j]).normalized(); s.E.append(tube([pts[i] - d * .004, pts[i] + d * .012], .036 * k, 10))
    def draw(s):
        if s.A: redo(G_["rope"], *join(s.A)); P, F = join(s.B); redo(G_["rope_ink"], P, flip(F))
        if s.E: redo(G_["fresh"], *join(s.E))
def hanging(a, b, L, floor=-99., n=14):
    """a rope of length L between two points"""
    d = (b - a).length; sag = math.sqrt(max(0., 3 / 8 * d * (L - d))) if L > d else 0.; O = []
    for i in range(n + 1): u = i / n; p = a.lerp(b, u) - Vector((0, 0, sag * 4 * u * (1 - u))); p.z = max(p.z, floor); O.append(p)
    return O
def loose(a, th0, th1, L, side, floor=-99., stiff=.5, n=22):
    """a free end that begins in direction th0 (radians over the horizon) and bends to th1"""
    p = Vector(a); O = [p.copy()]; h = 0.
    for i in range(n):
        th = mix(th0, th1, ss((i + 1) * L / n / stiff)); q = p + (side * math.cos(th) + Vector((0, 0, math.sin(th)))) * L / n
        if q.z < floor: h += .16; q = p + (Matrix.Rotation(h, 3, "Z") @ side) * L / n; q.z = floor
        p = q; O.append(p.copy())
    return O

def move(s, tr, T, CAST, kv):
    """called by the engine for every picture"""
    if "ok" not in G_: init(CAST)
    for o in OWN: o.hide_render = True
    st = s["set"]; Z = 0. if st == "cliff" else EDGE_Z; act = s["act"]; UP = Vector((0, 0, 1)); step = lambda K, d: next((v for t, v in reversed(K) if t <= tr), K[0][1]) if K else d
    for n in act: CAST[n].W_ = CAST[n].bones(CAST[n].root, CAST[n].p, CAST[n].m)
    if st == "cliff":
        dp = kv(s.get("deep"), tr, 0.); G_["foglight"].location.z = -4.55 - dp
        if dp:
            for o in G_["fogs"]: o.matrix_world = TR((0, 0, -dp)) @ o.matrix_world
    # ---- the rock and its crack
    u = None if s.get("rocktime") is None else s["rocktime"] + tr; M = rockat(u, kv(s.get("sink"), tr, 0.), Z); gone = (st == "ledge" and u is None) or (u is not None and M.translation.z < -9)
    for o in SETS[st]:
        if o.get("name") == "rock":
            if not o.get("line"): o.matrix_world = M
            o.hide_render = gone
    k = kv(s.get("crack"), tr, 0.)
    if k > .01 and not gone:
        A = [(a, p) for a, p in G_["crackpts"] if abs(a) <= 184 * k + 3]; L = [tube([p for _, p in A], [.060 * (.30 + .70 * min(1, (184 * k + 6 - abs(a)) / 50)) * (.7 + .5 * abs(math.sin(a * .37))) * (.6 + .6 * k) for a, _ in A], 6)]
        for B, q in ((G_["branch"][0], clamp(k * 1.5)), (G_["branch"][1], clamp((k - .35) * 1.6))):
            m = int(q * len(B)); m > 1 and L.append(tube(B[:m], [.034 * (1 - .8 * i / m) for i in range(m)], 6))
        redo(G_["crack"], *join(L)); G_["crack"].matrix_world = M
    # ---- the rope
    R = Rope(); G = CAST["G"] if "G" in act else None; S = s.get("strands") or [(0, 3)]; left = step(S, 3); tc = next((t for t, v in S if v == 0), None); cut = tc is not None and tr >= tc; bur = [(v, tr - t) for t, v in S if v < 3 and t <= tr]; ring = [M @ p for p in G_["ring"]]
    if len(S) and S[0][1] < 3 and not any(t < 0 for t, _ in S): bur += [(j, 9.) for j in range(S[0][1], 3) if j not in dict(bur)]; bur = [(j, 9. if j == S[0][1] else t) for j, t in bur]
    gc = None
    if G: J = G.W_["J"]; w = fist(G, 1); gc = fist(G, 1, (LIP - w) if st == "cliff" and not cut else UP); side = (G.root.to_3x3() @ Vector((1, 0, 0))); side = Vector((side.x, side.y, 0)).normalized()
    if st == "cliff" and s.get("line", True):
        LG = s.get("letgo"); pull_ = [CAST[n] for n in "RP" if n in act] if not (LG is not None and tr > LG) else []; H = []
        for c in pull_: a = [fist(c, i, Vector((1, 0, 0))) for i in (0, 1)]; H += sorted(a, key=lambda p: p.x)
        if not cut: low = gc if gc else Vector((HANG[0], HANG[1], s.get("gz", -1.95))); left_ = [low, CUTP, CUTP.lerp(LIP, .85) + Vector((0, -.004, .012)), LIP + Vector((0, .045, .035)), LIP + Vector((.05, .11, .035))]; far = soft(spread([left_[-1], ring[0]], .12), 0) + ring[1:]
        else:
            t = tr - tc; d = (LIP - ring[0]); d.z = 0; d.normalize(); th = lambda q: mix(mix(-.60, 1.25, ss(q / .13)), -1.45, ss((q - .16) / .5)); p = ring[0].copy(); W = [p.copy()]
            for i in range(26): q = th(max(0, t - .10 * i / 26)); p = p + (d * math.cos(q) + UP * math.sin(q)) * 1.25 / 26; p.z = max(p.z, Z + .03) if p.y > -.2 else p.z; W.append(p.copy())
            left_ = W[::-1]; far = ring[1:]
        sagl = 0. if not cut else ss((tr - tc) / .25) * .30
        if H: a = far[-1]; far += [q for q in hanging(a, H[0], (H[0] - a).length + sagl, .03)[1:]] + H[1:]; e = far[-1]; far += loose(e + Vector((.05, 0, 0)), -.5, -1.3, 2.3, Vector((1, -.42, 0)).normalized(), .03, .4)
        else: far += loose(far[-1], -.25 if u is None else -.2, -1.45, 2.2, Vector((1, .1, 0)).normalized(), .03 if u is None or u < .35 else -99., .5) if (LG is not None or u is not None) else [Vector((ring[-1].x + .9, ring[-1].y + .05, 1.02)), Vector((ring[-1].x + 3.4, ring[-1].y + .05, 1.0))]
        R.lay(left_ + far, None if cut else CUTP, () if cut else bur, left, (1 if cut else 0, 0))
    rk = 1. if u is None else 1.4 if st == "cliff" else 2.     # the rope on the falling rock is the proof of the film: thick enough for a phone
    if (st == "cliff" and s.get("line", True)) or (u is not None and not gone): R.lay([M @ p for p in G_["turn"]], k=rk)
    if st == "ledge" and u is not None and not gone: a, b = ring[0], ring[-1]; R.lay(loose(a, .55 + .6 * math.sin(u * 15), 1.25 + .5 * math.sin(u * 15 - 1.1), 1.7, Vector((-.55, -1, 0)).normalized(), stiff=.8)[::-1] + ring[1:] + loose(b, .8, 1.45, 2.0, Vector((1, -.2, 0)).normalized(), stiff=.9)[1:], fresh=(1, 0), k=rk)
    if G:
        if s.get("piece") and gc and (st == "ledge" or cut): ln, up, fly = kv(s["piece"], tr); th = up * PI / 2; ln > .02 and R.lay(loose(gc, th, mix(-PI / 2, PI / 2 - .25 * math.sin(tr * 17), fly), ln, side, .035 if st == "ledge" else -99., .55), fresh=(0, 1))
        if not s.get("noloop"):
            W = G.W_["pelvis"] @ G.inv["pelvis"]; z0 = stick_people.HIPZ + .10; L = [tube([W @ Vector((.108 * math.cos(a), .132 * math.sin(a), z0 + o + .008 * math.sin(3 * a))) for a in np.linspace(0, 2 * PI, 30)], .019, 7) for o in (0, .034)]; LL = [tube([W @ Vector((.108 * math.cos(a), .132 * math.sin(a), z0 + o + .008 * math.sin(3 * a))) for a in np.linspace(0, 2 * PI, 30)], .029, 7) for o in (0, .034)]; redo(G_["loop"], *join(L)); P, F = join(LL); redo(G_["loop_ink"], P, flip(F)); f0 = W @ Vector((.125, -.02, z0 + .03)); (st == "cliff" or s.get("piece")) and R.lay(hanging(gc, f0, 1.12, .035 if st == "ledge" else -99.))
    R.draw()
    # ---- Blue: hook, snow, knife, lamp
    axis = {}
    if "B" in act:
        c = CAST["B"]; [show(p + sd, c.W_[b + sd] @ c.inv[b + sd]) for sd in "LR" for p, b in (("knee", "shin"), ("thigh", "leg"), ("glove", "hand"))]
        W = c.W_["pelvis"] @ c.inv["pelvis"]; h0 = W @ Vector((.030, .172, stick_people.HIPZ + .060)); q = c.root.to_quaternion().to_matrix().to_4x4(); on = s.get("onhook"); hung = on is not None and tr >= on; a = .16 * math.sin(T * 3.1) if not hung else .30 * math.exp(-(tr - on) * 1.8) * math.sin((tr - on) * 8.5) + .03 * math.sin(T * 2.2); HK = TR(h0) @ q @ RY(a) @ Matrix.Scale(c.k * 1.15, 4); show("hook", HK)
        if hung and "beacon" in PL.THINGS: o = PL.THINGS["beacon"]; e = ss((tr - on) / .10); m = HK @ TR((.036, .0, -.052)) @ RX(.13) @ RZ(PI / 2); z = kv((s.get("size") or {}).get("beacon"), tr, 1.); o.matrix_world = Matrix.LocRotScale(o.matrix_world.translation.lerp(m.translation, e), m.to_quaternion(), Vector((z,) * 3))
        if s.get("belt"):   # the knife is put away: in the belt on his right hip, the blade points down and back
            d = (q.to_3x3() @ Vector(s["belt"] if isinstance(s["belt"], tuple) else (-.26, -.12, -1))).normalized(); e = q.to_3x3() @ Vector((-1, 0, .3)); e = (e - d * e.dot(d)).normalized(); m = TR(W @ Vector((-.020, -.176, stick_people.HIPZ + .045))) @ Matrix((d, e.cross(d), e)).transposed().to_4x4(); [show(n, m) for n in ("blade", "handle")]
        elif s.get("knife") is not None:
            K = kv(s["knife"], tr) if isinstance(s["knife"], list) else s["knife"]; r = c.root.to_3x3().normalized(); d = (r @ Vector(K[:3])).normalized(); e = r @ Vector(K[3:]); e = (e - d * e.dot(d)).normalized(); f = fist(c, 1, d); at = f + d * .070 * c.k
            if s.get("saw") is not None: at = CUTP + Vector((0, 0, 0)) - d * kv(s["saw"], tr) - e * .020
            m = TR(at) @ Matrix((d, e.cross(d), e)).transposed().to_4x4(); [show(n, m) for n in ("blade", "handle")]; axis["knife"] = (at - d * .07, d)
    if "beacon" in (s.get("hold") or {}):
        o = PL.THINGS["beacon"]; q = kv(s.get("lampsnow"), tr, 0.); m = o.matrix_world; axis["lamp"] = (m.translation - UP * .012, (m.to_3x3() @ Vector((1, 0, 0))).normalized())
        if q > .02: show("roof", m @ TR((0, 0, -.10)) @ Matrix.Diagonal((mix(.55, 1, q), mix(.55, 1, q), q, 1)) @ TR((0, 0, .10)))
        L = kv((s.get("lit") or {}).get("beacon"), tr, 0.); C = m @ Vector((0, 0, -.28)); cp = bpy.context.scene.camera.location; v = (cp - C).normalized()
        if L > .05:
            for n, z in (("shine", 1.15), ("shine2", 1.)): G_[n].hide_render = False; G_[n].matrix_world = Matrix.LocRotScale(C - v * .17,(-v).to_track_quat("Y", "Z"), Vector((z * (1 + .03 * math.sin(T * 9)),) * 3))
    # ---- faces
    for n in act:
        c = CAST[n]
        if "eye0" not in c.ob: continue
        for i in (0, 1): c.ob[f"eye{i}"].matrix_world = c.ob[f"eye{i}"].matrix_world @ Matrix.Diagonal((1.25, 1.45, 1.45, 1)); c.ob[f"brow{i}"].matrix_world = TR((0, 0, .012 * c.k)) @ c.ob[f"brow{i}"].matrix_world @ Matrix.Diagonal((1.2, 1.2, 1.35, 1))
        mo = (s.get("mouth") or {}).get(n)
        if mo:
            be, op = kv(mo, tr, (0., 0.)) if isinstance(mo, list) else mo; r = c.HR * 1.004; hw = mix(.36, .33, min(1, op))
            def on_(a, z): y = r * math.sin(a) * .98; return Vector((math.sqrt(max(0, r * r - y * y - z * z)), y, z))
            A = np.linspace(-hw, hw, 15); z1 = -.070 + .012 * op; f = lambda a: z1 + be * .030 * ((a / hw) ** 2 - .35); up = [on_(a, f(a) + .030 * op * max(0., -be) * (1 - (a / hw) ** 2) ** .6) for a in A]; lo = [on_(a, f(a) - .100 * op * (1 - (a / hw) ** 2) ** mix(1.1, .6, min(1, op * 2))) for a in A]; L = [tube(up, .0085, 6)]
            if op > .03: L.append(tube(lo, .0085, 6)); L.append(([tuple(on_(a, mix(p.z, q.z, h / 8)) * 1.012) for h in range(9) for a, p, q in zip(A, up, lo)], [(h * 15 + i, h * 15 + 15 + i, h * 15 + 16 + i, h * 15 + i + 1) for h in range(8) for i in range(14)]))     # the dark inside follows the round head
            redo(G_["mouth" + n], *join(L)); G_["mouth" + n].matrix_world = c.HD
    # ---- fingers
    for f in s.get("fingers") or ():
        if f["who"] not in act: continue
        c = CAST[f["who"]]; i = "LR".index(f["hand"]); p, d, n = hand(c, i); on = f.get("on", "rope"); k = kv(f.get("k", 1.), tr, 1.); R0 = .058
        if k < .04: continue
        if on in axis: far = (p - axis[on][0] - axis[on][1] * (p - axis[on][0]).dot(axis[on][1])).length > .10 * c.k     # the thing is not in his hand (any more): his fingers stay on his own palm
        if on in axis and far and k < .6: continue
        if on in axis and not far: C0, a = axis[on]; C = C0 + a * (p - C0).dot(a); R0 = min(.075, max(.050, (p - C).length / c.k))
        else:
            a = Vector(on).normalized() if isinstance(on, (tuple, list)) else (LIP - p).normalized() if f["who"] == "G" and st == "cliff" and not cut else UP if f["who"] == "G" else (ring[0] - LIP).normalized() if f["who"] == "B" else Vector((1, 0, 0))
            if on in ("hand", *axis): a = d.cross(n)
            C = fist(c, i, a)
        x = p - C; x = x - a * x.dot(a); x = x.normalized() if x.length > .01 else -n; a = a if a.dot(d.cross(n) * (1 - 2 * i)) >= 0 else -a
        P, F, Q, H = wrap(C, a, x, c.k, R0, [k] * 4, 1 if x.cross(a).dot(d) < 0 else -1); redo(G_["fing" + f["who"] + f["hand"]], P, F); redo(G_["fing" + f["who"] + f["hand"] + "_ink"], Q, H)
