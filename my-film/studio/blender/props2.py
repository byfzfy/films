"""Things in hands for NEW films (base-next). A thing is always drawn AT the hand that holds it, a little behind the fingers, so it can never float or go through a face.
Shot key  props = {name: dict(kind=..., by="D", hand=1, ...)}
  kind   umbrella  umbrella0 (closed)  mug  paper  phone  book  bag  ball
  by     person, or [(0, "D"), (1.2, "Y")]: at 1.2 s it goes over into the hand of Y (let both hands meet there with touch=)
  turn   (x, y, z) in radians against the hand;  size=1.
  A thing keeps one size for the whole shot: the scale of whoever holds it first, times size
umbrella only:
  far    True = fist and stick behind the bodies, so they can never cover a face. Found by itself: a hand on the far side of the body is far
  over=("D", "Y")   whose heads it covers. The place of the fist and the lean of the stick are found so that the stick passes beside every head in the picture
  lean=0  wish for the lean (+ = to the right of the picture), near="Y": moves the roof toward this person (keys allowed: [(0, 0), (1, .3)] metres to the right)
  up=.0   metres higher"""
import math
from mathutils import Vector, Matrix, Quaternion
clamp = lambda x, a=0., b=1.: max(a, min(b, x))
mix = lambda a, b, t: a + (b - a) * t
def ss(x): x = clamp(x); return x * x * (3 - 2 * x)
UR, UD, UH = .92, .34, 1.02   # roof radius, depth of the dome, stick from fist to the top
OBJ = {}; PLAN = {}
def used(s): return list((s.get("props") or {}))
def holder(q, t):
    b = q["by"]
    if isinstance(b, str): return b, None, 1.
    k = [e for e in b if e[0] <= t] or [b[0]]; return k[-1][1], (k[-2][1] if len(k) > 1 else None), ss((t - k[-1][0]) / .16) if len(k) > 1 else 1.
def hd(m, p): return m @ (Vector(p["hip"]) + Vector((math.sin(p.get("lean", 0)), math.sin(p.get("side", 0)), math.cos(p.get("lean", 0)))).normalized() * .86)
def base(m, p): h = m @ Vector(p["hip"]); h.z -= .9 * m.to_scale().x; return h   # goes up and down with the hips
def close(A, s):
    """who holds something has the fingers round it; at a hand-over the next hand closes .25 s before the change"""
    for q in (s.get("props") or {}).values():
        B = [(-9., q["by"])] if isinstance(q["by"], str) else [(-9. if j == 0 else t, n) for j, (t, n) in enumerate(q["by"])]; shape = "fist" if q["kind"] in ("umbrella", "umbrella0", "bag") else "grip"
        for j, (t0, n) in enumerate(B):
            if n not in A: continue
            t1 = B[j + 1][0] if j + 1 < len(B) else 1e9; i = (q.get("hands") or {}).get(n, q.get("hand", 1))
            A[n] = [(m, dict(p, hp=tuple(shape if h == i else v for h, v in enumerate(p.get("hp") or ("relax", "relax"))))) if t0 - .25 <= g / 30 < t1 else (m, p) for g, (m, p) in enumerate(A[n])]
    return A
def plan(A, s, kv, cam):
    """runs before the other contacts: finds the fist and the lean of an umbrella for the whole shot and puts the arm there"""
    for name, q in (s.get("props") or {}).items():
        if q["kind"] != "umbrella": continue
        n = q["by"] if isinstance(q["by"], str) else q["by"][0][1]; i = q.get("hand", 1); O = q.get("over", tuple(A)); F = A[n]; N = len(F); T = sorted({round((N - 1) * j / 11) for j in range(12)}); rows = []; from acting2 import body
        m_, p_ = F[N // 2]; P, tg = cam(N // 2)[:2]; v = Vector((tg.x - P.x, tg.y - P.y, 0)).normalized(); far = q.get("far", (body(m_, p_, f"shoulder{i}") - body(m_, p_, f"shoulder{1 - i}")).dot(v) > .12 * m_.to_scale().x)
        ride = (s.get("ride") or {}).get(n)
        for g in T:
            P, tg = cam(g)[:2]; v = Vector((tg.x - P.x, tg.y - P.y, 0)).normalized(); r = Vector((v.y, -v.x, 0)); rows.append((r, base(*F[g]), F[g][0].to_scale().x, {w: (hd(*A[w][g]), .36 * A[w][g][0].to_scale().x * 1.12) for w in A}, hd(*F[g]), body(*F[g], f"shoulder{i}")))
        best = None; wish = q.get("lean", 0.)
        for dx in [j * .04 for j in range(-18, 19)]:
            for z in (1.02, 1.12, 1.24, 1.38):
                for ln in [j * .05 for j in range(-9, 10)]:
                    c = abs(ln - wish) * 1.3 + abs(z - 1.2) * .25 + max(0, abs(dx) - .42) * 6 + max(0, .30 - abs(dx)) * 1.2
                    for r, at, k, H, me, sh in rows:
                        G = at + r * dx * k; gz = at.z + z * k; top = max(h.z + e for h, e in H.values() if True); cx = G.dot(r) + math.tan(ln) * max(top - gz, .3); xs = [H[w][0].dot(r) for w in O if w in H] or [me.dot(r)]
                        c += max(0, abs(cx - (min(xs) + max(xs)) / 2) - .10) * 2.2
                        for h, e in H.values(): x = G.dot(r) + math.tan(ln) * (h.z - gz); d = abs(x - h.dot(r)); c += max(0, e + .03 - d) * (.25 if far else 9) * 5 / len(rows) if gz < h.z + e else 0
                        gx, sx = G.dot(r), sh.dot(r)
                        for w, (h, e) in H.items():   # the fist, and the arm that leads to it, stay out of the faces too
                            hx = h.dot(r); c += max(0, e + .09 * k - math.hypot(gx - hx, gz - h.z)) * (2 if far else 9) * 5 / len(rows)
                            if w != n and not far: u = clamp(((hx - sx) * (gx - sx) + (h.z - sh.z) * (gz - sh.z)) / ((gx - sx) ** 2 + (gz - sh.z) ** 2 + 1e-6)); c += max(0, e - math.hypot(mix(sx, gx, u) - hx, mix(sh.z, gz, u) - h.z)) * 5 * 5 / len(rows)
                    if best is None or c < best[0]: best = (c, dx, z, ln)
        _, dx, z, ln = best; o = []; PLAN[(s["key"], name)] = D = dict(n=n, i=i, ln=ln, far=far, M=[], r=[])
        for g, (m, p) in enumerate(F):
            P, tg = cam(g)[:2]; v = Vector((tg.x - P.x, tg.y - P.y, 0)).normalized(); r = Vector((v.y, -v.x, 0)); k = m.to_scale().x; t = g / 30; H = [(hd(*A[w][g]), .36 * A[w][g][0].to_scale().x * 1.12) for w in A]; G = base(m, p) + r * dx * k + v * (.22 if far else -.26) * k + Vector((0, 0, z * k)); G.z += .012 * math.sin(t * 2.4); L_ = lift(G, r, ln, H) + kv(q.get("up", 0), t)
            D["M"].append((L_, ln + .02 * math.sin(t * 1.9 + 1) + (kv(q.get("near", 0), t)) / max(L_, .4))); D["r"].append(r); D.setdefault("G", []).append(G.copy())
        s.setdefault("touch", {}).setdefault(n, {})[i] = [(0, ("*", (s["key"], name)))]
        A[n] = [(m, dict(p, hp=tuple("fist" if j == i else h for j, h in enumerate(p.get("hp") or ("relax", "relax"))))) for m, p in F]
    return A
def lift(G, r, ln, H):
    """length of the stick, so the leaning roof stays above every head"""
    d = r * math.sin(ln) + Vector((0, 0, math.cos(ln))); a = r * math.cos(ln) - Vector((0, 0, math.sin(ln))); return max([.62] + [(h - G).dot(d) + e + .05 + UD * (1 - math.cos(clamp((abs((h - G).dot(a)) + e * .55) / UR) * 1.2)) / (1 - math.cos(1.2)) for h, e in H])
def show(s, g, CAST, frames, kv, headp, pos, tg):
    t = g / 30
    for name, q in (s.get("props") or {}).items():
        a, b, w = holder(q, t); i = q.get("hand", 1); hs = q.get("hands") or {}
        def spot(n):
            r = CAST[n]; j = hs.get(n, i); e, el = r.arms[j][2], r.arms[j][1]; z = getattr(r, "azs", [e[2]] * 2)[j] - .012; return r.O + (r.r * e[0] + Vector((0, 0, e[1])) + r.cc * z) * r.k, r, (e[0] - el[0], e[1] - el[1])
        if a not in CAST: continue
        G, r, d = spot(a)
        if b and w < 1 and b in s["act"]: G = spot(b)[0].lerp(G, w)
        sz = q.get("size", 1.); n0 = q["by"] if isinstance(q["by"], str) else q["by"][0][1]; k0 = CAST[n0].k if n0 in s["act"] else r.k
        if q["kind"] == "umbrella":
            D = PLAN.get((s["key"], name)); 
            if not D: continue
            j = min(int(g), len(D["M"]) - 1); j1 = min(j + 1, len(D["M"]) - 1); u = g - int(g); L_, ln = [mix(x, y, u) for x, y in zip(D["M"][j], D["M"][j1])]; rr = D["r"][j]; dn = (rr * math.sin(ln) + Vector((0, 0, math.cos(ln)))).normalized(); M = Matrix.Translation(G) @ Vector((0, 0, 1)).rotation_difference(dn).to_matrix().to_4x4()
            for part, o, m in OBJ[name]: o.matrix_world = M @ (Matrix.Translation((0, 0, L_ - UH)) if part == "roof" else Matrix.Diagonal((1, 1, (L_ + .12) / (UH + .12), 1)) if part == "stick" else Matrix()) @ m
        else:
            B = Matrix((tuple(r.r), tuple(-r.cc), (0, 0, 1))).transposed().to_4x4(); ang = math.atan2(d[1], d[0]); e = q.get("turn", (0, 0, 0)); e = kv(e, t) if isinstance(e, list) else e; M = Matrix.Translation(G) @ B @ Matrix.Rotation(-(ang if q.get("follow") else 0), 4, "Y") @ Matrix.Rotation(e[2], 4, "Z") @ Matrix.Rotation(e[1], 4, "Y") @ Matrix.Rotation(e[0], 4, "X") @ Matrix.Scale(sz * k0 / .9, 4)
            for part, o, m in OBJ[name]: o.matrix_world = M @ m
def build(SH, WD):
    import bpy, bmesh
    from storykit import S, rod, cyl, tn, PI
    from toonrig import obj, ball, glow
    from rooms.kit import at, rot, shiny
    def dome(r): return UH - UD * (1 - math.cos(clamp(r / UR, 0, 1.1) * 1.2)) / (1 - math.cos(1.2))
    def roof(c, c2, z0=0., hull=.014, k=1.):
        bm = bmesh.new(); N, R_ = 64, 8; V = [[bm.verts.new((0, 0, dome(0) + z0))]]
        for j in range(1, R_ + 1):
            ring = []
            for i in range(N): a = 2 * PI * i / N; r = UR * k * j / R_; w = abs(math.sin(4 * a)) * (j / R_) ** 3; r2 = r * (1 - .06 * w); ring.append(bm.verts.new((r2 * math.cos(a), r2 * math.sin(a), dome(r) + z0 + .05 * w)))
            V.append(ring)
        F = [bm.faces.new((V[0][0], V[1][i], V[1][(i + 1) % N])) for i in range(N)] + [bm.faces.new((V[j][i], V[j + 1][i], V[j + 1][(i + 1) % N], V[j][(i + 1) % N])) for j in range(1, R_) for i in range(N)]
        for q, f in enumerate(F): f.material_index = ((q % N) * 8 // N) % 2
        o = obj("roof", bm, tn(c, .62), hull); o.data.materials.append(tn(c2, .62)); return o
    def pipe(P, r, c, hull=.006, n=10):
        """one smooth bent tube, so hooks and handles have one clean line"""
        bm = bmesh.new(); R = []
        for i, p in enumerate(P):
            t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); y = Vector((0, 1, 0)) if abs(t.y) < .9 else Vector((1, 0, 0)); u = t.cross(y).normalized(); v = t.cross(u); R.append([bm.verts.new(p + (u * math.cos(2 * PI * j / n) + v * math.sin(2 * PI * j / n)) * r) for j in range(n)])
        [bm.faces.new((a[j], a[(j + 1) % n], b[(j + 1) % n], b[j])) for a, b in zip(R, R[1:]) for j in range(n)]; bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return obj("pipe", bm, tn(c), hull)
    def make(kind, q):
        c = q.get("c", "#e2352f"); o = []
        if kind == "umbrella":
            c2 = q.get("c2", c); o = [("roof", roof(c, c2)), ("roof", roof(q.get("in", "#a81f2c"), q.get("in", "#a81f2c"), -.02, 0, .985)), ("roof", at(cyl(.014, .13, "#f4e6c4", .006), 0, 0, UH + .05)), ("stick", rod((0, 0, -.12), (0, 0, UH), .0125, "#c9cfdc", .006))]
            for i in range(8): a = 2 * PI * i / 8; P_ = [Vector((math.cos(a) * r, math.sin(a) * r, dome(r) - .03)) for r in (.03, .3, .55, .75, UR * .97)]; o += [("roof", rod(x, y, .006, "#4a1420", 0)) for x, y in zip(P_, P_[1:])] + [("roof", at(ball("tip", .017, tn("#f4e6c4"), .005, sub=2), *(P_[-1] * 1.02)))]
            h = [Vector((0, .055 - .055 * math.cos(a * PI / 6), -.16 - .055 * math.sin(a * PI / 6))) for a in range(7)]; o.append(("hook", pipe([Vector((0, 0, .07)), Vector((0, 0, -.08))] + h, .020, "#8a5230")))
        elif kind == "umbrella0":
            bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=16, radius1=.050, radius2=.012, depth=.56); o = [("b", at(obj("fold", bm, tn(c, .62), .012), 0, 0, -.40)), ("b", at(cyl(.047, .035, "#f4e6c4", .008), 0, 0, -.30)), ("b", rod((0, 0, -.76), (0, 0, .04), .012, "#c9cfdc", .006)), ("b", at(cyl(.055, .02, q.get("in", "#a81f2c"), .008), 0, 0, -.115))]
            o[0][1].rotation_mode = "XYZ"; o[0][1].rotation_euler = (PI, 0, 0); h = [Vector((.055 - .055 * math.cos(a * PI / 6), 0, .10 + .055 * math.sin(a * PI / 6))) for a in range(7)]; o.append(("b", pipe([Vector((0, 0, -.09)), Vector((0, 0, .02))] + h, .020, "#8a5230")))
        elif kind == "mug": o = [("b", at(cyl(.062, .13, shiny(c, .2, .03, spec=.8), .010), 0, 0, .02)), ("b", at(cyl(.052, .01, "#4a2a1a", 0), 0, 0, .086))] + [("b", pipe([Vector((.058 + .045 * math.sin(a * PI / 8), 0, .065 - .09 * a / 8)) for a in range(9)], .010, c, .005, 8))]
        elif kind == "paper": o = [("b", S((.30, .008, .38), (0, 0, .13), q.get("c", "#fffaf0"), hull=.008))] + [("b", S((w, .004, .016), (x, -.007, z), h, hull=0)) for w, x, z, h in ((.20, 0, .27, "#4a5a8a"), (.22, 0, .22, "#8a90a8"), (.18, -.02, .17, "#8a90a8"), (.12, -.04, .06, q.get("mark", "#d8443a")))]
        elif kind == "phone": o = [("b", S((.115, .016, .21), (0, 0, .07), "#1f2230", hull=.008)), ("b", S((.095, .004, .18), (0, -.011, .07), glow("ph" + str(id(q)), q.get("glow", "#a8d8ff"), 1.3), hull=0))]
        elif kind == "book": o = [("b", S((.22, .05, .29), (0, 0, .10), c, hull=.010)), ("b", S((.205, .052, .02), (.004, 0, -.035), "#f4ecd8", hull=0)), ("b", S((.13, .004, .05), (0, -.028, .16), "#ffe9b0", hull=0))]
        elif kind == "bag": o = [("b", S((.30, .14, .30), (0, 0, -.24), c, hull=.012)), ("b", rod((-.08, 0, -.10), (-.03, 0, .02), .008, c, .004)), ("b", rod((.08, 0, -.10), (.03, 0, .02), .008, c, .004))]
        else: o = [("b", ball("ball", .13, tn(c), .012))]
        bpy.context.view_layer.update(); r = []
        for part, x in o:
            for y in (x, *x.children): r.append((part, y, y.matrix_world.copy()))
        for _, x, _m in r: x.parent = None; x.matrix_world = _m
        return r
    seen = {}
    for s in SH:
        for n, q in (s.get("props") or {}).items():
            if n not in seen: OBJ[n] = make(q["kind"], q); seen[n] = [o for _, o, _ in OBJ[n]]
            else: assert OBJ[n], n
    return seen
