"""The classic block body for Roblox Style films: box torso 2 x 2 x 1, box arms and legs 1 x 2 x 1, a small round head, no neck, no fingers.
The body is the free Blocky rig of the Roblox Starter Rigs (Softy & Paribes). It stays OUTSIDE the project (RIG below): use in videos is allowed, passing the file on is not.
From that file come only the skeleton and the seven plain shapes. Faces, clothes and hair are drawn by this file: no Roblox face picture, no catalogue item, no logo.

  shots.py:  BODY = "classic" (the default of new films) or BODY = "toon" (people.py)
  ClassicBlock(name, look, seed)     same use as people.Block

If the rig file is missing, boxes made by this file take its place and FALLBACK says so in every output.
JOINTS + PARTS describe the body for both. U is one unit (one stud) in metres. Axes: x forward, y to their left, z up. The pose is the one of motion.py; body_pose() turns it into the numbers of this body, set() solves arms and legs and writes the result onto the bones of the rig (its own IK stays off)."""
import math, os, random
import bpy
import numpy as np
from mathutils import Matrix, Quaternion, Vector
from toonrig import clamp, ik, lin, mix, ss
import people as B
from people import TR, RX, RY, RZ, FEEL, VIS, limbm, shade
PI = math.pi; U = .47
RIG = "D:/studio/assets/starter-rigs/Starter_Blocky_Rig.blend"; HAVE = os.path.exists(RIG); FALLBACK = None if HAVE else f"FALLBACK BODY: {RIG} is missing, our own boxes stand in for the Starter Rig"
FALLBACK and print("!" * 90 + "\n" + FALLBACK + "\n" + "!" * 90, flush=True)
SCALE = .835       # these people are longer than the toon ones: this brings SIZE 1 back to the same height
Z0 = .008          # the soles of the rig are this much under its zero
ARM = (.481, .799) # shoulder to elbow, elbow to wrist, in units; the hand is .2 more
LEG = (1.001, .799); LEGMIN = .74 * U    # nearest the ankle may come to the hip: a knee bent by 133 degrees
HEADC = 2.508 * U  # hips to the middle of the head
HX = HY = .598 * U; HZ = .601 * U; HT = .20 * U    # half size of the round head, how round its top and bottom edge is
# ------------------------------------------------------------------ the table (rest pose, feet on z 0)
SIDES = (("L", 1), ("R", -1))
JOINTS = {"Lowertorso": (0, 0, 2.454 * U), "Hips": (0, 0, 2.454 * U), "Uppertorso": (0, 0, 3.015 * U), "Head": (0, 0, 4.01 * U),
    **{f"Upperarm.{s}": (0, y * 1.5 * U, 3.494 * U) for s, y in SIDES}, **{f"Lowerarm.{s}": (0, y * 1.5 * U, 3.013 * U) for s, y in SIDES}, **{f"Hand.{s}": (0, y * 1.5 * U, 2.214 * U) for s, y in SIDES},
    **{f"Upperleg.{s}": (0, y * .493 * U, 2.001 * U) for s, y in SIDES}, **{f"Lowerleg.{s}": (0, y * .493 * U, 1. * U) for s, y in SIDES}, **{f"Foot.{s}": (0, y * .493 * U, .201 * U) for s, y in SIDES}}
# part: name in the rig, size (x, y, z) and middle in units; bones from top to bottom with the height where the next one takes over and how long the soft bend is (bones: only for our own boxes)
PARTS = {"Torso": dict(rig="Torso", size=(1, 2, 2), at=(0, 0, 3), bones=[("Uppertorso", 2.55, .45), ("Lowertorso", None, 0)]),
    **{f"Arm.{s}": dict(rig=f"{w} Arm", size=(1, 1, 2), at=(0, 1.5 * y, 3), bones=[(f"Upperarm.{s}", 3.013, .30), (f"Lowerarm.{s}", 2.214, .08), (f"Hand.{s}", None, 0)]) for (s, y), w in zip(SIDES, ("Left", "Right"))},
    **{f"Leg.{s}": dict(rig=f"{w} Leg", size=(1, 1, 2), at=(0, .5 * y, 1), bones=[(f"Upperleg.{s}", 1., .36), (f"Lowerleg.{s}", .201, .08), (f"Foot.{s}", None, 0)]) for (s, y), w in zip(SIDES, ("Left", "Right"))}}
BEVEL = .05
# where every side of every box sits in the painted picture (pixels): right, front, left, back in one strip, then top and bottom
PX = 144; TW, TH = 1440, 864
def _strip(x, y, d, w, h, cx, cy, two):
    q = {}; X = x
    for k, a in (("right", d), ("front", w), ("left", d), ("back", w)): q[k] = (X, y, round(a * PX), round(h * PX)); X += round(a * PX)
    q["top"] = (cx, cy, round(w * PX), round(d * PX)); q["bottom"] = (cx + two[0], cy + two[1], round(w * PX), round(d * PX)); return q
ATLAS = {"Torso": _strip(0, 0, 1, 2, 2, 864, 0, (0, 144)), "Arm.L": _strip(0, 288, 1, 1, 2, 1152, 288, (0, 144)), "Arm.R": _strip(576, 288, 1, 1, 2, 1296, 288, (0, 144)), "Leg.L": _strip(0, 576, 1, 1, 2, 1152, 576, (0, 144)), "Leg.R": _strip(576, 576, 1, 1, 2, 1296, 576, (0, 144))}
SIDE = {(0, 1): "front", (0, -1): "back", (1, 1): "left", (1, -1): "right", (2, 1): "top", (2, -1): "bottom"}
def uv_of(part, ax, sg, c, h):
    """point c on the box (half size h) -> place in the picture. Seen from outside, right is right"""
    x, y, w, t = ATLAS[part][SIDE[ax, sg]]; a, b = {0: (sg * c[1] / h[1], c[2] / h[2]), 1: (-sg * c[0] / h[0], c[2] / h[2]), 2: (c[1] / h[1], -sg * c[0] / h[0])}[ax]
    return (x + 1 + (a + 1) / 2 * (w - 2)) / TW, 1 - (y + 1 + (1 - b) / 2 * (t - 2)) / TH
def cbox(h, r, cuts, n=3):
    """rounded box with exact normals, extra rings at the heights cuts and a picture coordinate per corner of every face"""
    key, P, N, F, K = {}, [], [], [], []; T = [math.tan(PI / 4 * i / n) for i in range(1, n + 1)]
    def line(k): a = h[k] - r; q = [a + r * t for t in T]; return sorted({round(v, 6) for v in ([-x for x in q] + [-a, a] + q + ([c for c in cuts if abs(c) < a - 1e-4] if k == 2 else []))})
    for ax in range(3):
        u, v = (ax + 1) % 3, (ax + 2) % 3; A, E = line(u), line(v)
        for sg in (1, -1):
            G = []
            for a in A:
                row = []
                for b in E:
                    c = [0, 0, 0]; c[ax], c[u], c[v] = sg * h[ax], a, b; i = [max(-(h[k] - r), min(h[k] - r, c[k])) for k in range(3)]; d = Vector([c[k] - i[k] for k in range(3)]).normalized(); p = tuple(round(i[k] + d[k] * r, 6) for k in range(3))
                    if p not in key: key[p] = len(P); P.append(Vector(p)); N.append(d)
                    row.append((key[p], tuple(c)))
                G.append(row)
            for i in range(len(A) - 1):
                for j in range(len(E) - 1):
                    f = [G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1]]; f = f if sg > 0 else f[::-1]; g = [q for k, q in enumerate(f) if q[0] != f[k - 1][0]]
                    if len({q[0] for q in g}) > 2: F.append([q[0] for q in g]); K.append([(ax, sg, q[1]) for q in g])
    return P, N, F, K
def own_part(name):
    """our own box -> points (metres, rest pose, feet at z 0), normals, faces, picture coordinates per face corner"""
    q = PARTS[name]; h = [v * U / 2 for v in q["size"]]; z0 = q["at"][2]; cuts = [0.]
    for _, z, w in q["bones"]: cuts += [(z + w * k / 6 - z0) * U for k in range(-6, 7)] if z else []
    P, N, F, K = cbox(h, BEVEL * U, cuts); m = Vector([v * U for v in q["at"]]); return [p + m for p in P], N, F, [[uv_of(name, ax, sg, c, h) for ax, sg, c in f] for f in K]
def weights(name, z):
    """which bone moves a point at height z (metres), and how much"""
    o, left = [], 1.
    for b, zc, w in PARTS[name]["bones"]:
        if zc is None: o.append((b, left)); break
        k = ss((z / U - zc + w) / (2 * w)); o.append((b, left * k)); left *= 1 - k
    return [(b, k) for b, k in o if k > 1e-4]

# ------------------------------------------------------------------ painting
rgb = lambda h: np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]) if isinstance(h, str) else np.array(h, float)
class Panel:
    """one side of a box to paint on: x from the left edge, z from the lower edge, in units. mirror: the same drawing on the other body half"""
    def __init__(s, A, rect): x, y, w, h = rect; s.a = A[y:y + h, x:x + w]; s.w, s.h = w / PX, h / PX; s.X, s.Z = np.meshgrid((np.arange(w) + .5) / PX, s.h - (np.arange(h) + .5) / PX)
    def put(s, d, c, a=1., soft=1.):
        """d: distance outside the shape (units)"""
        m = np.clip(.5 - d * PX / soft, 0, 1)[..., None] * a; s.a[:] = s.a * (1 - m) + rgb(c) * m; return s
    def fill(s, c): s.a[:] = rgb(c); return s
    def box(s, x0, z0, x1, z1, c, r=0., a=1., soft=1.): cx, cz = (x0 + x1) / 2, (z0 + z1) / 2; dx, dz = abs(s.X - cx) - abs(x1 - x0) / 2 + r, abs(s.Z - cz) - abs(z1 - z0) / 2 + r; return s.put(np.hypot(np.maximum(dx, 0), np.maximum(dz, 0)) + np.minimum(np.maximum(dx, dz), 0) - r, c, a, soft)
    def ell(s, cx, cz, rx, rz, c, a=1., soft=1.): return s.put((np.hypot((s.X - cx) / rx, (s.Z - cz) / rz) - 1) * min(rx, rz), c, a, soft)
    def line(s, pts, w, c, a=1., soft=1.):
        d = 9.
        for (x0, z0), (x1, z1) in zip(pts, pts[1:]): vx, vz = x1 - x0, z1 - z0; t = np.clip(((s.X - x0) * vx + (s.Z - z0) * vz) / max(vx * vx + vz * vz, 1e-9), 0, 1); d = np.minimum(d, np.hypot(s.X - x0 - t * vx, s.Z - z0 - t * vz))
        return s.put(d - w / 2, c, a, soft)
    def poly(s, pts, c, a=1.):
        """convex shape, corners either way round"""
        k = np.sign(sum(x0 * z1 - x1 * z0 for (x0, z0), (x1, z1) in zip(pts, pts[1:] + pts[:1]))); d = -9.
        for (x0, z0), (x1, z1) in zip(pts, pts[1:] + pts[:1]): L = math.hypot(x1 - x0, z1 - z0); d = np.maximum(d, -k * ((x1 - x0) * (s.Z - z0) - (z1 - z0) * (s.X - x0)) / L)
        return s.put(d, c, a)
    def fade(s, z0, z1, k0, k1): s.a[:] = np.clip(s.a * (k0 + (k1 - k0) * np.clip((s.Z - z0) / (z1 - z0), 0, 1))[..., None], 0, 1); return s
def _folds(p, z, w=.05, up=1):
    """soft creases of cloth, drawn as light and shadow"""
    for i, (a, b, d) in enumerate(((.0, .55, .10), (.45, 1., -.08), (.12, .72, .02))): zz = z + (i - 1) * .10; L = [(p.w * a, zz), (p.w * (a + b) / 2, zz + d * up * .6), (p.w * b, zz + d * up)]; p.line(L, w, "#000000", .10, 9); p.line([(x, q - .045) for x, q in L], w * .7, "#ffffff", .09, 7)
def paint(K):
    """shirt, trousers and shoes of one person, like a shirt and a pants picture"""
    A = np.ones((TH, TW, 3)); wear = set(K["wear"]); P = {n: {k: Panel(A, r) for k, r in q.items()} for n, q in ATLAS.items()}; T = P["Torso"]; sk, top, tr, pa, sh, so = (K[k] for k in ("skin", "top", "trim", "pants", "shoe", "sole")); dk, lt = shade(top, .74), shade(top, 1.18); RING = ("right", "front", "left", "back"); long = "short sleeves" not in wear and "number" not in wear; short = bool({"shorts", "skirt"} & wear)
    if sum(rgb(tr)) / 3 < .2 and sum(rgb(top)) / 3 < .3: tr = "#e8e6f0"
    ring = lambda q, f: [f(q[k]) for k in RING]; f, b = T["front"], T["back"]; ALL = [q for n in P for q in P[n].values()]
    # ---- shirt
    for q in T.values(): q.fill(top)
    ring(T, lambda q: _folds(q, .55)); ring(T, lambda q: q.box(0, 0, q.w, .075, dk, a=.75))
    f.line([(.02, 1.62), (.30, 1.30)], .05, "#000000", .10, 9); f.line([(1.98, 1.62), (1.70, 1.30)], .05, "#000000", .10, 9)
    def collar(c, skin=True):
        skin and (f.ell(1, 2.02, .37, .25, sk), f.ell(1, 2.05, .30, .12, "#000000", .16, 14)); skin and T["top"].ell(1, .5, .42, .42, sk)
        X = [(1 + .41 * math.cos(a), 2.02 + .29 * math.sin(a)) for a in np.linspace(PI, 2 * PI, 15)]; f.line(X, .085, c); f.line([(x, z - .055) for x, z in X], .018, "#000000", .22, 3); b.box(.58, 1.93, 1.42, 2, c)
    if "stripes" in wear: [ring(T, lambda q, z=z: q.box(0, z, q.w, z + .17, tr)) for z in (.24, .62, 1.0, 1.38)]
    if "stripe" in wear: ring(T, lambda q: (q.box(0, .92, q.w, 1.26, tr), q.box(0, .86, q.w, .89, tr), q.box(0, 1.29, q.w, 1.32, tr)))
    if "hoodie" in wear:
        ring(T, lambda q: (q.box(0, 0, q.w, .17, dk), [q.line([(x, .02), (x, .15)], .012, "#000000", .16) for x in np.arange(.04, q.w, .07)])); f.poly([(.42, .22), (1.58, .22), (1.44, .74), (.56, .74)], dk); f.poly([(.45, .25), (1.55, .25), (1.42, .71), (.58, .71)], shade(top, .92)); f.line([(.44, .30), (.57, .71)], .02, "#000000", .3); f.line([(1.56, .30), (1.43, .71)], .02, "#000000", .3)
        collar(dk); f.poly([(.50, 2.), (.72, 2.), (1.0, 1.60), (.86, 1.54)], dk); f.poly([(1.5, 2.), (1.28, 2.), (1.0, 1.60), (1.14, 1.54)], dk); [(f.line([(x, 1.66), (x + d, 1.18)], .035, tr), f.box(x + d - .025, 1.09, x + d + .025, 1.19, shade(tr, .8), .01)) for x, d in ((.86, -.03), (1.14, .03))]; b.ell(1, 1.98, .62, .52, dk); b.ell(1, 2.02, .50, .40, shade(top, .86)); b.line([(1, 1.55), (1, 2)], .02, "#000000", .2)
    elif not {"suit", "coat", "jacket"} & wear: collar(tr if {"stripe", "stripes", "number", "cuffs"} & wear else dk)
    if "pocket" in wear: f.box(1.22, 1.02, 1.62, 1.40, dk, .03); f.box(1.24, 1.04, 1.60, 1.38, lt, .03); f.line([(1.22, 1.31), (1.62, 1.31)], .02, dk)
    if "emblem" in wear:
        k = K.get("emblem", "star")
        if k == "star": S = [(1 + (.36 if i % 2 == 0 else .15) * math.sin(i * PI / 5), 1.03 + (.36 if i % 2 == 0 else .15) * math.cos(i * PI / 5)) for i in range(10)]; [f.poly([S[i - 1], S[i], S[(i + 1) % 10], (1, 1.03)], tr) for i in range(0, 10, 2)]
        elif k == "bolt": f.poly([(1.12, 1.42), (.72, .98), (1.02, .98)], tr); f.poly([(.86, .62), (1.28, 1.08), (.96, 1.08)], tr)
        elif k == "heart": [f.ell(1 + d * .14, 1.12, .165, .165, tr) for d in (-1, 1)]; f.poly([(.70, 1.06), (1.30, 1.06), (1., .72)], tr)
        else: f.poly([(1, 1.36), (1.32, 1.02), (1, .68), (.68, 1.02)], tr)
    if "number" in wear: [q.line([(.72, 1.42), (1.28, 1.42), (.94, .62)], .15, dk) and q.line([(.72, 1.42), (1.28, 1.42), (.94, .62)], .11, tr) for q in (f, b)]; [T[k].box(.36, 0, .64, 2, tr) for k in ("left", "right")]
    if "suspenders" in wear: [(q.box(x, 0, x + .15, 2, tr), q.box(x - .015, .30, x + .165, .42, "#d8b04a", .02)) for q in (f, b) for x in (.36, 1.49)]
    J = K.get("jacket", "#7a3b2e")
    if "jacket" in wear or "vest" in wear:
        J = J if "jacket" in wear else tr; [T[k].fill(J) for k in ("left", "right", "back", "top")]; collar(dk); _folds(b, .6); [f.poly(q, J) for q in ([(0, 0), (.62, 0), (.50, 2), (0, 2)], [(2, 0), (1.38, 0), (1.50, 2), (2, 2)])]; [f.line(q, .03, "#000000", .35) for q in ([(.62, 0), (.50, 2)], [(1.38, 0), (1.50, 2)])]
        [f.poly(q, shade(J, 1.28)) for q in ([(.36, 2), (.56, 2), (.60, 1.30), (.30, 1.62)], [(1.64, 2), (1.44, 2), (1.40, 1.30), (1.70, 1.62)])]; [(f.box(x, .34, x + .34, .56, shade(J, .82), .03), f.line([(x, .54), (x + .34, .54)], .025, shade(J, 1.3))) for x in (.10, 1.56)]; ring(T, lambda q: q.box(0, 0, q.w, .11, shade(J, .72)) if q is not f else (q.box(0, 0, .62, .11, shade(J, .72)), q.box(1.38, 0, 2, .11, shade(J, .72)))); T["top"].ell(1, .5, .42, .42, sk)
    if "suit" in wear or "coat" in wear:
        C = top if "suit" in wear else K.get("coat", "#f4f6fa"); ring(T, lambda q: q.fill(C)); T["top"].fill(C); T["top"].ell(1, .5, .42, .42, sk); _folds(b, .6); f.poly([(.62, 2), (1.38, 2), (1, .72)], "#f7f5ef"); f.poly([(.80, 2.), (1.2, 2.), (1, 1.80)], sk); f.poly([(.93, 1.80), (1.07, 1.80), (1.09, 1.68), (.91, 1.68)], shade(K.get("tie", "#c8323c"), .8)); f.poly([(.94, 1.68), (1.06, 1.68), (1.10, .98), (1, .84), (.90, .98)], K.get("tie", "#c8323c"))
        l = shade(C, 1.30 if sum(rgb(C)) < 1.8 else .88); [f.poly(q, l) for q in ([(.42, 2), (.66, 2), (.99, .80), (.62, 1.32)], [(1.58, 2), (1.34, 2), (1.01, .80), (1.38, 1.32)])]; f.line([(1, .78), (1, 0)], .02, "#000000", .4); [f.ell(1.08, z, .035, .035, shade(C, .5)) for z in (.62, .36)]; f.box(1.40, 1.22, 1.72, 1.27, shade(C, .7)); "suit" in wear and f.poly([(1.45, 1.27), (1.67, 1.27), (1.62, 1.38), (1.52, 1.34)], "#f7f5ef"); [f.box(x, .30, x + .40, .36, shade(C, .72)) for x in (.18, 1.42)]
    if "overalls" in wear: ring(T, lambda q: q.box(0, 0, q.w, .82 if q is not f else 1.24, pa) if q is not f else (q.box(0, 0, 2, .82, pa), q.box(.40, .8, 1.60, 1.30, pa, .05))); [q.box(x, 1.2 if q is f else .8, x + .17, 2, pa) for q in (f, b) for x in (.42, 1.41)]; [f.ell(x, 1.23, .055, .055, "#e8c050") for x in (.505, 1.495)]; f.box(.68, .66, 1.32, 1.08, shade(pa, 1.18), .04); f.line([(.68, .98), (1.32, .98)], .02, shade(pa, .7))
    if "apron" in wear: a = K.get("apron", "#fff3dc"); f.box(.30, 0, 1.70, 1.46, a, .06); [f.line([(x, 1.42), (x + d, 2)], .10, a) for x, d in ((.42, .10), (1.58, -.10))]; f.box(.62, .30, 1.38, .72, shade(a, .88), .04); [q.box(0, .74, q.w, .84, a) for q in (T["left"], T["right"], b)]
    if "badge" in wear: f.ell(1.52, 1.40, .13, .15, "#d8a830"); f.ell(1.52, 1.40, .09, .11, "#ffd24a")
    if "scarf" in wear: c = K.get("scarf", "#e2483c"); ring(T, lambda q: q.box(0, 1.76, q.w, 2, c)); T["top"].fill(c); f.box(1.20, 1.10, 1.50, 1.86, shade(c, .9), .03); [f.box(1.20, z, 1.50, z + .07, "#ffffff", a=.8) for z in (1.20, 1.36)]
    if "backpack" in wear: c = shade(K.get("backpack", "#e07b39"), .72); [(f.box(x, .72, x + .20, 2, c, .02), f.box(x + .03, .72, x + .17, 2, shade(c, 1.2), .02, .5), f.box(x - .01, 1.12, x + .21, 1.22, "#2c2a30", .02)) for x in (.26, 1.54)]
    if "belt" in wear: ring(T, lambda q: q.box(0, 0, q.w, .19, K.get("belt", "#4a3020"))); f.box(.84, -.02, 1.16, .21, "#e8c050", .03); f.box(.91, .04, 1.09, .15, "#4a3020", .02)
    elif not {"hoodie", "coat", "jacket", "overalls"} & wear: ring(T, lambda q: q.box(0, 0, q.w, .10, pa))
    T["bottom"].fill(pa)
    # ---- sleeves and hands
    sl = J if "jacket" in wear else K.get("coat", "#f4f6fa") if "coat" in wear else top
    for n, side in (("Arm.L", 1), ("Arm.R", -1)):
        q = P[n]; [w.fill(sl) for w in q.values()]; ring(q, lambda w: _folds(w, 1.12, .04)); q["bottom"].fill(K.get("glove") or sk)
        if long: hc = K.get("glove") or sk; ring(q, lambda w: (w.box(0, 0, 1, .32, hc), w.box(0, .32, 1, .46, tr if "cuffs" in wear else shade(sl, .74)), w.line([(0, .465), (1, .465)], .018, "#000000", .25), w.box(0, .27, 1, .33, "#000000", a=.13, soft=6)))
        else: ring(q, lambda w: (w.box(0, 0, 1, 1.24, sk), w.box(0, 1.24, 1, 1.34, tr if {"number", "cuffs", "stripes"} & wear else shade(sl, .74)), w.box(0, 1.15, 1, 1.24, "#000000", a=.13, soft=8))); K.get("glove") and ring(q, lambda w: w.box(0, 0, 1, .36, K["glove"]))
        if "stripes" in wear and "jacket" not in wear: [ring(q, lambda w, z=z: w.box(0, z, 1, z + .17, tr)) for z in ((.62, 1.0, 1.38) if long else (1.52,))]
        if "stripe" in wear or "stripe sleeves" in wear: z = .92 if long else 1.44; ring(q, lambda w: w.box(0, z, 1, z + .22, tr))
        if "watch" in wear and side > 0: ring(q, lambda w: w.box(0, .37, 1, .50, "#22242c")); q["left"].box(.28, .30, .72, .57, "#22242c", .06); q["left"].box(.34, .35, .66, .52, "#7fe3ff", .04)
    # ---- trousers and shoes
    for n in ("Leg.L", "Leg.R"):
        q = P[n]; [w.fill(pa) for w in q.values()]; ring(q, lambda w: (_folds(w, 1.02, .04), w.box(0, .36, 1, .42, "#000000", a=.18, soft=5))); [q[k].line([(.5, .36), (.5, 2)], .018, "#000000", .14) for k in ("left", "right")]
        if "coat" in wear: c = K.get("coat", "#f4f6fa"); ring(q, lambda w: (w.box(0, 1.10, 1, 2, c), w.box(0, 1.10, 1, 1.15, shade(c, .7)))); q["front"].line([(1 if n[-1] == "R" else 0, 1.1), (1 if n[-1] == "R" else 0, 2)], .05, shade(c, .6))
        if short: ring(q, lambda w: (w.box(0, 0, 1, 1.12, sk), w.box(0, 1.02, 1, 1.12, "#000000", a=.14, soft=8), w.box(0, .36, 1, .66, "#f4f1ea"), w.box(0, .54, 1, .59, tr)))
        if "skirt" in wear: c = K.get("skirt", tr); ring(q, lambda w: (w.box(0, 1.12, 1, 2, c), [w.line([(x, 1.14), (x, 2.0)], .025, shade(c, .74)) for x in (.02, .26, .5, .74, .98)], w.box(0, 1.12, 1, 1.18, shade(c, 1.25))))
        hi = .46 if K.get("boots") else .36; lac = "#ffffff" if sum(lin(sh)) < 1.2 else shade(sh, .55)
        ring(q, lambda w: (w.box(0, 0, 1, hi, sh), w.line([(0, hi), (1, hi)], .03, shade(sh, .72)), w.box(0, -.1, 1, .115, so), w.line([(0, .12), (1, .12)], .014, "#000000", .25))); [q[k].box(.36 if k == "left" else .30, .17, .70 if k == "left" else .64, .22, so, .02) for k in ("left", "right")]
        fr = q["front"]; fr.box(.16, -.1, .84, .20, shade(so if sum(lin(so)) > .2 else sh, 1.06), .10); [fr.line([(.30, z), (.70, z)], .035, lac) for z in (.235, .30)]; q["bottom"].fill(shade(so, .8))
    # ---- the light that such pictures always carry: a little darker below, a soft shine on top
    ring(T, lambda q: q.fade(0, 2, .90, 1.05)); [ring(P[n], lambda q: q.fade(0, q.h, .92, 1.05)) for n in P if n != "Torso"]; return np.clip(A, 0, 1)

# ------------------------------------------------------------------ materials
def gloss(kind, img=None, col=None):
    """slightly shiny plastic. The colour comes from the painted picture or from the points of the mesh"""
    if kind in B._M: return B._M[kind]
    m = bpy.data.materials.new("bk_" + kind); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; b = n["Principled BSDF"]; b.inputs["Roughness"].default_value = .46; b.inputs["Specular IOR Level"].default_value = .26; b.inputs["Coat Weight"].default_value = .03; b.inputs["Coat Roughness"].default_value = .25
    if img: a = n.new("ShaderNodeTexImage"); a.image = img; a.extension = "EXTEND"; t = n.new("ShaderNodeUVMap"); t.uv_map = "paint"; l.new(t.outputs[0], a.inputs[0]); l.new(a.outputs[0], b.inputs["Base Color"])
    elif col: b.inputs["Base Color"].default_value = (*col, 1)
    else: a = n.new("ShaderNodeAttribute"); a.attribute_name = "Col"; l.new(a.outputs["Color"], b.inputs["Base Color"])
    B._M[kind] = m; return m
class Mesh(B.Mesh):
    """hair, hats and bags: same blocks as before, but smooth plastic instead of cloth and strands"""
    def add(s, geo, col, kind="cloth", m=None, warp=None):
        n = len(s.P); q = super().add(geo, col, kind if kind in ("metal", "glow", "face") else "gloss", m, warp); s.__dict__.setdefault("blocks", []).append((n, len(s.P))); return q
def hug(H):
    """a lock that would hang in the air beside the round face moves in as a whole"""
    P = [rounder(q) for q in H.P]
    for a, b in getattr(H, "blocks", []):
        c = sum((Vector(q) for q in P[a:b]), Vector()) / max(b - a, 1); r = c.xy.length; lim = radius(c.z * HZ / .27) * .31 / HY + .012
        if c.x > .02 and abs(c.z) < .24 and r > lim: d = Vector((c.x, c.y, 0)) * (lim / r - 1); P[a:b] = [q + d for q in P[a:b]]
    return P
_HR = ((0, .598), (.1, .598), (.3, .594), (.4, .572), (.5, .512), (.56, .40), (.601, .20))   # radius of the head at a height above or below its middle (measured on the rig)
def radius(z):
    a = min(abs(z) / U, .601)
    for (z0, r0), (z1, r1) in zip(_HR, _HR[1:]):
        if a <= z1: return mix(r0, r1, (a - z0) / (z1 - z0)) * U
    return .2 * U
def surf(y, z):
    """x of the front of the head"""
    R = radius(z); return math.sqrt(max(R * R - y * y, 1e-6))
def headgeo(n=40):
    """our own head for the fallback: the same simple round block"""
    P, N, F = [Vector((0, 0, HZ))], [Vector((0, 0, 1))], []; Z = [(z * U, r * U) for z, r in _HR[::-1]] + [(-z * U, r * U) for z, r in _HR]
    for i, (z, r) in enumerate(Z):
        (z0, r0), (z1, r1) = Z[max(i - 1, 0)], Z[min(i + 1, len(Z) - 1)]; q = Vector((z0 - z1, r1 - r0)); q = q.normalized() if q.length > 1e-6 else Vector((1, 0))
        for j in range(n): a = 2 * PI * j / n; P.append(Vector((r * math.cos(a), r * math.sin(a), z))); N.append(Vector((math.cos(a) * q.x, math.sin(a) * q.x, q.y)).normalized())
    P.append(Vector((0, 0, -HZ))); N.append(Vector((0, 0, -1))); k = len(Z); F = [(0, 1 + j, 1 + (j + 1) % n) for j in range(n)] + [(1 + i * n + j, 1 + (i + 1) * n + j, 1 + (i + 1) * n + (j + 1) % n, 1 + i * n + (j + 1) % n) for i in range(k - 1) for j in range(n)] + [(len(P) - 1, 1 + (k - 1) * n + (j + 1) % n, 1 + (k - 1) * n + j) for j in range(n)]; return P, N, F
def rounder(q):
    """hair was made for a square head: its corners move in, so it lies around the round one"""
    x, y = q.x / .27, q.y / .31; m = max(abs(x), abs(y)); k = m / max((abs(x) ** 3.2 + abs(y) ** 3.2) ** (1 / 3.2), 1e-6) if m > .3 else 1.; return Vector((q.x * k, q.y * k, q.z))
# ------------------------------------------------------------------ the Starter Rig
W0 = TR((0, 0, Z0 * U)) @ RZ(-PI / 2) @ Matrix.Scale(U, 4)   # the only place where the rig is turned: it looks along +Y in studs, we look along +x in metres. Its .L is our left
def append_rig(nm):
    """skeleton and shapes of the rig, without its pictures, handles and scripts"""
    names = ["Blocky Rig", "Head", *[q["rig"] for q in PARTS.values()]]; old = {t: set(getattr(bpy.data, t)) for t in ("objects", "images", "materials", "texts")}
    with bpy.data.libraries.load(RIG, link=False) as (a, b): b.objects = list(names)
    O = dict(zip(names, b.objects)); arm = O["Blocky Rig"]; keep = set(O.values()); [bpy.context.scene.collection.objects.link(o) for o in keep]
    for p in arm.pose.bones:
        p.custom_shape = None; p.matrix_basis = Matrix()
        for c in p.constraints:   # our solver sets the FK bones. What bends the torso and holds the head stays on
            if p.name.split(".")[0] in ("Upperarm", "Lowerarm", "Hand", "Upperleg", "Lowerleg", "Foot"): c.driver_remove("influence"); c.mute = True
    for k in "LR": arm.pose.bones[f"Arm Settings.{k}"]["IK/FK Switch"] = 0.; arm.pose.bones[f"Leg Settings.{k}"]["IK/FK Switch"] = 0.
    arm.pose.bones["Settings"]["Head Type"] = 1.; arm.show_in_front = False; [arm.animation_data.drivers.remove(d) for d in list(arm.animation_data.drivers) if "Transformation" in d.data_path or d.data_path.endswith(".hide")]   # leftovers of the file that point to nothing
    for o in keep: o.name = f"bk_{nm}_{o.name}"; o.type == "MESH" and o.data.materials.clear()
    [bpy.data.objects.remove(o) for o in set(bpy.data.objects) - old["objects"] - keep]; [getattr(bpy.data, t).remove(q) for t in ("materials", "images", "texts") for q in set(getattr(bpy.data, t)) - old[t] if q.users == 0]; return O
def dress(o, name, mat):
    """lays the painted picture on a shape of the rig: every face takes the side of the box it looks to"""
    me = o.data; q = PARTS[name]; h = [v / 2 for v in q["size"]]; M = RZ(-PI / 2) @ o.matrix_basis; R = M.to_3x3(); lay = me.uv_layers.new(name="paint"); me.uv_layers.active = lay; lay.active_render = True; P = [M @ v.co for v in me.vertices]; uv = np.zeros((len(me.loops), 2))
    for f in me.polygons:
        n = R @ f.normal; ax = max(range(3), key=lambda i: abs(n[i])); sg = 1 if n[ax] > 0 else -1
        for li in f.loop_indices: p = P[me.loops[li].vertex_index]; uv[li] = uv_of(name, ax, sg, [clamp(p[i] - q["at"][i], -h[i], h[i]) for i in range(3)], h)
    lay.data.foreach_set("uv", uv.ravel()); me.materials.append(mat)

# ------------------------------------------------------------------ faces: a set of finished drawings. A face changes at once, on its word.
# feeling: (eyes, brows (height, slope: + = worried, - = angry, how bent), mouth, extra)
FACES = dict(neutral=("dot", (0, 0, .3), "smile", ()), happy=("dot", (.35, 0, .8), "smile2", ()), grin=("dot", (.4, .05, .8), "grin", ()), laugh=("arc", (.8, .15, 1), "laugh", ()), proud=("arc", (.45, -.1, .6), "smile2", ()), smug=("half", (.1, -.25, .3), "smirk", ("one",)),
    sad=("dotlow", (.35, .85, .2), "frown", ()), cry=("squeeze", (.45, 1., .1), "wail", ("tear",)), worried=("dot", (.45, .8, .2), "wavy", ()), scared=("ring", (.75, .75, .3), "teeth", ("sweat",)), shocked=("ring", (1.15, .25, 1), "O", ()), panic=("ringsmall", (1.05, .8, .3), "scream", ("sweat",)),
    angry=("cut", (-.35, -.9, 0), "frown", ()), furious=("cut", (-.45, -1.15, 0), "gnash", ("vein",)), determined=("cut2", (-.25, -.65, .1), "line", ()), disgusted=("half", (-.05, -.35, .2), "yuck", ("one",)), confused=("odd", (.45, .15, .5), "side", ("one",)), bored=("half", (0, 0, 0), "line", ()), sleepy=("low", (.25, .3, .3), "small", ()), asleep=("shut", (.1, .2, .4), "small", ("z",)),
    embarrassed=("dot", (.45, .6, .3), "tight", ("blush", "sweat")), hopeful=("shine", (.7, .5, .6), "smile2", ()), relieved=("shut", (.55, .5, .6), "open", ()), evil=("cut2", (-.3, -1., .1), "fang", ()))
_FV = {k: tuple(v.get(q, 1. if q in ("wide", "mw") else 0.) for q in ("brow", "wide", "smile", "open", "round", "lid", "tear", "sweat", "blush")) for k, v in FEEL.items()}
def nearest(v):
    """the drawing that fits numbers best, for faces that come from a pose instead of a name"""
    q = tuple(v.get(k, 1. if k in ("wide", "mw") else 0.) for k in ("brow", "wide", "smile", "open", "round", "lid", "tear", "sweat", "blush")); W = (1, 1.6, .8, 1, .8, 1.2, 1, .5, .6); return min(_FV, key=lambda k: sum(w * (a - b) ** 2 for w, a, b in zip(W, q, _FV[k])))
class Draw:
    """flat shapes on the front of the head. y to their left, z up, measured from the middle of the head"""
    def __init__(s): s.V, s.F, s.C, s.n = [], [], [], 0
    def strip(s, A, E, c, d=None):
        """filled between two lines of points; it follows the round head"""
        s.n += 1; d = d or .0016 + .0007 * s.n; b, n = len(s.V), len(A); R = 5
        for q in range(R + 1): s.V.extend((surf(mix(i[0], j[0], q / R), mix(i[1], j[1], q / R)) + d, mix(i[0], j[0], q / R), mix(i[1], j[1], q / R)) for i, j in zip(A, E))
        s.C.extend([c] * ((R + 1) * n)); s.F.extend((b + q * n + j, b + q * n + j + 1, b + q * n + n + j + 1, b + q * n + n + j) for q in range(R) for j in range(n - 1))
    def oval(s, y, z, ry, rz, c, e=2., top=None, bot=None, n=22):
        """an oval; e more than 2 = squarer; top, bot: functions u (-1..1) -> z that cut it off"""
        U_ = [-math.cos(PI * j / n) for j in range(n + 1)]; h = [rz * (1 - abs(u) ** e) ** (1 / e) for u in U_]; hi = [min(z + q, top(u)) if top else z + q for u, q in zip(U_, h)]; lo = [max(z - q, bot(u)) if bot else z - q for u, q in zip(U_, h)]; hi = [max(a, b) for a, b in zip(hi, lo)]; s.strip([(y + ry * u, a) for u, a in zip(U_, hi)], [(y + ry * u, a) for u, a in zip(U_, lo)], c)
    def line(s, f, y0, y1, w, c, n=18):
        """a line z = f(u), u from -1 to 1, with round ends"""
        q = [(-math.cos(PI * j / n)) for j in range(n + 1)]; m, k = (y0 + y1) / 2, (y1 - y0) / 2; P = [(m + k * u, f(u)) for u in q]; A, E = [], []
        for i, (y, z) in enumerate(P): a, b = P[max(i - 1, 0)], P[min(i + 1, n)]; dy, dz = b[0] - a[0], b[1] - a[1]; L = math.hypot(dy, dz) or 1; t = w / 2 * min(1, (1 - abs(q[i]) ** 14 * .9)); A.append((y - dz / L * t, z + dy / L * t)); E.append((y + dz / L * t, z - dy / L * t))
        s.strip(A, E, c); [s.oval(*p, w * .47, w * .47, c, n=8) for p in (P[0], P[-1])]
INK, WHITE, RED, TONGUE = (.0065, .005, .008), (.92, .92, .90, .22), (.055, .006, .012), (.56, .085, .10)
def draw_face(name, vis, blink, lx, lz, t, K, sk):
    """-> points, faces, colours of one finished drawing"""
    eyes, (bz, bs, bc), mouth, ex = FACES[name]; D = Draw(); ink = INK; dark = sum(sk) / 3 < .11; es = K.get("eye", 1.); lx, lz = round(lx * 4) / 4 * .020, round(lz * 4) / 4 * .012
    if "blush" in ex or K.get("cheeks"): [D.oval(sg * .172, -.060, .040, .024, tuple(mix(a, b, .5) for a, b in zip(sk, (.9, .10, .10)))) for sg in (-1, 1)]
    for sg in (-1, 1):
        y0, z0 = sg * .098, .030; w, h = .030 * es, .055 * es; kind = "shut" if blink and eyes not in ("arc", "shut", "squeeze") else eyes
        if kind == "odd": kind = "dot" if sg > 0 else "low"
        halo = lambda a=.011, **k: dark and D.oval(y0 + lx, z0 + lz, w + a, h + a, tuple(min(1., q * 2.1 + .05) for q in sk), 2.3, **k)   # black eyes stay readable on dark skin
        shine = lambda y, z, r=.0085: D.oval(y - .009, z + h * .42, r, r * 1.25, (1., 1., 1., .5), n=10)
        if kind == "dot": halo(); D.oval(y0 + lx, z0 + lz, w, h, ink, 2.3); shine(y0 + lx, z0 + lz)
        elif kind == "dotlow": halo(); D.oval(y0 + lx, z0 - .010 + lz, w, h * .88, ink, 2.3); shine(y0 + lx, z0 - .012 + lz)
        elif kind == "shine": D.oval(y0 + lx, z0 + lz, w * 1.22, h * 1.12, ink, 2.3); shine(y0 + lx, z0 + lz, .0125); D.oval(y0 + lx + .011, z0 + lz - h * .5, .007, .008, (1., 1., 1., .4), n=10)
        elif kind in ("ring", "ringsmall"): r = .060 * es; D.oval(y0, z0 + .004, r + .007, r * 1.12 + .007, ink); D.oval(y0, z0 + .004, r, r * 1.12, WHITE); q = .021 if kind == "ring" else .012; D.oval(y0 + lx * 1.4, z0 + .004 + lz * 1.4, q, q * 1.15, ink)
        elif kind == "arc": D.line(lambda u: z0 - .022 + .040 * (1 - u * u), y0 - .046, y0 + .046, .017, ink)
        elif kind == "shut": D.line(lambda u: z0 - .004 - .020 * (1 - u * u), y0 - .044, y0 + .044, .015, ink)
        elif kind == "squeeze": D.line(lambda u: z0 + sg * u * .026 + (0 if sg * u > 0 else .0), y0 - .042, y0 + .042, .016, ink); D.line(lambda u: z0 - .030 - sg * u * .020, y0 - .036, y0 + .036, .014, ink)
        elif kind in ("half", "low"): c = z0 + (.012 if kind == "half" else -.012); halo(top=lambda u: c + .012); D.oval(y0 + lx, z0 + min(lz, 0), w * 1.06, h, ink, 2.3, top=lambda u: c); D.line(lambda u: c, y0 - .046, y0 + .046, .014, ink)
        elif kind in ("cut", "cut2"): k = .038 if kind == "cut" else .024; c = lambda u: z0 + .020 + sg * u * k; halo(top=lambda u: c(u) + .010); D.oval(y0 + lx, z0 + lz * .5, w * 1.12, h, ink, 2.3, top=c); D.line(lambda u: c(u * 1.0) + .004, y0 - .040, y0 + .040, .014, ink); D.oval(y0 + lx - .006, z0 - .006, .0065, .008, (1., 1., 1., .4), n=10)
        # brow
        one = ("one" in ex) * (.030 if sg > 0 else -.010); zb = z0 + .092 + .028 * bz + one; c = lin(shade(K.get("browc", K["hairc"]), .62)); c = c if sum(sk) / 3 > .11 else tuple(q * .5 for q in c)
        if K["hair"] != "bald" or "browc" in K: D.line(lambda u: zb - sg * u * .030 * bs + .012 * bc * (1 - u * u), y0 - .047, y0 + .047, .0195, c)
    m = -.118; dim = tuple(q * .30 for q in sk); cv = dict(smile2=1, grin=1, laugh=1, smirk=.6, smile=.6, fang=.8, open=.6, frown=-.8, wail=-1, wavy=-.4, gnash=-.6, yuck=-.7, teeth=-.4).get(mouth, 0)
    def hole(w, top, h, e=2.3, teeth=0., low=0., tongue=0., cur=0.):
        """an open mouth: dark inside, teeth above and below, tongue"""
        U_ = [-math.cos(PI * j / 22) for j in range(23)]; up = lambda u: top + cur * (u * u - .5) * 2; dn = lambda u: up(u) - h * max(0, 1 - abs(u) ** e) ** (1 / e); P = lambda f, k=1., o=0.: [(w * u * k, f(u) + o) for u in U_]; D.strip(P(up, 1.10, .0085), P(lambda u: dn(u) - .0085, 1.10), ink); D.strip(P(up), P(dn), RED)
        if tongue: D.strip(P(lambda u: max(dn(u) + .001, min(dn(u * .1) + tongue * h * (1 - (u / .72) ** 2) ** .5 if abs(u) < .72 else -9, up(u) - .003))), P(lambda u: dn(u) + .001), TONGUE)
        if teeth: D.strip(P(lambda u: up(u) - .001), P(lambda u: max(up(u) - teeth, dn(u) + .001)), WHITE)
        if low: D.strip(P(lambda u: min(dn(u) + low, up(u) - .001)), P(lambda u: dn(u) + .001), WHITE)
    if vis and vis not in ("rest",):   # speech: eleven drawings. The corners keep the feeling
        k = .014 * cv; dict(AI=lambda: hole(.066, m + .026, .078, 2.4, .018, 0, .42, k), E=lambda: hole(.078, m + .016, .046, 2.8, .017, .0, .30, k), O=lambda: hole(.040, m + .034, .078, 2., 0, 0, .25), U=lambda: hole(.026, m + .020, .044, 2.), L=lambda: hole(.060, m + .020, .054, 2.4, .013, 0, .70, k), FV=lambda: (hole(.058, m + .010, .024, 3., .017, 0, 0, k)), MBP=lambda: D.line(lambda u: m + k * (u * u - .5) * 2, -.050, .050, .018, ink), WQ=lambda: hole(.021, m + .016, .034, 2.), etc=lambda: hole(.058, m + .016, .040, 2.6, .013, 0, .35, k), scream=lambda: hole(.078, m + .050, .124, 2.6, .020, .012, .45)).get(vis, lambda: hole(.058, m + .016, .040, 2.6, .013, 0, .35, k))()
    else:
        dict(smile=lambda: D.line(lambda u: m + .022 * (u * u - .5), -.056, .056, .0165, ink), smile2=lambda: (D.line(lambda u: m + .040 * (u * u - .5), -.078, .078, .0175, ink)), grin=lambda: hole(.088, m + .030, .072, 2., .026, 0, .40, .010), laugh=lambda: hole(.094, m + .046, .108, 2., .024, 0, .48, .010), smirk=lambda: D.line(lambda u: m + .004 + .020 * u + .016 * u * u, -.046, .070, .0175, ink), open=lambda: hole(.050, m + .018, .044, 2., .012, 0, .4, .008), fang=lambda: (hole(.094, m + .026, .056, 2., .022, .0, 0, .018), [D.strip([(y - .010, m + .012), (y + .010, m + .012)], [(y - .001, m - .014), (y + .001, m - .014)], WHITE) for y in (-.056, .056)]),
            frown=lambda: D.line(lambda u: m - .012 - .034 * (u * u - .5), -.060, .060, .0175, ink), wail=lambda: hole(.074, m + .026, .070, 2.6, .012, 0, .5, -.018), wavy=lambda: D.line(lambda u: m - .004 + .010 * math.sin(u * 7.5), -.062, .062, .0165, ink), teeth=lambda: (hole(.070, m + .014, .044, 5., .022, .022, 0, -.006), D.line(lambda u: m - .007, -.060, .060, .0045, ink), [D.strip([(y - .002, m + .008), (y + .002, m + .008)], [(y - .002, m - .024), (y + .002, m - .024)], ink) for y in (-.046, -.023, 0, .023, .046)]), O=lambda: hole(.036, m + .036, .082, 2.), scream=lambda: hole(.080, m + .052, .128, 2.8, .020, .014, .42),
            gnash=lambda: (hole(.086, m + .020, .058, 5., .029, .029, 0, -.010), D.line(lambda u: m - .010, -.076, .076, .005, ink), [D.strip([(y - .002, m + .014), (y + .002, m + .014)], [(y - .002, m - .034), (y + .002, m - .034)], ink) for y in (-.058, -.029, 0, .029, .058)]), line=lambda: D.line(lambda u: m, -.050, .050, .0175, ink), yuck=lambda: (D.line(lambda u: m + .012 - .026 * u * u + .010 * u, -.064, .064, .0165, ink), D.oval(.026, m - .012, .021, .026, TONGUE, top=lambda u: m + .004)), side=lambda: D.line(lambda u: m - .004 + .012 * u, -.012, .062, .0175, ink), small=lambda: hole(.017, m + .010, .024, 2.), tight=lambda: D.line(lambda u: m + .007 * math.sin(u * 9) + .010 * u * u, -.046, .046, .015, ink)).get(mouth, lambda: None)()
    for sg in (-1, 1):
        if "tear" in ex: q = (t * .8 + (.5 if sg > 0 else 0)) % 1; D.strip([(sg * .108 - .013, z0 - .034), (sg * .108 + .013, z0 - .034)], [(sg * .118 - .015, z0 - .060 - .13 * q), (sg * .118 + .015, z0 - .060 - .13 * q)], (.42, .74, 1.05, .15)); D.oval(sg * .118, z0 - .062 - .13 * q, .0155, .018, (.42, .74, 1.05, .15), n=10)
    if "sweat" in ex: q = (t * .45) % 1; D.oval(.196, .128 - .07 * q, .015, .020, (.42, .76, 1.05, .15), n=12); D.strip([(.196 - .001, .162 - .07 * q), (.196 + .001, .162 - .07 * q)], [(.196 - .013, .134 - .07 * q), (.196 + .013, .134 - .07 * q)], (.42, .76, 1.05, .15))
    if "vein" in ex: [D.line(lambda u, a=a, b=b: .172 + a + b * u * u, -.176 + c, -.150 + c, .0085, (.42, .012, .015)) for a, b, c in ((.012, -.008, 0), (-.012, .008, 0), (.012, -.008, .030), (-.012, .008, .030))]
    return D

# ------------------------------------------------------------------ from the pose of motion.py to this body
ST_ = .31   # half the distance of the toon shoulders, the poses were made for them
def base_of(lean, side):
    up = Vector((math.sin(lean), math.sin(side), math.cos(lean))).normalized(); fw = Vector((math.cos(lean), 0, -math.sin(lean))); fw = (fw - up * fw.dot(up)).normalized(); return Matrix((fw, up.cross(fw), up)).transposed().to_4x4()
def feet_wide(p):
    """thicker legs stand wider: every foot goes out along its own sideways direction, so a planted foot stays planted while the body turns"""
    p["feet"] = [(q[0] - math.sin(a) * sy * .10, q[1] + math.cos(a) * sy * .10, q[2]) for q, a, sy in zip(p["feet"], p.get("fy", (0, 0)), (1, -1))]
FRONT = .55        # a box carried with both hands stands this part of its half depth further forward than the hands, so one sees it
TALKY = set("talk finger think point give openj shrug arms side lookp idle happy proud stepb".split())   # poses where the hands of a speaker come down
def redo(PO):
    """poses that were drawn for thin arms and a big head, changed for this body (same names, so films and shots stay as they are)"""
    N = dict(finger=dict(hands=[(.05, .335, .80), (.46, -.34, 1.24)]), think=dict(hands=[(.05, .335, .80), (.30, -.24, 1.27)]), push=dict(hands=[(.62, .27, 1.10), (.62, -.27, 1.10)]), pushhard=dict(hands=[(.62, .28, .86), (.62, -.28, .86)], hip=(-.16, 0, .76), nod=-.45),
        catch=dict(hands=[(.66, .22, 1.16), (.62, -.22, 1.10)]), sithold=dict(hands=[(.40, .21, .84), (.40, -.21, .84)], lean=.02, nod=.10), situp=dict(hands=[(.10, .335, .66), (.10, -.335, .66)]), sitr=dict(hands=[(.52, .20, 1.34), (.50, -.22, 1.32)]), lift=dict(hands=[(.20, .46, 1.74), (.20, -.46, 1.74)]), kneel=dict(hip=(-.06, 0, .75), feet=[(.34, .14, 0), (-.46, -.13, .16)], toe=(0, 1.35)))
    for n, d in N.items(): n in PO and PO[n].update(d)
    if "armscrossed" in PO and "hips" in PO: PO["armscrossed"].update({k: PO["hips"][k] for k in ("hands", "hip", "lean")})   # these arms cannot cross
    seats(PO)
def seats(PO):
    """sitting poses: this body sits on the front edge of a seat, so that the short thighs start in front of it and the feet stand on the floor. It is written into the poses themselves, so the steps are planned to the place where the feet really stand"""
    for d in PO.values():
        (hx, *hh), F = d["hip"], d["feet"]
        if .40 < hh[1] < .70 and min(F[0][0], F[1][0]) - hx > .30 and abs(d.get("lean", 0)) < .7 and not d.get("seat_"): mx = (F[0][0] + F[1][0]) / 2; d.update(hip=(.27, *hh), feet=[(.27 + 1.12 * U + (q[0] - mx) * .5, *q[1:]) for q in F], hands=[(q[0] + .27 - hx, *q[1:]) for q in d["hands"]], seat_=1)
def covered(c, eye, ray):
    """what stands between the camera and the drawn face (both eyes and the mouth; two of three hidden count): an arm, a hand, another person, a thing. Nothing when the face is turned away, that is a choice of the scene"""
    M = c.HD; I = M.inverted(); q = (M.to_3x3() @ Vector((1, 0, 0))).normalized(); B_ = []
    if q.dot((eye - M.translation).normalized()) < .25: return None
    for y, z in ((.40 * HX, .15 * HZ), (-.40 * HX, .15 * HZ), (0, -.45 * HZ)):
        t = M @ Vector((HX + .02, y, z)); d = t - eye; hit, loc, _n, _i, ob, _m = ray(eye + d.normalized() * .06, d.normalized(), d.length - .08)
        if hit:
            l = I @ loc
            if not (abs(l.x) < 1.4 * HX and abs(l.y) < 1.5 * HX and abs(l.z) < 1.6 * HZ): B_.append(ob.name)   # the own hair does not count
    return max(B_, key=B_.count) if len(B_) > 1 else None
_OF = {}
def of_pose(nm, PO):
    """the face that belongs to a pose when the shot gives none"""
    nm = nm.split(">")[0].strip("~")
    if nm not in _OF: _OF[nm] = nearest(PO.get(nm, {}))
    return _OF[nm]
def stamp():
    """which body file the pictures were made with"""
    return FALLBACK or f"rig {os.path.getsize(RIG)}"
def body_pose(p):
    """hips: thicker legs and body need more room on a seat, on the floor and in a deep crouch. Hands: the same gesture for longer, wider shoulders. Everything is smooth, nothing jumps"""
    hx, hy, hz = p["hip"]; F = p["feet"]; ln = p.get("lean", 0); sit = ss((.80 - hz) / .10) * ss((min(F[0][0], F[1][0]) - hx - .18) / .12) * (1 - ss((abs(ln) - .7) / .3)); up = .015 * sit + .105 * ss((abs(ln) - .9) / .4)
    if sit > 0 and "slide" in p: d = (p["slide"] - .27) * sit; hx += d; F = p["feet"] = [(q[0] + d, *q[1:]) for q in F]; p["hands"] = [(q[0] + d, *q[1:]) for q in p["hands"]]   # a vehicle has its own depth of seat
    need = max(q[2] + .201 * U + math.sqrt(max(0, LEGMIN ** 2 - (q[0] - hx) ** 2 - (abs(q[1] - hy) - .493 * U) ** 2)) for q in F); d = need + .02 - (hz + up); up += .5 * (d + math.sqrt(d * d + .0016)) * (1 - ss((abs(ln) - .9) / .4)); p["hip"] = (hx, hy, hz + up)   # soft: a knee closes to its limit and no further
    w, nr = p.get("calm", (0, 0))
    if w: p["hands"] = [(q[0], q[1], q[2] - w * (max(0, q[2] - p["hip"][2] - (.16 if i == nr else .28)) if q[2] - p["hip"][2] > (.16 if i == nr else .28) else 0)) for i, q in enumerate(p["hands"])]
    C = TR(Vector(p["hip"])) @ base_of(p.get("lean", 0), p.get("side", 0)) @ RZ(p.get("tw", 0)); I = C.inverted(); O = []
    for t, sy in zip(p["hands"], (1, -1)):
        t = Vector(t); q = I @ t; y = sy * q.y; ny = y * 1.5 * U / ST_ if y < ST_ else 1.5 * U + (y - ST_) * 1.12; ny = max(ny, -.10); x = q.x * 1.05 + .10 * ss(q.x / .25); z = 1.494 * U + (q.z - .435) * 1.12; c = Vector((x, ny, z))
        h = Vector((q.x - .02, y, q.z - .845)); w = 1 - ss((h.length - .44) / .22); v = Vector((h.x * .95 + .02, max(h.y * 1.5, .16))); v *= max(1, .43 / max(v.length, .01)); c = c.lerp(Vector((*v, h.z * .9 + HEADC)), w * .85)   # near the face: measured from the head, never inside it
        c.y *= sy; g = C @ c; w = ss((.86 - t.z) / .36); O.append(Vector((g.x, g.y, mix(g.z, t.z + .02, w))))    # near the floor: the real height counts
    a, b = O; n = (1 - ss((abs(a.x - b.x) - .30) / .15)) * (1 - ss((abs(a.z - b.z) - .30) / .15)); g = max(0, U * 1.0 - (a.y - b.y)) / 2 * n; a.y += g; b.y -= g
    for q, sy in ((a, 1), (b, -1)):   # out of the chest
        k = I @ q; w = ss((U * 1.42 - abs(k.y)) / .16) * ss((k.z + .15) / .15) * ss((k.x + .16) / .16); k.x = mix(k.x, max(k.x, U * .5 + .17), w); g = C @ k; q[:] = g
    p["hands"] = [tuple(a), tuple(b)]; e = 0.
    for q, sy in ((a, 1), (b, -1)): sh = C @ Vector((0, sy * 1.5 * U, 1.494 * U)); v = q - sh; e = max(e, max(0, v.length - sum(ARM) * U - .05) * ss((v.x - .05) / .2))
    p["lean"] = ln + min(.62, 1.9 * e)   # what the arms cannot reach in front, the back does

# ------------------------------------------------------------------ the person
class Bone:
    """stands for an object of the toon body (chest, head): something with a place"""
    def __init__(s): s.matrix_world = Matrix()
class ClassicBlock(B.Block):
    body = "classic"
    def __init__(s, nm, look, off=0):
        K = s.K = {**B.DEFAULT, **look}; s.nm = nm; s.off = off or sum(map(ord, nm)); s.R = random.Random(s.off); s.objs = []; s.hw = [Vector(), Vector()]; s.HM = [Matrix(), Matrix()]; s.headP = Vector(); s.hands = [None, None]; s.cc = Vector((0, -1, 0)); s.F = []; s.blink = []; s.rim = s.rimk = None; s.wd = s.lb = 1.; s.hs = K.get("head", 1.); s.lean = .08 if K["build"] == "old" else 0; s.wink = 0; s.W = dict(big=1.16, slim=.90).get(K["build"], 1.); wear = set(K["wear"]); sc = bpy.context.scene; s._k = None
        im = bpy.data.images.new(f"bk_{nm}_paint", TW, TH); px = np.ones((TH, TW, 4), np.float32); px[..., :3] = paint(K)[::-1]; im.pixels.foreach_set(px.ravel()); im.update(); im.pack(); mat = gloss(f"paint_{nm}_{id(s)}", im)
        if HAVE:
            O = append_rig(nm); s.arm = O["Blocky Rig"]; [dress(O[q["rig"]], n, mat) for n, q in PARTS.items()]; O["Head"].data.materials.append(gloss("skin_" + K["skin"], None, lin(K["skin"]))); s.objs += [*O.values()]; s.o = O["Torso"]; s.meshes = [o for o in O.values() if o.type == "MESH"]; s.W0 = W0
        else: s.boxes(nm, mat)
        ad = s.arm.data; s.W0i = s.W0.inverted(); s.rest = {b.name: b.matrix_local.copy() for b in ad.bones}; s.par = {b: ad.bones[b].parent.name if ad.bones[b].parent else None for b in JOINTS}; s.P = {}
        s.ob = dict(chest=Bone(), hips=Bone(), **{k + d: Bone() for k in ("arm1", "arm2", "leg1", "leg2", "shoe") for d in "LR"})
        g = Mesh(); HAVE or g.add(headgeo(), K["skin"], "gloss"); H = Mesh(); fit = Matrix.Diagonal((HX / B.HX * 1.0, HY / B.HY * 1.0, HZ / B.HZ, 1)); gloss("gloss")
        hid = K["hat"] in ("beanie", "helmet", "chef", "cap"); B.hair(H, "buzz" if hid and K["hair"] not in ("long", "bob", "braids", "ponytail", "bald") else K["hair"], K["hairc"]); "beard" in wear and (H.box((.10, .50, .13), (B.HX - .035, 0, -.235), K["hairc"], "hair", .05), [H.box((.30, .06, .20), (.05, sy * B.HY, -.15), K["hairc"], "hair", .028) for sy in (1, -1)]); i0 = len(H.P); K["hat"] and B.hat(H, K["hat"], K.get("hatc", "#e2483c"), K.get("hatt", "#ffffff"))
        if K["hat"] in ("band", "crown"): f, up = ((1.09, 0.), (1.10, .06))[K["hat"] == "crown"]; H.P[i0:] = [Vector((q[0] * f, q[1] * f, q[2] + up)) for q in H.P[i0:]]   # over the thick hair, not in it
        for w in ("glasses", "headset"): w in wear and B.hat(H, w, K.get(w, "#23242e"))
        if H.P: n0 = len(g.P); k0 = [g.M.index(q) if q in g.M else (g.M.append(q) or len(g.M) - 1) for q in H.M]; g.P += [fit @ q for q in hug(H)]; g.N += H.N; g.C += H.C; g.F += [tuple(n0 + i for i in f) for f in H.F]; g.MI += [k0[i] for i in H.MI]
        s.ob["head"] = g.make(f"bk_{nm}_hair") if g.P else Bone(); g.P and s.objs.append(s.ob["head"]); X = Mesh()   # solid things on the back
        if "backpack" in wear: c = K.get("backpack", "#e07b39"); X.box((.24, .62, .70), (-U * .5 - .115, 0, U * 1.12), c, "plastic", .05); X.box((.10, .46, .30), (-U * .5 - .27, 0, U * .80), shade(c, .84), "plastic", .035); X.box((.25, .635, .05), (-U * .5 - .115, 0, U * 1.52), shade(c, .72), "plastic", .02); X.box((.03, .16, .06), (-U * .5 - .06, 0, U * 1.92), shade(c, .72), "plastic", .012)
        if "cape" in wear: X.box((.035, .86, 1.46), (-U * .5 - .075, 0, U * .52), K.get("cape", "#7a2fc0"), "plastic", .015, RY(.07), lambda x, y, z: (x, y * mix(1.18, .94, z / 1.46 + .5), z))
        s.back = None
        if X.P: s.back = X.make(f"bk_{nm}_back"); s.objs.append(s.back)
        me = bpy.data.meshes.new(f"bk_{nm}_face"); me.materials.append(B.stuff("face")); s.face_ = bpy.data.objects.new(me.name, me); sc.collection.objects.link(s.face_); s.face_.visible_shadow = False; s.objs.append(s.face_); s.sk = lin(K["skin"])
    def boxes(s, nm, mat):
        """our own boxes on a small skeleton with the same bone names"""
        P, N, F, UV, WG = [], [], [], [], {b: {} for b in JOINTS}; sc = bpy.context.scene
        for n in PARTS:
            p, nn, f, uv = own_part(n); i0 = len(P); P += p; N += nn; F += [[i0 + i for i in q] for q in f]; UV += [c for q in uv for c in q]
            for i, v in enumerate(p): [WG[b].setdefault(round(k, 3), []).append(i0 + i) for b, k in weights(n, v.z)]
        me = bpy.data.meshes.new(f"bk_{nm}_body"); me.from_pydata([tuple(q) for q in P], [], F); me.materials.append(mat); me.polygons.foreach_set("use_smooth", [True] * len(F)); lay = me.uv_layers.new(name="paint"); lay.data.foreach_set("uv", [c for q in UV for c in q]); me.normals_split_custom_set_from_vertices([tuple(q) for q in N]); me.update(); o = s.o = bpy.data.objects.new(me.name, me); sc.collection.objects.link(o)
        ad = bpy.data.armatures.new(f"bk_{nm}_rig"); s.arm = bpy.data.objects.new(ad.name, ad); sc.collection.objects.link(s.arm); bpy.context.view_layer.objects.active = s.arm; bpy.ops.object.mode_set(mode="EDIT")
        for b, j in JOINTS.items(): e = ad.edit_bones.new(b); e.head = j; e.tail = (j[0], j[1], j[2] + .1)
        bpy.ops.object.mode_set(mode="OBJECT")
        for b, q in WG.items():
            if q: g = o.vertex_groups.new(name=b); [g.add(ix, k, "REPLACE") for k, ix in q.items()]
        md = o.modifiers.new("rig", "ARMATURE"); md.object = s.arm; md.use_deform_preserve_volume = True; s.objs += [o, s.arm]; s.meshes = [o]; s.W0 = Matrix()
    # -------------------------------------------------------------- one picture
    def bone(s, b, m):
        """m: where the joint is and how it is turned, in the space of the person (rest: unturned at its place in JOINTS). Parents first"""
        j = JOINTS[b]; P = s.P[b] = s.W0i @ m @ TR((-j[0], -j[1], -j[2])) @ s.W0 @ s.rest[b]; q = s.par[b]; up = s.P.get(q, s.rest.get(q)) if q else None
        s.arm.pose.bones[b].matrix_basis = ((up @ s.rest[q].inverted() @ s.rest[b]) if q else s.rest[b]).inverted() @ P
    def set(s, i, cam, tgt):
        root, p, m = s.at(i); k = root.to_scale().x; root = TR((0, 0, -.022)) @ root; s.i = i; s.root, s.p, s.m = root, p, m; sq = m["sq"] * .55; v = Vector(cam) - root.translation; s.cc = Vector((v.x, v.y, 0)).normalized(); s.k = k; W = s.W
        S = root @ Matrix.Diagonal((W * (1 - sq * .5), W * (1 - sq * .5), 1 + sq, 1)); s.arm.matrix_world = S @ s.W0; lean, tw = p.get("lean", 0) + s.lean, p.get("tw", 0); hip = Vector(p["hip"]); br = math.sin(i / 30 * 2.5 + s.off); base = base_of(lean, p.get("side", 0)); half = Quaternion().slerp(base.to_quaternion(), .5).to_matrix().to_4x4(); H = TR(hip) @ base; C = H @ RZ(tw) @ TR((0, 0, .006 * br)); L_ = TR(hip) @ half @ RZ(-tw * .4)
        at = lambda b, m: s.bone(b, m @ TR((0, 0, JOINTS[b][2] - 2 * U))); at("Lowertorso", L_); at("Hips", L_); at("Uppertorso", C); s.ob["chest"].matrix_world = S @ C; s.ob["hips"].matrix_world = S @ L_; neck = C @ Vector((0, 0, 2.01 * U))
        if s.back: s.back.matrix_world = S @ C
        hs = s.hs; hd = TR(neck) @ half @ RZ(clamp(p.get("yaw", 0), -1.35, 1.35)) @ RY(p.get("nod", 0) * .8) @ RX(p.get("tilt", 0) * .8) @ Matrix.Scale(hs, 4); s.bone("Head", hd); hc = hd @ TR((0, 0, HEADC - 2.01 * U)); s.HD = S @ hc; s.ob["head"].matrix_world = s.HD; s.face_.matrix_world = s.HD; s.headP = s.HD.translation.copy(); s.neckW = S @ neck; s.O = root.translation.copy(); s.r = Vector((-s.cc.y, s.cc.x, 0)); s.legs = [None, None]; s.miss = [0., 0.]; s.v, s.av = [], []
        q = s.HD.to_3x3() @ Vector((1, 0, 0)); s.face(None, None, None, 0, 0, q.normalized().dot((Vector(cam) - s.headP).normalized()), .26 * hs, 0, 0, False)   # O, r, legs, v: what studio/tools/scene_audit.py measures
        for i_, (sd, sy) in enumerate(SIDES):
            fy, toe = p.get("fy", (0, 0))[i_], p.get("toe", (0, 0))[i_]; a = hip + Vector((0, sy * .493 * U, 0)); f_ = Vector(p["feet"][i_]); an = f_ + (RZ(fy) @ Vector((-.04 * math.sin(max(0, toe)), 0, .201 * U + .5 * U * math.sin(max(0, toe))))); pl = RZ(fy * .6) @ Vector((1, sy * .04, .1)); flat = (RZ(fy) @ RY(toe)).to_quaternion()
            for _ in range(3):
                d = an - a; L = d.length; d = d.normalized(); an = a + d * max(L, LEGMIN); kn, e = ik(a, an, LEG[0] * U, LEG[1] * U, pl); lat = -d.cross(pl); lat = lat.normalized() if lat.length > 1e-4 else Vector((0, 1, 0)); M1, M2 = limbm(a, kn, lat), limbm(kn, e, lat); q2 = M2.to_quaternion(); w = q2.rotation_difference(flat).angle; fq = flat if w < .75 else q2.slerp(flat, .75 / w)   # a foot never folds further than an ankle can
                low = min((e + fq @ Vector((x * U, y * U, -.201 * U))).z for x in (-.5, .5) for y in (-.5, .5)) - f_.z
                if low > -.004: break
                an = e - Vector((0, 0, low))   # no corner of a foot goes under the height the foot was put at
            s.bone("Upperleg." + sd, M1); s.bone("Lowerleg." + sd, M2); s.bone("Foot." + sd, TR(e) @ fq.to_matrix().to_4x4()); s.legs[i_] = [s.S2(S @ q) for q in (a, kn, f_ + Vector((0, 0, .1)))]; [setattr(s.ob[k + sd], "matrix_world", S @ q) for k, q in (("leg1", M1), ("leg2", M2), ("shoe", TR(e) @ fq.to_matrix().to_4x4()))]
            t = Vector(p["hands"][i_]); R_ = sum(ARM) * U; eb = p["el"][i_] if p.get("el") else (-.7, .7, -.3); pt = (p["hp"][i_] if p.get("hp") else None) or "relax"; CI, HI = C.inverted(), hc.inverted(); C3 = C.to_3x3()
            for _ in range(5):
                a = C @ Vector((0, sy * 1.5 * U, 1.494 * U)); far = (t - a).length - R_ * .985
                if far > 0: d = CI.to_3x3() @ (t - a); a = C @ Vector((clamp(d.x * .5, -.04, min(.13, far)), sy * (1.5 * U - clamp(-sy * d.y, 0, min(.13, far * 1.2))), 1.494 * U + clamp(d.z * .5, 0, min(.05, far))))   # a shoulder gives way before the hand misses
                d = t - a; L = d.length; d = d.normalized() if L > 1e-4 else Vector((0, 0, -1)); t = a + d * max(L, .657 * U); hang = ss((-(CI.to_3x3() @ d).z - .70) / .25); pole = C3 @ Vector((eb[0], sy * eb[1] * .6 * (1 - hang), eb[2])); el, e = ik(a, t, ARM[0] * U, ARM[1] * U, pole); n = d.cross(pole); n = n.normalized() if n.length > 1e-4 else Vector((0, 1, 0)); M1, M2 = limbm(a, el, n), limbm(el, e, n); W3 = M2 @ TR((0, 0, -ARM[1] * U)) @ RY(dict(open=.30, flat=.0, fist=-.10, grip=-.12).get(pt, 0))
                out = Vector(); Q = [W3 @ Vector((x * U * .47, y * U * .47, z * U)) for x in (-1, 0, 1) for y in (-1, 0, 1) for z in (0, -.2)]; q = [HI @ v for v in Q]; dp = max((radius(v.z) + .008 - v.xy.length if abs(v.z) < .585 * U else 0) for v in q)   # the hand stays outside the head and the chest: it is moved out by as much as it went in
                if dp > 0: v = HI @ (W3 @ Vector((0, 0, -.1 * U))); v = Vector((v.x + .04, v.y, 0)); out += hc.to_3x3() @ (v.normalized() * dp)
                q = [CI @ v for v in Q]; dp = max((min(.5 * U + .006 - v.x, .97 * U - abs(v.y)) if v.x > -.3 * U and .03 < v.z < 1.95 * U else 0) for v in q)
                if dp > 0: out += C3 @ Vector((dp, 0, 0))
                low = min(v.z for v in Q)
                if low < 0: out.z -= low   # a hand lies on the floor, not in it
                if out.length < .003: break
                t = e + out
            s.miss[i_] = (e - Vector(p["hands"][i_])).length
            s.bone("Upperarm." + sd, M1); s.bone("Lowerarm." + sd, M2); s.bone("Hand." + sd, W3); s.HM[i_] = S @ W3; s.hw[i_] = s.HM[i_] @ Vector((0, 0, -.08)); s.ob["arm1" + sd].matrix_world = S @ M1; s.ob["arm2" + sd].matrix_world = S @ M2
    def grip(s, i): return s.HM[i] @ TR((.02, 0, -.2 * U - .03))   # a held thing sits at the end of the arm, where one can see it
    def both(s, i): return s.HM[i] @ TR((0, 0, -.06))
    def face(s, *_):
        p = s.p; nm = p.get("face") or "neutral"; vis = p.get("vis"); bl = s.lid(s.i) > .55; t = s.i / 30; live = any(k in FACES[nm][3] for k in ("tear", "sweat")); key = (nm, vis, bl, round(p.get("lx", 0) * 4), round(p.get("lz", 0) * 4), round(t * 60) if live else 0)
        if key == s._k: s.v = [0] * s._n; return
        s._k = key; D = draw_face(nm, vis, bl, clamp(p.get("lx", 0), -1.1, 1.1), clamp(p.get("lz", 0), -1, 1), t, s.K, s.sk); s._n = len(D.V); s.v = [0] * s._n;   # how much face was drawn: scene_audit.py counts it
        me = s.face_.data; me.clear_geometry(); me.from_pydata(D.V, [], D.F); at = me.color_attributes.get("Col") or me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", [q for c in D.C for q in ((*c, .02) if len(c) == 3 else c)]); me.polygons.foreach_set("use_smooth", [True] * len(D.F)); me.normals_split_custom_set_from_vertices([(1, clamp(y / HY) ** 3 * .6, 0) for _, y, _ in D.V]); me.update()
