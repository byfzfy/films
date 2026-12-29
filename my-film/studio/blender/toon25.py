"""Second-generation drawn people for a 3D world (Blender, headless).  Replaces flat2d.py for new films; same pose dict as motion.py.

What is different from flat2d:
  - one silhouette line around each group of shapes instead of a line around every part (no paper-cutout look)
  - ink with weight: thick on the shadow side, thin on the lit side
  - tapered limbs, real hands (fist, open, point, relax, grip), a neck, shoes with soles
  - a head that turns through a true profile: features and hair live on a 3D skull and are projected, nothing is clamped
  - eyelids, iris, lash line, brows that act, teeth and tongue
  - gradients, cel shade, rim light and a soft contact shadow, all in vertex colours (one material)
  - secondary motion (hair, scarf, cape, coat, squash and stretch) baked per shot from the body's own movement

  t = Toon("Y", LOOKS["hero"]); t.prep(frames)          frames: [(root Matrix, pose dict)] of the whole shot
  t.set(i, cam_pos, cam_target)                          i may be fractional (motion blur sub-frames)
Everything is a pure function of the shot, so frames can be rendered in any order."""
import math, random
import bpy
from mathutils import Matrix, Vector, Quaternion
from toonrig import ik, lin, clamp, ss, mix
import lib as L
PI = math.pi; INK = "#1b1226"


# ------------------------------------------------------------------ materials
def vcol_mat(name, blend=False, smoke=None):
    """emission from the vertex colour; blend uses its alpha; smoke = (colour, scale) adds slow drifting smoke where alpha says so"""
    m, n, l = L._mat(name); out = n["Material Output"]; n.remove(n["Principled BSDF"]); at = n.new("ShaderNodeAttribute"); at.attribute_name = "Col"; e = n.new("ShaderNodeEmission")
    if smoke:
        g = n.new("ShaderNodeNewGeometry"); mp = n.new("ShaderNodeMapping"); mp.name = "drift"; mp.inputs["Scale"].default_value = (1, 1, .55); t = n.new("ShaderNodeTexNoise"); t.noise_dimensions = "4D"; t.name = "smoke"; t.inputs["Scale"].default_value = smoke[1]; t.inputs["Detail"].default_value = 3; t.inputs["Distortion"].default_value = 1.4
        r = n.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position = .5; r.color_ramp.elements[0].color = (0, 0, 0, 1); r.color_ramp.elements[1].position = .78; r.color_ramp.elements[1].color = (*lin(smoke[0]), 1)
        mx = n.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "ADD"; ins = [q for q in mx.inputs if q.type == "RGBA"]; mx.inputs[0].default_value = 1; ml = n.new("ShaderNodeMix"); ml.data_type = "RGBA"; mi = [q for q in ml.inputs if q.type == "RGBA"]; mi[0].default_value = (0, 0, 0, 1)
        l.new(g.outputs["Position"], mp.inputs[0]); l.new(mp.outputs[0], t.inputs["Vector"]); l.new(t.outputs[0], r.inputs[0]); l.new(at.outputs["Alpha"], ml.inputs[0]); l.new(r.outputs[0], mi[1]); l.new(at.outputs["Color"], ins[0]); l.new([q for q in ml.outputs if q.type == "RGBA"][0], ins[1]); l.new([q for q in mx.outputs if q.type == "RGBA"][0], e.inputs[0])
    else: l.new(at.outputs["Color"], e.inputs[0])
    if blend:
        tr = n.new("ShaderNodeBsdfTransparent"); mi = n.new("ShaderNodeMixShader"); l.new(at.outputs["Alpha"], mi.inputs[0]); l.new(tr.outputs[0], mi.inputs[1]); l.new(e.outputs[0], mi.inputs[2]); l.new(mi.outputs[0], out.inputs[0]); m.surface_render_method = "BLENDED"; m.show_transparent_back = True
    else: l.new(e.outputs[0], out.inputs[0])
    return m
_M = {}
def shared(k):
    if k not in _M: _M[k] = dict(solid=lambda: vcol_mat("t25"), alpha=lambda: vcol_mat("t25a", True), wraith=lambda: vcol_mat("t25w", False, ("#a8234e", 2.3)), wraithb=lambda: vcol_mat("t25b", False, ("#2f6ad0", 3.0)), wraithg=lambda: vcol_mat("t25wg", False, ("#1f9a5a", 3.0)))[k]()
    return _M[k]


# ------------------------------------------------------------------ geometry helpers
def spline(p, closed=True, k=5):
    n = len(p); o = []; m_ = range(len(p[0]))
    for i in range(n if closed else n - 1):
        a, b, c, d = (p[(i + j) % n] for j in (-1, 0, 1, 2)) if closed else (p[max(i - 1, 0)], p[i], p[i + 1], p[min(i + 2, n - 1)])
        for q in range(k): t = q / k; o.append(tuple(.5 * (2 * b[m] + (c[m] - a[m]) * t + (2 * a[m] - 5 * b[m] + 4 * c[m] - d[m]) * t * t + (3 * b[m] - a[m] - 3 * c[m] + d[m]) * t ** 3) for m in m_))
    return o if closed else o + [tuple(p[-1])]
def area(p): return sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p))) / 2
def normals(p, closed=True):
    n = len(p); o = []
    for i in range(n):
        a = p[(i - 1) % n] if closed or i else p[0]; b = p[(i + 1) % n] if closed or i < n - 1 else p[-1]; dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or 1; o.append((dy / d, -dx / d))
    return o  # points outward for counter-clockwise outlines
def lerp2(a, b, t): return tuple(mix(x, y, t) for x, y in zip(a, b))


FRONT = [(0, 1.03), (.55, .92), (.92, .52), (1.0, .06), (.95, -.36), (.68, -.76), (.24, -1.0), (-.24, -1.0), (-.68, -.76), (-.95, -.36), (-1.0, .06), (-.92, .52), (-.55, .92)]
PROFILE = [(-.02, 1.04), (.48, .94), (.83, .6), (.89, .2), (.88, -.3), (.78, -.72), (.52, -.99), (.06, -.97), (-.46, -.74), (-.86, -.36), (-1.04, .08), (-.96, .56), (-.52, .93)]


class Toon:
    def __init__(s, nm, look, off=0):
        s.nm = nm; s.K = look; s.off = off or sum(map(ord, nm)); s.dark = look.get("dark"); s.objs = []
        for k, mat in (("o", look.get("mat", "solid")), ("a", "alpha")):
            me = bpy.data.meshes.new("t25_" + nm + k); me.materials.append(shared(mat)); o = bpy.data.objects.new("t25_" + nm + k, me); bpy.context.scene.collection.objects.link(o); o.visible_shadow = False; setattr(s, k, o); s.objs.append(o)
        me = bpy.data.meshes.new("t25g_" + nm); me.materials.append(shared("alpha")); s.g = bpy.data.objects.new("t25g_" + nm, me); bpy.context.scene.collection.objects.link(s.g); s.g.visible_shadow = False; s.objs.append(s.g); s.cs = .5; s.gz = 0
        s.mul = (1, 1, 1); s.sun = 1; s.rim = lin("#fff0c8"); s.rimk = .5; s.hw = [Vector(), Vector()]; s.headP = Vector(); s.F = []; s.R = random.Random(s.off); s.hands = [None, None]; s.trail = 0
    def light(s, mul=(1, 1, 1), sun=1, rim="#fff0c8", rimk=.5): s.mul, s.sun, s.rim, s.rimk = mul, sun, lin(rim), rimk

    # -------------------------------------------------------------- colour
    def col(s, c, k=1.):
        if s.dark and not (isinstance(c, str) and c.startswith("!")): c = s.dark["body"]
        if isinstance(c, str):
            raw = c.startswith("!"); c = lin(c.lstrip("!"))
            if raw: return tuple(x * k for x in c)
        return tuple(a * b * k for a, b in zip(c, (1, 1, 1) if s.dark else s.mul))
    SH = (.60, .52, .74)
    def shd(s, c): c = s.col(c); return c if s.dark else tuple(a * b for a, b in zip(c, s.SH))

    # -------------------------------------------------------------- drawing: x right, y up, z to the camera, metres from the feet
    def add(s, pts, z, cols, faces=None, alpha=None, front=0):
        if s.dark and alpha is None: z = [q * .02 + front for q in z] if isinstance(z, (list, tuple)) else z * .02 + front
        V, F, C = (s.av, s.af, s.ac) if alpha is not None else (s.v, s.f, s.c); i0 = len(V); n = len(pts); zz = z if isinstance(z, (list, tuple)) else [z] * n
        V.extend((x, y, w) for (x, y), w in zip(pts, zz)); one = not isinstance(cols[0], (tuple, list)); sm = 1. if (s.dark and s.smoky) else 0.
        for i in range(n): c = cols if one else cols[i]; C.append((c[0], c[1], c[2], (alpha if not isinstance(alpha, (list, tuple)) else alpha[i]) if alpha is not None else sm))
        for f in (faces or [tuple(range(n))]): F.append(tuple(i0 + q for q in f))
    def fill(s, pts, z, c, grad=.0, faces=None):
        """flat colour with a gentle vertical gradient: darker toward the bottom of the shape"""
        if grad: ys = [p[1] for p in pts]; lo, hi = min(ys), max(ys); cols = [tuple(v * (1 - grad * (1 - (p[1] - lo) / (hi - lo + 1e-6))) for v in c) for p in pts]
        else: cols = c
        s.add(pts, z, cols, faces)
    def ink(s, pts, z, w, closed=True, c=None, taper=False, outer=.8, a0=0, a1=0):
        """a line with weight: thicker on the shadow side; outer = share of the line that lies outside the shape"""
        if w <= 0: return
        n = len(pts); N = normals(pts, closed); ccw = area(pts) > 0 if closed else True; ic = s.col("!" + s.dark["rim"], s.dark.get("rk", 1)) if s.dark else (s.col(c) if c else s.col(s.K.get("ink", INK))); o = []; F = []; zz = z if isinstance(z, (list, tuple)) else [z] * n; Z = []
        for i, ((x, y), (nx, ny)) in enumerate(zip(pts, N)):
            if not ccw: nx, ny = -nx, -ny
            side = -(nx * .75 * s.sun + ny * .62) if closed else 0; q = w * (1 + .38 * side + .10 * math.sin(i * .9 + s.boil));
            if taper: q *= max(.08, math.sin(PI * (i + .5) / n)) ** .7
            o += [(x + nx * q * outer, y + ny * q * outer), (x - nx * q * (1 - outer), y - ny * q * (1 - outer))]; Z += [zz[i], zz[i]]
        for i in range(n if closed else n - 1): j = (i + 1) % n; F.append((2 * i, 2 * i + 1, 2 * j + 1, 2 * j))
        s.add(o, Z, ic, F, front=-.06 if s.dark else 0)
    LW = .0155
    def shape(s, pts, z, c, line=1., grad=.12, shade=0., rim=0., faces=None):
        """fill + outline; in a group the lines of all shapes go behind all fills, so only one silhouette line is left"""
        if s.grp is not None:
            g = s.grp; g[1] += 1; z = g[0] + .0045 + g[1] * .0004; iz = g[0]
        else: iz = z - .0009
        cc = s.col(c); s.fill(pts, z, cc, 0 if s.dark else grad, faces); s.ink(pts, iz, s.LW * line, outer=.94)
        if shade and not s.dark: s.crescent(pts, z + .0002, s.shd(c), shade)
        if rim and not s.dark and s.rimk > 0: s.crescent(pts, z + .00025, lerp2(cc, s.rim, .55 * s.rimk), rim, lit=True)
        return z
    def crescent(s, pts, z, c, w, lit=False):
        """a strip inside the outline on the side away from the light (or toward it when lit)"""
        n = len(pts); N = normals(pts); sg = 1 if area(pts) > 0 else -1; o = []; F = []
        for (x, y), (nx, ny) in zip(pts, N):
            k = -(nx * s.sun * .82 + ny * .57) * sg; k = -k if lit else k; q = w * ss((k - .05) / .75); o += [(x, y), (x - nx * sg * q, y - ny * sg * q)]
        for i in range(n):
            j = (i + 1) % n
            if math.dist(o[2 * i], o[2 * i + 1]) > 1e-4 or math.dist(o[2 * j], o[2 * j + 1]) > 1e-4: F.append((2 * i, 2 * j, 2 * j + 1, 2 * i + 1))
        if F: s.add(o, z, c, F)
    def group(s, z): s.grp = [z, 0]
    def end(s): s.grp = None
    def tube(s, P, R, z, c, line=1., shade=.42, rim=.16, cap0=False, cap1=True, k=6, open0=True, backz=None):
        """a limb with changing thickness through the points P; returns the centre line"""
        q = spline([(*p[:2], r) for p, r in zip(P, R)], False, k); C = [(a, b) for a, b, _ in q]; N = normals(C, False); Lf = [(x - nx * r, y - ny * r) for (x, y, r), (nx, ny) in zip(q, N)]; Rt = [(x + nx * r, y + ny * r) for (x, y, r), (nx, ny) in zip(q, N)]
        def capp(i, a, sg):
            x, y, r = q[i]; return [(x + r * math.cos(a + sg * t), y + r * math.sin(a + sg * t)) for t in (-PI * .32, -PI * .16, 0, PI * .16, PI * .32)]
        e = math.atan2(C[-1][1] - C[-2][1], C[-1][0] - C[-2][0]); b = math.atan2(C[0][1] - C[1][1], C[0][0] - C[1][0]); out = Rt + (capp(-1, e, 1) if cap1 else []) + Lf[::-1] + (capp(0, b, 1) if cap0 else [])
        if s.grp is not None: g = s.grp; g[1] += 1; z = g[0] + .0045 + g[1] * .0004; iz = g[0]
        else: iz = z - .0009
        cc = s.col(c); s.fill(out, z, cc, 0 if s.dark else .08); m = len(Rt) + (5 if cap1 else 0) + len(Lf); s.ink(out[:m] if open0 else out, iz, s.LW * line, closed=not open0, outer=.94) if s.grp is None else s.ink(out, iz, s.LW * line, outer=.94)
        if backz is not None and s.grp is None:  # this line lies deeper than the limb: slide it along the camera ray so both stay on top of each other from any camera height
            m_ = q[len(q) // 2]; ray = (s.O + (s.r * m_[0] + Vector((0, 0, m_[1])) + s.cc * z) * s.k) - s.camw; dn = max(abs(ray.dot(s.cc)), .2); dz = z - backz; ox, oy = ray.dot(s.r) / dn * dz, ray.z / dn * dz; s.ink([(x + ox, y + oy) for x, y in out], backz, s.LW * line, outer=.94)
        if len(P) > 2: u = Vector((P[len(P) // 2][0] - P[0][0], P[len(P) // 2][1] - P[0][1])); w = Vector((P[-1][0] - P[len(P) // 2][0], P[-1][1] - P[len(P) // 2][1])); rim = 0 if u.length < 1e-4 or w.length < 1e-4 or u.normalized().dot(w.normalized()) < .5 else rim
        if shade and not s.dark:
            o, F = [], []; mid = C[len(C) // 2]; d = normals([C[0], mid, C[-1]], False)[1]; sg = 1 if d[0] * s.sun * .82 + d[1] * .57 < 0 else -1
            for i, ((x, y, r), (nx, ny)) in enumerate(zip(q, N)): t = math.sin(PI * clamp((i + 1.5) / (len(q) + 1))) ** .5; o += [(x + nx * r * sg, y + ny * r * sg), (x + nx * r * sg * (1 - shade * 1.5 * t), y + ny * r * sg * (1 - shade * 1.5 * t))]
            F = [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(len(q) - 1)]; s.add(o, z + .0002, s.shd(c), F)
            if s.rimk > 0: o = []; [o.extend([(x - nx * r * sg, y - ny * r * sg), (x - nx * r * sg * (1 - rim * 1.3 * math.sin(PI * i / (len(q) - 1))), y - ny * r * sg * (1 - rim * 1.3 * math.sin(PI * i / (len(q) - 1))))]) for i, ((x, y, r), (nx, ny)) in enumerate(zip(q, N))]; s.add(o, z + .00025, lerp2(cc, s.rim, .5 * s.rimk), F)
        return C
    def disc(s, x, y, z, rx, ry, c, line=0, rot=0, n=22, **k):
        co, si = math.cos(rot), math.sin(rot); p = [(x + rx * math.cos(a) * co - ry * math.sin(a) * si, y + rx * math.cos(a) * si + ry * math.sin(a) * co) for a in (2 * PI * i / n for i in range(n))]
        if line: s.shape(p, z, c, line, **k)
        else: s.add(p, z, s.col(c) if isinstance(c, str) else c)
    def soft(s, x, y, z, rx, ry, c, a, n=28):
        """soft-edged blob on the alpha mesh"""
        p = [(x, y)] + [(x + rx * q * math.cos(2 * PI * i / n), y + ry * q * math.sin(2 * PI * i / n)) for q in (.5, 1) for i in range(n)]; al = [a] + [a * .72] * n + [0] * n; F = [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)] + [(1 + i, 1 + n + i, 1 + n + (i + 1) % n, 1 + (i + 1) % n) for i in range(n)]; s.add(p, z, c, F, al)

    # -------------------------------------------------------------- secondary motion for the whole shot
    def prep(s, frames, wind=(.25, 0)):
        """frames: [(root, pose)].  Bakes squash, hair lag, cloth lag and the scarf chain by simulating the shot once from its start."""
        s.F = frames; s.sim = []; N = len(frames); H = []; B = []
        for root, p in frames:
            up = Vector((math.sin(p.get("lean", 0)), math.sin(p.get("side", 0)), math.cos(p.get("lean", 0)))); hip = Vector(p["hip"]); H.append(root @ (hip + up * .95)); B.append(root @ (hip + up * .45))
        k = max(.05, frames[0][0].to_scale().x)
        def lag(P, w, z):  # a point on a spring behind the body
            x, v, o = P[0].copy(), Vector(), []
            for q in P:
                for _ in range(4): v += (w * w * (q - x) - 2 * z * w * v) / 120; x += v / 120
                o.append((x - q) / k)
            return o
        hh, cl = lag(H, 17, .42), lag(B, 11, .5); sq, vq = 0., 0.; pz = None; pv = 0.; SQ = []
        for q in H:
            z = q.z / k; v = 0 if pz is None else (z - pz) * 30; ac = clamp((v - pv) * 30, -60, 60); pz, pv = z, v
            for _ in range(4): vq += (-26 * 26 * sq - 2 * .42 * 26 * vq - ac * 1.15) / 120; sq += vq / 120
            SQ.append(clamp(sq + .018 * abs(v), -.13, .13))
        # scarf: a hanging chain of six points, pulled by the neck, with a little wind
        seg = .098 * k; ch = [H[0] + Vector((-.1 * k, 0, -.12 * k - i * seg)) for i in range(6)]; old = [c.copy() for c in ch]; CH = []; wd = Vector((wind[0], wind[1], 0))
        def anchor(i): root, p = frames[i]; up = Vector((math.sin(p.get("lean", 0)), math.sin(p.get("side", 0)), math.cos(p.get("lean", 0)))); return root @ (Vector(p["hip"]) + up * .47 + Vector((-.13, 0, 0)))
        for i in [0] * 24 + list(range(N)):
            A = anchor(i); t = len(CH)
            for _ in range(3):
                for j in range(1, 6): v = (ch[j] - old[j]) * .93; old[j] = ch[j].copy(); ch[j] = ch[j] + v + (Vector((0, 0, -9.8 * .55 * k)) + wd * k * (4.2 + 2.6 * math.sin(t * .21 + j * .8))) / 90 ** 2 * 1.0
                ch[0] = A.copy()
                for _ in range(5):
                    for j in range(1, 6): d = ch[j] - ch[j - 1]; ln = d.length or 1e-6; e = d * ((ln - seg) / ln); (ch.__setitem__(j, ch[j] - e) if j == 1 else (ch.__setitem__(j, ch[j] - e * .6), ch.__setitem__(j - 1, ch[j - 1] + e * .4)))
            CH.append([c.copy() for c in ch])
        CH = CH[24:]; s.sim = [dict(h=hh[i], c=cl[i], sq=SQ[i], ch=CH[i]) for i in range(N)]
        s.blink = []; r = random.Random(s.off + N); q = r.uniform(.3, 2.2) * 30  # seeded by the shot, never by what was rendered before: parallel workers must agree
        while q < N + 90: s.blink.append(q); q += r.uniform(1.6, 4.4) * 30 if r.random() > .12 else 9
    def lid(s, i):
        """natural blink: fast down, a short hold, slower up"""
        for b in s.blink:
            d = i - b
            if 0 <= d < 8: B = [.7, 1, .85, .4, .1, 0, 0, 0, 0]; return mix(B[int(d)], B[int(d) + 1], d - int(d))
        return 0

    # -------------------------------------------------------------- one frame
    def at(s, i):
        i = clamp(i, 0, len(s.F) - 1); a = int(i); b = min(a + 1, len(s.F) - 1); t = i - a; (r0, p0), (r1, p1) = s.F[a], s.F[b]; m0, m1 = s.sim[a], s.sim[b]
        if t < 1e-4: return r0, p0, m0
        def mx(x, y): return mix(x, y, t) if isinstance(x, (int, float)) else type(x)(mx(q, w) for q, w in zip(x, y)) if isinstance(x, (list, tuple)) else x
        return r0.lerp(r1, t), {k: (mx(v, p1[k]) if k in p1 else v) for k, v in p0.items()}, dict(h=m0["h"].lerp(m1["h"], t), c=m0["c"].lerp(m1["c"], t), sq=mix(m0["sq"], m1["sq"], t), ch=[x.lerp(y, t) for x, y in zip(m0["ch"], m1["ch"])])
    def start(s, i, cam, tgt):
        s.v, s.f, s.c, s.av, s.af, s.ac = [], [], [], [], [], []; s.camw = Vector(cam); s.soles = [None, None]; s.grp = None; s.smoky = True; s.i = i; s.boil = (int(i) // 5) % 4 * 1.7; root, p, m = s.at(i); O = root.translation.copy(); k = root.to_scale().x
        vd = (tgt - cam).normalized(); c = Vector((cam.x - O.x, cam.y - O.y, 0)).normalized(); c = Vector((-vd.x, -vd.y, 0)).normalized().lerp(c, .5).normalized() if abs(vd.z) < .97 else c; r = Vector((-c.y, c.x, 0)); s.O, s.k, s.r, s.cc = O, k, r, c; s.root, s.p, s.m = root, p, m; return root, p, m
    def S2(s, P): q = P - s.O; return (q.dot(s.r) / s.k, q.z / s.k, q.dot(s.cc) / s.k)
    def V2(s, v): return (v.dot(s.r), v.z)
    def build(s, warp=None):
        """write the meshes; warp(x, y, z) -> (x, y, z) may bend the finished drawing"""
        O, k, r, c = s.O, s.k, s.r, s.cc; u = Vector((0, 0, 1)); sq = s.m["sq"] if not s.dark else 0
        for o, V, F, C in ((s.o, s.v, s.f, s.c), (s.a, s.av, s.af, s.ac)):
            if warp: V = [warp(*q) for q in V]
            fy, fx = 1 + sq, 1 - sq * .55; me = o.data; me.clear_geometry()
            if not V: continue
            me.from_pydata([tuple(O + (r * (x * fx) + u * (y * fy) + c * z) * k) for x, y, z in V], [], F); at = me.color_attributes.get("Col") or me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", [q for w in C for q in w]); me.update()

    def joints(s):
        root, p, m = s.root, s.p, s.m; K = s.K; W = lambda v: root @ Vector(v); lean, side = p.get("lean", 0) + K.get("lean", 0), p.get("side", 0); up = Vector((math.sin(lean), math.sin(side), math.cos(lean))).normalized(); hip = Vector(p["hip"]); neck = hip + up * .5; tw = Quaternion((0, 0, 1), p.get("tw", 0)); sh, hw = K.get("sh", .215), K.get("hw", .1); legs, arms = [], []; a1, a2 = K.get('al', (.31, .30)); rc = K.get('reach', 1.)
        for i, sy in enumerate((1, -1)):
            a = hip + Vector((0, sy * hw, -.03)); kn, e = ik(a, Vector(p["feet"][i]) + Vector((0, 0, .1)), .42, .4, Vector((1, sy * .12, .1))); legs.append([s.S2(W(q)) for q in (a, kn, e)])
            a = neck + tw @ Vector((0, sy * sh, -.06)); eb = p["el"][i] if p.get("el") else (-.7, .7, -.3); kn, e = ik(a, (Vector(p["hands"][i]) - a) * rc + a, a1, a2, Vector((eb[0], sy * eb[1], eb[2]))); arms.append([s.S2(W(q)) for q in (a, kn, e)]); s.hw[i] = W(e)
        R3 = root.to_3x3().normalized(); fw = (R3 @ Vector((1, 0, 0))).normalized(); hd = (R3 @ (Quaternion((0, 0, 1), p.get("yaw", 0)) @ Vector((1, 0, 0)))).normalized(); s.th = math.atan2(hd.dot(s.r), hd.dot(s.cc)); q = abs(s.th)  # actors cheat to the camera: a head a little past profile would lose its eyes
        if q > 1.28 and not s.K.get('kind') == 'beast': q = 1.28 if q < 2.10 else mix(1.28, 2.45, (q - 2.10) / .35) if q < 2.45 else q; s.th = math.copysign(q, s.th)
        s.fx, s.fz = fw.dot(s.r), fw.dot(s.cc)
        s.Hp, s.Np = s.S2(W(hip)), s.S2(W(neck)); s.headP = W(neck + up * .36); s.up3 = up; s.legs, s.arms = legs, arms; s.neckW = W(neck); s.R3 = R3

    def hand(s, i, z):
        """a cartoon hand: palm, thumb and three fingers"""
        a = s.arms[i]; h, g = a[2], a[1]; d = math.atan2(h[1] - g[1], h[0] - g[0]); P = s.p.get("hp"); kind = (P[i] if P else None) or s.hands[i] or "relax"; c = s.K.get("glove") or s.K["skin"]; m = (1 if (h[0] - s.Np[0]) >= 0 else -1) * (1 if abs(math.sin(d)) < .95 else 1); q = s.K.get("hs", 1.)
        X = lambda f, o: (h[0] + (math.cos(d) * f - math.sin(d) * o * m) * q, h[1] + (math.sin(d) * f + math.cos(d) * o * m) * q); s.group(z); LN = .85
        def fing(b, t, r=.022, bend=0): s.tube([X(*b), X((b[0] + t[0]) / 2, (b[1] + t[1]) / 2 + bend), X(*t)], [r * 1.05 * q, r * q, r * .85 * q], z, c, LN, shade=.3, rim=0, k=3)
        if kind == "fist":
            fing((.02, .05), (.085, .045), .026, .03); s.shape(spline([X(-.045, .045), X(.02, .078), X(.085, .066), X(.108, .012), X(.092, -.05), X(.03, -.07), X(-.045, -.045)], True, 4), z, c, LN, shade=.03); s.end()
            if not s.dark: [s.ink([X(.104 - abs(o) * .14, o + .012), X(.07, o + .006)], z + .012, .0052, False, taper=True) for o in (-.028, .0, .028)]
            return
        if kind == "claw": F = [((.06, -.05), (.2, -.10), .03), ((.075, -.012), (.24, -.03), .032), ((.07, .03), (.22, .05), .03), ((.0, .06), (.10, .15), .028)]; [s.shape(spline([X(b[0], b[1] - r), X(*lerp2(b, t, .55)), X(*t), X(*lerp2((b[0], b[1] + r), t, .5)), X(b[0], b[1] + r)], True, 3), z, c, LN) for b, t, r in F]; s.disc(*X(.03, 0), z, .085 * q, .08 * q, c, LN); s.end(); return
        s.shape(spline([X(-.05, .038), X(.02, .056), X(.078, .05), X(.088, 0), X(.078, -.05), X(.02, -.054), X(-.05, -.038)], True, 4), z, c, LN, shade=.022)
        if kind == "open": [fing(b, t) for b, t in (((.07, .036), (.158, .062)), ((.08, .004), (.178, .008)), ((.072, -.034), (.155, -.056)))]; fing((.0, .045), (.062, .118), .023, .008)
        elif kind == "point": fing((.075, .034), (.19, .04), .021); fing((.06, .0), (.098, -.004), .026, -.005); fing((.055, -.034), (.09, -.036), .024, -.004); fing((.0, .046), (.06, .074), .022, .012)
        elif kind == "grip": [fing(b, t, .023, .022) for b, t in (((.06, .036), (.102, .0)), ((.066, .008), (.106, -.024)), ((.06, -.022), (.098, -.05)))]; fing((.0, .044), (.075, .06), .022, .016)
        else: [fing(b, t, .0215, .008) for b, t in (((.066, .032), (.128, .022)), ((.074, .002), (.138, -.010)), ((.066, -.03), (.122, -.044)))]; fing((-.005, .04), (.052, .074), .021, .01)
        s.end()

    def shoe(s, i, z):
        e = s.legs[i][2]; p = s.p; d = (s.R3 @ (Quaternion((0, 0, 1), p.get("fy", (0, 0))[i]) @ Vector((1, 0, 0)))).normalized(); dx = d.dot(s.r); dz = d.dot(s.cc); tilt = p.get("toe", (0, 0))[i] * dx; ln = .098 + .082 * abs(dx); cx, cy = e[0] + dx * .068, e[1] - .035; co, si = math.cos(-tilt), math.sin(-tilt); m = 1 if dx >= 0 else -1; fr = clamp(dz) * (1 - abs(dx))
        T = lambda x, y: (cx + x * m * co - y * si, cy + x * m * si + y * co); c, so = s.K["shoe"], s.K.get("sole", "#2a1c1c"); s.soles[i] = (cx, z, ln); s.group(z)
        s.shape(spline([T(-ln, -.03), T(-ln * .96, .06), T(-ln * .5, .125), T(ln * .02, .115), T(ln * .5, .058 + .03 * fr), T(ln * .98, .02 + .02 * fr), T(ln * 1.04, -.032)], True, 4), z, c, 1, shade=.03, rim=.014); s.shape([T(-ln * 1.02, -.064), T(-ln * 1.02, -.034), T(ln * 1.06, -.034), T(ln * 1.05, -.064)], z, so, 1, 0); s.end()
        if not s.dark: [s.ink([T(ln * q, .098 - q * .06), T(ln * (q + .16), .052 - q * .03)], z + .012, .0065, False, "#f0e2c8") for q in (-.05, .16)] if abs(dx) > .35 else [s.ink([T(-.03, .05 + q), T(.03, .05 + q)], z + .012, .006, False, "#f0e2c8") for q in (0, .024)]

    def draw_legs(s):
        K = s.K; r = K.get("leg", .092)
        for i in sorted((0, 1), key=lambda q: s.legs[q][1][2] + s.legs[q][2][2]):
            a, b, e = s.legs[i]; zz = e[2] * .7 + b[2] * .3; hz = (s.Hp[2] + s.Np[2]) / 2 - .035; zz = min(zz, hz) if b[2] - s.Hp[2] < .24 else zz; s.shoe(i, zz - .014); s.tube([a, lerp2(a, b, .5), b, lerp2(b, e, .5), (e[0], e[1] + .035)], [r * 1.12, r * 1.05, r * .86, r * .8, r * .82], zz + .012, K["pants"], 1, .36, .12, cap1=False)
            if not s.dark: # knee fold and a turned-up cuff
                dx, dy = e[0] - b[0], e[1] - b[1]; ln = math.hypot(dx, dy) or 1; nx, ny = -dy / ln, dx / ln; c0 = (e[0] - dx / ln * .035, e[1] - dy / ln * .035 + .035); w = r * .92; s.shape(spline([(c0[0] + nx * w, c0[1] + ny * w), (c0[0] - nx * w, c0[1] - ny * w), (c0[0] - nx * w * 1.02 + dx / ln * .05, c0[1] - ny * w * 1.02 + dy / ln * .05), (c0[0] + nx * w * 1.02 + dx / ln * .05, c0[1] + ny * w * 1.02 + dy / ln * .05)], True, 2), zz + .02, K.get("cuff", K["pants"]), .8, .1, shade=.02)
                s.ink([(b[0] - r * .55, b[1] + .012), (b[0] - r * .05, b[1] - .012), (b[0] + r * .4, b[1] + .004)], zz + .021, .0055, False, taper=True)

    def torso_axis(s):
        H, N = s.Hp, s.Np; ax = Vector((N[0] - H[0], N[1] - H[1])); ln = ax.length or 1e-3; ax /= ln
        if ln < .2: ax = Vector((0, 1)) if abs(ax.y) < .2 and ln < .08 else ax; ln = max(ln, .2)
        pv = Vector((-ax.y, ax.x)); return ln, (lambda a, b: (H[0] + ax.x * a + pv.x * b, H[1] + ax.y * a + pv.y * b)), ax
    def draw_torso(s):
        K = s.K; ln, B, ax = s.torso_axis(); s.ax = ax; fz, fx = s.fz, s.fx; q = abs(fz); wd = mix(K.get("deep", .74), 1, q ** .8); z = (s.Hp[2] + s.Np[2]) / 2; s.tz = z; w1, w2, wm = K.get("w1", .205) * wd, K.get("w2", .185) * wd, K.get("wm", .172) * wd; bl = fx * .035 * (1 - q)  # chest forward in profile
        cl = s.V2(s.m["c"]); flare = K.get("flare", 0); top = K["top"]; br = 1 + .012 * math.sin(s.i / 30 * 2.7 + s.off)
        up = [B(ln + .005, -w1 * .42), B(ln - .035, -w1 * .93), B(ln * .62, -w1 * .98 * br - bl), B(ln * .28, -wm), B(-.03, -w2)]; dn = [B(-.03, w2), B(ln * .28, wm), B(ln * .62, w1 * .98 * br - bl), B(ln - .035, w1 * .93), B(ln + .005, w1 * .42)]
        if flare: # a coat that swings behind the hips
            sw = clamp(cl[0], -.3, .3) * .8; hy = -flare; hem = [B(-.03 + 0, 0)]; f2 = w2 * K.get("fw", 1.55); lift = clamp(cl[1], -.12, .2) * .4; base = s.Hp
            hem = [(base[0] - f2 * mix(.8, 1, q) + sw, base[1] + hy + .03 + lift), (base[0] - f2 * .4 + sw, base[1] + hy - .006 + lift), (base[0] + f2 * .4 + sw, base[1] + hy - .006 + lift), (base[0] + f2 * mix(.8, 1, q) + sw, base[1] + hy + .03 + lift)]
            # keep the winding whatever way the body leans
            left = B(0, w2)[0] < B(0, -w2)[0]; pts = up + (hem[::-1] if left else hem) + dn
        else: pts = up + [B(-.095, -w2 * .97), B(-.095, w2 * .97)] + dn
        s.shape(spline(pts, True, 4), z, top, 1, .16, shade=.06, rim=.02); s.B, s.ln, s.wd, s.w1, s.w2, s.wm = B, ln, wd, w1, w2, wm
        if s.dark: return
        I = lambda p, w=.006, c=None, t=False: s.ink(spline(p, False, 4) if len(p) > 2 else p, z + .006, w, False, c, t); sx = -fx * .12 * (1 if ax.y > 0 else -1); kind = K["kind"]
        if kind == "hero":  # knitted jumper, ribbed hem, a satchel strap
            s.shape([B(-.095, -w2 * .97), B(-.03, -w2), B(-.03, w2), B(-.095, w2 * .97)], z + .003, K["trim"], .7, .1, shade=.03); [I([B(-.088, w2 * t), B(-.038, w2 * t)], .0035, "#a89c86") for t in (-.72, -.45, -.18, .1, .38, .66)]
            if fz > -.25: [I([B(ln * .5 - .012, w1 * t), B(ln * .5 + .022, w1 * (t + .11)), B(ln * .5 - .012, w1 * (t + .22))], .006, "#c4623a") for t in (-.88, -.66, -.44, -.22, 0, .22, .44, .66)]
            if not K.get("bag", 1): return
            a, b = (B(ln * .97, w1 * .72), B(-.04, -w2 * .82)) if fz > 0 else (B(ln * .97, -w1 * .72), B(-.04, w2 * .82)); d = Vector((b[0] - a[0], b[1] - a[1])).normalized() * .024; s.shape([(a[0] - d.y, a[1] + d.x), (a[0] + d.y, a[1] - d.x), (b[0] + d.y, b[1] - d.x), (b[0] - d.y, b[1] + d.x)], z + .009, "#8a5230", .7, .1)
            bx, by = B(-.1, -w2 * .95 if fz > 0 else w2 * .95); s.shape(spline([(bx - .075, by + .05), (bx + .075, by + .05), (bx + .085, by - .06), (bx - .085, by - .06)], True, 3), z + (.03 if fz > -.6 else -.02), "#a5653a", .9, .2, shade=.03); s.ink([(bx - .07, by + .0), (bx + .07, by + .0)], z + .045 if fz > -.6 else z - .01, .006, False)
        elif kind == "sister":  # red coat, belt, two rows of buttons, a pale collar
            s.shape([B(-.005, -w2 * 1.0), B(.045, -wm * 1.05), B(.045, wm * 1.05), B(-.005, w2 * 1.0)], z + .004, K["trim"], .75, .1, shade=.02)
            if fz > .1: [s.disc(*B(ln * t, sx + e * .055), z + .006, .017, .017, K["trim"], .5) for t in (.36, .62) for e in (-1, 1)]; I([B(-.03, sx), (B(-.03, sx)[0] + clamp(cl[0], -.3, .3) * .7, s.Hp[1] - flare + .02)], .0065)
            if fz > -.2: s.shape(spline([B(ln * .94, w1 * .72), B(ln * .74, sx + .07), B(ln * .8, sx), B(ln * .74, sx - .07), B(ln * .94, -w1 * .72), B(ln + .04, -.05), B(ln + .04, .05)], True, 3), z + .011, "#fff0dc", .8, .08, shade=.02)
            else: s.shape(spline([B(ln * .98, w1 * .8), B(ln * .62, w1 * .62), B(ln * .48, 0), B(ln * .62, -w1 * .62), B(ln * .98, -w1 * .8)], True, 4), z + .02, top, .9, .1, shade=.05)
        elif kind == "magnus":  # long coat, gold waistcoat, high collar
            if fz > .1: s.shape(spline([B(ln * .93, sx + .06), B(ln * .4, sx + .075), B(-.06, sx + .055), B(-.1, sx), B(-.06, sx - .055), B(ln * .4, sx - .075), B(ln * .93, sx - .06)], True, 3), z + .004, "#c8932c", .8, .25, shade=.03); [s.disc(*B(ln * t, sx), z + .008, .012, .012, "#fff0b0", .4) for t in (.12, .34, .56)]; s.shape(spline([B(ln * .95, sx + .05), B(ln * .7, sx), B(ln * .95, sx - .05), B(ln + .02, sx)], True, 3), z + .009, "#f0e6ff", .6)
        else:  # townspeople: waistcoat or apron
            if fz > .1: s.shape(spline([B(ln * .9, sx + .07), B(ln * .5, sx + .05), B(-.05, sx + .06), B(-.05, sx - .06), B(ln * .5, sx - .05), B(ln * .9, sx - .07)], True, 3), z + .004, K["trim"], .7, .1); I([B(ln * .8, sx), B(0, sx)], .004)
    def draw_cape(s):
        K = s.K
        if not K.get("cape"): return
        ln, B = s.ln, s.B; w1, fz = s.w1, s.fz; cl = s.V2(s.m["c"]); sw = clamp(cl[0], -.55, .55); up = clamp(cl[1], -.1, .3) * .6; f = s.i; W = lambda q: .022 * math.sin(f * .13 + q * 1.9); H = s.Hp; bz = s.tz + (-.17 if fz > -.2 else .05); lo = max(.10, .12) - 0
        L_, R_ = B(ln + .02, w1 * .88), B(ln + .02, -w1 * .88); (L_, R_) = (L_, R_) if L_[0] < R_[0] else (R_, L_); m = (H[0], H[1] * .5)
        pts = [L_, (L_[0] - .10 + sw * .25, H[1] + .1), (H[0] - .36 + sw * .7, .42 + up * .5), (H[0] - .42 + sw + W(0), lo + up), (H[0] - .27 + sw + W(1), lo + .05 + up), (H[0] - .12 + sw + W(2), lo - .02 + up), (H[0] + .05 + sw + W(3), lo + .05 + up), (H[0] + .24 + sw + W(4), lo - .01 + up), (H[0] + .42 + sw + W(5), lo + .04 + up), (H[0] + .36 + sw * .7, .42 + up * .5), (R_[0] + .10 + sw * .25, H[1] + .1), R_]
        s.shape(spline(pts, True, 5), bz, K["cape"] if fz < -.2 else K.get("lining", K["cape"]), 1.1, .3, shade=.09, rim=.02)
        if not s.dark: [s.ink(spline([(H[0] + q * .5, H[1] + .15), (H[0] + q + sw * .55, .5), (H[0] + q * 1.25 + sw + W(i), lo + .09 + up)], False, 5), bz + .004, .008, False, taper=True) for i, q in enumerate((-.24, -.08, .1, .26))]
    def draw_collar(s):
        K = s.K; B, ln, w1 = s.B, s.ln, s.w1; z = s.tz
        if K.get("cape"):
            f = s.fz > -.2
            for q in (1, -1): s.shape(spline([B(ln * .86, q * w1 * .25), B(ln * .8, q * w1 * 1.02), B(ln + .20, q * w1 * 1.05), B(ln + .08, q * w1 * .45)], True, 4), z + (.035 if f else -.03), K["cape"], .9, .2, shade=.03)
            if f: s.disc(*B(ln * .82, 0), z + .055, .03, .03, "#ffd34a", .8); s.disc(*B(ln * .82, 0), z + .06, .014, .014, "#e23a4a")
        if K.get("scarf"):
            ch = [s.S2(q) for q in s.m["ch"]]; back = s.fz > .1; zz = z - .04 if back else z + .06; P = [(a, b) for a, b, _ in ch]; s.tube(P, [.045, .055, .06, .062, .058, .05], zz, K["scarf"], 1, .4, .14, cap1=False, k=4)
            if not s.dark:
                (x0, y0), (x1, y1) = P[-2], P[-1]; d = Vector((x1 - x0, y1 - y0)).normalized(); [s.tube([(x1 - d.y * o, y1 + d.x * o), (x1 - d.y * o * 1.2 + d.x * .05, y1 + d.x * o * 1.2 + d.y * .05)], [.013, .006], zz + .004, K["scarf"], .6, 0, 0, k=2) for o in (-.036, -.012, .012, .036)]; e = P[3]; f = P[4]; dd = Vector((f[0] - e[0], f[1] - e[1])).normalized(); s.ink([(e[0] - dd.y * .056, e[1] + dd.x * .056), (e[0] + dd.y * .056, e[1] - dd.x * .056)], zz + .004, .012, False, "#d9702c")
            s.group(z + .042); s.shape(spline([B(ln - .045, .155 * s.wd), B(ln + .055, .17 * s.wd), B(ln + .105, .06), B(ln + .1, -.08), B(ln + .055, -.17 * s.wd), B(ln - .045, -.155 * s.wd), B(ln - .1, -.03)], True, 4), z, K["scarf"], 1, .2, shade=.035, rim=.012); s.end()
            if not s.dark: s.ink(spline([B(ln + .055, .14 * s.wd), B(ln + .01, 0), B(ln + .045, -.15 * s.wd)], False, 4), z + .06, .007, False, taper=True); s.ink(spline([B(ln + .0, .13 * s.wd), B(ln - .045, .02), B(ln - .015, -.11 * s.wd)], False, 4), z + .06, .006, False, taper=True)
    def draw_arm(s, i):
        K = s.K; a, b, e = s.arms[i]; dep = (b[2] + e[2]) / 2 - s.tz; front = dep > -.05 or abs(e[0] - s.Hp[0]) > .28; z = (s.tz + .075 if front else s.tz - .09) + clamp(dep, -.5, .8) * (.35 if front else .1); z = max(z, e[2] * .85 + .02) if front and e[2] > s.tz + .2 else z; r = K.get("arm", .062); sl = K.get("sleeve", .94); w = lerp2(b, e, sl); z = min(z, s.tz - .12) if K.get('cape') and s.fz < -.2 and e[1] < s.Np[1] - .1 else z; s.az = z
        s.hand(i, z + .012 if K.get("cuffover", 1) == 0 else z - .004); s.tube([a, lerp2(a, b, .55), b, lerp2(b, e, .5), w], [r * 1.22, r * 1.12, r * .95, r * .95, r * 1.02], z + .008, K["top"], 1, .4, .14, cap1=False, cap0=True, backz=s.tz - .02)
        if s.dark: return
        dx, dy = e[0] - b[0], e[1] - b[1]; q = math.hypot(dx, dy) or 1; dx, dy = dx / q, dy / q; c = K.get("trim", K["top"]); W2 = r * 1.12; s.shape(spline([(w[0] - dy * W2 - dx * .03, w[1] + dx * W2 - dy * .03), (w[0] + dy * W2 - dx * .03, w[1] - dx * W2 - dy * .03), (w[0] + dy * W2 + dx * .022, w[1] - dx * W2 + dy * .022), (w[0] - dy * W2 + dx * .022, w[1] + dx * W2 + dy * .022)], True, 2), z + .016, c, .85, .1, shade=.018)
        v = Vector((a[0] - b[0], a[1] - b[1])).normalized() + Vector((dx, dy)); (v.length > .35) and s.ink([(b[0] + v.x * .012, b[1] + v.y * .012), (b[0] + v.x * .05, b[1] + v.y * .05)], z + .017, .0062, False, taper=True)

    # -------------------------------------------------------------- head
    def draw_head(s):
        K, p, th = s.K, s.p, s.th; ax = s.ax; N = s.Np; hs = K.get("head", 1.); R, RY = .318 * hs * K.get("hx", 1), .330 * hs * K.get("hy", 1); roll = math.atan2(-ax.x, ax.y) * .5 + p.get("tilt", 0); hh = s.V2(s.m["h"]); nod = p.get("nod", 0) + K.get("nod", 0); fw = s.fx * (.05 + .10 * max(0, nod)); cx, cy = N[0] + ax.x * (.10 + RY * .8) + fw, N[1] + ax.y * (.10 + RY * .8); co, si = math.cos(roll), math.sin(roll); z = N[2] + .13; s.hz = z; cn, sn = math.cos(nod), math.sin(nod); sT, cT = math.sin(th), math.cos(th)
        Q = lambda x, y: (cx + x * co - y * si, cy + x * si + y * co); PL = lambda pts: [Q(*q) for q in pts]; s.Q = Q; s.hc = (cx, cy)
        def SP(az, el, r=1.):
            """a point on the skull -> x, y, depth (1 = toward the camera)"""
            f, l, u = math.cos(az) * math.cos(el), math.sin(az) * math.cos(el), math.sin(el); f, u = f * cn + u * sn, u * cn - f * sn; return (f * sT + l * cT) * R * r, u * RY * r, f * cT - l * sT
        m = ss(abs(sT)) ** .9; pr = PROFILE if sT >= 0 else [(-x, y) for x, y in [PROFILE[0]] + PROFILE[:0:-1]]; out = [(mix(a[0], b[0], m) * R, mix(a[1], b[1], m) * RY) for a, b in zip(FRONT, pr)]; jaw = K.get("jaw", 1.); out = [(x * (1 if y > -.1 else mix(1, jaw, clamp((-y / RY - .1) / .6))), y) for x, y in out]; out = spline(out, True, 4)[::-1]; s.hout = out
        # neck
        s.tube([(N[0] - ax.x * .04, N[1] - ax.y * .04), Q(-sT * .05, -RY * .75)], [.072 * K.get("neck", 1), .078 * K.get("neck", 1)], s.tz + .02, K["skin"], 1, .5, 0, cap1=False, k=3); back = cT < -.12
        # hair behind, then ears, skull, face, hair in front
        s.hair(PL, Q, SP, z, back, hh, True)
        for sg in (-1, 1):
            x, y, d = SP(sg * 1.52, -.06, 1.01)
            if K.get("ears", 1) and (d > -.05 or abs(cT) > .5): e = .034 + .022 * clamp(d); s.disc(*Q(x, y), z + (.004 if d > .3 else -.006), e, .058, K["skin"], 1, roll, shade=.014); (d > .3 and not s.dark) and s.ink(PL([(x - .008, y + .024), (x + .012, y + .004), (x - .002, y - .022)]), z + .012, .0055, False, taper=True)
        hp = PL(out); s.shape(hp, z, K["skin"], 1.1, .05, shade=.075 * hs, rim=.018)
        if not back or s.dark: s.face(PL, Q, SP, z, sT, cT, R, RY, roll, back)
        s.hair(PL, Q, SP, z, back, hh, False)
    def face(s, PL, Q, SP, z, sT, cT, R, RY, roll, back):
        K, p = s.K, s.p; br, op, wide = p.get("brow", 0), p.get("open", 0), p.get("wide", 1); smile = p.get("smile", 0); bl = s.lid(s.i) * clamp((1.18 - wide) * 8) if wide > .35 else 0; es = K.get("eye", 1.); D = s.dark; sk = K["skin"]
        if back: return
        if not D:
            x, y, d = SP(0, -.34, 1.); w = clamp(cT + .4)
            for sg in (-1, 1): bx, by, bd = SP(sg * .62, -.36, .97); (bd > .25) and s.soft(*Q(bx, by), z + .0035, .062 * clamp(bd + .2), .034, s.col("#ff7a6a"), .30 + .25 * smile)
        for sg in (-1, 1):
            x, y, d = SP(sg * .40, -.04, 1.)
            if d < .14: continue
            q = clamp(d * 1.12, .0, 1.) ** .85; w = .082 * es * q; h = .096 * es * clamp(wide, .7, 1.32) * K.get("eyeh", 1); ang = -br * .36 if br < 0 else 0; sad = max(0, br); inn = -sg  # inn: direction of the nose on screen
            lid = clamp(max(bl, .07 if wide < 1.1 else 0, 1 - wide / .95 if wide < .95 else 0, .30 * clamp(-br) if br < 0 else 0, .05 * sad if wide < 1.12 else 0)); low = .16 * smile + .10 * clamp(-br); T = 11
            def top(u): return h * (1 - abs(u) ** 2.6) ** .62
            def cut(u): return h * (1 - 2 * lid) + h * u * inn * (.24 * sad * clamp((1.3 - wide) * 5) - .62 * clamp(-br)) * (1 if lid > .02 or br < 0 else .4)
            if lid > .86:  # closed: a soft lash curve
                s.ink(PL([(x + w * u * 1.05, y - h * .18 - h * .22 * (1 - u * u) * (1 if smile < .5 else -1.5)) for u in [i / 5 - 1 for i in range(11)]]), z + .012, .0125, False, taper=True, outer=.5)
            else:
                U = [i / T * 2 - 1 for i in range(T + 1)]; hi = [(u, min(top(u), max(cut(u), -h * .9))) for u in U]; lo_ = [(u, max(-top(u), -h * (1 - 2 * low))) for u in U]; hi = [(u, max(a, b)) for (u, a), (_, b) in zip(hi, lo_)]; pts = [(x + u * w, y + v) for u, v in lo_] + [(x + u * w, y + v) for u, v in hi[::-1]]
                if D:
                    if smile > .5: a = [(x + u * w * 1.15, y - h * .35 + h * 1.0 * (1 - u * u)) for u in U]; pts = a + [(u, v - h * .42) for u, v in a[::-1]]  # a smiling shadow has bow-shaped eyes
                    s.eye_glow(PL(pts), Q(x, y), z, w, h); continue
                s.add(PL(pts), z + .010, s.col("#fffdf6")); iy = p.get("lz", 0) * .034 - .004; ix = clamp(p.get("lx", 0), -1, 1) * w * .42 + sT * w * .16; ir = .0685 * es * (1 if wide < 1.15 else .78); pr = ir * (.60 if wide < 1.15 else .5)
                def iris(r, c, zz, ox=0, oy=0):
                    o = []
                    for i in range(22):
                        a = 2 * PI * i / 22; X = clamp((ix + ox + r * q * math.cos(a)) / w, -.97, .97); Y = iy + oy + r * math.sin(a); j = (X + 1) / 2 * T; k = min(int(j), T - 1); t = j - k; o.append((x + X * w, y + clamp(Y, mix(lo_[k][1], lo_[k + 1][1], t), mix(hi[k][1], hi[k + 1][1], t))))
                    s.add(PL(o), zz, c if not isinstance(c, str) else s.col(c))
                iris(ir * 1.10, INK, z + .0112); iris(ir * .94, K.get("iris", "#7a4a2a"), z + .0118); iris(pr, "#120c16", z + .0124)
                if h * (1 - lid) > .03: iris(.019, "!#ffffff", z + .0136, -.017 * s.sun + .0, .024); iris(.009, "!#ffffff", z + .0136, .02 * s.sun, -.02)
                s.add(PL([(x + u * w, y + v) for u, v in hi] + [(x + u * w, y + v - .020 * es * (1 - abs(u) ** 3)) for u, v in hi[::-1] if v - .02 > -h]), z + .0130, tuple(c * .62 for c in s.col("#b8a8d8")), None) if False else None
                U2 = [i / 9 * 2.16 - 1.08 for i in range(10)]; lash = [(x + u * w, y + min(top(clamp(u, -1, 1)), max(cut(u), -h * .9)) + (.004 if abs(u) < 1 else -.006)) for u in U2]; s.ink(PL(lash), z + .0145, .0128 * K.get("lash", 1), False, taper=False, outer=.55)
                if K.get("lashes"): a = lash[-1] if sg > 0 else lash[0]; [s.ink(PL([a, (a[0] + sg * (.026 - .008 * t), a[1] + .014 + .016 * t)]), z + .0144, .008, False) for t in (0, 1)]
                if lid > .12: s.ink(PL([(x + u * w * .9, y + cut(u) + .024) for u in (-.8, -.3, .3, .8)]), z + .0142, .0045, False, taper=True)
                s.ink(PL([(x + u * w, y + v) for u, v in lo_[2:-2]]), z + .0140, .0048, False, taper=True, outer=.5)
            if D: continue
            # brow: a thick tapered shape, the main actor
            by = y + h * .78 + .072 + .040 * max(0, br) + .034 * (wide - 1) - .022 * clamp(-br); tl = br * .052; bw = .086 * q; t0 = K.get("brow", .021); f = lambda u: by + .015 * (1 - u * u) + tl * u * inn * 1.15; U = [i / 4 - 1 for i in range(9)]; tk = lambda u: t0 * mix(.42, 1, clamp((u * inn + 1) / 2)) * (1 - .55 * abs(u) ** 4); s.add(PL([(x + u * bw, f(u) - tk(u)) for u in U] + [(x + u * bw, f(u) + tk(u) * .72) for u in U[::-1]]), z + (.034 if d > .3 else .02), s.col(K.get("browc", K["hair"]), .8))
        # nose: a line from the front, a real bump from the side
        nx, ny, nd = SP(0, -.20, 1.0)
        if not D:
            a = abs(sT); sg = 1 if sT >= 0 else -1; tip = (nx + sg * a * .068 * K.get("nose", 1), ny + .004); n0 = K.get("nose", 1)
            if a > .34: b = [(nx - sg * .035, ny + .075 * n0), (mix(nx, tip[0], .55), ny + .034 * n0), tip, (nx + sg * a * .040, ny - .034 * n0), (nx - sg * .03, ny - .036 * n0)]; o = spline(b, False, 4); s.add(PL(o), z + .0045, s.col(sk)); s.ink(PL(o[3:-1]), z + .0052, .0095, False, outer=.9, taper=True)
            else: s.ink(PL(spline([(nx + .012 * (1 if s.sun > 0 else -1) + sT * .05, ny + .016), (nx + .022 * (1 if s.sun > 0 else -1) + sT * .07, ny - .016), (nx - .004 + sT * .05, ny - .024)], False, 4)), z + .0125, .0085, False, taper=True)
        # mouth
        mx, my, md = SP(0, -.56, .985); q = clamp(cT * 1.05 + .12, .34, 1); w = (.066 + .030 * smile + .012 * clamp(op)) * q * K.get("mouth", 1); cor = .030 * smile - .024 * clamp(br - .35) - .012 * clamp(-br); mx -= sT * .012; zz = z + .0125
        if D: s.mouth_glow(PL, mx, my, w, z, op); return
        if op > .09:
            h = .018 + .060 * min(op, 1.35); w *= 1 - .22 * clamp(op - .55) * (1 - smile); up = [(mx - w, my + cor), (mx - w * .5, my + h * .36 + cor * .3), (mx, my + h * .42), (mx + w * .5, my + h * .36 + cor * .3), (mx + w, my + cor)]; dn = [(mx + w * .72, my - h * .72 + cor * .5), (mx, my - h * 1.12), (mx - w * .72, my - h * .72 + cor * .5)]; o = spline(up + dn, True, 4); s.add(PL(o), zz, s.col("#4a1020")); lo = [(a, b) for a, b in o if b < my - h * .42]
            if len(lo) > 2: s.add(PL(lo), zz + .0008, s.col("#e8606e"))
            tt = [(a, b) for a, b in spline(up, False, 4)]; s.add(PL(tt + [(mix(mx, a, .92), b - h * .30 * (1 - abs((a - mx) / w) ** 3) - .001) for a, b in tt[::-1]]), zz + .0011, s.col("#fffaf0")); s.ink(PL(o), zz + .002, .0092, True, outer=.6)
        else:
            c = spline([(mx - w, my + cor), (mx - w * .45, my - cor * .35 - .004), (mx + w * .1, my - cor * .5), (mx + w * .6, my - cor * .28), (mx + w, my + cor)], False, 4); s.ink(PL(c), zz, .0108, False, taper=True, outer=.5)
            if smile > .3: [s.ink(PL([(mx + g * w * .98, my + cor - .010), (mx + g * (w + .010), my + cor + .010)]), zz, .0078, False) for g in (-1, 1)]
            elif br > .5: s.ink(PL([(mx - .02 * q, my - .040), (mx + .02 * q, my - .040)]), zz, .0055, False, taper=True)
        if K.get("moustache"):
            y = my + .036; [s.shape(PL(spline([(mx, y + .016), (mx + g * .062 * q, y + .018), (mx + g * .125 * q, y - .004), (mx + g * .165 * q, y + .036), (mx + g * .118 * q, y - .032), (mx + g * .04 * q, y - .020)], True, 4)), z + .022, K["hair"], .7, .1) for g in (-1, 1)]
        if p.get("tear"):
            for sg in (-1, 1): x, y, d = SP(sg * .43, -.30, 1.); t = (s.i * .030 + sg * .3) % 1; q_ = ss(t / .2) * ss((1 - t) / .2); (d > .2) and (s.ink(PL([(x, y + .05), (x, y - .10)]), z + .018, .0055, False, "#c8ecff"), s.disc(*Q(x, y + .02 - .13 * t), z + .02, .0125 * q_ + .001, .019 * q_ + .001, "#9fdcff", .4))
    def eye_glow(s, pts, c, z, w, h): s.add(pts, z + .012, s.col("!" + s.dark["eye"], s.dark.get("ek", 1.6)), front=.05); s.soft(*c, z + .02, w * 3.0, h * 2.4, lin(s.dark.get("halo", s.dark["eye"])), .28)
    def mouth_glow(s, PL, mx, my, w, z, op): pass

    def hair(s, PL, Q, SP, z, back, hh, behind):
        """hairline and locks live on the skull, so every view is the same haircut"""
        K = s.K; H = K["hairdef"]; c = K["hair"]; th = s.th; zb, zf = z - .030, z + .0165; line = H["line"]
        def el(az):
            a = abs((az + PI) % (2 * PI) - PI)
            for (a0, e0), (a1, e1) in zip(line, line[1:]):
                if a <= a1: return mix(e0, e1, ss((a - a0) / (a1 - a0)))
            return line[-1][1]
        def lock(l, zz):
            az, e0, daz, de, w, out = l[:6]; cu = l[6] if len(l) > 6 else 0; n = 6; C = []; D = 0
            for i in range(n):
                t = i / (n - 1); x, y, d = SP(az + daz * t, e0 + de * t + cu * math.sin(PI * t), 1.03 + out * t ** 1.3); g = t ** 1.6 * l[7] if len(l) > 7 else t ** 1.6 * .8; C.append((x + clamp(hh[0], -.35, .35) * g * .8, y + clamp(hh[1], -.3, .3) * g * .5)); D += d / n
            return C, [w * v for v in (.85, 1.1, 1.05, .82, .48, .06)], D
        if behind:
            s.group(zb)
            for l in H["locks"]:
                C, W, D = lock(l, zb)
                if D < .02: s.tube(PL(C), W, zb, c, 1, 0, 0, k=3, cap0=True)
            if H.get("back"): x, y, d = SP(PI, -.25); s.shape(PL([(a * 1.05, b * 1.04 - .02) for a, b in s.hout]), zb, c, 1, .2) if d > -.95 or 1 else None
            s.end(); s.ties(PL, SP, zb, True); return
        # the cap: visible part of the hairline from the right edge to the left edge, then over the top of the skull
        s.group(zf); pts = []; M = 26
        for i in range(M + 1):
            psi = PI / 2 - PI * i / M; az = psi - th; x, y, d = SP(az, el(az), 1.045); pts.append((x, y))
        yr, yl = pts[0][1], pts[-1][1]; O = [(a * 1.075, b * 1.075 + .008 * (b > 0)) for a, b in s.hout]; n = len(O); i0 = max(range(n), key=lambda i: O[i][1]); L_ = [O[(i0 + i) % n] for i in range(n)]
        # hout is counter-clockwise from the top: left side first
        left = []
        for q in L_:
            if q[1] < yl: break
            left.append(q)
        right = []
        for q in [L_[0]] + L_[:0:-1]:
            if q[1] < yr: break
            right.append(q)
        # filled as a strip between hairline and crown (one big polygon would tear when the outline folds)
        top = right[::-1] + left[1:]; ds = [0.]; [ds.append(ds[-1] + math.dist(a, b)) for a, b in zip(top, top[1:])]; T = []
        for i in range(M + 1):
            w = ds[-1] * i / M; j = next((q for q in range(len(ds) - 1) if ds[q + 1] >= w), len(ds) - 2); g = (w - ds[j]) / ((ds[j + 1] - ds[j]) or 1); T.append(lerp2(top[j], top[j + 1], g))
        s.shape(PL(pts + T[::-1]), zf, c, 1.05, .16, faces=[(i, i + 1, 2 * M - i, 2 * M + 1 - i) for i in range(M)])
        for l in H["locks"]:
            C, W, D = lock(l, zf)
            if D >= .02: s.tube(PL(C), W, zf, c, 1, 0, 0, k=3, cap0=True)
        s.end()
        s.ties(PL, SP, zf, False)
        if s.dark: return
        hz = zf + .022; hi = s.col(K.get("hairhi", c), 1); sh = s.shd(c)
        # shadow side and a band of light that follows the skull
        def band(a0, a1, e0, e1, w, cc, zz):
            o1, o2 = [], []
            for i in range(9): t = i / 8; a = mix(a0, a1, t) - th; e = mix(e0, e1, t); q = w * math.sin(PI * t) ** .7; x, y, _ = SP(a, e + q, 1.075); u, v, _ = SP(a, e - q, 1.075); o1.append((x, y)); o2.append((u, v))
            s.add(PL(o1 + o2[::-1]), zz, cc)
        g = s.sun; band(-g * 1.15, -g * .12, .80, 1.02, .062, hi, hz); band(g * .98, g * 1.42, .95, .30, .16, sh, hz)
        for l in H["locks"]:
            if len(l) > 8 and not l[8]: continue
            C, W, D = lock(l, zf)
            if D > .25: s.ink(PL([(x + .3 * w * g, y) for (x, y), w in zip(C[1:5], W[1:5])]), hz + .001, .0062, False, taper=True)

    def ties(s, PL, SP, z, behind):
        """a bow where each bunch starts"""
        H = s.K["hairdef"]
        for az, e in H.get("ties", ()):
            x, y, d = SP(az, e, 1.13)
            if (d < .02) != behind or s.dark: continue
            q = .55 + .45 * abs(math.cos(s.th))
            for g in (-1, 1): s.shape(PL(spline([(x, y), (x + g * .050 * q, y + .046), (x + g * .092 * q, y + .020), (x + g * .080 * q, y - .034)], True, 3)), z + .026, H["tiec"], .8, .12)
            s.disc(*PL([(x, y)])[0], z + .030, .021, .021, H["tiec"], .7)
    # -------------------------------------------------------------- everything
    def set(s, i, cam, tgt):
        s.start(i, cam, tgt); s.joints(); s.draw(); s.contact(); s.build()
    def draw(s):
        s.draw_legs(); s.draw_torso(); s.draw_cape(); s.draw_collar(); [s.draw_arm(i) for i in (0, 1)]; s.draw_head()
    def contact(s):
        """soft dark blobs on the ground right under the feet: they keep a drawn person standing on the floor"""
        if s.dark or not s.cs: s.g.data.clear_geometry(); return
        V, F, C = [], [], []; k = s.k; n = 20; gz = s.gz + .021
        for i in (0, 1):
            e = s.root @ (Vector(s.p["feet"][i]) + Vector((.05, 0, 0))); h = clamp((e.z - s.gz) / (.5 * k)); a = min(.8, s.cs * 1.5) * (1 - h) ** 2; R = (.25 + .2 * h) * k; b = len(V)
            if s.soles[i]: q_ = s.O + (s.r * s.soles[i][0] + s.cc * s.soles[i][1]) * k; e = Vector((q_.x, q_.y, e.z))  # right under the drawn sole
            V.append((e.x, e.y, gz + i * .001)); C.append((.02, .01, .05, a))
            for q, w in ((.6, .75), (1, 0)): V += [(e.x + R * q * math.cos(2 * PI * j / n), e.y + R * .62 * q * math.sin(2 * PI * j / n), gz + i * .001) for j in range(n)]; C += [(.02, .01, .05, a * w)] * n
            F += [(b, b + 1 + j, b + 1 + (j + 1) % n) for j in range(n)] + [(b + 1 + j, b + 1 + n + j, b + 1 + n + (j + 1) % n, b + 1 + (j + 1) % n) for j in range(n)]
        me = s.g.data; me.clear_geometry(); me.from_pydata(V, [], F); at = me.color_attributes.get("Col") or me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", [q for w in C for q in w]); me.update()


# ------------------------------------------------------------------ looks
SHORT = dict(line=[(0, .74), (.55, .66), (.95, .26), (1.22, -.10), (1.45, -.30), (1.75, -.05), (2.3, -.52), (3.15, -.72)], locks=[
    # az, elevation, d az, d elevation, width, out, curl, spring
    (-.80, .95, -.16, -.66, .070, .06), (-.42, 1.05, -.22, -.66, .080, .09), (-.02, 1.10, -.26, -.62, .084, .12), (.40, 1.08, -.20, -.74, .080, .10), (.78, .95, .06, -.68, .070, .07), (1.12, .62, .10, -.66, .060, .06), (-1.12, .62, -.10, -.66, .060, .06),
    (.10, 1.30, .9, -.06, .088, .62, .16, 1.8), (-.30, 1.34, -.9, -.10, .080, .40, .14, 1.6), (2.2, .1, .15, -.66, .078, .14), (-2.2, .1, -.15, -.66, .078, .14), (2.75, .0, .1, -.80, .080, .18), (-2.75, .0, -.1, -.80, .080, .18), (3.1, .8, 0, -.5, .08, .22)])
BUNCH = dict(line=[(0, .62), (.5, .52), (.9, .20), (1.2, -.08), (1.5, -.10), (2.0, -.30), (3.15, -.45)], locks=[
    (-.50, .95, -.34, -.50, .075, .06), (-.10, 1.05, -.34, -.54, .080, .08), (.38, 1.0, .20, -.54, .080, .07), (.95, .70, .16, -.62, .058, .05), (-.95, .70, -.16, -.62, .058, .05),
    (2.30, .42, .20, -1.05, .130, .84, .36, 2.2), (2.30, .32, .04, -1.20, .095, .56, .24, 2.4), (2.30, .40, .46, -1.0, .080, .60, .30, 2.6)], ties=[(2.25, .40)], tiec="#ffcb3d")
LONG = dict(line=[(0, .66), (.35, .56), (.8, .30), (1.15, -.02), (1.5, -.10), (2.0, -.30), (3.15, -.45)], locks=[  # grown up: loose shoulder-length hair, side parting
    (.30, 1.08, -.62, -.52, .092, .09, .05), (.34, 1.10, .42, -.60, .086, .08), (.98, .62, .10, -.98, .072, .10, .04, 1.2), (-.98, .62, -.10, -1.10, .076, .12, .06, 1.2),
    (1.55, .30, .06, -1.36, .100, .18, .05, 1.6), (-1.55, .30, -.06, -1.36, .100, .18, .05, 1.6), (2.15, .30, .04, -1.46, .115, .24, .06, 1.8), (-2.15, .30, -.04, -1.46, .115, .24, .06, 1.8), (2.8, .30, 0, -1.50, .120, .28, .06, 1.8), (-2.8, .30, 0, -1.50, .120, .28, .06, 1.8)])
SLICK = dict(line=[(0, .78), (.45, .62), (.8, .72), (1.05, .20), (1.3, -.18), (1.5, -.30), (1.75, -.1), (2.4, -.55), (3.15, -.66)], locks=[
    (-.5, .95, -.5, .30, .070, .10), (0, .95, -.3, .42, .085, .14), (.5, .95, .5, .30, .070, .10), (1.3, .55, .7, .05, .075, .12), (-1.3, .55, -.7, .05, .075, .12), (2.6, .2, .2, -.66, .080, .18), (-2.6, .2, -.2, -.66, .080, .18), (3.1, .5, 0, -.8, .09, .2)])
CURLY = dict(line=[(0, .55), (.5, .50), (.9, .2), (1.2, -.05), (1.5, -.2), (2.2, -.45), (3.15, -.6)], locks=[(a, .75 + .3 * math.sin(i * 2.1), .10 * (-1) ** i, .12, .105, .14) for i, a in enumerate([-2.9, -2.4, -1.9, -1.4, -.95, -.5, -.05, .4, .85, 1.35, 1.85, 2.35, 2.85])])
FLATTOP = dict(line=[(0, .55), (.6, .52), (.95, .2), (1.2, -.05), (1.5, -.25), (2.2, -.4), (3.15, -.55)], locks=[(a, .98, 0, .28, .13, .20, 0, .3) for a in (-2.4, -1.6, -.8, 0, .8, 1.6, 2.4, 3.1)])
LOOKS = dict(
    hero=dict(kind="hero", top="#f3ead6", trim="#dccfb4", pants="#4a5578", cuff="#5d6a90", skin="#f4c49c", hair="#4a2a1a", hairhi="#8a5432", shoe="#7a4a30", sole="#33211e", scarf="#ffae2a", iris="#8a5226", hairdef=SHORT, head=1.06),
    sister=dict(kind="sister", top="#e0413a", trim="#ffcb3d", pants="#39406a", skin="#f6c8a4", hair="#6a3a20", hairhi="#b06a3a", shoe="#5a3428", iris="#4a7a4a", hairdef=BUNCH, flare=.24, fw=1.6, sh=.178, w1=.170, w2=.160, wm=.142, arm=.055, leg=.074, head=1.24, lashes=1, eye=1.08, lash=1.1, brow=.017, jaw=.94, nose=.8),
    magnus=dict(kind="magnus", top="#3a2a66", trim="#ffcb3d", pants="#231c40", skin="#e6b48c", hair="#2a2436", hairhi="#8a86a8", shoe="#17121f", sole="#0c0a12", iris="#a8432a", hairdef=SLICK, cape="#8f1f3f", lining="#5c1230", glove="#2a2040", sh=.262, w1=.262, w2=.205, wm=.195, arm=.072, leg=.098, head=.94, hy=1.08, jaw=1.10, eye=.84, eyeh=.82, brow=.028, nose=1.45, moustache=1, neck=1.25, lean=-.05),
    town1=dict(kind="town", top="#5f9f72", trim="#efe0ac", pants="#5a4636", skin="#cf966c", hair="#20141a", hairhi="#4a3340", shoe="#3c2a22", iris="#4a2e1c", hairdef=CURLY),
    town2=dict(kind="town", top="#4a78bc", trim="#dfe6f4", pants="#34345a", skin="#94613f", hair="#17101a", hairhi="#3a2c40", shoe="#2c2230", iris="#3a2416", hairdef=FLATTOP, sh=.23, w1=.22))
