"""The permanent cast of the Mommy Shorts (Blender 5.2, headless).  Series bible: studio/series/mommy/BIBLE.md
Every character is one continuous skin: smooth shapes melted together (signed distance field -> OpenVDB mesh), skinned to a real armature.
  c = build("tater"); c.pose(p, root)          p: see NEUTRAL; root = where the feet stand (4x4 matrix)
Arms and legs are solved with two-bone IK, eyes aim at a point, lids are real shells around the eye, the mouth has one shape key per speech sound plus feelings.
Nothing remembers the frame before: the same pose always gives the same picture, so frames can be drawn in any order.
Units: metres. Characters face -Y; +X is their own left. Meshes are cached in <studio-cache>/mommy-cast."""
import hashlib, math, os, sys
import bpy, numpy as np, openvdb
from mathutils import Euler, Matrix, Quaternion, Vector
from mathutils.bvhtree import BVHTree
PI = math.pi; CACHE = os.environ.get("STUDIO_CACHE", "C:/Users/gabri/studio-cache") + "/mommy-cast"
def lin(h): h = h.lstrip("#"); return tuple((lambda x: x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4)(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4))
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def mix(a, b, t): return a + (b - a) * t
TR = Matrix.Translation
def RX(a): return Matrix.Rotation(a, 4, "X")
def RY(a): return Matrix.Rotation(a, 4, "Y")
def RZ(a): return Matrix.Rotation(a, 4, "Z")
def E3(p, r, y): return RZ(y) @ RY(r) @ RX(p)   # pitch (nod: + looks down), roll, yaw

# ---------------------------------------------------------------- shapes: (bone, a, b, ra, rb, colour, k = how softly it melts in, flat = how much thinner front to back)
def S(b, a, c, ra, rb, col, k=.06, flat=1.): return dict(b=b, a=a, c=c, ra=ra, rb=rb, col=col, k=k, fl=flat)
def both(b, a, c, ra, rb, col, k=.06, flat=1.):
    m = lambda p: (-p[0], p[1], p[2]); return [S(b + "L", a, c, ra, rb, col, k, flat), S(b + "R", m(a), m(c), ra, rb, col, k, flat)]
def hand(w, d, r, col, n=3):
    """palm, three fingers and a thumb at wrist w, pointing along d (left hand; the right one is mirrored)"""
    w, d = Vector(w), Vector(d).normalized(); side = Vector((0, -1, 0)); nrm = d.cross(side).normalized(); o = both("hand", w + d * r * .3, w + d * r * 1.25, r * .92, r * 1.02, col, .02, 1.); J = {}
    for i in range(n):
        s = (i - (n - 1) / 2) * .78; a = w + d * r * (1.75 - .16 * abs(s)) + side * r * s; b = a + (d + side * s * .16).normalized() * r * .92; c = b + (d + side * s * .10).normalized() * r * .80; o += both(f"f{i}a", a, b, r * .37, r * .36, col, .012) + both(f"f{i}b", b, c, r * .36, r * .33, col, .012); J[f"f{i}a"], J[f"f{i}b"] = (a, b), (b, c)
    a = w + d * r * .75 + side * r * .85; b = a + (d * .55 + side).normalized() * r * .75; c = b + (d + side * .45).normalized() * r * .62; o += both("tha", a, b, r * .40, r * .37, col, .014) + both("thb", b, c, r * .37, r * .33, col, .012); J["tha"], J["thb"] = (a, b), (b, c)
    return o, J, nrm
def rabbit(P):
    """a rabbit from a few measures; returns shapes, joints, face places"""
    fur, dark, cream, cloth, cuff = P["fur"], P["tip"], P["cream"], P["cloth"], P["cuff"]; hz, cz, nz, h, hr = P["hips"], P["chest"], P["neck"], P["head"], P["hr"]; bw = P["bw"]; sh, el, wr = P["arm"]; d = (Vector(wr) - Vector(el)); q = P["hand"]; o = []
    o += [S("hips", (0, .01, hz), (0, .01, hz + .02), bw * 1.04, bw * 1.02, cloth, .08), S("spine", (0, -.012, mix(hz, cz, .45)), (0, 0, mix(hz, cz, .75)), bw * 1.02, bw * .90, cloth, .08), S("chest", (0, 0, cz), (0, 0, cz + .03), bw * .80, bw * .70, cloth, .08), S("neck", (0, 0, nz - .03), (0, .005, nz + .03), bw * .42, bw * .42, fur, .03)]
    o += [S("head", (0, .015, h + hr * .10), (0, .005, h + hr * .16), hr, hr * .98, fur, .05), S("head", (0, -.02, h - hr * .30), (0, -.03, h - hr * .30), hr * .90, hr * .86, fur, .10)]
    o += both("head", (hr * .52, -hr * .52, h - hr * .36), (hr * .50, -hr * .54, h - hr * .36), hr * .46, hr * .46, fur, .10)[:0] + [dict(x, b="head") for x in both("head", (hr * .50, -hr * .50, h - hr * .36), (hr * .48, -hr * .52, h - hr * .36), hr * .46, hr * .46, fur, .10)]
    o += [dict(x, b="head") for x in both("head", (hr * .17, -hr * .84, h - hr * .30), (hr * .15, -hr * .86, h - hr * .31), hr * .27, hr * .27, cream, .05)] + [S("head", (0, -hr * .76, h - hr * .54), (0, -hr * .78, h - hr * .54), hr * .27, hr * .26, cream, .07)]
    e0 = Vector(P["ear"][0]); e1, e2, e3 = (Vector(x) for x in P["ear"][1:]); w = P["earw"]
    for b, a, c, ra, rb, col in (("ea", e0, e1, w * .74, w, fur), ("eb", e1, e2, w, w * .92, fur), ("ec", e2, e3, w * .92, w * .50, dark)): o += both(b, a, c, ra, rb, col, .03 if b == 'ea' else .004, 2.1)
    sk, sr = P["arm_r"]; o += both("up", sh, el, sk, sk * .96, cloth, .05) + both("lo", el, Vector(el) + d * .72, sk * .96, sk * 1.08, cloth, .03) + both("lo", Vector(el) + d * .60, Vector(wr) + d.normalized() * .01, sr, sr * .95, fur, .012); H, J, nrm = hand(wr, d, q, fur); o += H
    hp, kn, an, fr = P["leg"]
    if P.get("skirt"): z0, r0, r1 = P["skirt"]; o += [S("hips", (0, .0, hz - .02), (0, .01, z0), bw * .98, r1, cloth, .08)]
    else: o += both("th", hp, kn, fr * 1.25, fr * 1.12, cloth, .05) + both("sn", kn, mix(Vector(kn), Vector(an), .78), fr * 1.12, fr * 1.16, cloth, .03) + both("sn", kn, an, fr * .8, fr * .8, fur, .012)
    fl = P["foot"]; o += both("ft", (an[0], an[1] + .01, fr * .80), (an[0] * 1.06, an[1] - fl, fr * .72), fr * .80, fr * .90, P.get("shoe", fur), .02)
    o += [S("hips", (0, bw * 1.12, hz + .03), (0, bw * 1.20, hz + .05), bw * .34, bw * .32, cream, .02)]
    jo = dict(hips=((0, 0, hz - .02), (0, 0, mix(hz, cz, .4)), None), spine=((0, 0, mix(hz, cz, .4)), (0, 0, cz), "hips"), chest=((0, 0, cz), (0, 0, nz - .02), "spine"), neck=((0, 0, nz - .02), (0, 0, nz + .03), "chest"), head=((0, 0, nz + .03), (0, 0, h + hr), "neck"))
    m = lambda p: (-p[0], p[1], p[2])
    def pair(n, a, c, par): a, c = tuple(a), tuple(c); jo[n + "L"] = (a, c, par if par in ("head", "chest", "hips") else par + "L"); jo[n + "R"] = (m(a), m(c), par if par in ("head", "chest", "hips") else par + "R")
    pair("ea", e0, e1, "head"); pair("eb", e1, e2, "ea"); pair("ec", e2, e3, "eb"); pair("up", sh, el, "chest"); pair("lo", el, wr, "up"); pair("hand", wr, Vector(wr) + d.normalized() * q * 1.6, "lo")
    for k in J: pair(k, *J[k], "hand" if k.endswith("a") else k[:-1] + "a")
    pair("th", hp, kn, "hips"); pair("sn", kn, an, "th"); pair("ft", an, (an[0] * 1.06, an[1] - fl, .03), "sn")
    return o, jo, nrm
TATER = dict(fur="#f6ead8", tip="#a8653a", cream="#fffaf0", cloth="#e2a32c", cuff="#c98218", hips=.270, chest=.445, neck=.550, head=.785, hr=.258, bw=.168, arm=((.138, .0, .485), (.240, .012, .385), (.322, -.012, .285)), arm_r=(.053, .038), hand=.042, ear=((.115, .03, .985), (.158, .035, 1.14), (.184, .035, 1.30), (.196, .03, 1.45)), earw=.072, leg=((.092, .0, .235), (.100, -.018, .145), (.104, .0, .055), .062), foot=.105, eye=(.108, .800, .092), browt=.72, iris="#5b3a1e", brow="#7a4a28", nose="#ef8f8f", inner="#f3b3a4")
MOMMY = dict(fur="#8a5a3c", tip="#5f3a26", cream="#f3dfc4", cloth="#b9a0dc", cuff="#9478c2", hips=.62, chest=.90, neck=1.045, head=1.262, hr=.248, bw=.178, arm=((.158, .0, .955), (.292, .03, .770), (.392, -.03, .590)), arm_r=(.060, .040), hand=.050, ear=((.104, .03, 1.455), (.150, .045, 1.62), (.180, .045, 1.79), (.196, .03, 1.94)), earw=.068, leg=((.095, .0, .52), (.10, -.02, .29), (.105, .0, .055), .064), foot=.12, skirt=(.175, .18, .262), shoe="#ef8fb0", eye=(.104, 1.285, .084), browt=.62, iris="#4e6b3a", brow="#4a2c1c", nose="#d9807c", inner="#e0a592")
CRUMB = dict(fur="#eaa545", tip="#c9792a", cream="#fff3dd", cloth="#fbf7ef", cuff="#d8d0c4", hips=.285, chest=.45, neck=.555, head=.735, hr=.235, bw=.205, arm=((.165, .0, .49), (.262, .0, .395), (.335, -.03, .300)), arm_r=(.050, .042), hand=.042, ear=((.165, .02, .915), (.185, .02, .955), (.200, .02, .985), (.208, .02, 1.005)), earw=.072, leg=((.092, .0, .22), (.098, -.018, .14), (.104, .0, .055), .062), foot=.085, eye=(.100, .775, .060), iris="#24160e", brow="#7a4a18", nose="#e98b8b", inner="#f3b3a4")
MOUSE = dict(CRUMB, fur="#9aa3b5", tip="#7d869a", cream="#eef0f4", cloth="#c8434f", cuff="#f2d9a0", ear=((.150, .02, .930), (.190, .02, 1.00), (.215, .02, 1.05), (.225, .02, 1.08)), earw=.115, bw=.180, brow="#5d6577", nose="#ee9aa6")
MOLE = dict(CRUMB, fur="#5b4a55", tip="#463842", cream="#d9bfb0", cloth="#3f7d5a", cuff="#2f5f45", earw=.045, eye=(.092, .775, .042), brow="#2f242b", nose="#f0a0a0", bw=.215)
SPEC = dict(tater=TATER, mommy=MOMMY, crumb=CRUMB, mouse=MOUSE, mole=MOLE)

def field(o, P):
    """distance to every shape for points P (n,3)"""
    D = np.empty((len(o), len(P)), np.float32)
    for i, s in enumerate(o):
        a, c = np.array(s["a"], np.float32), np.array(s["c"], np.float32); f = np.array((1, s["fl"], 1), np.float32); p = (P - a) * f; b = (c - a) * f; L = max(float(b @ b), 1e-9); t = np.clip(p @ b / L, 0, 1); D[i] = np.linalg.norm(p - t[:, None] * b, axis=1) - (s["ra"] + (s["rb"] - s["ra"]) * t)
    return D
def melt(o, D):
    d = D[0].copy()
    for s, e in zip(o[1:], D[1:]): h = np.maximum(s["k"] - np.abs(d - e), 0) / s["k"]; d = np.minimum(d, e) - h * h * s["k"] * .25
    return d
def skin(o, vox):
    """one closed mesh with weights and colours"""
    pts = np.array([q for s in o for q in (s["a"], s["c"])], np.float32); r = max(max(s["ra"], s["rb"]) for s in o); lo = pts.min(0) - r - .02; n = np.ceil((pts.max(0) + r + .02 - lo) / vox).astype(int); A = np.empty(n, np.float32); y, z = np.meshgrid(np.arange(n[1]), np.arange(n[2]), indexing="ij"); yz = np.stack([y.ravel(), z.ravel()], 1).astype(np.float32) * vox + lo[1:]
    for i in range(0, n[0], 8):
        m = min(8, n[0] - i); P = np.concatenate([np.concatenate([np.full((len(yz), 1), lo[0] + (i + j) * vox, np.float32), yz], 1) for j in range(m)]); A[i:i + m] = melt(o, field(o, P)).reshape(m, n[1], n[2])
    g = openvdb.FloatGrid(4 * vox); g.copyFromArray(np.clip(A, -4 * vox, 4 * vox)); V, F = g.convertToQuads(isovalue=0.0); V = np.array(V, np.float32) * vox + lo; F = np.array(F)
    a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; nr = np.cross(b - a, c - a); ce = V[F].mean(1); out = melt(o, field(o, ce + nr / (np.linalg.norm(nr, axis=1, keepdims=True) + 1e-9) * vox)); F = F[:, ::-1] if np.median(out) < 0 else F
    D = field(o, V); bones = sorted({s["b"] for s in o}); B = np.stack([D[[i for i, s in enumerate(o) if s["b"] == b]].min(0) for b in bones]); W = np.exp(-np.maximum(B - B.min(0), 0) / np.array([.045 if b[:2] in ('ea', 'eb', 'ec') else .017 for b in bones])[:, None]); W[W < .03] = 0; W /= W.sum(0)
    cols = sorted({s["col"] for s in o}); K = np.stack([D[[i for i, s in enumerate(o) if s["col"] == c]].min(0) for c in cols]); K = np.exp(-(K - K.min(0)) / .0035); K /= K.sum(0); C = (K.T @ np.array([lin(c) for c in cols])).astype(np.float32); return V, F, bones, W.T.astype(np.float32), C

# ---------------------------------------------------------------- materials
def base(name, rough=.8):
    m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree.nodes; b = next(x for x in n if x.type == "BSDF_PRINCIPLED"); b.inputs["Roughness"].default_value = rough; b.inputs["Specular IOR Level"].default_value = .25; return m, n, m.node_tree.links, b
def felt(name, col=None, bump=.10, scale=150, sheen=.35, rough=.85):
    """soft cloth or short fur: fine bumps, a bright soft edge"""
    m, n, l, b = base(name, rough); nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = scale; nz.inputs["Detail"].default_value = 3; tc = n.new("ShaderNodeTexCoord"); at = n.new("ShaderNodeAttribute"); at.attribute_name = "rest"; l.new(at.outputs["Vector"] if col is None else tc.outputs["Object"], nz.inputs["Vector"]); bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump; bp.inputs["Distance"].default_value = .01; l.new(nz.outputs[0], bp.inputs["Height"]); l.new(bp.outputs[0], b.inputs["Normal"])
    mx = n.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs["Factor"].default_value = .30; rp = n.new("ShaderNodeValToRGB"); rp.color_ramp.elements[0].position = .30; rp.color_ramp.elements[0].color = (.55, .50, .50, 1); rp.color_ramp.elements[1].position = .62; l.new(nz.outputs[0], rp.inputs[0]); l.new(rp.outputs[0], mx.inputs["B"]); l.new(mx.outputs["Result"], b.inputs["Base Color"])
    if col is None: c = n.new("ShaderNodeVertexColor"); c.layer_name = "Col"; l.new(c.outputs[0], mx.inputs["A"])
    else: mx.inputs["A"].default_value = (*lin(col), 1)
    b.inputs["Sheen Weight"].default_value = sheen; b.inputs["Sheen Roughness"].default_value = .4; return m
def plain(name, col, rough=.5, emit=0., metal=0.):
    m, n, l, b = base(name, rough); b.inputs["Base Color"].default_value = (*lin(col), 1); b.inputs["Metallic"].default_value = metal
    if emit: b.inputs["Emission Color"].default_value = (*lin(col), 1); b.inputs["Emission Strength"].default_value = emit
    return m
def eyemat(name, iris):
    """white, iris and pupil by the angle from the middle of the eye; the object colour (red) sets the pupil size"""
    m, n, l, b = base(name, .12); b.inputs["Specular IOR Level"].default_value = .6; tc = n.new("ShaderNodeTexCoord"); vn = n.new("ShaderNodeVectorMath"); vn.operation = "NORMALIZE"; l.new(tc.outputs["Object"], vn.inputs[0]); dt = n.new("ShaderNodeVectorMath"); dt.operation = "DOT_PRODUCT"; dt.inputs[1].default_value = (0, -1, 0); l.new(vn.outputs[0], dt.inputs[0]); ac = n.new("ShaderNodeMath"); ac.operation = "ARCCOSINE"; l.new(dt.outputs["Value"], ac.inputs[0]); oi = n.new("ShaderNodeObjectInfo"); sp = n.new("ShaderNodeSeparateColor"); l.new(oi.outputs["Color"], sp.inputs[0])
    def step(sz, k):
        a = n.new("ShaderNodeMath"); a.operation = "MULTIPLY"; l.new(sp.outputs[0], a.inputs[0]); a.inputs[1].default_value = sz; s = n.new("ShaderNodeMapRange"); s.interpolation_type = "SMOOTHSTEP"; l.new(ac.outputs[0], s.inputs[0]); l.new(a.outputs[0], s.inputs[1]); q = n.new("ShaderNodeMath"); q.operation = "ADD"; l.new(a.outputs[0], q.inputs[0]); q.inputs[1].default_value = k; l.new(q.outputs[0], s.inputs[2]); return s.outputs[0]
    def mx(f, a, bb): x = n.new("ShaderNodeMix"); x.data_type = "RGBA"; l.new(f, x.inputs["Factor"]); [x.inputs[k].__setattr__("default_value", (*v, 1)) if isinstance(v, tuple) else l.new(v, x.inputs[k]) for k, v in (("A", a), ("B", bb))]; return x.outputs["Result"]
    c = lin(iris); i = mx(step(.44, .05), (.004, .003, .004), tuple(min(1, x * 2.1) for x in c)); i = mx(step(.66, .06), i, tuple(x * .35 for x in c)); i = mx(step(.76, .04), i, (.93, .92, .90)); l.new(i, b.inputs["Base Color"]); l.new(i, b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = .06; return m
def mesh(name, V, F, mat, smooth=True, coll=None):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(map(float, v)) for v in V], [], [tuple(map(int, f)) for f in F]); me.materials.append(mat); me.polygons.foreach_set("use_smooth", [smooth] * len(me.polygons)); o = bpy.data.objects.new(name, me); (coll or bpy.context.scene.collection).objects.link(o); return o
def ball(name, r, mat, sc=(1, 1, 1), seg=32, half=0, coll=None):
    """sphere; half=1 keeps the top, -1 the bottom"""
    V, F = [], []; rg = seg // 2; u0, u1 = (0, PI / 2) if half > 0 else (PI / 2, PI) if half < 0 else (0, PI)
    for i in range(rg + 1):
        a = mix(u0, u1, i / rg)
        for j in range(seg): b = 2 * PI * j / seg; V.append((r * sc[0] * math.sin(a) * math.cos(b), r * sc[1] * math.sin(a) * math.sin(b), r * sc[2] * math.cos(a)))
    for i in range(rg):
        for j in range(seg): F.append((i * seg + j, (i + 1) * seg + j, (i + 1) * seg + (j + 1) % seg, i * seg + (j + 1) % seg))
    return mesh(name, V, F, mat, coll=coll)
def tubeV(P, R, seg=8, closed=False):
    """round tube along points P with radii R"""
    P = [Vector(p) for p in P]; n = len(P); V, F = [], []; up = Vector((0, 1, 0))
    for i, p in enumerate(P):
        d = ((P[(i + 1) % n] if closed or i < n - 1 else p) - (P[i - 1] if closed or i else p)).normalized(); a = d.cross(up); a = a.normalized() if a.length > 1e-4 else Vector((1, 0, 0)); b = d.cross(a).normalized(); r = R[i] if isinstance(R, (list, tuple)) else R
        for j in range(seg): q = 2 * PI * j / seg; V.append(tuple(p + (a * math.cos(q) + b * math.sin(q)) * r))
    for i in range(n if closed else n - 1):
        k = (i + 1) % n
        for j in range(seg): F.append((i * seg + j, i * seg + (j + 1) % seg, k * seg + (j + 1) % seg, k * seg + j))
    if not closed: F += [tuple(range(seg))[::-1], tuple(range((n - 1) * seg, n * seg))]
    return V, F
def curve(P, R, k=5):
    P = [Vector(p) for p in P]; A, B = [], []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        for j in range(k): t = j / k; A.append(((b * 2) + (c - a) * t + (a * 2 - b * 5 + c * 4 - d) * t * t + (b * 3 - a - c * 3 + d) * t ** 3) / 2); B.append(mix(R[i], R[i + 1], t))
    return A + [P[-1]], B + [R[-1]]
# ---------------------------------------------------------------- the mouth: width, upper height, lower height, corners up (smile), squareness
MOUTH = dict(rest=(.30, .012, .012, .035, 2), MBP=(.29, .0, .0, .012, 2), AI=(.33, .10, .30, .03, 2.1), E=(.40, .09, .16, .05, 2.4), O=(.19, .15, .22, .0, 2), U=(.125, .10, .12, -.01, 2), FV=(.30, .015, .085, .02, 2.6), L=(.31, .10, .16, .03, 2.1), smile=(.44, .010, .012, .15, 2), grin=(.46, .03, .20, .16, 2.2), sad=(.30, .010, .010, -.11, 2), flat=(.34, .006, .006, -.004, 2), small=(.13, .012, .012, -.01, 2), scream=(.36, .20, .46, -.02, 2.3), wobble=(.30, .02, .05, -.09, 3))
NEUTRAL = dict(off=(0, 0, 0), hip=(0, 0, 0), sp=(0, 0, 0), hd=(0, 0, 0), hL=None, hR=None, eL=None, eR=None, cL=.25, cR=.25, pL=None, pR=None, fL=(0, 0, 0), fR=(0, 0, 0), earL=(0, 0, 0), earR=(0, 0, 0), br=(0, 0, 0), lid=(.90, .70), slant=0., look=None, pup=1., m={}, jaw=0., cheek=0., sq=0., nose=0.)
class Char:
    def __init__(s, kind, coll=None):
        s.kind = kind; Q = s.Q = SPEC[kind]; s.coll = coll or bpy.context.scene.collection; o, s.J, s.nrm = rabbit(Q); vox = float(os.environ.get("MOM_VOX", .0072)) * (1.25 if kind == "mommy" else 1); key = hashlib.sha1((repr(o) + str(vox) + "v4").encode()).hexdigest()[:12]; os.makedirs(CACHE, exist_ok=True); f = f"{CACHE}/{kind}-{key}.npz"
        if not os.path.exists(f): V, F, bn, W, C = skin(o, vox); np.savez(f"{f}.{os.getpid()}.npz", V=V, F=F, bn=np.array(bn), W=W, C=C); os.replace(f"{f}.{os.getpid()}.npz", f)
        z = np.load(f); V, F, bn, W, C = z["V"], z["F"], [str(x) for x in z["bn"]], z["W"], z["C"]; s.V = V; hr, h = Q["hr"], Q["head"]
        s.armature(); s.body = mesh(kind, V, F, felt(kind + "-skin", None, .07, 120), coll=s.coll); me = s.body.data; me.color_attributes.new("Col", "FLOAT_COLOR", "POINT").data.foreach_set("color", np.concatenate([s.paint(V, C), np.ones((len(V), 1))], 1).astype(np.float32).ravel()); me.attributes.new("rest", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", V.astype(np.float32).ravel())
        s.bind(s.body, bn, W); s.bvh = BVHTree.FromPolygons([tuple(map(float, v)) for v in V], [tuple(map(int, q)) for q in F]); s.head = []; s.keys(); s.face(); s.extras(); [setattr(q[0], 'parent', s.arm) for q in s.head]; s.objs = [s.arm, s.body, *[q[0] for q in s.head]] + s.skinned
    def paint(s, V, C):
        """hand-painted extras on the skin: pink inside the ears, rosy cheeks, warm shade under the chin"""
        Q = s.Q; hr, h = Q["hr"], Q["head"]; C = C.copy(); pk = np.array(lin(Q["inner"])); E = [np.array(x) for x in Q["ear"]]; w = Q["earw"]
        for sg in (1, -1):
            P = V * np.array((sg, 1, 1)); d = np.full(len(V), 9.); 
            for a, b in zip(E, E[1:]): t = np.clip(((P - a) @ (b - a)) / ((b - a) @ (b - a)), 0, 1); q = P - a - t[:, None] * (b - a); d = np.minimum(d, np.hypot(q[:, 0], q[:, 2]))
            k = np.clip((w * .62 - d) / (w * .18), 0, 1) * (V[:, 1] < E[0][1] - .004) * (V[:, 2] > E[0][2] + .02) * (V[:, 2] < E[3][2] - w * .1) * np.clip((np.sqrt(((V - np.array((0, .01, h + hr * .13))) ** 2).sum(1)) - hr * 1.03) / (hr * .10), 0, 1); C = C * (1 - k[:, None]) + pk * k[:, None]
            c = np.array((sg * hr * .66, -hr * .74, h - hr * .30)); k = .42 * np.exp(-((V - c) ** 2).sum(1) / (hr * .24) ** 2); C = C * (1 - k[:, None]) + np.array(lin("#f08a7c")) * k[:, None]
        return C
    def armature(s):
        a = bpy.data.armatures.new(s.kind + "-rig"); s.arm = bpy.data.objects.new(s.kind + "-rig", a); s.coll.objects.link(s.arm); bpy.context.view_layer.objects.active = s.arm; bpy.ops.object.mode_set(mode="EDIT")
        for n, (h, t, p) in s.J.items(): b = a.edit_bones.new(n); b.head, b.tail = h, t; b.roll = 0
        for n, (h, t, p) in s.J.items():
            if p: a.edit_bones[n].parent = a.edit_bones[p]
        bpy.ops.object.mode_set(mode="OBJECT"); s.R = {b.name: b.matrix_local.copy() for b in a.bones}; s.Ri = {k: v.inverted() for k, v in s.R.items()}; s.H = {k: Vector(v[0]) for k, v in s.J.items()}; s.order = list(s.J); s.arm.hide_render = True; s.skinned = []
    def bind(s, o, bn, W):
        for i, b in enumerate(bn):
            g = o.vertex_groups.new(name=b); w = W[:, i]; ix = np.nonzero(w)[0]; q = np.round(w[ix], 2)
            for v in np.unique(q):
                if v > 0: g.add(ix[q == v].tolist(), float(v), "REPLACE")
        m = o.modifiers.new("skin", "ARMATURE"); m.object = s.arm; m.use_deform_preserve_volume = True; o.parent = s.arm
    def hit(s, x, z, y0=-2.):
        r = s.bvh.ray_cast(Vector((x, y0, z)), Vector((0, 1, 0))); return (r[0], r[1]) if r[0] else (Vector((x, 0, z)), Vector((0, -1, 0)))
    def keys(s):
        """shape keys of the skin: jaw, cheeks, squash of the head"""
        Q = s.Q; hr, h = Q["hr"], Q["head"]; V = s.V; b = s.body; b.shape_key_add(name="Basis"); s.sk = {}
        def add(n, D): k = b.shape_key_add(name=n); k.data.foreach_set("co", (V + D).astype(np.float32).ravel()); k.value = 0; s.sk[n] = k
        g = lambda c, r: np.exp(-((V - np.array(c)) ** 2).sum(1) / r ** 2)[:, None]; s.jawc, s.jawr = (0, -hr * .80, h - hr * .72), hr * .34; add("jaw", g(s.jawc, s.jawr) * np.array((0, .015, -.09 * hr)))
        add("cheek", sum(g((q * hr * .62, -hr * .62, h - hr * .34), hr * .34) * np.array((q * .10 * hr, -.06 * hr, .13 * hr)) for q in (1, -1))); k = np.clip((V[:, 2:3] - s.H["head"].z) / hr, 0, 1); k = k * (V[:, 2:3] < h + hr * 1.6) * (np.abs(V[:, :1]) < hr * 1.4); add("squash", k * np.concatenate([V[:, :1] * .10, V[:, 1:2] * .06, -(V[:, 2:3] - s.H["head"].z) * .12], 1))
    def lip(s, P, at):
        """the points of one mouth shape on the face: grid across (25) and down (11), and the lip line around it"""
        Q = s.Q; hr = Q["hr"]; w, up, dn, sm, n = P; w, up, dn, sm = (x * hr for x in (w, up, dn, sm)); G = []; jaw = lambda x, z: math.exp(-((x - s.jawc[0]) ** 2 + (z - s.jawc[2]) ** 2) / s.jawr ** 2)
        def pt(u, v): x = w * u; e = max(0, 1 - abs(u) ** n) ** (1 / n); z = at + sm * (u * u - .3) + v * (up if v > 0 else dn) * e; q, nn = s.hit(x, z); return q + nn * (.0022 * hr / .2 + 1.25 * .09 * hr * max(0, -nn.z) * jaw(x, z) * min(1, dn / (.4 * hr)))
        for i in range(25):
            u = math.sin(PI * (i / 24 - .5))
            for j in range(11): G.append(pt(u, 1 - j / 5))
        L = [pt(math.sin(PI * (i / 24 - .5)), 1.0) for i in range(25)] + [pt(math.sin(PI * (.5 - i / 24)), -1.0) for i in range(1, 24)]; return G, L
    def face(s):
        Q = s.Q; hr, h = Q["hr"], Q["head"]; c = s.coll; ex, ez, er = Q["eye"]; s.eyes = []; fur = felt(s.kind + "-lid", Q.get("lid", Q["fur"]), .10, 170); em = eyemat(s.kind + "-eye", Q["iris"]); hi = plain(s.kind + "-hi", "#ffffff", .3, 3.0); bm = felt(s.kind + "-brow", Q["brow"], .2, 220)
        for sg in (1, -1):
            p, n = s.hit(sg * ex, ez); ctr = p + Vector((sg * -.10 * er, er * .52, 0)); e = ball("eye", er, em, coll=c); up = ball("lidU", er * 1.07, fur, half=1, coll=c); lo = ball("lidL", er * 1.05, fur, half=-1, coll=c); g1 = ball("hi1", er * .17, hi, seg=12, coll=c); g2 = ball("hi2", er * .085, hi, seg=10, coll=c)
            for o in (up, lo): m = o.modifiers.new("t", "SOLIDIFY"); m.thickness = er * .10; m.offset = 1
            bw = er * 1.05; P = [(sg * mix(-bw, bw, i / 8), -er * .10 * math.sin(PI * i / 8), er * .30 * math.sin(PI * (i / 8 * .86 + .10))) for i in range(9)]; V, F = tubeV(P, [er * Q.get('browt', 1) * (.10 + .13 * math.sin(PI * clamp(i / 8 * .9 + .10))) for i in range(9)], 10); b = mesh("brow", V, F, bm, coll=c); b.modifiers.new("s", "SUBSURF").render_levels = 1; s.eyes.append(dict(sg=sg, c=ctr, e=e, up=up, lo=lo, hi=(g1, g2), b=b, r=er)); s.head += [(o, None) for o in (e, up, lo, g1, g2, b)]
        # mouth
        at = h - hr * Q.get('mouth', .52); G0, L0 = s.lip(MOUTH["rest"], at); F = [(i * 11 + j, i * 11 + j + 1, (i + 1) * 11 + j + 1, (i + 1) * 11 + j) for i in range(24) for j in range(10)]; mm, n, l, b = base(s.kind + "-mouth", .55); vc = n.new("ShaderNodeVertexColor"); vc.layer_name = "Col"; l.new(vc.outputs[0], b.inputs["Base Color"]); l.new(vc.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = .05; s.mo = mesh("mouth", G0, F, mm, coll=c); col = []
        for i in range(25):
            u = math.sin(PI * (i / 24 - .5))
            for j in range(11): v = 1 - j / 5; tooth = v > .42 and .03 < abs(u) < .30; tongue = v < -.30 and abs(u) < .75; col += [*(lin("#fffdf5") if tooth else lin("#e2696e") if tongue else lin("#3a0f16")), 1]
        s.mo.data.color_attributes.new("Col", "FLOAT_COLOR", "POINT").data.foreach_set("color", col); lm = plain(s.kind + "-lip", Q.get("lipc", "#5a2a22"), .7); rr = hr * .017; V, F = tubeV(L0, rr, 6, True); s.li = mesh("lip", V, F, lm, coll=c); s.mk = {}
        for o in (s.mo, s.li): o.shape_key_add(name="Basis")
        for k, P in MOUTH.items():
            G, L = s.lip(P, at)
            for o, X in ((s.mo, G), (s.li, tubeV(L, rr, 6, True)[0])): q = o.shape_key_add(name=k); q.data.foreach_set("co", np.array([tuple(v) for v in X], np.float32).ravel()); q.value = 0; s.mk.setdefault(k, []).append(q)
        for o, d in ((s.mo, .0016), (s.li, .0024)): w = o.modifiers.new("skin", "SHRINKWRAP"); w.target = s.body; w.wrap_method = "NEAREST_SURFACEPOINT"; w.wrap_mode = "OUTSIDE"; w.offset = d * hr / .2  # half-open mouths and a dropped jaw never sink into the skin
        s.head += [(s.mo, Matrix()), (s.li, Matrix())]; p, n = s.hit(0, h - hr * .10); s.nz = ball("nose", hr * .125, plain(s.kind + "-nose", Q["nose"], .35), (1.15, .75, .78), 24, coll=c); s.nzp = p + n * hr * .02; s.head.append((s.nz, None))
        q, _ = s.hit(0, h - hr * .40); V, F = tubeV([s.hit(0, mix(h - hr * .25, at + hr * .012, i / 5))[0] + Vector((0, -.001, 0)) for i in range(6)], hr * .012, 6); s.head.append((mesh("phil", V, F, lm, coll=c), Matrix()))
        for sg in (1, -1):
            for k in range(2): p, n = s.hit(sg * hr * .30, h - hr * (.30 + .11 * k)); a = p; V, F = tubeV([a + Vector((sg * hr * .62 * t, -hr * .10 * t, hr * ((.10 - .16 * k) * t - .16 * t * t))) for t in (0, .33, .66, 1)], [hr * .010, hr * .009, hr * .006, hr * .002], 5); s.head.append((mesh("whisker", V, F, plain("wh", "#fff6e6", .5), coll=c), Matrix()))
    def ring(s, bone, ctr, ax, r, mat, n=40, name="ring", w=None, push=.0):
        """a soft ring that lies on the clothes: collar, belt, cuff. Skinned like the bone below it"""
        ctr, ax = Vector(ctr), Vector(ax).normalized(); a = ax.orthogonal().normalized(); b = ax.cross(a); P = []
        for i in range(n): q = 2 * PI * i / n; d = a * math.cos(q) + b * math.sin(q); t = s.bvh.ray_cast(ctr, d, .6); P.append((t[0] if t[0] else ctr + d * .1) + d * push)
        P = [(P[i - 1] + P[i] * 2 + P[(i + 1) % n]) / 4 for i in range(n)]; V, F = tubeV(P, r, 8, True); o = mesh(name, V, F, mat, coll=s.coll); s.bind(o, [bone] if not w else list(w), np.ones((len(V), 1), np.float32) if not w else np.tile(np.array(list(w.values()), np.float32), (len(V), 1))); s.skinned.append(o); return o
    def on(s, o, m): s.head.append((o, m)); return o
    def extras(s):
        Q = s.Q; hr, h = Q["hr"], Q["head"]; cu = felt(s.kind + "-cuff", Q["cuff"], .12, 200); sh, el, wr = (Vector(x) for x in Q["arm"]); d = wr - el; sk = Q["arm_r"][0]
        for sg, sd in ((1, "L"), (-1, "R")): f = lambda v: Vector((v.x * sg, v.y, v.z)); s.ring("lo" + sd, f(el + d * .80), f(d), sk * .20, cu, 24)
        s.ring("chest", (0, 0, Q["neck"] - .035), (0, .12, 1), Q["bw"] * .10, cu, w=dict(chest=.7, neck=.3))
        if s.kind == "tater":
            for z in (.505, .42, .335): p, n = s.hit(0, z); b = ball("button", .0125, plain("btn", "#fff3d6", .35), (1, .5, 1), 16, coll=s.coll); b.data.transform(TR(p + n * .002)); s.bind(b, ["chest", "spine"], np.tile(np.array([[clamp((z - .36) / .1), 1 - clamp((z - .36) / .1)]], np.float32), (len(b.data.vertices), 1))); s.skinned.append(b)
        if s.kind == "mommy":
            s.ring("spine", (0, 0, .735), (0, 0, 1), .021, cu, push=.004); pk = plain("curler", "#f27fa8", .45); pd = plain("curler2", "#c9527e", .5); hair = felt("hair", "#4a2c1c", .25, 120)
            for k, (x, z, y, ry) in enumerate(((0, 1.512, -.085, 0), (-.122, 1.474, -.075, -.42), (.122, 1.474, -.075, .42))):
                M = TR((x, y, z)) @ RY(ry); V, F = tubeV([(-.048 + .096 * i / 12, 0, 0) for i in range(13)], [.034 + (.004 if i % 2 else 0) for i in range(13)], 18); s.curl = s.curl + [len(s.head)] if k else [len(s.head)]; s.on(mesh("curler", V, F, pk, coll=s.coll), M)
                for e in (-1, 1): s.on(ball("cap", .025, pd, (.35, 1, 1), 16, coll=s.coll), M @ TR((e * .048, 0, 0)))
                V, F = tubeV([(-.040 + .080 * i / 6, .010, -.028) for i in range(7)], [.020, .034, .038, .040, .038, .034, .020], 12); s.on(mesh("hair", V, F, hair, coll=s.coll), M)
            for sg in (1, -1): V, F = tubeV([(sg * (.012 + .030 * t), -.006 * t, -.05 * t * t * 3) for t in (0, .5, 1, 1.4)], [.012, .014, .015, .013], 8); p, n = s.hit(0, .735); o = mesh("bow", V, F, cu, coll=s.coll); o.data.transform(TR(p + n * .022)); s.bind(o, ["spine"], np.ones((len(V), 1), np.float32)); s.skinned.append(o)
        if s.kind == "crumb":
            mo = felt("moustache", "#6b3d12", .2, 200)
            for sg in (1, -1): p, n = s.hit(sg * hr * .10, h - hr * .33); V, F = tubeV(*curve([p + Vector((sg * hr * x, -hr * .10, hr * z)) for x, z in ((-.06, 0), (.10, -.03), (.26, -.05), (.42, .02), (.50, .13), (.45, .21))], [hr * x for x in (.055, .085, .075, .055, .035, .012)]), 14); s.on(mesh("moustache", V, F, mo, coll=s.coll), Matrix())
            bt = plain("bow", "#b3202c", .5); p, n = s.hit(0, Q["neck"] - .045); [s.pin(ball("bow", .040, bt, (1.1, .5, .8), 18, coll=s.coll), p + n * .02 + Vector((sg * .042, 0, 0)), "chest") for sg in (1, -1)]; s.pin(ball("bow", .017, bt, (1, .9, 1), 14, coll=s.coll), p + n * .03, "chest")
            tq = felt("toque", "#ffffff", .06, 90); V, F = tubeV([(0, 0, -.02), (0, 0, .07)], [.105, .098], 24); s.on(mesh("toque", V, F, tq, coll=s.coll), TR((0, .0, h + hr * 1.12)) @ RX(-.06)); s.on(ball("toque", .125, tq, (1, 1, .62), 28, coll=s.coll), TR((0, .005, h + hr * 1.12 + .105)))
    def pin(s, o, p, bone): o.data.transform(TR(p)); s.bind(o, [bone], np.ones((len(o.data.vertices), 1), np.float32)); s.skinned.append(o)
    # ------------------------------------------------------------ posing
    def ik(s, a, t, l1, l2, pole):
        v = t - a; L = clamp(v.length, abs(l1 - l2) + 1e-3, (l1 + l2) * .999); d = v.normalized() if v.length > 1e-6 else Vector((0, 0, -1)); x = (l1 * l1 - l2 * l2 + L * L) / (2 * L); y = math.sqrt(max(0, l1 * l1 - x * x)); q = pole - d * pole.dot(d); q = q.normalized() if q.length > 1e-5 else d.orthogonal().normalized(); return a + d * x + q * y, a + d * L
    def pose(s, p, root):
        p = {**NEUTRAL, **p}; J, H = s.J, s.H; D = {}; s.root = root; sq = p["sq"]; M = root @ Matrix.Diagonal((1 + sq * .5, 1 + sq * .5, 1 - sq, 1)); at = lambda h, R: TR(h) @ R @ TR(-h); Rr = lambda m: m.to_quaternion()
        D["hips"] = TR(Vector(p["off"])) @ at(H["hips"], E3(*p["hip"])); a, b, c = p["sp"]; D["spine"] = D["hips"] @ at(H["spine"], E3(a * .5, b * .5, c * .5)); D["chest"] = D["spine"] @ at(H["chest"], E3(a * .5, b * .5, c * .5)); a, b, c = p["hd"]; D["neck"] = D["chest"] @ at(H["neck"], E3(a * .3, b * .3, c * .3)); D["head"] = D["neck"] @ at(H["head"], E3(a * .7, b * .7, c * .7))
        for sd, sg in (("L", 1), ("R", -1)):
            back, out, fold = p["ear" + sd]; D["ea" + sd] = D["head"] @ at(H["ea" + sd], RY(sg * out) @ RX(-back)); D["eb" + sd] = D["ea" + sd] @ at(H["eb" + sd], RX(-back * .35) @ (RY(sg * fold) if s.kind != "tater" or sg > 0 else RY(sg * fold))); D["ec" + sd] = D["eb" + sd] @ at(H["ec" + sd], RX(-back * .3) @ RY(sg * fold * .75))
            hu, hl, hh = H["up" + sd], H["lo" + sd], H["hand" + sd]; S0 = D["chest"] @ hu; t = p["h" + sd]; t = Vector(t) if t is not None else D["chest"] @ (hh + Vector((-sg * .10, -.02, -.02)) * (s.Q["hr"] / .22)); e = p["e" + sd]; pole = Vector(e) if e else Vector((sg * .9, .55, -.45)); E_, T_ = s.ik(S0, t, (hl - hu).length, (hh - hl).length, pole)
            q0 = Rr(D["chest"]); q1 = (q0 @ (hl - hu)).rotation_difference(E_ - S0) @ q0; D["up" + sd] = TR(S0) @ q1.to_matrix().to_4x4() @ TR(-hu); q2 = (q1 @ (hh - hl)).rotation_difference(T_ - E_) @ q1; D["lo" + sd] = TR(E_) @ q2.to_matrix().to_4x4() @ TR(-hl); fd = (Vector(J["hand" + sd][1]) - hh).normalized(); nr = Vector((s.nrm.x * sg, s.nrm.y, s.nrm.z)) * (1 if sg > 0 else -1) if False else Vector((s.nrm.x * sg, s.nrm.y, s.nrm.z))
            P_ = p["p" + sd]
            if P_:  # (finger direction, palm normal) in character space
                f, n = Vector(P_[0]).normalized(), Vector(P_[1]); n = (n - f * n.dot(f)).normalized(); A = Matrix((fd, nr, fd.cross(nr))).transposed(); B = Matrix((f, n, f.cross(n))).transposed(); q3 = (B @ A.inverted()).to_quaternion()
            else: q3 = q2
            D["hand" + sd] = TR(T_) @ q3.to_matrix().to_4x4() @ TR(-hh); ax = fd.cross(nr); cu = p["c" + sd]; cu = cu if isinstance(cu, (tuple, list)) else (cu,) * 4
            for i in range(3): D[f"f{i}a{sd}"] = D["hand" + sd] @ at(H[f"f{i}a{sd}"], Matrix.Rotation(cu[i] * 1.25, 4, ax)); D[f"f{i}b{sd}"] = D[f"f{i}a{sd}"] @ at(H[f"f{i}b{sd}"], Matrix.Rotation(cu[i] * 1.45, 4, ax))
            D["tha" + sd] = D["hand" + sd] @ at(H["tha" + sd], Matrix.Rotation(cu[3] * .7, 4, ax)); D["thb" + sd] = D["tha" + sd] @ at(H["thb" + sd], Matrix.Rotation(cu[3] * .9, 4, ax))
            hu, hl, hh = H["th" + sd], H["sn" + sd], H["ft" + sd]; S0 = D["hips"] @ hu; f = p["f" + sd]; t = hh + Vector(f[:3]); E_, T_ = s.ik(S0, t, (hl - hu).length, (hh - hl).length, Vector((sg * .18, -1, .2))); q0 = Rr(D["hips"]); q1 = (q0 @ (hl - hu)).rotation_difference(E_ - S0) @ q0; D["th" + sd] = TR(S0) @ q1.to_matrix().to_4x4() @ TR(-hu); q2 = (q1 @ (hh - hl)).rotation_difference(T_ - E_) @ q1; D["sn" + sd] = TR(E_) @ q2.to_matrix().to_4x4() @ TR(-hl); D["ft" + sd] = TR(T_) @ E3(f[3] if len(f) > 3 else 0, 0, f[4] if len(f) > 4 else 0) @ TR(-hh)
        for n in s.order: pa = J[n][2]; P_ = D[n] @ s.R[n]; s.arm.pose.bones[n].matrix_basis = (s.Ri[pa] @ s.R[n]).inverted() @ (D[pa] @ s.R[pa]).inverted() @ P_ if pa else s.Ri[n] @ P_
        s.D = D; s.arm.matrix_world = M; HL = D["head"]; HM = M @ HL; s.HM = HM
        s.sk["jaw"].value = p["jaw"]; s.sk["cheek"].value = p["cheek"]; s.sk["squash"].value = clamp(sq * 2, -1, 1); hr = s.Q["hr"]
        for k, L in s.mk.items():
            for q in L: q.slider_min = -1; q.slider_max = 2; q.value = p["m"].get(k, 0)
        inv = HM.inverted(); tg = inv @ Vector(p["look"]) if p["look"] is not None else None
        for e in s.eyes:
            sg, c, r = e["sg"], e["c"], e["r"]; d = (tg - c).normalized() if tg is not None else Vector((0, -1, 0)); yaw = clamp(math.atan2(d.x, -d.y), -.62, .62); pit = clamp(math.asin(clamp(d.z, -1, 1)), -.50, .50); e["e"].matrix_basis = HL @ TR(c) @ RZ(yaw) @ RX(-pit); e["e"].color = (p["pup"], 0, 0, 1)
            u, w = p["lid"] if not isinstance(p["lid"][0], tuple) else p["lid"][0 if sg > 0 else 1]; sl = p["slant"] * sg; tilt = RZ(sg * .16) @ RY(sl); fr = HL @ TR(c) @ tilt; ru, rl = RX(-mix(-.30, 1.15, u) - pit * .0 - (pit * .45 if u > .15 else 0)), RX(mix(-.22, 1.05, w)); e["up"].matrix_basis = fr @ ru; e["lo"].matrix_basis = fr @ rl
            for g, (x, z, k) in zip(e["hi"], ((-.30, .36, 1), (.26, -.26, 1))): v = (RZ(yaw * .75) @ RX(-pit * .75)) @ Vector((x * r, -r * math.sqrt(1 - x * x - z * z), z * r)); g.matrix_basis = HL @ TR(c + v * .990) @ Vector((0, -1, 0)).rotation_difference(v).to_matrix().to_4x4() @ Matrix.Diagonal((1, .22, 1, 1))  # flat like a sticker on the eyeball: the lids cover it, and it never sticks out in profile
            ra = p["br"][0 if sg > 0 else 1]; x = c.x; z = c.z + r * (1.28 + .34 * ra); q, n = s.hit(x, z); e["b"].matrix_basis = HL @ TR(q + n * r * .10) @ RY(sg * p["br"][2] * .75) @ RX(-.25)
        tw = p["nose"]; s.nz.matrix_basis = HL @ TR(s.nzp + Vector((0, 0, hr * .03 * tw))) @ Matrix.Diagonal((1 + .12 * tw, 1, 1 - .10 * tw, 1))
        for o, m in s.head:
            if m is not None: o.matrix_basis = HL @ m
        s.p = p
    def world(s, bone, v=(0, 0, 0)): return s.arm.matrix_world @ s.D[bone] @ (s.H[bone] + Vector(v))
def build(kind, coll=None): return Char(kind, coll)
