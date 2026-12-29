"""Places, things and effects of "Everyone Left Him Behind... Except His Rival." FINISHED: the animators use it and do not change it (every change here draws all scenes again).
PLACES   canyon (the race: plates in the air, everything runs along x, finish on the right)      track (the old race, only for the memory)
  canyon, all tops at z 0:  plate A x -14 .. -3.6 | gap (its bridge fell down) | plate B x 0 .. 9 | swaying bridge x 9 .. 16 | plate C x 16 .. 34, golden line x 28.6, gate x 29.  Plates are y -1.3 .. 1.3, the bridge y -.8 .. .8
  EDGE of plate B: x 0. Below it the STRUT: hinge (1.30, -.62, -.97), it points to the left to x -.62.  Low BAR for the foot: x .70, y -.80 .. -.10, z .20
FIELDS a scene may carry (seconds of the scene, keys = [(s, value), ...], soft in between)
  strut=keys degrees      how far the strut hangs down (0 whole, 5 bent, 14 torn)          strutgone=s     from then on it falls into the canyon
  fingers=[dict(who="B", hand="L", on=("G", "R"), k=keys 0..1 or four lists of keys)]      real fingers round the wrist of another person: 1 closed, 0 open. Four lists = little, ring, middle, index finger. on="strut": round the strut.  A hand that is still away from the thing shows its fingers stretched out on its own palm; free=keys (1) keeps them stretched although the thing is near
  eyelight={"P": keys 0..1}      his eyes burn violet, with a little violet light on his face
EFFECTS  fx=[dict(k=...)] besides the ones of stick_fx.py
  bits    at, t, n, size, v=(x, y, z), dur, col     pieces of metal that fall and never land             trail   who, t, dur, col, a       thin light behind feet and body
  drift   n, box, at, sp                            dust that blows through the canyon from left to right"""
import math, random
import bpy, numpy as np
from mathutils import Matrix, Vector
from stick_places import *
import stick_places as PL, stick_fx, stick_looks
from stick_looks import mood
Fx = stick_fx.Fx; BALL, TETRA = stick_fx.BALL, stick_fx.TETRA
GOLD, VIOLET = "#ffc238", "#a65cff"
HINGE = Vector((1.30, -.62, -.97)); STRUTLEN = 1.92
GRADE = ("#8a84c8", "#fff0da", 1.04, 1.0)
LOOKS = dict(
    canyon=mood("sunset", low="#ffa45e", high="#5c4a94", sky=.80, stars=0., sun=2.5, suncol="#ffd2a4", dir=(.92, .13, -.33), key=60, keycol="#c0b0e0", rimc="#ffd09a", rimk=70, fog="#b06a86", fogat=16., foglen=95., fogk=.80, mist=.0, lamps=.9, flat=.62, tint="#fff6ea", exp=.02),
    memory=mood("dawn", low="#ffd9a0", high="#c98a60", sky=1.05, stars=0., sun=2.6, suncol="#ffd8a0", dir=(.55, .55, -.55), key=70, keycol="#ffe0b8", rimc="#fff0d0", rimk=60, fog="#e8b27c", fogat=4., foglen=15., fogk=.92, mist=.6, lamps=.4, flat=.82, tint="#ffe2b8", exp=.05))
stick_looks.DEFAULT.update(canyon="canyon", track="memory")
NOFLOOR.add("canyon")

def tube(pts, r, n=8):
    P = []; k = len(pts); pts = [Vector(p) for p in pts]; r = r if isinstance(r, (list, tuple)) else [r] * k
    for i, p in enumerate(pts):
        d = (pts[min(k - 1, i + 1)] - pts[max(0, i - 1)]); d = d.normalized() if d.length > 1e-6 else Vector((0, 0, 1)); u = d.cross(Vector((.13, .21, .97))).normalized(); v = d.cross(u); P += [tuple(p + (u * math.cos(2 * PI * j / n) + v * math.sin(2 * PI * j / n)) * r[i]) for j in range(n)]
    return P, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(k - 1) for j in range(n)] + [tuple(range(n))[::-1], tuple((k - 1) * n + j for j in range(n))]

# ------------------------------------------------------------------ 1 the canyon
STEEL, DARK, EDGE_ = "#6f7690", "#3a3f55", "#c9793a"
def deck(g, x0, x1, w=1.3, seed=1):
    """a plate of metal: tread plates, a frame, ribs below, rivets, bolted feet of the cables"""
    R = random.Random(seed); L_ = x1 - x0; m = (x0 + x1) / 2; g.box((L_, 2 * w, .10), (m, 0, -.09), DARK, "metal", .015); n = round(L_ / 1.5)
    for i in range(n):
        for s in (-1, 1): g.box((L_ / n - .03, w - .05, .05), (x0 + (i + .5) * L_ / n, s * w / 2, -.025), shade(STEEL, R.uniform(.82, 1.12)), "rust" if R.random() < .22 else "metal", .010, n=1)
        g.box((.10, 2 * w - .1, .22), (x0 + (i + .5) * L_ / n, 0, -.24), DARK, "metal", .012, n=1)
    for s in (-1, 1):
        g.box((L_ + .04, .10, .30), (m, s * w, -.15), "#4b5069", "metal", .018); g.box((L_, .012, .05), (m, s * (w + .053), -.09), EDGE_, "rust", .004, n=1); [g.ball(.022, (x0 + .25 + i * .5, s * (w + .05), -.22), "#8f96ac", "metal", nu=8) for i in range(int(L_ / .5))]
    for x in (x0, x1): g.box((.10, 2 * w + .1, .30), (x + (.05 if x == x0 else -.05), 0, -.15), "#4b5069", "metal", .018)
def hanger(g, x, w):
    for s in (-1, 1): g.box((.16, .16, .10), (x, s * (w + .08), -.02), "#c9793a", "rust", .015); g.rod((x, s * (w + .10), 0), (x, s * 2.4, 12.5 + .004 * (x - 10) ** 2), .020, "#23263a", "rubber", nu=6)
def beacon(g, x, y, c="#ffb84a"):
    """small lamp of a checkpoint"""
    g.rod((x, y, 0), (x, y, .62), .024, "#2b2e3e", "metal"); g.box((.10, .10, .16), (x, y, .68), c, "glow", .02, a=3.2)
@place("canyon")
def canyon():
    R = random.Random(4); g = Big(); deck(g, -14., -3.6, seed=1); deck(g, 0., 9., seed=2); deck(g, 16., 34., seed=3); [hanger(g, x, 1.3) for x in (-13.5, -8, 2.6, 8.4, 16.6, 22, 27, 33.4)]; g.make("plates", ink=.010)
    g = Big()   # the frame below plate B, seen from the first picture on
    for x in (1.30, 3.6, 6.2, 8.4): [g.rod((x, s * .62, -.30), (x, s * .62, -1.02), .036, "#4b5069", "metal") for s in (-1, 1)]; g.rod((x, -.62, -.97), (x, .62, -.97), .032, "#4b5069", "metal")
    for a, b in ((1.3, 3.6), (3.6, 6.2), (6.2, 8.4)): [(g.rod((a, s * .62, -.97), (b, s * .62, -.97), .036, "#4b5069", "metal"), g.rod((a, s * .62, -.97), (b, s * .62, -.30), .024, "#5d6480", "rust")) for s in (-1, 1)]
    g.ball(.075, HINGE, "#b8632e", "rust"); g.rod(HINGE + Vector((0, -.10, 0)), HINGE + Vector((0, .10, 0)), .05, "#8a8fa6", "metal"); g.make("frame", ink=.010)
    g = Big(); [g.rod((.70, y, 0), (.70, y, .20), .030, "#c9793a", "rust") for y in (-.80, -.10)]; g.rod((.70, -.83, .20), (.70, -.07, .20), .034, "#d98a42", "rust"); g.make("bar", ink=.010)
    g = Big(); L_ = STRUTLEN; g.rod((0, 0, 0), (-L_, 0, 0), .040, "#8a92ac", "metal"); [g.rod((-x, 0, 0), (-x - .07, 0, 0), .052, "#b8632e", "rust") for x in (.35, .95, L_ - .10)]; g.rod((-.55, 0, 0), (-1.02, 0, .64), .022, "#5d6480", "rust"); o = g.make("strut", ink=.010); o.matrix_world = TR(HINGE)
    # what is left of the fallen bridge: planks that hang from plate A, a torn cable at plate B
    g = Big(); [g.box((.05, 1.30, .22), (.02 * math.sin(i * 2.1), .03 * math.sin(i * 1.3), -.30 - .30 * i), vary("#7a5638", .2), "wood", .012, rot=RX(.05 * math.sin(i * 2.7))) for i in range(9) if i != 5]; [g.rope([(0, y, .05), (0, y, -1.2), (.03, y, -3.0 - .3 * (y > 0))], .018, "#2a2436", "rubber", nu=6) for y in (-.55, .55)]; o = g.make("oldbridge", ink=.009); o.matrix_world = TR((-3.52, 0, -.05)); moving(o, swing(.07, .9, "Y"))
    g = Big(); g.rope([(0, 0, 0), (-.04, 0, -.5), (.02, .02, -1.1), (-.02, 0, -1.7)], .018, "#2a2436", "rubber", nu=6); o = g.make("cable", ink=.008); o.matrix_world = TR((.02, 1.12, -.10)); moving(o, swing(.10, 1.2, "Y", 1.))
    # the bridge that sways: planks on two cables, hand ropes. The way over it stays at z 0
    g = Big(); [g.box((.235, 1.55, .05), (9.13 + i * .265, .02 * math.sin(i * 1.7), -.028), vary("#8a6240", .2), "wood", .012, rot=RZ(.03 * math.sin(i * 2.3))) for i in range(26) if i not in (9, 17)]; [g.rod((9, y, -.08), (16, y, -.08), .030, "#2a2436", "rubber") for y in (-.66, .66)]; g.make("bridge", ink=.008)
    for s in (-1, 1):
        g = Big(); sag = lambda x: .98 - .34 * (1 - ((x - 12.5) / 3.5) ** 2); X = np.linspace(9, 16, 15); g.rope([(x, 0, sag(x)) for x in X], .024, "#c9a26a", "cloth", nu=6); [g.rod((x, 0, sag(x)), (x, 0, -.06), .010, "#c9a26a", "cloth", nu=5) for x in X[1:-1]]; o = g.make("handrope", ink=.007); pivot(o, (0, 0, -.06)); o.matrix_world = TR((0, s * .80, -.06)); moving(o, swing(.09, 1.1, "X", s))
    # checkpoints: an arch with lamps on every plate, small lamps along the edges
    g = Big()
    for x in (-8.5, 6.6, 18.5): [g.rod((x, s * 1.22, 0), (x, s * 1.22, 2.9), .055, "#3a3f55", "metal") for s in (-1, 1)]; g.box((.16, 2.6, .22), (x, 0, 2.98), "#3a3f55", "metal", .03); g.box((.17, 2.1, .07), (x, 0, 2.98), "#62e0ff", "glow", .01, a=2.0); [g.box((.07, .03, 2.3), (x, s * 1.15, 1.4), "#62e0ff", "glow", .008, a=1.7) for s in (-1, 1)]
    [beacon(g, x, s * 1.20) for x in (-12.5, -5.4, 3.4, 8.7, 16.3, 21.6, 25.0, 33.2) for s in (-1, 1)]; g.make("checkpoints", ink=.009)
    # the golden finish
    g = Big(); [g.box((.30, .26, 3.7), (29.0, s * 1.28, 1.85), "#b9812a", "metal", .04) for s in (-1, 1)]; g.box((.34, 2.95, .55), (29.0, 0, 3.75), "#b9812a", "metal", .05); [g.box((.04, .13, 3.3), (28.84, s * 1.28, 1.8), GOLD, "glow", .01, a=4.) for s in (-1, 1)]; g.box((.04, 2.5, .26), (28.82, 0, 3.75), GOLD, "glow", .01, a=4.5); g.make("gate", ink=.012)
    g = Big(); g.box((.26, 2.5, .012), (28.6, 0, .006), GOLD, "glow", .003, a=5.); [g.box((.05, 2.5, .010), (28.6 + q, 0, .005), "#fff0b8", "glow", .003, a=3.) for q in (-.24, .24)]; g.make("line", ink=0)
    for r, a in ((3.4, .55), (8.5, .30)):
        for tn in (0, PI / 2): o = glow((0, 0, 0), r, "#ffc65a", a); o.matrix_world = TR((29.4, 0, 2.0)) @ RZ(tn)
    lamp("POINT", (28.4, -.2, 1.9), 420, "#ffc24a", size=1.2); lamp("AREA", (28.9, 0, 3.2), 260, "#ffcf6a", (24.5, 0, .4), 2.2)
    # the walls of the canyon on both sides, layers of stone, no bottom
    cols = ("#7c4450", "#673c54", "#8a4e52", "#58385a"); g = Big()
    for s in (-1, 1):
        for i in range(17):
            x = -46 + i * 10 + R.uniform(-3, 3); y = s * (R.uniform(19, 25) + (5 if i % 3 == 0 else 0)); h = R.uniform(8, 26); z0 = -70; zt = h - 10; k = R.uniform(9, 14); m = 7
            for j in range(m): q = 1.18 - .42 * j / m + R.uniform(-.06, .06); hh = (zt - z0) / m; g.rock((k * q * 1.25, k * q, hh * 1.55), (x + R.uniform(-.6, .6), y + s * 2.4 * (j % 2), z0 + (j + .5) * hh), vary(cols[(i + j) % 4], .10), "rock", seed=i * 11 + j + (s > 0) * 300, nu=18, edgy=.8)
    g.make("walls", ink=.035); g = Big()
    for i, (x, y, h, k) in enumerate(((-9, 7.5, -4, 3.2), (12.4, 8.5, -7, 3.6), (25, 9.5, -3, 3.8), (4.5, 10.5, 2.5, 2.8), (12.6, -9.5, -9, 3.4), (-24, -11, -16, 3.5),(39, 4.5, -2.5, 4.4), (47, -6, 3, 4.6))):   # free towers of stone between the walls
        for j in range(6): q = 1.25 - .10 * j; hh = (h + 64) / 6; g.rock((k * q, k * q, hh * 1.6), (x + .3 * math.sin(j * 2), y, -64 + (j + .5) * hh), vary(cols[(i + j) % 4], .10), "rock", seed=700 + i * 9 + j, nu=20, edgy=.8)
    g.make("towers", ink=.028); g = Big()
    for i in range(15): a = -.95 + 1.9 * i / 14; d = 190 + 25 * (i % 3); g.rock((R.uniform(55, 85), R.uniform(45, 60), R.uniform(60, 120)), (math.cos(a) * d, math.sin(a) * d, -24), ("#7a5a86", "#8a6288")[i % 2], "rock", seed=900 + i, nu=20, edgy=.9)
    for i in range(9): g.rock((R.uniform(50, 80), 40, R.uniform(60, 105)), (-110 + i * 34, 165 + 18 * (i % 2), -20), ("#7a5a86", "#8a6288")[i % 2], "rock", seed=950 + i, nu=20, edgy=.9)
    g.make("range", ink=0)
    # fog in the depth: flat sheets that lie in the canyon and creep
    for i, (z, a) in enumerate(((-13, .30), (-21, .45), (-31, .65), (-42, .9))):
        for q in range(5): o = glow((0, 0, 0), 1, ("#f0a888", "#d88a90")[(i + q) % 2], a); o.matrix_world = TR((-34 + q * 26 + 6 * i, 3 * math.sin(q * 2 + i), z)) @ RX(PI / 2) @ Matrix.Diagonal((26, 1, 20, 1)); moving(o, lambda m, T, q=q: TR((1.6 * math.sin(T * .12 + q), 0, 0)) @ m)
    for q in range(4): o = glow((0, 0, 0), 1, "#ffc09a", .16); o.matrix_world = TR((-10 + q * 17, 15, -4 + q % 2 * 4)) @ Matrix.Diagonal((19, 1, 4.5, 1)); moving(o, lambda m, T, q=q: TR((1.2 * (T % 40 - 20) / 4, 0, 0)) @ m)
    o = glow((0, 0, 0), 60, "#ffb860", .75); o.matrix_world = TR((230, 10, 14)) @ RZ(PI / 2); WIND["canyon"] = (.75, .10)

# ------------------------------------------------------------------ 2 the old race (memory)
@place("track")
def oldtrack():
    """a dusty track on the ground, x -14 .. 16, people at y -.6 .. .6, a rope with flags behind"""
    R = random.Random(8); g = Big(); g.land((-22, 24), (-9, 16), lambda X, Y: .02 * np.sin(X * 2.1) * np.sin(Y * 1.7) + .06 * np.maximum(0, np.abs(Y) - 2.) - .03, "#b98454", "earth", (110, 60)); g.make("ground", ink=0); g = Big(); [g.box((46, .09, .012), (1, y, .002), "#f0dcb8", "paper", .003, n=1) for y in (-1.5, 0, 1.5)]; g.make("lines", ink=0); g = Big()
    for i in range(12): x = -15 + i * 2.8; g.rod((x, 2.4, 0), (x, 2.4, 1.35), .035, "#7a5638", "woodz"); i < 11 and (g.rope([(x + 2.8 * u, 2.4, 1.28 - .22 * 4 * u * (1 - u)) for u in np.linspace(0, 1, 7)], .012, "#e8d2a8", "cloth", nu=5), [g.box((.24, .015, .26), (x + 2.8 * u, 2.39, 1.12 - .22 * 4 * u * (1 - u)), ("#d8593a", "#e9b04a", "#5b8fb8")[q % 3], "cloth", .004, n=1) for q, u in enumerate((.2, .5, .8))])
    [g.rock((R.uniform(.2, .7), R.uniform(.2, .5), R.uniform(.15, .4)), (R.uniform(-14, 16), R.choice((R.uniform(2.8, 6), R.uniform(-5, -2.4))), .06), "#a5714a", seed=i, nu=12) for i in range(26)]; g.make("fence", ink=.009); g = Big(); [g.rock((R.uniform(9, 16), 7, R.uniform(5, 10)), (-24 + i * 9, 17 + i % 2 * 3, 0), "#c08a5c", seed=40 + i, nu=18) for i in range(7)]; g.make("hills", ink=0); haze(8, "#ffdca8", .5, (-26, 28), (0, 7)); WIND["track"] = (.5, 0)

# ------------------------------------------------------------------ own effects
def f_bits(s, e, t, tr, R, at, K, cam, right, upv, vd, _):
    D = e.get("dur", 2.2); v0 = e.get("v", (0, 0, .4))
    if t > D: return
    for q in range(e.get("n", 9)):
        d = R.uniform(0, e.get("spread", .5)); u = t - d; v = [v0[i] + R.normal(0, (.55, .4, .3)[i]) for i in range(3)]; r = R.uniform(.018, .062) * K; ax = Vector(R.normal(size=3)); w = R.uniform(2, 9); o = [R.uniform(-.25, .25) * K, R.uniform(-.25, .25) * K, 0]
        if u < 0: continue
        p = [at[i] + o[i] + v[i] * u for i in range(3)]; p[2] -= 4.9 * u * u
        if (Vector(p) - cam).length > .5: s.lump(TETRA, p, (r, r * R.uniform(.5, 1.), r * R.uniform(.2, .5)), e.get("col", ("#8a92ac", "#b8632e", "#5d6480")[q % 3]), Matrix.Rotation(w * u, 3, ax), .006)
def f_drift(s, e, t, tr, R, at, K, cam, right, upv, vd, _):
    n = e.get("n", 40); b = e.get("box", (4, 3, 3)); c = e.get("at") if e.get("at", (0, 0, 0)) != (0, 0, 0) else tuple(cam + vd * 3.5); U = R.uniform(0, 1, (n, 4)); sp = e.get("sp", 1.1)
    for q in range(n):
        x = c[0] - b[0] + (U[q][0] * 2 * b[0] + tr * sp * (.6 + .8 * U[q][3])) % (2 * b[0]); p = Vector((x, c[1] + (U[q][1] * 2 - 1) * b[1], c[2] + (U[q][2] * 2 - 1) * b[2] + .15 * math.sin(tr * 1.3 + q))); L_ = (p - cam).length
        if L_ > .7: r = (.004 + .009 * U[q][3]) * K; s.put("soft", [tuple(p + right * r * 1.6), tuple(p + upv * r), tuple(p - right * r * 1.6), tuple(p - upv * r)], [(0, 1, 2, 3)], e.get("col", "#ffd2a0"), .6 * min(1, (L_ - .7) / .6))
def f_trail(s, e, t, tr, R, at, K, cam, right, upv, vd, CAST):
    if t > e.get("dur", 9): return
    c = CAST[e["who"]]; N = 13; col = e.get("col", VIOLET); al = e.get("a", .5) * min(1, t / .15 + .1); Q = [c.at(max(0, (tr - .026 * j) * 30)) for j in range(N)]; J = [c.bones(*q)["J"] for q in Q]
    for w0, get in ((.040, lambda j: j[2] @ j[0][0][2]), (.040, lambda j: j[2] @ j[0][1][2]), (.060, lambda j: j[2] @ (j[4] - Vector((.08, 0, .16))))):
        P, A = [], []; T_ = [get(j) for j in J]
        for j, p in enumerate(T_): d = T_[max(j - 1, 0)] - T_[min(j + 1, N - 1)]; o = d.cross(cam - p); o = o.normalized() if o.length > 1e-5 else upv; w = w0 * K * (1 - j / N); P += [tuple(p + o * w), tuple(p), tuple(p - o * w)]; A += [0, al * (1 - j / (N - 1)) ** 1.4 * ss(j / 2), 0]
        s.put("soft", P, [(3 * j + a, 3 * j + a + 1, 3 * j + a + 4, 3 * j + a + 3) for j in range(N - 1) for a in (0, 1)], col, A)
for f in (f_bits, f_drift, f_trail): setattr(Fx, f.__name__, f)

# ------------------------------------------------------------------ what the scene fields do
OWN, G_ = [], {}
def own(o, mat=None):
    if isinstance(o, bpy.types.Mesh): o = bpy.data.objects.new("own", o); bpy.context.scene.collection.objects.link(o)
    if mat: o.data.materials.clear(); o.data.materials.append(mat)
    o.visible_shadow = False; o.hide_render = True; OWN.append(o); return o
def redo(me, P, F): me.clear_geometry(); me.from_pydata([tuple(p) for p in P], [], F); me.polygons.foreach_set("use_smooth", [True] * len(F)); me.update()
def init(CAST):
    G_["ok"] = 1; G_["fing"] = {}
    for n, c in CAST.items():
        if "brow0" in c.ob: m = c.ob["brow0"].data.materials[0].copy(); [c.ob[f"brow{i}"].data.materials.__setitem__(0, m) for i in (0, 1)]
        for h in "LR": G_["fing"][n, h] = (own(bpy.data.meshes.new("fing"), c.headm), own(bpy.data.meshes.new("fingink"), c.ink))
    d = bpy.data.lights.new("own", "POINT"); d.color = lin(VIOLET)[:3]; d.energy = 0; d.shadow_soft_size = .3; o = bpy.data.objects.new("own", d); bpy.context.scene.collection.objects.link(o); G_["eyelamp"] = own(o)
def strutat(s, tr, kv):
    a = math.radians(kv(s.get("strut"), tr, 0.)); M = TR(HINGE) @ RY(-a); g = s.get("strutgone")
    if g is not None and tr > g: u = tr - g; M = TR(HINGE + Vector((-.25 * u, 0, -4.9 * u * u))) @ RY(-a - 1.7 * u) @ RX(.5 * u)
    return M
def wrap(C, a, u, k, R0, ks, thumb):
    """five fingers round an axis: C point on the axis under the palm, a direction of the axis (away from the fingers' own wrist), u from the axis to the palm"""
    v = a.cross(u).normalized() * (-1 if thumb < 0 else 1); P, F, Q, G = [], [], [], []
    for j, (off, ln) in enumerate(((.054, .86), (.018, 1.), (-.018, .97), (-.054, .82), (-.045, .62))):
        q = ks[j] if j < 4 else ks[3]; w = v if j < 4 else -v; r = R0 * k; an = mix(.35, 3.5 * ln, q); seg = r * 3.5 * ln / 8; p = C + a * off * k + u * r + w * .02 * k; d0 = 0.; pts = [p]
        for h in range(8): d0 += an / 8; pts.append(pts[-1] + (w * math.cos(d0) - u * math.sin(d0)) * seg)
        for X, Y, rr in ((P, F, .0235), (Q, G, .0320)): V, f = tube(pts, [rr * k * (1 - .02 * h) for h in range(9)], 9); m0 = len(X); X += V; Y += [tuple(m0 + i for i in (z if X is P else z[::-1])) for z in f]
    return P, F, Q, G
def move(s, tr, T, CAST, kv):
    """called by the engine for every picture"""
    if not G_: init(CAST)
    for o in OWN: o.hide_render = True
    if s["set"] == "canyon":
        for o in SETS["canyon"]:
            if o.get("name") == "strut" and not o.get("line"): o.matrix_world = strutat(s, tr, kv)
    for n in s["act"]:
        c = CAST[n]
        if "eye0" not in c.ob: continue
        e = kv((s.get("eyelight") or {}).get(n), tr, 0.); m = c.ob["eye0"].data.materials[0].node_tree.nodes["E"]; a, b = lin("#0d0a16")[:3], lin("#b45cff")[:3]; m.inputs[0].default_value = (*(mix(x, y, clamp(e * 1.6)) for x, y in zip(a, b)), 1); m.inputs[1].default_value = 1 + 1.5 * e
        for i in (0, 1): c.ob[f"eye{i}"].matrix_world = c.ob[f"eye{i}"].matrix_world @ Matrix.Diagonal((1.2, 1.35, 1.35, 1)); c.ob[f"brow{i}"].matrix_world = TR((0, 0, .012 * c.k)) @ c.ob[f"brow{i}"].matrix_world @ Matrix.Diagonal((1.15, 1.15, 1.25, 1))
        if e > .02: o = G_["eyelamp"]; o.hide_render = False; o.location = c.headP + (c.HD.to_3x3() @ Vector((1, 0, 0))).normalized() * .42 * c.k; o.data.energy = 5. * e
    for f in s.get("fingers") or ():
        c = CAST[f["who"]]; i = "LR".index(f["hand"]); J = c.bones(c.root, c.p, c.m)["J"]; el, ha = J[2] @ J[1][i][1], J[2] @ J[1][i][2]; hd = (ha - el).normalized(); palm = ha + hd * .06 * c.k; k = f["k"]; ks = [kv(q, tr, 1.) for q in k] if isinstance(k, (list, tuple)) and len(k) == 4 and isinstance(k[0], (list, tuple)) and k[0] and isinstance(k[0][0], (list, tuple)) else [kv(k, tr, 1.)] * 4
        if f["on"] == "strut": M = strutat(s, tr, kv); a = (M.to_3x3() @ Vector((-1, 0, 0))).normalized(); C0 = M.translation; R0 = .066
        else: d = CAST[f["on"][0]]; h = "LR".index(f["on"][1]); K = d.bones(d.root, d.p, d.m)["J"]; e2, h2 = K[2] @ K[1][h][1], K[2] @ K[1][h][2]; a = (e2 - h2).normalized(); C0 = h2; R0 = .092
        C = C0 + a * (palm - C0).dot(a); u = palm - C; u = u.normalized() if u.length > .012 else (hd.cross(a)).normalized(); a = a if a.dot(hd) >= 0 else -a
        gap = (palm - C).length - R0 * c.k; far = max(clamp((gap - .07) / .10), kv(f.get("free"), tr, 0.))    # a hand away from the thing keeps its fingers on its own palm, stretched out along the arm
        if far > 0:
            sg = 1 if i == 0 else -1; u1 = u - hd * u.dot(hd); u1 = u1.normalized() if u1.length > .05 else hd.orthogonal().normalized(); a1 = u1.cross(hd) * sg
            a = a.lerp(a1, far); u = u.lerp(u1, far).normalized(); a = a - u * a.dot(u); a = a.normalized() if a.length > .05 else a1; R0 = mix(R0, .055, far); C = C.lerp(palm - u * R0 * c.k, far)
        P, F, Q, G = wrap(C, a, u, c.k, R0, ks, 1 if i == 0 else -1); o, q = G_["fing"][f["who"], f["hand"]]; redo(o.data, P, F); redo(q.data, Q, G)
        for x in (o, q): x.matrix_world = Matrix(); x.hide_render = False
