"""Builder of the Stickman worlds: everything is modelled by this file and stick_places.py, no downloaded models.
  g = Big(); g.box((1, 1, .1), (0, 0, .05), "#445", "wood"); g.rock(...); o = g.make("table")
Axes: x right, y away from the camera, z up, metres. A person of size 1 is 1.95 m high.
Colours sit in the mesh (attribute Col; its fourth number = how much it shines by itself), one material for every kind of surface, and every material ends in the shared air (fog), so far things take the colour of the haze."""
import math, random, sys, zlib
import bpy, numpy as np
from mathutils import Matrix, Vector
from toonrig import clamp, lin, mix, ss
PI = math.pi; TR = Matrix.Translation; RX, RY, RZ = (lambda a: Matrix.Rotation(a, 4, "X")), (lambda a: Matrix.Rotation(a, 4, "Y")), (lambda a: Matrix.Rotation(a, 4, "Z"))
shade = lambda h, k: "#%02x%02x%02x" % tuple(max(0, min(255, round(int(h[i:i + 2], 16) * k))) for i in (1, 3, 5))
rnd = random.Random(7)
def vary(c, k=.06): return shade(c, 1 + rnd.uniform(-k, k))
rgb = lambda c, a=0.: (*lin(c), a) if isinstance(c, str) else (*c[:3], c[3] if len(c) > 3 else a)

# ------------------------------------------------------------------ the air and the numbers every material shares
def _group():
    g = bpy.data.node_groups.get("ST_AIR")
    if g: return g
    g = bpy.data.node_groups.new("ST_AIR", "ShaderNodeTree"); [g.interface.new_socket("Shader", in_out=q, socket_type="NodeSocketShader") for q in ("INPUT", "OUTPUT")]; n, l = g.nodes, g.links; i, o, c, e, m, ge, sx = [n.new(k) for k in ("NodeGroupInput", "NodeGroupOutput", "ShaderNodeCameraData", "ShaderNodeEmission", "ShaderNodeMixShader", "ShaderNodeNewGeometry", "ShaderNodeSeparateXYZ")]; e.name = "col"; l.new(ge.outputs["Position"], sx.inputs[0]); V = {}
    def M(op, a, b=None):
        q = n.new("ShaderNodeMath"); q.operation = op
        for k, v in enumerate((a, b)):
            if v is not None: l.new(v, q.inputs[k]) if not isinstance(v, (int, float)) else setattr(q.inputs[k], "default_value", v)
        return q.outputs[0]
    for k, d in (("start", 8.), ("len", 30.), ("amt", .5), ("low", 0.)): q = n.new("ShaderNodeValue"); q.name = k; q.outputs[0].default_value = d; V[k] = q.outputs[0]
    far = M("SUBTRACT", 1., M("EXPONENT", M("DIVIDE", M("MULTIPLY", M("MAXIMUM", M("SUBTRACT", c.outputs["View Distance"], V["start"]), 0.), -1.), V["len"]))); ground = M("MULTIPLY", M("EXPONENT", M("MULTIPLY", M("MAXIMUM", sx.outputs[2], 0.), -1.1)), V["low"])   # mist lies near the ground
    f = M("MINIMUM", M("MULTIPLY", far, M("ADD", V["amt"], ground)), .97); l.new(f, m.inputs[0]); l.new(i.outputs[0], m.inputs[1]); l.new(e.outputs[0], m.inputs[2]); l.new(m.outputs[0], o.inputs[0]); return g
def shared(k, d=0.):
    g = bpy.data.node_groups.get("ST_" + k)
    if not g: g = bpy.data.node_groups.new("ST_" + k, "ShaderNodeTree"); g.interface.new_socket("v", in_out="OUTPUT", socket_type="NodeSocketFloat"); v = g.nodes.new("ShaderNodeValue"); v.name = "v"; v.outputs[0].default_value = d; g.links.new(v.outputs[0], g.nodes.new("NodeGroupOutput").inputs[0])
    return g
def number(m, k, d=0.): q = m.node_tree.nodes.new("ShaderNodeGroup"); q.node_tree = shared(k, d); return q.outputs[0]
def setnum(k, v): shared(k).nodes["v"].outputs[0].default_value = v
def shared_rgb(k, d=(1, 1, 1)):
    g = bpy.data.node_groups.get("ST_" + k)
    if not g: g = bpy.data.node_groups.new("ST_" + k, "ShaderNodeTree"); g.interface.new_socket("c", in_out="OUTPUT", socket_type="NodeSocketColor"); v = g.nodes.new("ShaderNodeRGB"); v.name = "v"; v.outputs[0].default_value = (*d, 1); g.links.new(v.outputs[0], g.nodes.new("NodeGroupOutput").inputs[0])
    return g
def setrgb(k, c): shared_rgb(k).nodes["v"].outputs[0].default_value = (*c[:3], 1)
def airy(m):
    n, l = m.node_tree.nodes, m.node_tree.links; o = next(q for q in n if q.type == "OUTPUT_MATERIAL"); s = o.inputs[0].links[0].from_socket; g = n.new("ShaderNodeGroup"); g.node_tree = _group(); l.new(s, g.inputs[0]); l.new(g.outputs[0], o.inputs[0]); return m
_fog = [None]
def fog(col, start, length, amount, low=0.):
    v = (tuple(col), start, length, amount, low)
    if _fog[0] == v: return
    _fog[0] = v; n = _group().nodes; n["col"].inputs[0].default_value = (*col[:3], 1); [setattr(n[k].outputs[0], "default_value", q) for k, q in zip(("start", "len", "amt", "low"), v[1:])]

# ------------------------------------------------------------------ surfaces:  roughness, shine, size of the grain, colour change, bumps, bump size
KIND = dict(plain=(.6, .3, 1, 0, 0, 1), stone=(.86, .25, 1.5, .28, .55, 5), rock=(.9, .22, .9, .34, .8, 2.6), concrete=(.78, .3, .8, .16, .22, 7), wood=(.55, .35, 1., .26, .12, 6), woody=(.55, .35, 1., .26, .12, 6), woodz=(.55, .35, 1., .26, .12, 6), metal=(.32, .7, 1.8, .10, .06, 12), rust=(.62, .5, 2.2, .35, .2, 9), cloth=(.92, .15, 2.4, .10, .18, 60), grass=(.95, .1, .5, .3, .5, 14), leaf=(.8, .2, 1.4, .3, .25, 9), earth=(.95, .1, .6, .32, .6, 7), track=(.9, .15, 3., .12, .35, 70), rubber=(.7, .3, 1.5, .08, .1, 20), tile=(.16, .6, 1., .08, .03, 3), wet=(.10, .7, .7, .22, .22, 4), snow=(.7, .3, .6, .06, .35, 4), glass=(.06, .8, 1, 0, 0, 1), paper=(.9, .1, 1, .05, 0, 1), glow=(.5, 0, 1, 0, 0, 1), water=(.05, .8, 1, .1, 0, 1), lava=(.7, .2, 1, 0, 0, 1))
_M = {}
def stuff(k):
    if k in _M: return _M[k]
    m = bpy.data.materials.new("st_" + k); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; b = n["Principled BSDF"]; a = n.new("ShaderNodeAttribute"); a.attribute_name = "Col"; src = a.outputs["Color"]; tc = n.new("ShaderNodeTexCoord").outputs["Object"]; ro, sp, sc, var, bu, bs = KIND[k]
    b.inputs["Roughness"].default_value = ro; b.inputs["Specular IOR Level"].default_value = sp; mp = n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = dict(wood=(.8, 11, 11), woody=(11, .8, 11), woodz=(11, 11, .8)).get(k, (1, 1, 1)); l.new(tc, mp.inputs[0])
    if var:
        t = n.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = sc; t.inputs["Detail"].default_value = 4; l.new(mp.outputs[0], t.inputs["Vector"]); r = n.new("ShaderNodeMapRange"); r.inputs[1].default_value = .3; r.inputs[2].default_value = .7; r.inputs[3].default_value = 1 - var; r.inputs[4].default_value = 1 + var; l.new(t.outputs[0], r.inputs[0]); v = n.new("ShaderNodeVectorMath"); v.operation = "SCALE"; l.new(src, v.inputs[0]); l.new(r.outputs[0], v.inputs["Scale"]); src = v.outputs[0]
        if k in ("wet", "tile", "concrete"): r2 = n.new("ShaderNodeMapRange"); r2.inputs[1].default_value = .4; r2.inputs[2].default_value = .62; r2.inputs[3].default_value = max(.04, ro - .06); r2.inputs[4].default_value = min(1, ro + (.45 if k == "wet" else .12)); l.new(t.outputs[0], r2.inputs[0]); l.new(r2.outputs[0], b.inputs["Roughness"])   # puddles beside dry ground
    if bu: t = n.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = bs; t.inputs["Detail"].default_value = 5; l.new(mp.outputs[0], t.inputs["Vector"]); q = n.new("ShaderNodeBump"); q.inputs["Strength"].default_value = bu; q.inputs["Distance"].default_value = .05 if k == "rock" else .02; l.new(t.outputs[0], q.inputs["Height"]); l.new(q.outputs[0], b.inputs["Normal"])
    if k in ("metal", "rust"): b.inputs["Metallic"].default_value = .8 if k == "metal" else .4
    if k == "cloth": b.inputs["Sheen Weight"].default_value = .3
    if k == "water":
        T = number(m, "time"); q = n.new("ShaderNodeCombineXYZ"); l.new(T, q.inputs[0]); s = n.new("ShaderNodeVectorMath"); s.operation = "SCALE"; s.inputs["Scale"].default_value = .22; l.new(q.outputs[0], s.inputs[0]); p = n.new("ShaderNodeVectorMath"); l.new(tc, p.inputs[0]); l.new(s.outputs[0], p.inputs[1]); w = n.new("ShaderNodeTexNoise"); w.inputs["Scale"].default_value = 2.2; w.inputs["Detail"].default_value = 3; l.new(p.outputs[0], w.inputs["Vector"]); u = n.new("ShaderNodeBump"); u.inputs["Strength"].default_value = .5; u.inputs["Distance"].default_value = .1; l.new(w.outputs[0], u.inputs["Height"]); l.new(u.outputs[0], b.inputs["Normal"])
    if k == "lava":   # black crust with bright cracks that creep along
        T = number(m, "time"); q = n.new("ShaderNodeCombineXYZ"); l.new(T, q.inputs[0]); s = n.new("ShaderNodeVectorMath"); s.operation = "SCALE"; s.inputs["Scale"].default_value = .10; l.new(q.outputs[0], s.inputs[0]); p = n.new("ShaderNodeVectorMath"); l.new(tc, p.inputs[0]); l.new(s.outputs[0], p.inputs[1]); w = n.new("ShaderNodeTexNoise"); w.inputs["Scale"].default_value = .9; w.inputs["Detail"].default_value = 5; w.inputs["Distortion"].default_value = 1.2; l.new(p.outputs[0], w.inputs["Vector"]); r = n.new("ShaderNodeValToRGB"); e = r.color_ramp.elements; e[0].position = .45; e[0].color = (.012, .004, .003, 1); e[1].position = .80; e[1].color = (1, .62, .04, 1); x = e.new(.53); x.color = (.22, .008, .0, 1); x = e.new(.64); x.color = (.80, .22, .0, 1); l.new(w.outputs[0], r.inputs[0]); l.new(r.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = 1.0; b.inputs["Base Color"].default_value = (.02, .01, .01, 1)
    else:
        l.new(src, b.inputs["Base Color"]); x = n.new("ShaderNodeMath"); x.operation = "MULTIPLY"; l.new(a.outputs["Alpha"], x.inputs[0]); x.inputs[1].default_value = 1.
        if k == "glow": l.new(number(m, "lamps", 1.), x.inputs[1])
        l.new(a.outputs["Color"], b.inputs["Emission Color"]); l.new(x.outputs[0], b.inputs["Emission Strength"])
    _M[k] = airy(m); return m

# ------------------------------------------------------------------ shapes
def rbox(h, r, n=2):
    """rounded box with exact normals: half sizes h, edge radius r"""
    r = min(r, *h) * .999; key = {}; P, N, F = [], [], []; T = [math.tan(PI / 4 * i / n) for i in range(1, n + 1)]
    def line(k): a = h[k] - r; q = [a + r * t for t in T]; return [-x for x in q[::-1]] + [-a, a] + q
    for ax in range(3):
        u, v = (ax + 1) % 3, (ax + 2) % 3; U, V = line(u), line(v)
        for sg in (1, -1):
            G = []
            for a in U:
                row = []
                for b in V:
                    c = [0, 0, 0]; c[ax], c[u], c[v] = sg * h[ax], a, b; i = [max(-(h[k] - r), min(h[k] - r, c[k])) for k in range(3)]; d = Vector([c[k] - i[k] for k in range(3)]).normalized(); p = tuple(round(i[k] + d[k] * r, 6) for k in range(3))
                    if p not in key: key[p] = len(P); P.append(p); N.append(tuple(d))
                    row.append(key[p])
                G.append(row)
            for i in range(len(U) - 1):
                for j in range(len(V) - 1):
                    f = [G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1]]; f = f if sg > 0 else f[::-1]; g = [q for k, q in enumerate(f) if q != f[k - 1]]
                    if len(set(g)) > 2: F.append(tuple(g))
    return P, N, F
def _np(P, N, F): return np.array(P, float).reshape(-1, 3), np.array(N, float).reshape(-1, 3), np.array([i for f in F for i in f], np.int32), np.array([len(f) for f in F], np.int32)
_G = {}
def g_box(size, r, n):
    k = ("b", *(round(x, 4) for x in size), round(r, 4), n)
    if k not in _G: _G[k] = _np(*rbox([max(x / 2, .001) for x in size], min(r, min(size) * .48), n))
    return _G[k]
def g_ball(nu=20, nv=12):
    k = ("s", nu, nv)
    if k not in _G: P = [(math.sin(PI * i / nv) * math.cos(2 * PI * j / nu), math.sin(PI * i / nv) * math.sin(2 * PI * j / nu), math.cos(PI * i / nv)) for i in range(nv + 1) for j in range(nu)]; _G[k] = _np(P, P, [(i * nu + j, (i + 1) * nu + j, (i + 1) * nu + (j + 1) % nu, i * nu + (j + 1) % nu) for i in range(nv) for j in range(nu)])
    return _G[k]
def g_rod(r, L, r2, nu=14):
    k = ("r", round(r, 4), round(L, 4), round(r2, 4), nu)
    if k not in _G:
        D = [(math.cos(2 * PI * j / nu), math.sin(2 * PI * j / nu)) for j in range(nu)]; P = [(x * R, y * R, z) for z, R in ((0, r), (L, r2)) for x, y in D] * 2; N = [(x, y, 0) for _ in "ab" for x, y in D] + [(0, 0, s) for s in (-1, 1) for _ in D]
        _G[k] = _np(P, N, [(j, (j + 1) % nu, nu + (j + 1) % nu, nu + j) for j in range(nu)] + [tuple(2 * nu + j for j in range(nu))[::-1], tuple(3 * nu + j for j in range(nu))])
    return _G[k]
def normals(P, I, T):
    """smooth normals of any mesh"""
    N = np.zeros_like(P); s = np.concatenate([[0], np.cumsum(T)[:-1]]); a, b, c = P[I[s]], P[I[s + 1]], P[I[s + 2]]; f = np.cross(b - a, c - a); fi = np.repeat(np.arange(len(T)), T); np.add.at(N, I, f[fi]); return N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
def noise(P, seed=0, octaves=3):
    """soft value noise in -1..1 for numpy points"""
    out = np.zeros(len(P)); amp = 1.; tot = 0.
    for o in range(octaves):
        Q = P * 2 ** o + seed * 17.13 + o * 5.7; i = np.floor(Q).astype(np.int64); f = Q - i; f = f * f * (3 - 2 * f); v = 0.
        for dx in (0, 1):
            for dy in (0, 1):
                for dz in (0, 1): h = ((i[:, 0] + dx) * 374761393 + (i[:, 1] + dy) * 668265263 + (i[:, 2] + dz) * 1274126177) & 0xffffffff; h = ((h ^ (h >> 13)) * 1103515245) & 0xffffffff; w = (f[:, 0] if dx else 1 - f[:, 0]) * (f[:, 1] if dy else 1 - f[:, 1]) * (f[:, 2] if dz else 1 - f[:, 2]); v = v + w * ((h & 0xffff) / 32767.5 - 1)
        out += v * amp; tot += amp; amp *= .5
    return out / tot
NOINK = {"glow", "lava", "water", "glass", "grass", "track", "snow", "earth"}
def inkm():
    """the thin dark line around things: a second, slightly larger skin that is only seen from inside"""
    if "ink" not in _M:
        m = bpy.data.materials.new("st_ink"); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; o = n["Material Output"]; n.remove(n["Principled BSDF"]); e = n.new("ShaderNodeEmission"); e.inputs[0].default_value = (*lin("#0b0914"), 1); l.new(e.outputs[0], o.inputs[0]); m.use_backface_culling = True; m.use_backface_culling_shadow = True; _M["ink"] = airy(m)
    return _M["ink"]
MADE = []   # everything a place has built so far
class Big:
    """thousands of parts in one object. ink = width of the thin line around things in metres (0 = none); the line of a person is always the thickest one"""
    ink = .009
    def __init__(s): s.P, s.N, s.I, s.T, s.C, s.K, s.M, s.S, s.nv = [], [], [], [], [], [], [], [], 0
    def put(s, P, N, I, T, C, kind, smooth=True): kind in s.M or s.M.append(kind); s.P.append(P); s.N.append(N); s.I.append(I + s.nv); s.T.append(T); s.C.append(C); s.K.append(np.full(len(T), s.M.index(kind), np.int32)); s.S.append(np.full(len(T), smooth)); s.nv += len(P); return s
    def add(s, geo, col, kind="plain", m=None, warp=None, a=0.):
        P, N, I, T = geo
        if warp: P = np.stack(np.broadcast_arrays(*warp(P[:, 0], P[:, 1], P[:, 2])), 1).astype(float); N = normals(P, I, T)
        if m is not None: A = np.array(m); R = A[:3, :3]; P = P @ R.T + A[:3, 3]; N = N @ np.linalg.inv(R); N = N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9); I, T = (I, T) if np.linalg.det(R) > 0 else (I[::-1].copy(), T[::-1].copy())
        return s.put(P, N, I, T, np.tile(np.array(rgb(col, a)), (len(P), 1)), kind)
    def box(s, size, at=(0, 0, 0), col="#888888", kind="plain", r=.02, rz=0., rot=None, n=2, warp=None, a=0.): return s.add(g_box(size, r, n), col, kind, TR(at) @ (rot or (RZ(rz) if rz else Matrix())), warp, a)
    def on(s, size, x, y, z, col, kind="plain", **k): return s.box(size, (x, y, z + size[2] / 2), col, kind, **k)   # stands on height z
    def ball(s, r, at, col, kind="plain", sca=(1, 1, 1), nu=20, a=0.): return s.add(g_ball(nu, max(6, nu * 3 // 5)), col, kind, TR(at) @ Matrix.Diagonal((r * sca[0], r * sca[1], r * sca[2], 1)), a=a)
    def rod(s, a, b, r, col, kind="plain", r2=None, nu=14, a_=0.): a, b = Vector(a), Vector(b); return s.add(g_rod(r, (b - a).length, r if r2 is None else r2, nu), col, kind, TR(a) @ (b - a).to_track_quat("Z", "Y").to_matrix().to_4x4(), a=a_)
    def rope(s, pts, r, col, kind="cloth", nu=8): [s.rod(p, q, r, col, kind, nu=nu) for p, q in zip(pts, pts[1:])]; return s
    def rock(s, size, at, col, kind="rock", seed=0, rough=.32, flat=.0, rz=0., nu=26, edgy=.5):
        """a boulder: a ball pushed in and out by noise, then cut by a few planes so that it gets faces"""
        P, N, I, T = g_ball(nu, nu * 3 // 5); R = np.random.default_rng(seed + 5); Q = P * (1 + rough * noise(P * 1.25, seed)[:, None])
        for _ in range(int(12 * edgy)): d = R.normal(size=3); d /= np.linalg.norm(d); h = R.uniform(.62, .86); e = Q @ d - h; Q = Q - np.where(e > 0, e, 0)[:, None] * d * .92
        if flat: Q[:, 2] = np.where(Q[:, 2] > flat, flat + (Q[:, 2] - flat) * .12, Q[:, 2])
        Q = Q * (np.array(size) / 2); Q = Q @ np.array(RZ(rz).to_3x3()).T + np.array(at, float); return s.put(Q, normals(Q, I, T), I, T, np.tile(np.array(rgb(col)), (len(Q), 1)), kind)
    def land(s, x, y, f, col, kind="earth", n=(60, 40), a=0.):
        """ground as a height field: x=(from, to), y=(from, to), f(X, Y) -> Z; col may be a function (X, Y, Z) -> rgb rows"""
        X, Y = np.meshgrid(np.linspace(*x, n[0]), np.linspace(*y, n[1]), indexing="ij"); Z = f(X, Y); P = np.stack([X, Y, Z], -1).reshape(-1, 3).astype(float); i = np.arange(n[0] * n[1]).reshape(n); q = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); I = q.ravel().astype(np.int32); T = np.full(len(q), 4, np.int32); C = np.tile(np.array(rgb(col, a)), (len(P), 1)) if isinstance(col, (str, tuple)) else np.concatenate([col(P[:, 0], P[:, 1], P[:, 2]), np.full((len(P), 1), a)], 1); return s.put(P, normals(P, I, T), I, T, C, kind)
    def make(s, name="b", ink=None):
        def mesh(P, N, I, T, C, K, S, mats):
            me = bpy.data.meshes.new(name); me.vertices.add(len(P)); me.vertices.foreach_set("co", P.astype(np.float32).ravel()); me.loops.add(len(I)); me.loops.foreach_set("vertex_index", I); me.polygons.add(len(T)); me.polygons.foreach_set("loop_start", np.concatenate([[0], np.cumsum(T)[:-1]]).astype(np.int32)); [me.materials.append(q) for q in mats]; me.polygons.foreach_set("material_index", K); me.polygons.foreach_set("use_smooth", S); me.update(calc_edges=True); me.color_attributes.new("Col", "FLOAT_COLOR", "POINT").data.foreach_set("color", C.astype(np.float32).ravel()); me.normals_split_custom_set_from_vertices(N.astype(np.float32)); me.update(); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); MADE.append(o); o["name"] = name; return o
        A = [np.concatenate(x) for x in (s.P, s.N, s.I, s.T, s.C, s.K, s.S)]; o = mesh(*A, [stuff(k) for k in s.M]); w = s.ink if ink is None else ink; L = [q for q, k in enumerate(s.K) if s.M[k[0]] not in NOINK] if len(s.K) else []
        if w and L:
            P, N, I, T, at, nv = [], [], [], [], np.cumsum([0] + [len(p) for p in s.P]), 0
            for q in L: P.append(s.P[q] + s.N[q] * w); N.append(-s.N[q]); I.append((s.I[q] - at[q])[::-1] + nv); T.append(s.T[q][::-1]); nv += len(s.P[q])
            P, N, I, T = (np.concatenate(x) for x in (P, N, I, T)); h = mesh(P, N, I.astype(np.int32), T, np.zeros((len(P), 4)), np.zeros(len(T), np.int32), np.ones(len(T), bool), [inkm()]); h.visible_shadow = False; h.parent = o; h["line"] = 1
        return o
def words(t, size, col, loc, rot=(PI / 2, 0, 0), kind="plain", depth=.012, align="CENTER", a=0.):
    """letters as real things: signs, boards"""
    c = bpy.data.curves.new("t", "FONT"); c.body = t; c.size = size; c.align_x = align; c.align_y = "CENTER"; c.extrude = depth; c.resolution_u = 3; o = bpy.data.objects.new("t", c); bpy.context.scene.collection.objects.link(o); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o); me.materials.clear(); me.materials.append(stuff(kind)); me.color_attributes.new("Col", "FLOAT_COLOR", "POINT").data.foreach_set("color", list(rgb(col, a)) * len(me.vertices)); o = bpy.data.objects.new("text", me); bpy.context.scene.collection.objects.link(o); MADE.append(o); o.location = loc; o.rotation_euler = rot; return o
