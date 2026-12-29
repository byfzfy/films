"""Shared 3D toon character rig (Blender, headless): thick ink outline, cel shading, IK arms and legs, expressive face.
Call setup() first, then Rig(...).  Pose dict: hip, lean, side, feet[2], hands[2], yaw, nod, brow, open, wide, toe.
Units: a standing character is about 2.1 tall and faces +x. First used in penalty/lanes.py (older copy inside that file)."""
import math, random
import bmesh, bpy
from mathutils import Matrix, Vector, Quaternion, Euler
import lib as L
TOONS = []
INKM = None
def lin(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c)
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ss(x): x = clamp(x); return x * x * (3 - 2 * x)
def mix(a, b, t): return a + (b - a) * t


def setup(out, frames, res, world, samples=16, pct=100):
    global INKM
    L.reset(); sc = L.setup_render(out, frames, res=res, samples=samples); sc.render.resolution_percentage = pct
    sc.view_settings.view_transform = "Standard"
    try: sc.view_settings.look = "None"
    except Exception: pass
    w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (*lin(world), 1)
    INKM, n, l = L._mat("ink")
    b = n["Principled BSDF"]; b.inputs["Base Color"].default_value = (.004, .003, .008, 1); b.inputs["Roughness"].default_value = 1
    if "Specular IOR Level" in b.inputs: b.inputs["Specular IOR Level"].default_value = 0
    INKM.use_backface_culling = True
    return sc
def toon(name, h, dark=.5):
    m, n, l = L._mat(name); out = n["Material Output"]; n.remove(n["Principled BSDF"])
    d = n.new("ShaderNodeBsdfDiffuse"); d.inputs[0].default_value = (1, 1, 1, 1)
    s = n.new("ShaderNodeShaderToRGB"); r = n.new("ShaderNodeValToRGB"); r.color_ramp.interpolation = "EASE"
    c = lin(h); e = r.color_ramp.elements
    e[0].position = .22; e[0].color = (c[0] * dark * .8, c[1] * dark * .75, c[2] * dark, 1)
    e[1].position = .34; e[1].color = (*c, 1)
    TOONS.append((m, e, c, dark))
    em = n.new("ShaderNodeEmission")
    l.new(d.outputs[0], s.inputs[0]); l.new(s.outputs[0], r.inputs[0]); l.new(r.outputs[0], em.inputs[0]); l.new(em.outputs[0], out.inputs[0])
    return m
def glow(name, h, k):
    m, n, l = L._mat(name); out = n["Material Output"]; n.remove(n["Principled BSDF"])
    e = n.new("ShaderNodeEmission"); e.inputs[0].default_value = (*lin(h), 1); e.inputs[1].default_value = k
    l.new(e.outputs[0], out.inputs[0]); return m

def obj(name, bm, mat, hull=.03, smooth=True):
    me = bpy.data.meshes.new(name); 
    for f in bm.faces: f.smooth = smooth
    bm.normal_update(); bm.to_mesh(me); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); me.materials.append(mat)
    o.rotation_mode = "QUATERNION"; h = None
    if hull:
        for v in bm.verts: v.co += v.normal * hull
        bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
        mh = bpy.data.meshes.new(name + "_h"); bm.to_mesh(mh); h = bpy.data.objects.new(name + "_h", mh); bpy.context.scene.collection.objects.link(h)
        mh.materials.append(INKM); h.visible_shadow = False; h.parent = o
    bm.free(); return o
def ball(name, r, mat, hull=.03, scale=(1, 1, 1), sub=3):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
    bmesh.ops.scale(bm, vec=scale, verts=bm.verts); return obj(name, bm, mat, hull)
def limb(name, r0, r1, mat, hull=.028):
    """unit-length tube along +z, stretched between two joints"""
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=False, segments=20, radius1=r0, radius2=r1, depth=1)
    bmesh.ops.translate(bm, vec=(0, 0, .5), verts=bm.verts); return obj(name, bm, mat, hull)
def cone(name, r, h, mat, hull=.022):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=10, radius1=r, radius2=0.01, depth=h)
    bmesh.ops.translate(bm, vec=(0, 0, h / 2), verts=bm.verts); return obj(name, bm, mat, hull)
def put(o, m): o.matrix_world = m
def between(o, a, b):
    d = b - a; q = Vector((0, 0, 1)).rotation_difference(d.normalized()) if d.length > 1e-5 else Quaternion()
    o.matrix_world = Matrix.LocRotScale(a, q, (1, 1, max(d.length, .001)))
def ik(a, t, l1, l2, bend):
    d = t - a; dist = clamp(d.length, .05, (l1 + l2) * .999); u = d.normalized(); c = a + u * dist
    x = (l1 * l1 - l2 * l2 + dist * dist) / (2 * dist); hgt = math.sqrt(max(0, l1 * l1 - x * x))
    v = bend - u * bend.dot(u); v = v.normalized() if v.length > 1e-4 else Vector((0, 0, 1))
    return a + u * x + v * hgt, c

class Rig:
    def __init__(s, nm, top, short, skin, hair, style, glove=None, boot="#f4f4f4", off=34):
        M = lambda k, h, d=.5: toon(nm + k, h, d)
        ms, mt, mb, mh, mo, mg = M("skin", skin), M("top", top), M("short", short), M("hair", hair, .6), M("boot", boot), M("glove", glove or skin)
        white, dark = glow(nm + "w", "#ffffff", .95), glow(nm + "k", "#1a1014", 1)
        s.off = off; t0 = len(TOONS); before = set(bpy.data.objects)
        s.torso = limb("torso", .17, .24, mt); s.chest = ball("chest", .24, mt, scale=(.92, 1.08, .8)); s.pelvis = ball("pelvis", .205, mb, scale=(.95, 1.05, .8))
        s.th = [limb("th", .125, .105, mb) for _ in "ab"]; s.sh = [limb("sh", .09, .075, mt) for _ in "ab"]; s.kn = [ball("kn", .1, ms) for _ in "ab"]
        s.ft = [ball("ft", .12, mo, scale=(1.55, .85, .72)) for _ in "ab"]
        s.ua = [limb("ua", .095, .08, mt) for _ in "ab"]; s.fa = [limb("fa", .07, .06, ms) for _ in "ab"]; s.el = [ball("el", .078, ms) for _ in "ab"]
        s.hd = [ball("hd", .15 if glove else .1, mg) for _ in "ab"]
        s.head = ball("head", .36, ms, scale=(.94, .96, 1.0), sub=4); s.bits = []
        def add(o, loc, rot=(0, 0, 0), sca=(1, 1, 1), tag=""):
            from mathutils import Euler
            s.bits.append((o, Matrix.LocRotScale(Vector(loc), Euler(rot).to_quaternion(), sca), tag))
        for sy in (-1, 1):
            add(ball("eye", .082, white, .014), (.285, sy * .135, .03), sca=(.6, 1, 1.25), tag="eye")
            add(ball("pup", .042, dark, 0), (.335, sy * .13, .025), sca=(.5, 1, 1.2), tag="pup")
            add(ball("brow", .03, mh, 0), (.33, sy * .14, .175), sca=(.7, 2.9, .75), tag="browL" if sy > 0 else "browR")
            add(ball("ear", .07, ms), (0, sy * .345, -.02), sca=(.8, .5, 1))
        add(ball("mouthO", .07, dark, 0), (.325, 0, -.16), sca=(.4, 1.3, 1), tag="open")
        add(ball("mouthF", .05, dark, 0), (.335, 0, -.16), sca=(.4, 1.9, .3), tag="flat")
        cap = ball("cap", .375, mh, .024, sub=4)
        add(cap, (-.115, 0, .1), sca=(.95, 1.0, .9))
        if style == "messy":
            for i in range(9):
                a = -2.6 + i * .65; add(cone("sp", .13, .3, mh), (-.08 + .18 * math.cos(a), .24 * math.sin(a), .3), (-.75 * math.sin(a), .75 * math.cos(a) - .1, 0))
            add(cone("sp", .15, .34, mh), (-.03, 0, .36))
        if style == "crown":
            g = toon(nm + "gold", "#ffd23c", .6); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=False, segments=24, radius1=.25, radius2=.28, depth=.14)
            add(obj("cr", bm, g, .02), (-.05, 0, .46))
            for i in range(6): a = i * math.pi / 3; add(cone("cp", .075, .17, g), (-.05 + .25 * math.cos(a), .25 * math.sin(a), .5))
        if style == "band":
            bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=False, segments=32, radius1=.375, radius2=.372, depth=.1)
            add(obj("band", bm, toon(nm + "band", "#f2f7ff", .75), .018), (-.02, 0, .19), (0, -.16, 0))
            s.tails = [limb("tail", .035, .05, toon(nm + "tl", "#f2f7ff", .75), .018) for _ in "ab"]
        else: s.tails = []
        if style == "capx": add(ball("vis", .2, mh, .02), (.27, 0, .2), sca=(1, 1.1, .16))
        if style == "bun":
            add(ball("bun", .17, mh), (-.2, 0, .46)); add(ball("fr", .2, mh, .02), (.1, .16, .3), sca=(1, 1.2, .5)); add(ball("fr", .2, mh, .02), (.1, -.16, .3), sca=(1, 1.2, .5))
            add(ball("lh", .15, mh), (-.12, .3, -.1), sca=(.8, .6, 1.7)); add(ball("lh", .15, mh), (-.12, -.3, -.1), sca=(.8, .6, 1.7))
        if style == "old":
            for sy in (-1, 1):
                add(ball("sd", .15, mh, .02), (-.05, sy * .32, .06), sca=(1.1, .6, 1)); add(ball("mus", .07, mh, .012), (.34, sy * .07, -.1), sca=(.6, 1.35, .6))
                bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=False, segments=20, radius1=.12, radius2=.12, depth=.03); add(obj("gl", bm, dark, .012), (.35, sy * .14, .03), (0, math.pi / 2, 0))
        if style == "neat":
            add(ball("fr", .16, mh, .02), (.16, .1, .28), sca=(1.1, 1.3, .6)); add(ball("fr", .13, mh, .02), (.2, -.12, .27), sca=(1, 1.2, .55))
        if style == "flat": add(slab("flt", (.5, .56, .16), mh, .024), (-.04, 0, .37))
        # a real smile: a short arc of dots reads as a curved line
        for i in range(13):
            a = -1.08 + i * .18; add(ball("smi", .023, dark, 0, sub=2), (.338 - .012 * abs(a), .105 * math.sin(a), -.115 - .062 * math.cos(a)), sca=(.5, 1.25, 1), tag="smile")
        s.toons = TOONS[t0:]; s.objs = [o for o in bpy.data.objects if o not in before]; s.vis = True; s.hw = [Vector(), Vector()]
    def show(s, on):
        if on != s.vis:
            for o in s.objs: o.hide_render = not on
            s.vis = on
    def tint(s, col, k):
        """blend every colour of this character toward col (freeze, rage, exhaustion)"""
        for m, e, c, dark in s.toons:
            q = [mix(x, y, k) for x, y in zip(c, col)]
            e[1].color = (*q, 1); e[0].color = (q[0] * dark * .8, q[1] * dark * .75, q[2] * dark, 1)
    def set(s, root, p, f):
        W = lambda v: root @ Vector(v); kk = root.to_scale().x; Sk = Matrix.Diagonal((kk, kk, kk, 1))
        def between(o, a, b):
            globals()["between"](o, a, b)
            if abs(kk - 1) > .01: o.matrix_world = o.matrix_world @ Matrix.Diagonal((kk, kk, 1, 1))
        def put(o, m, sc=True): o.matrix_world = m @ Sk if sc and abs(kk - 1) > .01 else m
        hip = Vector(p["hip"]); lean, side = p.get("lean", 0), p.get("side", 0)
        up = Vector((math.sin(lean), math.sin(side), math.cos(lean))).normalized(); neck = hip + up * .5
        between(s.torso, W(hip), W(neck)); R = root.to_quaternion()
        put(s.pelvis, Matrix.LocRotScale(W(hip), R, None)); put(s.chest, Matrix.LocRotScale(W(neck - up * .04), R, None))
        fwd = (root.to_3x3() @ Vector((1, 0, 0)))
        for i, sy in enumerate((1, -1)):
            a = hip + Vector((0, sy * .11, -.03)); k, e = ik(a, Vector(p["feet"][i]) + Vector((0, 0, .1)), .42, .4, Vector((1, sy * .12, .1)))
            between(s.th[i], W(a), W(k)); between(s.sh[i], W(k), W(e)); put(s.kn[i], Matrix.Translation(W(k)))
            tilt = p.get("toe", (0, 0))[i]
            fy = p.get("fy", (0, 0))[i]; put(s.ft[i], root @ Matrix.LocRotScale(e + Quaternion((0, 0, 1), fy) @ Vector((.07, 0, -.03)), Quaternion((0, 0, 1), fy) @ Quaternion((0, 1, 0), tilt), None), False)
            a = neck + (Quaternion((0, 0, 1), p["tw"]) @ Vector((0, sy * .27, -.05)) if p.get("tw") else Vector((0, sy * .27, -.05))); eb = p["el"][i] if p.get("el") else (-.7, .7, -.3); k, e = ik(a, Vector(p["hands"][i]), .3 * p.get("al", (1, 1))[i], .29 * p.get("al", (1, 1))[i], Vector((eb[0], sy * eb[1], eb[2])))
            between(s.ua[i], W(a), W(k)); between(s.fa[i], W(k), W(e)); put(s.el[i], Matrix.Translation(W(k))); put(s.hd[i], Matrix.Translation(W(e))); s.hw[i] = W(e)
        q = Quaternion((0, 0, 1), p.get("yaw", 0)) @ Quaternion((0, 1, 0), p.get("nod", 0))
        H = root @ Matrix.LocRotScale(neck + up * .36, q, None); put(s.head, H, False)
        bl = 1 if (f + s.off) % 71 > 3 else .12
        br, op = p.get("brow", 0), p.get("open", 0)
        for o, m, tag in s.bits:
            x = m
            if tag in ("eye", "pup"): x = m @ Matrix.Diagonal((1, 1, bl * p.get("wide", 1), 1))
            if tag == "pup": x = Matrix.Translation((0, .035 * p.get("lx", 0), .03 * p.get("lz", 0))) @ x
            if tag.startswith("brow"): x = m @ Matrix.Translation((0, 0, .05 * max(0, br))) @ Matrix.Rotation((1 if tag == "browL" else -1) * -br * .45, 4, "X")
            if tag == "open": x = m @ Matrix.Diagonal((1, 1, max(op, .001), 1)); o.hide_render = op < .1
            if tag == "flat": o.hide_render = op >= .1 or p.get("smile", 0) > .5
            if tag == "smile": o.hide_render = op >= .1 or p.get("smile", 0) <= .5
            put(o, H @ x, False)
        for i, o in enumerate(s.tails):
            a = H @ Vector((-.36, 0, .14)); sway = math.sin(f * .35 + i) * .09
            between(o, a, a + (H.to_3x3() @ Vector((-.34, .1 * (i * 2 - 1) + sway, -.12 - .06 * i + sway))))


def box(name, a, b, mat, hull=0):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); o = obj(name, bm, mat, hull, False)
    a, b = Vector(a), Vector(b); o.matrix_world = Matrix.LocRotScale((a + b) / 2, None, b - a); return o
def slab(name, size, mat, hull=.03):
    """box with real dimensions centred on its origin, so the outline stays even when it moves"""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    o = obj(name, bm, mat, 0, False)
    if not hull: return o
    me = bpy.data.meshes.new(name + "_h"); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=[s + 2 * hull for s in size], verts=bm.verts); bmesh.ops.reverse_faces(bm, faces=bm.faces[:]); bm.to_mesh(me); bm.free()
    h = bpy.data.objects.new(name + "_h", me); bpy.context.scene.collection.objects.link(h); me.materials.append(INKM); h.visible_shadow = False; h.parent = o; return o
def light(kind, loc, e, size=1, col="#ffffff", tgt=(0, 0, .8)):
    d = bpy.data.lights.new("l", kind); d.energy = e; d.color = lin(col)
    if kind == "AREA": d.size = size
    o = bpy.data.objects.new("l", d); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return o
def ghost(name, h, alpha, k=1):
    """see-through glow material (ice, light beams, smoke)"""
    m, n, l = L._mat(name); out = n["Material Output"]; n.remove(n["Principled BSDF"]); t = n.new("ShaderNodeBsdfTransparent"); e = n.new("ShaderNodeEmission"); x = n.new("ShaderNodeMixShader")
    e.inputs[0].default_value = (*lin(h), 1); e.inputs[1].default_value = k; x.inputs[0].default_value = alpha
    l.new(t.outputs[0], x.inputs[1]); l.new(e.outputs[0], x.inputs[2]); l.new(x.outputs[0], out.inputs[0])
    try: m.surface_render_method = "BLENDED"
    except Exception: pass
    return m, x
