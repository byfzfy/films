"""Two effects of this film that came out of the review (2026-12-24). They live here and not in world.py, because a change there draws all 40 scenes again.
  spray   at, size, t, dur, n, lean=(x, y), col (drops), sheet (tongues of water)     water thrown up by a foot: round drops with a tail and thin tongues, no closed bowl
  chunks  at, t, dur, n, size                                                          thick golden pieces like those of the breaking 100 fly at the camera
  fallen  thing                                                                        the small golden man of Day 1 on the road inside the golden piece, under its lamp
shadowres=.7 in a scene of shots.py: coarser shadow maps for this scene only (1 = full). Seven scenes needed more shadow memory than Blender has, then shadows can be missing.
Day(n=60, ...): a number for "day" that world.py does not have yet; its letters are made here.
A scene is only drawn again when its own line changes: after a change in here count the field v=... in that line up by one."""
import math, sys
import numpy as np
from mathutils import Vector, Matrix
import bpy, stick_fx, stick_places as PL
lin, clamp, PI = stick_fx.lin, stick_fx.clamp, math.pi

def f_spray(s, e, t, tr, R, at, K, cam, *_):
    D = e.get("dur", .62); u = t / D
    if u >= 1: return
    lx, ly = e.get("lean", (0, 0)); A = Vector(at); n = 26; rise = math.sin(PI * min(1, u * 1.15 + .10)) * (1 - u) ** .4
    for j in range(n):   # tongues: each one stands alone, wide at the road and pointed at the top
        a = 2 * PI * (j + R.uniform(-.4, .4)) / n; h = K * (.10 + .36 * R.random() ** 1.6) * rise; r0 = K * (.10 + .42 * (1 - (1 - u) ** 2)) * R.uniform(.8, 1.15); d = Vector((math.cos(a), math.sin(a) * .8, 0)); o = Vector((-math.sin(a), math.cos(a), 0)) * K * .050 * (1 - .5 * u)
        b = A + d * r0 + Vector((0, 0, .012)); m = b + d * h * .30 + Vector((lx * h * .5, ly * h * .5, h * .55)); p = b + d * h * .72 + Vector((lx * h, ly * h, h))
        s.put("soft", [tuple(b - o), tuple(b + o), tuple(m + o * .55), tuple(p), tuple(m - o * .55)], [(0, 1, 2, 3, 4)], e.get("sheet", "#7f9fd8"), [.34 * (1 - u), .34 * (1 - u), .26 * (1 - u), 0., .26 * (1 - u)])
    c0, c1 = np.array(lin(e.get("col", "#ffd27a"))[:3]), np.array(lin("#fff4d8")[:3])
    for q in range(e.get("n", 60)):
        a, v, w, big, k = R.uniform(0, 2 * PI), R.uniform(.35, 2.5) * K, R.uniform(1.1, 4.3) * K ** .7, R.random() ** 2.4, R.uniform(0, .7)
        r = (.007 + .021 * big) * K ** .6 * (1 - .45 * u); V = Vector((math.cos(a) * v + lx * 2.4, math.sin(a) * v * .8 + ly * 2.4, w)); p = A + Vector((math.cos(a), math.sin(a) * .8, 0)) * K * R.uniform(.05, .22) + V * t + Vector((0, 0, .03 - 4.9 * t * t))
        if p.z < at[2] or (p - cam).length < .55: continue
        d = (V - Vector((0, 0, 9.8 * t))).normalized(); o = d.cross(cam - p)
        if o.length < 1e-5: continue
        o.normalize(); s.put("soft", [tuple(p + (d * math.cos(g) + o * math.sin(g)) * r) for g in np.linspace(-1.9, 1.9, 9)] + [tuple(p - d * r * 3.4)], [tuple(range(10))], tuple(c0 * (1 - k) + c1 * k), .96 * (1 - u ** 3))

def f_chunks(s, e, t, tr, R, at, K, cam, *_):
    D = e.get("dur", .56); A = Vector(at); L = cam - A
    if t > D * 1.7: return
    sd = L.cross(Vector((0, 0, 1))).normalized(); up = sd.cross(L).normalized(); front, side = np.array(lin("#ffc23c")[:3]), np.array(lin("#e08518")[:3])
    for q in range(e.get("n", 60)):
        sp, a, b, r, m = R.uniform(.55, 1.45), R.normal(0, .66), R.normal(0, .70), R.uniform(.055, .15) * K, int(R.integers(4, 7)); ax, w0, w1 = Vector(R.normal(size=3)), R.uniform(0, 6), R.uniform(2, 6); an = np.sort((np.arange(m) + R.uniform(-.28, .28, m)) * 2 * PI / m); ra = R.uniform(.70, 1.20, m); u = t / D * sp
        w = 1 - (1 - min(1, u)) ** 1.5
        if L.length * (1 - w) < .27: continue   # nearer than this one piece would cover the whole picture
        p =np.array(A + L * w + (sd * a + up * (b + .30)) * L.length * .42 * u * (1 - .45 * u)); M = np.array(Matrix.Rotation(w0 + t * w1, 3, ax)).T
        Q = np.array([(math.cos(g) * k, y, math.sin(g) * k) for y in (-.30, .30) for g, k in zip(an, ra)]) * r @ M + p; mid = Q.mean(0)
        for i, f in enumerate([tuple(range(m)), tuple(range(m, 2 * m))] + [(j, (j + 1) % m, m + (j + 1) % m, m + j) for j in range(m)]):
            P = Q[list(f)]; nn = np.cross(P[1] - P[0], P[2] - P[1]); nn = nn / (np.linalg.norm(nn) + 1e-9); nn = nn if nn @ (P.mean(0) - mid) > 0 else -nn
            s.put("solid", P, [tuple(range(len(f)))], tuple((front if i < 2 else side) * (.80 + .30 * clamp(nn @ np.array((-.35, -.45, .82)) * .5 + .5))))

def f_fallen(s, e, t, tr, R, at, K, cam, *_):
    M = sys.modules["world"].THINGS[e["thing"]].matrix_world @ Matrix.Translation((0, 0, .20)) @ Matrix.Rotation(-.62, 4, "X")
    def limb(a, b, r, y, col):
        a, b = Vector(a), Vector(b); g = math.atan2(b.y - a.y, b.x - a.x); P = [a + Vector((math.cos(g + PI / 2 + PI * i / 8), math.sin(g + PI / 2 + PI * i / 8))) * r for i in range(9)] + [b + Vector((math.cos(g - PI / 2 + PI * i / 8), math.sin(g - PI / 2 + PI * i / 8))) * r for i in range(9)]
        s.put("soft", [tuple(M @ Vector((p.x, y, p.y))) for p in P], [tuple(range(18))], col, 1.)
    BODY = [((.03, -.078), (.105, -.038), .019), ((.03, -.078), (-.012, -.050), .013), ((-.012, -.050), (-.050, -.108), .013), ((.03, -.080), (-.022, -.092), .013), ((.105, -.040), (.160, -.052), .011), ((.160, -.052), (.198, -.030), .011), ((.140, -.012), (.1401, -.012), .033)]
    for a, b, r in BODY: limb(a, b, r + .008, -.050, "#0d0a16")
    for a, b, r in BODY: limb(a, b, r, -.054, "#ffc23c")

class Day(dict):
    """a day number whose letters are made when they are needed for the first time"""
    def __getitem__(s, k):
        v = dict.__getitem__(s, k)
        if k == "n":
            W = sys.modules["world"]; G = W.G_
            if v not in G["day"]:
                a0 = G["day"][80]; ink = a0[1].data.materials[0]; m = W.letters(f"DAY {v}", 1., .05, .030); m.transform(Matrix.Translation((.012, .09, -.02))); G["day"][v] = (W.own(W.letters(f"DAY {v}", 1., .07), G["goldday"]), W.own(m, ink))
        return v

# ---- improvement pass 2026-12-24: water that looks like water, energy that stays with him, light that runs over the wet road
#   water  at, size, t, dur, n, lean=(x, y), slow, gold=0..1     a see-through crown with a soft foot and a torn edge, long thin drops, mist. slow = the slow motion of the scene, then the water hangs in the air with him
#   flame  who, a, size, slow, v, n                              broad soft light that streams off his whole body, and embers he leaves behind
#   shock  at, size, t, dur, col, slope                          a soft wave of light over the ground (no wall, no hard line)
#   flow   who, to, t, dur, n                                    one person turns into golden light that flies to the other one
def slowed(tr, S):
    o = tr
    for a, b, k in S or (): o -= clamp(tr - a, 0, b - a) * (1 - k)
    return o
def f_water(s, e, t, tr, R, at, K, cam, right, upv, vd, _):
    S = e.get("slow"); t = slowed(tr, S) - slowed(e.get("t", 0), S); D = e.get("dur", .62); u = t / D
    if u >= 1 or t < 0: return
    lx, ly = e.get("lean", (0, 0)); A = Vector(at); g = e.get("gold", .5); blue, gold, white = (np.array(lin(c)[:3]) for c in ("#4f86dc", "#ff9d24", "#e6f0ff")); body, edge = blue * (1 - g * .6) + gold * g * .6, (blue * .3 + white * .5) * (1 - g) + gold * g
    n, m = 84, 7; ph = R.uniform(0, 6.28, 6); am = R.uniform(.5, 1., 6); an = np.arange(n) * 2 * PI / n
    J = .62 + .38 * sum(am[i] * np.sin(an * (3 + 2 * i) + ph[i]) for i in range(6)) / 2.8 + .12 * np.sin(an * 14 + ph[0]) ** 2; J = np.clip(J, .15, 1.05)
    h0 = K * .74 * math.sin(PI * min(1, u * .95 + .10)) * (1 - u) ** .35; r0 = K * (.10 + .50 * (1 - (1 - u) ** 2.2)); P, C, AL = [], [], []
    for i in range(m):
        z = i / (m - 1); r = r0 * (1 + .55 * z ** 1.6); hh = h0 * z * J
        P += [(A.x + math.cos(a) * r + lx * hh[j], A.y + math.sin(a) * r * .85 + ly * hh[j], A.z + .012 + hh[j]) for j, a in enumerate(an)]; k = z ** 1.5; C += [tuple(body * (1 - k) + edge * k)] * n; AL += list(e.get("sheet", 1.) * np.clip((.03 + .30 * math.sin(PI * min(1, z * 1.02)) ** .8) * (1 - u) ** 1.1 * (.55 + .45 * J), 0, .7) * (0 if i in (0, m - 1) else 1))
    near = np.clip((np.linalg.norm(np.array(P) - np.array(cam), axis=1) - e.get("near", 1.15)) / 1.0, 0, 1); V, G, Q = s.B["soft"]; q0 = sum(len(q) for q in V); V.append(np.array(P)); G += [tuple(q0 + v for v in (i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j)) for i in range(m - 1) for j in range(n)]; Q.append(np.concatenate([np.array(C), (np.array(AL) * near)[:, None]], 1))
    for q in range(e.get("n", 90)):   # drops: long while they are fast, round when they hang
        a, v, w, big, k = R.uniform(0, 2 * PI), R.uniform(.4, 2.7) * K, R.uniform(1.0, 4.6) * K ** .7, R.random() ** 2.6, R.random(); r = (.0032 + .0095 * big) * K ** .5 * e.get("fine", 1.) * (1 - .4 * u); vv = Vector((math.cos(a) * v + lx * 2.4, math.sin(a) * v * .85 + ly * 2.4, w - 9.8 * t)); p = A + Vector((math.cos(a) * (K * .16 + v * t), math.sin(a) * (K * .14 + v * .85 * t), .03 + w * t - 4.9 * t * t)) + Vector((lx, ly, 0)) * 2.4 * t
        if p.z < at[2] or (p - cam).length < 1.1: continue
        d = vv.normalized(); L_ = r * (2.2 + 1.5 * vv.length); o = d.cross(cam - p)
        if o.length < 1e-5: continue
        o.normalize(); c = body * (1 - k) + white * k; s.put("glow" if k > .86 and g > .3 else "soft", [tuple(p + d * r), tuple(p + (d * .5 + o * .87) * r), tuple(p + o * r * .8 - d * r * .6), tuple(p - d * L_), tuple(p - o * r * .8 - d * r * .6), tuple(p + (d * .5 - o * .87) * r)], [(0, 1, 2, 3, 4, 5)], tuple(c if k <= .86 else gold), .88 * (1 - u ** 3))
    for q in range(5):   # mist
        a = R.uniform(0, 6.28); c = A + Vector((math.cos(a) * K * .5 * u, math.sin(a) * K * .4 * u, K * (.10 + .32 * u * R.uniform(.5, 1.2)))); r = K * (.18 + .42 * u); soft_disc(s, c, r, right, upv, body * .8 + white * .1, .10 * (1 - u) * min(1, u * 8))
def soft_disc(s, c, r, X, Y, col, a, n=20):
    s.put("soft", [tuple(c)] + [tuple(c + (X * math.cos(2 * PI * j / n) + Y * math.sin(2 * PI * j / n)) * r * g) for g in (.35, .7, 1.) for j in range(n)], [(0, 1 + j, 1 + (j + 1) % n) for j in range(n)] + [(1 + i * n + j, 1 + (i + 1) * n + j, 1 + (i + 1) * n + (j + 1) % n, 1 + i * n + (j + 1) % n) for i in (0, 1) for j in range(n)], tuple(col) if not isinstance(col, str) else col, [a] + [a * .72] * n + [a * .22] * n + [0.] * n)
def f_flame(s, e, t, tr, R, at, K, cam, right, upv, vd, CAST):
    c = CAST[e["who"]]; S = e.get("slow"); v = e.get("v", 4.96); al = e.get("a", .5) * min(1, t / .10 + .25); fw = (c.root.to_3x3() @ Vector((1, 0, 0))).normalized() + Vector((0, 0, e.get("slope", 0.))); T0 = slowed(tr, S); N = 15; st = .021
    def back(d):   # his bones d seconds of movement ago; before the first picture he simply came from behind
        g = T0 - d; lo = 0.; x = max(lo, g); q = x
        for _ in range(40 if S else 1): q += x - slowed(q, S)   # second of the picture that belongs to this second of movement
        rt, p, m = c.at(max(0, q) * 30); return c.bones(rt, p, m)["J"], fw * (v * min(0, g))
    B = [back(st * j) for j in range(N)]
    pts = [(lambda J: J[2] @ (J[4] - Vector((.10, 0, -.10))), .20, .9), (lambda J: J[2] @ (J[4] - Vector((.10, 0, .18))), .22, 1.), (lambda J: J[2] @ J[1][0][1], .10, .8), (lambda J: J[2] @ J[1][1][1], .10, .8), (lambda J: J[2] @ J[0][0][1], .13, .9), (lambda J: J[2] @ J[0][1][1], .13, .9), (lambda J: J[2] @ J[0][0][2], .10, 1.), (lambda J: J[2] @ J[0][1][2], .10, 1.)]
    hot, mid = np.array(lin("#ffd873")[:3]), np.array(lin("#ff9a1f")[:3])
    for i, (get, w0, k0) in enumerate(pts):
        L = [Vector(get(J)) + o for J, o in B]; P, C, AL = [], [], []
        for j, p in enumerate(L):
            q = j / (N - 1); d = L[max(j - 1, 0)] - L[min(j + 1, N - 1)]; o = d.cross(cam - p); o = o.normalized() if o.length > 1e-5 else upv
            p = p + Vector((0, 0, .16 * q * q * K)) + o * (.055 * math.sin(tr * 17 + i * 2.1 - j * .75) * q); w = w0 * K * (.55 + .75 * math.sin(PI * min(1, q * 1.1 + .12))) * (1 - q ** 3)
            f = al * k0 * (1 - q) ** 1.15 * min(1, max(0, j - .5) / 2.5) * clamp(((p - cam).length - .7) / .8)
            for g, h in ((-1, 0), (-.5, .42), (0, 1), (.5, .42), (1, 0)): P.append(tuple(p + o * w * g)); C.append(hot * (1 - q) * h + mid * (1 - (1 - q) * h)); AL.append(f * h)
        V, G, Q = s.B["soft"]; q0 = sum(len(q) for q in V); V.append(np.array(P)); G += [tuple(q0 + z for z in (5 * j + a, 5 * j + a + 1, 5 * j + a + 6, 5 * j + a + 5)) for j in range(N - 1) for a in range(4)]; Q.append(np.concatenate([np.array(C), np.array(AL)[:, None]], 1))
    for q in range(e.get("n", 60)):   # embers: born at his body, stay behind in the air and rise
        life, born = R.uniform(.25, .75), R.random(); a = (born * life + T0) % life; J, o = back(a) if q % 4 == 0 else (B[min(N - 1, int(a / st))][0], fw * (v * min(0, T0 - a) if a > st * N else 0) + B[min(N - 1, int(a / st))][1]); far = max(0, a - st * (N - 1)); p = Vector(J[2] @ (J[4] + Vector((R.uniform(-.15, .10), R.uniform(-.30, .30), R.uniform(-.85, .30))))) + (o if q % 4 == 0 else B[min(N - 1, int(a / st))][1] - fw * v * far) + Vector((0, 0, .55 * a * a + .2 * a)); u = a / life; r = R.uniform(.007, .020) * (1 - u) * min(1, a * 14) * clamp(((p - cam).length - .7) / .8)
        s.put("glow", [tuple(p + right * r), tuple(p + upv * r * 1.6), tuple(p - right * r), tuple(p - upv * r * 1.6)], [(0, 1, 2, 3)], "#ffb52a" if q % 3 else "#ffe08a")
def f_shock(s, e, t, tr, R, at, K, cam, right, upv, vd, _):
    D = e.get("dur", .8); u = t / D
    if u >= 1: return
    n = 72; r = K * (.3 + 3.6 * (1 - (1 - u) ** 2.6)); A = Vector(at); sl = e.get("slope", 0.); hot, col = np.array(lin("#fff0c0")[:3]), np.array(lin(e.get("col", "#ffb52a"))[:3]); P, C, AL = [], [], []
    for q, a, h in ((0, .30 * (1 - u) ** 2, 0), (.45, .16 * (1 - u), 0), (.80, .34, .2), (.94, .80, 1.), (1.0, .30, .5), (1.10, 0., 0)):
        for j in range(n): g = 2 * PI * j / n; w = 1 + .025 * math.sin(7 * g + 3) + .02 * math.sin(13 * g + tr * 9); x, y = math.cos(g) * r * q * w, math.sin(g) * r * q * w; p = Vector((A.x + x, A.y + y, A.z + .022 + sl * x)); P.append(tuple(p)); C.append(col * (1 - h) + hot * h); AL.append(a * (1 - u) ** 1.2 * clamp(((p - cam).length - .5) / 1.))
    V, G, Q = s.B["soft"]; q0 = sum(len(q) for q in V); V.append(np.array(P)); G += [tuple(q0 + z for z in (i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j)) for i in range(5) for j in range(n)]; Q.append(np.concatenate([np.array(C), np.array(AL)[:, None]], 1))
def f_flow(s, e, t, tr, R, at, K, cam, right, upv, vd, CAST):
    a, b = CAST[e["who"]], CAST[e["to"]]; D = e.get("dur", .8); Ja = a.bones(a.root, a.p, a.m)["J"]; Jb = b.bones(b.root, b.p, b.m)["J"]; hip, neck = Vector(Ja[2] @ Vector(a.p["hip"])), a.headP; goal = Vector(Jb[2] @ (Jb[4] - Vector((0, 0, .20)))); hands = [Vector(h) for h in a.hw]
    for q in range(e.get("n", 150)):
        t0 = R.uniform(0, .55) * D; T_ = R.uniform(.45, .9) * D; u = (t - t0) / T_; k = R.random(); base = hip.lerp(neck, R.random()) if k < .6 else neck if k < .8 else hands[q % 2].lerp(neck, R.random() * .6); base = base + Vector(R.normal(0, .085, 3)); bend = Vector((R.uniform(-.2, .3), R.uniform(-.35, .25), R.uniform(.15, .65))); r = R.uniform(.007, .019) * K
        if not 0 <= u < 1: continue
        f = lambda x: base.lerp(goal, x * x) + bend * math.sin(PI * x) * .6; p = f(u); w = min(1, u * 9) * (1 - u ** 5); s.streak("glow", f(max(0, u - .05)), p, r * w, "#ffc23a" if q % 3 else "#ffe9a8", cam)

for f in (f_spray, f_chunks, f_fallen, f_water, f_flame, f_shock, f_flow): setattr(stick_fx.Fx, f.__name__, f)

_live = PL.live
def live(s, *a, **k):
    bpy.context.scene.eevee.shadow_resolution_scale = s.get("shadowres", 1.)
    W = sys.modules["world"]
    if not hasattr(W, "_gold"): W._gold = W.move; W.move = _move
    return _live(s, *a, **k)
FACE = {}
def facelight(c, n, k):
    if n not in FACE:
        d = bpy.data.lights.new("face_" + n, "AREA"); d.shape = "DISK"; d.size = .55; d.color = (1., .86, .58); d.use_shadow = False; d.specular_factor = .35; o = FACE[n] = bpy.data.objects.new("face_" + n, d); bpy.context.scene.collection.objects.link(o); C = bpy.data.collections.new("face_" + n); C.objects.link(c.ob["head"]); o.light_linking.receiver_collection = C; o.rotation_mode = "QUATERNION"
    o = FACE[n]; fw = (c.root.to_3x3() @ Vector((1, 0, 0))).normalized(); h = Vector(c.headP); o.location = h + (c.cc * .75 + fw * .45 + Vector((0, 0, .30))) * c.k; o.rotation_quaternion = (h - o.location).to_track_quat("-Z", "Y"); o.data.energy = 5. * k * c.k ** 2
def _move(s, tr, T, CAST, kv):
    sys.modules["world"]._gold(s, tr, T, CAST, kv)
    for n, K in (s.get("facelight") or {}).items(): facelight(CAST[n], n, sys.modules["world"].kv_(K, tr))   # a soft warm lamp that walks in front of his face, on our side; only he gets it
    for n, o in FACE.items():
        if n not in (s.get("facelight") or {}): o.data.energy = 0
    if s.get("aura"):   # the engine makes a glowing outline white; here it burns from ink to deep gold
        for n, K in s["aura"].items():
            g = sys.modules["world"].kv_(K, tr); o = CAST[n]
            if g > .001: e = o.ink.node_tree.nodes["E"]; u = min(1., g * 1.15); i, h = lin("#0d0a16"), lin("#ffab00"); e.inputs[0].default_value = (*(x * (1 - u) + y * u for x, y in zip(i[:3], h[:3])), 1); e.inputs[1].default_value = 1 + .12 * g
            for L in sys.modules["world"].G_["shoes"].get(n, {}).values():   # the glowing line of the bare foot must not look out under the sole
                for q in L:
                    if not q.hide_render: q.matrix_world = q.matrix_world @ Matrix.Translation((.004, 0, -.022)) @ Matrix.Diagonal((1.07, 1.10, 1.06, 1))
PL.live = live
