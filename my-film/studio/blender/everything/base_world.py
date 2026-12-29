"""Places, things and effects of "You Lost Your 100-Day Streak. Now What?". FINISHED: the animators use it and do not change it (every change here draws all scenes again).
PLACES   room (his bedroom)   den (the friends' warm room)   road (wet street)   hill (the steep road with the broken lamp, height = shots.HILL)   summit
THINGS   pair (new shoes) wpair (worn shoes)  origin on the ground between them, held with ("Y", "hangR", GRIP)      pad (controller)   sphone (phone)   piece (golden piece with the lamp inside, upright)   piecelow (the same, leaning on the floor)
FIELDS a scene may carry (all seconds are seconds of the scene, keys = [(s, value), ...] and soft in between)
  wear={"Y": "new" | "worn" | ("worn", left, right)}   shoes on the feet; left / right = second from which that foot has its shoe
  count=dict(at=(x, y, z), size=1., burst=s | None, zero=s | None, dim=1.)      the big number: golden 100 DAY STREAK, breaks at burst, the red 0 slams in at zero. burst=None and zero=None: whole and golden
  day=dict(n=20 | [(s, 99), (s, 100)], at=(x, y, z), size=.5, t=0, follow="Y", turn=degrees, out=s)     DAY n as real golden letters in the place. follow: at counts from that person
  smile={"S": keys 0..1}   eyelight={"Y": keys 0..1, "S": ...}   ghost={"P": keys 0..1 how solid}   shine={"Y": keys 0..}  his own golden light on the place     vio={"S": keys}  the violet light behind the shadow (always 1 when nothing is said)
  gold=keys 0..1   golden reflections run over the walls of the room       ring=[(from, to)]  the alarm clock rings and jumps       cal=20  crossed days on the wall calendar     quilt=1  he lies under the blanket      patch=keys 0..1  the morning light walks over the wall
  phone=[(s, "100" | "0" | "call")]   what the phone shows      fingers={"Y": ("R", keys 0..1)}   fingers of that hand: 0 open, 1 closed tight
EFFECTS  fx=[dict(k=...)] besides the ones of stick_fx.py:
  splash  at, size, t, lean=(x, y), col (drops), crown (sheet of water)        a crown of water with drops            wave   at, size, t, dur, slope=0      a pressure wave that runs over the ground
  lift    at, size, t, dur, n               drops and grit rise and hang            goldfly at, t, dur, n, size           golden pieces fly at the camera
  storm   n, box, slant, who="Y", slow=[(a, b, k)], slope    rain that bends around a person and obeys the same slow motion as the scene
  trail   who, t, dur, col, a               light behind his feet                   bead   at, high, land=s, fall=s        ONE raindrop that hits at second land
  breath  who, t, dur, every                cold breath                             lace   who, foot="L" | "R", keys       both laces from the shoe to his hands, 0 loose, 1 tight"""
import math, os, random
import bpy, bmesh, numpy as np
from mathutils import Matrix, Vector
from stick_places import *
import stick_places as PL, stick_people as SP, stick_fx, stick_looks, cinema
from stick_build import number, normals, stuff, airy, _group
from stick_looks import mood
from shots import HILL, HILLSLOPE
Fx = stick_fx.Fx; BALL, TETRA = stick_fx.BALL, stick_fx.TETRA
FONT = next(p for p in ("C:/Windows/Fonts/impact.ttf", os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.claude/skills/canvas-design/canvas-fonts/BigShoulders-Bold.ttf")) if os.path.exists(p))   # clear numbers on a phone
GOLD, DEEP, RED, DARKRED = "#ffc73a", "#a84a06", "#ff2c22", "#5c0408"
GRADE = ("#8088c4", "#fff0da", 1.03, .98)

# ------------------------------------------------------------------ light of this film
LOOKS = dict(
    roomdark=mood("lamp", low="#26304e", high="#141a30", sky=.75, stars=.6, key=42, keycol="#8494d8", rimc="#9a86ff", rimk=70, rim=.8, fog="#171a30", fogk=.35, lamps=.55, flat=.62, tint="#ffeede", exp=.95),
    roomcold=mood("lamp", low="#5a6573", high="#3a4350", sky=1.5, stars=0., key=120, keycol="#b9c2cc", rimc="#c9d2dc", rimk=60, rim=.6, fog="#4a5058", fogat=2.2, foglen=5., fogk=.62, lamps=.40, flat=.62, tint="#d5dbe2", exp=1.05),
    roomrain=mood("lamp", low="#343c56", high="#1a2034", sky=1.1, key=70, keycol="#8c9cd8", rimc="#ffc27a", rimk=60, lamps=1.0, flat=.62, exp=.95),
    roommorn=mood("cold", low="#c9cfd2", high="#8f9dab", sky=.8, sun=0., key=75, keycol="#cfd8e4", rimc="#fff0d8", rimk=30, fog="#8c97a2", fogk=.25, lamps=.55, flat=.75, exp=.15),
    roomgold=mood("lamp", low="#2a3050", high="#141a30", sky=.8, key=48, keycol="#8c98d8", rimc="#ffc45a", rimk=120, rim=1., fog="#1c1c30", fogk=.3, lamps=.6, flat=.60, tint="#fff0c8", exp=.70),
    denwarm=mood("lamp", low="#54688c", high="#33466c", sky=1.0, key=105, keycol="#ffc890", rimc="#ffb060", rimk=70, rim=.8, fog="#3a2420", fogk=.2, lamps=1.0, flat=.70, tint="#ffead2", exp=.80),
    roadrain=mood("rain", key=100, rimc="#ffce7a", rimk=130, rim=1., flat=.72, tint="#fff0dc", fogk=.80, lamps=1.35, exp=1.0),
    roadfog=mood("cold", low="#aebbc4", high="#8798a5", fog="#9dadb8", fogat=2.5, foglen=9., fogk=.92, mist=.8, lamps=1.2, flat=.80, exp=.05),
    roadwind=mood("dawn", rimk=90, flat=.80, fogat=7., exp=.10),
    hilldark=mood("night", low="#c07a5c", high="#1a2450", sky=.95, stars=.55, sun=.9, suncol="#8fa8ff", dir=(.35, .55, -.75), key=105, keycol="#93a6e0", rimc="#ffcf96", rimk=80, rim=.85, fog="#4a4a78", fogat=14., foglen=85., fogk=.80, mist=.06, lamps=1.1, flat=.66, tint="#fff0de", exp=.85),
    hillgold=mood("dawn", low="#ffb468", high="#4a5a96", sky=1.0, stars=.05, sun=3.4, suncol="#ffb868", dir=(-.72, -.10, -.30), key=70, rimc="#ffd890", rimk=130, rim=1., fog="#d08a70", fogat=16., foglen=95., fogk=.70, mist=.05, lamps=.6, flat=.85, exp=.15),
    sunrise=mood("dawn", low="#ffb060", high="#44569a", sky=1.0, stars=.05, sun=4.2, suncol="#ffb45e", dir=(-.62, -.62, -.24), key=55, keycol="#aab8ec", rimc="#ffd484", rimk=160, rim=1., fog="#e09a70", fogat=20., foglen=110., fogk=.70, mist=.0, lamps=.7, flat=.88, exp=.15))
stick_looks.DEFAULT.update(room="roomdark", den="denwarm", road="roadrain", hill="hilldark", summit="sunrise")

# ------------------------------------------------------------------ helpers for building
def put(g, P, F, col, kind="plain", a=0., smooth=True, out=True):
    """any mesh into a Big: points, faces; the skin is turned outward by itself"""
    P = np.asarray(P, float); I = np.array([i for f in F for i in f], np.int32); T_ = np.array([len(f) for f in F], np.int32); N = normals(P, I, T_)
    if out and ((P - P.mean(0)) * N).sum() < 0: F = [f[::-1] for f in F]; I = np.array([i for f in F for i in f], np.int32); N = -N
    C = np.tile(np.array(rgb(col, a)), (len(P), 1)) if isinstance(col, str) else np.asarray(col, float); return g.put(P, N, I, T_, C, kind, smooth)
def loft(g, R, col, kind="cloth", a=0.):
    """rings of the same length joined to a skin with two caps"""
    n, m = len(R), len(R[0]); P = [p for r in R for p in r]; F = [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(n - 1) for j in range(m)] + [tuple(range(m))[::-1], tuple((n - 1) * m + j for j in range(m))]; return put(g, P, F, col, kind, a)
def moved(g, n0, M):
    """everything that was added to g since part n0 goes to another place"""
    A = np.array(M); R = A[:3, :3]
    for i in range(n0, len(g.P)): g.P[i] = g.P[i] @ R.T + A[:3, 3]; g.N[i] = g.N[i] @ R.T
def tube(pts, r, n=8):
    P, F = [], []; pts = [Vector(p) for p in pts]; k = len(pts); r = r if isinstance(r, (list, tuple)) else [r] * k
    for i, p in enumerate(pts):
        d = (pts[min(k - 1, i + 1)] - pts[max(0, i - 1)]); d = d.normalized() if d.length > 1e-6 else Vector((0, 0, 1)); u = d.cross(Vector((.13, .21, .97))).normalized(); v = d.cross(u); P += [tuple(p + (u * math.cos(2 * PI * j / n) + v * math.sin(2 * PI * j / n)) * r[i]) for j in range(n)]
    F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(k - 1) for j in range(n)] + [tuple(range(n))[::-1], tuple((k - 1) * n + j for j in range(n))]; return P, F
def lookbox(g, x, y, z, w, h, c, lit, seed):
    """a plain house with windows, sills, a door step and a roof edge. Front looks to -y"""
    R = random.Random(seed); g.box((w, 3., h), (x, y + 1.5, z + h / 2), c, "stone", .01, n=1); g.box((w + .2, .4, .22), (x, y - .05, z + h + .06), shade(c, 1.35), "concrete", .02, n=1); g.box((w + .06, .14, .4), (x, y - .04, z + .2), shade(c, .6), "concrete", .02, n=1); n = max(2, round(w / 1.45)); door = R.randrange(n)
    for f in range(max(1, int((h - .6) / 2.4))):
        g.box((w, .10, .08), (x, y - .04, z + 2.72 + f * 2.4), shade(c, 1.2), "concrete", .01, n=1)
        for i in range(n):
            wx, wz = x - w / 2 + w * (i + .5) / n, z + 1.72 + f * 2.4
            if f == 0 and i == door: g.box((.98, .12, 2.1), (wx, y - .04, z + 1.05), R.choice(("#4a2f28", "#26404a", "#5a2a2c")), "wood", .02); g.ball(.04, (wx + .34, y - .13, z + 1.0), "#e0b34c", "metal"); g.box((1.3, .5, .14), (wx, y - .3, z + .07), "#6d6f7c", "concrete", .02); continue
            window(g, wx, y - .02, wz, .74, 1.1, "#8d8272", "#ffc978" if R.random() < lit else "#26304a", 1.5 if R.random() < lit + .3 else .3)
def city(g, xs, ys, z, n, seed, hmax=16., lit=.55):
    """a town far below: blocks, roofs, lit windows, streets of light"""
    R = random.Random(seed); g.box((xs[1] - xs[0] + 900, ys[1] - ys[0] + 60, .2), ((xs[0] + xs[1]) / 2, (ys[0] + ys[1]) / 2, z - .1), "#20283e", "concrete", .01, n=1)
    for i in range(n):
        x, y = R.uniform(*xs), R.uniform(*ys); mid = 1 - abs((x - (xs[0] + xs[1]) / 2) / ((xs[1] - xs[0]) / 2)); w, d, h = R.uniform(2.4, 5.5), R.uniform(2.4, 5), R.uniform(2.5, 5) + hmax * mid ** 2 * R.random() ** 1.6; c = R.choice(("#2f3856", "#363c5c", "#2a3350", "#41405e")); g.box((w, d, h), (x, y, z + h / 2), c, "concrete", .01, n=1); h > 9 and g.box((w * .5, d * .5, 1.2), (x, y, z + h + .6), shade(c, .9), "concrete", .01, n=1)
        for a in range(max(1, int(w / 1.1))):
            for b in range(max(1, int(h / 1.5))):
                if R.random() < lit * .7: g.box((.5, .04, .62), (x - w / 2 + .6 + a * 1.1, y - d / 2 - .03, z + .9 + b * 1.5), R.choice(("#ffcf8a", "#ffb866", "#ffe2b0", "#a8c8ff")), "glow", .003, n=1, a=1.6)
    for k in range(7):   # streets: rows of small lamps
        y0, x0 = R.uniform(*ys), R.uniform(*xs); dx, dy = R.choice(((1, .12), (.25, 1), (1, -.3))); [g.ball(.20, (x0 + dx * q * 2.6, y0 + dy * q * 2.6, z + 1.2), "#ffbf6a", "glow", nu=6, a=2.6) for q in range(-14, 15) if xs[0] < x0 + dx * q * 2.6 < xs[1] and ys[0] < y0 + dy * q * 2.6 < ys[1] + 10]
def cloud(x, y, z, r, col, al, sp, ph):
    o = glow((0, 0, 0), 1, col, al); o.matrix_world = TR((x, y, z)); return moving(o, lambda m, T: TR((x + 1.6 * sp * ((T + ph) % 60 - 30) / 3, y, z)) @ Matrix.Diagonal((r, 1, r * .16, 1)))
def tufts(g, R, n, xs, ys, H, cols=("#5c7a3e", "#6f8a48", "#48653a"), h=(.14, .38)):
    for _ in range(n): x, y = R.uniform(*xs), R.uniform(*ys); z = H(x, y); c = R.choice(cols); [g.rod((x, y, z - .03), (x + R.uniform(-.14, .14), y + R.uniform(-.08, .08), z + R.uniform(*h)), .013, c, "leaf", r2=.002, nu=4) for _ in range(4)]
def tree(g, R, x, y, z, k=1., col="#3f5c3a"):
    g.rod((x, y, z - .3), (x + .12 * k, y, z + 1.9 * k), .13 * k, "#4a3526", "woodz", r2=.08 * k); [g.rod((x + .08 * k, y, z + (1.2 + .25 * i) * k), (x + a * .7 * k, y + b * .4 * k, z + (2.0 + .2 * i) * k), .05 * k, "#4a3526", "woodz", r2=.02) for i, (a, b) in enumerate(((1, .4), (-1, -.3), (.6, -1)))]
    for i in range(11): a = R.uniform(0, 6.28); q = R.uniform(.1, .95) * k; g.rock((R.uniform(.9, 1.4) * k, R.uniform(.9, 1.3) * k, R.uniform(.7, 1.1) * k), (x + math.cos(a) * q, y + math.sin(a) * q * .8, z + (2.1 + R.uniform(0, 1.3)) * k), vary(col, .18), "leaf", seed=i + int(abs(x) * 7), nu=12, rough=.4, edgy=.2)

# ------------------------------------------------------------------ running shoes: sole, upper, stripes, collar, tongue, laces. x forward, origin under the ankle
SX = (-.104, -.088, -.05, 0., .05, .09, .13, .158, .176); SW = (.040, .068, .085, .088, .092, .093, .083, .060, .026); SZ = (.118, .140, .152, .150, .138, .118, .094, .072, .052)
def shoe(g, sd, worn, at=(0, 0, 0), rz=0.):
    """sd: +1 left, -1 right.  worn: grey, scuffed, the sole comes off a little and a strip of silver tape holds the toe"""
    n0 = len(g.P); up, ac, mid, out, la = ("#a08f74", "#93452f", "#81765f", "#25242a", "#6e6250") if worn else ("#f6f1e4", "#f0482a", "#fffdf6", "#2b2e3c", "#f0482a"); W_ = lambda x: float(np.interp(x, SX, SW)); Z_ = lambda x: float(np.interp(x, SX, SZ)); ts = lambda x: .020 * max(0., (x - .09) / .08) ** 2; bias = lambda x: sd * -.010 * max(0., x / .17)
    X = np.interp(np.linspace(0, 8, 25), range(9), SX)
    loft(g, [[(x, bias(x) + W_(x) * math.cos(t), .030 + ts(x) + (Z_(x) - .030) * max(0, math.sin(t)) ** .72) for t in np.linspace(0, PI, 15)] for x in X], up, "cloth")
    for z0, z1, gr, c in ((0., .014, .010, out), (.014, .044, .013, mid)): loft(g, [[(x + (gr if i > 11 else -gr) * .6, bias(x) + s * (W_(x) + gr) * q, z + ts(x)) for s, q, z in ((1, 1, z0), (1, 1, z1), (1, .8, z1 + .004), (-1, .8, z1 + .004), (-1, 1, z1), (-1, 1, z0))] for i, x in enumerate(X)], c, "rubber")
    for s in (1, -1):   # two slanted stripes, heel cup, eyelets
        [g.rod((x0 + .030, bias(x0) + s * (W_(x0) + .002), .050), (x0 - .012, bias(x0) + s * (W_(x0) * .80 + .004), Z_(x0) - .030), .0085, ac, "rubber", nu=8) for x0 in (-.012, .022, .056)]; [g.ball(.0075, (.040 + .022 * i, bias(.05) + s * (.040 - .002 * i), Z_(.040 + .022 * i) - .008), ac if not worn else "#4a4238", "metal", nu=8) for i in range(4)]
    g.ball(.05, (-.082, 0, .088), ac, "cloth", (.62, 1.15, .95)); g.box((.018, .034, .050), (-.092, 0, .150), ac, "cloth", .007)
    ring = [(-.012 + .082 * math.cos(a), .078 * math.sin(a), .150 + .012 * math.cos(a)) for a in np.linspace(0, 2 * PI, 19)]; g.rope(ring, .017, shade(up, .86), "cloth"); g.box((.018, .066, .075), (.052, bias(.05), .168), up, "cloth", .008, rot=RY(-.62))
    for i in range(4): x = .040 + .020 * i; g.rod((x, bias(x) + .038, Z_(x) + .001), (x + .017, bias(x) - .038, Z_(x + .017) + .003), .0062, la, "cloth", nu=6); g.rod((x, bias(x) - .038, Z_(x) + .001), (x + .017, bias(x) + .038, Z_(x + .017) + .003), .0062, la, "cloth", nu=6)
    for s in (1, -1): g.rope([(.040, bias(.04), .166), (.052, bias(.04) + s * .030, .184), (.062, bias(.04) + s * .058, .170), (.050, bias(.04) + s * .034, .160), (.040, bias(.04), .166)], .0055, la, "cloth", nu=6)
    if worn:   # tape over the toe, scuffs, an open seam
        q = [x for x in np.linspace(.104, .142, 5)]; loft(g, [[(x, bias(x) + (W_(x) + .016) * math.cos(t), .004 + ts(x) + (Z_(x) + .004) * max(0, math.sin(t)) ** .72) for t in np.linspace(0, PI, 13)] for x in q], "#d3dae2", "metal")
        [g.ball(.016, (x, bias(x) + s * (W_(x) - .002), z), "#5e5342", "cloth", (1.6, .35, .8), nu=10) for x, s, z in ((.075, 1, .060), (-.03, -1, .070), (.02, 1, .096), (.085, -1, .074), (-.066, 1, .064))]; g.box((.040, .150, .006), (.160, bias(.16), .034), "#120e10", "rubber", .002)
    moved(g, n0, TR(at) @ RZ(rz))
def t_pair(g): shoe(g, 1, 0, (0, .105, 0), .10); shoe(g, -1, 0, (.03, -.105, 0), -.05)
def t_wpair(g): shoe(g, 1, 1, (0, .105, 0), .14); shoe(g, -1, 1, (.05, -.105, 0), -.10)
def t_pad(g):
    """a game controller, held in one hand or two: x forward, buttons on top"""
    g.box((.105, .150, .042), (0, 0, 0), "#2b2f45", "rubber", .020); [(g.ball(.042, (-.045, s * .078, -.012), "#232740", "rubber", (1.25, .82, .85)), g.rod((.012, s * .040, .018), (.012, s * .040, .036), .012, "#11131d", "rubber"), g.ball(.018, (.012, s * .040, .040), "#3a3f5c", "rubber", (1, 1, .5))) for s in (1, -1)]; [g.ball(.0095, (.030 + a * .016, -.062 + b * .016, .024), c, "glow", nu=8, a=1.6) for a, b, c in ((1, 0, "#7dff8e"), (-1, 0, "#ff5a5a"), (0, 1, "#5fb0ff"), (0, -1, "#ffe14a"))]; g.box((.012, .012, .010), (-.02, 0, .022), "#b48cff", "glow", .003, a=4.); g.box((.030, .010, .008), (.030, .062, .023), "#0c0e16", r=.002); g.box((.010, .030, .008), (.030, .062, .023), "#0c0e16", r=.002)
def t_sphone(g): g.box((.014, .118, .232), (0, 0, .06), "#15171f", "metal", .007); g.box((.004, .106, .214), (-.0075, 0, .06), "#101a30", "glow", .002, a=1.); g.box((.006, .020, .020), (.009, .036, .150), "#3a3f50", "metal", .004)
def _piece(g):
    """a broken golden piece; inside it the hill before sunrise with the bent lamp. Looks to -y, .56 wide"""
    O = [(-.27, -.13), (-.16, -.27), (.10, -.24), (.28, -.08), (.22, .16), (.03, .29), (-.20, .20)]; n = len(O); F2 = [(x * .86, z * .86) for x, z in O]
    P = [(x, .03, z) for x, z in O] + [(x, -.03, z) for x, z in O]; put(g, P, [tuple(range(n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n, 2 * n))[::-1]], "#ffb52a", "glow", .85, False)
    sky = [(0, -.034, .0)] + [(x, -.034, z) for x, z in F2]; col = [(*lin("#4a4b88" if z > .1 else "#8a6490" if z > -.02 else "#ff9c50"), 1.0) for _, _, z in sky]; put(g, sky, [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)], col, "glow", smooth=False, out=False)
    put(g, [(-.225, -.038, -.115), (-.140, -.038, -.230), (.085, -.038, -.205), (.238, -.038, -.070), (.215, -.038, .020)], [(0, 1, 2, 3, 4)], "#141a30", "glow", .5, smooth=False, out=False)
    y = -.044; [g.rod(a, b, r, "#07080f", "rubber", nu=6) for a, b, r in (((-.02, y, -.14), (-.015, y, .095), .010), ((-.015, y, .09), (-.105, y, .115), .009), ((-.105, y, .115), (-.112, y, .060), .004))]; g.rod((-.112, y, .066), (-.112, y, .040), .008, "#07080f", "rubber", r2=.026, nu=10); g.ball(.017, (-.112, y - .004, .032), "#ffe39a", "glow", nu=10, a=4.); g.ball(.07, (-.112, y + .009, .030), "#ffb45e", "glow", (1, .02, 1), nu=18, a=.55)
def t_piece(g): _piece(g)
def t_piecelow(g): n0 = len(g.P); _piece(g); moved(g, n0, TR((0, 0, .20)) @ RX(-.62))
for f in (t_pair, t_wpair, t_pad, t_sphone, t_piece, t_piecelow): setattr(PL, f.__name__, f)

# the sky glow and the sea of the hill as one round horizon, for cameras that look down the road (2026-12-24). The two flat veils of the hill end in the air there.
# A scene takes it with  **round_sky(...)  in shots.py: hold=dict(horizon=[(0, (0, 0, 0))]) or horizonday, and without=("hillhaze",). This file is not in the fingerprint of a scene: after a change here raise SKYV in shots.py
def _round_horizon(g, near, far, band, glowc, k=1.):
    g.box((.02, .02, .02), (0, 0, -40), "#101018"); mk = g.make
    def ring(R, zs, al, col, x1, turn):
        """a wall of air: straight behind the hill (y = R), then round to the left and to the front; al = strength per height, turn = strength at 90, 180, 270, 330 degrees"""
        P = [(x, R, 90.) for x in np.linspace(x1, 0, 12)[:-1]] + [(R * math.cos(math.radians(a)), R * math.sin(math.radians(a)), a) for a in range(90, 331, 5)]; n = len(zs); w = lambda a: float(np.interp(a, (90, 180, 270, 330), turn)); c = lin(col)
        return [(x, y, z) for x, y, _ in P for z in zs], [(i * n + j, i * n + n + j, i * n + n + j + 1, i * n + j + 1) for i in range(len(P) - 1) for j in range(n - 1)], [(*c[:3], q * w(a)) for _, _, a in P for q in al]
    def sea():
        A, B, W = (lin(h)[:3] for h in (near, far, glowc)); Rs = (20, 34, 50, 70, 95, 125, 165); As = list(range(30, 331, 6)); V, F, C = [], [], []
        for i, r in enumerate(Rs):
            for a in As: u = i / (len(Rs) - 1); warm = .30 * u * max(0., math.cos(math.radians(a - 100))) ** 2; V.append((r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), -16.7)); C.append((*(mix(mix(p, q, u), w, warm) for p, q, w in zip(A, B, W)), 1.))
        m = len(As); F = [(i * m + j, i * m + m + j, i * m + m + j + 1, i * m + j + 1) for i in range(len(Rs) - 1) for j in range(m - 1)]; return V, F, C
    def glints():
        R = random.Random(12); V, F, C = [], [], []; c = lin(glowc)[:3]
        for _ in range(90):
            a = math.radians(R.uniform(95, 260)); r = R.uniform(46, 150); p = Vector((r * math.cos(a), r * math.sin(a), -16.6)); t = Vector((-math.sin(a), math.cos(a), 0)) * R.uniform(.8, 3.4) * r / 80; o = Vector((math.cos(a), math.sin(a), 0)) * R.uniform(.25, .6) * r / 80; b = len(V); V += [tuple(p - t), tuple(p + o), tuple(p + t), tuple(p - o)]; F.append((b, b + 1, b + 2, b + 3)); C += [(*c, 0.), (*c, .34 * k), (*c, 0.), (*c, .34 * k)]
        return V, F, C
    def make(name, *a, **kw):
        from toon25 import vcol_mat
        o = mk(name, ink=0); m = bpy.data.materials.get("_cinema_card") or vcol_mat("_cinema_card", True); m.name = "_cinema_card"; Z = np.linspace(-18, 26, 12)
        for back, (V, F, C) in ((400., sea()), (330., ring(160., Z, [.55 * k * (1 - ss((z + 18) / 44)) for z in Z], glowc, 640., (1., .80, .45, .30))), (260., ring(72., (-17., -13., -9., -5., -1.5, 1.5, 4.), (0., .30, .50, .52, .34, .12, 0.), band, 34., (1., .95, .85, .8))), (200., glints())):
            me = bpy.data.meshes.new(name + "_air"); me.from_pydata([(x, y - back, z) for x, y, z in V], [], F); at = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", [float(q) for c in C for q in c]); me.materials.append(m); q = bpy.data.objects.new(name + "_air", me); bpy.context.scene.collection.objects.link(q); q.visible_shadow = False; q.parent = o; q.location = (0, back, 0)   # its middle lies far away, so rain and breath are drawn over it
        return o
    g.make = make
def t_horizon(g): _round_horizon(g, "#2c3560", "#564c7c", "#8a6a90", "#ff9c62")
def t_horizonday(g): _round_horizon(g, "#8d7c98", "#b98f92", "#8a6a90", "#ff9c62")
for f in (t_horizon, t_horizonday): setattr(PL, f.__name__, f)

# ------------------------------------------------------------------ 1 his room
CLOCK = Vector((1.28, 1.36, .66)); BIN = (-1.85, .30)
@place("room")
def room():
    """his bedroom. Rug and middle (0, 0); window behind it (x .35); bed right (edge x 1.62, lying at 2.28, 1.25, z .49); night table with the alarm clock (1.28, 1.36); bin left (-1.85, .30); desk far left; calendar on the wall (-1.05)"""
    g = Big(); planks(g, (-5, 3.7), (-6.0, 2.6), "#5f4636"); g.make("floor"); g = Big(); W_ = "#4a5580"; wx, w, z0, z1 = .35, 1.34, 1.02, 2.58; A, B = wx - w / 2, wx + w / 2; H_ = 8.5
    for x0, x1, a, b in ((-5, A, 0, H_), (B, 3.7, 0, H_), (A, B, 0, z0), (A, B, z1, H_)): g.box((x1 - x0, .14, b - a), ((x0 + x1) / 2, 2.67, (a + b) / 2), W_, "concrete", .002, n=1)
    g.box((.14, 8.6, H_), (3.67, -1.7, H_ / 2), shade(W_, .86), "concrete", .004, n=1); g.box((.14, 8.6, H_), (-4.97, -1.7, H_ / 2), shade(W_, .86), "concrete", .004, n=1); g.box((8.7, .05, .16), (-.65, 2.58, .08), "#2a3152", "wood", .01); g.box((8.7, .05, .07), (-.65, 2.585, .98), "#333c60", "wood", .01); [g.box((.02, .02, .84), (-4.7 + i * .58, 2.592, .54), "#353e62", "wood", .004) for i in range(15)]
    for x, z, a, b in ((-3.7, 3.1, .9, .02), (1.9, 2.9, .5, .3), (2.6, 1.5, .35, .1)): g.rope([(x, 2.594, z), (x + a * .3, 2.594, z - .12), (x + a * .5, 2.594, z - .05), (x + a, 2.594, z - .22 - b)], .006, "#39436a", "plain", nu=4)   # cracks in the plaster
    fr = "#cfc6b4"; [g.box((w + .20, .16, .09), (wx, 2.58, z), fr, "wood", .012) for z in (z0 - .04, z1 + .04)]; [g.box((.09, .16, z1 - z0), (x, 2.58, (z0 + z1) / 2), fr, "wood", .012) for x in (A - .04, B + .04)]; g.box((.05, .06, z1 - z0), (wx, 2.66, (z0 + z1) / 2), fr, "wood", .008); g.box((w, .06, .05), (wx, 2.66, 1.92), fr, "wood", .008); g.box((w + .36, .30, .05), (wx, 2.50, z0 - .10), shade(fr, .95), "wood", .012); g.rod((A - .35, 2.50, z1 + .26), (B + .35, 2.50, z1 + .26), .018, "#2a2438", "metal")
    g.on((.13, .13, .12), .80, 2.46, z0 - .07, "#a8583c", "stone"); [g.rod((.80, 2.46, z0 + .04), (.80 + math.cos(a) * .13, 2.46 + math.sin(a) * .05, z0 + .22 + .04 * (i % 2)), .012, "#4d7a4a", "leaf", r2=.003, nu=5) for i, a in enumerate(np.linspace(0, 6, 7))]
    # bed
    b = 2.28; g.box((1.32, 2.28, .20), (b, 1.28, .22), "#5f412e", "wood", .03); [g.on((.10, .10, .16), b + p * .58, 1.28 + q * 1.04, 0, "#3f2a1e", "woodz") for p in (1, -1) for q in (1, -1)]; g.box((1.42, .10, 1.10), (b, 2.44, .60), "#5f412e", "wood", .04); [g.box((.10, .04, .74), (b - .5 + .25 * i, 2.37, .72), "#6f4e38", "wood", .01) for i in range(5)]; g.box((1.28, 2.18, .17), (b, 1.27, .385), "#e2dccd", "cloth", .06); g.box((.80, .44, .17), (b, 2.10, .55), "#f4f0e6", "cloth", .08, rot=RX(.16))
    # night table
    g.on((.44, .42, .46), CLOCK.x, CLOCK.y + .02, 0, "#553a2a", "wood", r=.02); g.box((.36, .02, .15), (CLOCK.x, CLOCK.y - .195, .31), "#6b4a35", "wood", .01); g.ball(.018, (CLOCK.x, CLOCK.y - .21, .31), "#d9b46a", "metal"); g.box((.50, .47, .04), (CLOCK.x, CLOCK.y + .02, .48), "#6b4a35", "wood", .012); g.rod((CLOCK.x + .12, CLOCK.y + .14, .50), (CLOCK.x + .12, CLOCK.y + .14, .64), .032, "#8fd0e8", "glass")
    # desk with lamp
    D = -3.55; g.on((1.5, .70, .06), D, 2.16, .70, "#6f4e3a", "wood", r=.015); [g.on((.06, .06, .70), D + p * .68, 2.16 + q * .27, 0, "#463123", "woodz") for p in (1, -1) for q in (1, -1)]; g.on((.40, .58, .52), D + .46, 2.18, .18, "#5e412f", "wood", r=.015); [g.box((.34, .02, .13), (D + .46, 1.88, .32 + .16 * i), "#72503d", "wood", .008) for i in range(3)]; L0 = Vector((D + .40, 2.12, .76)); g.rod(L0, L0 + Vector((0, 0, .03)), .09, "#c94f3a", "metal"); g.rod(L0, L0 + Vector((.10, -.02, .36)), .014, "#c94f3a", "metal"); g.rod(L0 + Vector((.10, -.02, .36)), L0 + Vector((.30, -.06, .46)), .014, "#c94f3a", "metal"); g.rod(L0 + Vector((.30, -.06, .46)), L0 + Vector((.38, -.09, .36)), .035, "#c94f3a", "metal", r2=.105); g.ball(.05, L0 + Vector((.375, -.09, .355)), "#ffe2a6", "glow", a=5.); [g.box((.24, .17, .045), (D - .45, 2.2, .785 + .047 * i), ("#a8443c", "#3f6d8c", "#c99a4a")[i], "paper", .008, rz=(.1, -.2, .15)[i]) for i in range(3)]; shelf(g, D + .1, 2.46, 1.75, 1.25); shelf(g, D - .1, 2.46, 2.22, .95)
    # training things: dumbbells, mat, bottle, rope on a hook, towel, medal ribbon, clothes on the chair of the floor
    for x, y, rz in ((-2.35, 1.75, .3), (-2.05, 1.95, -.2)): c, s = math.cos(rz), math.sin(rz); g.rod((x - .14 * c, y - .14 * s, .085), (x + .14 * c, y + .14 * s, .085), .020, "#cfd6e2", "metal"); [g.rod((x + e * .09 * c, y + e * .09 * s, .085), (x + e * .19 * c, y + e * .19 * s, .085), .085, "#1f2230", "rubber", nu=8) for e in (1, -1)]
    g.rod((-2.62, 2.42, .0), (-2.55, 2.46, .95), .09, "#2f6d78", "rubber", nu=18); g.rod((-2.62, 2.42, .30), (-2.60, 2.43, .34), .095, "#ffb52a", "cloth", nu=18); g.rod((-1.72, 2.15, 0), (-1.72, 2.15, .24), .042, "#5fb7e0", "rubber"); g.rod((-1.72, 2.15, .24), (-1.72, 2.15, .29), .022, "#e8f4f8", "plain"); g.rod((-2.05, 2.60, 1.95), (-2.05, 2.52, 1.97), .014, "#d9b46a", "metal"); g.rope([(-2.05 + .16 * math.sin(a) * (1 + .2 * math.sin(3 * a)), 2.55, 1.72 - .24 * math.cos(a)) for a in np.linspace(0, 6.28, 22)], .010, "#e8743a", "rubber", nu=6); [g.rod((-2.05 + e * .10, 2.54, 1.42), (-2.05 + e * .12, 2.54, 1.26), .016, "#2a2438", "rubber") for e in (1, -1)]
    g.box((.62, .015, .92), (3.585, .3, 2.0), "#22305a", "paper", .004, rz=PI / 2); g.box((.10, .96, 2.12), (3.60, -1.35, 1.06), "#6b4a38", "wood", .02); [g.box((.03, .34, .70), (3.54, -1.35 + p * .22, z) , "#5a3e2e", "wood", .02) for p in (1, -1) for z in (.55, 1.5)]; g.ball(.04, (3.51, -.98, 1.02), "#e0b34c", "metal"); g.box((.30, .26, .10), (.92, 2.28, .05), "#7a4450", "cloth", .045, rz=.4); g.box((.24, .20, .08), (1.00, 2.20, .13), "#d8d8e0", "cloth", .035, rz=-.3); g.make("furniture")
    g = Big(); g.box((2.3, 1.55, .02), (-.05, .25, .010), "#5e2f3a", "cloth", .008); g.box((2.06, 1.31, .024), (-.05, .25, .010), "#b08a58", "cloth", .008); g.box((1.94, 1.19, .028), (-.05, .25, .010), "#6d3843", "cloth", .008); [g.rod((-1.20 + q * 2.30, -.50 + .062 * i, .010), (-1.25 + q * 2.42, -.50 + .062 * i, .008), .006, "#b08a58", "cloth", nu=4) for q in (0, 1) for i in range(25)]; g.make("rug", ink=.004)
    # bin: open metal basket with a rim
    x, y = BIN; g = Big(); n = 20; g.rod((x, y, 0), (x, y, .03), .175, "#3a4258", "metal", nu=n); [g.rod((x + math.cos(a) * .17, y + math.sin(a) * .17, .02), (x + math.cos(a) * .225, y + math.sin(a) * .225, .56), .009, "#8b96ac", "metal", nu=5) for a in np.linspace(0, 2 * PI, 23)[:-1]]; [g.rope([(x + math.cos(a) * r, y + math.sin(a) * r, z) for a in np.linspace(0, 2 * PI, 25)], q, "#a9b4c8", "metal", nu=6) for r, z, q in ((.228, .565, .017), (.205, .38, .008), (.188, .20, .008))]; [g.rock((.13, .12, .11), (x + p, y + q, .09 + .06 * i), "#d8d2c2", "paper", seed=i, nu=12, rough=.3) for i, (p, q) in enumerate(((.05, .03), (-.06, .02), (.01, -.06), (-.02, .06)))]; g.make("bin", ink=.006)
    # calendar: a hundred squares, crossed in gold
    cx, cz, q = -1.05, 1.98, .092; g = Big(); g.box((1.10, .03, 1.22), (cx, 2.585, cz + .05), "#ece6d6", "paper", .008); g.box((1.10, .035, .16), (cx, 2.58, cz + .60), "#b23a34", "paper", .008); [g.box((q - .012, .008, q - .012), (cx + (i % 10 - 4.5) * q * 1.06, 2.565, cz + .42 - (i // 10) * q * 1.08), "#cfc8b6", "paper", .003, n=1) for i in range(100)]; g.make("calendar", ink=.006)
    for a, e in ((0, 1), (1, 20), (20, 50), (50, 80), (80, 100)):
        g = Big(); [g.box((q * 1.05, .010, .020), (cx + (i % 10 - 4.5) * q * 1.06, 2.555, cz + .42 - (i // 10) * q * 1.08), "#f0a020", "plain", .003, rot=RY(r), n=1) for i in range(a, e) for r in (.785, -.785)]; g.make(f"cal{e}", ink=0)
    # blanket flat and with him under it
    g = Big(); g.box((1.36, 1.35, .12), (b, .86, .49), "#345c94", "cloth", .055); g.box((1.37, .20, .14), (b, 1.52, .50), "#dfe7f2", "cloth", .06); g.make("flatquilt"); g = Big(); g.land((b - .77, b + .77), (.14, 1.62), lambda X, Y: .53 +.33 * np.exp(-((X - b) / .37) ** 4) + .02 * np.sin(X * 13 + Y * 7) + .015 * np.sin(Y * 17 - X * 5) - .22 * np.clip((np.abs(X - b) - .675) / .09, 0, 1), "#345c94", "cloth", (46, 46)); g.box((1.30, .16, .12), (b, 1.60, .60), "#dfe7f2", "cloth", .055); g.make("quilt", ink=0)
    # the alarm clock, alone, because it jumps
    g = Big(); c = CLOCK; g.rod(c + Vector((0, -.045, 0)), c + Vector((0, .045, 0)), .105, "#d9483b", "plain", nu=28); g.rod(c + Vector((0, -.055, 0)), c + Vector((0, -.044, 0)), .086, "#fff6dc", "glow", nu=28, a_=.9); [g.ball(.042, c + Vector((e * .066, 0, .110)), "#d9b46a", "metal", (1, 1, .8)) for e in (1, -1)]; g.rod(c + Vector((0, 0, .10)), c + Vector((0, 0, .150)), .008, "#d9b46a", "metal"); g.ball(.016, c + Vector((0, 0, .150)), "#d9b46a", "metal"); [g.rod(c + Vector((e * .055, 0, -.08)), c + Vector((e * .085, 0, -.150)), .012, "#d9b46a", "metal") for e in (1, -1)]; g.box((.011, .010, .066), c + Vector((0, -.060, .028)), "#201a1a", r=.002); g.box((.048, .010, .011), c + Vector((-.020, -.060, 0)), "#201a1a", r=.002); o = g.make("alarm", ink=.008); pivot(o, c + Vector((0, 0, -.15)))
    for x, sg in ((A - .06, 1), (B + .06, -1)):
        q = Big(); q.land((-.27, .27), (-1.86, 0), lambda X, Y: .035 * np.sin(X * 34) * (1 - .3 * Y) + .02 * np.sin(Y * 2), "#6f79a6", "cloth", (34, 16)); o = q.make("curtain", ink=0); o.data.transform(RX(PI / 2)); o.data.materials[0].use_backface_culling = False; o.matrix_world = TR((x, 2.46, z1 + .25)); moving(o, swing(.05, .8, "X", x))
    # outside: roofs and a few lit windows in the dark
    g = Big(); R = random.Random(5); [(g.box((w_, 3, h), (x, 9 + (i % 3) * 3, h / 2 - 2), "#2a3352", "concrete", .01, n=1), [g.box((.4, .04, .55), (x - w_ / 2 + .7 + .9 * a, 7.47 + (i % 3) * 3, 0 + 1.4 * b_), "#ffcf8a", "glow", .004, n=1, a=1.3) for a in range(int(w_ / .9) - 1) for b_ in range(3) if R.random() < .35]) for i, (x, w_, h) in enumerate(((-3.5, 4, 5.4), (.4, 3.4, 4.6), (3.8, 3.6, 6.0), (7.4, 4, 5.2), (-7.5, 4, 6.2)))]; g.make("outside", ink=0)
    lamp("SPOT", (-.35, 5.4, 4.5), 1500, "#9db8ff", (.25, .1, .2), .5, 50, blend=.3); lamp("SPOT", L0 + Vector((.40, -.10, .33)), 150, "#ffc27a", (D + .9, 1.5, 0), .3, 120); lamp("AREA", (wx, 2.4, 1.8), 14, "#8fb2ff", (.2, -.6, .4), 1.1); shaft((wx - .05, 2.5, 2.45), (.15, .0, .05), 1.15, 1.9, "#8fb4ff", .14); glow(L0 + Vector((.38, -.14, .34)), .55, "#ffc27a", .34)
    for i in range(2): o = shaft((wx - .45 + .35 * i, 2.62, 2.5), (wx - .05 + .35 * i, 2.61, 1.1), .10, .16, "#c8dcff", .30)   # reflections on the glass
    SPOTS["room"] = dict(rug=(0, 0, -60, 0), bed=(2.28, 1.25, -90, .49), bedside=(1.80, .72, 180, 0), bin=(-1.30, .28, 180, 0)); WIND["room"] = (.05, 0)

# ------------------------------------------------------------------ 2 the friends' warm room
@place("den")
def den():
    """a warm living room: sofa at the back (seats x -.95, 0, .95, y 1.62, z .0), low table (.05, .62, top .44), television left (-2.25, .25), open door right in the back wall (x 1.75 to 2.65) with cold blue morning behind it"""
    g = Big(); planks(g, (-4.2, 4.0), (-6.0, 2.6), "#8a5a38"); g.make("floor"); g = Big(); W_ = "#b0603c"; H_ = 8.5; A, B = 1.72, 2.68
    for x0, x1, a, b in ((-4.2, A, 0, H_), (B, 4.0, 0, H_), (A, B, 2.2, H_)): g.box((x1 - x0, .14, b - a), ((x0 + x1) / 2, 2.67, (a + b) / 2), W_, "concrete", .002, n=1)
    g.box((.14, 8.6, H_), (3.97, -1.7, H_ / 2), shade(W_, .85), "concrete", .004, n=1); g.box((.14, 8.6, H_), (-4.17, -1.7, H_ / 2), shade(W_, .85), "concrete", .004, n=1); g.box((5.9, .05, .18), (-1.25, 2.58, .09), "#5a2c22", "wood", .01); [g.box((.10, .20, 2.25), (x, 2.60, 1.12), "#e2d2b4", "wood", .015) for x in (A - .04, B + .04)]; g.box((1.14, .20, .12), ((A + B) / 2, 2.60, 2.24), "#e2d2b4", "wood", .015); g.box((.07, .92, 2.12), (B + .03, 2.10, 1.08), "#2f5a68", "wood", .02); g.ball(.04, (B - .03, 1.74, 1.04), "#e0b34c", "metal")
    S = "#38505f"; g.box((3.1, .95, .34), (0, 1.78, .25), S, "cloth", .06); g.box((3.1, .28, .72), (0, 2.22, .64), S, "cloth", .10); [g.box((.28, .98, .62), (e * 1.66, 1.76, .36), shade(S, .9), "cloth", .10) for e in (1, -1)]; [g.box((.96, .78, .14), (.98 * i, 1.68, .43), shade(S, 1.18), "cloth", .055) for i in (-1, 0, 1)]; g.box((.42, .16, .40), (-1.28, 1.98, .72), "#e0a23c", "cloth", .07, rot=RY(.2)); g.box((.42, .16, .40), (1.30, 1.98, .72), "#c94f4a", "cloth", .07, rot=RY(-.25)); [g.on((.08, .08, .10), e * 1.5, 1.45, 0, "#2a1a14", "woodz") for e in (1, -1)]
    g.box((3.0, 1.9, .02), (0, .35, .010), "#8c3a34", "cloth", .008); g.box((2.76, 1.66, .024), (0, .35, .010), "#e0b070", "cloth", .008); g.box((2.62, 1.52, .028), (0, .35, .010), "#a2483c", "cloth", .008); g.on((1.25, .62, .06), .05, .62, .38, "#6b4128", "wood", r=.02); [g.on((.06, .06, .38), .05 + p * .55, .62 + q * .24, 0, "#472a1a", "woodz") for p in (1, -1) for q in (1, -1)]
    [g.rod((x, y, .44), (x, y, .56), .036, c, "metal") for x, y, c in ((-.42, .70, "#d8433a"), (-.30, .80, "#4aa3d8"), (.55, .78, "#58c47a"))]; g.rod((-.02, .72, .44), (-.02, .72, .52), .09, "#f2ecda", "plain", r2=.145, nu=20); [g.rock((.07, .06, .05), (-.02 + R_ * .09, .72 + Q_ * .07, .53 + .012 * i), "#ffd98a", "paper", seed=i, nu=8) for i, (R_, Q_) in enumerate(((0, 0), (.8, .3), (-.8, .2), (.3, -.8), (-.4, -.7), (.1, .8)))]; g.box((.30, .30, .035), (.36, .46, .458), "#c99a5a", "paper", .004, rz=.3)
    X = -2.30; g.on((.42, 1.7, .46), X - .1, .30, 0, "#4a2c1e", "wood", r=.02); g.box((.07, 1.62, .96), (X, .30, 1.02), "#15171f", "metal", .02); g.box((.01, 1.50, .84), (X + .040, .30, 1.02), "#74c8ff", "glow", .004, a=2.4); [g.box((.012, .30, .10), (X + .046, .30 + a, 1.02 + b), c, "glow", .004, a=2.6) for a, b, c in ((-.45, -.25, "#7dff8e"), (.35, -.10, "#ffe14a"), (.05, .22, "#ff5a8a"), (-.2, .05, "#b48cff"))]
    for x, z, c, w_, h_ in ((-1.35, 2.35, "#22305a", .62, .84), (-.45, 2.45, "#d9a43c", .52, .62), (.55, 2.38, "#2f6d5a", .66, .86)): g.box((w_ + .07, .04, h_ + .07), (x, 2.585, z), "#2a1a14", "wood", .01); g.box((w_, .045, h_), (x, 2.580, z), c, "paper", .004); g.ball(.14, (x, 2.553, z + .05), shade(c, 1.7), "paper", (1, .05, 1)); g.box((w_ * .6, .01, .03), (x, 2.552, z - h_ * .32), "#f4ead6", "paper", .003)
    shelf(g, -2.9, 2.46, 1.7, 1.2); shelf(g, -2.9, 2.46, 2.2, 1.0); g.rod((1.42, 2.36, 0), (1.42, 2.36, 1.55), .02, "#d9b46a", "metal"); g.rod((1.42, 2.36, 1.50), (1.42, 2.36, 1.82), .20, "#ffd9a0", "glow", r2=.13, a_=1.6); g.rod((1.42, 2.36, 0), (1.42, 2.36, .03), .15, "#d9b46a", "metal"); [(g.rod((-3.6 + i * .34, 2.50, 3.35 - .10 * math.sin(i * PI / 3.5) ** 2), (-3.26 + i * .34, 2.50, 3.35 - .10 * math.sin((i + 1) * PI / 3.5) ** 2), .006, "#2a1a14", nu=4), g.ball(.032, (-3.6 + i * .34, 2.48, 3.30 - .10 * math.sin(i * PI / 3.5) ** 2), ("#ffcf6a", "#ff9a5a", "#ffe6a8")[i % 3], "glow", nu=8, a=3.5)) for i in range(15)]; g.make("furniture")
    g = Big(); R = random.Random(8); g.box((9, 7, .06), (2.5, 6.2, -.06), "#46587a", "wet", .004, n=1); g.on((3.4, 3, 5.4), 4.6, 11, 0, "#40557e", "concrete", r=.02); g.on((3, 3, 4.2), 1.3, 12, 0, "#4a608a", "concrete", r=.02); [g.box((.5, .04, .7), (3.6 + .8 * a, 9.46, 1.2 + 1.4 * b), "#ffcf8a", "glow", .004, n=1, a=1.2) for a in range(3) for b in range(3) if R.random() < .4]; tree(g, R, 3.0, 7.0, 0, .9, "#38556a"); g.make("outside", ink=0)
    lamp("POINT", (1.42, 2.1, 1.66), 70, "#ffb463", size=.7); lamp("AREA", (X + .3, .3, 1.1), 85, "#7cc4ff", (.2, 1.2, .8), 1.0, flicker=.55); lamp("AREA", (-.4, .2, 4.2), 210, "#ffae62", (0, .6, 0), 2.4); lamp("AREA", (2.2, 3.4, 2.0), 170, "#7fb0ff", (1.7, .4, .4), 1.2); shaft((2.2, 2.7, 2.1), (1.9, .9, .05), .9, 1.7, "#9cc4ff", .22); glow((1.42, 2.1, 1.66), .75, "#ffc27a", .42); SPOTS["den"] = dict(friends=((-.95, 1.72), (0, 1.76), (.95, 1.72)), him=(.62, -.10, 180), shadow=(-.58, -.10, 0), door=(2.2, 2.3, 90), table=(.30, .50, .47)); WIND["den"] = (.04, 0)

# ------------------------------------------------------------------ 3 the wet road
PUDDLES = [(-15.0, -1.3, 1.0), (-8.2, -1.25, 1.15), (-4.0, -1.9, .7), (0., -1.2, 1.1), (4.2, -1.3, .9), (8.4, -1.25, 1.15), (13.0, -2.0, .9)]
@place("road")
def road():
    """the wet street, runs along x (to the right the hill). People run at y -1.2. Houses at y 3.2 and at y -9.6 (never put the camera below y -9). Puddles: world.PUDDLES. Kerb at y 1.27 (.13 high)"""
    PL.street(); g = Big(); R = random.Random(3)
    [lookbox(g, x, 3.2, 0, 4.7, h, c, .35, 20 + i) for i, (x, h, c) in enumerate(((20.2, 6.4, "#54505e"), (25.2, 5.2, "#5d4149"), (30.2, 7.0, "#4c4a5c"), (-19.6, 6.8, "#4c4a5c"), (-24.5, 5.6, "#5d4149")))]; g.box((26, 1.9, .12), (32, 2.28, .06), "#525666", "wet", .01, n=1); g.box((14, 1.9, .12), (-26, 2.28, .06), "#525666", "wet", .01, n=1); g.make("morehouses", ink=.006)
    g = Big(); [lookbox(g, x, 3.2, 0, 4.8, h, c, .4, 50 + i) for i, (x, h, c) in enumerate(((-31, 6, "#4c4a5c"), (-26, 7.2, "#5d4149"), (-21, 5.4, "#54505e"), (-16, 6.8, "#6d4538"), (-11, 5.6, "#4c4a5c"), (-6, 7.4, "#5d4149"), (-1, 6.0, "#54505e"), (4, 7.0, "#6d4538"), (9, 5.4, "#4c4a5c"), (14, 6.6, "#5d4149"), (19, 7.4, "#54505e"), (24, 5.8, "#6d4538")))]; g.box((62, 1.9, .12), (-3, 2.28, .06), "#525666", "wet", .01, n=1); g.box((62, .16, .16), (-3, 1.27, .05), "#7a7d8b", "concrete", .03); o = g.make("across", ink=.006); o.matrix_world = TR((0, -6.4, 0)) @ RZ(PI)
    g = Big(); g.box((90, 9.2, .06), (0, -3.25, -.045), "#2c303d", "wet", .004, n=1); [g.box((1.1, .10, .004), (13 + i * 2.6, -2.0, .003), "#a9a48f", "wet", .001, n=1) for i in range(12)]; [g.box((1.1, .10, .004), (-10.6 - i * 2.6, -2.0, .003), "#a9a48f", "wet", .001, n=1) for i in range(8)]; [(g.box((.62, .42, .012), (x, .98, .004), "#1b1d26", "metal", .004), [g.box((.55, .025, .016), (x, .83 + .06 * i, .006), "#3d4150", "metal", .004) for i in range(6)]) for x in (-13, 6.5, 17)]; g.box((.8, 9, .004), (-9.6, -3.2, .0032), "#8f8c80", "wet", .001, n=1); g.make("roadmore", ink=0)
    g = Big()
    for i, (x, y, r) in enumerate(PUDDLES): n = 40; P = [(x, y, .009)] + [(x + math.cos(a) * r * (1 + .16 * math.sin(3 * a + i) + .08 * math.sin(5 * a + 2 * i)), y + math.sin(a) * r * .50 * (1 + .14 * math.sin(2 * a + i)), .008) for a in np.linspace(0, 2 * PI, n + 1)[:-1]]; put(g, P, [(0, 1 + j, 1 + (j + 1) % n) for j in range(n)], "#0d1424", "water", 0, True, False)
    g.make("puddles", ink=0)
    for x, y, d in ((-11.2, 1.62, -1), (12.2, 1.62, -1), (21.5, 1.62, -1), (-5.6, -7.95, 1), (7.0, -7.95, 1), (17.5, -7.95, 1)):   # more street lamps on both sides
        g = Big(); g.on((.34, .34, .30), x, y, .05, "#2b2e3a", "metal", r=.05); g.rod((x, y, .2), (x, y, 3.55), .052, "#2b2e3a", "metal", r2=.040); g.rod((x, y, 3.5), (x, y + d * .30, 3.80), .032, "#2b2e3a", "metal"); g.rod((x, y + d * .30, 3.80), (x, y + d * .62, 3.82), .030, "#2b2e3a", "metal"); g.rod((x, y + d * .62, 3.84), (x, y + d * .62, 3.66), .07, "#2b2e3a", "metal", r2=.21); g.ball(.10, (x, y + d * .62, 3.63), "#ffe0a4", "glow", a=9.); g.make("post"); shaft((x, y + d * .62, 3.62), (x, y + d * .62, .05), .5, 3.2, "#ffd39a", .16); glow((x, y + d * .62 - .1, 3.63), .85, "#ffd39a", .45); abs(x) < 13 and lamp("SPOT", (x, y + d * .62, 3.55), 800, "#ffc987", (x, y + d * 1.4, 0), .5, 125)
    g = Big(); [(tree(g, R, x, 2.25, .12, 1.05, "#5a5a34"), g.box((.9, .9, .05), (x, 2.25, .13), "#2f2a26", "earth", .01)) for x in (-6.9, 7.9, 16.4)]; [g.box((.9, .32, .30), (x, -7.95, .27), "#7a4a3a", "stone", .02) for x in (0, 11)]; [g.rock((.5, .4, .4), (x + q, -7.95, .52), "#4f6a3c", "leaf", seed=int(q * 9) + 3, nu=10, rough=.4) for x in (0, 11) for q in (-.25, .2)]; g.make("trees", ink=.007)
    g = Big(); hillfar(g, 78., -2., 34.); g.make("hillfar", ink=0); haze(9.2, "#3a4468", .25, (-34, 40), (0, 8)); WIND["road"] = (.35, 0)
def hillfar(g, x0, y0, h, rx=30., ry=34., route=None):
    """his hill seen from the town: a dark mound with the zigzag road and its small lamps up to the top"""
    f = lambda X, Y: -2 + h * np.exp(-((X - x0) / rx) ** 2 - ((Y - y0) / ry) ** 2) + .8 * np.sin(X * .21) * np.cos(Y * .17); Rt = route or [(x0 - 40, y0 + 6), (x0 - 27, y0 - 12), (x0 - 20, y0 + 14), (x0 - 13, y0 - 9), (x0 - 7, y0 + 8), (x0, y0)]; path_on(g, f, Rt, (x0 - 46, x0 + 30), (y0 - 60, y0 + 60), (150, 210), 1.0, "#26324a")
def path_on(g, f, Rt, xs, ys, n, w, base):
    A = np.array(Rt, float)
    def near(x, y):
        d = np.full(len(x), 1e9)
        for a, b in zip(A, A[1:]): v = b - a; t = np.clip(((x - a[0]) * v[0] + (y - a[1]) * v[1]) / (v @ v), 0, 1); d = np.minimum(d, np.hypot(x - a[0] - t * v[0], y - a[1] - t * v[1]))
        return d
    def col(x, y, z): k = np.clip((w * 1.35 - near(x, y)) / (w * .5), 0, 1)[:, None]; r = np.random.default_rng(3).uniform(.82, 1.18, (len(x), 1)); return np.array(lin(base))[None, :3] * r * (1 - k) + np.array(lin("#8d93aa"))[None, :3] * k
    g.land(xs, ys, f, col, "grass", n)
    for a, b in zip(A, A[1:]):
        L = np.linalg.norm(b - a); m = max(2, int(L / 5))
        for i in range(m): p = a + (b - a) * (i + .5) / m; z = float(f(np.array([p[0]]), np.array([p[1]]))[0]); g.rod((p[0], p[1], z), (p[0], p[1], z + 1.5), .07, "#1a2034", "metal", nu=5); g.ball(.26, (p[0], p[1], z + 1.7), "#ffc56a", "glow", nu=8, a=5.)

# ------------------------------------------------------------------ 4 the hill. The road climbs to the right, the broken lamp stands at x 0, halfway
TOP = (38., 46.)
@place("hill")
def hill():
    """the steep road (slope .36, height = shots.HILL(x, y)), people at y -1 .. 1, x -22 .. 32. Broken lamp: foot (0, 1.42), its head hangs at (-.82, .95). Right behind: the hill with the zigzag road up to the top; left behind: the city far below"""
    H = HILL; GROUND["hill"] = H; Hn = lambda X, Y: HILLSLOPE * X + .03 * np.sin(X * .9); R = random.Random(6)
    def land(X, Y): u = np.clip((X + 3) / 9, 0, 1); u = u * u * (3 - 2 * u); far = np.maximum(0, Y - 1.75); nr = np.maximum(0, -1.75 - Y); edge = np.clip((np.abs(Y) - 1.62) / .5, 0, 1); return Hn(X, Y) - .07 + edge * (.12 + .10 * np.sin(X * 1.7 + Y) * np.sin(Y * 1.3)) + far * (.34 * u - .42 * (1 - u)) - .30 * nr ** 1.12
    g = Big(); g.land((-26, 36), (-17, 11), land, lambda x, y, z: np.array(lin("#3c5238"))[None, :3] * (1 + .30 * np.sin(x * 1.9 + 1.7 * np.sin(y * 1.3)) * np.sin(y * 2.3))[:, None], "grass", (230, 110)); g.make("land", ink=0)
    g = Big(); g.land((-26, 36), (-1.55, 1.62), Hn, "#3a4054", "wet", (190, 10)); g.make("road", ink=0); g = Big(); a = math.atan(HILLSLOPE)
    for i in range(78): x = -25.6 + i * .79; [g.box((.76, .17, .17), (x, y, H(x, y) + .03), vary("#7c8094", .12), "concrete", .025, rot=RY(-a)) for y in (1.70, -1.63)]
    [g.box((.95, .09, .008), (-24 + 2.5 * i, .02, H(-24 + 2.5 * i, 0) + .004), "#8f8c80", "wet", .002, rot=RY(-a), n=1) for i in range(23) if not -2 < -24 + 2.5 * i < 2.6]
    for pts in (((-1.4, .5), (-.9, .2), (-.5, .45), (.1, .15), (.5, .4)), ((.9, -.9), (1.3, -.6), (1.9, -.8), (2.3, -.5)), ((-2.6, -.7), (-2.1, -.9), (-1.6, -.6))): g.rope([(x, y, H(x, y) + .003) for x, y in pts], .010, "#12141e", "rubber", nu=5)   # the cracks he once fell beside
    g.make("kerb", ink=.006)
    # the lamp that is broken: the pole has a kink, the head hangs on its cable
    g = Big(); z = H(0, 1.4); g.on((.46, .46, .34), 0, 1.45, z - .10, "#6f7488", "concrete", r=.03); g.on((.28, .28, .26), 0, 1.45, z + .22, "#262a38", "metal", r=.03); K_ = Vector((.10, 1.42, z + 2.62)); E_ = Vector((-.82, .98, z + 3.02)); g.rod((0, 1.45, z + .3), K_, .068, "#2d3244", "metal", r2=.055); g.ball(.075, K_, "#1d2130", "rust"); g.rod(K_, E_, .052, "#2d3244", "metal", r2=.036); [g.rod((0 + .10 * q / 2.3, 1.45 - .03 * q / 2.3, z + .35 + q), (0 + .10 * q / 2.3, 1.45 - .03 * q / 2.3, z + .43 + q), .078, "#a8653a", "rust") for q in (.25, 1.35, 2.0)]; g.box((.34, .03, .24), (.045, 1.36, z + 1.35), "#c8a23c", "metal", .01, rot=RY(.22)); g.box((.22, .01, .035), (.045, 1.34, z + 1.38), "#1a1a22", "metal", .004, rot=RY(.22)); g.box((.14, .01, .035), (.045, 1.34, z + 1.31), "#1a1a22", "metal", .004, rot=RY(.22)); [g.rod((.3 * s, 1.45 + .1 * s, z), (.36 * s + .05, 1.5, z + .07), .012, "#9fc4d8", "glass", r2=.002, nu=4) for s in (1, -1, 1.6, -1.4)]; g.make("lamppost", ink=.012)
    g = Big(); g.rod((0, 0, 0), (.03, 0, -.52), .011, "#11131c", "rubber", nu=6); g.rod((.03, 0, -.50), (.03, 0, -.74), .06, "#2d3244", "metal", r2=.24, nu=18); g.ball(.10, (.03, 0, -.77), "#ffdc98", "glow", a=7.); [g.rod((.03 + math.cos(q) * .20, math.sin(q) * .20, -.74), (.03 + math.cos(q) * .16, math.sin(q) * .16, -.88), .012, "#bcd8e8", "glass", r2=.002, nu=4) for q in (.4, 1.9, 3.4, 5.2)]; o = g.make("lamphead", ink=.012); o.matrix_world = TR(E_); moving(o, swing(.09, 1.3, "Y")); lamp("SPOT", E_ + Vector((.03, 0, -.74)), 620, "#ffc272", (-.45, .1, z - .2), .5, 130, flicker=.35); lamp("POINT", E_ + Vector((.03, -.1, -.85)), 26, "#ffb85e", size=.5, flicker=.35); glow(E_ + Vector((.03, -.05, -.77)), .85, "#ffc272", .5); shaft(E_ + Vector((.03, 0, -.76)), (-.75, .5, z - .1), .4, 2.3, "#ffc98a", .16)
    g = Big(); Lz = lambda x, y: float(land(np.array([[x]]), np.array([[y]]))[0, 0]); tufts(g, R, 210, (-20, 30), (2.0, 5.5), Lz); tufts(g, R, 230, (-20, 30), (-5.0, -1.95), Lz); g.make("tufts", ink=0); g = Big()
    for i in range(46): x = R.uniform(-22, 32); y = R.choice((R.uniform(2.0, 6.5), R.uniform(-6.5, -2.1))); k = R.uniform(.18, .75); g.rock((k * 1.3, k, k * .8), (x, y, Lz(x, y) + k * .10), vary("#6a6c80", .15), seed=i, nu=14)
    g.make("stones", ink=.009); g = Big(); [tree(g, R, x, y, Lz(x, y), k, "#33503c") for x, y, k in ((-9.5, 3.6, 1.0), (6.2, 4.6, 1.25), (12.5, 3.4, 1.05), (19.5, 4.4, 1.2), (-16.5, 3.2, 1.1), (26, 3.6, 1.0))]; g.make("trees", ink=.010)
    g = Big(); f = lambda X, Y: -13 + 48 * np.exp(-((X - TOP[0]) / 23) ** 2 - ((Y - TOP[1]) / 30) ** 2) + 1.1 * np.sin(X * .23 + 1) * np.cos(Y * .19); path_on(g, f, [(46, 14), (25, 24), (50, 31), (27, 36), (44, 41), TOP], (2, 82), (11, 84), (190, 170), 1.15, "#2f4438")
    for i in range(70): x, y = R.uniform(14, 66), R.uniform(16, 60); z = float(f(np.array([x]), np.array([y]))[0]); k = R.uniform(1.2, 2.6); z > -8 and (g.rod((x, y, z - .2), (x, y, z + .5 * k), .14, "#241c1c", "woodz", nu=5), [g.rod((x, y, z + (.35 + .55 * j) * k), (x, y, z + (1.25 + .5 * j) * k), (.62 - .15 * j) * k, vary("#24382f", .15), "leaf", r2=.02, nu=7) for j in range(3)])
    z = float(f(np.array([TOP[0]]), np.array([TOP[1]]))[0]); g.rod((*TOP, z), (*TOP, z + 3.2), .10, "#1a2034", "metal", nu=6); g.ball(.55, (*TOP, z + 3.4), "#ffdc90", "glow", a=9.); g.make("top", ink=0); glow((TOP[0], TOP[1] - 1, z + 3.4), 4.2, "#ffd084", .55)
    g = Big(); city(g, (-46, 40), (86, 150), -17., 150, 12); g.make("city", ink=0); [o.__setitem__("name", "hillhaze") for o in (haze(72, "#8a6a90", .55, (-420, 34), (-20, 4)), haze(160, "#ff9c62", .55, (-900, 700), (-18, 26)))]; [cloud(*q) for q in ((-20, 150, 30, 34, "#d88a78", .40, 1.0, 5), (30, 152, 44, 42, "#8a78b8", .34, 1.4, 22), (4, 148, 20, 26, "#ffb07a", .42, .8, 40), (62, 150, 56, 46, "#6a6ab0", .30, 1.2, 12))]
    SPOTS["hill"] = dict(fall=(-.35, 0, 0, 0)); WIND["hill"] = (.45, .05)

# ------------------------------------------------------------------ 5 the summit
@place("summit")
def summit():
    """the top: he arrives from the camera side (y -4) and stops at (0, 0). The edge is at y 2, the city and the sun lie behind it, far below. The lamp of the summit stands at (1.95, .9)"""
    R = random.Random(9); f = lambda X, Y: .05 * np.sin(X * 1.1) * np.sin(Y * 1.3) * np.clip((np.abs(X) - 1.0) / 1., 0, 1) - .55 * np.maximum(0, np.hypot(X * .55, np.maximum(0, Y + .2)) - 2.2) ** 1.5 - .02; Lz = lambda x, y: float(f(np.array([[x]]), np.array([[y]]))[0, 0]); g = Big(); g.land((-14, 14), (-10, 9), f, lambda x, y, z: np.array(lin("#5d6a3e"))[None, :3] * (1 + .25 * np.sin(x * 2.1 + y) * np.sin(y * 2.7))[:, None], "grass", (120, 90)); g.make("land", ink=0)
    g = Big(); g.land((-.95, .95), (-10, .9), lambda X, Y: X * 0 + .0, "#6a6a78", "wet", (12, 60)); g.make("road", ink=0); g = Big(); [g.rock((R.uniform(.25, .9), R.uniform(.25, .7), R.uniform(.2, .55)), (x, y, Lz(x, y) + .05), vary("#7d7684", .15), seed=i, nu=18) for i, (x, y) in enumerate(((-1.7, 1.4), (-2.6, .4), (1.4, 1.9), (2.9, .2), (-1.3, -2.6), (1.6, -3.0), (.6, 2.2), (-.7, 2.1), (3.4, -1.7), (-3.4, -1.4)))]; X, Y = 1.95, .9; g.on((.34, .34, .26), X, Y, 0, "#6f7488", "concrete", r=.03); g.rod((X, Y, .2), (X, Y, 3.3), .055, "#2d3244", "metal", r2=.04); g.rod((X, Y, 3.28), (X - .55, Y, 3.45), .03, "#2d3244", "metal"); g.rod((X - .55, Y, 3.47), (X - .55, Y, 3.30), .06, "#2d3244", "metal", r2=.19); g.ball(.09, (X - .55, Y, 3.27), "#ffe0a4", "glow", a=6.); g.make("stones", ink=.010); g = Big(); tufts(g, R, 260, (-4.5, 4.5), (-4, 2.2), lambda x, y: Lz(x, y) if abs(x) > 1.05 else Lz(1.1, y) - .3, ("#7a8446", "#8f9450", "#5f7040")); g.make("tufts", ink=0)
    g = Big(); city(g, (-62, 62), (44, 150), -26., 300, 31, 20., .5); g.box((9, 200, .05), (-16, 100, -25.9), "#ffb070", "water", .01, n=1); g.make("city", ink=0); g = Big()
    for i in range(9): g.rock((R.uniform(40, 70), 20, R.uniform(14, 26)), (-120 + i * 31, 190 + (i % 2) * 15, -26), ("#6a5f8c", "#7a6890")[i % 2], seed=60 + i, nu=24, edgy=.5)
    g.make("range", ink=0); haze(40, "#ffb27a", .30, (-90, 90), (-30, -6)); haze(175, "#ffb068", .75, (-260, 260), (-30, 26)); glow((26, 172, 8), 34, "#ffc060", .75); glow((26, 171, 8), 10, "#fff0b8", .98); [shaft((26, 60, 6), (x, 30, -14), 1.5, 8, "#ffd08a", .10) for x in (-14, 0, 12)]; [cloud(*q) for q in ((-40, 165, 30, 46, "#ff9a78", .5, 1.2, 8), (30, 166, 42, 56, "#ffb890", .45, 1., 30), (-6, 164, 20, 40, "#ffd0a0", .5, .8, 50), (70, 165, 62, 50, "#b890c0", .4, 1.4, 18))]; lamp("SPOT", (X - .55, Y, 3.2), 160, "#ffc987", (.9, .3, 0), .5, 110); WIND["summit"] = (.55, .15)

# ------------------------------------------------------------------ own effects (methods of stick_fx.Fx, so fx=[dict(k="splash", ...)] works)
def f_splash(s, e, t, tr, R, at, K, cam, right, upv, vd, _):
    D = e.get("dur", .75); u = t / D
    if u >= 1: return
    lx, ly = e.get("lean", (0, 0)); n = 34; J = R.uniform(.55, 1.25, n); r0, h0 = K * (.10 + .62 * (1 - (1 - u) ** 2)), K * .62 * math.sin(PI * min(1, u * 1.25 + .06)) * (1 - u) ** .5; P, A = [], []
    for ring, (q, z, a) in enumerate(((.72, 0, .55), (1., .55, .50), (1.22, 1., .0))): P += [(at[0] + math.cos(2 * PI * j / n) * r0 * q + lx * z * h0, at[1] + math.sin(2 * PI * j / n) * r0 * q * .8 + ly * z * h0, at[2] + .012 + z * h0 * J[j]) for j in range(n)]; A += [a * (1 - u) ** 1.3] * n
    s.put("soft", P, [(k * n + j, k * n + (j + 1) % n, (k + 1) * n + (j + 1) % n, (k + 1) * n + j) for k in (0, 1) for j in range(n)], e.get("crown", "#cfe6ff"), A)
    for q in range(e.get("n", 46)):
        a, v, w, r = R.uniform(0, 2 * PI), R.uniform(.5, 2.4) * K, R.uniform(1.2, 4.2) * K ** .7, R.uniform(.010, .030) * K ** .6; p = Vector((at[0] + (math.cos(a) * v + lx * 2.4) * t, at[1] + (math.sin(a) * v * .8 + ly * 2.4) * t, at[2] + .03 + w * t - 4.9 * t * t))
        if p.z > at[2]: d = Vector((math.cos(a) * v, math.sin(a) * v, w - 9.8 * t)).normalized(); s.streak("soft", p - d * r * 3.2, p + d * r, r * .8, e.get("col", "#e6f3ff"), cam, .9)
def f_wave(s, e, t, tr, R, at, K, cam, right, upv, vd, _):
    D = e.get("dur", .8); u = t / D; S = e.get("slope", 0.)
    if u >= 1: return
    n = 64; r = K * (.15 + 2.6 * (1 - (1 - u) ** 2.2)); h = .085 * K * (1 - u) ** 1.2; P, A = [], []
    for q, z, a in ((.62, 0, 0.), (.88, .55, .22), (1., 1., .60), (1.06, .25, .20), (1.16, 0, 0.)): P += [(at[0] + math.cos(2 * PI * j / n) * r * q, at[1] + math.sin(2 * PI * j / n) * r * q, at[2] + .02 + z * h * (1 + .10 * math.sin(j * 5 * 2 * PI / n)) + S * math.cos(2 * PI * j / n) * r * q) for j in range(n)]; A += [a * (1 - u) ** .9] * n
    N_ = [ss(((Vector(p) - cam).length - 1.3) / 1.4) for p in P]; near = [min(N_[k * n + j] for k in range(5)) for j in range(n)]; A = [a * min(near[(q - 1) % n], near[q % n], near[(q + 1) % n]) for q, a in enumerate(A)]   # never a wall of light in front of the lens
    s.put("soft", P, [(k * n + j, k * n + (j + 1) % n, (k + 1) * n + (j + 1) % n, (k + 1) * n + j) for k in range(4) for j in range(n)], e.get("col", "#ffce62"), A)
def f_lift(s, e, t, tr, R, at, K, cam, right, upv, vd, _):
    D = e.get("dur", 1.6)
    if t > D: return
    for q in range(e.get("n", 46)):
        a, d, h, r, w = R.uniform(0, 2 * PI), K * R.uniform(.25, 2.0), K * R.uniform(.15, 1.25), R.uniform(.008, .026), R.uniform(0, 6); k = 1 - math.exp(-3.2 * max(0, t - d * .10)); z = h * k - 1.6 * max(0, t - D * .6) ** 2
        if k > .02 and z > 0: p = np.array((at[0] + math.cos(a) * d, at[1] + math.sin(a) * d, at[2] + z)); s.put("glow" if q % 3 == 0 else "soft", TETRA[0] * r * (1 - .5 * t / D) @ np.array(Matrix.Rotation(w + tr * 2.2, 3, "Z")).T + p, TETRA[1], "#ffb52a" if q % 3 == 0 else "#dcecff", 1.)
def f_goldfly(s, e, t, tr, R, at, K, cam, *_):
    D = e.get("dur", .6); A0 = Vector(at); L = cam - A0
    if t > D * 1.6: return
    for q in range(e.get("n", 40)):
        sp, a, b, r = R.uniform(.55, 1.5), R.normal(0, .62), R.normal(0, .62), R.uniform(.05, .16) * K; u = t / D * sp
        if u > .93: continue
        sd = L.cross(Vector((0, 0, 1))).normalized(); up = sd.cross(L).normalized(); w = 1 - (1 - min(1, u)) ** 1.5; p = A0 + L * w + (sd * a + up * (b + .35)) * L.length * .42 * u * (1 - .45 * u); Q = TETRA[0] * np.array((r, r * .75, r * .30)) @ np.array(Matrix.Rotation(R.uniform(0, 6) + t * R.uniform(3, 9), 3, Vector(R.normal(size=3)))).T; P = Q + np.array(p); c0 = np.array(lin(("#ffc73a", "#ffb428", "#ffd860")[q % 3])[:3])
        for f in TETRA[1]:   # every side has its own light, so it is a piece and not paper
            a_, b_, c_ = P[list(f)]; nn = np.cross(b_ - a_, c_ - a_); nn = nn / (np.linalg.norm(nn) + 1e-9); nn = nn if nn @ (np.array(cam) - a_) > 0 else -nn; s.put("soft", P[list(f)], [(0, 1, 2)], tuple(c0 * (.34 + .72 * clamp(nn @ np.array((-.35, -.45, .82)) * .5 + .5) ** 1.6)), 1.)
def f_storm(s, e, t, tr, R, at, K, cam, right, upv, vd, CAST):
    n = e.get("n", 260); b = e.get("box", (6, 4, 6)); c = e.get("at") or (cam.x + vd.x * 4.5, cam.y + vd.y * 4.5, 0); U, W = R.uniform(-1, 1, (n, 3)), R.uniform(0, 1, (n, 3)); o = tr; lam = 1.; S = e.get("slope", 0.)
    for a, b_, k in e.get("slow", ()): o -= clamp(tr - a, 0, b_ - a) * (1 - k); lam = k if a <= tr < b_ else lam
    w = CAST[e["who"]] if e.get("who") else None; q0 = w.root.translation if w else None; dr = Vector((e.get("slant", .10), 0, -1)).normalized(); f = 1.
    for q in range(n):
        z = b[2] - ((W[q][0] * b[2] + o * 11 * (.85 + .3 * W[q][1])) % b[2]); x = c[0] + (((U[q][0] + 1) * b[0] - (c[0] % (2 * b[0]))) % (2 * b[0])) - b[0]; p = Vector((x - z * dr.x, c[1] + U[q][1] * b[1], z)); p.z += S * p.x
        if w: d = Vector((p.x - q0.x, p.y - q0.y, 0)); L_ = d.length; hz = p.z - q0.z; k = max(0, 1 - L_ / .85) * ss(1 - max(0, hz - 1.9) / .8); p += (d / max(L_, .05)) * k * .62
        L_ = (.22 + .16 * W[q][2]) * (.28 + .72 * lam); nr = (p - cam).length
        if z > .1: nr > 1.6 and s.streak("soft", p - dr * L_, p, (.0036 + .002 * W[q][1]) * (1 + 1.2 * (1 - lam)), "#cfe0f8", cam, (.46 + .3 * (1 - lam)) * min(1., (nr - 1.6) / .8))
        elif nr > 1.6: r = .02 + .05 * (.1 - z) * 10; s.put("soft", [(p.x + math.cos(2 * PI * j / 14) * i, p.y + math.sin(2 * PI * j / 14) * i, p.z - z + .02) for i in (r, r + .010) for j in range(14)], [(j, (j + 1) % 14, 14 + (j + 1) % 14, 14 + j) for j in range(14)], "#cfe0f8", .5)
def f_trail(s, e, t, tr, R, at, K, cam, right, upv, vd, CAST):
    if t > e.get("dur", 9): return
    c = CAST[e["who"]]; N = 13; col = e.get("col", "#ffb52a"); al = e.get("a", .55) * min(1, t / .15 + .1); Q = [c.at(max(0, (tr - .030 * j) * 30)) for j in range(N)]; J = [c.bones(*q)["J"] for q in Q]
    for i, w0, get in ((0, .055, lambda j: j[2] @ j[0][0][2]), (1, .055, lambda j: j[2] @ j[0][1][2]), (2, .10, lambda j: j[2] @ (j[4] - Vector((.08, 0, .16))))):
        P, A = [], []; T_ = [get(j) for j in J]
        for j, p in enumerate(T_): d = T_[max(j - 1, 0)] - T_[min(j + 1, N - 1)]; o = d.cross(cam - p); o = o.normalized() if o.length > 1e-5 else upv; w = w0 * K * (1 - j / N); P += [tuple(p + o * w), tuple(p), tuple(p - o * w)]; k = al * (1 - j / (N - 1)) ** 1.4 * ss(j / 2); A += [0, k, 0]
        s.put("soft", P, [(3 * j + a, 3 * j + a + 1, 3 * j + a + 4, 3 * j + a + 3) for j in range(N - 1) for a in (0, 1)], col, A)
def f_bead(s, e, t, tr, R, at, K, cam, right, upv, vd, _):
    land, fall, high = e["land"], e.get("fall", .6), e.get("high", 1.2); r = .030 * K
    if tr < land: u = clamp((tr - land + fall) / fall); u > 0 and (lambda z: (s.put("soft", BALL[0] * np.array([(r, r, r * (1.5 + 1.1 * max(0, q[2])))for q in BALL[0]]) + np.array((at[0], at[1], z)), BALL[1], "#bfe0ff", .92), s.put("soft", BALL[0] * r * .34 + np.array((at[0], at[1], z + r * .3)) + np.array(right) * -r * .3 - np.array(vd) * r * 1.1, BALL[1], "#ffffff", 1.)))(at[2] + r + high * (1 - u ** 1.7))
    else: f_splash(s, dict(dur=.55, n=16), tr - land, tr, R, at, .42 * K, cam, right, upv, vd, _); [s.f_ring(dict(dur=.8, flat=1, col="#cfe6ff"), tr - land - .12 * i, tr, R, at, K * (.45 + .25 * i), cam, right, upv, vd, _) for i in range(2) if tr > land + .12 * i]
def f_breath(s, e, t, tr, R, at, K, cam, right, upv, vd, CAST):
    if t > e.get("dur", 9): return
    c = CAST[e["who"]]; ev = e.get("every", .62); fw = (c.HD.to_3x3() @ Vector((1, 0, 0))).normalized(); M = 18
    for q in range(3):
        a = t - (int(t / ev) - q) * ev; T_ = min(1.1, ev * 1.5)
        if not 0 <= a < T_ or t - a < 0: continue
        u = a / T_; m = c.headP + fw * (.24 + .42 * (1 - (1 - u) ** 2)) * c.k + Vector((0, 0, -.05 + .16 * u)); r = (.05 + .20 * u) * K; s.put("soft", [tuple(m)] + [tuple(m + (right * math.cos(2 * PI * j / M) + upv * math.sin(2 * PI * j / M)) * r * g) for g in (.5, 1.) for j in range(M)], [(0, 1 + j, 1 + (j + 1) % M) for j in range(M)] + [(1 + j, 1 + M + j, 1 + M + (j + 1) % M, 1 + (j + 1) % M) for j in range(M)], "#dfe8ff", [.42 * (1 - u)] + [.24 * (1 - u)] * M + [0.] * M)
def f_lace(s, e, t, tr, R, at, K, cam, right, upv, vd, CAST):
    c = CAST[e["who"]]; i = "LR".index(e.get("foot", "L")); M = shoemat(c, i); k = kv_(e.get("keys", [(0, 1)]), tr); a0 = M @ Vector((.045, 0, .170))
    for j in (0, 1):
        a, b = a0 + (M.to_3x3() @ Vector((0, (.012, -.012)[j], 0))), c.hw[j]; pts = [a.lerp(b, u) + Vector((0, 0, -.16 * (1 - k) * 4 * u * (1 - u))) for u in np.linspace(0, 1, 9)] + [b + Vector((0, 0, -.03)), b + Vector((.01, 0, -.09))]; P, F = tube(pts, .0085 * K, 7); s.put("solid", P, F, e.get("col", "#c9b48c")); P, F = tube(pts, .0135 * K, 7); s.put("ink", P, [f[::-1] for f in F], "#000000")
def kv_(K, t, d=0.):
    if K is None: return d
    if isinstance(K, (int, float)): return K
    v = K[0][1]
    for a, b in zip(K, K[1:]):
        if t >= b[0]: v = b[1]
        elif t > a[0]: return mix(a[1], b[1], ss((t - a[0]) / (b[0] - a[0])))
    return v
for f in (f_splash, f_wave, f_lift, f_goldfly, f_storm, f_trail, f_bead, f_breath, f_lace): setattr(Fx, f.__name__, f)
FRONT = {"storm", "bead", "breath", "lace", "trail"}

# ------------------------------------------------------------------ the big number and the day letters
def letters(t, size, depth, off=0.):
    c = bpy.data.curves.new("w", "FONT"); c.font = bpy.data.fonts.load(FONT, check_existing=True); c.body = t; c.size = size; c.align_x = "CENTER"; c.align_y = "CENTER"; c.extrude = depth; c.offset = off; c.resolution_u = 4; o = bpy.data.objects.new("w", c); bpy.context.scene.collection.objects.link(o); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); me.transform(RX(PI / 2)); me.materials.clear(); return me
def shining(nm, hi, lo):
    """self-lit letters: the front bright, the sides deep. value "lum" = how bright on the finished picture"""
    m = bpy.data.materials.new(nm); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.remove(n["Principled BSDF"]); e = n.new("ShaderNodeEmission"); g = n.new("ShaderNodeNewGeometry"); d = n.new("ShaderNodeVectorMath"); d.operation = "DOT_PRODUCT"; l.new(g.outputs["Normal"], d.inputs[0]); l.new(g.outputs["Incoming"], d.inputs[1]); a = n.new("ShaderNodeMath"); a.operation = "ABSOLUTE"; l.new(d.outputs["Value"], a.inputs[0]); r = n.new("ShaderNodeValToRGB"); E = r.color_ramp.elements; E[0].position = .25; E[0].color = (*lin(lo), 1); E[1].position = .92; E[1].color = (*lin(hi), 1); l.new(a.outputs[0], r.inputs[0]); l.new(r.outputs[0], e.inputs[0]); v = n.new("ShaderNodeValue"); v.name = "lum"; l.new(v.outputs[0], e.inputs[1]); l.new(e.outputs[0], n["Material Output"].inputs[0]); return m
def lum(m, k): m.node_tree.nodes["lum"].outputs[0].default_value = k / 2 ** bpy.context.scene.view_settings.exposure
def broken(mesh, n, seed):
    """cuts a solid into n pieces -> points, faces, number of the piece for every point, middle of every piece"""
    R = random.Random(seed); b0 = bmesh.new(); b0.from_mesh(mesh); bmesh.ops.remove_doubles(b0, verts=b0.verts[:], dist=1e-4); X = [v.co.x for v in b0.verts]; Z = [v.co.z for v in b0.verts]; S = [Vector((R.uniform(min(X), max(X)), R.uniform(-.03, .03), R.uniform(min(Z), max(Z)))) for _ in range(n)]; P, F, I, C = [], [], [], []
    for i, a in enumerate(S):
        b = b0.copy()
        for c in sorted((q for q in S if q is not a), key=lambda q: (q - a).length)[:13]:
            if not b.verts: break
            r = bmesh.ops.bisect_plane(b, geom=b.verts[:] + b.edges[:] + b.faces[:], plane_co=(a + c) / 2, plane_no=c - a, clear_outer=True); ed = [q for q in r["geom_cut"] if isinstance(q, bmesh.types.BMEdge)]; ed and bmesh.ops.triangle_fill(b, use_beauty=True, edges=ed)
        if len(b.faces) > 3: b.verts.index_update(); k = len(P); P += [tuple(v.co) for v in b.verts]; F += [tuple(k + v.index for v in f.verts) for f in b.faces]; I += [len(C)] * len(b.verts); q = sum((v.co for v in b.verts), Vector()) / len(b.verts); C.append(tuple(q))
        b.free()
    b0.free(); return np.array(P), F, np.array(I), np.array(C)

# ------------------------------------------------------------------ everything that is put on the picture for this film only
OWN, G_ = [], {}
def own(o, mat=None, shadow=False):
    if isinstance(o, bpy.types.Mesh): o = bpy.data.objects.new("own", o); bpy.context.scene.collection.objects.link(o)
    if mat: o.data.materials.clear(); o.data.materials.append(mat)
    o.visible_shadow = shadow; o.hide_render = True; OWN.append(o); return o
def light_(kind, col, size): d = bpy.data.lights.new("own", kind); d.color = lin(col); d.energy = 0; kind == "POINT" and setattr(d, "shadow_soft_size", size); kind == "AREA" and setattr(d, "size", size); return own(OB(d))
def OB(d): o = bpy.data.objects.new("own", d); bpy.context.scene.collection.objects.link(o); return o
def redo(me, P, F, smooth=True): me.clear_geometry(); me.from_pydata([tuple(p) for p in P], [], F); smooth and me.polygons.foreach_set("use_smooth", [True] * len(F)); me.update()
def bigown(f):
    a = len(PL.stick_build.MADE); g = Big(); f(g); o = g.make("own", ink=.010); del PL.stick_build.MADE[a:]; own(o, shadow=True); [own(c) for c in o.children]; return o
def shoemat(c, i):
    sd = "LR"[i]; W = c.bones(c.root, c.p, c.m); f = SP.rest()["foot" + sd][0]; return W["foot" + sd] @ c.inv["foot" + sd] @ TR((0, f.y, f.z - SP.ANK))
def air_in(m): g = next(n for n in m.node_tree.nodes if n.type == "GROUP" and n.node_tree and n.node_tree.name == "ST_AIR"); return g, g.inputs[0].links[0].from_socket
def rimlight(m, col, k, side=(.45, .75, .55), lo=.45, name="edge"):
    """light from behind that lies on one side of the body only. Not an outline"""
    n, l = m.node_tree.nodes, m.node_tree.links; g, src = air_in(m); w = n.new("ShaderNodeLayerWeight"); w.inputs[0].default_value = .5; r = n.new("ShaderNodeMapRange"); r.interpolation_type = "SMOOTHSTEP"; r.inputs[1].default_value = lo; r.inputs[2].default_value = .95; l.new(w.outputs["Facing"], r.inputs[0]); ge = n.new("ShaderNodeNewGeometry"); d = n.new("ShaderNodeVectorMath"); d.operation = "DOT_PRODUCT"; d.inputs[1].default_value = Vector(side).normalized(); l.new(ge.outputs["Normal"], d.inputs[0]); q = n.new("ShaderNodeMapRange"); q.interpolation_type = "SMOOTHSTEP"; q.inputs[1].default_value = -.10; q.inputs[2].default_value = .75; l.new(d.outputs["Value"], q.inputs[0]); a = n.new("ShaderNodeMath"); a.operation = "MULTIPLY"; l.new(r.outputs[0], a.inputs[0]); l.new(q.outputs[0], a.inputs[1]); v = n.new("ShaderNodeValue"); v.name = name; v.outputs[0].default_value = k; b = n.new("ShaderNodeMath"); b.operation = "MULTIPLY"; l.new(a.outputs[0], b.inputs[0]); l.new(v.outputs[0], b.inputs[1]); e = n.new("ShaderNodeEmission"); e.inputs[0].default_value = (*lin(col), 1); l.new(b.outputs[0], e.inputs[1]); s = n.new("ShaderNodeAddShader"); l.new(src, s.inputs[0]); l.new(e.outputs[0], s.inputs[1]); l.new(s.outputs[0], g.inputs[0])
def seethrough(m):
    if "ghost" in m.node_tree.nodes: return
    n, l = m.node_tree.nodes, m.node_tree.links; o = next(q for q in n if q.type == "OUTPUT_MATERIAL"); src = o.inputs[0].links[0].from_socket; t = n.new("ShaderNodeBsdfTransparent"); x = n.new("ShaderNodeMixShader"); v = n.new("ShaderNodeValue"); v.name = "ghost"; v.outputs[0].default_value = .5; l.new(v.outputs[0], x.inputs[0]); l.new(t.outputs[0], x.inputs[1]); l.new(src, x.inputs[2]); l.new(x.outputs[0], o.inputs[0]); m.surface_render_method = "BLENDED"; m.use_transparency_overlap = False
def init(CAST):
    G_["gold"], G_["red"], G_["goldday"] = shining("gold100", GOLD, DEEP), shining("red0", RED, DARKRED), shining("goldday", "#ffd050", "#b0560a"); G_["smile"] = shining("smile", "#d8b8ff", "#b088ff")
    # 100 DAY STREAK in pieces, the red 0
    A = broken(letters("100", 2.0, .13), 34, 4); B = broken(letters("DAY STREAK", .50, .06), 26, 9); B[0][:, 2] -= .98; B[3][:, 2] -= .98; k = len(A[0]); G_["bits"] = (np.concatenate([A[0], B[0]]), np.concatenate([A[2], B[2] + len(A[3])]), np.concatenate([A[3], B[3]])); me = bpy.data.meshes.new("bits"); me.from_pydata([tuple(p) for p in G_["bits"][0]], [], A[1] + [tuple(i + k for i in f) for f in B[1]]); me.update(); G_["num"] = own(me, G_["gold"]); G_["zero"] = own(letters("0", 2.15, .14), G_["red"]); G_["zeroword"] = own((lambda m: (m.transform(TR((0, 0, -.98))), m)[1])(letters("DAY STREAK", .50, .06)), G_["red"])
    G_["numlight"] = light_("POINT", GOLD, .5); G_["day"] = {}; dk = shining("dayink", "#120c14", "#120c14"); lum(dk, 1.)
    for n in (1, 20, 50, 80, 99, 100): a, b = own(letters(f"DAY {n}", 1., .07), G_["goldday"]), own((lambda m: (m.transform(TR((.012, .09, -.02))), m)[1])(letters(f"DAY {n}", 1., .05, .030)), dk); G_["day"][n] = (a, b)
    # shoes for the feet
    G_["shoes"] = {}
    for n, c in CAST.items():
        if n not in ("Y", "P"): continue
        G_["shoes"][n] = {w: [bigown(lambda g, i=i, w=w: shoe(g, 1 - 2 * i, w)) for i in (0, 1)] for w in ((0, 1) if n == "Y" else (0,))}
        z0 = SP.rest()["footL"][0].z - SP.ANK
        for i, sd in enumerate("LR"):   # the bare foot shrinks a little so that it stays inside the shoe
            f = SP.rest()["foot" + sd][0]; Q = c.hp; d = Q - np.array((.02, f.y, z0)); near = (np.abs(d[:, 1]) < .14) & (d[:, 2] < .16); k = np.clip((.16 - d[:, 2]) / .05, 0, 1) * near; Q[:, :2] -= d[:, :2] * (.20 * k)[:, None]; Q[:, 2] -= np.maximum(0, d[:, 2]) * .12 * k; c.hn = c.hn * (1 - .35 * k)[:, None]
        c.body.data.vertices.foreach_set("co", c.hp.astype(np.float32).ravel()); c.body.data.update()
    for n, c in CAST.items():
        mats = {m.name: m for o in c.objs if o.type == "MESH" for m in o.data.materials}
        if "brow0" in c.ob: bm_ = c.ob["brow0"].data.materials[0].copy(); [c.ob[f"brow{i}"].data.materials.__setitem__(0, bm_) for i in (0, 1)]
        if n == "Y":
            for m in (c.mat, c.headm): b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = .30; b.inputs["Specular IOR Level"].default_value = .75; b.inputs["Coat Weight"].default_value = .35; b.inputs["Coat Roughness"].default_value = .12; b.inputs["Specular Tint"].default_value = (*lin("#ffe2a0"), 1); rimlight(m, "#ffe08a", 0., (.2, .8, .7), .38)
        if n == "S": [rimlight(m, "#7a48ff", 1.5) for m in mats.values() if not m.name.startswith("ink_")]
        if n == "P":
            for o in [*c.objs, *[q for L in G_["shoes"]["P"].values() for p in L for q in (p, *p.children)]]:
                if o.type == "MESH":
                    for i, m in enumerate(o.data.materials):
                        if not m.name.startswith(("ink_P", "stk_P", "P_")): q = bpy.data.materials.get("P_" + m.name) or m.copy(); q.name = "P_" + m.name; o.data.materials[i] = m = q
                        seethrough(m); G_.setdefault("ghosts", {})[m.name] = m
                    o.visible_shadow = False
    G_["ylight"], G_["slight"] = light_("POINT", "#ffe48c", .35), light_("POINT", "#7a48ff", .4); G_["ylight"].data.specular_factor = .3; G_["mouth"] = own(bpy.data.meshes.new("mouth"), G_["smile"])
    if "Y" in CAST: G_["fing"] = own(bpy.data.meshes.new("fing"), CAST["Y"].headm); G_["fingink"] = own(bpy.data.meshes.new("fingink"), CAST["Y"].ink)
    # golden reflections on the walls, the morning light, what the phone shows
    R = random.Random(2); a = len(PL.stick_build.MADE); G_["spots"] = [(own(cinema.disc((0, 0, 0), 1, ("#ffb52a", "#ffd880")[i % 2], .55)), R.uniform(-4.2, 3.2), R.uniform(.7, 3.9), R.uniform(.14, .42), R.uniform(0, 6)) for i in range(34)]; G_["goldlight"] = light_("AREA", "#ffb640", 1.6); G_["patch"] = own(cinema._card("patch", [(x, 0, z) for x in (-.62, -.03, .03, .62) for z in (-.7, -.03, .03, .7)], [(0, 1, 5, 4), (2, 3, 7, 6), (8, 9, 13, 12), (10, 11, 15, 14)], [.62] * 16, "#ffdca0")); G_["patchlight"] = light_("AREA", "#ffd9a0", 1.2)
    RT = Matrix(((0, 0, -1, 0), (-1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1))) @ RX(-PI / 2); G_["screen"] = {}; wh = shining("pgold", "#ffc73a", "#ffc73a"); rd = shining("pred", "#ff3a30", "#ff3a30"); gr = shining("pgrey", "#c8d4e8", "#c8d4e8"); pg = shining("pgreen", "#7dff8e", "#7dff8e"); [lum(m, 1.25) for m in (wh, rd, gr, pg)]; G_["pmats"] = (wh, rd, gr, pg)
    def pt(t, size, z, m): q = letters(t, size, .001); q.transform(TR((-.0115, 0, .06 + z)) @ RT); return own(q, m)
    G_["screen"] = {"100": [pt("100", .062, .012, wh), pt("DAY STREAK", .0165, -.040, gr)], "0": [pt("0", .085, .012, rd), pt("DAY STREAK", .0165, -.040, gr)], "call": [pt("PLAY?", .040, .045, pg), pt("JOIN", .030, -.030, wh)]}; G_["ptlight"] = light_("POINT", "#9fd0ff", .05); del PL.stick_build.MADE[a:]; bpy.context.view_layer.update()
def spin_(ax, an):
    ax = ax / np.linalg.norm(ax, axis=1, keepdims=True); c, s = np.cos(an), np.sin(an); x, y, z = ax.T; C = 1 - c; return np.stack([np.stack([c + x * x * C, x * y * C - z * s, x * z * C + y * s], 1), np.stack([y * x * C + z * s, c + y * y * C, y * z * C - x * s], 1), np.stack([z * x * C - y * s, z * y * C + x * s, c + z * z * C], 1)], 1)
def counter(q, tr, T):
    at, K, tb, tz = Vector(q["at"]), q.get("size", 1.), q.get("burst"), q.get("zero"); dim = q.get("dim", 1.); show = lambda o, m: (setattr(o, "hide_render", False), setattr(o, "matrix_world", m)); red = 0.; L = G_["numlight"]; L.hide_render = False
    if tb is None or tr < tb + 2.6:
        if tz is None or tb is not None or tr < tz:
            P, I, C = G_["bits"]; n = len(C); R = np.random.default_rng(11); t = -1. if tb is None else tr - tb; d = max(0., t); g = d * d / (d + .30); cr = .010 * ss((t + .5) / .4) if tb is not None else 0.
            V = np.stack([C[:, 0] * R.uniform(.7, 1.7, n) + R.normal(0, .35, n), -R.uniform(.6, 6.2, n) * (R.random(n) < .72) - .3, C[:, 2] * .9 + R.uniform(-.2, 1.9, n)], 1); M = spin_(R.normal(size=(n, 3)), R.uniform(1.2, 5.5, n) * g); X = C + V * g + (C / (np.linalg.norm(C, axis=1, keepdims=True) + .2)) * cr * R.uniform(.3, 1.6, (n, 1)); X[:, 2] -= 2.3 * g * g; X[:, 2] = np.maximum(X[:, 2], (.03 - at.z) / K); S = np.where(X[:, 2] <= (.031 - at.z) / K, .85, 1.) * (1 - ss((d - 1.9) / .6)); Q = np.einsum("nij,nj->ni", M[I], P - C[I]) * S[I][:, None] + X[I]; o = G_["num"]; o.data.vertices.foreach_set("co", Q.astype(np.float32).ravel()); o.data.update(); show(o, TR(at) @ Matrix.Scale(K, 4)); lum(G_["gold"], 1.55 * dim * (1 + .06 * math.sin(T * 13)))
    if tz is not None and tr > tz - .10:
        u = clamp((tr - tz + .10) / .10); v = max(0, tr - tz); k = mix(2.4, 1., u ** 2) + .16 * math.exp(-v * 9) * math.sin(v * 34) * (v > 0); b = Vector((.03 * math.sin(tr * 91), 0, .03 * math.sin(tr * 77))) * math.exp(-v * 7) * (v > 0); show(G_["zero"], TR(at + b + Vector((0, -.05, 0))) @ Matrix.Scale(K * k, 4)); show(G_["zeroword"], TR(at + b) @ Matrix.Scale(K, 4)) if v > 0 else None; red = u; lum(G_["red"], (1.35 + 1.3 * math.exp(-v * 5) + .10 * math.sin(T * 3)) * dim)
    L.location = at + Vector((0, -.75, -.55)) * K; L.data.color = tuple(mix(a, b, red) for a, b in zip(lin(GOLD)[:3], lin(RED)[:3])); L.data.energy = mix(210 * (1 - .45 * ss((tr - (tb if tb is not None else 99)) / .8)), 125, red) * dim * K
def move(s, tr, T, CAST, kv):
    """called by the engine for every picture"""
    if not G_: init(CAST)
    for o in OWN: o.hide_render = True
    A = s["act"]; F = s.get
    if s["set"] == "room":
        rg = any(a <= tr < b for a, b in F("ring", ())); cal = F("cal", 100); qu = F("quilt")
        for o in SETS["room"]:
            n = o.get("name", "")
            if n.startswith("cal") and n[3:].isdigit(): o.hide_render = int(n[3:]) > cal
            elif n in ("quilt", "flatquilt"): o.hide_render = (n == "quilt") != bool(qu)
            elif n == "alarm" and not o.get("line"): o.matrix_world = TR(CLOCK + Vector((.006 * math.sin(tr * 97), 0, -.15 + .016 * abs(math.sin(tr * 41)))) if rg else CLOCK + Vector((0, 0, -.15))) @ RY(.13 * math.sin(tr * 83) if rg else 0.)
        g = kv(F("gold"), tr, 0.)
        if g > .01:
            for i, (o, x, z, r, ph) in enumerate(G_["spots"]): o.hide_render = False; o.matrix_world = TR((x + .35 * math.sin(T * .7 + ph) + .8 * g, 2.545, z + .10 * math.sin(T * .9 + ph * 2))) @ RY(.5) @ Matrix.Diagonal((r * (1.6 + .5 * math.sin(T * 1.3 + ph)) * g, 1, r * .42 * g, 1))
            o = G_["goldlight"]; o.hide_render = False; o.location = (-2.6, -1.2, 2.6); o.rotation_euler = (Vector((-.2, 1.6, 1.)) - o.location).to_track_quat("-Z", "Y").to_euler(); o.data.energy = 45 * g
        p = F("patch")
        if p is not None: u = kv(p, tr); o = G_["patch"]; o.hide_render = False; o.matrix_world = TR((mix(1.55, 2.95, u), 2.535, mix(2.45, 1.55, u))) @ Matrix(((1, 0, -.22, 0), (0, 1, 0, 0), (.10, 0, 1, 0), (0, 0, 0, 1))); o = G_["patchlight"]; o.hide_render = False; o.location = (.4, 1.6, 2.7); o.rotation_euler = (Vector((mix(1.55, 2.6, u), 2.2, mix(2.0, .7, u))) - o.location).to_track_quat("-Z", "Y").to_euler(); o.data.energy = 60 + 60 * u
    F("count") and counter(s["count"], tr, T); d = F("day")
    if d and tr >= d.get("t", 0) and tr < d.get("out", 1e9):
        n = d["n"] if isinstance(d["n"], int) else [v for a, v in d["n"] if a <= tr][-1]; t0 = d.get("t", 0) if isinstance(d["n"], int) else [a for a, v in d["n"] if a <= tr][-1]; v = tr - t0; k = 1 + (.32 * math.exp(-v * 13) * math.cos(v * 26) if v > 0 else 0) if not d.get("still") else 1.; at = Vector(d["at"]) + (CAST[d["follow"]].root.translation if d.get("follow") else Vector())
        for o in G_["day"][n]: o.hide_render = False; o.matrix_world = TR(at) @ RZ(math.radians(d.get("turn", 0))) @ Matrix.Scale(d.get("size", .5) * k, 4)
        lum(G_["goldday"], d.get("lum", 1.2) * (1 + .7 * math.exp(-max(0, v) * 7)))
    for n in A:
        c = CAST[n]; w = (F("wear") or {}).get(n)
        if w and n in G_["shoes"]:
            w = (w, -9, -9) if isinstance(w, str) else w
            for i in (0, 1):
                if tr >= w[1 + i]: o = G_["shoes"][n].get(int(w[0] == "worn"), G_["shoes"][n][0])[i]; o.matrix_world = shoemat(c, i); [setattr(q, "hide_render", False) for q in (o, *o.children)]
        e = kv((F("eyelight") or {}).get(n), tr, .85 if n == "S" else 0.)
        if "eye0" in c.ob:
            m = c.ob["eye0"].data.materials[0].node_tree.nodes["E"]; a, b = lin("#0d0a16")[:3], lin("#c49bff" if n == "S" else "#fff3b8")[:3]; m.inputs[0].default_value = (*(mix(x, y, clamp(e * 1.6)) for x, y in zip(a, b)), 1); m.inputs[1].default_value = 1 + (2.4 if n == "S" else 3.2) * e / 2 ** max(0, bpy.context.scene.view_settings.exposure - .3)
            for i, sy in enumerate((1, -1)):
                o = c.ob[f"eye{i}"]
                if n == "S": o.matrix_world = o.matrix_world @ RX(sy * .42) @ Matrix.Diagonal((1.2, 1.75, .62, 1)); c.ob[f"brow{i}"].hide_render = True
                else: o.matrix_world = o.matrix_world @ Matrix.Diagonal((1.15, 1.22, 1.18, 1))
        if n == "Y":
            k = kv((F("shine") or {}).get(n), tr, 0. if "roomcold" in s["look"] else .32); [setattr(m.node_tree.nodes["edge"].outputs[0], "default_value", .25 + .75 * min(1.6, k)) for m in (c.mat, c.headm)]
            if k > .01: o = G_["ylight"]; o.hide_render = False; o.location = c.root @ (Vector(c.p["hip"]) + Vector((.10, 0, .10))) + (Vector(bpy.context.scene.camera.location) - c.headP).normalized() * .55; o.data.energy = 9 * k * c.k
        if n == "S":
            o = G_["slight"]; o.hide_render = False; o.location = c.headP + (c.headP - Vector(bpy.context.scene.camera.location)).normalized() * .55 + Vector((.15, 0, .10)); o.data.energy = 42 * kv((F("vio") or {}).get(n), tr, 1.); k = kv((F("smile") or {}).get(n), tr, 0.)
            if k > .03:
                R0 = c.HR * 1.025; wd, li, th = .055 + .062 * k, .010 + .052 * k, .0035 + .030 * k; P = []
                for j in range(19): y = (j / 9 - 1) * wd; b = (j / 9 - 1) ** 2; z = -.092 + li * b; h = th * (1 - b) ** .8; P += [(math.sqrt(max(.001, R0 * R0 - y * y - q * q)), y, q) for q in (z + h * .25, z - h * .75)]
                o = G_["mouth"]; redo(o.data, P, [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(18)]); o.matrix_world = c.HD; o.hide_render = False; lum(G_["smile"], 1.15)
        if n == "P": k = kv((F("ghost") or {}).get(n), tr, .55); [setattr(m.node_tree.nodes["ghost"].outputs[0], "default_value", k) for m in G_["ghosts"].values()]
        f = (F("fingers") or {}).get(n)
        if f and n == "Y":
            i = "LR".index(f[0]); k = kv(f[1], tr); W = c.bones(c.root, c.p, c.m); S = W["J"][2]; sh, el, ha = (S @ q for q in W["J"][1][i]); dr = (ha - el).normalized(); dn = Vector((0, 0, -1)); pl = dn - dr * dn.dot(dr); pl = (pl if pl.length > .35 else -(c.root.to_3x3() @ Vector((1, 0, 0)))).normalized(); sd = dr.cross(pl).normalized(); b = ha + dr * .100 * c.k; P, Fc, Q, Fi = [], [], [], []
            for j, (off, ln) in enumerate(((-.054, .85), (-.018, 1.), (.018, .97), (.054, .80), (-.070, .62))):
                an = mix(.15, 2.75, k) if j < 4 else mix(.35, 1.9, k); p = b + sd * off * c.k - (dr * .045 * c.k if j == 4 else Vector()); pts = [p - dr * .03 * c.k]; d0 = 0.
                for h in range(1, 7): d0 += an / 6; pts.append(pts[-1] + (dr * math.cos(d0) + pl * math.sin(d0) + (sd * -.35 if j == 4 else Vector())) * .027 * ln * c.k)
                for X, Y_, r in ((P, Fc, .0250), (Q, Fi, .0340)): v, q = tube(pts, [r * c.k * (1 - .12 * h / 6) for h in range(7)], 10); m0 = len(X); X += v; Y_ += [tuple(m0 + a for a in (z if X is P else z[::-1])) for z in q]
            for o, X, Y_ in ((G_["fing"], P, Fc), (G_["fingink"], Q, Fi)): redo(o.data, X, Y_); o.matrix_world = Matrix(); o.hide_render = False
    k = next((q for q in s["hold"] if q.startswith("sphone")), None)
    if k:
        what = [v for a, v in F("phone", [(0, "100")]) if a <= tr or a == 0][-1]; M = THINGS[k].matrix_world; [(setattr(o, "hide_render", False), setattr(o, "matrix_world", M)) for o in G_["screen"][what]]; [lum(m, 1.25) for m in G_["pmats"]]; o = G_["ptlight"]; o.hide_render = False; o.location = M @ Vector((-.16, 0, .08)); o.data.color = lin({"0": "#ff6a5a", "100": "#ffd27a", "call": "#8fe0a8"}[what])[:3]; o.data.energy = 3.2
