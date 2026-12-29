"""Two effects of this film that came out of the review (2026-12-24). They live here and not in world.py, because a change there draws all 40 scenes again.
  spray   at, size, t, dur, n, lean=(x, y), col (drops), sheet (tongues of water)     water thrown up by a foot: round drops with a tail and thin tongues, no closed bowl
  chunks  at, t, dur, n, size                                                          thick golden pieces like those of the breaking 100 fly at the camera
A scene is only drawn again when its own line changes: after a change in here count the field v=... in that line up by one."""
import math
import numpy as np
from mathutils import Vector, Matrix
import stick_fx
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

for f in (f_spray, f_chunks): setattr(stick_fx.Fx, f.__name__, f)
