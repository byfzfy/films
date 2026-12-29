"""Block worlds of the Roblox Style: finished places built only by this file (our own designs, no game assets).
  world.py of a film:   from places import *;  classroom("class");  thing("box", "ballotbox");  LOOKS = {k: ALL[k] for k in ("indoor_day", "night")}
A place is a function place(name, **choices). Registers: SETS, AIR, LAMPS, PARTS, MOVING, FRONT (rooms/kit.py), here also SWAY, DRIFT, CROWD, THINGS, WHEELS.
Axes: x right, y away from the camera, z up, metres. People act around x -1 .. 1, y -1 .. 1; the camera looks from y < 0.
engine.py calls fog(...) and live(...) for every picture, and world.move (= move here) for lamps and parts.
Two bodies: BODY = "classic" (wide, short legs; the default) or "toon" in shots.py. CV(a, b) = a for toon, b for classic. Doors, seats, tables, aisles, vehicles and small things have an own size for each body; the toon numbers never change.
Classic, SIZE 1: 2.05 m high, 1.6 m wide with the arms; sitting: seat .46 high, the feet reach .85 m forward, table top .70. Rooms for children (classroom, swings) are built for SIZE .78.
SEATS[place] = [(x, y, degrees), ...]: stand a person there with "situp" or "sittype"; they sit right.  RIDES[kind] = [(x, y, z)] for ride="""
import math, random, sys, os
import bpy, numpy as np
from mathutils import Matrix, Vector
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")]
import people
from people import rbox, shade
from toonrig import clamp, lin, mix, ss
from rooms import kit
from rooms.kit import SETS, AIR, MOVING, LAMPS, PARTS, FRONT, WIND, Room, air, front, kids, lamp, part, TR, glow
from looks import LOOKS as ALL, hills, slope
import cinema
PI = math.pi; RX, RY, RZ = people.RX, people.RY, people.RZ; DUST = {}; SWAY, DRIFT, CROWD, AUTO, THINGS, WHEELS, BACK = {}, {}, {}, {}, {}, {}, {}; rnd = random.Random(7); NOW = kit.NOW
BODYIS = [getattr(sys.modules.get("shots"), "BODY", "classic")]; SEATS, EMPTY, RIDES = {}, {}, {}
def CV(toon, classic): return classic if BODYIS[0] == "classic" else toon
def seat(x, y, deg=-90): CV(0, 1) and SEATS.setdefault(NOW[0], []).append((round(x, 3), round(y, 3), round(deg, 1)))

# ------------------------------------------------------------------ materials (colour in the mesh, like people.stuff) and the shared air
_V = {}
def _group():
    g = bpy.data.node_groups.get("BK_AIR")
    if g: return g
    g = bpy.data.node_groups.new("BK_AIR", "ShaderNodeTree"); g.interface.new_socket("Shader", in_out="INPUT", socket_type="NodeSocketShader"); g.interface.new_socket("Shader", in_out="OUTPUT", socket_type="NodeSocketShader"); n, l = g.nodes, g.links; i, o, c, e, m = [n.new(k) for k in ("NodeGroupInput", "NodeGroupOutput", "ShaderNodeCameraData", "ShaderNodeEmission", "ShaderNodeMixShader")]; e.name = "col"
    def M(op, a, b=None):
        q = n.new("ShaderNodeMath"); q.operation = op
        for k, v in enumerate((a, b)):
            if v is None: continue
            if isinstance(v, (int, float)): q.inputs[k].default_value = v
            else: l.new(v, q.inputs[k])
        return q.outputs[0]
    V = {}
    for k, d in (("start", 10.), ("len", 40.), ("amt", .5)): q = n.new("ShaderNodeValue"); q.name = k; q.outputs[0].default_value = d; V[k] = q.outputs[0]
    f = M("MULTIPLY", M("SUBTRACT", 1., M("EXPONENT", M("DIVIDE", M("MULTIPLY", M("MAXIMUM", M("SUBTRACT", c.outputs["View Distance"], V["start"]), 0.), -1.), V["len"]))), V["amt"]); l.new(f, m.inputs[0]); l.new(i.outputs[0], m.inputs[1]); l.new(e.outputs[0], m.inputs[2]); l.new(m.outputs[0], o.inputs[0]); return g
def _shared(k, d=0.):
    """one number used by many materials (time for the water, night for the windows)"""
    g = bpy.data.node_groups.get("BK_" + k)
    if not g: g = bpy.data.node_groups.new("BK_" + k, "ShaderNodeTree"); g.interface.new_socket("v", in_out="OUTPUT", socket_type="NodeSocketFloat"); v = g.nodes.new("ShaderNodeValue"); v.name = "v"; v.outputs[0].default_value = d; g.links.new(v.outputs[0], g.nodes.new("NodeGroupOutput").inputs[0])
    return g
def _num(m, k): q = m.node_tree.nodes.new("ShaderNodeGroup"); q.node_tree = _shared(k); return q.outputs[0]
def _air(m):
    n, l = m.node_tree.nodes, m.node_tree.links; o = next(q for q in n if q.type == "OUTPUT_MATERIAL"); s = o.inputs[0].links[0].from_socket; g = n.new("ShaderNodeGroup"); g.node_tree = _group(); l.new(s, g.inputs[0]); l.new(g.outputs[0], o.inputs[0]); m["air"] = 1
_seen = {}
def fog(col, start, length, amount):
    """the air of the picture: far things take its colour. Called for every picture"""
    for m in people._M.values():
        if "air" not in m: _air(m)
    n = _group().nodes; v = (tuple(col), start, length, amount)
    if _seen.get("fog") != v: _seen["fog"] = v; n["col"].inputs[0].default_value = (*col[:3], 1); n["start"].outputs[0].default_value = start; n["len"].outputs[0].default_value = length; n["amt"].outputs[0].default_value = amount
def _mk(k):
    m = bpy.data.materials.new("bk_" + k); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; b = n["Principled BSDF"]; a = n.new("ShaderNodeAttribute"); a.attribute_name = "Col"; src = a.outputs["Color"]; tc = n.new("ShaderNodeTexCoord").outputs["Object"]
    rough, spec, sc, var, bump = dict(block=(.72, .25, .9, .10, 0), grass=(.95, .08, .55, .26, 0), leaf=(.85, .15, 1.6, .22, .25), stone=(.88, .22, 1.7, .20, .30), wood=(.55, .30, 1., .17, .06), woody=(.55, .30, 1., .17, .06), woodz=(.55, .30, 1., .17, .06), tile=(.17, .55, .8, .06, 0), sand=(.95, .1, 1.1, .12, .12), snow=(.7, .3, .7, .05, .10), metalb=(.34, .6, 2., .06, 0), glass=(.07, .9, .5, .10, 0), lampg=(.5, 0, 1., 0, 0), water=(.06, .8, .35, .10, 0), cloud=(1., 0, .4, .04, 0), chalk=(.9, .1, 2.2, .14, 0)).get(k, (.5, .3, 1., 0, 0))
    if CV(0, 1): rough, spec, sc, var, bump = dict(grass=(.85, .12, .30, .07, 0), leaf=(.70, .20, .8, .04, 0), stone=(.62, .30, .5, .04, 0), wood=(.50, .34, .8, .05, 0), woody=(.50, .34, .8, .05, 0), woodz=(.50, .34, .8, .05, 0), tile=(.22, .5, .8, .03, 0), sand=(.85, .12, .6, .05, 0), snow=(.60, .3, .5, .03, 0), metalb=(.36, .55, 1., 0, 0), glass=(.10, .8, .5, .05, 0), cloth=(.70, .22, 1., 0, 0), skin=(.50, .30, 1., 0, 0), hair=(.45, .38, 1., 0, 0), plastic=(.36, .42, 1., 0, 0), block=(.46, .36, 1., 0, 0)).get(k, (rough, spec, sc, var, bump))   # plain plastic, no grain
    b.inputs["Roughness"].default_value = rough; b.inputs["Specular IOR Level"].default_value = spec; mp = n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = dict(wood=(.8, 11, 11), woody=(11, .8, 11), woodz=(11, 11, .8)).get(k, (1, 1, 1)); l.new(tc, mp.inputs[0])
    if var: t = n.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = sc; t.inputs["Detail"].default_value = 3; l.new(mp.outputs[0], t.inputs["Vector"]); r = n.new("ShaderNodeMapRange"); r.inputs[1].default_value = .3; r.inputs[2].default_value = .7; r.inputs[3].default_value = 1 - var; r.inputs[4].default_value = 1 + var; l.new(t.outputs[0], r.inputs[0]); v = n.new("ShaderNodeVectorMath"); v.operation = "SCALE"; l.new(src, v.inputs[0]); l.new(r.outputs[0], v.inputs["Scale"]); src = v.outputs[0]
    if bump: t = n.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = dict(leaf=9, sand=30, snow=5).get(k, 6); t.inputs["Detail"].default_value = 4; l.new(mp.outputs[0], t.inputs["Vector"]); q = n.new("ShaderNodeBump"); q.inputs["Strength"].default_value = bump; q.inputs["Distance"].default_value = .03; l.new(t.outputs[0], q.inputs["Height"]); l.new(q.outputs[0], b.inputs["Normal"])
    if k == "metalb": b.inputs["Metallic"].default_value = CV(.65, .25)
    if k == "glass": x = n.new("ShaderNodeMath"); x.operation = "MULTIPLY"; l.new(a.outputs["Alpha"], x.inputs[0]); l.new(_num(m, "night"), x.inputs[1]); y = n.new("ShaderNodeMath"); y.operation = "MULTIPLY"; t = n.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = .55; t.inputs["Detail"].default_value = 0; l.new(tc, t.inputs["Vector"]); r = n.new("ShaderNodeMapRange"); r.inputs[1].default_value = .32; r.inputs[2].default_value = .68; r.inputs[3].default_value = .55; r.inputs[4].default_value = 1.25; l.new(t.outputs[0], r.inputs[0]); l.new(r.outputs[0], y.inputs[1]); l.new(x.outputs[0], y.inputs[0]); b.inputs["Emission Color"].default_value = (1, .52, .16, 1); l.new(y.outputs[0], b.inputs["Emission Strength"])
    if k == "lampg": l.new(a.outputs["Color"], b.inputs["Emission Color"]); x = n.new("ShaderNodeMath"); x.operation = "MULTIPLY"; x.inputs[1].default_value = 3.; l.new(a.outputs["Alpha"], x.inputs[0]); l.new(x.outputs[0], b.inputs["Emission Strength"])
    if k == "cloud": l.new(a.outputs["Color"], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = .10; b.inputs["Subsurface Weight"].default_value = .4; b.inputs["Subsurface Radius"].default_value = (1, 1, 1)
    if k == "leaf": b.inputs["Subsurface Weight"].default_value = .15; b.inputs["Subsurface Radius"].default_value = (.1, .2, .04)
    if k == "water":  # two sets of small waves that move against each other
        T = _num(m, "time"); H = []
        for s, d in ((1.3, (.10, .16, .3)), (3.4, (-.22, .10, .4))): w = n.new("ShaderNodeTexNoise"); w.inputs["Scale"].default_value = s; w.inputs["Detail"].default_value = 2; q = n.new("ShaderNodeVectorMath"); q.operation = "SCALE"; q.inputs[0].default_value = d; l.new(T, q.inputs["Scale"]); p = n.new("ShaderNodeVectorMath"); l.new(tc, p.inputs[0]); l.new(q.outputs[0], p.inputs[1]); l.new(p.outputs[0], w.inputs["Vector"]); H.append(w.outputs[0])
        h = n.new("ShaderNodeMath"); h.operation = "ADD"; l.new(H[0], h.inputs[0]); l.new(H[1], h.inputs[1]); q = n.new("ShaderNodeBump"); q.inputs["Strength"].default_value = .55; q.inputs["Distance"].default_value = .10; l.new(h.outputs[0], q.inputs["Height"]); l.new(q.outputs[0], b.inputs["Normal"])
    l.new(src, b.inputs["Base Color"]); return m
def mat(k):
    q = CV(k, "c:" + k)
    if q not in people._M: people._M[q] = _mk(k)
    return people._M[q]

# ------------------------------------------------------------------ the mesh builder: thousands of blocks in one object
_G = {}
def _np(P, N, F): return np.array([tuple(p) for p in P], np.float64), np.array([tuple(p) for p in N], np.float64), np.array([i for f in F for i in f], np.int32), np.array([len(f) for f in F], np.int32)
def g_box(size, r, n):
    k = ("b", *(round(x, 4) for x in size), round(r, 4), n)
    if k not in _G: _G[k] = _np(*rbox([max(x / 2, .001) for x in size], min(r, min(size) * .48), n))
    return _G[k]
def g_ball(nu=14, nv=8):
    if ("s", nu) not in _G: m = people.Mesh(); m.ball(1, (0, 0, 0), "#ffffff", nu=nu, nv=nv); _G["s", nu] = _np(m.P, m.N, m.F)
    return _G["s", nu]
def g_rod(r, L, r2, nu=12):
    k = ("r", round(r, 4), round(L, 4), round(r2, 4), nu)
    if k not in _G: m = people.Mesh(); m.rod((0, 0, 0), (0, 0, L), r, "#ffffff", r2=r2, nu=nu); _G[k] = _np(m.P, m.N, m.F)
    return _G[k]
rgb = lambda c, a=0.: (*lin(c), a) if isinstance(c, str) else (*c[:3], c[3] if len(c) > 3 else a)
def vary(c, k=.06): return shade(c, 1 + rnd.uniform(-k, k))
class Big:
    def __init__(s): s.P, s.N, s.I, s.T, s.C, s.K, s.M, s.nv = [], [], [], [], [], [], [], 0
    def _kind(s, k):
        if k not in s.M: s.M.append(k)
        return s.M.index(k)
    def put(s, P, N, I, T, C, kind): s.P.append(P); s.N.append(N); s.I.append(I + s.nv); s.T.append(T); s.C.append(C); s.K.append(np.full(len(T), s._kind(kind), np.int32)); s.nv += len(P); return s
    def add(s, geo, col, kind="block", m=None, warp=None, a=0.):
        P, N, I, T = geo
        if warp: P = np.stack(np.broadcast_arrays(*warp(P[:, 0], P[:, 1], P[:, 2])), 1).astype(np.float64)
        if m is not None: A = np.array(m); R = A[:3, :3]; P = P @ R.T + A[:3, 3]; N = N @ np.linalg.inv(R); N = N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
        return s.put(P, N, I, T, np.tile(np.array(rgb(col, a)), (len(P), 1)), kind)
    def box(s, size, at=(0, 0, 0), col="#ffffff", kind="block", r=.03, rz=0., rot=None, n=1, warp=None, a=0.): return s.add(g_box(size, r, n), col, kind, TR(at) @ (rot or (RZ(rz) if rz else Matrix())), warp, a)
    def on(s, size, x, y, z, col, kind="block", **k): return s.box(size, (x, y, z + size[2] / 2), col, kind, **k)   # stands on height z
    def ball(s, r, at, col, kind="block", sca=(1, 1, 1), nu=14): return s.add(g_ball(nu, 8 if nu < 18 else 11), col, kind, TR(at) @ Matrix.Diagonal((r * sca[0], r * sca[1], r * sca[2], 1)))
    def rod(s, a, b, r, col, kind="block", r2=None, nu=12, a_=0.): a, b = Vector(a), Vector(b); return s.add(g_rod(r, (b - a).length, r if r2 is None else r2, nu), col, kind, TR(a) @ (b - a).to_track_quat("Z", "Y").to_matrix().to_4x4(), a=a_)
    def many(s, geo, pos, sca, rz, cols, kind):
        """the same block many times: pos (K, 3), sca (K, 3) or (K,), rz (K,), cols (K, 3)"""
        P, N, I, T = geo; pos = np.asarray(pos, float); K = len(pos); sca = np.asarray(sca, float); sca = np.repeat(sca[:, None], 3, 1) if sca.ndim == 1 else sca; c, q = np.cos(rz), np.sin(rz); p = P[None] * sca[:, None]; X = p[..., 0] * c[:, None] - p[..., 1] * q[:, None]; Y = p[..., 0] * q[:, None] + p[..., 1] * c[:, None]; p = np.stack([X, Y, p[..., 2]], -1) + pos[:, None]; m = N[None] / sca[:, None]; X = m[..., 0] * c[:, None] - m[..., 1] * q[:, None]; Y = m[..., 0] * q[:, None] + m[..., 1] * c[:, None]; m = np.stack([X, Y, m[..., 2]], -1); m /= np.linalg.norm(m, axis=-1, keepdims=True); cols = np.asarray(cols, float); cols = np.concatenate([cols, np.zeros((K, 4 - cols.shape[1]))], 1)
        return s.put(p.reshape(-1, 3), m.reshape(-1, 3), (I[None] + np.arange(K)[:, None] * len(P)).ravel().astype(np.int32), np.tile(T, K), np.repeat(cols, len(P), 0), kind)
    def take(s, o, k=1.):
        """everything of another builder, k times as large"""
        m = np.array([s._kind(q) for q in o.M], np.int32); P = np.concatenate(o.P) * k; s.P.append(P); s.N += o.N; s.I.append(np.concatenate(o.I) + s.nv); s.T += o.T; s.C += o.C; s.K.append(m[np.concatenate(o.K)]); s.nv += len(P); return s
    def make(s, name="b", mesh=False):
        me = bpy.data.meshes.new(name); P, N, I, T, C, K = (np.concatenate(x) for x in (s.P, s.N, s.I, s.T, s.C, s.K)); me.vertices.add(len(P)); me.vertices.foreach_set("co", P.astype(np.float32).ravel()); me.loops.add(len(I)); me.loops.foreach_set("vertex_index", I); me.polygons.add(len(T)); me.polygons.foreach_set("loop_start", np.concatenate([[0], np.cumsum(T)[:-1]]).astype(np.int32)); [me.materials.append(mat(k) if k not in (("skin", "cloth", "hair", "plastic", "metal", "face", "glow") if CV(1, 0) else ("metal", "face", "glow")) else people.stuff(k)) for k in s.M]; me.polygons.foreach_set("material_index", K); me.polygons.foreach_set("use_smooth", np.ones(len(T), bool)); me.update(calc_edges=True)
        me.color_attributes.new("Col", "FLOAT_COLOR", "POINT").data.foreach_set("color", C.astype(np.float32).ravel()); me.normals_split_custom_set_from_vertices(N.astype(np.float32)); me.update()
        return me if mesh else thing_ob(name, me)
def thing_ob(name, me): o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o
def words(t, size, col, loc, rot=(PI / 2, 0, 0), kind="block", depth=.012, align="CENTER"):
    """letters as real things: signs, names on a board"""
    c = bpy.data.curves.new("t", "FONT"); c.body = t; c.size = size; c.align_x = align; c.align_y = "CENTER"; c.extrude = depth; c.resolution_u = 3; o = bpy.data.objects.new("t", c); bpy.context.scene.collection.objects.link(o); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o); me.materials.clear(); me.materials.append(mat(kind)); at = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", list(rgb(col, 1.)) * len(me.vertices)); o = thing_ob("text", me); o.location = loc; o.rotation_euler = rot; return o

# ------------------------------------------------------------------ what lives by itself
def sway(o, amp=.02): SWAY.setdefault(NOW[0], []).append((o, o.matrix_world.copy() if o.matrix_world != Matrix() else o.matrix_basis.copy(), rnd.uniform(0, 6.3), amp)); MOVING[NOW[0]].append(o); return o
def live(s, tr, T, kv, ni):
    """trees, clouds, water, windows and crowds of the set of this scene"""
    if "key" not in _seen: _seen["key"] = 1; _keylink()
    k = s["set"]; _shared("time").nodes["v"].outputs[0].default_value = T
    if _seen.get("n") != ni: _seen["n"] = ni; _shared("night").nodes["v"].outputs[0].default_value = ni
    w = s.get("wind", 1.)
    for o, m, p, a in SWAY.get(k, ()): o.matrix_world = m @ RX(a * w * (math.sin(T * 1.1 + p) + .4 * math.sin(T * 2.7 + p * 2))) @ RY(a * w * (.6 + math.sin(T * .9 + p * 1.7)))
    for o, m, v, x0, x1 in DRIFT.get(k, ()): q = m.copy(); x = m.translation.x + v * T; q.translation.x = x0 + (x - x0) % (x1 - x0); o.matrix_world = q
    c = s.get("crowd", "idle")
    for i, (b, al, ar, m, p, h) in enumerate(CROWD.get(k, ())):
        z = r = y = 0.; up = .15 + .06 * math.sin(T * 1.6 + p)
        if c == "cheer": f = 1.7 + .3 * math.sin(p * 7); z = .16 * abs(math.sin(T * f * PI / 1.6 + p)); up = 2.75 + .22 * math.sin(T * 9 + p); r = .05 * math.sin(T * 4 + p)
        elif c == "panic": z = .06 * abs(math.sin(T * 9 + p)); up = 2.3 + .5 * math.sin(T * 13 + p); r = .10 * math.sin(T * 7 + p); y = .7 * math.sin(T * 2.1 + p)
        elif c == "watch": r = .012 * math.sin(T * 1.2 + p); up = .1
        else: r = .025 * math.sin(T * 1.3 + p); y = .25 * math.sin(T * .5 + p)
        if CV(0, 1) and c not in ("cheer", "panic"): up *= .35
        M = m @ TR((0, 0, z)) @ RZ(y) @ RX(r); b.matrix_world = M
        for o, sy in ((al, 1), (ar, -1)): o.matrix_world = M @ TR((0, sy * CV(.31, .585), CV(1.30, 1.45))) @ RX(sy * up)
    for o, y0 in BACK.pop(k, ()):   # a wall behind the camera: a driver makes it vanish while the camera stands outside
        for a in range(3): d = o.driver_add("scale", a).driver; d.type = "SCRIPTED"; v = d.variables.new(); v.name = "c"; v.type = "TRANSFORMS"; v.targets[0].id = bpy.context.scene.camera; v.targets[0].transform_type = "LOC_Y"; d.expression = f"1.0 if c > {y0} else 0.0001"
def wheels(k, d):
    for o, m, r in WHEELS.get(k, ()): o.matrix_basis = m @ RY(d / r)
def auto(name, *a, **k): AUTO.setdefault(NOW[0], set()).add(name); return lamp(name, *a, **k)   # a lamp that burns by itself when it is night
def move(s, tr, T, ni, CAST, kv):
    A = AUTO.get(s["set"], ()); L = {**{k: ni for k in A}, **(s.get("lamps") or {})}; kit.move(dict(s, lamps=L), tr, T, ni, CAST, kv)

def nokey(*O):
    """ceilings: they stop the sun, but not the soft light of the camera (it hangs above them)"""
    c = bpy.data.collections.get("BK_NOKEY") or bpy.data.collections.new("BK_NOKEY")
    for o in O: MOVING[NOW[0]].append(o); c.objects.link(o)
def _keylink():
    c = bpy.data.collections.get("BK_NOKEY")
    if not c: return
    for q in c.collection_objects: q.light_linking.link_state = "EXCLUDE"
    for o in bpy.data.objects:
        if o.type == "LIGHT" and o.data.type == "AREA" and abs(o.data.size - 3) < .01: o.light_linking.blocker_collection = c

# ------------------------------------------------------------------ small people for crowds: three pieces each, the bodies are shared
_C = []
SKIN = ("#f0c39c", "#d99a6c", "#b9754a", "#8a5634", "#f6d3b2"); HAIR = ("#2a1f22", "#5a3420", "#c4602c", "#e6bc62", "#20222e", "#7a4a2a"); TOPS = ("#e2574c", "#3f8fd0", "#f0b429", "#4fa86a", "#8f6fe0", "#ef7fa8", "#f2efe6", "#ff8a3c")
def _mini():
    if _C: return _C
    R = random.Random(4)
    if CV(0, 1):   # the same body as the classic people: box torso, box arms and legs, small head
        for i in range(9):
            sk, hc, tp, pa = SKIN[i % 5], HAIR[(i * 2 + 1) % 6], TOPS[i % 8], ("#39405e", "#4a3f6a", "#5a4a3a")[i % 3]; g = Big(); [g.box((.38, .385, .77), (0, sy * .197, .39), pa, "plastic", .02) for sy in (1, -1)]; g.box((.39, .78, .78), (0, 0, 1.165), tp, "plastic", .02); i % 2 and g.box((.40, .79, .14), (0, 0, 1.20), TOPS[(i + 3) % 8], "plastic", .01); g.box((.47, .47, .46), (0, 0, 1.785), sk, "skin", .10, n=3)
            [g.box((.014, .055, .10), (.234, sy * .085, 1.81), "#17131c", "plastic", .006) for sy in (1, -1)]; g.box((.014, .15, .035), (.234, 0, 1.68), "#5a1f22", "plastic", .006); g.box((.54, .54, .16), (-.01, 0, 1.985), hc, "hair", .05); g.box((.16, .53, .30 if i % 3 else .55), (-.20, 0, 1.80 if i % 3 else 1.68), hc, "hair", .04); g.box((.10, .50, .12), (.21, 0, 1.955), shade(hc, 1.08), "hair", .03)
            a = Big(); a.box((.38, .385, .42), (0, 0, -.11), tp, "plastic", .02); a.box((.378, .383, .35), (0, 0, -.49), sk, "skin", .02); _C.append((g.make("mini", True), a.make("miniarm", True)))
        return _C
    for i in range(9):
        sk, hc, tp, pa = SKIN[i % 5], HAIR[(i * 2 + 1) % 6], TOPS[i % 8], ("#39405e", "#4a3f6a", "#5a4a3a")[i % 3]; g = Big(); [g.box((.17, .17, .80), (0, sy * .105, .45), pa, "cloth", .04, n=2) for sy in (1, -1)]; [g.box((.28, .17, .11), (.04, sy * .105, .06), "#f2f0ea", "plastic", .04, n=2) for sy in (1, -1)]; g.box((.28, .46, .54), (0, 0, 1.11), tp, "cloth", .06, n=2); i % 2 and g.box((.29, .47, .10), (0, 0, 1.16), TOPS[(i + 3) % 8], "cloth", .02); g.box((.49, .57, .54), (.02, 0, 1.70), sk, "skin", .10, n=3)
        [g.box((.014, .065, .10), (.268, sy * .12, 1.71), "#17131c", "plastic", .006) for sy in (1, -1)]; [g.box((.008, .022, .028), (.277, sy * .12 + .012, 1.735), "#ffffff", "plastic", .003) for sy in (1, -1)]; g.box((.014, .15, .030), (.268, 0, 1.555), "#5a1f22", "plastic", .006)
        g.box((.53, .62, .18), (-.01, 0, 1.96), hc, "hair", .07, n=2); g.box((.14, .61, .42 if i % 3 else .75), (-.22, 0, 1.76 if i % 3 else 1.62), hc, "hair", .05, n=2); [g.box((.08, .13, .13), (.25, -.20 + .135 * j, 1.915), shade(hc, 1 + .1 * (j % 2)), "hair", .03, rot=RX(.1 * (j - 1.5))) for j in range(4)]
        a = Big(); a.box((.15, .15, .52), (0, 0, -.22), tp, "cloth", .045, n=2); a.box((.12, .11, .16), (0, 0, -.55), sk, "skin", .035, n=2); _C.append((g.make("mini", True), a.make("miniarm", True)))
    return _C
def crowd(spots, seed=1, size=.92):
    """spots: [(x, y, z, degrees they look)]"""
    R = random.Random(seed); C = _mini()
    for x, y, z, a in spots: b, r = C[R.randrange(9)]; k = size * R.uniform(.88, 1.06); O = [thing_ob("cr", b), thing_ob("ca", r), thing_ob("ca", r)]; MOVING[NOW[0]] += O; CROWD.setdefault(NOW[0], []).append((*O, TR((x, y, z)) @ RZ(math.radians(a)) @ Matrix.Scale(k, 4), R.uniform(0, 6.3), k))
rows = lambda n, x0, x1, y, z, deg, j=.12: [(x0 + (x1 - x0) * (i + .5) / n + rnd.uniform(-j, j), y + rnd.uniform(-j, j) * .5, z, deg + rnd.uniform(-12, 12)) for i in range(n)]

# ------------------------------------------------------------------ nature
GREEN = ("#5f9a3e", "#6fae46", "#528a3a", "#7dbb50")
def lawn(g, x0, x1, y0, y1, c="#5c9a3c", z=0., tufts=900, th=.5, clear=lambda x, y: False, flowers=0):
    """ground slab with tufts of grass; clear(x, y) keeps paths and the acting place free"""
    g.box((x1 - x0, y1 - y0, th), ((x0 + x1) / 2, (y0 + y1) / 2, z - th / 2), c, "grass", .02); R = np.random.default_rng(int(abs(x0 * 7 + y1 * 13)) + 3); q = np.stack([R.uniform(x0 + .1, x1 - .1, tufts), R.uniform(y0 + .1, y1 - .1, tufts)], 1); q = q[[not clear(*p) for p in q]]
    if CV(0, 1):   # large plain squares in two greens, few thick tufts, square flowers
        q = q[:len(q) // 7]; flowers = round(flowers * .5); s = 2.; X, Y = [v.ravel() for v in np.meshgrid(np.arange(x0 + s / 2, x1, s), np.arange(y0 + s / 2, y1, s))]; i = (np.round(X / s - .5) + np.round(Y / s - .5)).astype(int) % 2 == 0; X, Y = X[i], Y[i]; K = len(X); K and g.many(g_box((s, s, .012), .004, 1), np.stack([X, Y, np.full(K, z + .001)], 1), np.ones(K), np.zeros(K), np.array([lin(shade(c, 1.10))] * K), "grass"); big = R.uniform(.8, 1.4, len(q))
        if len(q): P = np.concatenate([q, np.full((len(q), 1), z + .07)], 1); C = np.array([lin(shade(c, f)) for f in (.90, 1.16, 1.28)])[R.integers(0, 3, len(q))]; [g.many(g_box((.10, .10, .22), .012, 1), P + np.array([dx, dy, 0]) * big[:, None], np.stack([big, big, big * h], 1), np.zeros(len(q)), C, "leaf") for dx, dy, h in ((0, 0, 1.), (.11, .03, .65))]
        if flowers and len(q): f = q[R.permutation(len(q))[:flowers]] + .18; P = np.concatenate([f, np.full((len(f), 1), z)], 1); one = np.ones(len(f)); g.many(g_box((.05, .05, .20), .008, 1), P + [0, 0, .10], one, one * 0, np.array([lin("#3f8a34")] * len(f)), "leaf"); C = np.array([lin(h) for h in ("#ffd84a", "#ff7a8a", "#ffffff", "#b98cff")])[R.integers(0, 4, len(f))]; g.many(g_box((.20, .20, .10), .02, 1), P + [0, 0, .24], one, one * 0, C, "leaf"); g.many(g_box((.09, .09, .04), .01, 1), P + [0, 0, .30], one, one * 0, np.array([lin("#f2a13a")] * len(f)), "leaf")
        return
    if len(q): k = R.uniform(.5, 1.25, len(q)); P = np.concatenate([q, np.full((len(q), 1), z + .045)], 1); C = np.array([lin(shade(c, f)) for f in (.86, 1.0, 1.14, 1.26)])[R.integers(0, 4, len(q))]; geo = g_box((.05, .03, .15), .012, 1); [g.many(geo, P + np.array([dx, dy, 0]) * k[:, None], np.stack([k, k, k * h], 1), R.uniform(0, 3, len(q)), C, "leaf") for dx, dy, h in ((0, 0, 1.), (.06, .02, .7), (-.05, .03, .8))]
    if flowers and len(q):
        f = q[R.permutation(len(q))[:flowers]]; P = np.concatenate([f, np.full((len(f), 1), z)], 1); one = np.ones(len(f)); g.many(g_box((.018, .018, .16), .004, 1), P + [0, 0, .08], one, one * 0, np.array([lin("#3f7a34")] * len(f)), "leaf"); C = np.array([lin(h) for h in ("#ffd84a", "#ff7a8a", "#ffffff", "#b98cff")])[R.integers(0, 4, len(f))]; g.many(g_box((.085, .085, .05), .02, 1), P + [0, 0, .18], one, R.uniform(0, 1.5, len(f)), C, "leaf"); g.many(g_box((.035, .035, .03), .01, 1), P + [0, 0, .21], one, one * 0, np.array([lin("#f2a13a")] * len(f)), "leaf")
def terrace(g, x0, x1, y0, y1, h, cell=2., cols=GREEN, side="#8a6442", step=.5, base=-1., kind="grass"):
    """hills of blocks: h(x, y) -> height, rounded to steps"""
    X, Y = np.meshgrid(np.arange(x0 + cell / 2, x1, cell), np.arange(y0 + cell / 2, y1, cell)); X, Y = X.ravel(), Y.ravel(); Z = np.array([round(h(a, b) / step) * step for a, b in zip(X, Y)]); ok = Z > base + .05; X, Y, Z = X[ok], Y[ok], Z[ok]; K = len(X)
    if not K: return
    H = Z - base; one = np.ones(K); R = np.random.default_rng(5); g.many(g_box((cell, cell, 1), 0.001, 1), np.stack([X, Y, base + (H - .3) / 2], 1), np.stack([one * .985, one * .985, np.maximum(H - .3, .05)], 1), one * 0, np.array([lin(shade(side, f)) for f in (.9, 1., 1.1)])[R.integers(0, 3, K)], "stone"); g.many(g_box((cell, cell, .34), .07, 1), np.stack([X, Y, Z - .17], 1), one, one * 0, np.array([lin(c) for c in cols])[R.integers(0, len(cols), K)], kind)
_T = {}
def crown(kind, i, c):
    k = (kind, i, c)
    if k in _T: return _T[k]
    g = Big(); R = random.Random(i * 7 + len(kind)); S = lambda f: shade(c, f)
    if kind == "round" and CV(0, 1):   # a few big cubes
        [g.box((q, q, h), (x, y, z), S(f), "leaf", .07, 0) for q, h, x, y, z, f in ((1.75, 1.0, 0, 0, .62, .94), (1.25, .80, .08 * i, -.06, 1.42, 1.10), (.80, .70, -1.0 + .1 * i, .25, .52, 1.04), (.85, .72, .95, -.30, .62, .88), (.70, .45, -.12, -.72, .40, 1.14))]; _T[k] = g.make("crown", True); return _T[k]
    if kind == "bush" and CV(0, 1): [g.box((q, q * .95, h), (x, y, h / 2), S(f), "leaf", .06, 0) for q, h, x, y, f in ((.62, .58, 0, 0, 1.), (.48, .42, -.46, -.04, 1.12), (.50, .46, .47, .05, .90))]; _T[k] = g.make("crown", True); return _T[k]
    if kind == "round":
        g.box((1.5, 1.4, 1.05), (0, 0, .75), S(.95), "leaf", .22, .3 * i, n=2)
        for j in range(9): a = j * 2.4 + i; e = R.uniform(.2, 1.15); q = R.uniform(.6, .95); g.box((q, q * .95, q * .82), (math.cos(a) * .72 * math.cos(e * .6), math.sin(a) * .68 * math.cos(e * .6), .45 + e * .82), S(R.uniform(.84, 1.24)), "leaf", .16, a, n=2)
    if kind == "pine":
        for j in range(5): q = 1.75 * (1 - j * .185); g.box((q, q, .52), (0, 0, .20 + j * .46), S(.86 + .10 * j), "leaf", .08, .35 * j + i, warp=lambda x, y, z: (x * (1 - (z + .26) * .75), y * (1 - (z + .26) * .75), z))
        g.box((.20, .20, .24), (0, 0, 2.30), S(1.3), "leaf", .06)
    if kind == "palm":
        for j in range(8):
            a = j * PI / 4 + .2 * i; x = .04; z = .04; t = -.55 + .14 * (j % 2)
            for q in range(6): dx, dz = .30 * math.cos(t), -.30 * math.sin(t); g.box((.37, (.24, .36, .38, .33, .24, .13)[q], .055), (0, 0, 0), S(.84 + .08 * ((j + q) % 3)), "leaf", .025, rot=RZ(a) @ TR((x + dx / 2, 0, z + dz / 2)) @ RY(t)); x += dx; z += dz; t += .30
        [g.ball(.11, (.16 * math.cos(q * 2.1), .16 * math.sin(q * 2.1), -.05), "#7a4a2a", "wood") for q in range(3)]
    if kind == "bush": [g.box((R.uniform(.5, .75), R.uniform(.45, .65), R.uniform(.45, .62)), (-.45 + .3 * j, R.uniform(-.1, .1), .24 + .06 * (j % 2)), S(R.uniform(.88, 1.2)), "leaf", .13, R.uniform(-.4, .4), n=2) for j in range(4)]
    _T[k] = g.make("crown", True); return _T[k]
def leafy(kind, i, c, m, amp): o = thing_ob(kind, crown(kind, i, c)); o.matrix_world = m; o.matrix_basis = m; return sway(o, amp)
def tree(g, x, y, h=3.4, kind="round", c=None, k=1., z=0.):
    i = rnd.randrange(3); a = rnd.uniform(0, 6)
    if kind == "round": g.on((.30 * k, .30 * k, h * .62), x, y, z - .05, "#6d4a34", "woodz", r=.05); g.box((.16 * k, .16 * k, .8 * k), (x + .22 * k, y, z + h * .55), "#6d4a34", "woodz", r=.03, rot=RY(.7)); leafy(kind, i, c or rnd.choice(GREEN), TR((x, y, z + h * .52)) @ RZ(a) @ Matrix.Scale(k * h / 3.0, 4), .018)
    if kind == "pine": g.on((.24 * k, .24 * k, h * .3), x, y, z - .05, "#5d4030", "woodz", r=.04); leafy(kind, i, c or "#2f6f4c", TR((x, y, z + h * .20)) @ RZ(a) @ Matrix.Diagonal((k * h / 3.4, k * h / 3.4, h / 3.2, 1)), .012)
    if kind == "palm":
        for j in range(7): g.box((.25 - .012 * j, .25 - .012 * j, h / 6.4), (x + .035 * j * j * k * .55, y, z + h / 7 * (j + .5)), shade("#9a7148", .92 + .1 * (j % 2)), "woodz", r=.05, rot=RY(.02 * j))
        leafy(kind, i, c or "#4f9a4a", TR((x + .70 * k, y, z + h)) @ RZ(a) @ Matrix.Scale(k * 1.15, 4), .035)
    if kind == "birch":
        g.on((.17 * k, .17 * k, h * .9), x, y, z - .05, "#e6e0d2", "woodz", r=.04); [g.box((.18 * k, .18 * k, .04), (x, y, z + h * q), "#3a3436", "woodz", r=.004) for q in (.12, .25, .33, .47)]; leafy("round", i, c or "#8fb648", TR((x, y, z + h * .62)) @ RZ(a) @ Matrix.Scale(k * h / 4.2, 4), .02)
def bush(g, x, y, k=1., c=None, a=None): leafy("bush", rnd.randrange(3), c or rnd.choice(GREEN[:3]), TR((x, y, -.02)) @ RZ(rnd.uniform(-.4, .4) if a is None else a) @ Matrix.Scale(k, 4), .012)
def rock(g, x, y, k=1., c="#7d7f8c", z=0.): [g.box((.7 * k * q, .55 * k * q, .5 * k * q), (x + dx * k, y + dy * k, z + .2 * k * q), vary(c, .1), "stone", .10 * k, a, n=2) for dx, dy, q, a in ((0, 0, 1, .3), (.42, -.1, .62, 1.), (-.36, .08, .5, .1))]
def cloud(x, y, z, k=1., v=.12, x0=-45, x1=45):
    g = Big(); R = random.Random(int(x * 3 + y)); [g.box((1.9 * q, 1.2 * q, .95 * q), (dx, dy, dz), "#ffffff", "cloud", .28 * q, n=2) for dx, dy, dz, q in ((0, 0, 0, 1.2), (1.5, .1, -.12, .9), (-1.6, 0, -.15, .85), (.6, .1, .55, .8), (-.6, -.1, .42, .7), (2.6, .1, -.25, .5), (-2.7, 0, -.25, .55))]; o = g.make("cloud"); o.visible_shadow = False; m = TR((x, y, z)) @ Matrix.Scale(k, 4); MOVING[NOW[0]].append(o); DRIFT.setdefault(NOW[0], []).append((o, m, v, x0, x1))
def sky(n=6, y=38, z=13, seed=2): R = random.Random(seed); [cloud(-34 + 68 * (i + .5) / n + R.uniform(-3, 3), y + R.uniform(-4, 8), z + R.uniform(-3.5, 4.5), R.uniform(1., 2.1), R.uniform(.08, .2)) for i in range(n)]
def ridge(g, y=30, amp=5., c=GREEN, seed=0., x=34, step=.75, cell=3., base=-1.): terrace(g, -x, x, y, y + 12, lambda a, b: amp * (.45 + .30 * math.sin(a * .13 + seed) + .22 * math.sin(a * .31 + seed * 2) + .10 * math.sin(b * .5)) * clamp((b - y + 3) / 7), cell, c, side="#5c8a48", step=step, base=base)

# ------------------------------------------------------------------ streets and houses
def paving(g, x0, x1, y0, y1, s=.6, c="#b9b3aa", z=.05, kind="stone", gap=.03, th=.12):
    X, Y = np.meshgrid(np.arange(x0 + s / 2, x1, s), np.arange(y0 + s / 2, y1, s)); K = X.size; R = np.random.default_rng(3); g.many(g_box((s - gap, s - gap, th), .018, 1), np.stack([X.ravel(), Y.ravel(), np.full(K, z - th / 2)], 1), np.ones(K), np.zeros(K), np.array([lin(shade(c, f)) for f in (.92, 1., 1.06)])[R.integers(0, 3, K)], kind); g.box((x1 - x0, y1 - y0, th), ((x0 + x1) / 2, (y0 + y1) / 2, z - th / 2 - .02), shade(c, .55), kind, .005)
def road(g, x0, x1, y0, y1, c="#474a55", z=.0):
    g.box((x1 - x0, y1 - y0, .1), ((x0 + x1) / 2, (y0 + y1) / 2, z - .05), c, "stone", .01); m = (y0 + y1) / 2; [g.box((1.3, .13, .012), (x, m, z + .004), "#e8d48a", "block", .003) for x in np.arange(x0 + 1, x1, 2.6)]; [g.box((x1 - x0, .20, .16), ((x0 + x1) / 2, y, z + .02), "#a6a29c", "stone", .03) for y in (y0 - .10, y1 + .10)]
def pane(g, x, y, z, w=.9, h=1.1, frame="#f4efe4", lit=None, side=0, sill=True, cross=True):
    """window on a wall that looks to the camera (side 0) or sideways (side 1 = to the right, -1 = to the left)"""
    M = (lambda p: p) if not side else (lambda p: (x + side * -(p[1] - y), y + (p[0] - x), p[2])); S = (lambda q: q) if not side else (lambda q: (q[1], q[0], q[2])); lit = rnd.random() < .6 if lit is None else lit; B = lambda sz, p, *a, **k: g.box(S(sz), M(p), *a, **k)
    B((w, .06, h), (x, y - .01, z), vary("#7fb4dc", .10), "glass", r=.01, a=.9 * lit); [B((.09, .12, h + .16), (x + q * (w / 2 + .03), y - .03, z), frame, r=.02) for q in (-1, 1)]; [B((w + .20, .12, .09), (x, y - .03, z + q * (h / 2 + .03)), frame, r=.02) for q in (-1, 1)]; cross and (B((.05, .08, h), (x, y - .03, z), frame, r=.01), B((w, .08, .05), (x, y - .03, z + h * .08), frame, r=.01)); sill and B((w + .28, .20, .07), (x, y - .08, z - h / 2 - .06), shade(frame, .92), r=.02)
def house(g, x, y, w=6., d=5., h=2.7, wall="#f0d9a8", roof="#c2543c", door="#3f7a8c", floors=1, porch=True):
    """our own house shape: thick corner posts, a stepped roof of tiles, a small porch. The front is at y"""
    h += CV(0, .30); H = h * floors; T = "#fbf5e6"; g.on((w, d, H), x, y + d / 2, 0, wall, r=.04); g.on((w + .16, d + .16, .30), x, y + d / 2, 0, "#8d8a92", "stone", r=.04); [g.on((.24, .24, H), x + q * (w / 2 - .02), y + .02, 0, T, r=.04) for q in (-1, 1)]; g.box((w + .2, .14, .16), (x, y - .02, H - .06), T, r=.03)
    if floors > 1: g.box((w + .12, .12, .14), (x, y - .02, h), T, r=.03)
    n = 7; st = (d / 2 + .45) / n
    for i in range(n): [g.box((w + .9 - .02 * i, st * 1.45, .20), (x, y + d / 2 + q * (d / 2 + .45 - (i + .5) * st), H + .10 + i * .235), shade(roof, .94 + .09 * (i % 2)), "block", .05) for q in (-1, 1)]
    g.box((w + .95, .34, .16), (x, y + d / 2, H + n * .235 + .04), shade(roof, .8), r=.05); [g.on((.18, max(.05, d - 2 * i * st), .235), x + q * (w / 2 - .09), y + d / 2, H + i * .235, wall, r=.01) for i in range(n) for q in (-1, 1)]; g.on((.55, .55, 1.5), x + w * .28, y + d * .62, H + .7, "#a5604a", "stone", r=.04); g.on((.68, .68, .16), x + w * .28, y + d * .62, H + 2.2, "#7d4a3a", "stone", r=.03)
    dx = x - w * .02
    if CV(0, 1):   # a door that the wide body fits through
        g.on((1.75, .10, 2.35), dx, y - .02, .16, door, "woodz", r=.03); [g.on((.14, .18, 2.48), dx + q * .95, y - .02, .16, T, r=.02) for q in (-1, 1)]; g.on((2.12, .18, .16), dx, y - .02, 2.52, T, r=.02); g.ball(.08, (dx + .66, y - .13, 1.25), "#f0c75a", "metalb"); g.box((1.1, .03, .55), (dx, y - .085, 1.95), "#9cc8e8", "glass", .02, a=.9); g.box((1.2, .03, .8), (dx, y - .075, .85), shade(door, .86), "woodz", .02)
    else: g.on((.98, .10, 2.05), dx, y - .02, .16, door, "woodz", r=.03); [g.on((.12, .16, 2.2), dx + q * .56, y - .02, .16, T, r=.02) for q in (-1, 1)]; g.on((1.30, .16, .14), dx, y - .02, 2.28, T, r=.02); g.ball(.05, (dx + .34, y - .11, 1.15), "#f0c75a", "metalb"); g.box((.5, .03, .4), (dx, y - .085, 1.75), "#9cc8e8", "glass", .02, a=.9)
    for f in range(floors): [pane(g, x + q * w * .31, y, f * h + 1.42, 1.15, 1.15) for q in (-1, 1)]; f and pane(g, x, y, f * h + 1.42, 1.0, 1.15)
    [(g.box((1.35, .26, .22), (x + q * w * .31, y - .18, .66), "#7a5238", "wood", .03), [g.box((.16, .16, .16), (x + q * w * .31 - .5 + .2 * j, y - .20, .84), rnd.choice(("#ff7a8a", "#ffd84a", "#ffffff", "#5f9a3e")), "leaf", .05) for j in range(6)]) for q in (-1, 1)]
    if porch and CV(0, 1): g.on((2.9, 1.3, .16), dx, y - .65, 0, "#a8a29a", "stone", r=.03); g.on((2.2, .45, .08), dx, y - 1.48, 0, "#a8a29a", "stone", r=.02); [g.on((.20, .20, 2.62), dx + q * 1.28, y - 1.12, .16, T, r=.03) for q in (-1, 1)]; g.box((3.1, 1.6, .16), (dx, y - .65, 2.84), shade(roof, .9), r=.05); g.box((2.7, 1.3, .12), (dx, y - .60, 2.97), roof, r=.05)
    elif porch: g.on((2.2, 1.2, .16), dx, y - .6, 0, "#a8a29a", "stone", r=.03); g.on((1.6, .4, .08), dx, y - 1.35, 0, "#a8a29a", "stone", r=.02); [g.on((.14, .14, 2.3), dx + q * .95, y - 1.05, .16, T, r=.03) for q in (-1, 1)]; g.box((2.4, 1.5, .14), (dx, y - .6, 2.52), shade(roof, .9), r=.05); g.box((2.1, 1.2, .12), (dx, y - .55, 2.64), roof, r=.05)
def fence(g, x0, x1, y, c="#f7f3e8", h=.85, gate=()):
    for x in np.arange(x0, x1, .24):
        if any(a < x < b for a, b in gate): continue
        g.on((.15, .05, h), x, y, .04, vary(c, .03), r=.02, warp=lambda X, Y, Z: (X * np.where(Z > h * .40, .35, 1), Y, Z))
    a = x0
    for p, q in (*gate, (x1, x1)): [g.box((p - a, .05, .09), ((a + p) / 2, y + .05, z), c, r=.015) for z in (.30, .66) if p - a > .1]; a = q
def tower(g, x, y, w, d, h, c, face=0, shop=None, lit=.5, top=True):
    """a block of flats or offices; its front looks to the camera"""
    g.on((w, d, h), x, y + d / 2, 0, c, r=.05); f0 = 3.1 if shop else .8; nx = max(1, round(w / 1.55)); nz = max(1, int((h - f0 - .5) / 1.75)); fr = shade(c, 1.22)
    for i in range(nx):
        for j in range(nz): X, Z = x - w / 2 + (i + .5) * w / nx, f0 + (j + .5) * (h - f0 - .4) / nz; g.box((.86, .07, 1.08), (X, y - .01, Z), vary("#6f9fc8", .12), "glass", .01, a=.9 * (rnd.random() < lit)); g.box((1.06, .10, .10), (X, y - .03, Z - .60), fr, r=.02); g.box((1.0, .10, .08), (X, y - .03, Z + .58), fr, r=.02)
    for z in np.arange(f0 - .1, h, (h - f0 - .4) / max(1, nz) * 2): g.box((w + .14, .16, .14), (x, y, z), shade(c, .82), r=.03)
    if top: g.on((w + .3, d + .3, .35), x, y + d / 2, h, shade(c, .78), r=.05); g.on((1.2, 1.2, .9), x + w * .2, y + d * .5, h + .3, "#8a8c96", "stone", r=.05); g.rod((x - w * .2, y + d * .4, h), (x - w * .2, y + d * .4, h + 2.2), .04, "#4a4c58", "metalb")
    if shop:
        nm, sc, sc2 = shop; g.box((w - .5, .08, 1.9), (x, y - .02, 1.35), "#8fc4e8", "glass", .01, a=.95); R = random.Random(nm); [g.box((w - .6, .05, .05), (x, y - .07, z), "#5a3a30", "wood", .01) for z in (.72, 1.32)]; [g.on((q, .05, h_), x - w / 2 + .5 + .34 * i, y - .075, z + .02, R.choice(("#7a3f3a", "#3f4a6a", "#6a5a3a", "#4a3a5a", "#8a5a3a")), "block", r=.03) for z in (.72, 1.32) for i in range(int((w - .8) / .34)) for q, h_ in ((R.uniform(.14, .28), R.uniform(.14, .40)),) if R.random() < .8]; [g.on((.10, .12, 2.2), x + q, y - .04, .2, "#f4efe4", r=.02) for q in np.linspace(-w / 2 + .25, w / 2 - .25, 4)]; g.on((w - .3, .2, .42), x, y - .03, 0, shade(sc, .7), r=.03); g.box((w - .2, .16, .5), (x, y - .06, 2.86), sc, r=.04); n = max(4, round(w / .42))
        for i in range(n): g.box((w / n + .002, 1.0, .06), (x - w / 2 + (i + .5) * w / n, y - .52, 2.42), sc2 if i % 2 else sc, "cloth", .015, rot=RX(.35))
        o = words(nm, .36, "#fffaf0", (x, y - .16, 2.86))
def streetlamp(g, x, y, name, h=3.4, c="#2f3442", s=1): g.on((.30, .30, .22), x, y, 0, c, "metalb", r=.04); g.rod((x, y, .2), (x, y, h), .05, c, "metalb"); g.box((.75, .09, .09), (x + s * .33, y, h), c, "metalb", .02); g.box((.40, .24, .12), (x + s * .62, y, h - .06), c, "metalb", .03); b = Big().box((.30, .17, .06), (x + s * .62, y, h - .15), "#ffe2a0", "lampg", .02, a=1).make("bulb"); b.visible_shadow = False; auto(name, "SPOT", (x + s * .62, y, h - .25), 420, "#ffcf88", [b], size=.12, spot=125, blend_=.8)
def bench(g, x, y, a=0., c="#a8693c"):
    M = TR((x, y, 0)) @ RZ(a)
    if CV(0, 1):   # who sits here looks to the camera; two children or one grown person
        [g.box(s, (0, 0, 0), q, k, rot=M @ TR(p), r=.02) for s, p, q, k in (((2.7, .36, .12), (0, -.02, .40), c, "wood"), ((2.7, .10, .22), (0, .12, .72), c, "wood"), ((2.7, .10, .22), (0, .12, 1.0), shade(c, 1.08), "wood"), *(((.16, .30, .34), (z, 0, .17), "#33384a", "metalb") for z in (-1.0, 1.0)), *(((.14, .08, .74), (z, .16, .76), "#33384a", "metalb") for z in (-1.0, 1.0)))]
        for q in (-.66, .66): v = M @ Vector((q, 0, 0)); seat(v.x, v.y, math.degrees(a) - 90)
        return
    [g.box((1.5, .13, .05), (0, 0, 0), vary(c), "wood", rot=M @ TR((0, q, .46)), r=.015) for q in (-.17, 0, .17)]; [g.box((1.5, .05, .12), (0, 0, 0), vary(c), "wood", rot=M @ TR((0, .27 + .02 * i, .62 + .17 * i)), r=.015) for i in range(3)]; [g.box((.07, .5, .07 if z else .46), (0, 0, 0), "#33384a", "metalb", rot=M @ TR((q, .03, z or .23)), r=.015) for q in (-.6, .6) for z in (0, .43)]; [g.box((.06, .06, .60), (0, 0, 0), "#33384a", "metalb", rot=M @ TR((q, .30, .72)), r=.015) for q in (-.6, .6)]
def hydrant(g, x, y): g.on((.26, .26, .5), x, y, 0, "#e2483c", r=.05, n=2); g.on((.32, .32, .08), x, y, .06, "#c43a30", r=.02); g.ball(.14, (x, y, .54), "#e2483c"); g.box((.42, .13, .13), (x, y, .36), "#f0c75a", r=.03)
def mailbox(g, x, y, c="#3f8fd0"): g.on((.10, .10, 1.), x, y, 0, "#7a5238", "woodz", r=.02); g.on((.30, .52, .32), x, y - .05, 1., c, r=.10, n=2); g.box((.03, .06, .22), (x + .17, y, 1.28), "#e2483c", r=.008)

# ------------------------------------------------------------------ rooms: walls and furniture
def wallx(g, x0, x1, y, h, c, holes=(), t=.18, base=None, kind="block"):
    """wall across the picture; holes = [(x from, x to, z from, z to)]"""
    B = lambda a, b, z0, z1: b - a > .01 and z1 - z0 > .01 and g.box((b - a, t, z1 - z0), ((a + b) / 2, y + t / 2, (z0 + z1) / 2), c, kind, .004); a = x0
    for p, q, z0, z1 in sorted(holes): B(a, p, 0, h); B(p, q, 0, z0); B(p, q, z1, h); a = q
    B(a, x1, 0, h)
    if base: a = x0; [(p - a > .05 and g.box((p - a, .06, .16), ((a + p) / 2, y - .02, .08), base, "wood", .015), a := q) for p, q, z0, z1 in [*(o for o in sorted(holes) if o[2] < .2), (x1, x1, 0, 0)]]
def wally(g, y0, y1, x, h, c, holes=(), t=.18, base=None, s=1, kind="block"):
    """side wall at x; s = 1 on the right, -1 on the left"""
    B = lambda a, b, z0, z1: b - a > .01 and z1 - z0 > .01 and g.box((t, b - a, z1 - z0), (x + s * t / 2, (a + b) / 2, (z0 + z1) / 2), c, kind, .004); a = y0
    for p, q, z0, z1 in sorted(holes): B(a, p, 0, h); B(p, q, 0, z0); B(p, q, z1, h); a = q
    B(a, y1, 0, h); base and g.box((.06, y1 - y0, .16), (x - s * .02, (y0 + y1) / 2, .08), base, "woody", .015)
def frame(g, x, y, z, w, h, side=0, c="#fbf5e6", cross=True):
    """frame in a hole of a wall; light and sky come through"""
    S = (lambda q: q) if not side else (lambda q: (q[1], q[0], q[2])); O = (lambda a, b: (x + a, y, z + b)) if not side else (lambda a, b: (x, y + a, z + b)); [g.box(S((.10, .24, h + .16)), O(q * (w / 2 + .01), 0), c, r=.02) for q in (-1, 1)]; [g.box(S((w + .18, .24, .10)), O(0, q * (h / 2 + .01)), c, r=.02) for q in (-1, 1)]; g.box(S((w + .30, .36, .07)), O(0, -h / 2 - .06), c, r=.02); cross and (g.box(S((.05, .07, h)), O(0, 0), c, r=.01), g.box(S((w, .07, .05)), O(0, 0), c, r=.01))
def boards(g, x0, x1, y0, y1, c="#b07c4e", w=.34, kind="woody"):
    """floor boards that run away from the camera"""
    P, S, C = [], [], []; R = random.Random(3); x = x0
    while x < x1 - .01:
        y = y0 - R.uniform(0, 1.5)
        while y < y1: L = R.uniform(1.4, 2.4); a, b = max(y, y0), min(y + L, y1); b - a > .05 and (P.append((x + w / 2, (a + b) / 2, -.02)), S.append((w - .014, b - a - .014, .04)), C.append(lin(shade(c, R.uniform(.88, 1.10))))); y += L
        x += w
    g.many(g_box((1, 1, 1), .02, 1), P, S, np.zeros(len(P)), C, kind); g.box((x1 - x0, y1 - y0, .1), ((x0 + x1) / 2, (y0 + y1) / 2, -.08), shade(c, .45), "wood", .005)
def tiles(g, x0, x1, y0, y1, a="#dfe6ea", b="#b8c6d0", s=.6):
    X, Y = np.meshgrid(np.arange(x0 + s / 2, x1, s), np.arange(y0 + s / 2, y1, s)); K = X.size; i = (np.round((X - x0) / s - .5) + np.round((Y - y0) / s - .5)).ravel().astype(int) % 2; g.many(g_box((s - .012, s - .012, .05), .008, 1), np.stack([X.ravel(), Y.ravel(), np.full(K, -.025)], 1), np.ones(K), np.zeros(K), np.array([lin(a), lin(b)])[i], "tile"); g.box((x1 - x0, y1 - y0, .1), ((x0 + x1) / 2, (y0 + y1) / 2, -.075), shade(b, .55), "stone", .005)
def rug(g, x, y, w, d, c="#d9594c", c2="#f6e3b8"): [g.box((w * k, d * k, .022), (x, y, .010 + .004 * i), q, "cloth", .008) for i, (k, q) in enumerate(((1, c), (.88, c2), (.80, c), (.42, c2), (.32, shade(c, .8))))]
def desk(g, x, y, a=0., c="#d8a468", w=.78, d=.52, h=.70, leg="#5a6478", k=1.):
    """classic: for a person of SIZE k; the middle of the desk stands .86 * k in front of the chair"""
    M = TR((x, y, 0)) @ RZ(a)
    if CV(0, 1): M = M @ Matrix.Scale(k, 4); g.box((1.26, .58, .09), (0, 0, 0), c, "wood", rot=M @ TR((0, 0, .665)), r=.03); [g.box((.12, .50, .62), (0, 0, 0), leg, "plastic", rot=M @ TR((p * .52, 0, .31)), r=.02) for p in (-1, 1)]; g.box((.95, .06, .30), (0, 0, 0), leg, "plastic", rot=M @ TR((0, .20, .45)), r=.02); return
    g.box((w, d, .055), (0, 0, 0), vary(c, .04), "wood", rot=M @ TR((0, 0, h)), r=.02); g.box((w - .1, d - .1, .11), (0, 0, 0), leg, "metalb", rot=M @ TR((0, 0, h - .085)), r=.02); [g.box((.05, .05, h - .03), (0, 0, 0), leg, "metalb", rot=M @ TR((p * (w / 2 - .06), q * (d / 2 - .06), h / 2 - .02)), r=.012) for p in (-1, 1) for q in (-1, 1)]
def chair(g, x, y, a=0., c="#3f8fd0", leg="#5a6478", seat=.44, M=None, k=1.):
    """a = 0: who sits on it looks away from the camera. Classic: made for a person of SIZE k who stands exactly at (x, y)"""
    M = M or TR((x, y, 0)) @ RZ(a)
    if CV(0, 1): M = M @ Matrix.Scale(k, 4); [g.box(s, (0, 0, 0), q, n, rot=M @ TR(p), r=.03) for s, p, q, n in (((.80, .36, .11), (0, .02, .405), c, "plastic"), ((.80, .11, .50), (0, -.115, .84), c, "plastic"), *(((.11, .09, .16), (z, -.115, .52), leg, "plastic") for z in (-.27, .27)), *(((.11, .11, .36), (z, w, .18), leg, "plastic") for z in (-.32, .32) for w in (-.09, .13)))]; return
    g.box((.44, .42, .055), (0, 0, 0), c, "plastic", rot=M @ TR((0, 0, seat)), r=.024, n=2); g.box((.42, .05, .30), (0, 0, 0), c, "plastic", rot=M @ TR((0, -.21, seat + .36)) @ RX(.08), r=.024, n=2); [g.box((.04, .04, seat), (0, 0, 0), leg, "metalb", rot=M @ TR((p * .18, q * .17, seat / 2)), r=.01) for p in (-1, 1) for q in (-1, 1)]; [g.box((.035, .03, .34), (0, 0, 0), leg, "metalb", rot=M @ TR((p * .15, -.20, seat + .14)), r=.008) for p in (-1, 1)]
def books(g, x0, x1, y, z, h=.26, d=.18):
    x = x0
    while x < x1 - .05: w = rnd.uniform(.035, .075) * CV(1, 1.7); q = h * rnd.uniform(.72, 1); g.on((w - .004, d, q), x + w / 2, y, z, rnd.choice(("#c8503c", "#3f7a9a", "#d9a441", "#4a8a5c", "#7a5aa8", "#e8e0d0", "#e0708a")), "cloth", r=.006); x += w + (rnd.random() < .08) * .08
def shelf(g, x, y, w=1.4, h=1.9, c="#9a6a42", n=4, toys=True):
    """bookcase against the back wall, its back at y"""
    d = .32; g.box((w, .03, h), (x, y - .02, h / 2), shade(c, .7), "woodz", .005); [g.on((.05, d, h), x + q * (w / 2 - .025), y - d / 2, 0, c, "woodz", r=.012) for q in (-1, 1)]
    for i in range(n + 1): z = .05 + i * (h - .1) / n; g.box((w, d, .045), (x, y - d / 2, z), c, "wood", .012); i < n and (books(g, x - w / 2 + .07, x + w * rnd.uniform(-.05, .42), y - .16, z + .022, (h / n) * .72), toys and g.box((.16, .16, .16), (x + w / 2 - .17, y - .17, z + .10), rnd.choice(TOPS), "plastic", .03, rnd.uniform(0, 1)))
def pic(g, x, y, z, w=.6, h=.45, c="#3a7ab0", c2="#ffd060", f="#5a4030"): g.box((w + .08, .04, h + .08), (x, y - .02, z), f, "wood", .012); g.box((w, .02, h), (x, y - .04, z), c, r=.004); g.box((w * .8, .012, h * .32), (x, y - .05, z - h * .28), shade(c, .6), r=.02); g.box((h * .3, .012, h * .3), (x + w * .2, y - .05, z + h * .16), c2, r=.03)
def bed(g, x, y, w=1.2, L=2.1, c="#4a86d0", c2="#f4f1ea"):
    if CV(0, 1): g.on((w + .14, .16, 1.10), x, y - .08, 0, "#9a6a42", "wood", r=.04); g.on((w + .10, L, .24), x, y - L / 2, .06, "#8a5c3a", "woody", r=.03); g.on((w, L - .10, .16), x, y - L / 2, .28, c2, "cloth", r=.05); g.on((w + .06, L * .62, .12), x, y - L * .67, .36, c, "cloth", r=.05); g.on((w + .07, .30, .14), x, y - L * .37, .355, shade(c, 1.25), "cloth", r=.05); [g.box((w * .42, .40, .18), (x + q * w * .23, y - .40, .52), "#ffffff", "cloth", .06, rot=RX(-.15)) for q in (-1, 1)]; seat(x - w / 2 + .17, y - L * .62, 180); return
    g.on((w + .12, .10, 1.05), x, y - .05, 0, "#9a6a42", "wood", r=.04); g.on((w + .08, L, .30), x, y - L / 2, .08, "#8a5c3a", "woody", r=.04); g.on((w, L - .08, .22), x, y - L / 2, .34, c2, "cloth", r=.08, n=2); g.on((w + .06, L * .64, .16), x, y - L * .66, .46, c, "cloth", r=.07, n=2); g.on((w + .07, .30, .18), x, y - L * .37, .455, shade(c, 1.25), "cloth", r=.07, n=2); [g.box((w * .42, .34, .16), (x + q * w * .23, y - .30, .62), "#ffffff", "cloth", .07, rot=RX(-.2), n=2) for q in (-1, 1)]
def sofa(g, x, y, a=0., c="#4f8f8a", w=2.3):
    M = TR((x, y, 0)) @ RZ(a); B = lambda s, p, q, r=.09: g.box(s, (0, 0, 0), q, "cloth", rot=M @ TR(p), r=r, n=2)
    if CV(0, 1):   # short seat, thick back: the wide body sits on the front edge
        B((w, .72, .30), (0, -.10, .19), shade(c, .85), .04); B((w, .40, .78), (0, .06, .60), c, .05); [B((.32, .74, .60), (q * (w / 2 - .16), -.10, .34), shade(c, .94), .05) for q in (-1, 1)]; [B((w / 2 - .34, .36, .16), (q * (w / 4 - .16), -.30, .38), shade(c, 1.12), .04) for q in (-1, 1)]; [B((.44, .16, .40), (q * (w / 2 - .56), -.20, .70), h, .04) for q, h in ((-1, "#f0b429"), (1, "#f2efe6"))]
        for q in (-1, 1): v = M @ Vector((q * (w - .64) / 4, -.27, 0)); seat(v.x, v.y, math.degrees(a) - 90)
        return
    B((w, .85, .30), (0, 0, .25), shade(c, .85)); B((w, .28, .62), (0, .36, .62), c); [B((.26, .88, .46), (q * (w / 2 - .06), 0, .42), c) for q in (-1, 1)]; [B((w / 2 - .20, .64, .20), (q * (w / 4 - .09), -.05, .46), shade(c, 1.12), .07) for q in (-1, 1)]; [B((.40, .16, .38), (q * w * .33, .14, .72), h, .07) for q, h in ((-1, "#f0b429"), (1, "#f2efe6"))]
def table(g, x, y, w=1.4, d=.8, h=.74, c="#b07c4e", leg=None): g.box((w, d, .07), (x, y, h), c, "wood", .025); [g.on((CV(.08, .14), CV(.08, .14), h - .03), x + p * (w / 2 - .08), y + q * (d / 2 - .08), 0, leg or shade(c, .8), "woodz", r=.02) for p in (-1, 1) for q in (-1, 1)]
def plant(g, x, y, k=1., z=0.): g.on((.34 * k, .34 * k, .32 * k), x, y, z, "#d9703c", r=.05 * k, n=2); [g.box((.12 * k, .035 * k, .55 * k), (0, 0, 0), vary("#4f9a4a", .15), "leaf", rot=TR((x, y, z + .30 * k)) @ RZ(j * 2.4) @ RY(.28 + .1 * (j % 3)) @ TR((0, 0, .24 * k)), r=.02 * k) for j in range(8)]
def plainlamp(name, loc, size, energy=140, col="#ffe9c8", s=(1.2, .3), g=None): """a flat ceiling light"""; b = Big().box((s[0], s[1], .05), (loc[0], loc[1], loc[2] + .06), "#fff4dc", "lampg", .02, a=1.2).make("panel"); b.visible_shadow = False; g and g.box((s[0] + .1, s[1] + .1, .06), (loc[0], loc[1], loc[2] + .10), "#d8dce4", "metalb", .02); return lamp(name, "AREA", loc, energy, col, [b], size=max(s))
def standlamp(g, x, y, name, h=1.5, c="#e8a24a", e=60, z=0.): g.on((.28, .28, .05), x, y, z, "#4a4452", "metalb", r=.015); g.rod((x, y, z), (x, y, z + h), .018, "#4a4452", "metalb"); b = Big().box((.34, .34, .30), (x, y, z + h), "#ffd090", "lampg", .06, n=2, a=.9, warp=lambda X, Y, Z: (X * (1 - Z * 1.0), Y * (1 - Z * 1.0), Z)).make("shade"); b.visible_shadow = False; lamp(name, "POINT", (x, y, z + h), e, "#ffb868", [b], size=.14, flick=.01)
def pennants(x0, x1, y, z, sag=.28, n=22):
    """a string of small flags across a room"""
    g = Big(); P = [(mix(x0, x1, i / n), z - sag * (1 - (2 * i / n - 1) ** 2)) for i in range(n + 1)]; [g.rod((a[0], y, a[1]), (b[0], y, b[1]), .008, "#fff3dc") for a, b in zip(P, P[1:])]; [g.box((.26, .014, .32), ((a[0] + b[0]) / 2, y, (a[1] + b[1]) / 2 - .17), ("#e2574c", "#ffd84a", "#3fa8a0", "#fff3dc", "#8f6fe0")[i % 5], "cloth", .004, warp=lambda X, Y, Z: (X * (Z + .17) / .33, Y, Z)) for i, (a, b) in enumerate(zip(P, P[1:]))]; return g.make("flags")
def shafts(*L):
    for a, b, w0, w1, *q in L: air(cinema.shaft(a, b, w0, w1, *(q or ("#ffe2b0", .10))))

# ------------------------------------------------------------------ things that people carry, drive or throw.  thing("box", "ballotbox");  shots: hold / go / ride
def thing(name, kind, c=None, size=1., **k):
    """size: for whom a chair or a stool is made (SIZE of the person), or how large a thing is. Small things in the hands of classic people are enlarged by engine.py (1.4), not here"""
    g = Big(); W = []; B = g.box
    if kind == "ball": g.ball(.17, (0, 0, 0), c or "#e2574c", "plastic", nu=20); B((.345, .06, .345), (0, 0, 0), "#fff6e0", "plastic", .15, n=3)
    elif kind == "book": B((.05, .25, .33), (0, 0, 0), c or "#8a3f9a", "cloth", .015); B((.042, .235, .315), (.004, .01, 0), "#f6efdc", "block", .006); B((.056, .03, .33), (0, -.115, 0), shade(c or "#8a3f9a", .8), "cloth", .012)
    elif kind == "ballotbox":   # stone and dark wood, a slot that breathes blue light. Origin: middle of the bottom
        B((.62, .50, .40), (0, 0, .24), c or "#4a3550", "wood", .035, n=2); B((.70, .58, .07), (0, 0, .035), "#6d6a7c", "stone", .02); B((.70, .58, .08), (0, 0, .46), "#6d6a7c", "stone", .025); [B((.075, .075, .42), (p * .30, q * .24, .24), "#c8a04a", "metalb", .012) for p in (-1, 1) for q in (-1, 1)]; B((.34, .055, .02), (0, 0, .502), "#0c1424", "block", .004); B((.30, .032, .024), (0, 0, .502), "#58c8ff", "lampg", .004, a=1.6); B((.18, .02, .20), (0, -.262, .26), "#c8a04a", "metalb", .012); B((.05, .02, .09), (0, -.275, .25), "#58c8ff", "lampg", .012, a=1.6); [B((.012, .012, z), (x, -.256, y), "#58c8ff", "lampg", .003, rot=None, a=1.1) for x, y, z in ((-.17, .30, .12), (.18, .20, .10))]
    elif kind == "ballot": B((.012, .15, .20), (0, 0, 0), "#fff8e6", "block", .003); [B((.014, .09, .012), (0, 0, z), "#33405e", "block", .002) for z in (.05, .02, -.01)]; B((.015, .05, .05), (0, .02, -.055), c or "#58c8ff", "block", .008)
    elif kind == "crate": B((.52, .52, .46), (0, 0, 0), c or "#b98248", "wood", .02); [B((.56, .56, .06), (0, 0, z), shade(c or "#b98248", .72), "wood", .012) for z in (-.20, .20)]; [B((.06, .56, .40), (x, 0, 0), shade(c or "#b98248", .72), "woodz", .012) for x in (-.25, .25)]
    elif kind == "gift": B((.38, .38, .32), (0, 0, 0), c or "#8f6fe0", "block", .03); B((.39, .07, .33), (0, 0, 0), "#ffd84a", "cloth", .008); B((.07, .39, .33), (0, 0, 0), "#ffd84a", "cloth", .008); [B((.16, .09, .06), (q * .08, 0, .19), "#ffd84a", "cloth", .025, rot=RY(q * -.4)) for q in (-1, 1)]
    elif kind == "phone": B((.022, .095, .18), (0, 0, 0), "#1c1e28", "plastic", .010); B((.008, .082, .158), (.012, 0, 0), c or "#7fd4ff", "lampg", .003, a=.5)
    elif kind == "torch": B((.05, .05, .20), (0, 0, 0), "#2c3040", "plastic", .015); B((.085, .085, .07), (0, 0, -.13), c or "#f0b429", "plastic", .02); B((.07, .07, .012), (0, 0, -.168), "#fff4c8", "lampg", .004, a=2.)
    elif kind == "lantern": [B((.22, .22, .035), (0, 0, z), "#3a3240", "metalb", .012) for z in (-.17, .09)]; [B((.02, .02, .25), (p * .09, q * .09, -.04), "#3a3240", "metalb", .005) for p in (-1, 1) for q in (-1, 1)]; B((.11, .11, .16), (0, 0, -.06), c or "#ffb84a", "lampg", .04, a=2.); B((.10, .02, .02), (0, 0, .17), "#3a3240", "metalb", .006); [B((.015, .02, .09), (p * .05, 0, .13), "#3a3240", "metalb", .005) for p in (-1, 1)]
    elif kind == "key": g.ball(.045, (0, 0, .06), c or "#f0c04a", "metalb", (.35, 1, 1)); B((.02, .022, .13), (0, 0, -.03), c or "#f0c04a", "metalb", .006); [B((.02, .045, .02), (0, .025, z), c or "#f0c04a", "metalb", .005) for z in (-.085, -.05)]
    elif kind == "cup": g.rod((0, 0, -.06), (0, 0, .06), .045, c or "#e2574c", "plastic", .055); g.rod((0, 0, .055), (0, 0, .062), .047, "#6a3a24", "block")
    elif kind == "trophy": B((.20, .20, .08), (0, 0, -.18), "#4a3550", "wood", .02); g.rod((0, 0, -.14), (0, 0, -.02), .025, c or "#ffc83a", "metalb"); g.rod((0, 0, -.03), (0, 0, .17), .055, c or "#ffc83a", "metalb", .13, 16); [B((.03, .11, .13), (0, q * .15, .08), c or "#ffc83a", "metalb", .03) for q in (-1, 1)]
    elif kind == "crystal": [B((.10 * q, .10 * q, .32 * q), (x, y, 0), shade(c or "#6adcff", f), "lampg", .02, rot=RZ(.7) @ RX(r), a=.45) for x, y, q, r, f in ((0, 0, 1, 0, 1), (.08, .02, .6, .3, 1.1), (-.07, .03, .55, -.35, .9))]
    elif kind == "umbrella": g.rod((0, 0, -.05), (0, 0, .95), .014, "#33384a", "metalb"); [B((.52, .40, .05), (0, 0, 0), (c or "#e2574c") if j % 2 else "#fff3dc", "cloth", .02, rot=TR((0, 0, .92)) @ RZ(j * PI / 4) @ TR((.27, 0, 0)) @ RY(.38), warp=lambda x, y, z: (x, y * (.12 + 1.0 * (x / .52 + .5)), z)) for j in range(8)]
    elif kind == "sign": B((.05, .05, 1.1), (0, 0, -.15), "#a8743f", "woodz", .012); B((.03, .72, .46), (.04, 0, .42), "#fff6e0", "block", .02)
    elif kind == "chair": chair(g, 0, 0, M=RZ(-PI / 2), c=c or "#3f8fd0")
    elif kind == "stool" and CV(0, 1): B((.38, .72, .12), (.01, 0, .40), c or "#d8a468", "wood", .03); [B((.10, .10, .36), (.01 + p * .11, q * .28, .18), shade(c or "#d8a468", .75), "woodz", .02) for p in (-1, 1) for q in (-1, 1)]
    elif kind == "scooter" and CV(0, 1): B((1.15, .42, .08), (0, 0, .17), c or "#3fc0b0", "plastic", .03); g.rod((.62, 0, .16), (.58, 0, 1.02), .045, "#33384a", "metalb"); B((.09, 1.0, .09), (.58, 0, 1.02), "#33384a", "plastic", .02); [B((.11, .22, .11), (.58, q * .42, 1.02), shade(c or "#3fc0b0", .8), "plastic", .02) for q in (-1, 1)]; W = [(.64, 0, .13, .13, .10), (-.56, 0, .13, .13, .10)]; RIDES[kind] = [(-.05, 0, .21)]
    elif kind == "boat" and CV(0, 1):   # open: people stand on its floor and sit lower than the edge
        b = Big(); q = c or "#c8503c"; bend = lambda ox, oy, oz: lambda x, y, z: (x + ox + .22 * (z + oz > .1) * np.sign(x + ox), (y + oy) * (1 - .55 * np.clip((x + ox) / 1.5, 0, 1) ** 2) * (1 + .25 * (z + oz)), z + oz + .20 * np.clip((x + ox) / 1.5, 0, 1) ** 2)
        for s, o, k in (((2.9, 1.65, .14), (0, 0, -.24), "#d8a468"), ((3.0, .11, .62), (0, .81, 0), q), ((3.0, .11, .62), (0, -.81, 0), q), ((.12, 1.73, .62), (-1.44, 0, 0), q), ((.12, 1.73, .62), (1.44, 0, 0), q)): b.box(s, (0, 0, .22), k, "wood", .03, n=2, warp=bend(*o))
        g.take(b, 1.3); [B((.36, 1.45, .46), (x, 0, .07 + .23), "#a8743f", "woody", .03) for x in (-1.10, .05)]; RIDES[kind] = [(.03, 0, .07), (-1.12, 0, .07)]
    elif kind == "stool": B((.40, .40, .06), (0, 0, .46), c or "#d8a468", "wood", .02); [B((.05, .05, .46), (p * .14, q * .14, .23), shade(c or "#d8a468", .75), "woodz", .012) for p in (-1, 1) for q in (-1, 1)]
    elif kind == "scooter": B((.75, .17, .05), (0, 0, .15), c or "#3fc0b0", "plastic", .02); g.rod((.40, 0, .14), (.33, 0, 1.0), .022, "#33384a", "metalb"); B((.04, .46, .04), (.33, 0, 1.0), "#33384a", "plastic", .015); W = [(.42, 0, .09, .09, .05), (-.36, 0, .09, .09, .05)]
    elif kind == "boat": g.box((3.0, 1.35, .62), (0, 0, .22), c or "#c8503c", "wood", .10, n=2, warp=lambda x, y, z: (x + .22 * (z > .1) * np.sign(x), y * (1 - .55 * np.clip(x / 1.5, 0, 1) ** 2) * (1 + .25 * z), z + .20 * np.clip(x / 1.5, 0, 1) ** 2)); g.box((2.5, 1.0, .10), (-.05, 0, .47), "#d8a468", "wood", .02, warp=lambda x, y, z: (x, y * (1 - .55 * np.clip(x / 1.25, 0, 1) ** 2), z)); [B((.26, 1.15, .07), (x, 0, .62), "#a8743f", "woody", .02) for x in (-.75, .25)]
    elif kind in ("car", "taxi", "police", "truck", "bus"): W = _vehicle(g, kind, c)
    else: raise KeyError(f"no such thing: {kind}")
    f = size * CV(1., dict(umbrella=1.7, sign=1.35, crate=1.3, ballotbox=1.2).get(kind, 1.))
    if f != 1: g.P = [p * f for p in g.P]; W = [tuple(v * f for v in q) for q in W]
    o = g.make("th_" + name); THINGS[name] = o; WHEELS[name] = []; o.location = (0, 0, -50)
    for x, y, z, r, t in W: w = Big(); w.add(g_rod(r, t, r, 18), "#22232c", "plastic", RX(PI / 2) @ TR((0, 0, -t / 2))); w.add(g_rod(r * .58, t + .02, r * .58, 14), "#cfd4dc", "metalb", RX(PI / 2) @ TR((0, 0, -t / 2 - .01))); [w.box((r * .95, t + .03, r * .16), (0, 0, 0), "#8a90a0", "metalb", .008, rot=RY(q)) for q in (0, PI / 3, -PI / 3)]; q = w.make("wheel"); q.parent = o; q.matrix_basis = TR((x, y, z)); WHEELS[name].append((q, TR((x, y, z)), r))
    return o
def _vehicle(g, kind, c):
    if CV(1, 0): return _vehicle0(g, kind, c)
    if kind in ("bus", "truck"): k = dict(bus=1.15, truck=1.08)[kind]; b = Big(); W = _vehicle0(b, kind, c); g.take(b, k); return [tuple(v * k for v in q) for q in W]
    # car, taxi, police: open at the sides, so the driver is seen. RIDES: driver, passenger behind him (SIZE 1; for another SIZE z = .68 - .46 * SIZE)
    c = c or dict(car="#e2574c", taxi="#f5c02e", police="#f2f4f8")[kind]; D = "#2b2d38"; B = lambda s, p, q, k="plastic", r=.05, **a: g.box(s, p, q, k, r, n=2, **a); top = kind != "car"; z1 = 2.06 if top else 1.62; RIDES[kind] = [(0, 0, .22), (-.98, 0, .22)]
    B((1.28, 1.96, .60), (1.64, 0, .66), c); B((1.02, 1.80, .10), (1.60, 0, .98), shade(c, 1.07)); B((1.04, 1.96, .64), (-1.78, 0, .68), c); [B((2.34, .15, .64), (-.13, q * .905, .68), shade(c, .96)) for q in (-1, 1)]; B((2.4, 1.8, .10), (-.13, 0, .26), D); B((.20, 1.66, .20), (.96, 0, .92), D)
    for x, h in ((0, 1.), (-.98, .96)): B((.38, 1.50, .38), (x + .01, 0, .49), "#6a4a3c", "cloth"); B((.12, 1.50, .62), (x - .12, 0, 1.0 * h), "#7a5646", "cloth")
    g.add(g_rod(.21, .06, .21, 20), D, "plastic", TR((.80, 0, 1.10)) @ RY(-.95)); [B((.12, .12, z1 - .92), (x, q * .90, (z1 + .92) / 2), shade(c, .9) if top else D, r=.02) for x in ((.98, -1.28) if top else (.98,)) for q in (-1, 1)]; B((.12, 1.92, .12), (.98, 0, z1), shade(c, .9) if top else D, r=.02)
    if top: B((2.50, 1.96, .15), (-.15, 0, 2.13), c)
    else: [B((.12, .12, .90), (-1.32, q * .80, 1.35), D, r=.02) for q in (-1, 1)]; B((.12, 1.72, .12), (-1.32, 0, 1.80), D, r=.02)
    [B((.06, .36, .22), (2.29, q * .66, .74), "#fff4c8", "lampg", .03, a=.8) for q in (-1, 1)]; [B((.06, .34, .18), (-2.31, q * .66, .78), "#ff4a3c", "lampg", .03, a=.5) for q in (-1, 1)]; B((.06, .70, .18), (2.29, 0, .66), D, r=.02); [B((.18, 1.94, .20), (q * 2.30, 0, .42), "#cfd4dc", "metalb") for q in (-1, 1)]; [B((.24, .05, .07), (-.55, q * .99, .86), "#cfd4dc", "metalb", .015) for q in (-1, 1)]
    if kind == "taxi": B((.50, .80, .24), (.1, 0, 2.32), "#fff4c8", "lampg", .04, a=.5); [B((.18, 1.985, .12), (-1.12 + .36 * i, 0, .58), D, r=.004) for i in range(6)]
    if kind == "police": B((2.30, 1.985, .22), (-.13, 0, .62), "#2c3a5e", r=.01); [B((.30, .52, .20), (0, q * .32, 2.30), h, "lampg", .04, a=1.) for q, h in ((-1, "#ff4a4a"), (1, "#4a8aff"))]
    return [(x, y, .42, .42, .26) for x in (1.56, -1.62) for y in (-.88, .88)]
def _vehicle0(g, kind, c):
    B = lambda s, p, q, k="plastic", r=.06, **a: g.box(s, p, q, k, r, n=2, **a); G = lambda s, p: g.box(s, p, "#2c4058", "glass", .02, a=.0)
    if kind == "bus":
        c = c or "#f0b429"; B((6.0, 2.0, 1.85), (0, 0, 1.42), c, r=.14); B((.9, 1.8, .85), (3.2, 0, .95), c, r=.12); B((6.05, 2.03, .10), (0, 0, 1.02), "#33343c", r=.02); [G((.78, 2.04, .62), (-2.4 + i * .98, 0, 1.78)) for i in range(5)]; G((.06, 1.6, .75), (3.02, 0, 1.80)); [B((.05, .26, .22), (3.66, q * .62, 1.02), "#fff4c8", "lampg", .03, a=.7) for q in (-1, 1)]; B((.12, 1.9, .20), (3.68, 0, .56), "#33343c", r=.03); return [(x, y, .42, .42, .26) for x in (2.6, -1.9) for y in (-.92, .92)]
    if kind == "truck": c = c or "#4fa86a"; B((1.5, 1.8, 1.45), (1.7, 0, 1.25), c, r=.14); B((3.4, 1.85, 1.75), (-.85, 0, 1.55), "#f2efe6", r=.06); B((5.0, 1.5, .18), (0, 0, .60), "#33343c", r=.03); G((.05, 1.5, .55), (2.45, 0, 1.55)); G((.7, 1.83, .5), (1.8, 0, 1.55)); [B((.05, .24, .18), (2.46, q * .6, .85), "#fff4c8", "lampg", .03, a=.7) for q in (-1, 1)]; return [(x, y, .40, .40, .24) for x in (1.7, -1.7) for y in (-.82, .82)]
    c = c or dict(car="#e2574c", taxi="#f5c02e", police="#f2f4f8")[kind]; B((3.5, 1.65, .55), (0, 0, .62), c, r=.13); g.box((1.95, 1.48, .58), (-.18, 0, 1.12), shade(c, .96), "plastic", .12, n=2, warp=lambda x, y, z: (x * (1 - .30 * (z + .29)), y * (1 - .16 * (z + .29)), z)); G((1.50, 1.47, .36), (-.18, 0, 1.12)); g.box((1.92, 1.20, .36), (-.18, 0, 1.12), "#2c4058", "glass", .02, warp=lambda x, y, z: (x * (1 - .30 * (z + .29)) * 1.02, y, z)); B((.10, 1.36, .44), (-.18, 0, 1.12), c, r=.01, warp=lambda x, y, z: (x, y * (1.10 - .16 * (z + .22)), z))
    [B((.05, .30, .16), (1.75, q * .56, .70), "#fff4c8", "lampg", .03, a=.8) for q in (-1, 1)]; [B((.05, .28, .14), (-1.75, q * .56, .72), "#ff4a3c", "lampg", .03, a=.5) for q in (-1, 1)]; [B((.14, 1.62, .16), (q * 1.74, 0, .42), "#cfd4dc", "metalb", .04) for q in (-1, 1)]; [B((.17, .03, .045), (.06, q * .83, .76), "#cfd4dc", "metalb", .01) for q in (-1, 1)]
    if kind == "taxi": B((.42, .22, .16), (-.18, 0, 1.48), "#fff4c8", "lampg", .03, a=.6); [g.box((.12, 1.66, .07), (-1.0 + .24 * i, 0, .66), "#22232c", "plastic", .004) for i in range(9)]
    if kind == "police": B((1.2, 1.68, .30), (.0, 0, .66), "#2c3a5e", r=.05); [B((.20, .34, .13), (-.18, q * .22, 1.46), h, "lampg", .04, a=1.) for q, h in ((-1, "#ff4a4a"), (1, "#4a8aff"))]
    return [(x, y, .34, .34, .20) for x in (1.08, -1.08) for y in (-.76, .76)]
def parked(kind, x, y, deg=0., c=None):
    """a vehicle that belongs to the place and never moves"""
    g = Big(); W = _vehicle(g, kind, c)
    for wx, wy, z, r, t in W: g.add(g_rod(r, t, r, 18), "#22232c", "plastic", TR((wx, wy, z)) @ RX(PI / 2) @ TR((0, 0, -t / 2))); g.add(g_rod(r * .58, t + .02, r * .58, 14), "#cfd4dc", "metalb", TR((wx, wy, z)) @ RX(PI / 2) @ TR((0, 0, -t / 2 - .01)))
    o = g.make("parked"); o.matrix_world = TR((x, y, 0)) @ RZ(math.radians(deg)); return o
from places_out import *
from places_in import *
