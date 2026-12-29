"""Three detailed places for NEW Normal films (base-next). The 18 rooms of rooms/ stay as they are and can be mixed with these.
  kitchen("kitchen")   looks: morning (sun through the window over the sink), evening2 (lamp and heater), night2      stage x -1.4 .. 1.4, y -.6 .. .9
  town("town")         looks: sunny, golden, rain2, dusk     shops, trees, people walking by, sky with clouds         stage x -7 .. 7, y .5 .. 2.0 (pavement), z 0
  school("school")     looks: afternoon, grey                classroom with sun from the left                         stage x -1.2 .. 1.2, y -.4 .. .9
What makes them rich: something close to the camera (FRONT), the stage, a full wall behind, a second place seen through the window, and something that moves by itself (LIFE).
Lines are not black: every place has its own dark line colour (ink).   move() and late() belong into world.py, they are called by film.py."""
from rooms import *
from rooms.kit import *
from rooms.kit import np, bmesh, cinema, _steps
from rooms.kit import move as kitmove
from contextlib import contextmanager
import toon25, people2, props2
from people2 import Simple, PEOPLE
LIFE = {}; RAINY = {}; BUILT = {}; CROWD = [0]   # shot key crowd: None = nobody walks by, a number = seconds later (so nobody stands exactly behind a face)
@contextmanager
def ink(h):
    """lines of everything built inside get this dark colour instead of black"""
    old = toonrig.INKM; m = glow("ink" + h, h, 1); m.use_backface_culling = True; toonrig.INKM = m
    try: yield
    finally: toonrig.INKM = old
def WM(h): return shiny(h, .92, .03, scale=1.1, spec=.10)   # quiet wall colour without stains
def life(fn, *objs): MOVING[NOW[0]] += list(objs); LIFE.setdefault(NOW[0], []).append(fn)
def card(P, h, k=1., a=None):
    """flat shape in the xz plane that glows by itself: clouds, far houses"""
    y = P[0][1]; bm = bmesh.new(); bm.faces.new([bm.verts.new(p) for p in P]); o = obj("card", bm, G(h, k), 0, False); o.visible_shadow = False; return o
def blob(x, y, z, parts, h, k=1.):
    """cloud or bush drawn from overlapping circles"""
    bm = bmesh.new()
    for i, (dx, dz, r) in enumerate(parts): bm.faces.new([bm.verts.new((x + dx + r * math.cos(t), y - i * .004, z + dz + r * math.sin(t))) for t in np.linspace(0, 2 * PI, 25)[:-1]])
    o = obj("blob", bm, G(h, k), 0, False); o.visible_shadow = False; return o
CLOUD = [(0, 0, 1.), (1.1, -.12, .8), (-1.1, -.18, .7), (1.9, -.35, .5), (-1.8, -.4, .45), (.4, .5, .75)]
# ------------------------------------------------------------------ people who only live there
def walkpose(u):
    """u 0..1 = one full step cycle; the foot on the ground stays where it is while the body moves .62 m per half cycle"""
    F, H = [], []
    for i in (0, 1):
        q = (u + .5 * i) % 1; x, z = (.31 - 1.24 * q, 0) if q < .5 else (-.31 + 1.24 * (q - .5), .15 * math.sin(PI * (q - .5) * 2)); F.append((x, .12 * (1 - 2 * i), z)); H.append((-.62 * x + .05, .30 * (1 - 2 * i), .86 + .12 * abs(x)))
    return P(feet=F, hands=H, hip=(0, 0, .905 + .018 * math.cos(4 * PI * u)), lean=.05)
def passers(rows, z=0., n=12):
    """rows = [(look, y, from x, to x, metres a second, seconds later, size)]: they walk by in the background again and again"""
    for j, (look, y, a, b, v, off, k) in enumerate(rows):
        key = (look, a < b, k); r = Simple(f"ex{NOW[0]}{j}", PEOPLE[look]); fr = [(Matrix.Translation((0, 0, .022)) @ Matrix.Rotation(0 if a < b else PI, 4, "Z") @ Matrix.Scale(k, 4), walkpose(i / n)) for i in range(n)]; r.prep(fr * 2); r.blink = []; r.cs = .35; M = []
        for i in range(n): r.set(i + n * .0, Vector((0, -30, 1.3)), Vector((0, 0, 1.))); M.append([o.data.copy() for o in r.objs])
        for o in r.objs: o.visible_shadow = False
        def f(T, tr, objs=r.objs, M=M, a=a, b=b, v=v, off=off, y=y, k=k):
            c = CROWD[0]; [setattr(o, "hide_render", c is None) for o in objs]; T += c or 0; x = (T * v + off * v) % abs(b - a); u = x / (1.24 * k) % 1
            for o, m in zip(objs, M[int(u * n) % n]): o.data = m; o.location = (a + math.copysign(x, b - a), y, z)
        life(f, *r.objs)
def sitters(rows, every=24):
    """rows = [(look, x, y, seat height, facing degrees, pose, size)]: people in the background who sit or stand and breathe"""
    for j, (look, x, y, z, ang, pose, k) in enumerate(rows):
        r = Simple(f"si{NOW[0]}{j}", PEOPLE[look]); n = 8; fr = []
        for i in range(n): e = math.sin(2 * PI * i / n); p = dict(pose); h = pose["hip"]; p["hip"] = (h[0], h[1] + .006 * e, h[2] + .006 * e); p["nod"] = pose.get("nod", 0) + .05 * math.sin(2 * PI * i / n + 1); p["yaw"] = pose.get("yaw", 0) + .10 * e; p["hands"] = [(q[0], q[1], q[2] + .010 * e) for q in pose["hands"]]; fr.append((Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(ang), 4, "Z") @ Matrix.Scale(k, 4), p))
        r.prep(fr); r.blink = []; r.cs = 0; M = []
        for i in range(n): r.set(i, Vector((0, -8, 1.4)), Vector((0, 0, 1.))); M.append([o.data.copy() for o in r.objs])
        def f(T, tr, objs=r.objs, M=M, j=j):
            for o, m in zip(objs, M[int(T * 5 + j * 3) % n]): o.data = m
        life(f, *r.objs)
def cat(x, y, z, c="#e8964a", k=1.):
    """sits with its back to us and moves its tail"""
    M_ = tn(c); d = tn(dark(c, .72)); at(ball("cb", .13 * k, M_, .010, scale=(.86, .7, 1.12)), x, y, z + .13 * k); at(ball("ch", .085 * k, M_, .010, scale=(1.08, .9, .92)), x + .01, y - .01, z + .31 * k); [rot(at(cone("ear", .034 * k, .06 * k, M_, .008), x + .01 + g * .052 * k, y, z + .385 * k), 0, g * .3, 0) for g in (-1, 1)]; [S((.12 * k * q, .01, .014), (x, y - .092 * k, z + h * k), d, hull=0) for q, h in ((.7, .20), (.9, .15), (.8, .10))]
    T_ = [rod((0, 0, 0), (.07 * k, 0, 0), .017 * k, c, .006) for _ in range(5)]
    def f(T, tr):
        p = Vector((x + .09 * k, y - .04, z + .03)); a = -.9 + .25 * math.sin(T * 1.3)
        for i, o in enumerate(T_): q = p + Vector((math.cos(a), 0, math.sin(a))) * .062 * k; between(o, p, q); p = q; a += .42 * math.sin(T * 1.7 - i * .7) + (.25 if i > 1 else 0)
    life(f, *T_)
def between(o, a, b): toonrig.between(o, a, b)
def steam(x, y, z, r=.10, n=4, h="#ffffff", a=.30):
    D = [cinema.disc((0, 0, 0), r, h, a) for _ in range(n)]
    def f(T, tr):
        for i, o in enumerate(D): u = (T * .45 + i / n) % 1; k = (.3 + 1.1 * u) * math.sin(PI * u) ** .5 + .01; o.matrix_world = Matrix.Translation((x + .05 * math.sin(T * 1.7 + i * 2 + u * 3) * u, y, z + .42 * u)) @ Matrix.Scale(k, 4)
    life(f, *D)
def curtain(x, y, z, w, h, c="#f4efe0", c2="#e8b84a", side=1, n=9, phase=0.):
    """cloth that moves a little in the wind; the lower edge moves most"""
    bm = bmesh.new(); R_ = 8; V = [[bm.verts.new((x + (i / (n * 2) - .5) * w, y, z - j / R_ * h)) for i in range(n * 2 + 1)] for j in range(R_ + 1)]; F = [bm.faces.new((V[j][i], V[j + 1][i], V[j + 1][i + 1], V[j][i + 1])) for j in range(R_) for i in range(n * 2)]
    for q, f in enumerate(F): f.material_index = 1 if q // (n * 2) == R_ - 1 else 0
    o = obj("curt", bm, tn(c), 0); o.data.materials.append(tn(c2)); B = [tuple(v.co) for v in o.data.vertices]
    def f(T, tr): o.data.vertices.foreach_set("co", [c for i, (a, b, d) in enumerate(B) for u in [(z - d) / h] for s_ in [(a - x) / w + .5] for c in (a + side * .10 * u * u * (math.sin(T * 1.1 + phase) * .5 + .5) * w, b - .030 * math.sin(s_ * n * PI + .6 * math.sin(T * .9 + phase)) - .10 * u * u * (math.sin(T * 1.1 + phase + s_) * .5 + .4), d)]); o.data.update()
    life(f, o); return o
def bunting(a, b, sag=.35, n=11, cols=("#e8574a", "#f2b632", "#3f8fc8", "#f6efe2", "#5f9c86")):
    a, b = Vector(a), Vector(b); P_ = [a.lerp(b, i / n) - Vector((0, 0, sag * 4 * (i / n) * (1 - i / n))) for i in range(n + 1)]; [rod(p, q, .008, "#f6efe2", 0) for p, q in zip(P_, P_[1:])]; O = []
    for i, (p, q) in enumerate(zip(P_, P_[1:])): bm = bmesh.new(); d = (q - p); bm.faces.new([bm.verts.new(v) for v in (d * -.38, d * .38, Vector((0, 0, -.24)))]); o = obj("flag", bm, tn(cols[i % len(cols)]), .006, False); o.location = (p + q) / 2; o.rotation_mode = "XYZ"; O.append(o)
    life(lambda T, tr: [setattr(o, "rotation_euler", (.35 * math.sin(T * 2.1 + i * .7), .08 * math.sin(T * 1.3 + i), 0)) for i, o in enumerate(O)], *O)
def leaves(x, y, z, r, cols=("#5f9a4a", "#7ab85a", "#4a7f42"), n=9, seed=1, wind=.05):
    """crown of a tree or a bush: round masses in three greens, light on top, moving a little"""
    q = random.Random(seed); O = []
    for i in range(n):
        a, e = q.uniform(0, 2 * PI), q.uniform(-.5, 1.); d = r * .72; k = r * q.uniform(.42, .62); p = Vector((x + math.cos(a) * math.cos(e) * d, y + math.sin(a) * math.cos(e) * d * .7, z + math.sin(e) * d * .8)); o = at(ball("lf", k, tn(cols[1] if p.z > z + r * .25 else cols[2] if p.z < z - r * .1 else cols[0]), .016, scale=(1, .85, .82), sub=3), *p); O.append((o, p.copy()))
    O.append((at(ball("lf", r * .72, tn(cols[0]), .016, scale=(1, .8, .9), sub=3), x, y, z), Vector((x, y, z))))
    life(lambda T, tr: [setattr(o, "location", p + Vector((wind * math.sin(T * 1.2 + p.x * 2 + p.z), 0, wind * .5 * math.sin(T * 1.7 + p.x)))) for o, p in O], *[o for o, _ in O])
def tree2(x, y, h=2.6, r=1.1, c="#6a4a38", seed=3, cols=("#5f9a4a", "#7ab85a", "#4a7f42")): rod((x, y, 0), (x + .05, y, h), .10, c, .014); rod((x, y, h * .62), (x + .45, y - .1, h + .1), .045, c, .010); rod((x, y, h * .7), (x - .42, y, h + .15), .045, c, .010); leaves(x, y, h + r * .55, r, cols, 11, seed)
def pot(x, y, z, r=.10, c="#c8683c", kind=0, seed=0, k=1.):
    q = random.Random(seed + int(x * 97)); at(cyl(r * .8, r * 1.5, c, .010, r2=r), x, y, z + r * .75); at(cyl(r * 1.08, r * .3, dark(c, .9), .008), x, y, z + r * 1.45)
    for i in range(9): a = i * 2.4; e = q.uniform(.4, 1.) * r * 2.6 * k; X = (x + math.cos(a) * r * 1.0 * k, y + math.sin(a) * r * .7, z + r * 1.5 + e); rod((x, y, z + r * 1.4), X, .006, "#4a7a3f", 0); at(ball("fl", r * (.42 if kind else .5) * k, tn((("#5f9a4a", "#7ab85a") if not kind else ("#e8574a", "#f2b632", "#f49ab0", "#fff4e2"))[i % (4 if kind else 2)]), .006, scale=(1, .7, .9), sub=2), *X)
def note(x, y, z, w, h, c, kind=0, r=0.):
    """papers on a wall: 0 list, 1 child's drawing (house and sun), 2 photo, 3 star map"""
    S((w, .008, h), (x, y, z), c, hull=.005, rot=(0, r, 0)); f = lambda a, b, u, v, q: S((u * w, .004, v * h), (x + a * w, y - .007, z + b * h), q, hull=0)
    if kind == 0: [f(-.05, .28 - .16 * i, .7 - .1 * (i % 2), .05, "#6a7a9a") for i in range(5)]; f(-.05, .42, .5, .06, "#d8443a")
    elif kind == 1: f(0, -.38, .92, .14, "#7ab85a"); f(-.12, -.10, .36, .36, "#e8574a"); f(-.12, .13, .46, .12, "#6a4a8a"); at(rot(cyl(.12 * w, .006, "#f2b632", 0, seg=18), PI / 2), x + .28 * w, y - .008, z + .28 * h); f(.26, -.20, .05, .26, "#2a2a3a"); f(.38, -.24, .05, .18, "#2a2a3a")
    elif kind == 2: f(0, .04, .84, .72, "#8fc4d8"); f(0, -.18, .84, .28, "#6aa85a"); [(at(rot(cyl(.10 * w, .006, q, 0, seg=14), PI / 2), x + a * w, y - .010, z), f(a, -.18, .16, .26, t)) for a, q, t in ((-.18, "#f0bd92", "#e09a2e"), (.10, "#c98f66", "#5f9c86"), (.30, "#f3c6a0", "#f2b632"))]
    else: [f(.4 * math.sin(i * 2.4), .4 * math.cos(i * 1.7), .05, .04, "#ffe9b0") for i in range(9)]
def clock2(x, y, z, r=.17, c="#e8574a"):
    rot(at(cyl(r, .05, c, .010, seg=36), x, y, z), PI / 2); rot(at(cyl(r * .84, .012, "#fffaf0", 0, seg=36), x, y - .026, z), PI / 2); [S((.010, .006, .028), (x + r * .70 * math.sin(a * PI / 6), y - .034, z + r * .70 * math.cos(a * PI / 6)), "#2a2433", hull=0, rot=(0, a * PI / 6, 0)) for a in range(12)]; h = [rod((x, y - .038, z), (x + q * math.sin(a), y - .038, z + q * math.cos(a)), .007, "#2a2433", 0) for q, a in ((r * .42, 3.9), (r * .62, .9))]; s_ = rod((0, 0, 0), (0, 0, r * .66), .004, "#d8443a", 0); life(lambda T, tr: between(s_, Vector((x, y - .042, z)), Vector((x + r * .66 * math.sin(int(T) * PI / 30 + .012 * math.sin(T * 40) * math.exp(-(T % 1) * 9)), y - .042, z + r * .66 * math.cos(int(T) * PI / 30)))), s_)
def cloth(x, y, z, w, h, c, stripes=None): S((w, .02, h), (x, y, z - h / 2), c, hull=.006); [S((w * 1.005, .022, .022), (x, y, z - h + .04 + .04 * i), stripes, hull=0) for i in range(2)] if stripes else 0
def panels(x0, x1, y, h, c, base, w=.34):
    """wood boards on the lower part of a wall with a rail"""
    S((x1 - x0, .03, h), ((x0 + x1) / 2, y - .015, h / 2), c, hull=0); [S((.012, .008, h - .16), (x, y - .034, h / 2 + .03), dark(c, .82), hull=0) for x in np.arange(x0 + w, x1, w)]; S((x1 - x0, .055, .05), ((x0 + x1) / 2, y - .03, h + .01), base, hull=.006); S((x1 - x0, .05, .12), ((x0 + x1) / 2, y - .03, .06), base, hull=.006)
def pattern(x0, x1, z0, z1, y, c, kind="dots", step=.30):
    """a wall paper: small marks, a bit lighter or darker than the wall"""
    bm = bmesh.new(); r = .020
    for j, z in enumerate(np.arange(z0 + step / 2, z1, step)):
        for x in np.arange(x0 + step / 2 + (step / 2 if j % 2 else 0), x1, step):
            P_ = [(x + r * math.cos(a), y, z + r * 1.4 * math.sin(a)) for a in np.linspace(0, 2 * PI, 9)[:-1]] if kind == "dots" else [(x - .010, y, z - step * .5), (x + .010, y, z - step * .5), (x + .010, y, z + step * .5), (x - .010, y, z + step * .5)]; bm.faces.new([bm.verts.new(q) for q in P_])
    o = obj("pat", bm, tn(c), 0, False); o.visible_shadow = False
# ------------------------------------------------------------------ 1. the kitchen
def kitchen(name="kitchen", wall_c="#f1d9a8", boards="#8fb3a4", units="#5f94a0", top="#e9dcc4", tile=("#e9e0cd", "#b9cfc6"), heater=True):
    with Room(name), ink("#3b2430"):
        Y = 2.05; W0, W1 = -3.1, 3.1; tiles(W0, W1, -3.4, Y, *tile, s=.42, rough=.30); wx, wz, ww, wh = .55, 1.72, 1.36, 1.06
        wall(W0, W1, Y, 2.85, WM(wall_c), holes=[(wx - ww / 2, wx + ww / 2, wz - wh / 2, wz + wh / 2)], base="#e9dcc4"); [wall(-3.4, Y, g * 3.1, 2.85, WM(dark(wall_c, .93)), side=g, base="#e9dcc4") for g in (-1, 1)]; ceiling(W0, W1, -.9, Y + .3, 2.85, WM("#f3ead6")); pattern(W0, wx - ww / 2 - .1, 1.12, 2.7, Y - .004, dark(wall_c, .88)); pattern(wx + ww / 2 + .1, W1, 1.12, 2.7, Y - .004, dark(wall_c, .88)); pattern(wx - ww / 2 - .1, wx + ww / 2 + .1, 2.32, 2.7, Y - .004, dark(wall_c, .88)); panels(W0, W1, Y, 1.02, boards, dark(boards, .78)); [S((.16, 2.6, .14), (x, .8, 2.78), wood("#8a6248"), hull=.010) for x in (-1.9, .0, 1.9)]
        # window with a garden behind it
        window(wx, Y + .02, wz, ww, wh, glass=None, frame="#fff6e6"); S((ww + .22, .26, .05), (wx, Y - .06, wz - wh / 2 - .05), "#fff6e6", hull=.010); [curtain(wx + g * (ww / 2 - .10), Y - .10, wz + wh / 2 + .10, .44, 1.10, "#fbf3e0", "#e8574a", side=-g, phase=g) for g in (-1, 1)]; rod((wx - .95, Y - .10, wz + wh / 2 + .12), (wx + .95, Y - .10, wz + wh / 2 + .12), .014, "#8a6248", .006)
        SKYC = [card([(-9, 13, -2), (12, 13, -2), (12, 13, 9), (-9, 13, 9)], "#a8dcf0", 1.)]; SKYC += [blob(x, 12.8, z, [(a * k, b * k, r * k) for a, b, r in CLOUD], "#ffffff", 1.) for x, z, k in ((-1.5, 4.1, .55), (4.2, 5.2, .75), (1.8, 3.0, .35))]; BUILT[name + "sky"] = SKYC; MOVING[name] += SKYC
        for x, w, h, c, r_ in ((-2.4, 2.4, 2.1, "#e8a878", "#a8483c"), (1.0, 2.6, 2.6, "#f0d8a0", "#7a5a8a"), (4.4, 2.6, 2.2, "#a8c4b0", "#a8483c")): house_(x, 9.0, w, h, c, r_, floors=1, on=0)
        S((22, 7, .1), (1, 6.3, .30), "#86b85e", hull=0); [S((.09, .03, .72), (x, 5.3, .70), "#fff6e6", hull=.006) for x in np.arange(-2.2, 4.2, .20)]; S((7, .03, .05), (1, 5.32, .88), "#fff6e6", hull=.006); rod((1.9, 4.4, .2), (1.85, 4.4, 2.1), .08, "#6a4a38", .010); leaves(1.75, 4.4, 2.55, .85, seed=5, n=9); leaves(-.7, 5.0, .62, .42, seed=9, n=6)
        # units, sink, stove
        def unit(x0, x1, n): S((x1 - x0, .56, .80), ((x0 + x1) / 2, Y - .30, .48), units, hull=.012); S((x1 - x0, .50, .10), ((x0 + x1) / 2, Y - .27, .05), dark(units, .5), hull=0); S((x1 - x0 + .04, .62, .05), ((x0 + x1) / 2, Y - .32, .90), shiny(top, .3, .05), hull=.010); w = (x1 - x0) / n; [(S((w - .05, .02, .62), (x0 + (i + .5) * w, Y - .588, .50), dark(units, 1.10), hull=.007), S((w - .16, .012, .46), (x0 + (i + .5) * w, Y - .602, .50), units, hull=.004), S((.10, .025, .022), (x0 + (i + .5) * w, Y - .62, .76), metal("#e9c878"), hull=.004)) for i in range(n)]
        unit(-.55, 1.62, 4); S((.62, .40, .03), (wx, Y - .32, .925), metal("#c4ccd2", .25), hull=.006); S((.52, .30, .012), (wx, Y - .32, .944), dark("#8a949c", .8), hull=0); rod((wx, Y - .10, .92), (wx, Y - .10, 1.18), .016, metal("#d8dee2"), .006); rod((wx, Y - .10, 1.18), (wx, Y - .30, 1.15), .014, metal("#d8dee2"), .006); at(ball("sp", .05, tn("#f2b632"), .006, scale=(1.2, .8, .6)), wx + .40, Y - .30, .96); [at(cyl(.085, .012, "#fffaf0", .005), wx - .52, Y - .24 - .0 * i, .94 + .018 * i) for i in range(4)]
        S((.66, .60, .90), (2.02, Y - .31, .45), "#f6f0e2", hull=.014); S((.52, .02, .40), (2.02, Y - .625, .42), "#2b2a38", hull=.010); S((.54, .03, .03), (2.02, Y - .65, .68), metal("#d8dee2"), hull=.005); [rot(at(cyl(.028, .03, "#d8443a", .005), 1.80 + i * .148, Y - .63, .80), PI / 2) for i in range(4)]; S((.62, .54, .012), (2.02, Y - .31, .912), "#33303f", hull=0)
        at(cyl(.15, .20, shiny("#d8443a", .22, .03, spec=.8), .010), 1.86, Y - .34, 1.02); at(cyl(.155, .02, shiny("#b8362c", .22), .006), 1.86, Y - .34, 1.13); at(ball("kn", .022, tn("#2b2a38"), .004), 1.86, Y - .34, 1.155); steam(1.86, Y - .38, 1.18); at(ball("ket", .11, metal("#b8c4cc", .22), .010, scale=(1, 1, .85)), 2.20, Y - .22, 1.02); rod((2.12, Y - .22, 1.13), (2.28, Y - .22, 1.13), .012, "#2b2a38", .005)
        S((.74, .42, .30), (2.02, Y - .21, 2.02), metal("#c4ccd2", .3), hull=.012); S((.40, .30, .6), (2.02, Y - .15, 2.45), metal("#b4bcc4", .3), hull=.012)
        # fridge full of life
        S((.74, .62, 1.72), (2.72, Y - .33, .87), shiny("#f0a08c", .3, .02, spec=.6), hull=.018); S((.72, .012, .012), (2.72, Y - .645, 1.26), dark("#f0a08c", .6), hull=0); [S((.03, .04, h), (2.42, Y - .67, z), metal("#e8ecee"), hull=.005) for z, h in ((1.02, .30), (1.42, .18))]; note(2.78, Y - .650, 1.02, .26, .20, "#fffaf0", 1, .05); note(2.62, Y - .650, .76, .15, .20, "#fff0b0", 0, -.06); note(2.88, Y - .650, 1.44, .15, .13, "#fffaf0", 2, -.04); [at(ball("mg", .016, tn(c), .003, scale=(1, .5, 1)), x, Y - .66, z) for c, x, z in (("#3f8fc8", 2.78, 1.11), ("#e8574a", 2.62, .85), ("#5f9c86", 2.62, 1.45), ("#f2b632", 2.98, 1.34))]; S((.5, .3, .2), (2.72, Y - .3, 1.84), "#c8a070", hull=.010); pot(2.95, Y - .3, 1.74, .07, "#5f94a0")
        # shelves on the left, dresser, height marks on the door post
        for z in (1.50, 1.92): S((1.30, .24, .035), (-1.05, Y - .12, z), wood("#8a6248"), hull=.008)
        for i in range(7): x = -1.60 + i * .18; at(cyl(.052, .13 + .03 * (i % 3), shiny(("#e8574a", "#f2b632", "#5f9c86", "#f6efe2", "#3f8fc8", "#c8a070", "#f49ab0")[i], .25, .03), .007), x, Y - .13, 1.59 + .015 * (i % 3)); at(cyl(.045, .025, "#8a6248", .005), x, Y - .13, 1.67 + .03 * (i % 3))
        [rot(at(cyl(.105, .014, ("#fffaf0", "#cfe4ea")[i % 2], .006), -1.56 + i * .24, Y - .06, 2.05), PI / 2 - .12) for i in range(3)]; [at(cyl(.045, .09, shiny(c, .2), .006), x, Y - .12, 1.985) for x, c in ((-.78, "#e8574a"), (-.64, "#3f8fc8"), (-.50, "#f2b632"))]; [rod((-.78 + .14 * i, Y - .13, 1.48), (-.78 + .14 * i, Y - .15, 1.22), .010, metal("#c4ccd2"), .004) for i in range(3)]; [at(ball("lad", .035, metal("#c4ccd2"), .005), -.78 + .14 * i, Y - .15, 1.20) for i in range(3)]
        dx = -2.35; S((.86, .05, 2.02), (dx, Y - .01, 1.01), wood("#c07a52", .5), hull=.012); [S((.62, .02, h), (dx, Y - .045, z), wood(dark("#c07a52", .86), .5), hull=.007) for z, h in ((.50, .70), (1.42, .92))]; [S((.10, .10, 2.12), (dx + g * .48, Y - .03, 1.06), "#fff6e6", hull=.008) for g in (-1, 1)]; S((1.08, .10, .10), (dx, Y - .03, 2.10), "#fff6e6", hull=.008); at(ball("kb", .035, metal("#e9c878"), .005), dx + .34, Y - .08, 1.0); [S((.055, .006, .009), (dx + .48, Y - .084, z), c, hull=0) for z, c in ((.72, "#e8574a"), (.80, "#e8574a"), (.89, "#3f8fc8"), (.97, "#e8574a"), (1.08, "#3f8fc8"), (1.21, "#e8574a"))]
        cloth(dx - .12, Y - .07, 1.62, .30, .78, "#e09a2e"); cloth(dx + .16, Y - .075, 1.60, .20, .60, "#f2b632", "#fff4e2"); [S((.10, .22, .07), (dx + x, Y - .32 + .03 * i, .04), c, hull=.008, rot=(0, 0, .1 * i)) for i, (x, c) in enumerate(((-.36, "#5a3a2c"), (-.22, "#5a3a2c"), (.02, "#e8574a"), (.13, "#e8574a")))]
        clock2(-.18, Y - .04, 2.36); note(-1.86, Y - .02, 1.52, .24, .32, "#fffaf0", 0); note(-1.86, Y - .012, 1.98, .30, .24, "#fffaf0", 1, .03); cat(wx + .42, Y + .02, wz - wh / 2 - .03, k=.92); pot(wx - .45, Y - .02, wz - wh / 2 - .03, .075, "#c8683c", 1); pot(wx - .22, Y - .02, wz - wh / 2 - .03, .06, "#3f8fc8", 0)
        # lamp over the stage, rug, heater, things in front
        rug(0, .1, 1.05, "#c8574a", "#f0d9a0"); lx, ly, lz = -.75, .85, 2.06; rod((lx, ly, lz + .1), (lx, ly, 2.85), .008, "#4a3440", 0); at(cone("lsh", .24, .20, tn("#e8b84a"), .012), lx, ly, lz + .06); b = at(ball("lb", .06, G("#fff0c0", 1.7), 0), lx, ly, lz - .03); lamp("lamp", "POINT", (lx + .15, ly - 1.05, lz + .05), 62, "#ffc070", [b], size=.34, flick=.004, off="#f4ead0")
        if heater:
            hx, hy = -1.15, Y - .16; [S((.075, .10, .56), (hx - .30 + i * .10, hy, .42), "#fff6e6", hull=.008) for i in range(7)]; rod((hx - .36, hy, .16), (hx + .36, hy, .16), .018, "#fff6e6", .005); cloth(hx - .12, hy - .06, .74, .11, .22, "#e8574a", "#fff4e2"); cloth(hx + .06, hy - .06, .74, .11, .22, "#e8574a", "#fff4e2"); lamp("heat", "AREA", (hx, hy - .30, .45), 30, "#ff9a5a", size=.7, tgt=(hx + .5, hy - 2, .8)).data.use_shadow = False
            ex, ey = -.20, 1.28; S((.62, .16, .05), (ex, ey, .05), "#4a5560", hull=.010); S((.58, .12, .40), (ex, ey, .30), "#e9e0cd", hull=.012); S((.48, .02, .28), (ex, ey - .062, .30), "#5a2a20", hull=0); g = [rod((ex - .22, ey - .085, z), (ex + .22, ey - .085, z), .020, G("#ff5a1c", 1.05), 0) for z in (.22, .30, .38)]; [rod((ex - .23 + .115 * i, ey - .115, .17), (ex - .23 + .115 * i, ey - .115, .43), .006, "#8a949c", 0) for i in range(5)]; lamp("heat2", "POINT", (ex, ey - .30, .34), 9, "#ff8a40", g, size=.2, on="#ff5a18", k=1.15, off="#6a3a2c", flick=.03).data.use_shadow = False   # a small electric heater people can warm their hands at
        x, y = 1.95, -.95; table(x, y, 1.1, .7, .74, "#b87a4e"); S((1.14, .30, .012), (x, y, .772), "#f6efe2", hull=0); at(cyl(.17, .06, shiny("#3f8fc8", .2), .008, r2=.20), x - .15, y, .81); [at(ball("fr", .062, tn(c), .007), x - .15 + a, y + b, .87) for a, b, c in ((-.08, 0, "#e8574a"), (.05, -.05, "#f2b632"), (.05, .06, "#7ab85a"), (0, 0, "#f08a3c"))]; at(cyl(.045, .10, shiny("#f6efe2", .2), .006), x + .25, y - .12, .83); chair(1.25, -.72, 1.3, "#b87a4e")
        front([*chair(-1.55, -2.35, .5, "#b87a4e", .50)]); f = bpy.data.objects[:]; pot(1.32, -2.75, .86, .10, "#c8683c", 1, 7, 1.1); front([o for o in bpy.data.objects if o not in f]); 
        for i in range(3): e = cinema.shaft((wx - .45 + i * .45, Y - .1, wz + .3), (wx - 1.35 + i * .45, .1, .05), .30, .52, "#fff0c4", .13); air(e); BUILT.setdefault(name + "beam", []).append(e)
# ------------------------------------------------------------------ 2. the town
def shopfront(x, w, h, c, roof, sign, door_c, kind, lit="#ffe2a0"):
    """house with a shop: window with goods, door, sign with a picture instead of a word, two floors with flower boxes"""
    Y = 2.95; S((w, .7, h), (x, Y + .35, h / 2), WM(c), hull=.016); S((w + .16, .86, .18), (x, Y + .28, h + .05), "#fff0d8", hull=.012); bm = bmesh.new(); a = [bm.verts.new(p) for p in ((x - w / 2 - .12, Y - .16, h + .14), (x + w / 2 + .12, Y - .16, h + .14), (x + w / 2 - .25, Y + .9, h + 1.15), (x - w / 2 + .25, Y + .9, h + 1.15))]; bm.faces.new(a); obj("roof", bm, tn(roof), 0, False); [S((w - .1 - .24 * i, .02, .025), (x, Y - .10 + .20 * i, h + .24 + .19 * i), dark(roof, .8), hull=0, rot=(.76, 0, 0)) for i in range(5)]
    S((w - .1, .10, .55), (x, Y - .03, .28), dark(c, .66), hull=.010); [S((.12, .12, 2.62), (x + g * (w / 2 - .06), Y - .03, 1.31), dark(c, .84), hull=.008) for g in (-1, 1)]; S((w - .02, .16, .42), (x, Y - .05, 2.62), WM(dark(sign, .86)), hull=.012); S((w - .2, .02, .30), (x, Y - .14, 2.62), WM(dark(sign, .97)), hull=0); icon(x, Y - .16, 2.62, kind); [S((w * .22, .012, .020), (x + g * w * .27, Y - .155, 2.62 + z), "#fff4e2", hull=0) for g in (-1, 1) for z in (-.05, .05)]
    sw = w * .56; sx = x - w * .15; S((sw + .12, .08, 1.62), (sx, Y - .02, 1.42), "#fff0d8", hull=.010); S((sw, .03, 1.48), (sx, Y - .05, 1.42), shiny("#31465a", .10, .03, spec=1.), hull=0); gl = S((sw - .06, .02, 1.40), (sx, Y - .062, 1.42), G(lit, .82), hull=0); LAMPS_ = [gl]; S((sw, .20, .04), (sx, Y - .16, .72), "#b87a4e", hull=.008); [S((.035, .05, 1.48), (sx + g * sw / 6, Y - .075, 1.42), "#fff0d8", hull=0) for g in (-1, 1)]; [rod((sx + a, Y - .075, .9 + b), (sx + a + .30, Y - .075, 1.45 + b), .012, G("#ffffff", 1.), 0) for a, b in ((-.52, .25), (-.42, .20))]
    for i in range(6):
        gx = sx - sw / 2 + .16 + i * (sw - .3) / 5
        if kind == "bread": at(ball("br", .10, tn(("#c8823c", "#e0a050", "#b86a30")[i % 3]), .008, scale=(1.25, .8, .72), sub=2), gx, Y - .16, .80); i % 2 or (at(cyl(.085, .10, "#fff0d8", .007), gx, Y - .15, 1.40), at(ball("tp", .07, tn("#e8574a"), .006, scale=(1, 1, .7)), gx, Y - .15, 1.47))
        elif kind == "books": S((.055, .14, .30 - .03 * (i % 3)), (gx, Y - .15, .88), ("#e8574a", "#3f8fc8", "#f2b632", "#5f9c86", "#8f6bb0", "#f6efe2")[i], hull=.006, rot=(0, .08 * (i % 2), 0)); S((.24, .02, .32), (gx, Y - .14, 1.52), ("#8f6bb0", "#5f9c86", "#e8574a", "#f2b632", "#3f8fc8", "#cf5b45")[i], hull=.006) if i % 2 else 0
        else: pot(gx, Y - .15, .74, .06, ("#c8683c", "#3f8fc8", "#f2b632")[i % 3], 1, i)
    S((sw, .10, .04), (sx, Y - .10, 1.33), "#b87a4e", hull=.006) if kind != "flowers" else 0; ddx = x + w * .30; S((.82, .10, 2.12), (ddx, Y - .02, 1.06), "#fff0d8", hull=.010); S((.68, .06, 1.98), (ddx, Y - .05, 1.0), wood(door_c), hull=.008); S((.46, .02, .92), (ddx, Y - .085, 1.40), G(lit, .78), hull=.006); S((.20, .01, .12), (ddx, Y - .10, 1.46), "#fff4e2", hull=.005); S((.03, .05, .22), (ddx - .25, Y - .11, .98), metal("#e9c878"), hull=.005); S((1.0, .34, .08), (ddx, Y - .14, .04), "#b9b2c0", hull=.010)
    n = 2 if w < 3.3 else 3
    for f in range(int((h - 2.9) // 1.25)):
        for i in range(n):
            X = x - w / 2 + (i + .5) * w / n; Z = 3.55 + f * 1.30; S((.70, .07, .94), (X, Y - .02, Z), "#fff0d8", hull=.010); S((.56, .03, .80), (X, Y - .055, Z), shiny("#7fb0c8", .08, .03, spec=1.), hull=0); S((.56, .02, .24), (X, Y - .066, Z + .27), "#fbf3e0", hull=0); [S((.04, .04, .8), (X + a, Y - .07, Z), "#fff0d8", hull=0) for a in (0,)]; S((.56, .04, .035), (X, Y - .07, Z - .02), "#fff0d8", hull=0); [S((.20, .05, .92), (X + g * .47, Y - .04, Z), dark(door_c, 1.05), hull=.007) for g in (-1, 1)]
            if (i + f) % 2 == 0: S((.72, .20, .14), (X, Y - .14, Z - .54), "#8a6248", hull=.008); [at(ball("fb", .075, tn(("#e8574a", "#f49ab0", "#7ab85a", "#f2b632")[q % 4]), .006, sub=2), X - .30 + q * .12, Y - .18, Z - .43 + .03 * (q % 2)) for q in range(6)]
    return gl
def icon(x, y, z, kind):
    """a picture on the shop sign: loaf, book or flower"""
    f = lambda a, b, r, c, sx=1.: at(ball("ic", r, tn(c), .005, scale=(sx, .12, 1), sub=2), x + a, y, z + b)
    if kind == "bread": f(0, -.01, .105, "#fff4e2", 1.7); [S((.018, .012, .085), (x + a, y - .02, z + .02), "#c8823c", hull=0, rot=(0, .4, 0)) for a in (-.07, 0, .07)]
    elif kind == "books": [S((.14, .02, .19), (x + g * .075, y, z), "#fff4e2", hull=.005, rot=(0, g * .10, 0)) for g in (-1, 1)]; [S((.09, .01, .014), (x + g * .075, y - .016, z + h), "#8a90a8", hull=0) for g in (-1, 1) for h in (-.03, .02)]
    else: [f(.08 * math.cos(a), .08 * math.sin(a), .055, "#fff4e2") for a in np.arange(0, 6.2, PI / 2.5)]; q = f(0, 0, .05, "#f2b632"); q.location.y -= .012
def awning(x, w, cols, z=2.42, y=2.90, out=1.05):
    n = 8; xs = np.linspace(x - w / 2, x + w / 2, n + 1)
    for i in range(n):
        bm = bmesh.new(); V = [bm.verts.new(p) for p in ((xs[i], y, z), (xs[i + 1], y, z), (xs[i + 1], y - out, z - .38), (xs[i], y - out, z - .38), (xs[i + 1], y - out, z - .56), ((xs[i] + xs[i + 1]) / 2, y - out, z - .62), (xs[i], y - out, z - .56))]; bm.faces.new((V[0], V[1], V[2], V[3])); bm.faces.new((V[3], V[2], V[4], V[5], V[6])); obj("awn", bm, tn(cols[i % 2]), .008, False)
def bike(x, y, c="#e8574a", k=1.):
    for g in (-.52, .52):
        P_ = [(x + g + .32 * math.cos(a), y, .34 + .32 * math.sin(a)) for a in np.linspace(0, 2 * PI, 25)]; [rod(p, q, .018, "#2b2a38", .005) for p, q in zip(P_, P_[1:])]; [rod((x + g, y, .34), (x + g + .30 * math.cos(a), y, .34 + .30 * math.sin(a)), .004, "#c4ccd2", 0) for a in np.linspace(0, 2 * PI, 9)[:-1]]
    J = dict(a=(x - .52, y, .34), b=(x - .12, y, .34), c=(x - .22, y, .80), d=(x + .36, y, .78), e=(x + .52, y, .34)); [rod(J[p], J[q], .020, c, .006) for p, q in ("ab", "bc", "ca", "cd", "bd", "de")]; S((.26, .12, .05), (x - .24, y, .88), "#4a3440", hull=.006); rod((x + .36, y, .78), (x + .34, y, .98), .016, "#c4ccd2", .005); rod((x + .34, y - .2, 1.0), (x + .34, y + .2, 1.0), .016, "#2b2a38", .005); S((.26, .26, .2), (x + .56, y, .88), "#c8a070", hull=.007); [at(ball("bf", .06, tn(q), .005, sub=2), x + .48 + .08 * i, y - .05, 1.02) for i, q in enumerate(("#f49ab0", "#fff4e2", "#f2b632"))]
def lantern(x, y, name, h=2.9, e=170):
    at(cyl(.11, .34, "#33485a", .010), x, y, .17); rod((x, y, 0), (x, y, h), .034, "#33485a", .009); at(cyl(.07, .06, "#33485a", .007), x, y, h * .55); g = at(cyl(.12, .30, G("#ffe9b0", 1.5), .008, r2=.16, seg=8), x, y, h + .16); at(cone("lt", .20, .16, tn("#33485a"), .009), x, y, h + .38); lamp(name, "POINT", (x, y - .22, h + .1), e, "#ffc878", [g], size=.12, off="#dfe6ea", flick=.004); at(ball("bk", .15, tn("#7ab85a"), .008, scale=(1, .8, .7)), x + .38, y, h * .70); [at(ball("bk", .06, tn(q), .005, sub=2), x + .28 + .07 * i, y - .08, h * .70 + .06 + .03 * (i % 2)) for i, q in enumerate(("#e8574a", "#f49ab0", "#fff4e2", "#e8574a"))]; rod((x, y, h * .78), (x + .38, y, h * .78), .012, "#33485a", .005)
def town(name="town", people=True, wet=False, pots=(-4.6, -.9, 3.9)):
    with Room(name), ink("#2c2742"):
        S((40, 4.4, .1), (0, -2.05, -.13), shiny("#6d7686" if not wet else "#4a5468", .55 if not wet else .14, .10, scale=1.2, spec=.4 if not wet else .8), hull=0); [S((1.1, .12, .004), (x, -2.2, -.077), "#f0e6cc", hull=0) for x in np.arange(-16, 17, 2.3)]; S((40, 2.75, .16), (0, 1.60, -.08), concrete("#cdbfae" if not wet else "#9a93a4", .6 if not wet else .30), hull=.010); [S((.016, 2.7, .004), (x, 1.6, .002), "#a89a8c" if not wet else "#6f687c", hull=0) for x in np.arange(-19.5, 20, .75)]; [S((40, .016, .004), (0, y, .002), "#a89a8c" if not wet else "#6f687c", hull=0) for y in (.9, 1.6, 2.3)]; S((40, .16, .20), (0, .16, -.09), "#e6dccb" if not wet else "#b4aebc", hull=.010)
        GL = [shopfront(-9.6, 3.8, 5.4, "#f0b48c", "#a8483c", "#5f9c86", "#5f9c86", "flowers"), shopfront(-5.7, 3.9, 4.2, "#f6dc9c", "#7a5a8a", "#c8443c", "#c8443c", "bread"), shopfront(-1.7, 3.7, 5.5, "#8fc0c4", "#a8483c", "#3a5a86", "#e09a2e", "books"), shopfront(4.1, 3.7, 4.2, "#f2a898", "#4a6a7a", "#f2b632", "#3a7a70", "flowers"), shopfront(8.0, 3.9, 5.5, "#cfd8a4", "#a8483c", "#8f6bb0", "#8f6bb0", "books"), shopfront(12.0, 3.8, 4.2, "#f0c8a0", "#7a5a8a", "#5f9c86", "#c8443c", "bread")]
        awning(-6.3, 2.4, ("#e8574a", "#fff4e2")); awning(3.55, 2.3, ("#5f9c86", "#fff4e2"))
        # a gap between two houses: the town goes on up the hill
        [S((3.2, .4, .10), (1.25, 4.2 + i * .42, .05 + i * .10), "#c4b8b0", hull=.008) for i in range(9)]; S((9, 6, .1), (1.2, 10.5, .84), "#94c06a", hull=0)
        for x, y, w, h, c, r_ in ((-.35, 8.6, 1.9, 3.4, "#f0d0a4", "#a8483c"), (2.75, 9.0, 1.9, 4.0, "#b8d0d0", "#7a5a8a"), (.9, 12.5, 2.4, 4.6, "#f0b8a0", "#4a6a7a")): house_(x, y, w, h + .8, c, r_, on=0)
        leaves(1.45, 7.3, 2.0, .75, seed=4); rod((1.45, 7.3, .8), (1.45, 7.3, 1.7), .07, "#6a4a38", .008); [rod((g, 4.0, .1), (g, 7.9, 2.0), .03, "#33485a", .006) for g in (-.25, 2.75)]
        B = [blob(x, 30, z, [(a * k, b * k, r * k) for a, b, r in CLOUD], "#ffffff", 1.) for x, z, k in ((-14, 12, 1.6), (-4, 15, 2.2), (6, 11, 1.4), (15, 14.5, 2.), (24, 12, 1.5))]; BUILT[name + "sky"] = B; life(lambda T, tr: [setattr(o, "location", ((T * .10 + i * .3) % 6 - 3, 0, 0)) for i, o in enumerate(B)], *B)
        bunting((-3.4, 2.8, 4.2), (-.0, -.2, 3.9)); bunting((2.4, 2.8, 4.1), (5.8, 2.7, 3.8), .3)
        lantern(-3.45, 2.35, "lamp"); lantern(5.75, 2.35, "lamp2"); lantern(-11.4, 2.35, "lamp3"); tree2(-7.65, .85, 2.3, .95, seed=6); tree2(6.95, .85, 2.4, 1.0, seed=8); tree2(13.6, .9, 2.4, 1., seed=2); bike(-.35, 2.55, "#3f8fc8"); [S((1.3, .10, .05), (2.0, 2.48 + .11 * i, .46), wood("#c07a52"), hull=.007) for i in range(3)]; [S((1.3, .04, .09), (2.0, 2.80, .66 + .13 * i), wood("#c07a52"), hull=.007) for i in range(2)]; [S((.06, .36, .46), (2.0 + g * .56, 2.6, .23), "#33485a", hull=.007) for g in (-1, 1)]
        for i, x in enumerate((3.0, 3.28, 3.58, 3.9)): at(cyl(.13, .26, metal(("#c4ccd2", "#8fb3a4")[i % 2], .4), .008, r2=.15), x, 2.55 - .05 * (i % 2), .13); [at(ball("fw", .075, tn(q), .006, sub=2), x + .09 * math.cos(a), 2.5 - .05 * (i % 2) + .06 * math.sin(a), .36 + .05 * (j % 2)) for j, (a, q) in enumerate(((k * 1.05, ("#e8574a", "#f2b632", "#f49ab0", "#fff4e2", "#8f6bb0")[(k + i) % 5]) for k in range(6)))]
        S((.52, .05, .80), (-7.35, 2.35, .42), "#2f3a42", hull=.012, rot=(-.16, 0, 0)); [S((w, .01, .035), (-7.35, 2.315 + .012 * i, .66 - .12 * i), "#fff4e2", hull=0, rot=(-.16, 0, 0)) for i, w in enumerate((.34, .26, .36, .20))]; at(cyl(.15, .52, "#5f9c86", .010), -2.75, .72, .26); at(cyl(.165, .05, "#4a7f6e", .008), -2.75, .72, .54); car(9.6, -.75, "#5f9c86", -1); car(-11.5, -.75, "#f2b632", 1); at(cyl(.13, .50, "#d8443a", .010), .95, .55, .25); at(ball("hy", .14, tn("#d8443a"), .010), .95, .55, .52)
        if people: passers((("gran", 2.25, -13, 13, .55, 9., .93), ("max", 1.95, 14, -14, 1.05, 4.5, 1.02), ("mum", 2.15, -14, 14, 1.0, 21., .98), ("kim", 2.05, -13.4, 14.6, 1.0, 21.2, .66), ("teacher", 2.3, 14, -14, .9, 17., 1.)))
        P_ = []
        for i in range(4):   # pigeons that pick
            x, y, g = -2.55 + .34 * i + .1 * (i % 2), .62 + .16 * (i % 3), 1 - 2 * (i % 2); c = ("#8a94a8", "#a8a0b4")[i % 2]; at(ball("pg", .052, tn(c), .006, scale=(1.35, .85, .95)), x, y, .105); rot(at(cone("pt", .030, .10, tn(dark(c, .75)), .005), x - g * .085, y, .115), 0, -g * 1.9, 0); [rod((x + q, y - .02 * q / .015, 0), (x + q, y, .07), .005, "#d8745a", 0) for q in (-.015, .015)]; h = at(ball("ph", .030, tn("#5f7a86"), .005), x + g * .055, y, .175); k = rot(at(cone("pb", .009, .03, tn("#e8a04a"), 0), x + g * .092, y, .172), 0, g * PI / 2, 0); P_.append((h, k, x, y, i, g))
        life(lambda T, tr: [(setattr(h, "location", (x + g * (.055 + .035 * e), y, .175 - .12 * e)), setattr(k, "location", (x + g * (.092 + .035 * e), y, .172 - .13 * e))) for h, k, x, y, i, g in P_ for e in [max(0, math.sin(T * 2.6 + i * 1.9)) ** 6]], *[q for p in P_ for q in p[:2]])
        f = bpy.data.objects[:]; [pot(x, -2.75, z, .15, "#c8683c", 1, i, .85) for i, (x, z) in enumerate((x, .30) for x in pots)]; [S((.5, .5, .40), (x, -2.75, .11), WM("#c8a47c"), hull=.012) for x in pots]; front([o for o in bpy.data.objects if o not in f and o.parent is None])
        if wet: [poly([(x + a * math.cos(t) * (1 + .16 * math.sin(3 * t + x)), y + b * math.sin(t) * (1 + .16 * math.cos(2 * t + y))) for t in np.linspace(0, 2 * PI, 26)[:-1]], "#7f90b4", .001, .005, shiny("#66779c", .03, .04, spec=1.)) for x, y, a, b in ((-4.4, 1.0, .7, .2), (-.2, 1.25, .8, .24), (3.0, .85, .75, .2), (6.2, 1.2, .7, .2), (-7.4, 1.4, .6, .2))]; [poly([(x + a * math.cos(t), y + b * math.sin(t)) for t in np.linspace(0, 2 * PI, 26)[:-1]], "#7f90b4", -.078, -.074, shiny("#5a6a90", .03, .04, spec=1.)) for x, y, a, b in ((-3, -.8, 1.1, .3), (2.4, -1.2, 1.3, .35), (6.8, -.7, 1., .3))]; RAINY[name] = True
        for i, g in enumerate(GL): g.visible_shadow = False
# ------------------------------------------------------------------ 3. the classroom
def school(name="school", people=True):
    with Room(name), ink("#33283c"):
        Y = 3.3; X0, X1 = -3.1, 3.3; planks(X0, X1, -3.4, Y, "#c08a58", .30, .22); H_ = [(y - .62, y + .62, .95, 2.55) for y in (-1.6, .2, 2.0)]; wall(-3.4, Y, X0, 3.1, WM("#f3e4c4"), side=-1, holes=H_, base="#8a6248"); wall(X0, X1, Y, 3.1, WM("#f3e4c4"), base="#8a6248"); wall(-3.4, Y, X1, 3.1, WM("#e8d6b4"), side=1, base="#8a6248"); ceiling(X0, X1, -.7, Y, 3.1, WM("#fbf2dc")); panels(X0, X1, Y, .92, "#7fa8a0", "#5a7f78")
        for a, b, c, d in H_: window(X0 + .0, (a + b) / 2, (c + d) / 2, b - a, d - c, side=-1, glass=None, frame="#fffaf0"); S((.24, b - a + .2, .05), (X0 + .05, (a + b) / 2, c - .05), "#fffaf0", hull=.008)
        bx, bz = .15, 1.72; S((2.5, .05, 1.22), (bx, Y - .03, bz), wood("#b87a4e"), hull=.012); S((2.34, .03, 1.06), (bx, Y - .06, bz), shiny("#3a6a58", .6, .10), hull=0); [S((w, .006, .022), (bx - .95 + w / 2 + q, Y - .079, bz + .34 - .15 * i), "#eef4ea", hull=0) for i, (w, q) in enumerate(((.9, 0), (.7, 0), (.82, 0), (.4, 0)))]; at(rot(cyl(.20, .006, "#f2dc8a", 0, seg=28), PI / 2), bx + .55, Y - .080, bz + .08); at(rot(cyl(.17, .007, "#3a6a58", 0, seg=28), PI / 2), bx + .55, Y - .082, bz + .08); [S((.10, .006, .014), (bx + .55 + .29 * math.cos(a), Y - .080, bz + .08 + .29 * math.sin(a)), "#f2dc8a", hull=0, rot=(0, -a, 0)) for a in np.arange(0, 6.2, PI / 4)]; S((2.34, .10, .03), (bx, Y - .10, bz - .56), wood("#b87a4e"), hull=.006); [S((.09, .025, .022), (bx - .7 + .16 * i, Y - .12, bz - .535), c, hull=0) for i, c in enumerate(("#fffaf0", "#f2b632", "#e8574a"))]
        clock2(bx, Y - .05, 2.72, .18, "#3a5a86"); S((1.5, .62, .05), (.62, Y - .95, .78), wood("#a8683e"), hull=.010); S((1.36, .04, .60), (.62, Y - 1.22, .46), wood("#8f5836"), hull=.010); [S((.06, .5, .76), (.62 + g * .68, Y - .95, .38), wood("#8f5836"), hull=.008) for g in (-1, 1)]; at(ball("gl", .15, shiny("#5fa8d0", .2, .04), .008), 1.10, Y - .95, 1.06); [at(ball("ld", .06, tn("#7ab85a"), 0, scale=(1, .4, 1.2), sub=2), 1.10 + a, Y - 1.075, 1.06 + b) for a, b in ((-.05, .04), (.06, -.03))]; rod((1.10, Y - .95, .82), (1.10, Y - .95, .92), .016, "#e9c878", .005); [S((.24, .18, .045), (.18, Y - .95, .83 + .05 * i), c, hull=.006, rot=(0, 0, .1 * i)) for i, c in enumerate(("#e8574a", "#3f8fc8", "#f2b632"))]; at(ball("ap", .05, tn("#d8443a"), .006), .42, Y - 1.0, .86)
        rod((-1.0, Y - .06, 2.62), (-2.9, Y - .06, 2.62), .006, "#8a6248", 0); [note(-1.2 - .36 * i, Y - .05, 2.42, .28, .34, c, k, .04 * (i % 2 * 2 - 1)) for i, (c, k) in enumerate((("#fffaf0", 1), ("#cfe4ea", 1), ("#fff0b0", 1), ("#fffaf0", 2), ("#f6d8d0", 1)))]; S((1.1, .03, .82), (-2.3, Y - .02, 1.62), "#cfe4ea", hull=.012); [at(ball("mp", r, tn(c), 0, scale=(1.4, .06, 1), sub=2), -2.3 + a, Y - .04, 1.62 + b) for a, b, r, c in ((-.28, .10, .13, "#7ab85a"), (.08, .12, .17, "#f2b632"), (.0, -.18, .11, "#e8a878"), (.34, -.12, .10, "#5f9c86"))]
        for z in (1.12, 1.52, 1.92): S((1.1, .28, .035), (2.55, Y - .15, z), wood("#a8683e"), hull=.007)
        [S((.05, .30, 1.5), (2.55 + g * .56, Y - .15, 1.42), wood("#a8683e"), hull=.007) for g in (-1, 1)]; q = random.Random(4); [S((.05, .18, h), (2.08 + i * .062, Y - .16, z + .02 + h / 2), q.choice(("#e8574a", "#3f8fc8", "#f2b632", "#5f9c86", "#8f6bb0", "#f6efe2")), hull=.005) for z in (1.12, 1.52) for i in range(14 if z < 1.5 else 9) for h in [q.uniform(.20, .31)]]; pot(2.3, Y - .15, 1.94, .08, "#c8683c", 0, 3, 1.2); at(ball("sk", .09, tn("#fffaf0"), .007, scale=(1, .8, 1.2)), 2.80, Y - .15, 2.05)
        for i, c in enumerate(("#e8574a", "#3f8fc8", "#f2b632", "#5f9c86", "#8f6bb0")): y = -.9 + i * .62; S((.05, .05, .05), (X1 - .06, y, 1.42), metal("#c4ccd2"), hull=.004); S((.16, .30, .38), (X1 - .13, y, 1.16), c, hull=.010); S((.05, .22, .18), (X1 - .23, y, 1.06), dark(c, .82), hull=.006); rod((X1 - .10, y - .06, 1.34), (X1 - .06, y, 1.44), .010, dark(c, .7), 0)
        def desk(x, y, fr=False):
            o = [S((.82, .50, .04), (x, y, .72), wood("#d8a468", .35), hull=.008), S((.70, .40, .12), (x, y + .02, .63), "#5a7f94", hull=.007), *[rod((x + g * .36, y + b * .20, 0), (x + g * .36, y + b * .20, .70), .016, "#3a5a6c", .005) for g in (-1, 1) for b in (-1, 1)]]; return o
        for x, y in ((-1.95, .55), (-1.95, 1.75), (1.95, .35), (1.95, 1.55)): desk(x, y); chair(x, y - .48, PI, "#c07a52"); S((.24, .30, .02), (x - .1, y, .75), "#fffaf0", hull=.004, rot=(0, 0, .12)); S((.16, .22, .04), (x + .22, y + .02, .76), "#3f8fc8" if y < 1 else "#e8574a", hull=.005); rod((x + .02, y - .1, .755), (x + .12, y + .04, .755), .006, "#f2b632", 0)
        for i, (x, y) in enumerate(((-1.3, 1.2), (1.3, 1.2))): rod((x, y, 2.55), (x, y, 3.1), .008, "#4a3440", 0); b = at(ball("lb", .15, G("#fff4d8", 1.1), .008), x, y, 2.45); lamp("lamp%d" % i, "POINT", (x, y - .1, 2.25), 30, "#fff0d0", [b], size=.2, off="#efe6d4", flick=.0)
        if people: sitters((("kim", -1.95, 1.32, 0, 90, P(hip=(0, 0, .72), feet=[(.30, .13, .1), (.30, -.13, .1)], hands=[(.34, .16, 1.12), (.32, -.16, 1.12)], lean=.12, yaw=-.35), .66), ("leo", 1.95, 1.12, 0, 90, P(hip=(0, 0, .72), feet=[(.30, .13, .1), (.30, -.13, .1)], hands=[(.34, .16, 1.12), (.30, -.05, 1.36)], lean=.16, yaw=.45, nod=.12), .66)))
        BUILT[name + "sky"] = [card([(-14, -9, -3), (-14, 16, -3), (-14, 16, 12), (-14, -9, 12)], "#bfe6f4", 1.)]; MOVING[name] += BUILT[name + "sky"]; [leaves(-6.2, y, 1.9, 1.2, seed=i, n=8) for i, y in enumerate((-2.5, .8, 3.8))]
        front(desk(-.95, -2.35) + [S((.16, .22, .05), (-1.05, -2.35, .77), "#e8574a", hull=.006), S((.17, .23, .04), (-1.03, -2.33, .82), "#3f8fc8", hull=.006)])
        for a, b, c, d in H_: e = cinema.shaft((X0 + .1, (a + b) / 2, 2.0), (X0 + 3.0, (a + b) / 2 - .2, .1), .9, 1.15, "#ffe9b8", .16); air(e); BUILT.setdefault(name + "beam", []).append(e)
        dust = [at(ball("du", .008, G("#fff6d8", 1.2), 0, sub=1), 0, 0, 0) for _ in range(26)]; life(lambda T, tr: [setattr(o, "location", (-2.6 + 3.4 * ((i * .618 + .010 * T) % 1), -.6 + 2.4 * ((i * .37) % 1), .5 + 1.7 * ((i * .27 - .014 * T) % 1) + .03 * math.sin(T + i))) for i, o in enumerate(dust)], *dust)
        for o in dust: o.visible_shadow = False
# ------------------------------------------------------------------ light: every place has its own, none of them is purple by habit
LOOKS2 = dict(
    morning=dict(low="#fff2d0", high="#8cc8ec", sky=.95, sun=5.2, suncol="#ffe6b0", dir=(-.42, -.62, -.62), key=62, keycol="#fff4e4", tint=(1.02, 1., .97), ground="#7a5a50", rim="#fff6d0", rimk=.9, night=0, lit=(.55, 1.05, .66)),
    evening2=dict(low="#5a4a7a", high="#2c3468", sky=.55, sun=0, suncol="#a8b8ff", dir=(.10, .26, -.96), key=34, keycol="#ffd2a4", tint=(1.03, .98, .92), ground="#3a2430", rim="#ffc890", rimk=.9, night=0, lit=(.65, .85, .55)),
    night2=dict(low="#3a4a80", high="#1c2654", sky=.9, sun=2.2, suncol="#a8c4ff", dir=(-.10, .28, -.95), key=18, keycol="#a8b8f0", tint=(.92, .95, 1.06), ground="#1c1c38", rim="#bcd0ff", rimk=.9, night=1, lit=(.75, .8, .5)),
    sunny=dict(low="#d8f0f4", high="#58b0e8", sky=.92, sun=3.6, suncol="#fff0cc", dir=(.55, .45, -.80), key=30, keycol="#ffffff", tint=(1.02, 1.01, .98), ground="#6a5f72", rim="#fff8e0", rimk=.6, night=0, lit=(.45, 1.15, .70)),
    golden=dict(low="#ffd49a", high="#7a9ad8", sky=.80, sun=4.4, suncol="#ffb86a", dir=(.90, .30, -.42), key=26, keycol="#ffe2c4", tint=(1.05, .98, .90), ground="#5a4460", rim="#ffdf9a", rimk=1., night=0, lit=(.65, 1.05, .58)),
    rain2=dict(low="#b8c8d8", high="#7f94b0", sky=.86, sun=.9, suncol="#e4ecff", dir=(.30, .30, -.90), key=46, keycol="#eef2ff", tint=(.98, 1., 1.02), ground="#46506a", rim="#e4f0ff", rimk=.6, night=0, lit=(.45, .95, .70)),
    dusk=dict(low="#ff9f7a", high="#3f4a98", sky=.62, sun=1.4, suncol="#ff9a68", dir=(.90, .30, -.30), key=24, keycol="#d8b8e8", tint=(1.02, .95, .97), ground="#2f2648", rim="#ffc49a", rimk=1., night=.3, lit=(.65, .85, .55)),
    afternoon=dict(low="#fff0cc", high="#9cd0ec", sky=.85, sun=5.5, suncol="#ffdf9c", dir=(.80, -.10, -.52), key=44, keycol="#fff6e8", tint=(1.02, 1., .96), ground="#6a4a44", rim="#fff2c4", rimk=.9, night=0, lit=(.55, 1.1, .64)),
    grey=dict(low="#d4dce4", high="#a8b8c8", sky=.9, sun=.6, suncol="#ffffff", dir=(.80, -.10, -.52), key=50, keycol="#eef4ff", tint=(.98, 1., 1.02), ground="#565c70", rim="#f0f6ff", rimk=.5, night=0, lit=(.45, 1., .68)))
DAYLIGHT = ("morning", "sunny", "golden", "afternoon")   # lamps are off here unless a shot says lamps=dict(lamp=1)
SKY = dict(morning=("#a8dcf0", "#ffffff"), evening2=("#4a4a86", "#7a6aa0"), night2=("#1c2654", "#33407a"), sunny=("#a8dcf0", "#ffffff"), golden=("#ffd49a", "#fff0d8"), rain2=("#aebccc", "#c8d4e0"), dusk=("#ff9f7a", "#ffc8b0"), afternoon=("#bfe6f4", "#ffffff"), grey=("#c4d0da", "#e4eaee"))
# ------------------------------------------------------------------ rain: falls round every umbrella of props2
NR, NS = 1100, 170; RG = np.random.default_rng(5); RX, RY, RZ, RB = RG.random((4, NR)); SX, SY, SP_ = RG.random((3, NS)); NQ = NR + 2 * NS; RAIN = [None]
def rainmesh(): me = bpy.data.meshes.new("rain2"); me.from_pydata([(0, 0, 0)] * (4 * NQ), [], [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(NQ)]); me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); me.materials.append(toon25.shared("alpha")); o = bpy.data.objects.new("rain2", me); bpy.context.scene.collection.objects.link(o); o.visible_shadow = False; RAIN[0] = o; return o
def dry_under(P_, M):
    if M is None: return np.zeros(len(P_), bool)
    Mi = np.array(M.inverted()); Q = P_ @ Mi[:3, :3].T + Mi[:3, 3]; r = np.hypot(Q[:, 0], Q[:, 1]); top = props2.UH - props2.UD * (1 - np.cos(np.clip(r / props2.UR, 0, 1) * 1.2)) / (1 - math.cos(1.2)); return (r < props2.UR) & (Q[:, 2] < top)
def rainstep(s, tr, pos, tg, M, gz=.012):
    f = np.array([tg.x - pos.x, tg.y - pos.y]); f /= max(np.hypot(*f), 1e-6); c = np.array([pos.x, pos.y]) + f * 4.2; W = 4.6; t = tr + s["ph"] * .37 + 20; v = 8.4 * (.9 + .25 * RB); H = 6.2; r = np.array([f[1], -f[0], 0.]); P_ = np.zeros((NQ, 4, 3)); A = np.zeros((NQ, 4)); sl = np.array([-.10, .02, 1.])
    z = (RZ * H - v * t) % H; h = np.stack([c[0] + ((RX * 2 * W - c[0]) % (2 * W)) - W + sl[0] * z, c[1] + ((RY * 2 * W - c[1]) % (2 * W)) - W, z], 1); tl = h + sl * (.22 + .20 * RB)[:, None]; cp = np.array(pos); d = np.linalg.norm(h - cp, axis=1); w = (.0020 + .0010 * np.clip(d, 0, 9))[:, None] * r; P_[:NR] = np.stack([h - w, h + w, tl + w * .3, tl - w * .3], 1); a = .62 * np.clip((d - .75) / .9, 0, 1) * (.5 + .5 * RB) * np.clip((11 - d) / 5, .25, 1); a[dry_under(h, M) | dry_under(tl, M) | (h[:, 1] > 2.75)] = 0; b = s.get("dry")
    if b: a[(h[:, 0] > b[0]) & (h[:, 0] < b[1]) & (h[:, 1] > b[2]) & (h[:, 1] < b[3])] = 0
    A[:NR] = np.stack([a, a, a * .1, a * .1], 1); q = t / .34 + SP_; n = np.floor(q); u = q - n; g = np.stack([c[0] - 3.2 + 6.4 * ((SX + n * .618) % 1), c[1] - 3.6 + 6. * ((SY + n * .4142) % 1), np.zeros(NS)], 1); g[:, 2] = np.where(g[:, 1] > .08, gz, -.07); ok = ~dry_under(g + np.array([0, 0, .02]), M) & (g[:, 1] < 2.75); e = .02 + .07 * u; dn = np.linalg.norm(g - cp, axis=1)
    for j, sg in enumerate((-1, 1)): k = NR + j * NS; b = g + r * (sg * .012); tp = g + r * (sg * e * .62)[:, None] + np.stack([0 * u, 0 * u, e * np.sin(PI * np.clip(u * 1.1, 0, 1)) * .95], 1); w = (.003 + .0013 * dn)[:, None] * r; P_[k:k + NS] = np.stack([b - w, b + w, tp + w * .4, tp - w * .4], 1); aa = .7 * (1 - u) * ok * np.clip((dn - .8) / .8, 0, 1); A[k:k + NS] = np.stack([aa * .4, aa * .4, aa, aa], 1)
    me = RAIN[0].data; me.vertices.foreach_set("co", P_.ravel()); C = np.empty((NQ * 4, 4)); C[:, :3] = np.array(lin("#f4f9ff")); C[:, 3] = A.ravel(); me.color_attributes["Col"].data.foreach_set("color", C.ravel()); me.update()
def _setglow(o, h, k=1.):
    for m in o.data.materials: e = next((n for n in m.node_tree.nodes if n.type == "EMISSION"), None); e and (setattr(e.inputs[0], "default_value", (*lin(h), 1)), setattr(e.inputs[1], "default_value", k))
def move(s, tr, T, ni, CAST, kv):
    """for world.py: lamps, parts, and everything that lives by itself"""
    lk = s["look"] if isinstance(s["look"], str) else s["look"][1]; q = dict(s, lamps=dict(dict.fromkeys(("heat", "heat2"), float(lk in ("evening2", "night2"))), **({n: 0. for n in ("lamp", "lamp2", "lamp3", "lamp0", "lamp1")} if lk in DAYLIGHT else dict(lamp=.25, lamp2=.25, lamp3=.25) if lk == "rain2" else {}), **(s.get("lamps") or {}))); CROWD[0] = s.get("crowd", 0); kitmove(q, tr, T, ni, CAST, kv); [f(T, tr) for f in LIFE.get(s["set"], ())]; lk = s["look"] if isinstance(s["look"], str) else s["look"][1]
    if lk in SKY:
        B = BUILT.get(s["set"] + "sky", ()); [_setglow(o, SKY[lk][0 if o.name.startswith("card") else 1]) for o in B]
        for o in BUILT.get(s["set"] + "beam", ()): o.hide_render = lk not in ("morning", "afternoon", "golden", "sunny")
def late(s, tr, pos, tg):
    """for world.py: runs after the things in the hands are placed, so rain knows where the umbrella is"""
    if RAIN[0] is None: return
    on = RAINY.get(s["set"]) and s.get("rain", 1); RAIN[0].hide_render = not on
    if on: u = next((n for n, q in (s.get("props") or {}).items() if q["kind"] == "umbrella"), None); M = next((o.matrix_world @ m.inverted() for part, o, m in props2.OBJ[u] if part == "roof"), None) if u else None; rainstep(s, tr, pos, tg, M)
def put_rain(*names):
    """call once in world.py after building the wet places"""
    o = rainmesh(); [MOVING.setdefault(n, []).append(o) for n in names]
