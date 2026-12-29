"""Penalty Short: one 3D lane (kicker, keeper, goal) per trait. Pure function of the frame, so it can resume.
  blender -b --factory-startup -P studio/blender/penalty/lanes.py -- <lane> <out_dir> [frames "0,40,90" | all] [scale%]
Results come from src/films/penalty/shots.json: G goal, S saved, P post, O over, W wide."""
import json, math, os, sys
import bmesh, bpy
from mathutils import Matrix, Vector, Quaternion
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import lib as L
args = sys.argv[sys.argv.index("--") + 1:]
LANE, OUT = args[0], args[1]
FR = args[2] if len(args) > 2 else "all"
PCT = int(args[3]) if len(args) > 3 else 100
D = json.load(open(os.path.join(HERE, "../../../src/films/penalty/shots.json")))
RES = D["lanes"][LANE]
C, N = D["contact"], D["flight"]
START = [0]
for i in range(9): START.append(START[-1] + D["shot"] - (D["first"] if i == 0 else 0))
TOTAL = START[9] + D["lastRun"] + D["lastFlight"] + D["lastAfter"]

def lin(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c)
def clamp(x, a=0., b=1.): return max(a, min(b, x))
def ss(x): x = clamp(x); return x * x * (3 - 2 * x)
def mix(a, b, t): return a + (b - a) * t

L.reset()
sc = L.setup_render(OUT, TOTAL, res=(1080, 370), samples=16)
sc.render.resolution_percentage = PCT
sc.view_settings.view_transform = "Standard"
try: sc.view_settings.look = "None"
except Exception: pass
COL = {"talent": "#a45cff", "ego": "#ff9a2e", "discipline": "#2f8cff"}[LANE]
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (*[x * .05 + .004 for x in lin(COL)], 1)

INKM, n, l = L._mat("ink")
b = n["Principled BSDF"]; b.inputs["Base Color"].default_value = (.004, .003, .008, 1); b.inputs["Roughness"].default_value = 1
if "Specular IOR Level" in b.inputs: b.inputs["Specular IOR Level"].default_value = 0
INKM.use_backface_culling = True
def toon(name, h, dark=.5):
    m, n, l = L._mat(name); out = n["Material Output"]; n.remove(n["Principled BSDF"])
    d = n.new("ShaderNodeBsdfDiffuse"); d.inputs[0].default_value = (1, 1, 1, 1)
    s = n.new("ShaderNodeShaderToRGB"); r = n.new("ShaderNodeValToRGB"); r.color_ramp.interpolation = "EASE"
    c = lin(h); e = r.color_ramp.elements
    e[0].position = .22; e[0].color = (c[0] * dark * .8, c[1] * dark * .75, c[2] * dark, 1)
    e[1].position = .34; e[1].color = (*c, 1)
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
    bm.normal_update(); bm.to_mesh(me); o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); me.materials.append(mat)
    o.rotation_mode = "QUATERNION"; h = None
    if hull:
        for v in bm.verts: v.co += v.normal * hull
        bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
        mh = bpy.data.meshes.new(name + "_h"); bm.to_mesh(mh); h = bpy.data.objects.new(name + "_h", mh); sc.collection.objects.link(h)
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
    def __init__(s, nm, top, short, skin, hair, style, glove=None, boot="#f4f4f4"):
        M = lambda k, h, d=.5: toon(nm + k, h, d)
        ms, mt, mb, mh, mo, mg = M("skin", skin), M("top", top), M("short", short), M("hair", hair, .6), M("boot", boot), M("glove", glove or skin)
        white, dark = glow(nm + "w", "#ffffff", .95), glow(nm + "k", "#1a1014", 1)
        s.off = {"k": 34, "g": 17}[nm]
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
    def set(s, root, p, f):
        W = lambda v: root @ Vector(v)
        hip = Vector(p["hip"]); lean, side = p.get("lean", 0), p.get("side", 0)
        up = Vector((math.sin(lean), math.sin(side), math.cos(lean))).normalized(); neck = hip + up * .5
        between(s.torso, W(hip), W(neck)); R = root.to_quaternion()
        put(s.pelvis, Matrix.LocRotScale(W(hip), R, None)); put(s.chest, Matrix.LocRotScale(W(neck - up * .04), R, None))
        fwd = (root.to_3x3() @ Vector((1, 0, 0)))
        for i, sy in enumerate((1, -1)):
            a = hip + Vector((0, sy * .11, -.03)); k, e = ik(a, Vector(p["feet"][i]) + Vector((0, 0, .1)), .42, .4, Vector((1, sy * .12, .1)))
            between(s.th[i], W(a), W(k)); between(s.sh[i], W(k), W(e)); put(s.kn[i], Matrix.Translation(W(k)))
            tilt = p.get("toe", (0, 0))[i]
            put(s.ft[i], root @ Matrix.LocRotScale(e + Vector((.07, 0, -.03)), Quaternion((0, 1, 0), tilt), None))
            a = neck + Vector((0, sy * .27, -.05)); k, e = ik(a, Vector(p["hands"][i]), .3, .29, Vector((-.7, sy * .7, -.3)))
            between(s.ua[i], W(a), W(k)); between(s.fa[i], W(k), W(e)); put(s.el[i], Matrix.Translation(W(k))); put(s.hd[i], Matrix.Translation(W(e)))
        q = Quaternion((0, 0, 1), p.get("yaw", 0)) @ Quaternion((0, 1, 0), p.get("nod", 0))
        H = root @ Matrix.LocRotScale(neck + up * .36, q, None); put(s.head, H)
        bl = 1 if (f + s.off) % 71 > 3 else .12
        br, op = p.get("brow", 0), p.get("open", 0)
        for o, m, tag in s.bits:
            x = m
            if tag in ("eye", "pup"): x = m @ Matrix.Diagonal((1, 1, bl * p.get("wide", 1), 1))
            if tag.startswith("brow"): x = m @ Matrix.Translation((0, 0, .05 * max(0, br))) @ Matrix.Rotation((1 if tag == "browL" else -1) * -br * .45, 4, "X")
            if tag == "open": x = m @ Matrix.Diagonal((1, 1, max(op, .001), 1)); o.hide_render = op < .1
            if tag == "flat": o.hide_render = op >= .1
            put(o, H @ x)
        for i, o in enumerate(s.tails):
            a = H @ Vector((-.36, 0, .14)); sway = math.sin(f * .35 + i) * .09
            between(o, a, a + (H.to_3x3() @ Vector((-.34, .1 * (i * 2 - 1) + sway, -.12 - .06 * i + sway))))

# ---- stage
def box(name, a, b, mat, hull=0):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); o = obj(name, bm, mat, hull, False)
    a, b = Vector(a), Vector(b); o.matrix_world = Matrix.LocRotScale((a + b) / 2, None, b - a); return o
grass = toon("grass", {"talent": "#38225f", "ego": "#5c3318", "discipline": "#173a6b"}[LANE], .42)
box("floor", (-14, -9, -.2), (20, 16, 0), grass)
line = glow("line", COL, 1.15); wl = glow("wl", "#e8ecff", .7)
box("gl", (5.95, -5, 0), (6.05, 6, .012), wl); box("spot", (.35, -.12, 0), (.6, .12, .012), wl)
for y in (-2.6, 5.2): box("edge", (-14, y, 0), (20, y + .06, .015), line)
post = glow("post", "#ffffff", .92); GW, GH = 2.2, 2.25
for y in (-GW, GW): box("p", (5.93, y - .07, 0), (6.07, y + .07, GH + .07), post, .03)
box("bar", (5.93, -GW, GH - .07), (6.07, GW, GH + .07), post, .03)
net = glow("net", COL, .5)
def wire(a, b):
    o = limb("n", .009, .009, net, 0); between(o, Vector(a), Vector(b))
for i in range(12): y = -GW + i * 2 * GW / 11; wire((7.2, y, 0), (7.0, y, GH)); wire((7.0, y, GH), (6, y, GH))
for i in range(7): z = i * GH / 6; wire((7.2 - .2 * i / 6, -GW, z), (7.2 - .2 * i / 6, GW, z)); [wire((6, y, z), (7.2 - .2 * i / 6, y, z)) for y in (-GW, GW)]
import random; random.seed(4)
cm = [glow("c%d" % i, COL, k) for i, k in enumerate((.05, .09, .15))]
crowd = []
for r in range(4):
    for i in range(46):
        o = ball("cr", .3, cm[random.randrange(3)], 0, sub=2); crowd.append((o, -9 + i * .62 + random.random() * .3, 8 + r * .8, .5 + r * .55, random.random() * 6)); o.visible_shadow = False
box("wall", (-14, 6.6, 0), (20, 6.8, .75), toon("wall", {"talent": "#52309a", "ego": "#a85a1c", "discipline": "#2459a8"}[LANE], .4)); 

def light(kind, loc, e, size=1, col="#ffffff", tgt=(2.8, 0, .8)):
    d = bpy.data.lights.new("l", kind); d.energy = e; d.color = lin(col)
    if kind == "AREA": d.size = size
    o = bpy.data.objects.new("l", d); sc.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
light("SUN", (-3, -6, 8), 2.6); light("AREA", (3, 5, 5), 500, 4, COL)
cam = bpy.data.cameras.new("cam"); co = bpy.data.objects.new("cam", cam); sc.collection.objects.link(co); sc.camera = co
L.add_glare(threshold=.95, size=.5, strength=.35)

BALLO = ball("ball", .2, glow("bw", "#ffffff", .97), .032); patches = []
bmk = glow("bk", "#1a1424", 1); g = (1 + 5 ** .5) / 2
for v in [(0, a, b * g) for a in (-1, 1) for b in (-1, 1)] + [(a, b * g, 0) for a in (-1, 1) for b in (-1, 1)] + [(b * g, 0, a) for a in (-1, 1) for b in (-1, 1)]:
    patches.append((ball("pt", .072, bmk, 0, sub=2), Vector(v).normalized()))
KIT = {"talent": ("#8a4fe0", "#2c2346", "messy", "#ffcf3a"), "ego": ("#ff8a1e", "#43210e", "crown", "#ff4a3a"), "discipline": ("#2f6fe0", "#16264a", "band", "#f4f4f4")}[LANE]
K = Rig("k", KIT[0], KIT[1], "#f0bf94", {"ego": "#d9a441"}.get(LANE, "#3a2416"), KIT[2], boot=KIT[3])
G = Rig("g", "#2fae5c", "#123a24", "#c68a5e", "#161018", "capx", glove="#f4f4f4", boot="#ffe14a")

# ---- where each kick goes: (y, z) at the goal line, and where the keeper goes
TOPC, LOW = (1.72, 1.8), (-1.7, .5)
def plan(i):
    r = RES[i]
    if LANE == "talent":
        t = TOPC; k = {"G": [(-1.5, .6), (-1.5, 1.6), (0, 1.3), (-1.6, .6), (-1.4, 1.5), 0, (-1.5, .5)][min(i, 6)]}.get(r, (t[0] - .1, t[1] - .05))
    elif LANE == "ego":
        t = {"G": (0, 1.25), "P": (GW, 1.2), "S": (.1, 1.3), "O": (.2, 3.1)}[r]; k = {"G": [(1.5, .7), (-1.5, .7)][i % 2], "P": (-1.4, .6), "S": (.05, 1.3), "O": (0, 1.25)}[r]
    else:
        t = {"O": (.7, 3.05), "P": (-GW, 1.1), "W": (3.2, .7)}.get(r) or [LOW, TOPC, (-1.7, 1.75), (1.7, .45)][i % 4]
        k = {"O": (1.2, 1.4), "P": (1.4, .7), "W": (1.5, .7)}.get(r) or (-t[0] * .9, .7 if i % 2 else 1.5)
    return r, t, k

def clock(f):
    i = max(k for k in range(10) if START[k] <= f); q = f - START[i]
    if i == 0: return i, q + D["first"]
    if i < 9: return i, q
    a, b = D["lastRun"], D["lastFlight"]
    return i, C * q / a if q < a else C + N * (q - a) / b if q < a + b else C + N + (q - a - b)

def ballpos(r, t, p):
    s0 = Vector((.48, 0, .2)); e = Vector((6, t[0], t[1]))
    if p <= C: return s0
    u = (p - C) / N; arc = {"ego": .9}.get(LANE, .28)
    if u <= 1: return s0.lerp(e, u) + Vector((0, 0, arc * 4 * u * (1 - u) * .5))
    v = p - C - N
    if r == "G":
        x = min(6 + v * .22, 6.85); z = max(.2, t[1] - .012 * v * v); return Vector((x - max(0, v - 8) * .012, t[0] * (1 - .004 * min(v, 20)), z))
    if r == "S": return Vector((6 - .16 * v, t[0] - .05 * v * (1 if t[0] > 0 else -1), max(.2, abs(t[1] + .10 * v - .013 * v * v)) if v < 22 else .2))
    if r == "P": return Vector((6 - .17 * v, t[0] + .05 * v * (1 if t[0] > 0 else -1), max(.2, t[1] + .05 * v - .012 * v * v)))
    return Vector((6 + .42 * v, t[0] + .02 * v, t[1] + (.11 * v if r == "O" else 0) - .004 * v * v))

RUN = dict(hip=(0, 0, .9), lean=.25)
def kicker(r, p, f, last):
    x = mix(-1.25, .02, ss(p / C)) if p < C else .02 + .22 * ss((p - C) / 6)
    st = math.sin(p * .95); yaw = -.85
    if p < C - 4:
        P = dict(hip=(0, 0, .88 + .03 * abs(st)), lean=.28, feet=[(.38 * st, .12, .12 * max(0, -st)), (-.38 * st, -.12, .12 * max(0, st))], hands=[(-.32 * st + .1, .36, .95), (.32 * st + .1, -.36, .95)], brow=-.8)
    else:
        a = ss((p - (C - 4)) / 3.2); b = ss((p - C + .8) / 3.4); c = ss((p - C - 5) / 6)
        fx = mix(mix(-.15, -.62, a), .78, b); fz = mix(mix(.05, .5, a), .72, b); fx, fz = mix(fx, .1, c), mix(fz, 0, c)
        P = dict(hip=(0, 0, .87), lean=mix(mix(.2, -.05, a), -.3 + .3 * c, b), feet=[(mix(.12, -.02, c), .13, 0), (fx, -.13, fz)], hands=[(mix(.1, .5, a) * (1 - b) - .1, .6, 1.25), (mix(-.5, -.35, b), -.55, 1.1)], toe=(0, -.5 * b * (1 - c)), brow=-1, open=.35 * a * (1 - c))
    v = p - (C + N) - 1
    if v > 0:
        k = ss(v / 6); good = r == "G"; hop = abs(math.sin(v * .26)) * (.3 if last else .2) * k if good else 0
        if good:
            if LANE == "talent": T = dict(hip=(0, 0, .9), lean=-.12, hands=[(-.12, .3, 1.75), (-.12, -.3, 1.75)], brow=.35, open=0); hop = 0
            elif LANE == "ego": T = dict(hip=(0, 0, .9), lean=-.1, side=.1 * math.sin(v * .3), hands=[(.1, .85, 1.35), (.35, -.62, 1.75 + .1 * math.sin(v * .5))], brow=.6, open=1.1)
            else: T = dict(hip=(0, 0, .9), lean=-.05, hands=[(.05, .74, 1.85), (.05, -.74, 1.85)], brow=-.2 if not last else .5, open=.9 if not last else 1.4)
        else:
            sh = .05 * math.sin(v * .7)
            if LANE == "discipline": T = dict(hip=(0, 0, .88), lean=.12, hands=[(.22, .22, .9), (.32, -.12, 1.55)], brow=-.7, open=0, nod=.12)
            else: T = dict(hip=(0, 0, .86), lean=.05, hands=[(.05, .3 + sh, 1.92), (.05, -.3 + sh, 1.92)], brow=1.1, open=1.1, wide=1.25)
        for key in ("lean", "brow", "open", "side", "nod"): P[key] = mix(P.get(key, 0), T.get(key, 0), k)
        P["wide"] = T.get("wide", 1); P["hip"] = [mix(a, b, k) for a, b in zip(P["hip"], T["hip"])]
        P["hands"] = [[mix(a, b, k) for a, b in zip(m, n)] for m, n in zip(P["hands"], T["hands"])]
        P["hip"][2] += hop; P["feet"] = [(q[0], q[1], q[2] + hop * .9) for q in P["feet"]]; yaw = mix(yaw, -.7, k)
    P["yaw"] = yaw; body = -.65 * ss((p - C - 8) / 8)
    K.set(Matrix.Translation((x - .1, .22, 0)) @ Matrix.Rotation(body, 4, "Z"), P, f)
    return x

def keeper(r, k, p, f):
    d = ss((p - C - 1.5) / (N - 2.5)); bob = .03 * math.sin(f * .42); y, z = k
    if abs(y) < .3:  # stays in the middle and catches
        P = dict(hip=(0, 0, .74 + bob), lean=.2, feet=[(0, .3, 0), (0, -.3, 0)], hands=[(mix(.35, .42, d), mix(.5, .13, d), mix(.95, 1.3, d)), (mix(.35, .42, d), mix(-.5, -.13, d), mix(.95, 1.3, d))], brow=-.5, yaw=.55, open=.5 * d)
        G.set(Matrix.Translation((5.7, 0, 0)) @ Matrix.Rotation(math.pi, 4, "Z"), P, f); return
    s = 1 if y > 0 else -1; hi = clamp((z - .4) / 1.4); ang = mix(1.45, .85, hi); reach = 1.75
    ry, rz = y - s * reach * math.sin(ang), max(.12, z - reach * math.cos(ang))
    fall = ss((p - C - N - 1) / 9); ang2 = mix(ang, 1.5, fall); rz2 = mix(rz, .16, fall)
    ls = -s  # facing -x: keeper's local left is -y
    P = dict(hip=(0, 0, mix(.72 + bob, .86, d)), lean=mix(.32, 0, d), feet=[(mix(0, -.1, d), .26, .05 * d), (mix(0, .15, d), -.26, .2 * d)],
             hands=[(mix(.4, .1, d), mix(.52, .12, d), mix(.95, 1.95, d)), (mix(.4, .1, d), mix(-.52, -.12, d), mix(.95, 1.95, d))], brow=mix(-.7, .8 if r == "G" else -.4, d), open=.9 * d, yaw=.55)
    M = Matrix.Translation((5.7, ry * d, rz2 * d)) @ Matrix.Rotation(-s * ang2 * d, 4, "X") @ Matrix.Rotation(math.pi, 4, "Z")
    G.set(M, P, f)

def setframe(f):
    i, p = clock(f); r, t, k = plan(i); last = i == 9
    b = ballpos(r, t, p); spin = Quaternion((.3, 1, .2), max(0, p - C) * .55)
    put(BALLO, Matrix.LocRotScale(b, spin, None))
    for o, v in patches: put(o, Matrix.LocRotScale(b + (spin @ v) * .172, spin, None))
    kicker(r, p, f, last); keeper(r, k, p, f)
    hype = 1 if (r == "G" and p > C + N) else .25
    for o, x, y, z, ph in crowd: o.location = (x, y, z + abs(math.sin(f * .3 + ph)) * .22 * hype)
    # camera: small push on the kick, drift, kick shake on impact
    z = ss((p - C) / 14); hit = max(0, 1 - abs(p - C - N) / 5) * (1 if r in "GP" else .5) if p > C + N - 1 else 0
    tgt = Vector((2.2 + .22 * z, .15, 1.22 + .02 * math.sin(f * .07) + .05 * hit * math.sin(f * 2.3)))
    d = Vector((-.36, -.9, .31)).normalized() * 20
    co.location = tgt + d; co.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler(); cam.lens = 36 * 20 / (9.5 - .45 * z)

os.makedirs(OUT, exist_ok=True)
todo = range(TOTAL) if FR == "all" else [int(x) for x in FR.split(",")]
print("TOTAL", TOTAL, "START", START, flush=True)
import time; t0 = time.time(); n = 0
for f in todo:
    path = f"{OUT}/f_{f:04d}.png"
    if FR == "all" and os.path.exists(path) and os.path.getsize(path) > 1000: continue
    setframe(f); sc.render.filepath = path; bpy.ops.render.render(write_still=True); n += 1
print(f"DONE {n} frames {time.time() - t0:.1f}s", flush=True)
