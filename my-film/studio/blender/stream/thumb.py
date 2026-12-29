"""Cover of the Minecraft PvP live stream: own block fighters (Ember and Echo), own sword and mace, nothing taken from the game.
blender -b --factory-startup -P studio/blender/stream/thumb.py -- <out.png> <A|B|C> [width] [samples]"""
import bpy, sys, math, random
from mathutils import Vector
OUT, V = sys.argv[sys.argv.index("--") + 1:][:2]; X = sys.argv[sys.argv.index("--") + 3:]; W = int(X[0]) if X else 640; N = int(X[1]) if len(X) > 1 else 24
R = random.Random(7); P = 0.1; S = bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
def rgb(h, k=1.0): h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 * k for i in (0, 2, 4)]; return [min(1, max(0, x)) for x in c]
def lin(c): return [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]
def mat(name, glow=0, rough=.75, metal=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; a = m.node_tree.nodes.new("ShaderNodeVertexColor"); a.layer_name = "c"
    m.node_tree.links.new(a.outputs[0], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if glow: m.node_tree.links.new(a.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = glow
    return m
PLAIN, STEEL, GLOW, HOT = mat("plain"), mat("steel", .12, .35, .3), mat("glow", .75), mat("hot", 1.15)
def mesh(name, Q, m, parent=None, at=(0, 0, 0), rot=(0, 0, 0)):
    v, f, c = [], [], []
    for q, col in Q: n = len(v); v += q; f.append((n, n + 1, n + 2, n + 3)); c += (lin(col) + [1]) * 4
    d = bpy.data.meshes.new(name); d.from_pydata(v, [], f); a = d.color_attributes.new("c", "FLOAT_COLOR", "CORNER"); a.data.foreach_set("color", c); d.materials.append(m)
    o = bpy.data.objects.new(name, d); S.collection.objects.link(o); o.parent = parent; o.location = at; o.rotation_euler = [math.radians(x) for x in rot]; return o
def box(w, h, d, o, fn, p=P):
    """pixels: w along x, d along y, h up; o = low corner in pixels; fn(face, col, row, cols, rows) -> colour, seen from outside"""
    x0, y0, z0 = o; x1, y1, z1 = x0 + w, y0 + d, z0 + h; Q = []
    F = {"front": (w, h, lambda u, v: (x0 + u, y0, z1 - v)), "back": (w, h, lambda u, v: (x1 - u, y1, z1 - v)), "right": (d, h, lambda u, v: (x0, y1 - u, z1 - v)), "left": (d, h, lambda u, v: (x1, y0 + u, z1 - v)), "top": (w, d, lambda u, v: (x0 + u, y1 - v, z1)), "bottom": (w, d, lambda u, v: (x0 + u, y0 + v, z0))}
    for k, (a, b, g) in F.items():
        for i in range(int(a)):
            for j in range(int(b)):
                col = fn(k, i, j, int(a), int(b))
                if col is not None: Q.append(([tuple(t * p for t in g(*q)) for q in ((i, j + 1), (i + 1, j + 1), (i + 1, j), (i, j))], col))
    return Q
def noise(h, a=.08): return lambda *_: rgb(h, 1 + R.uniform(-a, a))
def empty(name, parent=None, at=(0, 0, 0), rot=(0, 0, 0)):
    o = bpy.data.objects.new(name, None); S.collection.objects.link(o); o.parent = parent; o.location = [x * P for x in at] if parent else at; o.rotation_euler = [math.radians(x) for x in rot]; return o

HERO = {"skin": "#f0b98a", "hair": "#5a3420", "top": "#ffb52e", "dark": "#c97f14", "leg": "#2b4a86", "shoe": "#f4f1ea"}
ECHO = {"skin": "#1c1430", "hair": "#120c22", "top": "#22183c", "dark": "#8b5cff", "leg": "#171029", "shoe": "#8b5cff"}
FACE_H = ["HHHHHHHH", "HHHHHHHH", "HBBSSBBH", "BBSSSSBB", "SWBSSBWS", "SWISSIWS", "SSSSSSSS", "SSMMMMSS"]
FACE_E = ["HHHHHHHH", "HHHHHHHH", "HHHHHHHH", "GGHHHHGG", "HGGHHGGH", "HHHHHHHH", "HGHGHGHG", "HHGHGHGH"]
def head(c, F, echo):
    K = {"H": c["hair"], "S": c["skin"], "B": "#2b160c", "W": "#ffffff", "I": "#1d6fd1", "M": "#5e2018", "T": "#ffffff", "G": "#c9a6ff"}
    def f(k, i, j, a, b):
        if k == "front": ch = F[j][i]; return rgb(K[ch], 1 if ch in "WGTI" else 1 + R.uniform(-.06, .06))
        if k in ("left", "right"): near = i if k == "left" else a - 1 - i; hair = j < 3 or (j < 5 and near > 3) or (j < 6 and near > 5); return rgb(c["hair"] if hair or echo else c["skin"], 1 + R.uniform(-.09, .09))
        return rgb(c["skin"] if k == "bottom" else c["hair"], 1 + R.uniform(-.1, .1))
    return f
def shirt(c, echo):
    def f(k, i, j, a, b):
        h = c["top"]
        if echo and ((k in ("front", "back") and (i in (0, a - 1) or j in (0, b - 1) or (3 < j < 8 and abs(i - 3.5) + abs(j - 5.5) < 2.2)))): h = c["dark"]
        if not echo and k in ("front", "back"):
            if j > 9 or (j in (6,) and 1 < i < 6): h = c["dark"]
            if k == "front" and j < 2 and i in (3, 4): h = "#7a4a08"
        return rgb(h, 1 + R.uniform(-.07, .07))
    return f
def arm(c, low, echo):
    def f(k, i, j, a, b):
        h = c["top"]
        if low and j >= b - 2 and not echo: h = c["skin"]
        if low and k == "bottom": h = c["skin"] if not echo else (c["dark"] if i in (0, 3) or j in (0, 3) else c["top"])
        if echo and low and j == b - 3: h = c["dark"]
        if not echo and low and j == b - 3: h = c["dark"]
        return rgb(h, 1 + R.uniform(-.07, .07))
    return f
def leg(c, low, echo): return lambda k, i, j, a, b: rgb(c["shoe"] if low and (j >= b - 2 or k == "bottom") else c["leg"], 1 + R.uniform(-.08, .08))
def fighter(name, c, F, at, turn, pose, scale=1.0, echo=False):
    """pose: lean, head, ra/re, la/le (shoulder, elbow), rl/rk, ll/lk (hip, knee)"""
    g = lambda k, d=(0, 0, 0): pose.get(k, d); r = empty(name, None, at, (0, 0, turn)); r.scale = (scale,) * 3; hip = empty("hip", r, (0, 0, 12), g("lean")); H = {}
    mesh("body", box(8, 12, 4, (-4, -2, 0), shirt(c, echo)), PLAIN, hip); hd = empty("head", hip, (0, 0, 12), g("head")); mesh("skull", box(8, 8, 8, (-4, -4, 0), head(c, F, echo)), PLAIN, hd)
    if echo: mesh("eyes", [([(x, y - .004, z) for x, y, z in q], col) for q, col in box(8, 8, 8, (-4, -4, 0), lambda k, i, j, a, b: rgb("#b98cff") if k == "front" and F[j][i] == "G" and j < 6 else None)], HOT, hd)
    else: mesh("band", box(9, 1, 9, (-4.5, -4.5, 5.4), noise("#e23b2e")), PLAIN, hd)
    for s, x in (("r", -6), ("l", 6)):
        a = empty(s + "a", hip, (x, 0, 10), g(s + "a")); mesh("up", box(4, 8, 4, (-2, -2, -6), arm(c, False, echo)), PLAIN, a); e = empty(s + "e", a, (0, 0, -5), g(s + "e")); mesh("fore", box(4, 6, 4, (-1.98, -1.98, -5), arm(c, True, echo), P * .995), PLAIN, e); H[s] = empty(s + "h", e, (0, 0, -4), g(s + "h"))
        l = empty(s + "l", hip, (x / 3, 0, 0), g(s + "l")); mesh("thigh", box(4, 7, 4, (-2, -2, -7), leg(c, False, echo)), PLAIN, l); k = empty(s + "k", l, (0, 0, -6), g(s + "k")); mesh("shin", box(4, 6, 4, (-1.98, -1.98, -6), leg(c, True, echo), P * .995), PLAIN, k)
    return H
SWORD = ["...o...", "..olo..", "..olo.."] + [".olmdo."] * 15 + ["o.omo.o", "ogggggo", "oogGgoo", "..oho..", "..oHo..", "..oho..", "..oHo..", "..ogo..", "...o..."]
def sword(parent, p=.088):
    K = {"o": "#0c3a52", "l": "#e6ffff", "m": "#5fe9f5", "d": "#1fb2cf", "g": "#ffc23a", "G": "#ff5a2e", "h": "#5b3517", "H": "#7d4c22"}; n = len(SWORD); Q, L = [], []
    for j, row in enumerate(SWORD):
        for i, ch in enumerate(row):
            if ch != ".": (L if ch in "lmd" else Q).extend(box(1, 1, 1.4 if ch != "o" else 1, (i - 3.5, -.7 if ch != "o" else -.5, n - 4 - j), (lambda col: lambda *_: col)(rgb(K[ch])), p))
    r = empty("sword"); mesh("blade", L, GLOW, r); mesh("hilt", Q, STEEL, r); return r
def mace(parent, p=.1):
    r = empty("mace"); mesh("rod", box(2, 17, 2, (-1, -1, -4), lambda k, i, j, a, b: rgb("#8a5a2b" if (j // 2) % 2 else "#5f3a18")), STEEL, r)
    def f(k, i, j, a, b):
        e = i in (0, a - 1) or j in (0, b - 1)
        if 2 < i < 6 and 2 < j < 6: return None
        return rgb("#3a3f52" if e else "#8d96b3" if (i + j) % 4 else "#c4ccdf", 1 + R.uniform(-.08, .08))
    mesh("block", box(9, 9, 9, (-4.5, -4.5, 12), f), STEEL, r)
    mesh("core", box(9, 9, 9, (-4.5, -4.5, 12), lambda k, i, j, a, b: rgb("#ff6a12" if (i, j) != (4, 4) else "#ffb03a") if 2 < i < 6 and 2 < j < 6 else None), HOT, r)
    for x in (-6, 4.4):
        mesh("stud", box(2, 3, 3, (x, -1.5, 15), noise("#59607a")), STEEL, r)
    mesh("cap", box(3, 2, 3, (-1.5, -1.5, 21), noise("#59607a")), STEEL, r); return r

B = 16  # one block of the ground is 16 pixels
def block(kind):
    C = {"stone": ["#6d6a80", "#5d5a70", "#7c7990"], "brick": ["#5a5570", "#4a4560", "#67627e"], "grass": ["#4f9a3c", "#458a35", "#5cab46"], "dirt": ["#7a5233", "#6a4629", "#8a5f3c"]}
    def f(k, i, j, a, b):
        g = kind
        if kind == "grass" and k != "top": g = "grass" if j < 3 + (i * 7 % 3) else "dirt"
        if kind == "brick" and (j % 8 == 7 or (i + (8 if (j // 8) % 2 else 0)) % 16 == 15): return rgb("#353048")
        return rgb(R.choice(C[g]))
    return f
def ground():
    Q = []
    for x in range(-9, 9):
        for y in range(-3, 11):
            k = "brick" if abs(x + .5) < 4 and y < 6 else "grass"; z = 0 if y < 7 else R.choice([0, 0, 1])
            if V != "A" and (x, y) in ((0, 0), (-1, 0)): continue
            Q += [q for q in box(B, B, B, (x * B, y * B, (z - 1) * B), block(k)) if q[0][0][2] > -.9 or z]
    mesh("ground", [q for q in Q], PLAIN)
def wall():
    Q = []
    for x in (-6, -4, 3, 5):
        for z in range(R.choice([3, 4]) if abs(x) > 4 else 2): Q += box(B, B, B, (x * B, 6 * B, z * B), block("brick"))
    mesh("pillars", Q, PLAIN)
    for x, z in ((-4, 2), (3, 2)):
        mesh("torch", box(2, 9, 2, ((x + .5) * B - 1, 6.5 * B, z * B), noise("#7d4c22")), PLAIN); mesh("fire", box(4, 4, 4, ((x + .5) * B - 2, 6.5 * B - 1, z * B + 9), noise("#ffa53a", .15)), HOT); light("POINT", ((x + .5) * B * P, 6.3 * B * P, z * B * P + 1.4), "#ff9a3a", 260, .3)
    Q = []
    for x in range(-22, 22):
        h = int(3 + 2.5 * math.sin(x * .55) + 2 * math.sin(x * 1.3 + 1)); 
        for z in range(max(1, h)): Q += box(1, 1, 1, (x, 0, z), noise("#3b2a63", .12), 1.6)
    mesh("hills", Q, PLAIN, None, (0, 30, 0))
def light(kind, at, col, e, size=1.0, aim=None):
    d = bpy.data.lights.new("l", kind); d.energy = e; d.color = lin(rgb(col)); 
    if kind == "AREA": d.size = size
    elif kind != "SUN": d.shadow_soft_size = size
    o = bpy.data.objects.new("l", d); S.collection.objects.link(o); o.location = at
    if aim: o.rotation_euler = (Vector(aim) - Vector(at)).to_track_quat("-Z", "Y").to_euler()
def sky():
    w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; T = w.node_tree; b = T.nodes["Background"]; b.inputs[1].default_value = .55
    c, s, r = (T.nodes.new(n) for n in ("ShaderNodeTexCoord", "ShaderNodeSeparateXYZ", "ShaderNodeValToRGB")); T.links.new(c.outputs["Generated"], s.inputs[0]); T.links.new(s.outputs[2], r.inputs[0]); T.links.new(r.outputs[0], b.inputs[0])
    E = r.color_ramp.elements; E[0].position = 0; E[0].color = lin(rgb("#ff9a4a")) + [1]; E[1].position = .75; E[1].color = lin(rgb("#1a1250")) + [1]
    for p, h in ((.13, "#f0567a"), (.33, "#7a35b8")): e = E.new(p); e.color = lin(rgb(h)) + [1]
    mesh("sun", box(10, 10, 1, (-5, 0, 0), lambda k, *_: rgb("#ffd98a")), GLOW, None, (SUN[0], 45, SUN[1]))
def sparks(at, n, cols, spread, size=(.03, .11), m=HOT):
    for _ in range(n):
        d = Vector((R.gauss(0, 1), R.gauss(0, .6), R.gauss(0, 1))).normalized() * spread * R.random() ** .6; s = R.uniform(*size) / P; col = rgb(R.choice(cols))
        mesh("s", box(1, 1, 1, (-.5, -.5, -.5), (lambda c: lambda *_: c)(col), s * P), m, None, Vector(at) + d, [R.uniform(0, 90) for _ in range(3)])
def rubble(at, n, spread, up):
    for _ in range(n):
        a = R.uniform(0, 6.28); r = spread * R.uniform(.4, 1); s = R.choice([3, 4, 5, 6]); mesh("rub", box(s, s, s, (-s / 2,) * 3, block(R.choice(["brick", "stone", "grass"]))), PLAIN, None, (at[0] + r * math.cos(a), at[1] + r * math.sin(a) * .6, at[2] + R.uniform(.1, up)), [R.uniform(0, 90) for _ in range(3)])

def hold(w, hand, d, roll=0):
    """weapon in the hand: its long side goes to d, its flat side looks at the camera"""
    from mathutils import Matrix
    bpy.context.view_layer.update(); at = hand.matrix_world.translation; z = Vector(d).normalized(); y = -(Vector(cam) - at); y = (y - z * y.dot(z)).normalized(); x = y.cross(z)
    w.matrix_world = Matrix.Translation(at) @ Matrix((x, y, z)).transposed().to_4x4() @ Matrix.Rotation(math.radians(roll), 4, "Z")
SUN = {"A": (4, 9), "B": (0, 8.5), "C": (0, 8)}[V]
if V == "A":      # the shadow drops from the sky, the hero waits with the sword
    cam, aim, lens = (.1, -8.2, 1.3), (.1, 0, 3.25), 33
    h = fighter("ember", HERO, FACE_H, (-2.0, -.6, .1), 16, {"lean": (8, 0, 0), "head": (-8, 0, 6), "ra": (-58, 0, -34), "re": (-46, 0, 0), "la": (-20, 0, 26), "le": (-70, 0, 0), "rl": (-34, 0, 0), "rk": (36, 0, 0), "ll": (28, 0, 0), "lk": (14, 0, 0)}, 1.12); hold(sword(None, .1), h["r"], (-.38, -.1, .92))
    e = fighter("echo", ECHO, FACE_E, (2.1, .9, .95), -20, {"lean": (22, 0, 0), "head": (2, 0, 0), "ra": (-140, 0, 26), "re": (-20, 0, 0), "la": (30, 0, 24), "le": (-50, 0, 0), "rl": (-74, 0, 0), "rk": (88, 0, 0), "ll": (22, 0, 0), "lk": (62, 0, 0)}, 1.16, True); hold(mace(None, .12), e["r"], (-.92, -.3, .22), 12)
    sparks((-.2, 0, 3.6), 34, ["#ff7a1f", "#ffc23a"], 1.8); rubble((2.1, .8, 0), 14, 1.9, 1.1)
else:             # sword against mace in the middle. B is the same fight from close by
    cam, aim, lens = ((0, -8.6, 1.7), (0, 0, 3.3), 34) if V == "C" else ((0, -7.4, 2.2), (0, 0, 3.32), 36)
    h = fighter("ember", HERO, FACE_H, (-2.35, -.2, 0), 44, {"lean": (14, 0, 0), "head": (-12, 0, -26), "ra": (-50, 0, 34), "re": (-34, 0, 0), "la": (-50, 0, -14), "le": (-66, 0, 0), "rl": (-46, 0, 0), "rk": (44, 0, 0), "ll": (34, 0, 0), "lk": (14, 0, 0)}, 1.16); hold(sword(None, .1), h["r"], (.78, -.05, .62))
    e = fighter("echo", ECHO, FACE_E, (2.45, .1, .28), -42, {"lean": (20, 0, 0), "head": (-12, 0, 24), "ra": (-122, 0, -4), "re": (-14, 0, 0), "la": (-52, 0, -10), "le": (-62, 0, 0), "rl": (-66, 0, 0), "rk": (80, 0, 0), "ll": (30, 0, 0), "lk": (50, 0, 0)}, 1.2, True); hold(mace(None, .118), e["r"], (-.8, -.35, .5), 14)
    sparks((-.1, -.7, 3.4), 60, ["#fff3c4", "#ffc23a", "#5fe9f5", "#ff7a1f"], 1.7); rubble((0, .5, 0), 16, 2.1, 1.0); light("POINT", (0, -.9, 3.3), "#fff0c0", 260, .4)
ground(); wall(); sky()
light("AREA", (-5, -7, 6.5), "#ffd9a0", 640, 3, (-1.5, 0, 2)); light("AREA", (6, 4, 6), "#9a5cff", 950, 3, (1.5, 0, 2.6)); light("AREA", (-6, 5, 5), "#ff7a4a", 900, 3, (-1.5, 0, 2)); light("AREA", (4, -8, 4), "#8aa0ff", 420, 4, (2, 0, 3))
c = bpy.data.cameras.new("c"); c.lens = lens; o = bpy.data.objects.new("c", c); S.collection.objects.link(o); o.location = cam; o.rotation_euler = (Vector(aim) - Vector(cam)).to_track_quat("-Z", "Y").to_euler(); S.camera = o
S.render.engine = "BLENDER_EEVEE"; S.eevee.taa_render_samples = N; S.render.resolution_x = W; S.render.resolution_y = W * 9 // 16; S.render.resolution_percentage = 100; S.view_settings.view_transform = "Standard"; S.render.image_settings.file_format = "PNG"; S.render.filepath = OUT
bpy.ops.render.render(write_still=True); print("DONE", OUT)
