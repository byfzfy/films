"""Effects of the Stickman worlds: few, short, drawn with the same ink line. All of it is worked out from the second of the scene, nothing is simulated from picture to picture.
  fx=[dict(k="dust", t=1.2, at=(0, 0, 0)), ...]      at may also be (person, "head" | "L" | "R" | "feet")
  dust   round clouds that burst out and shrink        n, k = size            star    white spikes for 3 pictures at a hit         k
  shards pieces that fly, land and STAY on the floor   n, k, col, v=(x, y, z)  ring    a thin ring that opens                       k, col
  sparks short bright lines                            n, k, col               arc     smear behind a hand: who, hand, dur          col
  rain snow embers leaves motes confetti               from t for dur (whole scene without); n = how many, box = half size of the area
  halo   a soft shine around a lamp in a hand: at=(who, "R"), r, dur, col
  sweat  drops from a head: who, dur                   lines   speed lines around the picture: dur, col"""
import math, random
import bpy, numpy as np
from mathutils import Vector, Matrix
from toonrig import clamp, lin, mix, ss
from stick_build import airy, inkm, number
PI = math.pi
def _mat(nm, col, k=1., alpha=None):
    m = bpy.data.materials.new("fx_" + nm); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; o = n["Material Output"]; n.remove(n["Principled BSDF"]); e = n.new("ShaderNodeEmission"); a = n.new("ShaderNodeAttribute"); a.attribute_name = "Col"; l.new(a.outputs["Color"], e.inputs[0]); e.inputs[1].default_value = k; k == 1. and alpha is None and l.new(number(m, "flat"), e.inputs[1])
    if alpha is None: l.new(e.outputs[0], o.inputs[0])
    else: t = n.new("ShaderNodeBsdfTransparent"); x = n.new("ShaderNodeMixShader"); l.new(a.outputs["Alpha"], x.inputs[0]); l.new(t.outputs[0], x.inputs[1]); l.new(e.outputs[0], x.inputs[2]); l.new(x.outputs[0], o.inputs[0]); m.surface_render_method = "BLENDED"
    return m
def blobs(n):
    """soft dark spots for under the feet"""
    O = []
    for i in range(n):
        R, K = 7, 28; V = [(0, 0, 0)] + [(math.cos(2 * PI * j / K) * r / R, math.sin(2 * PI * j / K) * r / R, 0) for r in range(1, R + 1) for j in range(K)]; F = [(0, 1 + j, 1 + (j + 1) % K) for j in range(K)] + [(1 + (r - 1) * K + j, 1 + r * K + j, 1 + r * K + (j + 1) % K, 1 + (r - 1) * K + (j + 1) % K) for r in range(1, R) for j in range(K)]; me = bpy.data.meshes.new("blob"); me.from_pydata(V, [], F); A = [1.] + [(1 - ss(r / R)) for r in range(1, R + 1) for _ in range(K)]; me.color_attributes.new("Col", "FLOAT_COLOR", "POINT").data.foreach_set("color", [q for a in A for q in (0, 0, 0, a)])
        m = bpy.data.materials.new(f"blob{i}"); m.use_nodes = True; N, l = m.node_tree.nodes, m.node_tree.links; o = N["Material Output"]; N.remove(N["Principled BSDF"]); t = N.new("ShaderNodeBsdfTransparent"); d = N.new("ShaderNodeEmission"); d.inputs[0].default_value = (.004, .004, .010, 1); x = N.new("ShaderNodeMixShader"); a = N.new("ShaderNodeAttribute"); a.attribute_name = "Col"; q = N.new("ShaderNodeMath"); q.operation = "MULTIPLY"; q.name = "k"; l.new(a.outputs["Alpha"], q.inputs[0]); q.inputs[1].default_value = .6; l.new(q.outputs[0], x.inputs[0]); l.new(t.outputs[0], x.inputs[1]); l.new(d.outputs[0], x.inputs[2]); l.new(x.outputs[0], o.inputs[0]); m.surface_render_method = "BLENDED"; me.materials.append(m); b = bpy.data.objects.new(f"blob{i}", me); b.visible_shadow = False; b.rotation_mode = "QUATERNION"; bpy.context.scene.collection.objects.link(b); O.append(b)
    return O
def fade(o, k): o.data.materials[0].node_tree.nodes["k"].inputs[1].default_value = k
def _ball(nu=12, nv=7): P = np.array([(math.sin(PI * i / nv) * math.cos(2 * PI * j / nu), math.sin(PI * i / nv) * math.sin(2 * PI * j / nu), math.cos(PI * i / nv)) for i in range(nv + 1) for j in range(nu)]); return P, [(i * nu + j, (i + 1) * nu + j, (i + 1) * nu + (j + 1) % nu, i * nu + (j + 1) % nu) for i in range(nv) for j in range(nu)]
BALL = _ball(); TETRA = (np.array([(1, 0, -.4), (-.6, .8, -.5), (-.5, -.9, -.3), (.1, .1, .9)]), [(0, 2, 1), (0, 1, 3), (1, 2, 3), (2, 0, 3)])
class Fx:
    def __init__(s):
        s.o = {}; s.objs = []
        for k, m in dict(solid=_mat("solid", None), ink=inkm(), glow=_mat("glow", None, 3.2), soft=_mat("soft", None, 1., 1)).items():
            me = bpy.data.meshes.new("fx_" + k); me.materials.append(m if k in ("glow", "soft", "ink") else airy(m)); o = bpy.data.objects.new("fx_" + k, me); o.visible_shadow = False; bpy.context.scene.collection.objects.link(o); s.o[k] = o; s.objs.append(o)
    def put(s, k, P, F, col, a=1.): V, G, C = s.B[k]; n = sum(len(q) for q in V); V.append(np.asarray(P, float)); G += [tuple(n + i for i in f) for f in F]; c = lin(col) if isinstance(col, str) else col; C.append(np.tile((*c[:3], a), (len(P), 1)) if not isinstance(a, (list, np.ndarray)) else np.concatenate([np.tile(c[:3], (len(P), 1)), np.asarray(a, float)[:, None]], 1))
    def lump(s, geo, at, r, col, rot=None, line=.012):
        P, F = geo; r = np.asarray(r if isinstance(r, (tuple, list)) else (r,) * 3); Q = P * r; Q = Q @ np.array(rot).T if rot is not None else Q; at = np.asarray(at); s.put("solid", Q + at, F, col); W = P * (r + line); W = W @ np.array(rot).T if rot is not None else W; line and s.put("ink", W + at, [f[::-1] for f in F], "#000000")
    def streak(s, k, a, b, w, col, cam, al=1.):
        a, b = Vector(a), Vector(b); d = (b - a); u = d.cross(cam - a); u = u.normalized() * w if u.length > 1e-6 else Vector((w, 0, 0)); s.put(k, [tuple(a), tuple(a.lerp(b, .7) + u), tuple(b), tuple(a.lerp(b, .7) - u)], [(0, 1, 2, 3)], col, al)
    def draw(s, L, tr, pos, tg, CAST, ropes=(), THINGS=None):
        s.B = {k: ([], [], []) for k in s.o}; cam = Vector(pos); vd = (Vector(tg) - cam).normalized(); right = vd.cross(Vector((0, 0, 1))).normalized(); upv = right.cross(vd)
        for i, e in enumerate(L):
            t = tr - e.get("t", 0); R = np.random.default_rng(e.get("seed", 0) + i * 101 + 7); at = e.get("at", (0, 0, 0)); K = e.get("k_", 1.) if False else e.get("size", 1.)
            if e["k"] == "skip": continue   # drawn below
            if e["k"] not in ("rain", "snow", "embers", "leaves", "motes", "confetti") and t < 0: continue
            if at and isinstance(at[0], str): c = CAST[at[0]]; q = dict(head=c.headP, L=c.hw[0], R=c.hw[1], feet=c.root.translation)[at[1]]; at = tuple(q)
            getattr(s, "f_" + e["k"])(e, t, tr, R, at, K, cam, right, upv, vd, CAST)
        for e in L:   # skipping rope: fx dict(k="skip", who="D", keys=act["D"], col="#ffe14a").  It runs under the feet when the clip is at its highest and stops at the shins when he misses
            if e.get("k") != "skip": continue
            import stick_acts as A
            c = CAST[e["who"]]; q = next((q for q in reversed(e["keys"]) if q[0] <= tr), e["keys"][0]); b, sp, ph, _ = A.split(q[1]); hl, hr = Vector(c.hw[0]), Vector(c.hw[1]); m = c.root.to_3x3(); fw, k = (m @ Vector((1, 0, 0))).normalized(), c.k; loose = 0
            if b in ("rope", "ropeshow", "ropewild", "ropetired"): u = ((tr - q[0]) * sp + ph) / .42 - .27; an = -2 * PI * ((u % 1) - .5)
            elif b == "ropesave": an = mix(3.05, 4.84, ss(((tr - q[0]) * sp + ph) / .9))   # he slipped, but the rope is still above him: no miss
            else: an = .42; loose = 1
            low = min((c.root @ Vector(f)).z for f in c.p["feet"]); mid = (hl + hr) / 2; R = (mid.z - low + .035 * k) if not loose else (mid.z - low) * .82; R = max(.35, R) if math.cos(an) > 0 else mix(R, 1.02 * k, min(1, -math.cos(an) * 2)); d = fw * math.sin(an) + Vector((0, 0, -math.cos(an))); side = (hl - hr).normalized() * .10 * k; P, F, W = [], [], []; n = 26
            if loose: d = (fw * .30 + Vector((0, 0, -1))).normalized()
            pts = [hl.lerp(hr, i / n) + d * R * max(0., math.sin(PI * i / n)) ** .55 + side * math.sin(2 * PI * i / n) for i in range(n + 1)]
            miss = next((q[0] for q in e["keys"] if A.split(q[1])[0] == "ropemiss" and q[0] <= tr), None)
            if miss is not None:   # one hand lets go: the rope hangs from the other one until his feet leave the ground, then it is left behind above him, from the hand upwards
                up = max(0., min(1., (c.at(miss * 30)[0].translation.z - c.root.translation.z - .05) / 1.05)); g_ = ss((tr - miss - .10) / .28); sw = (hl - hr).normalized(); H_ = [hr]
                for i in range(n): a = .42 + (PI - .64) * ss(max(0., min(1., up * 1.6 - .6 * i / n))); H_.append(H_[-1] + (-fw * math.sin(a) + Vector((0, 0, -math.cos(a)))) * 1.9 * k / n)
                pts = [p.lerp(H_[i] + (sw * math.sin(i / n * 7 - tr * 13) * .20 + fw * math.cos(i / n * 5 - tr * 10) * .10) * k * i / n, g_) for i, p in enumerate(reversed(pts))]
            for i, p in enumerate(pts):
                t_ = (pts[min(n, i + 1)] - pts[max(0, i - 1)]).normalized(); u0 = t_.cross(fw + Vector((.01, .02, .03))).normalized(); v0 = u0.cross(t_).normalized()
                for j in range(6): o_ = u0 * math.cos(2 * PI * j / 6) + v0 * math.sin(2 * PI * j / 6); P.append(tuple(p + o_ * .017)); W.append(tuple(p + o_ * .030))
            F = [(i * 6 + j, i * 6 + (j + 1) % 6, (i + 1) * 6 + (j + 1) % 6, (i + 1) * 6 + j) for i in range(n) for j in range(6)]; s.put("solid", P, F, e.get("col", "#ffe14a")); s.put("ink", W, F, "#000000")
        for q in ropes:   # from the waist to a thing: hangs through when it is slack, straight when it is tight
            c = CAST[q[0]]; a = c.root @ (Vector(c.p["hip"]) + Vector((-.10, 0, .06))) if len(q) < 5 or q[4] == "waist" else (c.hw[0] + c.hw[1]) / 2; b = THINGS[q[1]].matrix_world.translation if isinstance(q[1], str) else Vector(q[1]); d = b - a; sag = max(.02, (q[3] if len(q) > 3 else .5) * .5); P, F, W = [], [], []; n = 18; r = .022; u0 = d.cross(Vector((0, 0, 1))).normalized(); v0 = u0.cross(d).normalized()
            for i in range(n + 1): u = i / n; p = a.lerp(b, u) - Vector((0, 0, sag * 4 * u * (1 - u))); p.z = max(p.z, min(a.z, b.z, .04)); [(P.append(tuple(p + (u0 * math.cos(2 * PI * j / 6) + v0 * math.sin(2 * PI * j / 6)) * r)), W.append(tuple(p + (u0 * math.cos(2 * PI * j / 6) + v0 * math.sin(2 * PI * j / 6)) * (r + .013)))) for j in range(6)]
            F = [(i * 6 + j, i * 6 + (j + 1) % 6, (i + 1) * 6 + (j + 1) % 6, (i + 1) * 6 + j) for i in range(n) for j in range(6)]; s.put("solid", P, F, q[2] if len(q) > 2 else "#c9a26a"); s.put("ink", W, F, "#000000")
        for k, o in s.o.items():
            V, F, C = s.B[k]; me = o.data; me.clear_geometry(); o.hide_render = not V
            if V: P = np.concatenate(V); me.from_pydata([tuple(p) for p in P], [], F); at = me.color_attributes.get("Col") or me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", np.concatenate(C).astype(np.float32).ravel()); me.update()
    def f_dust(s, e, t, tr, R, at, K, *_):
        for q in range(e.get("n", 11)):
            a, v, r, T, h = R.uniform(0, 2 * PI), R.uniform(.35, 1.), R.uniform(.04, .12) * K, R.uniform(.40, .75), R.uniform(0, .8); u = t / T
            if u < 1: d = (1 - (1 - u) ** 3) * v * K * .95; s.lump(BALL, (at[0] + math.cos(a) * d, at[1] + math.sin(a) * d * .5, at[2] + r * .5 + h * d * .45), r * min(1, u * 9 + .3) * (1 - u ** 2.2), e.get("col", "#b9b2a8"), line=.011 * (1 - u))
    def f_shards(s, e, t, tr, R, at, K, *_):
        v0 = e.get("v", (0, 0, 2.6)); z0 = e.get("floor", 0.)
        for q in range(e.get("n", 12)):
            v = [v0[0] + R.normal(0, 1.1) * K, v0[1] + R.normal(0, .7) * K, v0[2] * R.uniform(.5, 1.15)]; r = R.uniform(.025, .075) * K; g = 9.8; T = (v[2] + math.sqrt(v[2] ** 2 + 2 * g * max(.01, at[2] - z0))) / g; u = min(t, T); x, y = at[0] + v[0] * u, at[1] + v[1] * u; z = at[2] + v[2] * u - g * u * u / 2; w = R.uniform(4, 13) * u
            if t > T: b = min(t - T, .24) / .24; x += v[0] * .10 * b; y += v[1] * .10 * b; z = z0 + .10 * math.sin(PI * b) * K
            s.lump(TETRA, (x, y, max(z, z0) + r * .4), r, e.get("col", "#7d8391"), Matrix.Rotation(w, 3, Vector(R.normal(size=3))), .007)
    def f_sparks(s, e, t, tr, R, at, K, cam, *_):
        for q in range(e.get("n", 14)):
            v = Vector((R.normal(0, 1.8), R.normal(0, 1.2), R.uniform(.4, 3.4))) * K; T = R.uniform(.18, .5); u = t / T
            if u < 1: p = lambda x: Vector(at) + v * x + Vector((0, 0, -4.9 * x * x)); s.streak("glow", p(max(0, t - .05)), p(t), .010 * K * (1 - u), e.get("col", "#ffc46a"), cam)
    def f_star(s, e, t, tr, R, at, K, cam, right, upv, vd, _):
        u = t / e.get("dur", .12)
        if u >= 1: return
        n = 13; at = Vector(at) - vd * .25; P, F = [], []
        for q in range(n): a = 2 * PI * (q + R.uniform(-.25, .25)) / n; L_ = K * R.uniform(.45, 1.) * (.55 + .6 * u); w = .10 * (1 - u); r0 = K * .55 * u; d = right * math.cos(a) + upv * math.sin(a); o = right * -math.sin(a) + upv * math.cos(a); i = len(P); P += [tuple(at + d * r0 + o * w * K * .5), tuple(at + d * r0 - o * w * K * .5), tuple(at + d * (r0 + L_ * (1 - .3 * u)))]; F.append((i, i + 1, i + 2))
        s.put("glow", P, F, e.get("col", "#fff4dc")); r = .17 * K * (1 - u); s.put("glow", [tuple(at + (right * math.cos(2 * PI * j / 16) + upv * math.sin(2 * PI * j / 16)) * r) for j in range(16)], [tuple(range(16))], e.get("col", "#fff4dc"))
    def f_ring(s, e, t, tr, R, at, K, cam, right, upv, vd, _):
        u = t / e.get("dur", .4)
        if u >= 1: return
        r = K * 1.5 * (1 - (1 - u) ** 2.4); w = .045 * K * (1 - u); X, Y = (Vector((1, 0, 0)), Vector((0, 1, 0))) if e.get("flat") else (right, upv); A = Vector(at) + (Vector((0, 0, .03)) if e.get("flat") else Vector()); n = 48; s.put("soft", [tuple(A + (X * math.cos(2 * PI * j / n) + Y * math.sin(2 * PI * j / n)) * q) for q in (r - w, r + w) for j in range(n)], [(j, (j + 1) % n, n + (j + 1) % n, n + j) for j in range(n)], e.get("col", "#ffffff"), .8 * (1 - u))
    def f_arc(s, e, t, tr, R, at, K, cam, right, upv, vd, CAST):
        """a smear along the way a hand (or both) took during the last moments"""
        D = e.get("dur", .26)
        if t > D: return
        c = CAST[e["who"]]; i = "LR".index(e.get("hand", "R")); Q = []
        for j in range(9): g = max(0, (e["t"] + max(0, t - .13 * j / 8)) * 30); rt, p, m = c.at(g); J = c.bones(rt, p, m)["J"]; sh, el, ha = J[1][i]; S = J[2]; Q.append((S @ ha + ((S @ ha) - (S @ el)).normalized() * .05, (S @ ha) + ((S @ ha) - (S @ sh)).normalized() * e.get("reach", .0)))
        P, A = [], []
        for j, (a, b) in enumerate(Q): w = .085 * K * (1 - j / 8); d = upv if len(Q) < 2 else ((Q[max(j - 1, 0)][0] - Q[min(j + 1, 8)][0]).cross(vd)); d = d.normalized() if d.length > 1e-4 else upv; P += [tuple(b + d * w), tuple(b - d * w)]; A += [.75 * (1 - j / 8) * (1 - ss((t - D + .1) / .1))] * 2
        s.put("soft", P, [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(8)], e.get("col", "#ffffff"), A)
    def f_sweat(s, e, t, tr, R, at, K, cam, right, upv, vd, CAST):
        if t > e.get("dur", 2.): return
        c = CAST[e["who"]]; per = .52
        for q in range(3):
            u = ((t / per + q * .37) % 1); n = int(t / per + q * .37); a = (1, -1)[(n + q) % 2]; r = c.HR * c.k; p = c.headP + right * a * (r * .9 + .30 * u) + upv * (r * .55 + .22 * u - .55 * u * u); z = .030 * (1 - u); s.lump(BALL, tuple(p), (z * .8, z * .8, z * 1.35), "#bfe6ff", line=.007)
    def f_lines(s, e, t, tr, R, at, K, cam, right, upv, vd, _):
        if t > e.get("dur", .4): return
        n = e.get("n", 34); ph = int(tr * 24); R = np.random.default_rng(ph + 5); C = cam + vd * 1.2
        for q in range(n): a = R.uniform(0, 2 * PI); d = right * math.cos(a) + upv * math.sin(a); r0, r1 = R.uniform(.62, .80), 1.5; s.streak("soft", C + d * r1, C + d * r0, R.uniform(.004, .014), e.get("col", "#ffffff"), cam, .55)
    def _field(s, e, t, n):
        D = e.get("dur", 1e9); return 0 if not (0 <= t < D) and "t" in e else int(e.get("n", n))
    def _box(s, e, R, n, cam, vd): b = e.get("box", (6, 4, 6)); c = e.get("at") or (cam.x + vd.x * 4.5, cam.y + vd.y * 4.5, 0); return b, c, R.uniform(-1, 1, (n, 3)), R.uniform(0, 1, (n, 3))
    def f_rain(s, e, t, tr, R, at, K, cam, right, upv, vd, _):
        n = s._field(e, t, 230); b, c, U, W = s._box(e, R, n, cam, vd); sp = 11.; P, F, A = [], [], []; sl = e.get("slant", .10); dr = Vector((sl, 0, -1)).normalized()
        for q in range(n): h = b[2]; z = h - ((W[q][0] * h + tr * sp * (.85 + .3 * W[q][1])) % h); p = Vector((c[0] + U[q][0] * b[0] - z * sl, c[1] + U[q][1] * b[1], z)); L_ = .22 + .16 * W[q][2]; near = min((p - cam).length, (p - dr * L_ - cam).length); (near > 2.2 and s.streak("soft", p - dr * L_, p, .0035 + .002 * W[q][1], "#c4d6f2", cam, .42 * min(1., (near - 2.2) / .8))) if z > .1 else (p - cam).length > 2.4 and s.put("soft", [(p.x + math.cos(2 * PI * j / 18) * r, p.y + math.sin(2 * PI * j / 18) * r, p.z - z + .02) for r in (.034, .042) for j in range(18)], [(j, (j + 1) % 18, 18 + (j + 1) % 18, 18 + j) for j in range(18)], "#c4d6f2", .45)
    def f_halo(s, e, t, tr, R, at, K, cam, right, upv, vd, _):
        """a soft shine around a light: at=(who, "R"), dz = below the hand, r = size, dur = seconds until it is there"""
        k = ss(t / e.get("dur", 1.)); c = Vector(at) + Vector((0, 0, e.get("dz", -.20))) + vd * .35
        N, M = 36, 72; r = e.get("r", .7) * k; U = [i / M for i in range(M + 1)]; P = [tuple(c + right * math.cos(2 * PI * j / N) * r * u + upv * math.sin(2 * PI * j / N) * r * u) for u in U for j in range(N)]
        s.put("soft", P, [(i * N + j, i * N + (j + 1) % N, (i + 1) * N + (j + 1) % N, (i + 1) * N + j) for i in range(M) for j in range(N)], e.get("col", "#ffb45e"), [e.get("a", .75) * k * (1 - u) ** 2.4 for u in U for j in range(N)])
    def f_snow(s, e, t, tr, R, at, K, cam, right, upv, vd, _):
        n = s._field(e, t, 170); b, c, U, W = s._box(e, R, n, cam, vd)
        for q in range(n): z = b[2] - ((W[q][0] * b[2] + tr * (.7 + .5 * W[q][1])) % b[2]); x = c[0] + U[q][0] * b[0] + .25 * math.sin(tr * (1 + W[q][2]) + q) - tr * .25 % 1; r = .010 + .016 * W[q][2]; p = Vector((x, c[1] + U[q][1] * b[1], z)); s.put("solid", [tuple(p + right * r), tuple(p + upv * r), tuple(p - right * r), tuple(p - upv * r)], [(0, 1, 2, 3)], "#eef4ff")
    def f_embers(s, e, t, tr, R, at, K, cam, right, upv, vd, _):
        n = s._field(e, t, 70); b, c, U, W = s._box(e, R, n, cam, vd)
        for q in range(n): z = (W[q][0] * b[2] + tr * (.5 + .9 * W[q][1])) % b[2]; p = Vector((c[0] + U[q][0] * b[0] + .3 * math.sin(tr * (1.3 + W[q][2]) + q), c[1] + U[q][1] * b[1], z)); r = (.008 + .012 * W[q][2]) * (.6 + .4 * math.sin(tr * 9 + q)) * (1 - z / b[2]); r *= ss(((p - cam).length - .8) / 1.4); s.put("glow", [tuple(p + right * r), tuple(p + upv * r), tuple(p - right * r), tuple(p - upv * r)], [(0, 1, 2, 3)], e.get("col", "#ff8a3a"))
    def f_motes(s, e, t, tr, R, at, K, cam, right, upv, vd, _):
        n = s._field(e, t, 60); b, c, U, W = s._box(e, R, n, cam, vd)
        for q in range(n): p = Vector((c[0] + U[q][0] * b[0] + .25 * math.sin(tr * .4 + q), c[1] + U[q][1] * b[1], (W[q][0] * b[2] + .15 * math.sin(tr * .5 + q * 2) + tr * .04) % b[2])); r = .004 + .006 * W[q][2]; s.put("soft", [tuple(p + right * r), tuple(p + upv * r), tuple(p - right * r), tuple(p - upv * r)], [(0, 1, 2, 3)], e.get("col", "#ffe3b0"), .55 * (.5 + .5 * math.sin(tr * 1.1 + q)))
    def f_leaves(s, e, t, tr, R, at, K, cam, right, upv, vd, _, cols=("#d9803a", "#b9552e", "#e0ad4c"), sp=.8):
        n = s._field(e, t, 34); b, c, U, W = s._box(e, R, n, cam, vd)
        for q in range(n): z = b[2] - ((W[q][0] * b[2] + tr * sp * (.7 + .6 * W[q][1])) % b[2]); x = c[0] + ((U[q][0] + 1) * b[0] + tr * (1.1 + W[q][2])) % (2 * b[0]) - b[0]; m = Matrix.Rotation(tr * (2 + 3 * W[q][1]) + q, 3, Vector((U[q][0], U[q][1], .5))); r = .055; s.put("solid", [tuple(Vector((x, c[1] + U[q][1] * b[1], z)) + m @ Vector(v) * r) for v in ((1, 0, 0), (0, .55, .1), (-1, 0, 0), (0, -.55, .1))], [(0, 1, 2, 3)], cols[q % len(cols)])
    def f_confetti(s, e, *a): s.f_leaves(e, *a, cols=("#ffe14a", "#ff5a5a", "#5fd0ff", "#7dff8e", "#ffffff"), sp=1.5)
