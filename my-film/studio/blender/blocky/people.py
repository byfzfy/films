"""Block people for the Roblox Style films: our own design (chunky heads with a small block nose, bent elbows and knees, hands with a thumb and fingers, hair made of thick locks).
No rig, face, clothing or logo of Roblox is used. Everything here is built by this file.

  Block(name, look, seed)     same use as toon25.Toon: prep(frames), set(tick, camera, target), .objs, .headP, .hw, .root
  look = dict(skin="#e9b48a", hair="swoop", hairc="#5a3420", eyes="#3b7dd8", top="#3f8fd0", trim="#ffffff", pants="#39405e", shoe="#f2f2f2", sole="#d8483c", wear=["hoodie", "stripe"], hat=None, build="kid|teen|adult|small|big")
The pose is the one of motion.py: hip, lean, side, tw, feet, hands, el, yaw, nod, tilt, toe, fy, and for the face brow, wide, smile, open, lx, lz, plus here mw (mouth width), round (0..1), lid (0..1 heavy lids), teeth, blush, tear, sweat.
Axes of every person: x forward, y to their left, z up, metres for size 1."""
import math, random
import bpy
from mathutils import Matrix, Quaternion, Vector
from toonrig import clamp, ik, lin, mix, ss
import toon25
PI = math.pi; TR = Matrix.Translation; RX, RY, RZ = (lambda a: Matrix.Rotation(a, 4, "X")), (lambda a: Matrix.Rotation(a, 4, "Y")), (lambda a: Matrix.Rotation(a, 4, "Z"))
HX, HY, HZ, HR = .245, .285, .270, .105      # half size of the head and how round its edges are

# ------------------------------------------------------------------ materials: one per kind of surface, the colour sits in the mesh
_M = {}
def stuff(kind):
    """skin, cloth, hair, plastic, metal, face, glow"""
    if kind in _M: return _M[kind]
    m = bpy.data.materials.new("bk_" + kind); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; b = n["Principled BSDF"]; a = n.new("ShaderNodeAttribute"); a.attribute_name = "Col"; src = a.outputs["Color"]
    R, S = dict(skin=(.60, .22), cloth=(.86, .18), hair=(.44, .45), plastic=(.30, .5), metal=(.22, .8), face=(1., 0), glow=(.5, 0))[kind]; b.inputs["Roughness"].default_value = R; b.inputs["Specular IOR Level"].default_value = S
    if kind in ("cloth", "hair"):  # a little life in big plain surfaces
        t = n.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = 5 if kind == "cloth" else 9; o = n.new("ShaderNodeTexCoord"); mp = n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1, 1, 1) if kind == "cloth" else (3, 3, .5); l.new(o.outputs["Object"], mp.inputs[0]); l.new(mp.outputs[0], t.inputs["Vector"]); r = n.new("ShaderNodeMapRange"); r.inputs[3].default_value = .86; r.inputs[4].default_value = 1.12; l.new(t.outputs[0], r.inputs[0]); v = n.new("ShaderNodeVectorMath"); v.operation = "SCALE"; l.new(src, v.inputs[0]); l.new(r.outputs[0], v.inputs["Scale"]); src = v.outputs[0]
        w = n.new("ShaderNodeTexNoise"); w.inputs["Scale"].default_value = 140 if kind == "cloth" else 40; l.new(mp.outputs[0], w.inputs["Vector"]); q = n.new("ShaderNodeBump"); q.inputs["Strength"].default_value = .10 if kind == "cloth" else .16; q.inputs["Distance"].default_value = .004; l.new(w.outputs[0], q.inputs["Height"]); l.new(q.outputs[0], b.inputs["Normal"])
    if kind == "metal": b.inputs["Metallic"].default_value = 1.
    if kind == "skin": b.inputs["Subsurface Weight"].default_value = .12; b.inputs["Subsurface Radius"].default_value = (.06, .025, .015)
    if kind == "cloth": b.inputs["Sheen Weight"].default_value = .25
    l.new(src, b.inputs["Base Color"])
    if kind in ("face", "glow"): l.new(src, b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = 2.2; kind == "face" and l.new(a.outputs["Alpha"], b.inputs["Emission Strength"])
    _M[kind] = m; return m

# ------------------------------------------------------------------ building blocks
def rbox(h, r, n=3):
    """rounded box with exact normals: half sizes h, edge radius r -> points, normals, faces"""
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
                    if p not in key: key[p] = len(P); P.append(Vector(p)); N.append(d)
                    row.append(key[p])
                G.append(row)
            for i in range(len(U) - 1):
                for j in range(len(V) - 1):
                    f = [G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1]]; f = f if sg > 0 else f[::-1]; g = [q for k, q in enumerate(f) if q != f[k - 1]]
                    if len(set(g)) > 2: F.append(tuple(g))
    return P, N, F
class Mesh:
    """collects parts of one stiff piece of a body or a thing: one object, a few materials, colours in the points"""
    def __init__(s): s.P, s.N, s.F, s.C, s.MI, s.M = [], [], [], [], [], []
    def add(s, geo, col, kind="cloth", m=None, warp=None):
        P, N, F = geo; m = m or Matrix(); R = m.to_3x3().inverted_safe().transposed(); i0 = len(s.P); c = lin(col) if isinstance(col, str) else col; k = s.M.index(kind) if kind in s.M else (s.M.append(kind) or len(s.M) - 1); flip = m.determinant() < 0
        for p, q in zip(P, N): p = Vector(warp(*p)) if warp else p; s.P.append(m @ p); s.N.append((R @ q).normalized()); s.C.append(c)
        for f in F: s.F.append(tuple(i0 + q for q in (f[::-1] if flip else f))); s.MI.append(k)
        return s
    def box(s, size, at=(0, 0, 0), col="#ffffff", kind="cloth", r=.02, rot=None, warp=None, n=3): return s.add(rbox([x / 2 for x in size], r, n), col, kind, TR(at) @ (rot or Matrix()), warp)
    def ball(s, r, at, col, kind="plastic", sca=(1, 1, 1), nu=18, nv=11):
        P, N, F = [], [], []
        for i in range(nv + 1):
            for j in range(nu): a, b = PI * i / nv, 2 * PI * j / nu; d = Vector((math.sin(a) * math.cos(b), math.sin(a) * math.sin(b), math.cos(a))); P.append(Vector([d[k] * r * sca[k] for k in range(3)])); N.append(Vector([d[k] / sca[k] for k in range(3)]).normalized())
        F = [(i * nu + j, (i + 1) * nu + j, (i + 1) * nu + (j + 1) % nu, i * nu + (j + 1) % nu) for i in range(nv) for j in range(nu)]; return s.add((P, N, F), col, kind, TR(at))
    def rod(s, a, b, r, col, kind="plastic", r2=None, nu=14):
        a, b = Vector(a), Vector(b); L = (b - a).length; q = (b - a).to_track_quat("Z", "Y").to_matrix().to_4x4(); r2 = r if r2 is None else r2; P, N, F = [], [], []; D = [Vector((math.cos(2 * PI * j / nu), math.sin(2 * PI * j / nu), 0)) for j in range(nu)]
        for z, R in ((0, r), (L, r2)):
            for d in D: P.append(d * R + Vector((0, 0, z))); N.append((d + Vector((0, 0, (r - r2) / max(L, 1e-4)))).normalized())
        for z, R, up in ((0, r, -1), (L, r2, 1)):
            for d in D: P.append(d * R + Vector((0, 0, z))); N.append(Vector((0, 0, up)))
        F = [(j, (j + 1) % nu, nu + (j + 1) % nu, nu + j) for j in range(nu)] + [tuple(2 * nu + j for j in range(nu))[::-1], tuple(3 * nu + j for j in range(nu))]; return s.add((P, N, F), col, kind, TR(a) @ q)
    def make(s, name, sc=None):
        me = bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in s.P], [], s.F); at = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", [q for c in s.C for q in (*c[:3], 1)]); [me.materials.append(stuff(k)) for k in s.M]; me.polygons.foreach_set("material_index", s.MI); me.polygons.foreach_set("use_smooth", [True] * len(s.F)); me.normals_split_custom_set_from_vertices([tuple(q) for q in s.N]); me.update(); o = bpy.data.objects.new(name, me); (sc or bpy.context.scene).collection.objects.link(o); return o
shade = lambda h, k: "#%02x%02x%02x" % tuple(max(0, min(255, round(int(h[i:i + 2], 16) * k))) for i in (1, 3, 5))
def surf(y, z):
    """x of the front of the head at (y, z)"""
    a, b = max(0, abs(y) - (HY - HR)), max(0, abs(z) - (HZ - HR)); return HX - HR + math.sqrt(max(0, HR * HR - a * a - b * b))

# ------------------------------------------------------------------ hair and hats.  g = Mesh of the head, c = colour
def lock(g, c, at, size, rot=(0, 0, 0), r=.035, tip=.55, down=True):
    """a thick lock that gets narrower toward its end"""
    lx, ly, lz = size
    def w(x, y, z): k = mix(1, tip, clamp((.5 - z / lz) if down else (.5 + z / lz)) ** 1.4); return x * k, y * k, z
    g.box(size, at, c, "hair", min(r, min(size) * .48), RZ(rot[2]) @ RY(rot[1]) @ RX(rot[0]), w)
def cap(g, c, low=-.16, side=-.02, top=.075):
    """the hair that covers the top, the back and the sides"""
    g.box((.53, .62, .20), (-.012, 0, HZ - .10 + top), c, "hair", .075); hb = HZ + top - low; g.box((.16, .61, hb), (-HX + .015, 0, low + hb / 2), c, "hair", .06); hs = HZ + .02 - side; [g.box((.27, .075, hs), (-.10, sy * (HY + .002), side + hs / 2), c, "hair", .03) for sy in (1, -1)]
def hair(g, st, c):
    d, l = shade(c, .82), shade(c, 1.16)
    if st in (None, "bald"): return
    if st == "buzz": g.box((.505, .585, .13), (-.008, 0, HZ - .045), c, "hair", .06); g.box((.10, .575, .34), (-HX + .035, 0, .12), c, "hair", .045); return
    if st == "crop": cap(g, c, -.08, .04); [lock(g, (c, l)[i % 2], (.235, -.21 + i * .105, .245 + .012 * (i % 2)), (.085, .125, .13), (.10 * (i - 2), -.25, 0)) for i in range(5)]
    elif st == "swoop":  # a big sideways wave
        cap(g, c, -.13, -.02); lock(g, c, (.215, -.135, .262), (.13, .34, .16), (.32, -.30, 0), .05, .8); lock(g, l, (.225, .11, .285), (.13, .30, .15), (.10, -.20, 0), .05, .75); lock(g, d, (.23, .245, .19), (.09, .12, .22), (-.12, -.10, 0)); lock(g, l, (.02, .10, .375), (.34, .28, .12), (.18, .10, 0), .05, .8, False)
    elif st == "spikes":
        cap(g, c, -.10, .02, .05); R = random.Random(5)
        for x, y in [(x, y) for x in (.20, .06, -.09, -.23) for y in (-.21, -.07, .07, .21)]: lock(g, (c, l, d)[R.randrange(3)], (x, y, .36 + R.uniform(0, .03)), (.15, .15, .19), (-y * 1.5 + R.uniform(-.2, .2), .15 + x * 1.4 + R.uniform(-.2, .2), R.uniform(0, 1)), .03, .15, False)
        [lock(g, (c, l)[i % 2], (.245, -.20 + i * .10, .225), (.07, .12, .15), (.15 * (i - 2), -.2, 0), .03, .3) for i in range(5)]
    elif st == "messy":
        cap(g, c, -.15, -.05); R = random.Random(11)
        for i in range(22): a, e = R.uniform(-PI, PI), R.uniform(.35, 1.3); x, y, z = math.cos(a) * math.cos(e) * .27, math.sin(a) * math.cos(e) * .30, .13 + .24 * math.sin(e); lock(g, (c, l, d)[i % 3], (x, y, z), (.16, .17, .15), (-y * 2.2 + R.uniform(-.4, .4), x * 2.0 + R.uniform(-.3, .3), a), .045, .5, False)
        [lock(g, (l, c)[i % 2], (.25, -.21 + i * .105, .205 + .02 * (i % 2)), (.08, .13, .19), (.22 * (i - 2), -.15, 0), .03, .35) for i in range(5)]
    elif st == "curls":
        R = random.Random(3)
        for i in range(46): a, e = i * 2.399, math.asin(1 - (i + .5) / 46 * 1.25); x, y, z = math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e); (x > .62 and z < .42) or g.ball(.092 + .02 * R.random(), (x * .27 - .02, y * .30, .10 + z * .30), (c, l, d)[i % 3], "hair", nu=12, nv=7)
    elif st == "bob":
        cap(g, c, -.24, -.24); [g.box((.36, .085, .50), (-.05, sy * (HY + .012), .03), c, "hair", .038) for sy in (1, -1)]; [lock(g, (c, l)[i % 2], (.248, -.215 + i * .108, .215), (.07, .13, .17), (0, -.12, 0), .03, .8) for i in range(5)]
    elif st == "long":
        cap(g, c, -.52, -.30); [lock(g, l, (.13, sy * (HY + .002), -.02), (.13, .09, .56), (sy * .04, 0, 0), .035, .5) for sy in (1, -1)]; [lock(g, (c, l, c)[i], (.235, (-.17, .02, .19)[i], .235), (.09, .22, .15), ((.34, .16, -.30)[i], -.2, 0), .04, .6) for i in range(3)]; [lock(g, (d, c)[i % 2], (-.27, -.20 + i * .10, -.38), (.10, .12, .36), (0, .06, 0), .035, .45) for i in range(5)]
    elif st in ("ponytail", "braids", "buns"):
        cap(g, c, -.05, .02); [lock(g, (c, l)[i % 2], (.24, -.20 + i * .135, .235), (.08, .16, .13), ((-.30, -.12, .12, .30)[i], -.22, 0), .035, .55) for i in range(4)]
        if st == "ponytail": g.box((.09, .13, .13), (-.32, 0, .20), "#e2483c", "plastic", .035); lock(g, c, (-.42, 0, .03), (.17, .20, .46), (0, .32, 0), .06, .45); lock(g, l, (-.45, .02, .05), (.10, .12, .34), (0, .38, 0), .04, .4)
        if st == "braids":
            for sy in (1, -1): [g.box((.115 - .008 * i, .12 - .008 * i, .115), (-.10, sy * (.335 + .012 * i), .05 - .105 * i), (c, l)[i % 2], "hair", .045, RX(.25 * (-1) ** i)) for i in range(5)]; g.box((.08, .09, .05), (-.10, sy * .392, -.47), "#ffcf3f", "plastic", .02)
        if st == "buns": [g.ball(.125, (-.05, sy * .22, .40), c, "hair") for sy in (1, -1)]; [g.box((.17, .17, .05), (-.05, sy * .20, .335), "#ff6fa8", "plastic", .02, RX(-sy * .35)) for sy in (1, -1)]
    elif st == "flat": cap(g, c, -.08, .02, .05); g.box((.50, .58, .19), (-.005, 0, .395), c, "hair", .05)
    elif st == "side": cap(g, c, -.12, -.02); lock(g, l, (.215, .075, .268), (.13, .44, .13), (-.22, -.25, 0), .05, .85); lock(g, c, (.225, -.235, .215), (.09, .13, .18), (.12, -.1, 0)); g.box((.44, .30, .08), (-.02, .11, .365), l, "hair", .035, RX(-.10))
    elif st == "grey": g.box((.12, .60, .30), (-HX + .015, 0, .03), c, "hair", .05); [g.box((.22, .075, .24), (-.10, sy * HY, .04), c, "hair", .03) for sy in (1, -1)]
    elif st == "mohawk": g.box((.505, .585, .10), (-.008, 0, HZ - .05), d, "hair", .05); [lock(g, (c, l)[i % 2], (.19 - i * .105, 0, .375 - .01 * i * i), (.14, .11, .24), (0, .25 - i * .22, 0), .03, .35, False) for i in range(5)]
def hat(g, k, c, t="#ffffff"):
    d = shade(c, .78)
    if k == "cap": g.box((.555, .635, .17), (-.012, 0, .305), c, "cloth", .075); g.box((.24, .46, .035), (.325, 0, .245), d, "cloth", .016, RY(.12)); g.ball(.028, (-.01, 0, .395), t, "cloth")
    if k == "beanie": g.box((.575, .655, .24), (-.012, 0, .315), c, "cloth", .11); g.box((.595, .675, .105), (-.012, 0, .20), d, "cloth", .04); g.ball(.075, (-.01, 0, .47), t, "cloth")
    if k == "band": g.box((.545, .625, .075), (-.012, 0, .165), c, "cloth", .03)
    if k == "crown": g.box((.44, .50, .10), (-.01, 0, .345), c, "metal", .02); [g.box((.075, .075, .14), (.18 * math.cos(a) - .01, .215 * math.sin(a), .42), c, "metal", .012, RZ(a) @ RX(PI / 4)) for a in [i * PI / 3 for i in range(6)]]
    if k == "helmet": g.box((.60, .68, .34), (-.03, 0, .26), c, "plastic", .13); g.box((.10, .69, .06), (.255, 0, .13), d, "plastic", .025)
    if k == "chef": g.box((.50, .57, .12), (-.01, 0, .32), t, "cloth", .04); g.ball(.30, (-.01, 0, .48), t, "cloth", (1, 1.1, .55))
    if k == "glasses": [(g.box((.022, .17, .022), (HX + .035, sy * .118, z), c, "plastic", .009), g.box((.022, .022, .17), (HX + .035, sy * .118 + e, .005), c, "plastic", .009)) for sy in (1, -1) for z, e in ((.088, .083), (-.078, -.083))]; g.box((.02, .07, .02), (HX + .035, 0, .03), c, "plastic", .008); [g.box((.26, .02, .025), (.15, sy * (HY + .015), .03), c, "plastic", .008) for sy in (1, -1)]
    if k == "headset": g.box((.06, .67, .05), (-.02, 0, .35), c, "plastic", .02); [g.box((.17, .075, .19), (-.02, sy * .325, .0), c, "plastic", .035) for sy in (1, -1)]; [g.box((.06, .05, .30), (-.02, sy * .335, .20), c, "plastic", .02) for sy in (1, -1)]

# ------------------------------------------------------------------ the person
BUILD = dict(adult=dict(), teen=dict(head=1.06), kid=dict(head=1.22, wide=.95), small=dict(head=1.42, wide=1.0), big=dict(head=.94, wide=1.28, limb=1.25), slim=dict(wide=.86, limb=.88), old=dict(head=1.04, wide=1.05, lean=.10))
DEFAULT = dict(skin="#e9b48a", hair="swoop", hairc="#5a3420", eyes="#3b7dd8", top="#3f8fd0", trim="#f4f1ea", pants="#39405e", shoe="#f2f0ea", sole="#d8483c", wear=(), hat=None, build="kid")
class Block(toon25.Toon):
    dark = None
    def __init__(s, nm, look, off=0):
        K = s.K = {**DEFAULT, **look}; B = BUILD[K["build"]]; s.nm = nm; s.off = off or sum(map(ord, nm)); s.R = random.Random(s.off); s.objs = []; s.hw = [Vector(), Vector()]; s.HM = [Matrix(), Matrix()]; s.headP = Vector(); s.hands = [None, None]; s.cc = Vector((0, -1, 0)); s.F = []; s.blink = []; s.rim = s.rimk = None; s.hs, s.wd, s.lb = B.get("head", 1.), B.get("wide", 1.), B.get("limb", 1.); s.lean = B.get("lean", 0); s.wink = 0
        W, A, sk, top, tr, pa = s.wd, .150 * s.lb, K["skin"], K["top"], K["trim"], K["pants"]; wear = set(K["wear"]); s.A, s.LG = A, .185 * min(s.lb, 1.12); long = "short sleeves" not in wear; short = "shorts" in wear or "skirt" in wear; s.shy = .235 * W + A * .52; s.lgy = max(.098, .098 * W); P = s.part = {}
        # chest: from the hips to the neck, a little wider at the shoulders
        g = Mesh(); taper = lambda x, y, z: (x * mix(.94, 1.03, z / .5 + .5), y * mix(.90, 1.04, z / .5 + .5), z); g.box((.285, .47 * W, .50), (0, 0, .25), top, "cloth", .055, None, taper); g.box((.15, .17, .09), (0, 0, .515), sk, "skin", .03); s.dress(g, wear, W); P["chest"] = g
        g = Mesh(); g.box((.275, .435 * W, .17), (0, 0, -.035), pa, "cloth", .05); "belt" in wear and g.box((.292, .452 * W, .055), (0, 0, .045), "#5a3a26", "cloth", .018) and g.box((.02, .075, .065), (.147, 0, .045), "#e8c050", "metal", .01); "skirt" in wear and g.box((.40, .56 * W, .30), (0, 0, -.13), K.get("skirt", tr), "cloth", .06, None, lambda x, y, z: (x * mix(1.18, .78, z / .3 + .5), y * mix(1.14, .84, z / .3 + .5), z)); P["hips"] = g
        for i, sd in enumerate("LR"):
            sy = 1 - 2 * i; g = Mesh(); g.box((A * 1.12, A * 1.10, .36), (0, 0, -.135), top, "cloth", .048); long or g.box((A * .9, A * .9, .2), (0, 0, -.24), sk, "skin", .035); "stripe sleeves" in wear and g.box((A * 1.15, A * 1.13, .05), (0, 0, -.20), tr, "cloth", .02); P["arm1" + sd] = g
            g = Mesh(); g.box((A * .98, A * .98, .32), (0, 0, -.135), top if long else sk, "cloth" if long else "skin", .042); long and g.box((A * 1.08, A * 1.08, .06), (0, 0, -.27), tr if "cuffs" in wear or "hoodie" in wear else shade(top, .86), "cloth", .022); "watch" in wear and i == 0 and g.box((A * 1.06, A * 1.06, .05), (0, 0, -.265), "#22242c", "plastic", .015) and g.box((.07, .03, .07), (0, sy * A * .52, -.265), "#7fe3ff", "glow", .01); P["arm2" + sd] = g
            hc, hk = (K["glove"], "cloth") if K.get("glove") else (sk, "skin"); g = Mesh(); g.box((.118, .078, .115), (0, 0, -.045), hc, hk, .032); P["palm" + sd] = g; g = Mesh(); g.box((.080, .070, .092), (0, 0, -.036), hc, hk, .029); P["fing" + sd] = g; g = Mesh(); g.box((.040, .066, .096), (0, 0, -.038), hc, hk, .0195); P["index" + sd] = g; g = Mesh(); g.box((.044, .052, .088), (0, 0, -.032), hc, hk, .021); P["thumb" + sd] = g
            q = s.LG; g = Mesh(); g.box((q * 1.08, q * 1.02, .47), (0, 0, -.185), pa, "cloth", .05); short and g.add(rbox((q * .46, q * .44, .2), .04), sk, "skin", TR((0, 0, -.30))); P["leg1" + sd] = g
            g = Mesh(); g.box((q * .98, q * .95, .43), (0, 0, -.175), sk if short else pa, "skin" if short else "cloth", .045); short and g.box((q * 1.03, q * 1.0, .13), (0, 0, -.33), "#f4f1ea", "cloth", .03); short or g.box((q * 1.06, q * 1.03, .06), (0, 0, -.335), shade(pa, .82), "cloth", .022); P["leg2" + sd] = g
            g = Mesh(); sh = K["shoe"]; g.box((.31, .175, .125), (.045, 0, .010), sh, "plastic", .055, None, lambda x, y, z: (x, y, z - max(0, x) * max(0, z) * 2.2)); g.box((.312, .180, .050), (.045, 0, -.050), K["sole"], "plastic", .020); [g.box((.022, .10, .012), (.085 + .042 * j, 0, .062 - .018 * j), "#ffffff" if sum(lin(sh)) < 1.2 else shade(sh, .6), "cloth", .006, RY(.25)) for j in range(3)]; P["shoe" + sd] = g
        g = Mesh(); g.add(rbox((HX, HY, HZ), HR, 5), sk, "skin"); [g.box((.085, .055, .125), (-.01, sy * (HY + .012), -.02), sk, "skin", .026) for sy in (1, -1)]; g.box((.060, .066, .062), (HX + .012, 0, -.052), shade(sk, .97), "skin", .027)
        hide_hair = K["hat"] in ("beanie", "helmet", "chef", "cap"); hair(g, "buzz" if hide_hair and K["hair"] not in ("long", "bob", "braids", "ponytail", "bald") else K["hair"], K["hairc"]); "beard" in wear and (g.box((.12, .52, .17), (HX - .035, 0, -.215), K["hairc"], "hair", .05), [g.box((.30, .06, .20), (.05, sy * HY, -.15), K["hairc"], "hair", .028) for sy in (1, -1)]); K["hat"] and hat(g, K["hat"], K.get("hatc", "#e2483c"), K.get("hatt", "#ffffff"))
        for w in ("glasses", "headset"): w in wear and hat(g, w, K.get(w, "#23242e"))
        "earrings" in wear and [g.ball(.022, (-.01, sy * (HY + .045), -.095), "#ffd24a", "metal", nu=10, nv=6) for sy in (1, -1)]; P["head"] = g; s.ob = {}
        for k, g in P.items(): o = g.make(f"bk_{nm}_{k}"); s.ob[k] = o; s.objs.append(o)
        me = bpy.data.meshes.new(f"bk_{nm}_face"); me.materials.append(stuff("face")); s.face_ = bpy.data.objects.new(me.name, me); bpy.context.scene.collection.objects.link(s.face_); s.face_.visible_shadow = False; s.objs.append(s.face_); s.o = s.face_
    def dress(s, g, wear, W):
        """clothes and things that sit on the chest. z runs from 0 (hips) to .5 (neck)"""
        K = s.K; top, tr = K["top"], K["trim"]; f = .147
        if "hoodie" in wear: g.box((.20, .40 * W, .13), (-.10, 0, .47), shade(top, .9), "cloth", .055); g.box((.13, .34 * W, .07), (.085, 0, .475), shade(top, .9), "cloth", .03); g.box((.03, .30 * W, .12), (f - .004, 0, .11), shade(top, .88), "cloth", .014); [g.box((.014, .014, .13), (f + .012, sy * .055, .38), tr, "cloth", .006) for sy in (1, -1)]
        if "stripe" in wear: g.box((.296, .482 * W, .085), (0, 0, .29), tr, "cloth", .02)
        if "stripes" in wear: [g.box((.296, .478 * W, .045), (0, 0, z), tr, "cloth", .016) for z in (.13, .24, .35)]
        if "jacket" in wear: [g.box((.05, .165 * W, .49), (f - .012, sy * .15 * W, .245), K.get("jacket", "#7a3b2e"), "cloth", .022) for sy in (1, -1)]; g.box((.24, .495 * W, .47), (-.035, 0, .245), K.get("jacket", "#7a3b2e"), "cloth", .05); [g.box((.05, .10, .13), (f + .004, sy * .115 * W, .435), shade(K.get("jacket", "#7a3b2e"), 1.2), "cloth", .02, RX(sy * .5)) for sy in (1, -1)]
        if "suit" in wear: [g.box((.05, .17 * W, .50), (f - .012, sy * .152 * W, .25), top, "cloth", .02) for sy in (1, -1)]; g.box((.02, .16, .30), (f - .003, 0, .33), "#ffffff", "cloth", .008); g.box((.022, .055, .25), (f + .008, 0, .32), K.get("tie", "#c8323c"), "cloth", .01); [g.box((.03, .075, .22), (f + .016, sy * .10, .37), shade(top, 1.25), "cloth", .012, RX(sy * .30)) for sy in (1, -1)]
        if "emblem" in wear: g.box((.024, .15, .15), (f + .002, 0, .30), tr, "plastic", .02, RX(PI / 4))
        if "number" in wear: [g.box((.022, .035, .17), (f + .002, sy * .05, .28), tr, "cloth", .008) for sy in (1, -1)]
        if "apron" in wear: g.box((.022, .32 * W, .46), (f + .004, 0, .17), K.get("apron", "#fff3dc"), "cloth", .01); g.box((.024, .17, .09), (f + .014, 0, .13), shade(K.get("apron", "#fff3dc"), .86), "cloth", .01)
        if "coat" in wear: g.box((.31, .50 * W, .74), (-.004, 0, .115), K.get("coat", "#f4f6fa"), "cloth", .045, None, lambda x, y, z: (x * mix(1.12, 1., z / .74 + .5), y * mix(1.08, 1., z / .74 + .5), z)); g.box((.02, .012, .70), (.158, 0, .12), shade(K.get("coat", "#f4f6fa"), .7), "cloth", .005); [g.box((.02, .10, .10), (.164, sy * .13, .03), shade(K.get("coat", "#f4f6fa"), .9), "cloth", .01) for sy in (1, -1)]
        if "vest" in wear: [g.box((.05, .16 * W, .44), (f - .008, sy * .145 * W, .25), tr, "cloth", .02) for sy in (1, -1)]; g.box((.22, .485 * W, .44), (-.045, 0, .25), tr, "cloth", .04)
        if "scarf" in wear: c = K.get("scarf", "#e2483c"); g.box((.32, .38, .12), (0, 0, .505), c, "cloth", .05); g.box((.05, .11, .26), (f + .02, .09, .36), shade(c, .9), "cloth", .02, RX(.10))
        if "backpack" in wear: c = K.get("backpack", "#e07b39"); g.box((.20, .36, .42), (-.245, 0, .25), c, "cloth", .06); g.box((.09, .27, .19), (-.355, 0, .16), shade(c, .82), "cloth", .035); [g.box((.315, .055, .05), (-.0, sy * .15 * W, .475), shade(c, .72), "cloth", .018) for sy in (1, -1)]; [g.box((.024, .055, .34), (f + .004, sy * .15 * W, .31), shade(c, .72), "cloth", .01) for sy in (1, -1)]
        if "cape" in wear: g.box((.035, .50 * W, .92), (-.185, 0, .03), K.get("cape", "#7a2fc0"), "cloth", .015, RY(.10), lambda x, y, z: (x, y * mix(1.25, .92, z / .92 + .5), z))
        if "badge" in wear: g.box((.02, .07, .08), (f + .006, .13, .37), "#ffd24a", "metal", .012)
    def light(s, *a, **k): pass   # real 3D: the lights of the set do it
    def at(s, i):
        r, p, m = super().at(i); return r, p, m
    # -------------------------------------------------------------- one picture
    def set(s, i, cam, tgt):
        root, p, m = s.at(i); root = Matrix.Translation((0, 0, -.028 * root.to_scale().z)) @ root; s.i = i; s.root, s.p, s.m = root, p, m; k = root.to_scale().x; sq = m["sq"] * .8; O = s.ob; v = Vector(cam) - root.translation; s.cc = Vector((v.x, v.y, 0)).normalized(); s.k = k
        S = root @ Matrix.Diagonal((1 - sq * .5, 1 - sq * .5, 1 + sq, 1)); lean, side = p.get("lean", 0) + s.lean, p.get("side", 0); up = Vector((math.sin(lean), math.sin(side), math.cos(lean))).normalized(); hip = Vector(p["hip"]); tw = p.get("tw", 0); br = math.sin(i / 30 * 2.5 + s.off)
        fw = Vector((math.cos(lean), 0, -math.sin(lean))); fw = (fw - up * fw.dot(up)).normalized(); base = Matrix((fw, up.cross(fw), up)).transposed().to_4x4(); H = TR(hip) @ base; C = H @ RZ(tw); neck = H @ Vector((0, 0, .5))
        O["hips"].matrix_world = S @ TR(hip) @ (Quaternion().slerp(base.to_quaternion(), .55)).to_matrix().to_4x4() @ RZ(-tw * .5); O["chest"].matrix_world = S @ C @ TR((0, 0, .0)) @ Matrix.Diagonal((1 + .014 * br, 1 + .008 * br, 1 + .006 * br, 1))
        # head: leans half as much as the body, turns on its own, hair and hat follow a little late
        nod = p.get("nod", 0); hq = Quaternion().slerp(base.to_quaternion(), .55).to_matrix().to_4x4(); hs = s.hs; s.HD = S @ TR(neck) @ hq @ RZ(p.get("yaw", 0)) @ RY(nod) @ RX(p.get("tilt", 0) * .8) @ TR((.018, 0, .045 + HZ * hs)) @ Matrix.Scale(hs, 4); O["head"].matrix_world = s.HD; s.face_.matrix_world = s.HD; s.headP = s.HD.translation.copy(); s.neckW = S @ neck; q = s.HD.to_3x3() @ Vector((1, 0, 0)); s.O = root.translation.copy(); s.r = Vector((-s.cc.y, s.cc.x, 0)); s.legs = [None, None]; s.v, s.av = [], []; s.face(None, None, None, 0, 0, q.normalized().dot((Vector(cam) - s.headP).normalized()), .30 * hs, 0, 0, False);   # O, r, legs, v: what studio/tools/scene_audit.py measures
        HL = S.inverted() @ s.HD
        for i_, sd in enumerate("LR"):
            sy = 1 - 2 * i_; a = hip + Vector((0, sy * s.lgy, -.03)); f_ = Vector(p["feet"][i_]); kn, e = ik(a, f_ + Vector((0, 0, .1)), .42, .4, Vector((1, sy * .12, .1))); lat = (RZ(p.get("fy", (0, 0))[i_] * .5) @ Vector((0, 1, 0)))
            O["leg1" + sd].matrix_world = S @ limbm(a, kn, lat); O["leg2" + sd].matrix_world = S @ limbm(kn, e, lat); O["shoe" + sd].matrix_world = S @ TR(e + Vector((0, 0, -.018))) @ RZ(p.get("fy", (0, 0))[i_]) @ RY(p.get("toe", (0, 0))[i_]) @ s.sole(p, i_); s.legs[i_] = [s.S2(S @ q) for q in (a, kn, e)]
            a = C @ Vector((0, sy * s.shy, .435)); eb = p["el"][i_] if p.get("el") else (-.7, .7, -.3); pole = Vector((eb[0], sy * eb[1], eb[2])); t = Vector(p["hands"][i_]); lim = abs(t.y) > .1 and t.z < 1.25 and t.x < .2 and lean < .6; t = Vector((t.x, sy * max(sy * t.y, s.shy + .012), t.z)) if lim and sy * t.y > 0 and s.shy > .28 else t; t = s.clear(t, H, HL); el, e = ik(a, t, .30, .29, pole); d = e - a; n = d.cross(pole); n = n.normalized() if n.length > 1e-4 else Vector((0, 1, 0)); n = n if n.dot(Vector((0, 1, 0))) > -.2 else -n
            O["arm1" + sd].matrix_world = S @ limbm(a, el, n); L2 = limbm(el, e, n); O["arm2" + sd].matrix_world = S @ L2; s.hand(i_, sd, sy, S @ L2 @ TR((0, 0, -.30))); s.hw[i_] = S @ L2 @ Vector((0, 0, -.36))
    def clear(s, t, H, HL):
        """hands never go through the chest or the big head: a target inside is pushed out to the front, softly at the sides so nothing jumps"""
        for M, hx, hy, z0, z1 in ((H, .225, .20 * s.wd, .02, .50), (HL, HX + .085 / s.hs, HY + .03, -HZ - .04, HZ + .05)):
            q = M.inverted() @ t
            if -.12 < q.x < hx: w = ss((hy + .07 - abs(q.y)) / .07) * ss((q.z - z0 + .05) / .05) * ss((z1 + .05 - q.z) / .05) * ss((q.x + .12) / .12); t = M @ Vector((mix(q.x, hx, w), q.y, q.z))
        return t
    def sole(s, p, i): return Matrix()
    def hand(s, i, sd, sy, M):
        """M: the wrist, -z along the forearm"""
        P = s.p.get("hp"); k = (P[i] if P else None) or s.hands[i] or "relax"; O = s.ob; M = M @ RZ(sy * .25); s.HM[i] = M
        a, b, c = dict(relax=(.55, .42, .35), fist=(1.75, 1.75, 1.0), grip=(1.35, 1.35, .95), open=(.05, .0, -.55), point=(1.7, .02, .8), claw=(.75, .6, .2), flat=(.0, .0, .1)).get(k, (.55, .42, .35))
        O["palm" + sd].matrix_world = M; O["fing" + sd].matrix_world = M @ TR((-.022, 0, -.092)) @ RX(-sy * a); O["index" + sd].matrix_world = M @ TR((.040, 0, -.092)) @ RX(-sy * b); O["thumb" + sd].matrix_world = M @ TR((.062, -sy * .012, -.035)) @ RY(-.75 + c * .35) @ RX(-sy * c * .8)
    def grip(s, i): return s.HM[i] @ TR((0, 0, -.105))   # where a held thing sits
    # -------------------------------------------------------------- the face: drawn fresh for every picture, on the surface of the head
    def face(s, *_):
        p, K = s.p, s.K; V, F, C = [], [], []; sk = lin(K["skin"]); SK = lambda k: tuple(x * k for x in sk); g = p.get
        def poly(pts, d, c):
            b = len(V); V.extend((surf(y, z) + d, y, z) for y, z in pts); C.extend([c] * len(pts) if not isinstance(c, list) else c); F.append(tuple(range(b, b + len(pts))))
        def band(A, B, d, c, rows=1):   # rows: more than one where the head curves away below, so the skin never pokes through
            b = len(V); n = len(A)
            for q in range(rows + 1): V.extend((surf(y, z) + d, y, z) for y, z in ((mix(i[0], j[0], q / rows), mix(i[1], j[1], q / rows)) for i, j in zip(A, B)))
            C.extend([c] * ((rows + 1) * n)); F.extend((b + q * n + j, b + q * n + j + 1, b + q * n + n + j + 1, b + q * n + n + j) for q in range(rows) for j in range(n - 1))
        def disc(y, z, ry, rz, d, c, c2=None, n=20, fit=None):
            b = len(V); R_ = (.34, .67, 1); q = [(y, z)] + [(y + ry * u * math.cos(2 * PI * j / n), z + rz * u * math.sin(2 * PI * j / n)) for u in R_ for j in range(n)]; q = [fit(*x) for x in q] if fit else q; V.extend((surf(*x) + d, *x) for x in q); c2 = c2 or c; C.append(c); [C.extend([tuple(mix(a, e, u) for a, e in zip(c, c2))] * n) for u in R_]; F.extend((b, b + 1 + j, b + 1 + (j + 1) % n) for j in range(n)); F.extend((b + 1 + r * n + j, b + 1 + r * n + n + j, b + 1 + r * n + n + (j + 1) % n, b + 1 + r * n + (j + 1) % n) for r in (0, 1) for j in range(n))   # rings: the middle follows the round corner of the head too
        br, wide, smile, op = g("brow", 0), g("wide", 1), g("smile", 0), g("open", 0); bl = s.lid(s.i) * clamp((1.22 - wide) * 8) if wide > .35 else 0; heavy = g("lid", 0); ink = lin("#1c1420"); es = K.get("eye", 1.)
        for sg in (-1, 1): disc(sg * .172, -.112, .046, .032, .0012, tuple(mix(a, b, .28 + .22 * max(0, smile) + .5 * g("blush", 0)) for a, b in zip(sk, lin("#ff5a5a"))), sk)
        for sg in (-1, 1):
            y0, z0 = sg * .122, .012; w, h = .066 * es, .082 * es * clamp(wide, .72, 1.30); inn = -sg; w *= clamp(wide, .9, 1.12); lid = clamp(max(bl, heavy, 1 - wide / .9 if wide < .9 else 0, .24 * clamp(-br) if br < 0 else 0, .05)); low = .22 * clamp(smile) + .12 * clamp(-br) + .10 * heavy; N = 15
            top = lambda u: h * (1 - abs(u) ** 3.2) ** (1 / 2.6); cut = lambda u: h * (1 - 2 * lid) + h * u * inn * (.22 * max(0, br) * clamp((1.35 - wide) * 5) - .60 * clamp(-br)); U = [-math.cos(PI * j / N) for j in range(N + 1)]; HI = [min(top(u), max(cut(u), -h * .92)) for u in U]; LO = [max(-top(u), -h * (1 - 2 * low)) for u in U]; HI = [max(a, b) for a, b in zip(HI, LO)]; E = lambda L, e=1.: [(y0 + u * w * e, z0 + q) for u, q in zip(U, L)]
            if lid > .74: band([(y0 + u * w * 1.05, z0 - h * .25 + (h * .30 * (1 - u * u) if smile > .4 else -h * .16 * (1 - u * u)) + .008) for u in U], [(y0 + u * w * 1.05, z0 - h * .25 + (h * .30 * (1 - u * u) if smile > .4 else -h * .16 * (1 - u * u)) - .008 * (1 - .5 * u * u)) for u in U], .004, ink)
            else:
                band([(y, z + .010) for y, z in E([q for q in HI], 1.08)], E(LO, 1.0), .0018, SK(.50)); band(E(HI), E(LO), .003, (.95, .95, .97, .42))
                def fit(y, z):
                    u = clamp((y - y0) / w, -.985, .985); a = [q for q in range(N) if U[q] <= u <= U[q + 1]]; j = a[0] if a else 0; t = clamp((u - U[j]) / max(U[j + 1] - U[j], 1e-5)); return y0 + u * w, clamp(z, z0 + mix(LO[j], LO[j + 1], t), z0 + mix(HI[j], HI[j + 1], t))
                lx, lz = clamp(g("lx", 0), -1.2, 1.2), clamp(g("lz", 0), -1, 1); iy, iz = y0 + lx * w * .42 - sg * .004, z0 + lz * h * .40 - .002; e = lin(K["eyes"]); r = .043 * es * mix(1, .84, clamp((wide - 1.05) * 4)); disc(iy, iz, r, r * 1.12, .0042, tuple(q * .75 for q in e), tuple(q * .42 for q in e), fit=fit); disc(iy, iz, r * .56, r * .64, .0052, (.008, .007, .012), fit=fit); disc(iy + .014, iz + .020, .0125, .014, .0062, (1., 1., 1., 1.), n=12, fit=fit); disc(iy - .013, iz - .018, .006, .007, .0062, (.8, .85, .95, .4), n=10, fit=fit)
                band([(y, z + .013) for y, z in E(HI, 1.10)], [(y, z - .001) for y, z in E(HI, 1.04)], .0066, ink)   # lash line
            # brow: a thick bar. up in the middle = worried, down in the middle = angry
            by, bz = y0 + sg * .004, z0 + .118 + .030 * max(0, br) + .055 * clamp(wide - 1, -.2, .35) - .034 * clamp(-br, 0, 1.4) - .05 * heavy + .012 * clamp(smile) - g("one", 0) * .03 * sg; sl = inn * (.50 * clamp(br, 0, 1.4) - .62 * clamp(-br, 0, 1.4)); T = [j / 6 * 2 - 1 for j in range(7)]; c = lin(shade(K.get("browc", K["hairc"]), .72)); mid = lambda u: (by + u * .068, bz + u * .068 * math.sin(sl) + .010 * (1 - u * u)); th = lambda u: .0165 * (1 - .35 * (u * sg * 1. > 0) * u * u)
            band([(mid(u)[0], mid(u)[1] + th(u)) for u in T], [(mid(u)[0], mid(u)[1] - th(u)) for u in T], .010, c)
        # mouth
        rd = clamp(g("round", 0)); mw = .080 * g("mw", 1.) * mix(1, .56, rd) * (1 + .22 * clamp(smile) - .12 * clamp(-smile)); mz = -.150 - .012 * clamp(op); cv = .034 * smile * mix(1, .3, clamp(op)) + .012 * smile; U = [-math.cos(PI * j / 14) for j in range(15)]; cur = lambda u: mz + cv * (abs(u) ** 1.8 - .45)
        if op < .10: band([(u * mw, cur(u) + .0085 * (1 - .55 * u * u)) for u in U], [(u * mw, cur(u) - .0085 * (1 - .55 * u * u)) for u in U], .003, SK(.16)); disc(0, mz - cv * .45 - .030, .030, .007, .0014, SK(.80), sk, 14)
        else:
            H = .088 * clamp(op, 0, 1.25) * mix(1, 1.08, rd); up_ = lambda u: cur(u) + H * .30 * (1 - abs(u) ** 2.5) ** .6; dn = lambda u: cur(u) - H * .80 * (1 - abs(u) ** mix(2.6, 2., rd)) ** .55; A, B = [(u * mw, up_(u)) for u in U], [(u * mw, max(dn(u), -HZ + .035)) for u in U]; band([(y * 1.10, z + .009) for y, z in A], [(y * 1.10, z - .009) for y, z in B], .0022, SK(.32), 7); band(A, B, .0034, (.050, .006, .012), 7)
            fit = lambda y, z: (clamp(y, -mw * .96, mw * .96), max(z, max(dn(clamp(y / mw, -.96, .96)), -HZ + .035) + .003)); disc(0, min(dn(0) + H * .12, mz), mw * .56, H * .36, .0042, (.62, .12, .13), (.50, .07, .09), 18, fit)
            if g("teeth", 1) and op > .22 and rd < .6: q = min(.024, H * .30); band([(u * mw * .86, up_(u * .86) - .001) for u in U], [(u * mw * .84, up_(u * .86) - q * (1 - u ** 6)) for u in U], .0050, (.93, .93, .90, .25), 2)
        for sg in (-1, 1):   # tears run down, sweat sits on the temple
            if g("tear"): t = (s.i / 30 * .55 + (.5 if sg > 0 else 0)) % 1; disc(sg * .150, -.075 - .16 * t, .015, .022 * (1 - .3 * t), .010, (.55, .80, 1.05), (.30, .55, .90), 14); band([(sg * .150 + e, -.06) for e in (-.010, .010)], [(sg * .150 + e, -.075 - .16 * t) for e in (-.008, .008)], .006, (.50, .72, .95))
        if g("sweat"): t = (s.i / 30 * .45) % 1; disc(.215, .15 - .10 * t, .014, .022, .010, (.60, .85, 1.1), (.35, .60, .95), 14)
        s.v = V; me = s.face_.data; me.clear_geometry(); me.from_pydata(V, [], F); at = me.color_attributes.get("Col") or me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", [q for c in C for q in ((*c, .04) if len(c) == 3 else c)]); me.polygons.foreach_set("use_smooth", [True] * len(F)); me.normals_split_custom_set_from_vertices([(1, clamp(y / HY) ** 3 * .6, 0) for _, y, _ in V]); me.update()
def limbm(a, b, lat):
    """matrix of a limb piece: its top at a, -z toward b, y as near as possible to lat"""
    z = (a - b).normalized(); y = (lat - z * lat.dot(z)); y = y.normalized() if y.length > 1e-4 else Vector((0, 1, 0)); x = y.cross(z); m = Matrix((x, y, z)).transposed().to_4x4(); m.translation = a; return m

# ------------------------------------------------------------------ feelings, by name. Use them in a shot:  face=dict(Y=[(1.2, "shocked", .8)])
FEEL = dict(
    neutral=dict(brow=0, wide=1, smile=.1, open=0), happy=dict(brow=.2, wide=1, smile=1, open=0), grin=dict(brow=.25, wide=.98, smile=1.1, open=.45, mw=1.2), laugh=dict(brow=.35, wide=.95, smile=1.3, open=1., mw=1.15, lid=1), proud=dict(brow=-.15, wide=.9, smile=.8, open=0), smug=dict(brow=-.25, wide=.82, smile=.7, open=0, lid=.22, one=1),
    sad=dict(brow=1.1, wide=.95, smile=-.9, open=0, lid=.14), cry=dict(brow=1.35, wide=.82, smile=-1.2, open=.35, tear=1), worried=dict(brow=.9, wide=1.08, smile=-.45, open=0), scared=dict(brow=1.25, wide=1.24, smile=-.7, open=.4, mw=.95, sweat=1), shocked=dict(brow=.9, wide=1.32, smile=-.1, open=1.05, round=.8), panic=dict(brow=1.3, wide=1.3, smile=-.6, open=1.0, mw=1.15, sweat=1),
    angry=dict(brow=-1.0, wide=.95, smile=-.6, open=0), furious=dict(brow=-1.4, wide=1.02, smile=-.9, open=.75, mw=1.15), determined=dict(brow=-.65, wide=.98, smile=.15, open=0), disgusted=dict(brow=-.45, wide=.80, smile=-.8, open=.12, one=1), confused=dict(brow=.25, wide=1.05, smile=-.25, open=.05, one=1.6), bored=dict(brow=.05, wide=.95, smile=-.15, open=0, lid=.42), sleepy=dict(brow=.3, wide=.9, smile=0, open=.1, lid=.62), asleep=dict(brow=.2, wide=1, smile=.1, open=0, lid=1),
    embarrassed=dict(brow=.8, wide=1., smile=.35, open=0, blush=1), hopeful=dict(brow=.7, wide=1.15, smile=.5, open=0), relieved=dict(brow=.6, wide=.95, smile=.7, open=.2, lid=1), evil=dict(brow=-1.2, wide=.92, smile=1.1, open=.3, mw=1.2))
# ------------------------------------------------------------------ mouth shapes for speech (names of voice.json "mouth"): open, round, width, teeth
VIS = dict(rest=(0, 0, 1, 1), AI=(.85, 0, 1.05, 1), E=(.50, 0, 1.22, 1), O=(.75, .85, .9, 0), U=(.38, 1, .8, 0), L=(.45, 0, 1, 1), FV=(.16, 0, 1, 1), MBP=(0, .1, .95, 1), WQ=(.25, 1, .72, 0), etc=(.35, 0, 1.05, 1), scream=(1.2, .3, 1.15, 1))
