"""Third set of additions to the Roblox Style: swimming, a walking crowd, better weak poses, people who break into blocks, water that flows.  fx.py, fxmore.py and stage.py stay as they are, engine.py only got three short places that look for the line below; a film switches everything on with one line in its world.py, after "from places import *":
  import more                        (it brings fxmore with it; engine.py then loads more_acts.py by itself, also for the timeline and the finger print)
  from more_house import *           only for the cut-open house:  cuthouse("home")
  from more_map import *             only for the world seen from above:  worldmap("map")
In shots.py:
  act=dict(Bo=[(0, "swim", -3, 0, 0), (.02, "swim", 3, 0, 0, 4.)])       poses: swim swimb tread swept floatback | lie sprawl flop | facepalm facehide armsup   (more_acts.py)
  deep=dict(Bo=[(0, 0), (1.5, 1.2)])                                      metres under the surface
  fx=[dict(k="water", level=1., flow=(1.4, 0))]                           the water flows: small waves and bits of foam travel with it.  Foam, drops and bubbles around swimmers come by themselves
  fx=[dict(k="dissolve", who="Bo", t=.8, dur=1.3, mode="fall" | "rise" | "burst", back=False, order="up" | "down" | "mix", wind=(0, 0))]      back=True puts the person together
  walk="calm" | "slow" | "hurry" | "panic" | "stop" | "none" (nobody there: flood, night)  or [(0, "calm"), (1.2, "stop")], stare="Bo" or (x, y)       the walking crowd of the place
In world.py after the place:  more.walkers("yard", 12)      without lanes: made for street() (far pavement and road, past the parked cars).  Other places: more.walkers("park", 14, [(x0, y0, x1, y1), ...])
Everything is a pure function of the time of the scene."""
import math, random, sys
import numpy as np, bpy
from mathutils import Matrix, Vector
import more_acts, places, fx, people, stage, classic as CL
from places import Big, MOVING, thing_ob, TR, RX, RY, RZ, lin, shade, kit
from classic import U, HX, HZ
from more_acts import ss, mix, clamp
fxmore = more_acts.fx_(); PI = math.pi
assert places.BODYIS[0] == "classic", "more.py is only for the classic body"
fxmore.NEW = (*fxmore.NEW, "dissolve", "wake", "flow", "bubbles")

# ------------------------------------------------------------------ a crowd that walks: five small pieces for each person, moved like stiff block people
WALK, SPEED = {}, dict(calm=1., slow=.6, hurry=1.75, panic=3., stop=0.); LEG = .78
SKINS = ("#f0c39c", "#d99a6c", "#b9754a", "#8a5634", "#f6d3b2", "#6b4028"); HAIRS = ("#2a1f22", "#5a3420", "#c4602c", "#e6bc62", "#20222e", "#7a4a2a", "#b8b4b0"); TOPS = ("#e2574c", "#3f8fd0", "#f0b429", "#4fa86a", "#8f6fe0", "#ef7fa8", "#f2efe6", "#ff8a3c", "#2fa39a", "#5a6478"); PANTS = ("#39405e", "#4a3f6a", "#5a4a3a", "#2f3442", "#6a7a8a", "#7a4a3a")
def _one(R, i):
    """body, two arms, two legs of one passer-by; every one is dressed differently"""
    sk, hc, tp, t2, pa = SKINS[R.randrange(6)], HAIRS[R.randrange(7)], TOPS[(i * 3 + R.randrange(3)) % 10], TOPS[R.randrange(10)], PANTS[R.randrange(6)]; g = Big(); B = lambda s, p, c, k="plastic", r=.02, **q: g.box(s, p, c, k, r, **q); kind = i % 6; short = R.random() < .35
    B((.39, .78, .78), (0, 0, 1.165), tp); B((.392, .782, .10), (0, 0, .83), shade(pa, .9), r=.01)
    if kind == 0: [B((.40, .79, .09), (0, 0, z), t2, r=.01) for z in (1.02, 1.22, 1.42)]
    if kind == 1: B((.02, .30, .76), (.19, 0, 1.17), "#f4f1ea", r=.005); [B((.03, .05, .76), (.20, y, 1.17), shade(tp, .7), r=.005) for y in (-.16, .16)]
    if kind == 2: B((.20, .56, .56), (-.29, 0, 1.20), t2, r=.05); [B((.40, .09, .50), (.004, y, 1.32), shade(t2, .75), r=.01) for y in (-.24, .24)]
    if kind == 3: B((.40, .79, .24), (0, 0, 1.18), t2, r=.01)
    if kind == 4: B((.42, .81, .16), (0, 0, 1.48), t2, r=.05); B((.05, .14, .34), (.20, .16, 1.30), t2)
    if kind == 5: B((.46, .84, .34), (0, 0, .74), tp, r=.04)   # a skirt or a long coat
    B((.47, .47, .46), (0, 0, 1.785), sk, "skin", .10, n=3); [B((.014, .055, .10), (.234, y, 1.81), "#17131c", r=.006) for y in (-.085, .085)]; B((.014, R.choice((.08, .15, .17)), .032), (.234, 0, 1.68), "#5a1f22", r=.006)
    h = R.randrange(5)
    if h == 4: B((.55, .55, .17), (-.01, 0, 1.98), t2, "cloth", .06); B((.24, .42, .04), (.32, 0, 1.92), shade(t2, .8), "cloth", .015); B((.14, .52, .18), (-.20, 0, 1.84), hc, "hair", .04)
    else:
        B((.54, .54, .16), (-.01, 0, 1.985), hc, "hair", .05); B((.10, .50, .12), (.21, 0, 1.955), shade(hc, 1.08), "hair", .03); l = (.30, .62, .30, .44)[h]; B((.16, .53, l), (-.20, 0, 1.98 - l / 2), hc, "hair", .04)
        if h == 1: [B((.30, .08, .44), (-.08, y, 1.80), hc, "hair", .03) for y in (-.26, .26)]
        if h == 2: B((.24, .24, .22), (-.16, 0, 2.12), hc, "hair", .08, n=2)
    b = g.make("walker", True); g = Big(); g.box((.38, .385, .42), (0, 0, -.11), tp, "plastic", .02) if not short else g.box((.38, .385, .22), (0, 0, -.01), tp, "plastic", .02); g.box((.376, .381, .35 if not short else .56), (0, 0, -.49 if not short else -.385), sk, "skin", .02); a = g.make("walkarm", True)
    g = Big(); bare = kind == 5 or R.random() < .2; g.box((.38, .385, LEG - .14), (0, 0, -(LEG - .14) / 2), sk if bare else pa, "skin" if bare else "plastic", .02); g.box((.40, .388, .15), (.01, 0, -LEG + .075), R.choice(("#f2f0ea", "#2c2a30", "#d8483c", "#3f6fa8")), "plastic", .02); return b, a, g.make("walkleg", True)
def walkers(name, n=14, lanes=((-12.5, 5.5, 2.3, 5.5),), seed=1, size=(.84, 1.), kids=.2, speed=1.15, gap=.95, z=None):
    """n people (8 to 20) who walk up and down the lanes (x0, y0, x1, y1) of the place name. At the end of a lane they turn round, so nobody appears or vanishes. Everybody in a lane is equally fast, so nobody walks through anybody.  gap: metres from the middle of the lane to one side, z: height of the ground (number or function), without it the engine measures"""
    R = random.Random(seed * 101 + 7); m = len(lanes); W = []
    for i in range(n):
        x0, y0, x1, y1 = lanes[i % m]; L = math.hypot(x1 - x0, y1 - y0); per = 2 * L + 2 * PI * gap; j = i // m; c = len(range(i % m, n, m)); b, a, l = _one(R, i + seed); O = [thing_ob("walk", q) for q in (b, a, a, l, l)]; MOVING.setdefault(name, []).extend(O); k = R.uniform(*size) * (.74 if R.random() < kids else 1.)
        if per / c < 1.5: print(f"walkers {name}: {c} people on one lane are too many, they will touch")
        W.append(dict(o=O, a=(x0, y0), d=((x1 - x0) / L, (y1 - y0) / L), L=L, per=per, r=gap, s0=(j + R.uniform(-.22, .22)) / c * per, k=k, v=speed * (1, .86, 1.12, .94)[i % m], ph=R.uniform(0, 6.3), sw=R.uniform(.75, 1.2), late=R.uniform(.05, .45), A=R.uniform(.38, .46)))
    WALK.setdefault(name, []).extend(W); WALK[name, "z"] = z
def _far(w, t):
    """how much way at speed 1 until second t, and how fast now"""
    K = [(0, w)] if isinstance(w, str) else w; v = SPEED[K[0][1]]; d = v * t; r = .4
    for (_, a), (tj, b) in zip(K, K[1:]): x = t - tj; dv = SPEED[b] - SPEED[a]; d += dv * (0 if x < 0 else x * x / (2 * r) if x < r else x - r / 2); v += dv * clamp(x / r)
    return d, v, next(m for tj, m in reversed(K) if tj <= t or tj == K[0][0]), K
def _track(w, q):
    """the closed way of one walker: there, a half circle, back, a half circle -> x, y, direction"""
    L, r = w["L"], w["r"]; q %= w["per"]; h = PI * r
    if q < L: u, v, a = q, -r, 0.
    elif q < L + h: b = (q - L) / r; u, v, a = L + r * math.sin(b), -r * math.cos(b), b
    elif q < 2 * L + h: u, v, a = 2 * L + h - q, r, PI
    else: b = (q - 2 * L - h) / r; u, v, a = -r * math.sin(b), r * math.cos(b), PI + b
    (x, y), (c, d) = w["a"], w["d"]; return x + u * c - v * d, y + u * d + v * c, math.atan2(d, c) + a
def _walk(s, tr, CAST, GR):
    k = s["set"]; W = WALK.get(k)
    if not W: return
    z_ = WALK[k, "z"]; gz = z_ if callable(z_) else (lambda x, y: z_) if z_ is not None else GR.get(k) or (lambda x, y: 0.); md = s.get("walk", "calm"); no = md in (None, "none"); [setattr(o, "hide_render", no) for w in W for o in w["o"]]; st = s.get("stare")
    if no: return
    if isinstance(st, str): st = tuple(CAST[st].headP)[:2] if st in CAST else None
    for w in W:
        far, now, mode, K = _far(md, tr); T = tr + s["ph"]; q = w["s0"] + w["v"] * (far + s["ph"]); x, y, a = _track(w, q); kk = w["k"]; A = w["A"] * (1.3 if max(SPEED[m] for _, m in K) > 1.2 else 1.); S = 2 * LEG * math.sin(A) * kk; ph = q / (2 * S) + w["ph"]; go = ss(now / .5); b, al, ar, l0, l1 = w["o"]
        if go < 1 and st: d = (math.atan2(st[1] - y, st[0] - x) - a + PI) % (2 * PI) - PI; t0 = next((tj for tj, m in reversed(K) if m == "stop" and tj <= tr), 0.); a += d * (ss((tr - t0 - w["late"]) / .35) if t0 > 0 else 1.) * (1 - go)
        th = []
        for i in (0, 1):
            u = (ph + .5 * i) % 1; th.append((math.asin(clamp((.5 - 2 * u) * S / kk / LEG, -1, 1)), 0.) if u < .5 else (mix(-A, A, ss((u - .5) * 2)), .055 * math.sin((u - .5) * 2 * PI)))
        z = LEG * (math.cos(th[0][0] if ph % 1 < .5 else th[1][0]) - 1) * go; br = .012 * math.sin(T * 1.9 + w["ph"]) * (1 - go); M = TR((x, y, gz(x, y) + (z + br) * kk)) @ RZ(a) @ Matrix.Scale(kk, 4); hot = clamp((now - 1.9) / .8); b.matrix_world = M @ TR((0, 0, LEG)) @ RZ(.07 * th[0][0] / A * go) @ RY(.03 * go + .16 * hot + .02 * math.sin(T * 1.1 + w["ph"])) @ TR((0, 0, -LEG)); C = b.matrix_world
        for i, (o, sy) in enumerate(((al, 1), (ar, -1))): c = -th[i][0] * w["sw"] * go; c = mix(c, .35 * math.sin(T * 11 + w["ph"] + i * 2), hot); o.matrix_world = C @ TR((0, sy * .585, 1.45)) @ RX(sy * (.05 + 2.65 * hot)) @ RY(-c)
        for i, (o, sy) in enumerate(((l0, 1), (l1, -1))): o.matrix_world = M @ TR((0, sy * .197, LEG + th[i][1] * go)) @ RY(-th[i][0] * go)
_move = kit.move
def move(s, tr, T, ni, CAST, kv):
    """called for every picture through places.move. What is hidden and what is shown is said new each time, because the workers draw the pictures in any order"""
    G = sys._getframe(2).f_globals; _walk(s, tr, CAST, G.get("GROUNDS") or {}); D = {e["who"]: e for e in s.get("fx") or () if e["k"] == "dissolve"}
    for n in s["act"]:
        if n in SKIN:
            h = n in D and gone(D[n], tr)
            for o in CAST[n].objs: o.type != "LIGHT" and setattr(o, "hide_render", h)
    _move(s, tr, T, ni, CAST, kv)
kit.move = move

_aim = stage.Stars.aim
def aim(s, n, c, shot, cam, face, sp, sun, mid=None):
    """the side from which a person is lit is chosen once for a scene. stage.py takes the place of the head in the first picture that is drawn, and every worker starts at another one: whoever swims or falls far got other light. Here it is always the middle of the scene"""
    if (n, shot) not in s.side:
        q = sys._getframe(1); s_ = q.f_locals["s"]; G = q.f_globals; keep = c.headP; c.headP = G["headp"](*G["frames"](s_, n)[(s_["f1"] - s_["f0"]) // 2]); _aim(s, n, c, shot, cam, face, sp, sun, mid); c.headP = keep
    _aim(s, n, c, shot, cam, face, sp, sun, mid)
stage.Stars.aim = aim

# ------------------------------------------------------------------ a person made of small blocks
SKIN = {}   # who breaks in this film -> their blocks: part, place in it, colour
def gone(e, tr): t = tr - e.get("t", 0); return t >= 0 if not e.get("back") else t < e.get("dur", 1.3) + .5
def srgb(a): a = np.asarray(a, float); return np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4)
def blocks(c, cell=.25 * U):
    """the surface of a person as cubes. Clothes keep their painted colours, eyes and mouth stay dark"""
    A = CL.paint(c.K); O = []
    for n, q in CL.PARTS.items():
        nx, ny, nz = (round(v * U / cell) for v in q["size"]); h = [v * U / 2 for v in q["size"]]; sd = n[-1]; arm, leg = n.startswith("Arm"), n.startswith("Leg")
        for i in range(nx):
            for j in range(ny):
                for l in range(nz):
                    out = [(ax, sg) for ax, v, m in ((0, i, nx), (1, j, ny), (2, l, nz)) for sg, e in ((1, m - 1), (-1, 0)) if v == e]
                    if not out: continue
                    p = [-h[0] + (i + .5) * cell, -h[1] + (j + .5) * cell, -h[2] + (l + .5) * cell]; out.sort(key=lambda q: ((0, 1), (0, -1), (1, 1), (1, -1), (2, 1), (2, -1)).index(q)); u, v = CL.uv_of(n, *out[0], p, h); X, Y = int(u * CL.TW), int((1 - v) * CL.TH); col = srgb(A[max(0, Y - 9):Y + 9, max(0, X - 9):X + 9].reshape(-1, 3).mean(0)); z = p[2] + q["at"][2] * U
                    if arm: up = z > 3.013 * U; O.append(("arm1" + sd if up else "arm2" + sd, (p[0], p[1], z - (3.494 if up else 3.013) * U), col, cell))
                    elif leg: up = z > 1. * U; O.append(("leg1" + sd if up else "leg2" + sd, (p[0], p[1], z - (2.001 if up else 1.) * U), col, cell))
                    else: O.append(("chest", (p[0], p[1], z - 2 * U), col, cell))
    m = HX / 3; sk = np.array(lin(c.K["skin"])); G = [-2.5 * m, -1.5 * m, -.5 * m, .5 * m, 1.5 * m, 2.5 * m]; f = lambda x, y, z: math.hypot(x, y) < CL.radius(z) + m * .30
    for x in G:
        for y in G:
            for z in G:
                if not f(x, y, z) or all(f(x + a, y + b, z + d) for a, b, d in ((m, 0, 0), (-m, 0, 0), (0, m, 0), (0, -m, 0), (0, 0, m), (0, 0, -m))) and abs(z) < 2 * m: continue
                dark = x > 1.9 * m and (abs(abs(y) - 1.5 * m) < .1 * m and abs(z - .5 * m) < .1 * m or abs(y) < m and abs(z + 1.5 * m) < .1 * m); O.append(("head", (x, y, z), np.array((.012, .008, .012) if z > 0 else (.10, .02, .02)) if dark else sk, m))
    for o, part in ((c.ob["head"], "head"), (c.back, "chest")):   # hair, hat, backpack, cape: every small space that holds a piece of the surface
        if not isinstance(o, bpy.types.Object): continue
        me = o.data; m = HX / 3 if part == "head" else cell; P = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", P); P = P.reshape(-1, 3); C = np.empty(len(P) * 4); me.color_attributes["Col"].data.foreach_get("color", C); C = C.reshape(-1, 4)[:, :3]
        if part == "chest":   # large flat faces have points only at their corners: more points are laid on them
            me.calc_loop_triangles(); T = np.empty(len(me.loop_triangles) * 3, int); me.loop_triangles.foreach_get("vertices", T); T = T.reshape(-1, 3); uv = [(a / 14, b / 14) for a in range(15) for b in range(15 - a)]; P, C = [np.concatenate([X[T[:, 0]] * (1 - a - b) + X[T[:, 1]] * a + X[T[:, 2]] * b for a, b in uv]) for X in (P, C)]
        q = np.round(P / m - .5).astype(int); key, inv = np.unique(q, axis=0, return_inverse=True); inv = inv.ravel(); [O.append((part, tuple((key[i] + .5) * m), C[inv == i].mean(0), m * 1.04)) for i in range(len(key))]
    parts = sorted({q[0] for q in O}); return parts, np.array([parts.index(q[0]) for q in O]), np.array([q[1] for q in O]), np.array([q[2] for q in O]), np.array([q[3] for q in O])
class Loose(fxmore.More.__mro__[1]):
    """an own object for the blocks of one person: the lights of this person shine on it"""
    def __init__(s, n):
        super().__init__(); s.o.name = "bk_loose_" + n; s.o.data.materials[0] = CL.gloss("gloss"); q = bpy.data.collections.get("only_" + n); q and q.objects.link(s.o); q = bpy.data.collections.get("no_people")
        if q: q.objects.link(s.o); q.collection_objects[-1].light_linking.link_state = "EXCLUDE"
        s.data = None
    def one(s, e, tr, i): return e
class Most(fxmore.More):
    def __init__(s):
        super().__init__(); G = sys._getframe(1).f_globals
        for n in dict.fromkeys(e["who"] for q in G["SH"] for e in q.get("fx") or () if e["k"] == "dissolve"): SKIN[n] = Loose(n); s.objs.append(SKIN[n].o); [o.driver_remove(d.data_path) for o in G["CAST"][n].objs if o.type == "MESH" and o.animation_data for d in list(o.animation_data.drivers) if d.data_path in ("hide_render", "hide_viewport")]   # the head of the rig file has a switch of its own that would show it again
    def draw(s, L, tr):
        [q.o.data.clear_geometry() for q in SKIN.values()]   # nothing may be left from the picture before
        q = sys._getframe(1); s._call(L, tr, q.f_globals, q.f_locals["s"], q.f_locals.get("pos"))
    def _call(s_, L, tr, G, s, pos):
        exec(_RUN, G, dict(me=s_, L=L, tr=tr, s=s, pos=pos))   # More.draw reads the scene from who calls it
    def wet(s, e, tr, k, pos, K, i):
        """as in fxmore, but foam lies around a body that floats, not around its feet"""
        feet = []; C = s.G["CAST"]; S = s.S; rz = lambda x, y: float(fxmore.rise(e, np.array([x]), np.array([y]), tr)[0][0])
        for n in S["act"]:
            c = C[n]; aq = (c.p or {}).get("aq", 0.) if k == "water" else 0.
            if aq > .5:
                M = c.ob["chest"].matrix_world; feet += [(*(M @ Vector((0, 0, z)))[:2], .30 * c.k) for z in (.15, .75)] if abs((M.to_3x3() @ Vector((0, 0, 1))).z) < .7 * c.k else [(*c.neckW[:2], .34 * c.k)]; K.append((i, dict(k="wake", who=n, e=e, seed=sum(map(ord, n)))))
            elif c.p and any(more_acts.name(q) in more_acts.SWIM for q in S["act"][n]) and n not in S["ride"]: K.append((i, dict(k="bubbles", who=n, e=e, seed=sum(map(ord, n)))))
            else:
                r = s.root(n, tr)
                if r[2] - .05 < rz(r[0], r[1]) < c.headP.z: feet.append((r[0], r[1], .30 * c.k))
        s.sheet[k].draw(e, tr, feet); K.append((i, dict(e, k="spray", of=k))); "flow" in e and K.append((i, dict(k="flow", e=e, t=e.get("t", 0))))
        if pos is not None and k == "water" and pos.z < rz(pos.x, pos.y) - .02: places.fog(lin(e.get("deep", "#1c6f9e")), .2, 4.2, .95)
    def _wake(s, e, t, tr, i):
        """drops from hands and feet, and white flecks that stay behind on the water"""
        n = 90; U_ = fxmore.rnd(e, 1, n); F = s.G["frames"](s.S, e["who"]); w = e["e"]; life = .38 + .30 * U_[:, 0]; c = tr / life + U_[:, 1]; q = c % 1; b = tr - q * life; k = s.G["CAST"][e["who"]].k; P = np.zeros((n, 3)); on = np.zeros(n)
        for j in range(n):
            m, p = F[int(clamp(b[j] * 30, 0, len(F) - 1))]; h = j % 5 < 2; v = m @ Vector((p["hands"] if h else p["feet"])[j % 2]); P[j] = v; on[j] = p.get("aq", 0.) > .5
        z = fxmore.rise(w, P[:, 0], P[:, 1], tr)[0]; on = on * (np.abs(P[:, 2] - z) < .30 * k); a = U_[:, 2] * 6.28; g = q * life; v = .25 + .8 * U_[:, 3]; P = np.stack([P[:, 0] + np.cos(a) * v * g, P[:, 1] + np.sin(a) * v * g, z + (.7 + 1.7 * U_[:, 4]) * g - 4.9 * g * g], 1); S = (.022 + .05 * U_[:, 5]) * on * np.sin(np.pi * np.clip(q, .02, 1)) ** .5
        n2 = 46; V = fxmore.rnd(e, 2, n2); L = 1.5; c = tr / L + V[:, 0]; q2 = c % 1; b = tr - q2 * L; Q = np.zeros((n2, 2)); on2 = np.zeros(n2)
        for j in range(n2): m, p = F[int(clamp(b[j] * 30, 0, len(F) - 1))]; v = m @ Vector((0, 0, .5)); Q[j] = v.xy; on2[j] = p.get("aq", 0.) > .5
        fl = np.array(w.get("flow", (0, 0)), float); a = V[:, 1] * 6.28; Q = Q + fl * (tr - np.maximum(b, 0))[:, None] + np.stack([np.cos(a), np.sin(a)], 1) * ((.16 + .55 * q2) * (.4 + V[:, 2]))[:, None]; z = fxmore.rise(w, Q[:, 0], Q[:, 1], tr)[0]; S2 = (.05 + .09 * V[:, 3]) * on2 * np.sin(np.pi * q2)
        return np.concatenate([P, np.column_stack([Q, z + .012])]), fx.rot(np.concatenate([U_[:, 2:5] * 6 + g[:, None] * 5, np.column_stack([a * 0, a * 0, a])])), np.concatenate([np.repeat(S[:, None], 3, 1), np.stack([S2 * 1.5, S2, np.minimum(S2, .016)], 1)]), np.repeat([lin("#f4fdff")], n + n2, 0), np.full(n + n2, .28)
    def _bubbles(s, e, t, tr, i):
        n = 26; U_ = fxmore.rnd(e, 3, n); F = s.G["frames"](s.S, e["who"]); L = 1.2 + .6 * U_[:, 0]; q = (tr / L + U_[:, 1]) % 1; b = tr - q * L; P = np.array([tuple(F[int(clamp(x * 30, 0, len(F) - 1))][0] @ Vector((.35, 0, 2.1))) for x in b]); a = U_[:, 2] * 6.28; P = P + np.stack([.10 * np.cos(a) + .06 * np.sin(q * 9 + a), .10 * np.sin(a), 1.5 * q * L * .8], 1); z = fxmore.rise(e["e"], P[:, 0], P[:, 1], tr)[0]; S = (.025 + .05 * U_[:, 3]) * np.clip(q * 6, 0, 1) * (P[:, 2] < z - .04); return P, fx.rot(U_[:, 2:5] * 6), np.repeat(S[:, None], 3, 1), np.repeat([lin("#d8f6ff")], n, 0), np.full(n, .35)
    def _flow(s, e, t, tr, i):
        """foam, leaves and small wood on the water: they show which way it goes"""
        w = e["e"]; n = w.get("bits", 150); U_ = fxmore.rnd(e, 4, n); W, D = (min(q, 22) for q in w.get("area", (34, 26))); ax, ay = w.get("at", (0, 6))[:2]; ay = min(ay, 5.); vx, vy = w["flow"]; v = math.hypot(vx, vy); sp = .88 + .24 * U_[:, 2]; x = (U_[:, 0] * W + vx * tr * sp) % W; y = (U_[:, 1] * D + vy * tr * sp) % D; ed = np.clip(np.minimum(np.minimum(x, W - x), np.minimum(y, D - y)) / .6, 0, 1); x, y = x - W / 2 + ax, y - D / 2 + ay; z = fxmore.rise(w, x, y, tr)[0]; an = math.atan2(vy, vx) + .25 * np.sin(tr * 1.3 + U_[:, 3] * 6); solid = U_[:, 4] < .16; S = (.05 + .08 * U_[:, 5]) * ed; C = np.where(solid[:, None], np.array([lin("#8a5a34"), lin("#6aa03c"), lin("#d8783a")])[(U_[:, 6] * 3).astype(int)], np.array([lin("#eefcff")]))
        return np.stack([x, y, z + .012], 1), fx.rot(np.stack([an * 0, an * 0, an], 1)), np.stack([S * np.where(solid, 1.6, 1.5 + .7 * min(v, 2.5)), S * .8, np.where(solid, .05, .014) * (ed > 0)], 1), C, np.where(solid, .03, .25)
    def _dissolve(s, e, t, tr, i):
        n = e["who"]; Q = SKIN[n]; c = s.G["CAST"][n]; back = e.get("back"); dur = e.get("dur", 1.3)
        if not gone(e, tr): return None
        if Q.data is None: Q.data = blocks(c)
        parts, ix, P, C, cell = Q.data; M = np.array([np.array(c.HD if k == "head" else c.ob[k].matrix_world) for k in parts])[ix]; R = M[:, :3, :3]; k = np.linalg.norm(R[:, :, 0], axis=1); X = np.einsum("nij,nj->ni", R, P) + M[:, :3, 3]; N = len(P); V = np.random.default_rng(23 + e.get("seed", 0)).random((N, 8)); mode = e.get("mode", "fall"); z0 = s.G["GROUNDS"].get(s.S["set"]); r0 = s.root(n, tr); g0 = (z0(r0[0], r0[1]) if z0 else 0.) if c.root.translation.z > -5 else 0.
        T = t if not back else dur + .5 - t; h = X[:, 2]; h = (h - h.min()) / max(1e-6, np.ptp(h)); o = dict(up=h, down=1 - h, mix=V[:, 0])[e.get("order", dict(fall="down", rise="down", burst="mix")[mode])]; wait = (.10 if mode != "burst" else .06) + (o * .72 + V[:, 0] * .28) * dur * (.62 if mode != "burst" else .10); g = np.maximum(0, T - wait); mid = X.mean(0); a = V[:, 1] * 6.28; wx, wy = e.get("wind", (0, 0)); sz = cell * k * .955; crack = .012 * ss(T / .10) * (X - mid)
        if mode == "rise": q = np.clip(g / (.75 + .5 * V[:, 2]), 0, 1); D = np.stack([np.cos(a) * .30 * q + (.35 * np.sin(q * 5 + a) + wx) * q, np.sin(a) * .30 * q + wy * q, 1.7 * q ** 1.5 * (.6 + .8 * V[:, 3])], 1); sz = sz * (1 - q) ** .8; spin = (V[:, 4:7] - .5) * 5 * q[:, None]; Y = X + crack + D
        else:
            pw = e.get("power", 1.); d = X - mid; d[:, 2] *= .5; d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6); v = (d * (1.6 + 2.2 * V[:, 2:3]) + np.array([0, 0, 2.6])) * pw if mode == "burst" else np.stack([np.cos(a), np.sin(a), a * 0], 1) * (.95 * V[:, 2:3] ** .8) + np.stack([wx * V[:, 3], wy * V[:, 3], .5 * V[:, 4]], 1); lo = g0 + sz * .5; x_ = (X - mid)[:, :2] * .55 + v[:, :2] * .75; X = X.copy(); v[:, :2] -= (X - mid)[:, :2] * (.6 if mode != "burst" else 0); lo = lo + (.42 * k * V[:, 7] * np.exp(-(x_ ** 2).sum(1) / (.42 * k) ** 2) if mode != "burst" else 0); Tf = (v[:, 2] + np.sqrt(np.maximum(0, v[:, 2] ** 2 + 19.6 * np.maximum(X[:, 2] - lo, .001)))) / 9.8; q = np.minimum(g, Tf); b = np.clip(g - Tf, 0, .30); u = b / .30; Y = X + crack * (g <= 0)[:, None] + np.stack([v[:, 0] * (q + b * .45), v[:, 1] * (q + b * .45), v[:, 2] * q - 4.9 * q * q + .13 * V[:, 5] * np.sin(np.pi * u)], 1); Y[:, 2] = np.maximum(Y[:, 2], lo); spin = (V[:, 4:7] - .5) * 9 * (q + b * .5)[:, None]; full = (V[:, 4:7] - .5) * 9 * (Tf + .15)[:, None]; e_ = (u * u * (3 - 2 * u))[:, None]; flat = np.round(full / (np.pi / 2)) * np.pi / 2; flat[:, 2] = full[:, 2]; spin = spin * (1 - e_) + flat * e_
            sz = sz * (1 - np.clip((T - e.get("stay", 9.)) / .5, 0, 1))
        base = R / k[:, None, None]; w = (g > 0).astype(float)[:, None, None]; RR = np.einsum("nij,njk->nik", fx.rot(spin), base) if mode == "rise" else np.where((g > 0)[:, None, None], np.einsum("nij,njk->nik", fx.rot(spin), _level(base, np.clip(g / .25, 0, 1))), base); Q.draw([(Y, RR, np.repeat(sz[:, None], 3, 1), C, np.zeros(N) + 1.)], 0); return None
def _level(B, u):
    """blocks of a leaning body come upright while they fall, so that they lie flat in the end"""
    f = np.arctan2(B[:, 1, 0], B[:, 0, 0]); Z = fx.rot(np.stack([f * 0, f * 0, f], 1)); A = B * (1 - u)[:, None, None] + Z * u[:, None, None]; x = A[:, :, 0] / np.maximum(np.linalg.norm(A[:, :, 0], axis=1, keepdims=True), 1e-6); y = A[:, :, 1] - x * (x * A[:, :, 1]).sum(1, keepdims=True); y /= np.maximum(np.linalg.norm(y, axis=1, keepdims=True), 1e-6); return np.stack([x, y, np.cross(x, y)], 2)
_RUN = compile("type(me).__mro__[1].draw(me, L, tr)", "more", "exec")
fx.Fx = Most
