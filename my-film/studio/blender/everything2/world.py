"""Places, things, marks and extra fields of "What If Your Body Adapted to Everything That Hurt You?". FINISHED: animators use it and do not change it (every change here draws all scenes again).
PLACES   lake under kitchen attic garden gymhall fire school city shopwin clinic medals yard porch birch      (coordinates: text under every place)
THINGS   cup pot spoon bucket book fridge broom dodgeball bike snowball bowl sandwich umbrella phone paper slab hat glove cap plate fork bread apple stool crane roof tile_ pencil
         notebook: nbclosed  nbfront (THINGS THAT CAN'T HURT YOU)  nbback (THINGS HE CAN'T FEEL, 1. Warm)  nbfull (the whole second list)  nbblank  nbdry (hangs, blue blot).   A number behind a name makes a copy: umbrella1, umbrella2
         an open notebook lies flat in its own axes: x = up on the page, y = left, z = out of the paper. In both hands: NB in shots.py
FIELDS   lay={thing: [(s, (x, y, z, rx, ry, rz)), ...]}     a thing at a free place, turns in degrees, moves softly from key to key
         show=("name",) shows parts of a place that are hidden by default     without=("name",) hides parts     swap=[(s, "old", "new")]  from second s the new part instead of the old one
         glove={"Y": 0 | 1 | keys}  Y wears it without this field; children B C D only with it      hatoff={"J": 1}   nocap={"G": 1}
         ache=keys 0..1   the scar shines (Y, YK)      fingers={"Y": "open" | "grip", "J": ...}  real fingers on the right hand      wrap={"Y": 1}  blanket      bees={"YK": 1}      frost=keys 0..1  frost climbs his right arm
         ice="whole" | "O" | "B" | "C" | "D" | "all" | "six" or keys [(s, "O"), (1.2, "B")]     lake: which holes are open      crack=keys 0..1   lake: the black crack from Juno to him
         lid=keys 0..1   under: a slab closes the hole A       fire=keys 0..1   kitchen: the stove      clock=hours or keys   kitchen      pane="day" | "dusk" | "night" | "cold" | "spring"
         roofdown=keys 0..1   fire: the roof falls in          screen=keys 0..1   the phone is lit (GRANDPA)      swing=keys 0..1   garden: how much the swing moves     swinglow=1 X-ray etc. are always lit
FX       breath(who, every)  steam(at)  smoke(at)  flames(at, w, n)  splash(at)  bubbles(at, n)  drift(n, still=s)  panefall(kind="snow"|"rain")  heap(at)  beside those of stick_fx.py"""
import math, os, random
import bpy, bmesh, numpy as np
from mathutils import Matrix, Vector
from mathutils.geometry import tessellate_polygon
from toonrig import clamp, lin, mix, ss
import cinema, stick_build, stick_people as SP, stick_places as PL, stick_looks, stick_fx
from stick_places import *
from stick_build import *
from stick_looks import mood
from stick_fx import BALL, Fx
HAND = "C:/Windows/Fonts/segoeprb.ttf"
AMBER, SCARF, SEA, RED, SLATE = "#ffbf47", "#f2551d", "#2fbfa0", "#e0282c", "#6f86b8"

# ------------------------------------------------------------------ light
LOOKS = dict(
    lakeeve=mood("cold", low="#c3cbdc", high="#5f7396", sky=.80, sun=.9, suncol="#c8d8f6", dir=(.35, .5, -.6), key=60, keycol="#c4d2ee", rimc="#ffffff", rimk=45, rim=.5, fog="#aab6cc", fogat=9., foglen=34., fogk=.85, mist=.25, flat=.80, tint="#f2f4ff", exp=.0),
    lakelow=mood("cold", low="#9fabc4", high="#43557a", sky=.72, sun=.6, suncol="#b8ccf4", dir=(.35, .5, -.6), key=58, keycol="#b4c6ea", rimc="#f4f8ff", rimk=60, rim=.6, fog="#8b99b6", fogat=7., foglen=26., fogk=.9, mist=.35, flat=.76, tint="#eef2ff", exp=.05),
    lakesix=mood("day", low="#e8f2fa", high="#6aa4dc", sky=.85, sun=2.8, suncol="#fff2d8", key=40, fog="#cfe0ee", fogat=14., foglen=60., flat=.95, exp=-.15),
    lakedusk=mood("cold", low="#c08a96", high="#27325e", sky=.75, stars=.12, sun=.5, suncol="#a8bcf8", dir=(.35, .5, -.6), key=70, keycol="#a8b6e4", rimc="#ffd6c0", rimk=60, rim=.7, fog="#6f6a90", fogat=8., foglen=30., fogk=.85, mist=.25, flat=.74, tint="#f6eef6", exp=.15),
    underlight=mood("lamp", low="#0e2c40", high="#2a6680", sky=.9, stars=0., sun=0., key=52, keycol="#6fa8cc", rimc="#c8f0ff", rimk=90, rim=.9, fog="#0b2738", fogat=3.0, foglen=8., fogk=.94, mist=0., lamps=1., flat=.92, tint="#e6f2f4", exp=.55),
    underdark=mood("lamp", low="#050f18", high="#0c2434", sky=.7, stars=0., sun=0., key=30, keycol="#5a88b0", rimc="#8fc8e8", rimk=80, rim=.8, fog="#04101a", fogat=2.2, foglen=6., fogk=.95, mist=0., lamps=.8, flat=.74, tint="#e0eaf0", exp=.6),
    undergrip=mood("lamp", low="#071620", high="#0e2838", sky=.7, stars=0., sun=0., key=46, keycol="#c8b498", rimc="#ffdca0", rimk=80, rim=.8, fog="#05131e", fogat=2.4, foglen=6., fogk=.95, mist=0., lamps=.8, flat=.62, tint="#f4ecdc", exp=.6),
    kitmorn=mood("lamp", low="#8a8478", high="#5a6076", sky=1.2, key=115, keycol="#d8d0c4", rimc="#ffd9a0", rimk=60, rim=.6, fog="#4a4248", fogk=.2, lamps=1.0, flat=.76, tint="#fff4e4", exp=.75),
    kitwarm=mood("lamp", low="#54424a", high="#2c2a44", sky=1.1, key=100, keycol="#d0b4b0", rimc="#ffb86a", rimk=90, rim=.85, fog="#2c2230", fogk=.25, lamps=1.0, flat=.70, tint="#fff0da", exp=.95),
    kitthin=mood("lamp", low="#4a4c60", high="#2a3048", sky=1.1, key=92, keycol="#b8b8cc", rimc="#ffd0a0", rimk=70, rim=.75, fog="#2a2c40", fogk=.3, lamps=.9, flat=.64, tint="#f6f0ec", exp=.9),
    kitnight=mood("lamp", low="#22325a", high="#101832", sky=.9, key=52, keycol="#7f98e4", rimc="#a8c4ff", rimk=75, rim=.85, fog="#141e3c", fogk=.35, lamps=.9, flat=.50, tint="#dfe6ff", exp=.95),
    kitcold=mood("lamp", low="#c8ccd2", high="#8f9cb4", sky=1.1, key=105, keycol="#e4ecf6", rimc="#ffffff", rimk=45, rim=.5, fog="#8890a0", fogk=.2, lamps=1.0, flat=.82, tint="#fbfbff", exp=.55),
    kitwinter=mood("lamp", low="#4c5878", high="#2a3452", sky=1.1, key=80, keycol="#b0b8dc", rimc="#ffc07a", rimk=85, rim=.85, fog="#28304a", fogk=.3, lamps=.9, flat=.64, tint="#fbf0e4", exp=.95),
    kitspring=mood("lamp", low="#a8a48c", high="#7488a0", sky=1.2, key=110, keycol="#f0e4cc", rimc="#ffe0a4", rimk=60, rim=.6, fog="#5c5850", fogk=.15, lamps=1.0, flat=.82, tint="#fff6e6", exp=.65),
    atticnight=mood("lamp", low="#26366a", high="#121a3a", sky=1.0, key=58, keycol="#8ca4f0", rimc="#b4ccff", rimk=80, rim=.85, fog="#182248", fogk=.35, lamps=1., flat=.54, tint="#e2e8ff", exp=.95),
    atticday=mood("lamp", low="#988e80", high="#64708c", sky=1.2, key=115, keycol="#e0d8c8", rimc="#ffe0b0", rimk=50, rim=.5, fog="#504a50", fogk=.2, lamps=1., flat=.80, tint="#fff6e8", exp=.65),
    summer=mood("day", low="#dcecc8", high="#6aa8d8", sun=3.2, suncol="#ffe8b8", fog="#b8d4c0", flat=.95, exp=-.10),
    white=mood("cold", low="#dfe6ee", high="#9fb2c8", sky=.95, sun=1.2, suncol="#f0f4ff", dir=(-.4, .5, -.8), key=50, fog="#ccd6e2", fogat=8., foglen=36., fogk=.75, mist=.1, flat=.86, exp=-.05),
    hallday=mood("cold", low="#b8b6a8", high="#8a94a0", sky=.95, key=100, keycol="#f0ead8", fog="#8c8c84", fogk=.3, lamps=1., flat=.84, tint="#fffaf0", exp=.35),
    burning=mood("ember", low="#54231a", high="#160a18", key=80, keycol="#c08a90", rimc="#ff9a4a", rimk=170, fog="#4a2020", fogat=9., foglen=34., lamps=1., flat=.62, exp=.55),
    schoolstorm=mood("storm", low="#66707e", high="#232c3c", key=110, flat=.62, fogat=9., foglen=40., fogk=.8, tint="#eef0f4", exp=.75),
    citysun=mood("day", low="#ffe2b8", high="#6f9ccc", sun=3.0, suncol="#ffe0b0", dir=(-.6, .45, -.6), fog="#d8c4b0", fogat=14., foglen=60., flat=.92, exp=-.05),
    shopnight=mood("night", low="#2c3660", high="#0e1430", key=95, keycol="#9fb4ee", rimc="#9fd8ff", rimk=110, rim=.9, fog="#26305a", fogat=7., foglen=26., lamps=1., flat=.60, tint="#eaf0ff", exp=.85),
    clinicblue=mood("lamp", low="#3c5264", high="#1c2c3c", key=78, keycol="#a8c4d8", rimc="#c4ecff", rimk=110, rim=.9, fog="#1c2c3c", fogk=.35, lamps=1., flat=.60, tint="#eaf4fa", exp=.85),
    medalroom=mood("lamp", low="#3a3c58", high="#1c2038", key=78, keycol="#a8b0d4", rimc="#bcd4ff", rimk=80, rim=.8, fog="#1e2238", fogk=.35, lamps=1., flat=.60, tint="#f0f0fa", exp=.9),
    yardgrey=mood("cold", low="#d4dae2", high="#94a4b8", sky=.90, sun=.7, key=60, fog="#bcc6d2", fogat=7., foglen=28., fogk=.85, mist=.2, flat=.80, exp=.0),
    porchnight=mood("night", low="#34426e", high="#121a3a", sky=1.2, sun=.5, key=66, keycol="#92a8e8", rimc="#ffd49a", rimk=95, rim=.9, fog="#2c3a66", fogat=6., foglen=22., fogk=.85, mist=.25, lamps=1., flat=.58, tint="#f2ecf4", exp=.85),
    porchmorn=mood("cold", low="#e0d4d0", high="#94a8c4", sky=.90, sun=1.0, suncol="#ffe8d0", dir=(-.7, .4, -.4), key=60, fog="#c8ccd8", fogat=8., foglen=30., fogk=.8, lamps=.1, flat=.84, exp=.0),
    birchdusk=mood("cold", low="#ccc6d4", high="#7484a8", sky=.85, sun=.8, suncol="#ffd8c0", dir=(.7, .4, -.35), key=58, rimc="#ffe8d8", rimk=50, rim=.5, fog="#b4b4c8", fogat=6., foglen=22., fogk=.85, mist=.2, flat=.78, tint="#fbf6fa", exp=.05))
stick_looks.DEFAULT.update(lake="lakeeve", under="underdark", kitchen="kitwarm", attic="atticnight", garden="summer", gymhall="hallday", fire="burning", school="schoolstorm", city="citysun", shopwin="shopnight", clinic="clinicblue", medals="medalroom", yard="yardgrey", porch="porchnight", birch="birchdusk")
GRADE = ("#8c9cc8", "#fff0dc", 1.0, .96)
HIDDEN, DAYPANE = {}, dict(kitmorn="day", kitwarm="dusk", kitthin="dusk", kitnight="night", kitcold="cold", kitwinter="winter", kitspring="spring")

# ------------------------------------------------------------------ helpers for building
def put(g, P, F, col, kind="plain", a=0., smooth=True, out=True):
    P = np.asarray(P, float); I = np.array([i for f in F for i in f], np.int32); T_ = np.array([len(f) for f in F], np.int32); N = normals(P, I, T_)
    if out and ((P - P.mean(0)) * N).sum() < 0: F = [f[::-1] for f in F]; I = np.array([i for f in F for i in f], np.int32); N = -N
    C = np.tile(np.array(rgb(col, a)), (len(P), 1)); return g.put(P, N, I, T_, C, kind, smooth)
def moved(g, n0, M):
    A = np.array(M); R = A[:3, :3]
    for i in range(n0, len(g.P)): g.P[i] = g.P[i] @ R.T + A[:3, 3]; g.N[i] = g.N[i] @ R.T
def part(name, f, ink=.008): g = Big(); f(g); return g.make(name, ink=ink)
def hidden(place_, *names): HIDDEN.setdefault(place_, set()).update(names)
def lettermesh(t, size, depth=.0008, font=None, align="LEFT"):
    c = bpy.data.curves.new("w", "FONT"); font and os.path.exists(font) and setattr(c, "font", bpy.data.fonts.load(font, check_existing=True)); c.body = t; c.size = size; c.align_x = align; c.align_y = "CENTER"; c.extrude = depth; c.resolution_u = 3; o = bpy.data.objects.new("w", c); bpy.context.scene.collection.objects.link(o); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); return me
def letters(g, t, size, M, col, kind="glow", a=0., font=HAND, align="LEFT", depth=.0008):
    """words inside a thing: x of the letters = to the right, y = up, M puts them where they belong"""
    me = lettermesh(t, size, depth, font, align); P = np.array([tuple(M @ v.co) for v in me.vertices]).reshape(-1, 3); F = [tuple(p.vertices) for p in me.polygons]; bpy.data.meshes.remove(me); len(P) and put(g, P, F, col, kind, a, False, False)
PAGE = Matrix(((0, 1, 0, 0), (-1, 0, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)))      # letters lie on a page: right = -y, up = +x
def tree(g, x, y, h, R, c="#4b4046", snow=None, r=.13, n=11):
    g.rod((x, y, -.1), (x + .06 * h * .2, y, h * .62), r, c, "woodz", r2=r * .55)
    for i in range(n):
        a = R.uniform(0, 6.28); z = h * (.32 + .30 * i / n); p = Vector((x + math.cos(a) * h * .30, y + math.sin(a) * h * .22, z + h * R.uniform(.20, .38))); q = Vector((x + .012 * h, y, z)); g.rod(q, p, r * .32, c, "woodz", r2=.012, nu=6)
        for _ in range(2): b = q.lerp(p, R.uniform(.45, .8)); g.rod(b, b + Vector((R.uniform(-.5, .5), R.uniform(-.3, .3), R.uniform(.1, .5))) * h * .16, .012, c, "woodz", r2=.004, nu=5)
        snow and g.ball(h * .035, q.lerp(p, .75) + Vector((0, 0, .03)), snow, "snow", (2.2, 1.2, .6), nu=8)
def house(g, x, y, w, h, c, R, d=4., lit=.5, snow=True):
    g.box((w, d, h), (x, y + d / 2, h / 2), c, "stone", .03); put(g, [(x - w / 2 - .2, y - .25, h), (x + w / 2 + .2, y - .25, h), (x + w / 2 + .2, y + d, h), (x - w / 2 - .2, y + d, h), (x - w / 2, y + d / 2, h + w * .32), (x + w / 2, y + d / 2, h + w * .32)], [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5), (3, 2, 1, 0)], "#e6ecf4" if snow else "#5a3a38", "snow" if snow else "stone", smooth=False)
    for i in range(max(1, int(w / 1.3))):
        for j in range(max(1, int(h / 1.7))): on_ = R.random() < lit; g.box((.55, .06, .75), (x - w / 2 + (i + .5) * w / max(1, int(w / 1.3)), y - .02, 1.1 + 1.6 * j), "#ffcf8a" if on_ else "#28324c", "glow" if on_ else "plain", .01, n=1, a=1.6 if on_ else 0)
def snowland(g, x, y, f=None, n=(90, 50), c="#e6edf6"): g.land(x, y, f or (lambda X, Y: .05 * np.sin(X * .9 + Y * .6) * np.sin(Y * 1.1) - .05), c, "snow", n)
def streetlamp(x, y, e=420, h=3.2):
    g = Big(); g.on((.30, .30, .26), x, y, 0, "#232634", "metal", r=.05); g.rod((x, y, .2), (x, y, h), .045, "#232634", "metal", r2=.035); g.rod((x, y, h), (x, y, h + .16), .20, "#232634", "metal", r2=.05); g.ball(.12, (x, y, h - .06), "#ffe0a4", "glow", a=9.); g.make("post"); glow((x, y - .15, h - .06), .9, "#ffd39a", .45); shaft((x, y + .1, h - .1), (x, y + .1, .05), .4, 2.4, "#ffd39a", .13); lamp("SPOT", (x, y - .1, h - .15), e, "#ffc987", (x, y - .3, 0), .5, 125)

# ------------------------------------------------------------------ 1 the lake
HOLES = dict(O=(-5.6, .2, .85, .72, 3), B=(-3.5, 1.7, .72, .62, 5), C=(-2.0, -1.5, .78, .62, 8), D=(-1.0, 2.6, .74, .66, 11), A=(0, 0, 1.10, .95, 14), E=(3.0, 1.5, .70, .60, 17))
CLEAR = (.15, -3.55, 1.75, .62, 23)                    # the window of clear ice near the camera
STATES = dict(whole="", O="O", B="OB", C="OBC", D="OBCD", all="OBCDAE", six="A")
def ragged(cx, cy, rx, ry, seed, n=17, rough=.16): R = random.Random(seed); return [(cx + math.cos(2 * PI * i / n) * rx * (1 + R.uniform(-rough, rough)), cy + math.sin(2 * PI * i / n) * ry * (1 + R.uniform(-rough, rough))) for i in range(n)]
def plate(g, rect, polys, z, col, kind, a=0., down=False):
    x0, x1, y0, y1 = rect; L = [[Vector((x0, y0, 0)), Vector((x1, y0, 0)), Vector((x1, y1, 0)), Vector((x0, y1, 0))]] + [[Vector((x, y, 0)) for x, y in p] for p in polys]; P = [(v.x, v.y, z) for q in L for v in q]; F = []
    for t in tessellate_polygon(L): p = [P[i] for i in t]; s_ = (p[1][0] - p[0][0]) * (p[2][1] - p[0][1]) - (p[1][1] - p[0][1]) * (p[2][0] - p[0][0]); F.append(tuple(t) if (s_ > 0) != down else tuple(t)[::-1])
    put(g, P, F, col, kind, a, False, False)
def clearice():
    m = bpy.data.materials.new("clearice"); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; b = n["Principled BSDF"]; n.remove(b); t = n.new("ShaderNodeBsdfTransparent"); t.inputs[0].default_value = (.80, .93, 1, 1); q = n.new("ShaderNodeBsdfGlossy"); q.inputs["Roughness"].default_value = .12; q.inputs[0].default_value = (.8, .9, 1, 1); f = n.new("ShaderNodeFresnel"); f.inputs[0].default_value = 1.18; x = n.new("ShaderNodeMixShader"); l.new(f.outputs[0], x.inputs[0]); l.new(t.outputs[0], x.inputs[1]); l.new(q.outputs[0], x.inputs[2]); l.new(x.outputs[0], n["Material Output"].inputs[0]); m.surface_render_method = "BLENDED"; return m
@place("lake")
def lake():
    """the frozen lake, ice z 0, water z -.16. Holes (x, y): O where Juno sat (-5.6, .2), B (-3.5, 1.7), C (-2, -1.5), D (-1, 2.6), A where he stands at the end (0, 0) radius 1.05, E (3, 1.5). Window of clear ice near the camera: x -1.5 .. 1.8, y -4.1 .. -3.0, only what is above z -.16 is seen in it.
    Shore on the left at x -13, deep water on the right. Field ice says which holes are open"""
    R = random.Random(5); W = ragged(*CLEAR, n=26, rough=.10)
    for nm, hs in STATES.items():
        g = Big(); P = [ragged(*HOLES[k]) for k in hs]; plate(g, (-15, 45, -16, 48), P + [W], 0., "#d3deed", "snow")
        for k, p in list(zip(hs, P)) + [("W", W)]:
            n = len(p); cx, cy = (HOLES[k] if k != "W" else CLEAR)[:2]; put(g, [(x, y, z) for z in (.0, -.20) for x, y in p], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], "#8fc4e2", "plain", .05, False, False)
            if k == "W": continue
            put(g, [(cx + (x - cx) * q, cy + (y - cy) * q, z) for q, z in ((1., .003), (1.10, .004)) for x, y in p], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)][::-1], "#f4f9ff", "plain", .08, False, False); S = random.Random(ord(k))
            for i in range(7):   # cracks run away from the hole
                a = 2 * PI * i / 7 + S.uniform(-.3, .3); q = Vector((cx + math.cos(a) * HOLES[k][2] * .95, cy + math.sin(a) * HOLES[k][3] * .95, .005)); w = .020
                for j in range(4): a += S.uniform(-.5, .5); e = q + Vector((math.cos(a), math.sin(a), 0)) * S.uniform(.16, .40); o_ = Vector((-math.sin(a), math.cos(a), 0)); w1 = w * .6; put(g, [q + o_ * w, q - o_ * w, e - o_ * w1, e + o_ * w1], [(0, 1, 2, 3)], "#4a6c94", "plain", 0, False, False); q, w = e, w1
            for i in range(5):   # floating pieces and pieces on the edge
                a = S.uniform(0, 6.28); u = (.62 if i < 2 else 1.22); r = S.uniform(.10, .20); g.box((r * 2, r * 1.4, .07), (cx + math.cos(a) * HOLES[k][2] * u, cy + math.sin(a) * HOLES[k][3] * u, -.13 if i < 2 else .05), "#c4e2f2", "plain", .02, rz=S.uniform(0, 3), rot=None if i < 2 else RZ(S.uniform(0, 3)) @ RX(S.uniform(-.25, .25)), n=1)
        g.make("ice_" + nm, ink=0); hidden("lake", "ice_" + nm)
    g = Big(); g.box((62, 66, .02), (15, 16, -.17), "#050d16", "water", .001, n=1); g.make("water", ink=0)
    g = Big(); plate(g, (-1.9, 2.2, -4.3, -2.8), [], -.030, "#bfe4f6", "plain"); o = g.make("clear", ink=0); o.data.materials.clear(); o.data.materials.append(clearice()); o.visible_shadow = False
    g = Big(); S = random.Random(4)
    for i in range(9): q = Vector((S.uniform(-1.5, 1.7), S.uniform(-3.95, -3.15), -.026)); a = S.uniform(-.5, .5); e = q + Vector((math.cos(a), math.sin(a) * .6, 0)) * S.uniform(.25, .7); o_ = Vector((0, .006, 0)); put(g, [q + o_, q - o_, e - o_ * .3, e + o_ * .3], [(0, 1, 2, 3)], "#eaf6ff", "plain", .1, False, False)
    [g.ball(S.uniform(.008, .020), (S.uniform(-1.5, 1.7), S.uniform(-3.95, -3.15), -.045), "#d8ecf8", "plain", nu=8) for _ in range(26)]; g.make("clearmarks", ink=0)
    g = Big(); hs = [(*HOLES[k][:2], 1.8) for k in HOLES] + [(.15, -3.55, 2.3), (-5.6, -.2, 2)]
    for i in range(110):
        x, y = R.uniform(-13, 26), R.uniform(-7, 26)
        if any(math.hypot(x - a, (y - b) * 1.2) < c for a, b, c in hs) or (abs(y) < .9 and -14 < x < 0): continue
        g.rock((R.uniform(1.2, 3.6), R.uniform(.5, 1.3), R.uniform(.06, .14)), (x, y, .0), "#eef3fa", "snow", seed=i, nu=14, rough=.3, edgy=0)
    g.make("drifts", ink=0)
    g = Big(); g.land((-30, -12.2), (-18, 40), lambda X, Y: .02 + 1.3 * np.clip((-13 - X + .5 * np.sin(Y)) / 5, 0, 1) ** .8 - .15 * (X > -12.8), "#e8eef6", "snow", (40, 60)); g.land((-40, 60), (30, 60), lambda X, Y: 3.2 * np.clip((Y - 31) / 14, 0, 1) * (1 + .3 * np.sin(X * .21) + .15 * np.sin(X * .6)) - .1, "#c4cede", "snow", (90, 20)); g.make("shore", ink=0)
    g = Big(); [tree(g, x, y, h, R, "#5a5664", "#eef3fa", r=.11) for x, y, h in ((-14.2, 2.5, 5), (-15.5, 5, 6), (-14.8, -2.4, 5.4), (-17, .5, 6.5), (-14.6, 9, 5.5), (-16, 13, 6))]; g.make("trees", ink=0)
    g = Big()
    for i in range(70): x = -38 + 1.3 * i + R.uniform(-.4, .4); h = R.uniform(2.6, 5.2); g.rod((x, 33 + R.uniform(-1, 2), .2), (x, 33, h), R.uniform(.6, 1.), vary("#55647c", .12), "leaf", r2=.02, nu=7)
    g.make("forest", ink=0); haze(22, "#c4cede", .30, (-40, 60), (0, 5)); WIND["lake"] = (.35, 0)
    g = Big(); Q = [(-5.6, .2), (-6.3, .05), (-6.9, .35), (-7.6, .02), (-8.3, .28), (-8.9, -.06), (-9.6, .15), (-10.3, -.05)]; Q = [Vector((x, y, .008)) for x, y in Q]
    for a, b in zip(Q, Q[1:]): d = (b - a).normalized(); o_ = Vector((-d.y, d.x, 0)); w = .075; put(g, [a + o_ * w, a - o_ * w, b - o_ * w, b + o_ * w], [(0, 1, 2, 3)], "#0a1626", "plain", 0, False, False); c = b + Vector((.25, .5 * (1 if a.y < b.y else -1), 0)); put(g, [b + d * .02 + o_ * .02, b - o_ * .02, c], [(0, 1, 2)], "#0a1626", "plain", 0, False, False)
    pivot(g.make("crackline", ink=0), (-5.6, .2, 0)); hidden("lake", "crackline"); SPOTS["lake"] = dict(A=(0, 0), O=(-5.6, .2))

# ------------------------------------------------------------------ 2 under the ice
PL.NOFLOOR.add("under"); CEIL = 3.0
@place("under")
def under():
    """the water under the lake. The ice is a ceiling at z 3. Bright holes with columns of light: B (-3.5, 1.7), A (0, 0), E (3, 1.5); to the right of x 5 it is dark. People hang free, height with z=. Bottom at z -4"""
    g = Big(); hs = [ragged(HOLES[k][0], HOLES[k][1], HOLES[k][2], HOLES[k][3], HOLES[k][4]) for k in "BAE"]; plate(g, (-26, 40, -22, 26), hs, CEIL, "#17384e", "glow", .50, True)
    for p in hs: n = len(p); put(g, [(x, y, z) for z in (CEIL, CEIL + .22) for x, y in p], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], "#a4dcf4", "glow", .8, False, False)
    g.make("ceiling", ink=0); g = Big(); R = random.Random(9)
    for i in range(60): g.rock((R.uniform(.8, 2.6), R.uniform(.6, 1.6), R.uniform(.10, .30)), (R.uniform(-14, 22), R.uniform(-6, 14), CEIL), "#2a5872", "glow", seed=i, nu=12, rough=.3, edgy=.3)
    g.make("bumps", ink=0)
    for k, e in zip("BAE", (.75, 1., .8)):
        x, y = HOLES[k][:2]; r = HOLES[k][2]; g = Big(); g.rod((x, y, CEIL + .23), (x, y, CEIL + .25), r * 1.25, "#dcf4ff", "glow", nu=24, a_=2.4 * e); g.make("light" + k, ink=0); shaft((x, y, CEIL + .1), (x - .5, y, -3.6), r * .85, r * 1.5, "#bfeaff", .30 * e); shaft((x, y + .1, CEIL + .1), (x - .3, y + .1, -2.4), r * .45, r * .7, "#e4f8ff", .22 * e); glow((x, y - .2, CEIL + .05), r * 1.7, "#c4ecff", .40 * e); lamp("SPOT", (x, y, CEIL + .2), 620 * e, "#c8eeff", (x - .3, y, -2), .8, 58)
    g = Big(); g.land((-20, 34), (-10, 20), lambda X, Y: -4.2 + .5 * np.sin(X * .7) * np.sin(Y * .8), "#0a1a24", "earth", (60, 40)); g.make("bottom", ink=0)
    g = Big(); g.box((2.7, 2.3, .16), (0, 0, 0), "#23495e", "glow", .04, a=.45, n=1); o = g.make("lidslab", ink=0); hidden("under", "lidslab"); WIND["under"] = (1.3, 0)

# ------------------------------------------------------------------ 3 the kitchen
STOVE = (1.70, .55, .72); CLOCK = (-1.10, 2.36, 1.95)
@place("kitchen")
def kitchen():
    """Grandpa's kitchen. Iron stove on the right: x 1.20 .. 2.20, y .15 .. .95, plate z .72, fire door on its left side and a small window to the camera. Who touches it stands left of it at x .85 .. .95, y .45, faces right.
    Table on the left: middle (-1.75, .55), top z .76, chair left (-2.62, .55, 0 degrees), chair right (-.88, .55, 180), seats z .46. Window behind (-.15, 2.4), clock (-1.10, 2.36, 1.95), hook with the cap (-2.45, 2.34, 1.62), fridge (-3.45, 1.75), sink on the right behind the stove.
    Hidden parts: stool (-.15, .35, seat .42)  pot (on the stove)  caphook  cupA (table, his place)  cupB (Grandpa's place)  plate2 (two eggs)  plate0 (empty)  drying (the notebook on a line over the stove)  rug"""
    g = Big(); planks(g, (-4.4, 3.2), (-6.0, 2.4), "#7d5a40", .20); g.make("floor", ink=.003); g = Big(); W = "#a8674a"; panel(g, 8.0, 4.4, (-.6, 2.46, 2.2), W); panel(g, 9, 4.4, (3.26, -2.0, 2.2), shade(W, .82), "x"); panel(g, 9, 4.4, (-4.46, -2.0, 2.2), shade(W, .82), "x"); g.box((8.0, .05, 1.0), (-.6, 2.40, .5), "#d9c7a4", "wood", .01); g.box((8.0, .07, .06), (-.6, 2.38, 1.02), "#8a5a3c", "wood", .01)
    [g.box((.012, .02, .96), (-4.3 + .32 * i, 2.372, .5), "#b8a27c", "wood", .003, n=1) for i in range(24)]; [g.box((.045, .02, 3.2), (-4.2 + .55 * i, 2.392, 2.65), "#b87a58", "paper", .004, n=1) for i in range(14)]; g.make("walls", ink=.004)
    for nm, c, a in (("day", "#cfe4f4", 1.5), ("dusk", "#4a62a8", .8), ("night", "#22386e", .55), ("cold", "#eef4fa", 1.9), ("winter", "#8fa4cc", .9), ("spring", "#fff0c0", 2.0)):
        g = Big(); g.box((1.40, .03, 1.15), (-.15, 2.40, 1.70), c, "glow", .004, n=1, a=a)
        if nm in ("night", "dusk"): g.ball(.10, (.22, 2.37, 2.00), "#f4f0dc", "glow", (1, .2, 1), a=1.6)
        g.make("pane_" + nm, ink=0); hidden("kitchen", "pane_" + nm)
    g = Big(); f = "#efe3c8"; [g.box((1.56, .12, .08), (-.15, 2.36, z), f, "wood", .012) for z in (1.09, 2.31)]; [g.box((.08, .12, 1.3), (x, 2.36, 1.70), f, "wood", .012) for x in (-.89, .59)]; g.box((.04, .08, 1.15), (-.15, 2.37, 1.70), f, "wood", .008); g.box((1.4, .08, .04), (-.15, 2.37, 1.70), f, "wood", .008); g.box((1.75, .26, .05), (-.15, 2.28, 1.03), f, "wood", .012)
    [g.box((.26, .05, 1.35), (x, 2.27, 1.72), "#c98a4a", "cloth", .02, n=2, warp=lambda x, y, z: (x, y + .02 * np.sin(x * 60), z)) for x in (-1.02, .72)]; g.rod((-1.25, 2.27, 2.42), (.95, 2.27, 2.42), .014, "#6a4630", "wood")
    [(g.rod((x, 2.26, 1.06), (x, 2.26, 1.17), .055, "#b5593a", "plain", r2=.07), [g.ball(.045, (x + a * .05, 2.26, 1.22 + b), "#5f8a4a", "leaf", nu=10) for a, b in ((-1, 0), (1, .01), (0, .05))]) for x in (.42,)]
    g.box((2.2, .60, .84), (2.05, 2.08, .42), "#5f7a78", "wood", .02); g.box((2.26, .66, .05), (2.05, 2.06, .865), "#d2c3a4", "stone", .01); [g.box((.60, .02, .62), (1.30 + .68 * i, 1.77, .44), "#6d8a86", "wood", .015) for i in range(3)]; shelf(g, 2.05, 2.28, 1.62, 1.6); g.rope([(2.1, 2.30, .90), (2.1, 2.30, 1.14), (2.1, 2.20, 1.18), (2.1, 2.12, 1.10)], .016, "#c7cedb", "metal")
    X, Y = -1.75, .55; g.box((1.16, .84, .05), (X, Y, .735), "#a8784c", "wood", .015); [g.on((.06, .06, .71), X + a * .51, Y + b * .35, 0, "#6d4a30", "woodz") for a in (1, -1) for b in (1, -1)]
    for cx, sg in ((-2.68, 1), (-.82, -1)): g.box((.42, .42, .045), (cx, Y, .44), "#8a5a38", "wood", .015); [g.on((.045, .045, .43), cx + a * .18, Y + b * .18, 0, "#5f3f2a", "woodz") for a in (1, -1) for b in (1, -1)]; [g.on((.045, .045, .52), cx - sg * .19, Y + b * .18, .44, "#5f3f2a", "woodz") for b in (1, -1)]; [g.box((.03, .38, .08), (cx - sg * .19, Y, .70 + .17 * i), "#8a5a38", "wood", .01) for i in range(2)]
    g.box((.32, .05, .05), (-2.45, 2.36, 1.66), "#5f3f2a", "wood", .01); [g.rod((-2.55 + .2 * i, 2.35, 1.66), (-2.55 + .2 * i, 2.27, 1.69), .012, "#c9a04a", "metal") for i in range(2)]; g.make("furniture")
    def stove(g):
        x, y, z = STOVE; K = "#2c2e38"; g.box((.98, .80, .50), (x, y, .43), K, "metal", .04); g.box((1.06, .88, .05), (x, y, .695), "#3c3f4c", "metal", .015); [g.rod((x + a * .24, y - .02, .718), (x + a * .24, y - .02, .726), .17, "#1c1d24", "metal", nu=26) for a in (1, -1)]; [g.on((.08, .08, .20), x + a * .42, y + b * .32, 0, K, "metal", r=.02) for a in (1, -1) for b in (1, -1)]
        g.rod((x + .30, y + .25, .70), (x + .30, y + .25, 4.4), .085, K, "metal", nu=18); g.rod((x + .30, y + .25, 1.5), (x + .30, y + .25, 1.54), .10, "#4a4e5c", "metal", nu=18); g.box((.02, .44, .30), (x - .495, y, .44), "#454957", "metal", .02); g.box((.40, .02, .26), (x - .18, y - .405, .44), "#454957", "metal", .02); g.rod((x - .52, y - .16, .52), (x - .52, y - .16, .36), .014, "#c9a04a", "metal"); g.rod((x - .52, y - .43, .60), (x + .46, y - .43, .60), .014, "#c9a04a", "metal"); g.box((.30, .02, .26), (x + .26, y - .405, .44), "#363946", "metal", .02)
    part("stove", stove)
    def hot(g):
        x, y, z = STOVE; [g.rod((x + a * .24, y - .02, .727), (x + a * .24, y - .02, .731), .125, "#ff5a1e", "glow", nu=26, a_=k) for a, k in ((-1, 2.4), (1, .9))]; g.box((.012, .30, .16), (x - .507, y, .44), "#ff9a3a", "glow", .004, a=3.6); g.box((.28, .012, .15), (x - .18, y - .417, .44), "#ff8a2e", "glow", .004, a=3.2); [g.box((.013, .012, .17), (x - .18 + .07 * i, y - .424, .44), "#2c2e38", "metal", .002) for i in (-1, 0, 1)]; [g.box((.012, .013, .18), (x - .514, y + .075 * i, .44), "#2c2e38", "metal", .002) for i in (-1, 0, 1)]
    part("hot", hot, 0); hidden("kitchen", "hot")
    def clockf(g): g.rod((CLOCK[0], 2.40, CLOCK[2]), (CLOCK[0], 2.345, CLOCK[2]), .21, "#7a4a2c", "wood", nu=30); g.rod((CLOCK[0], 2.35, CLOCK[2]), (CLOCK[0], 2.336, CLOCK[2]), .175, "#f6eed8", "glow", nu=30, a_=.25); [g.box((.012, .006, .035), (CLOCK[0] + math.sin(PI * i / 6) * .145, 2.333, CLOCK[2] + math.cos(PI * i / 6) * .145), "#2a2028", "plain", .002, rot=RY(PI * i / 6), n=1) for i in range(12)]
    part("clock", clockf, .006)
    for nm, L_, w in (("hourh", .085, .022), ("minh", .135, .014)): o = part(nm, lambda g: g.box((w, .006, L_ + .02), (0, 0, L_ / 2), "#1c1620", "plain", .002, n=1), 0)
    part("fridge", lambda g: moved_(g, t_fridge, TR((-3.45, 1.80, 0))))
    part("stool", lambda g: moved_(g, t_stool, TR((-.15, .35, 0)))); part("pot", lambda g: moved_(g, t_pot, TR((STOVE[0] - .24, STOVE[1], .727)))); part("caphook", lambda g: moved_(g, t_cap, TR((-2.45, 2.22, 1.56)) @ RZ(-PI / 2) @ RY(-.9)))
    part("cupA", lambda g: moved_(g, t_cup, TR((-2.05, .42, .82)))); part("cupB", lambda g: moved_(g, t_cup, TR((-1.42, .42, .82))))
    part("plate2", lambda g: moved_(g, t_plate, TR((-2.02, .50, .765)))); part("plate0", lambda g: moved_(g, lambda q: t_plate(q, False), TR((-2.02, .50, .765))))
    def dry(g): g.rope([(1.0, .55, 1.86), (1.5, .55, 1.80), (2.0, .55, 1.80), (2.55, .55, 1.86)], .006, "#d8c8a0", "cloth", nu=6); moved_(g, t_nbdry, TR((1.62, .50, 1.80)))
    part("drying", dry, .003); part("rug", lambda g: (g.box((1.5, 1.7, .02), (.15, -.10, .012), "#8a4a3a", "cloth", .008), g.box((1.3, 1.5, .024), (.15, -.10, .012), "#d0a468", "cloth", .008), g.box((1.16, 1.36, .028), (.15, -.10, .012), "#7a4238", "cloth", .008)))
    hidden("kitchen", "stool", "pot", "caphook", "cupA", "cupB", "plate2", "plate0", "drying"); lamp("AREA", (-.15, 2.2, 1.75), 60, "#9fbcf4", (-.1, -.8, .3), 1.2); shaft((-.15, 2.3, 2.1), (-.1, .2, .05), 1.2, 1.9, "#a8c4f8", .10); WIND["kitchen"] = (.02, 0)
def moved_(g, f, M): n = len(g.P); f(g); moved(g, n, M)

# ------------------------------------------------------------------ 4 attic
@place("attic")
def attic():
    """the boy's room under the roof. Bed along the back wall: x -.95 .. .95, y 1.50 .. 2.35, mattress top z .50, pillow on the RIGHT (lie with 180 degrees at (.0, 1.95): head right, right hand at the window). Frosted window over it (.45, 2.38, z .72 .. 1.42). Chair (1.45, 1.35) seat .46. Near left corner post of the bed (-.95, 1.50). Hidden part: bedbroken (use swap)"""
    g = Big(); planks(g, (-4.4, 3.4), (-6, 2.4), "#6f5340", .22); g.make("floor", ink=.003); g = Big(); W = "#5f6a94"; panel(g, 8.4, 1.9, (-.5, 2.46, .95), W); g.box((8.4, 5.2, .10), (-.5, .35, 3.05), "#4e5880", "wood", .01, rot=RX(-.62), n=1); panel(g, 9, 5, (3.4, -2, 2.4), shade(W, .82), "x"); panel(g, 9, 5, (-4.5, -2, 2.4), shade(W, .82), "x"); [g.box((.14, 5.2, .16), (x, .30, 2.98), "#6a4a36", "wood", .02, rot=RX(-.62), n=1) for x in (-3.4, -1.4, 1.6, 3.0)]; g.make("walls", ink=.005)
    g = Big(); window(g, .45, 2.38, 1.07, 1.0, .70, "#d8ccb4", "#8fb4ec", 1.0); R = random.Random(2)
    for i in range(60): a = R.uniform(0, 6.28); g.ball(R.uniform(.02, .055), (.45 + math.cos(a) * .50 * R.uniform(.75, 1), 2.385, 1.07 + math.sin(a) * .34 * R.uniform(.75, 1)), "#eaf4ff", "glow", (1.3, .12, 1), nu=8, a=.8)
    shelf(g, -1.6, 2.28, 1.30, 1.1); g.on((.9, .5, .75), -2.9, 2.1, 0, "#7a5640", "wood"); [g.box((.8, .02, .18), (-2.9, 1.84, .2 + .23 * i), "#8f6a50", "wood", .01) for i in range(3)]; C = (1.45, 1.35)
    g.box((.44, .44, .05), (*C, .44), "#7a4a3a", "wood", .015); [g.on((.045, .045, .43), C[0] + a * .19, C[1] + b * .19, 0, "#55342a", "woodz") for a in (1, -1) for b in (1, -1)]; [g.on((.045, .045, .54), C[0] + .19, C[1] + b * .19, .45, "#55342a", "woodz") for b in (1, -1)]; [g.box((.03, .40, .09), (C[0] + .19, C[1], .70 + .18 * i), "#7a4a3a", "wood", .012) for i in range(2)]; g.make("furniture")
    def bed(g, z=.0, br=0.):
        r = lambda a: RY(a * br) @ RX(a * br * .4); g.box((1.90, .84, .16), (0, 1.93, .27 - z), "#7a5238", "wood", .02, rot=r(.05)); g.box((1.84, .80, .16), (0, 1.93, .42 - z), "#e8e0d0", "cloth", .06, rot=r(.04)); g.box((1.30, .84, .10), (-.28, 1.92, .49 - z), "#4a74a8", "cloth", .045, rot=r(.04)); g.box((.36, .62, .13), (.70, 1.93, .54 - z), "#f6f1e4", "cloth", .06)
        for a in (1, -1):
            for b in (1, -1):
                if br: g.box((.09, .09, .85 if a > 0 else .60), (a * 1.12 + .1 * b, 1.93 + b * .52, .05), "#5f3f2a", "woodz", .015, rot=RZ(.6 * a + b) @ RY(PI / 2))
                else: g.on((.09, .09, .85 if a > 0 else .62), a * .95, 1.93 + b * .43, 0, "#5f3f2a", "woodz")
        g.box((.06, .84, .34), (.96 + .2 * br, 1.93, .64 - z * 1.2), "#7a5238", "wood", .02, rot=RY(.7 * br)); g.box((.06, .84, .22), (-.96 - .2 * br, 1.93, .44 - z), "#7a5238", "wood", .02, rot=RY(-.9 * br))
    part("bed", bed); part("bedbroken", lambda g: bed(g, .27, 1.)); hidden("attic", "bedbroken"); part("rug", lambda g: (g.box((2.0, 1.2, .02), (-.6, .3, .012), "#6a4a78", "cloth", .008), g.box((1.8, 1.0, .024), (-.6, .3, .012), "#a888b8", "cloth", .008)))
    lamp("AREA", (.45, 2.25, 1.15), 60, "#a8c4ff", (.2, 0, .3), .9); shaft((.45, 2.3, 1.3), (-.2, .6, .05), .8, 1.5, "#a8c8ff", .14); WIND["attic"] = (.02, 0)

# ------------------------------------------------------------------ 5 garden, summer and winter
def boyhole(y, z): return math.hypot(y - .2, z - 1.02) < .23 or (abs(y - .2) < .17 and .05 < z < .92) or (abs(abs(y - .2) - .32) < .19 and abs(z - .72) < .10)
@place("garden")
def garden():
    """the garden, summer or winter by itself (look "white" = winter). Hive on a branch at (0, .7, 1.95), stand under it at (0, .5). Fence along x at y 1.9 from -4.6 to 2.4, .75 high; Juno stands behind it at y 2.35. Tree (1.5, 3.0). Hedge on the right: x 3.2, y -1.5 .. 2.2, 1.25 high; ride on y .2. Lying place in the snow (-2.2, .2). Swing: middle (7.6, .9), seat z .45, he stands at (6.2, .7).
    Hidden parts: hedgehole (use swap with hedge)  treesnow (snow in the tree)  prints (footprints to the swing)"""
    f = lambda X, Y: .04 * np.sin(X * .9 + 1) * np.sin(Y * .8) - .03; R = random.Random(8)
    g = Big(); g.land((-40, 50), (-7, 16), f, "#6fa04a", "grass", (230, 60)); g.land((-40, 50), (15, 40), lambda X, Y: 2.4 * np.clip((Y - 16) / 14, 0, 1) * (1 + .3 * np.sin(X * .3)), "#7fae62", "grass", (60, 14)); g.make("summer", ink=0)
    g = Big(); g.land((-40, 50), (-7, 16), f, "#e9eff8", "snow", (240, 70)); g.land((-40, 50), (15, 40), lambda X, Y: 2.4 * np.clip((Y - 16) / 14, 0, 1) * (1 + .3 * np.sin(X * .3)), "#dbe4f0", "snow", (60, 14)); g.make("winter", ink=0)
    g = Big()
    for i in range(420): x, y = R.uniform(-9, 14), R.uniform(-3, 9); a = R.uniform(-.5, .5); h = R.uniform(.08, .20); g.rod((x, y, -.02), (x + a * h, y + .02, h), .010, vary("#83b455", .2), "leaf", r2=.002, nu=4)
    for i in range(70): x, y = R.uniform(-8, 12), R.uniform(1.0, 8); g.ball(.035, (x, y, .16), R.choice(("#fff2c0", "#f6d25a", "#e8e8ff", "#b48ae0")), "plain", (1, 1, .6), nu=8)
    [g.ball(R.uniform(.35, .62), (1.5 + R.uniform(-1.4, 1.3), 3.0 + R.uniform(-.7, .7), 2.9 + R.uniform(-.4, 1.1)), vary("#5d9444", .15), "leaf", nu=14) for _ in range(26)]; [g.ball(R.uniform(.12, .20), (R.uniform(-.5, .55), .7 + R.uniform(-.2, .25), 2.42 + R.uniform(-.1, .2)), vary("#5d9444", .15), "leaf", nu=10) for _ in range(9)]; g.make("summer", ink=0)
    g = Big(); [g.box((.075, .03, .72), (-4.6 + .16 * i, 1.9, .36), vary("#e8dcc4", .06), "wood", .010, n=1) for i in range(45)]; [g.box((7.1, .03, .06), (-1.1, 1.93, z), "#d4c6ac", "wood", .008) for z in (.2, .56)]; g.make("fence", ink=.006); g = Big(); [g.box((.085, .05, .05), (-4.6 + .16 * i, 1.9, .74), "#f6f9ff", "snow", .02, n=1) for i in range(45)]; g.make("winter", ink=0)
    g = Big(); tree(g, 1.5, 3.0, 4.6, R, "#5a4236", r=.17, n=9); g.rod((1.5, 3.0, 2.2), (.0, .8, 2.45), .075, "#5a4236", "wood", r2=.03); g.make("tree", ink=.008)
    part("summer", lambda g: ([g.rod((0, .7, 1.80 + .075 * i), (0, .7, 1.875 + .075 * i), r, "#d9a03a", "wood", r2=r1, nu=20) for i, (r, r1) in enumerate(((.07, .13), (.13, .17), (.17, .18), (.18, .15), (.15, .07)))], g.rod((0, .7, 2.15), (0, .76, 2.44), .012, "#8a6239", "cloth"), g.ball(.028, (0, .54, 1.92), "#2a1a14", "plain", nu=10)), .008)
    def hedge(hole):
        def f_(g):
            Q = random.Random(6)
            for i in range(30):
                for j in range(10):
                    y, z = -1.5 + .128 * i, .06 + .128 * j
                    if hole and boyhole(y, z): continue
                    g.rock((.42, .19, .19), (3.2 + Q.uniform(-.05, .05), y, z), vary("#4d7f3c", .22), "leaf", seed=i * 11 + j, nu=8, rough=.5, edgy=0)
        return f_
    part("hedge", hedge(0), 0); part("hedgehole", hedge(1), 0); hidden("garden", "hedgehole", "treesnow", "prints")
    def tsnow(g): Q = random.Random(3); [g.rock((Q.uniform(.5, 1.0), Q.uniform(.4, .8), Q.uniform(.22, .40)), (1.35 + Q.uniform(-1.5, 1.4), 2.8 + Q.uniform(-.9, .7), 2.75 + Q.uniform(-.5, 1.1)), "#f4f8ff", "snow", seed=i, nu=12, rough=.25, edgy=0) for i in range(30)]
    part("treesnow", tsnow, 0); part("winter", lambda g: [g.rock((.55, .40, .22), (3.2, -1.4 + .32 * i, 1.30), "#f4f8ff", "snow", seed=i, nu=10, rough=.3, edgy=0) for i in range(12)], 0)
    part("prints", lambda g: [g.ball(.062, (-1.0 + .37 * i, .62 + .10 * (i % 2), .012), "#a9bcd6", "plain", (1.7, 1, .10), nu=10) for i in range(20)], 0)
    g = Big(); c = "#8a4a3a"; X, Y = 7.6, .9; g.rod((X - 1.1, Y, 2.35), (X + 1.1, Y, 2.35), .05, c, "metal"); [g.rod((X + a * 1.1, Y, 2.35), (X + a * 1.25, Y + b * .7, -.05), .042, c, "metal") for a in (1, -1) for b in (1, -1)]; g.make("frame"); q = Big(); [q.rod((s * .24, 0, 0), (s * .24, 0, -1.88), .010, "#3a3f4e", "metal", nu=6) for s in (1, -1)]; q.box((.56, .24, .045), (0, 0, -1.90), "#c98a3a", "wood", .012); o = q.make("swingseat"); o.matrix_world = TR((X, Y, 2.33))
    for nm, sn in (("summer", False), ("winter", True)): g = Big(); Q = random.Random(5); house(g, -9.5, 7, 5, 3.4, "#c9a88a", Q, 4, .3, sn); house(g, 13, 9, 5, 3.2, "#b8b0a0", Q, 4, .3, sn); g.make(nm, ink=.006)
    WIND["garden"] = (.15, 0)

# ------------------------------------------------------------------ 6 sports hall
@place("gymhall")
def gymhall():
    """school sports hall. People on y 0, ball flies along x. Open door on the right: wall x 4.4, opening y -.5 .. .8, light floor behind it. Wall bars at the back"""
    g = Big(); planks(g, (-9, 9), (-6, 4.0), "#c08a54", .26); [g.box((.07, 10, .004), (x, -1, .003), c, "plain", .001, n=1) for x, c in ((-1.4, "#e8e0d0"), (2.4, "#3f6fb0"))]; g.make("floor", ink=.002); g = Big(); W = "#9db0a4"; panel(g, 14, 5.4, (-2.6, 4.06, 2.7), W); g.box((14, .04, 1.3), (-2.6, 3.98, .65), "#5f8a80", "concrete", .01); g.box((.14, 4.6, 5.4), (4.45, -2.8, 2.7), shade(W, .86), "concrete", .01, n=1); g.box((.14, 3.2, 5.4), (4.45, 2.4, 2.7), shade(W, .86), "concrete", .01, n=1); g.box((.14, 1.4, 3.1), (4.45, .15, 3.85), shade(W, .86), "concrete", .01, n=1); [g.box((.20, .09, 2.3), (4.45, y, 1.15), "#c94f3a" if 0 else "#4a6a8a", "wood", .01) for y in (-.52, .82)]
    for k in range(4):
        x = -7.2 + 2.3 * k; [g.box((.07, .12, 2.7), (x + a, 3.9, 1.4), "#a8743e", "wood", .01) for a in (-.55, .55)]; [g.rod((x - .55, 3.84, .3 + .2 * i), (x + .55, 3.84, .3 + .2 * i), .020, "#d8a868", "wood", nu=8) for i in range(12)]
    [window(g, x, 4.0, 4.1, 1.9, .9, "#d8d8cc", "#dcecf4", 1.2, 3, 1) for x in (-6.4, -3.6, -.8, 2.0)]; g.on((2.4, .34, .40), 2.6, 3.4, 0, "#b8854a", "wood"); g.box((1.3, 1.9, .14), (3.4, 3.0, .5), "#3f6fb0", "cloth", .04, rot=RY(1.2)); g.make("hall"); part("outside", lambda g: (g.box((6, 8, .05), (7.5, 0, -.03), "#b8c4a8", "concrete", .01, n=1), g.box((.1, 9, 6), (10.4, 0, 3), "#dcecf4", "glow", .01, n=1, a=.9)), 0)
    lamp("AREA", (-2, 3.4, 4.2), 130, "#e8f0ff", (-1, 0, 0), 4.); lamp("AREA", (5.6, .1, 1.8), 60, "#fff0d8", (2, 0, 0), 1.2); WIND["gymhall"] = (.02, 0)

# ------------------------------------------------------------------ 7 burning house
@place("fire")
def fire():
    """a burning house at night. Front wall y 2.4, door in the middle x -.55 .. .55, 2.25 high, bright inside; he walks to (0, 2.7) and is gone in the light. Windows x -2.2 and 2.2. Field roofdown lets the roof fall in"""
    R = random.Random(3); g = Big(); g.box((40, 26, .06), (0, 2, -.04), "#3c3a48", "wet", .01, n=1); g.make("ground", ink=0); g = Big(); bricks(g, -3.6, 3.6, 0, 3.4, 2.4, "#8a4c3c", holes=((-.6, .6, 0, 2.3), (-2.75, -1.65, 1.0, 2.2), (1.65, 2.75, 1.0, 2.2)), bw=.40, bh=.20); [g.box((.16, 4, 3.4), (x, 4.4, 1.7), "#6a3a30", "stone", .01, n=1) for x in (-3.6, 3.6)]; [g.box((.12, .2, 2.35), (x, 2.36, 1.17), "#3a2620", "wood", .01) for x in (-.62, .62)]; g.box((1.36, .2, .14), (0, 2.36, 2.36), "#3a2620", "wood", .01); [g.box((1.2, .2, .10), (x, 2.36, z), "#3a2620", "wood", .01) for x in (-2.2, 2.2) for z in (.95, 2.25)]; g.make("house")
    g = Big(); g.box((7.0, .1, 3.3), (0, 3.6, 1.65), "#ff8a2e", "glow", .01, n=1, a=2.0); g.box((1.15, .06, 2.2), (0, 3.2, 1.1), "#ff9a3c", "glow", .01, n=1, a=1.5); g.box((7, 1.4, .05), (0, 3.0, .01), "#c4602a", "glow", .01, n=1, a=.8); g.make("inside", ink=0)
    part("roof", lambda g: (put(g, [(-4, 2.0, 0), (4, 2.0, 0), (4, 6.4, 0), (-4, 6.4, 0), (-4, 4.2, 1.9), (4, 4.2, 1.9)], [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5), (3, 2, 1, 0)], "#3c2a30", "stone", smooth=False), [g.box((.14, 2.9, .10), (-3.6 + 1.2 * i, 3.1, .98), "#241a20", "wood", .02, rot=RX(.71), n=1) for i in range(7)]), .012)
    g = Big(); [house(g, x, y, 5, h, c, R, 4, .5, False) for x, y, h, c in ((-10, 5, 4, "#3c3448"), (10, 5, 4.4, "#40364a"), (-17, 8, 5, "#363048"), (17, 8, 5, "#363048"))]; g.make("street", ink=.006); lamp("POINT", (0, 1.9, 1.5), 420, "#ff9a4a", size=1., flicker=.35); lamp("SPOT", (0, 3.4, 1.4), 900, "#ffb45a", (0, -2, .4), 1., 95, flicker=.25); lamp("POINT", (-2.2, 1.9, 1.8), 120, "#ff7a30", size=.8, flicker=.5); lamp("POINT", (2.2, 1.9, 1.8), 120, "#ff7a30", size=.8, flicker=.4); shaft((0, 2.6, 1.4), (0, -1.4, .1), 1.0, 2.6, "#ffb060", .16); glow((0, 2.2, 1.2), 2.2, "#ff9a40", .30); glow((0, 3.0, 4.2), 3.4, "#ff6a28", .22); WIND["fire"] = (.4, 0)

# ------------------------------------------------------------------ 8 school
@place("school")
def school():
    """school in the storm. Walls without a roof: x -4 .. 4, y 2.0 .. 5.6, 2.55 high. Hidden part: roofon (the roof sits). The thing roof has its origin in the middle of its front eave, on the walls it stands at (0, 1.62, 2.58). Low wall in front to stand on: y 1.15, top z .80 (z=.80), x -4 .. 4. Yard y < .8"""
    R = random.Random(5); g = Big(); g.box((60, 40, .06), (0, 6, -.04), "#596270", "wet", .01, n=1); g.make("yardfloor", ink=0); g = Big(); c = "#b87a50"; bricks(g, -4, 4, 0, 2.55, 2.0, c, holes=((-3.3, -2.0, .9, 2.0), (-1.5, -.6, .9, 2.0), (.6, 1.5, .9, 2.0), (2.0, 3.3, .9, 2.0)), bw=.44, bh=.20); [g.box((.18, 3.6, 2.55), (x, 3.85, 1.27), shade(c, .8), "stone", .01, n=1) for x in (-4, 4)]; g.box((8, .18, 2.55), (0, 5.6, 1.27), "#d8c8a0", "concrete", .01, n=1)
    for x0, x1 in ((-3.3, -2.0), (-1.5, -.6), (.6, 1.5), (2.0, 3.3)): g.box((x1 - x0, .04, 1.1), ((x0 + x1) / 2, 2.12, 1.45), "#ffd890", "glow", .005, n=1, a=1.3); [g.box((.05, .10, 1.1), (x, 2.0, 1.45), "#e8e0d0", "wood", .01) for x in (x0, (x0 + x1) / 2, x1)]
    g.box((8.4, .44, .80), (0, 1.15, .40), "#8f8a86", "stone", .03); [g.box((.7, .5, .06), (-2.6 + 1.3 * i, 3.6, .72), "#c99a5a", "wood", .01) for i in range(5)]; g.box((2.4, .06, 1.0), (0, 5.46, 1.5), "#2c4a40", "plain", .01); g.make("walls"); sign("SCHOOL", (0, 1.93, 2.24), .26, "#2f4d78", "#fff2d0", 1.75, .38)
    part("roofon", lambda g: moved_(g, t_roof, TR((0, 1.62, 2.58)))); hidden("school", "roofon"); g = Big(); [tree(g, x, y, 5, R, "#33333c", r=.16) for x, y in ((-7.5, 4), (7.8, 5), (-10, 9), (11, 9))]; [house(g, x, 15, 6, 4, "#4e5664", R, 4, .4, False) for x in (-16, -8, 0, 8, 16)]; g.make("behind", ink=.006); lamp("POINT", (0, 3.6, 1.9), 260, "#ffcf8a", size=1.); lamp("AREA", (0, -.5, 5), 60, "#a8bce0", (0, 1.5, 0), 4.); WIND["school"] = (1.4, 0)

# ------------------------------------------------------------------ 9 city
@place("city")
def city():
    """a street in the sun, along x. He stands at (0, 0). Houses behind y 5. The thing crane has its origin at its foot; it stands at (12.5, .16, 0), arm to the left 13.2 m long. ry = 90 stands upright, ry = 8.4 rests on a hand at (0, .16, 1.95)"""
    R = random.Random(7); g = Big(); g.box((90, 9, .06), (4, 0, -.04), "#6e6a72", "concrete", .01, n=1); g.box((90, 3, .16), (4, 6.0, .02), "#a49c98", "concrete", .02, n=1); [g.box((1.4, .14, .006), (-24 + 3 * i, -1.6, -.007), "#e8e0cc", "plain", .001, n=1) for i in range(20)]; g.box((90, 4, .06), (4, -6.6, -.03), "#a49c98", "concrete", .01, n=1); g.make("road", ink=.004); g = Big()
    for i, (x, h, c) in enumerate(((-19, 8, "#c98a68"), (-13.5, 6.5, "#d8b88a"), (-8, 9, "#a88a98"), (-2.6, 7, "#c9785c"), (2.8, 8.4, "#d8c09a"), (8.2, 6.2, "#8fa0ac"), (13.6, 9.4, "#c98a68"), (19, 7, "#d8b88a"), (24.5, 8.6, "#a88a98"))): house(g, x, 7.4, 5.2, h, c, R, 5, .12, False); g.box((4.6, 1.0, .10), (x, 6.9, 2.7), R.choice(("#d8604a", "#4a8a8a", "#e0b04a")) if i % 2 else "#4a8a8a", "cloth", .02, rot=RX(.35)); g.box((3.9, .1, 1.7), (x, 7.36, 1.3), "#3c5468", "glass", .01, n=1)
    g.make("houses", ink=.008); g = Big(); [(g.rod((x, 4.6, 0), (x, 4.6, 3.2), .05, "#3a4048", "metal"), g.ball(.13, (x, 4.6, 3.3), "#f4ecd8", "plain")) for x in (-9, -1.6, 6)]; g.on((1.9, .9, .55), -5, 3.4, .25, "#4a7ab0", "metal", r=.15); g.on((1.0, .8, .45), -5, 3.4, .78, "#8fb4cc", "metal", r=.15); [g.rod((-5 + a * .6, 2.9, .24), (-5 + a * .6, 3.02, .24), .22, "#1c1c24", "rubber", nu=18) for a in (1, -1)]; g.make("things"); WIND["city"] = (.15, 0)

# ------------------------------------------------------------------ 10 shop window
@place("shopwin")
def shopwin():
    """a snowy pavement at night before a shop full of screens. People on y 0, screens in the wall y 1.9 from x -4 to 3.4, on every one he with one raised gloved fist. Dark brick to the right of x 3.6"""
    R = random.Random(2); g = Big(); snowland(g, (-16, 16), (-6, 1.9), lambda X, Y: .02 * np.sin(X * 1.3) * np.sin(Y * 1.7) - .02); g.make("snow", ink=0); g = Big(); g.box((26, .14, 6), (0, 2.12, 3), "#2c3048", "stone", .01, n=1); bricks(g, 3.7, 11, 0, 5, 2.0, "#5a4252"); g.box((7.8, .3, .55), (-.3, 1.9, .28), "#40465e", "metal", .02); g.box((7.8, .34, .35), (-.3, 1.86, 3.35), "#40465e", "metal", .02); g.make("wall", ink=.006); sign("TV", (-.3, 1.66, 3.35), .24, "#2f6a90", "#ffffff", .8, .30, a=1.)
    for i in range(6):
        for j in range(3):
            x, z = -3.55 + 1.30 * i, .95 + .84 * j; g = Big(); g.box((1.22, .14, .78), (x, 1.92, z), "#14161f", "metal", .03); c = ("#2f7fc0", "#3a66b8", "#2a8fa8")[(i + j) % 3]; g.box((1.10, .02, .66), (x, 1.84, z), c, "glow", .01, n=1, a=.95); Z = z - .27; A = "#ffc65a"; q = lambda a, b, r=.028, col=A: g.rod((x + a[0], 1.822, Z + a[1]), (x + b[0], 1.822, Z + b[1]), r, col, "glow", nu=8, a_=1.5); f = 1 if (i + j) % 2 else -1
            q((0, .18), (0, .34)); q((0, .18), (-.08, .0)); q((0, .18), (.08, 0)); q((0, .31), (-.11 * f, .20)); q((0, .32), (.10 * f, .44)); g.ball(.072, (x, 1.822, Z + .43), A, "glow", (1, .3, 1), nu=14, a=1.5); g.ball(.042, (x + .115 * f, 1.81, Z + .47), "#1c2030", "plain", (1, .4, 1), nu=12); g.box((.09, .02, .025), (x, 1.80, Z + .345), SCARF, "glow", .005, a=1.4); g.make("tv", ink=.005)
    lamp("AREA", (-.3, 1.7, 1.8), 170, "#8fc4ff", (-.3, -1.4, .4), 4., flicker=.25); [shaft((x, 1.7, 1.9), (x, -.8, .02), 1.6, 2.2, "#8fc4ff", .08) for x in (-2.4, .6)]; g = Big(); g.rod((5.6, 1.2, 0), (5.6, 1.2, 3.1), .05, "#232634", "metal"); g.ball(.13, (5.6, 1.2, 3.15), "#ffe0a4", "glow", a=8.); g.make("post"); lamp("SPOT", (5.6, 1.1, 3.0), 380, "#ffc987", (5.2, 0, 0), .5, 120); glow((5.6, 1.05, 3.15), .8, "#ffd39a", .4); WIND["shopwin"] = (.25, 0)

# ------------------------------------------------------------------ 11 clinic
@place("clinic")
def clinic():
    """a cool examination room. Light box on the back wall: middle (0, 2.28, 1.62), 1.25 wide, 2.0 high, on it the X-ray of his right arm: elbow above, hand below at z .95, a crooked dark line where the hand begins (0, z 1.10). Doctors stand at y 1.2. Bench on the left (-2.3, .9) seat z .50, he sits with 0 degrees"""
    g = Big(); tiles(g, (-5, 4), (-6, 2.4), "#8fa4ac", "#a4b8be", .6); g.make("floor", ink=.002); g = Big(); W = "#6f8c98"; panel(g, 9.4, 4.4, (-.5, 2.46, 2.2), W); panel(g, 9, 4.4, (4.1, -2, 2.2), shade(W, .82), "x"); panel(g, 9, 4.4, (-5.1, -2, 2.2), shade(W, .82), "x"); g.box((9.4, .04, .12), (-.5, 2.38, 1.0), "#4a6470", "metal", .01); g.box((1.45, .10, 2.2), (0, 2.36, 1.62), "#d8e2e6", "metal", .03); g.on((1.5, .55, .07), -2.3, .9, .43, "#3f7a8a", "cloth", r=.03); [g.on((.06, .06, .43), -2.3 + a * .66, .9 + b * .2, 0, "#c4ccd2", "metal") for a in (1, -1) for b in (1, -1)]; g.on((1.1, .5, .85), 2.6, 2.1, 0, "#d2dce0", "metal"); [g.rod((2.3 + .2 * i, 2.05, .85), (2.3 + .2 * i, 2.05, 1.02), .05, c, "plain") for i, c in enumerate(("#e8e0c8", "#8fc4d8", "#d8b0a0"))]; g.box((.7, .03, .95), (-2.6, 2.38, 1.9), "#f2f4f0", "paper", .005); [g.box((.5 - .06 * i, .01, .04), (-2.6, 2.36, 2.22 - .14 * i), "#2a3440", "paper", .002, n=1) for i in range(6)]; g.make("room")
    g = Big(); g.box((1.25, .02, 2.0), (0, 2.30, 1.62), "#9fd8f0", "glow", .01, n=1, a=1.0); g.box((1.0, .02, 1.85), (0, 2.285, 1.62), "#0f2c44", "glow", .01, n=1, a=.6); y = 2.265; g.box((.42, .004, 1.76), (-.01, y + .008, 1.66), "#245a7c", "glow", .001, n=1, a=.7); B = "#eafaff"; n0 = len(g.P)
    def bone(a, b, r, e=1.5): a, b = Vector((a[0], y, a[1])), Vector((b[0], y, b[1])); g.rod(a, b, r, B, "glow", nu=12, a_=1.5); [g.ball(r * e, q, B, "glow", nu=12, a=1.5) for q in (a, b)]
    bone((-.07, 2.40), (-.055, 1.22), .052, 1.35); bone((.075, 2.40), (.06, 1.22), .046, 1.35); [g.ball(.036, (-.09 + .06 * i, y, 1.10 + .02 * (i % 2)), B, "glow", nu=10, a=1.2) for i in range(4)]
    for i, (dx, L) in enumerate(((-.12, .10), (-.045, .13), (.035, .125), (.11, .09))): x = -.09 + .06 * i; bone((x, 1.03), (x + dx * .45, .92), .016, 1.4); bone((x + dx * .5, .89), (x + dx * .8, .89 - L * .55), .013, 1.4); bone((x + dx * .85, .86 - L * .55), (x + dx, .84 - L * .95), .011, 1.3)
    bone((-.13, 1.08), (-.22, .96), .016, 1.4); g.make("xray", ink=0)
    part("xline", lambda g: [g.rod((a[0], 2.215, a[1]), (b[0], 2.215, b[1]), .012, "#0a1826", "plain", nu=6) for a, b in (((-.17, 1.00), (-.09, .965)), ((-.09, .965), (-.03, 1.0)), ((-.03, 1.0), (.05, .955)), ((.05, .955), (.15, .985)))], 0)
    lamp("AREA", (0, 2.1, 1.7), 90, "#b0e4ff", (0, -.5, 1.0), 1.4); shaft((0, 2.2, 1.7), (0, -.4, .1), 1.2, 1.9, "#b0e4ff", .13); lamp("AREA", (-2.3, .6, 3.6), 40, "#d0e4f4", (-2.3, .9, 0), 1.2); WIND["clinic"] = (.02, 0)

# ------------------------------------------------------------------ 12 the room full of medals
PHONE = (.62, .30, .605)
@place("medals")
def medals():
    """his room, too tidy, full of medals. Bed on the left, its edge to sit on at (-.35, .45, 0 degrees, seat z .46); small table before it, middle (.62, .45), top z .60, the phone lies at PHONE (.62, .30, .605). Stand left of the table at (-.05, .45). Medals hang on the wall and on strings"""
    g = Big(); planks(g, (-5, 4), (-6, 2.4), "#4e4a5c", .22); g.make("floor", ink=.003); g = Big(); W = "#4a5278"; panel(g, 9.4, 4.6, (-.5, 2.46, 2.3), W); panel(g, 9, 4.6, (4.1, -2, 2.3), shade(W, .82), "x"); panel(g, 9, 4.6, (-5.1, -2, 2.3), shade(W, .82), "x"); window(g, 1.9, 2.38, 1.8, 1.2, 1.2, "#c8c8d4", "#54689c", .7); g.on((2.2, 1.7, .30), -1.35, .75, 0, "#3c3a4c", "wood"); g.on((2.16, 1.66, .17), -1.35, .75, .29, "#c8ccd8", "cloth", r=.06); g.on((.5, .9, .14), -2.1, .9, .46, "#eef0f6", "cloth", r=.06); g.on((.62, .62, .04), .62, .45, .56, "#8a8498", "wood"); [g.on((.045, .045, .56), .62 + a * .26, .45 + b * .26, 0, "#5a5468", "woodz") for a in (1, -1) for b in (1, -1)]; g.on((1.8, .4, 1.0), -2.9, 2.1, 0, "#5a5468", "wood"); g.make("room"); R = random.Random(4)
    g = Big(); [(g.rod((x, 2.1, 1.0), (x, 2.1, 1.12), .05, "#e0b34c", "metal"), g.rod((x, 2.1, 1.12), (x, 2.1, 1.34), .05, "#e0b34c", "metal", r2=.12, nu=20)) for x in (-3.55, -3.1, -2.6, -2.2)]; g.make("cups")
    for i in range(30):
        x, z = -4.1 + .32 * (i % 15) + .05 * (i // 15), 2.55 - .75 * (i // 15) + .06 * math.sin(i * 2.1)
        if .95 < x < 2.8: continue
        q = Big(); c = R.choice(("#3f6fb0", "#e8e0d0", "#4a8a6a", "#6a4a9a")); [q.box((.030, .008, .34), (s * .035, 0, -.17), c, "cloth", .003, n=1, rot=RY(-s * .20)) for s in (1, -1)]; q.rod((0, .010, -.40), (0, -.014, -.40), .085, "#e6b53c", "metal", nu=20); q.rod((0, -.012, -.40), (0, -.020, -.40), .055, "#f6d67a", "metal", nu=16); o = q.make("medal", ink=.006); o.matrix_world = TR((x, 2.30, z)); moving(o, swing(.10, .9 + .3 * (i % 4), "Y", i * 1.7))
    lamp("AREA", (1.9, 2.2, 1.9), 60, "#a8c0ff", (.3, -.4, .3), 1.1); shaft((1.9, 2.3, 2.1), (.9, .3, .05), 1., 1.8, "#a8c4ff", .13); lamp("AREA", (-1.4, -.4, 3.6), 60, "#ffe0b8", (-1.2, .8, .4), 1.4); WIND["medals"] = (.03, 0)

# ------------------------------------------------------------------ 13 churchyard
@place("yard")
def yard():
    """churchyard in snow. Path along x on y 0, he comes from the left. New grave: stone (3.5, .9), dark earth. The people stand left of it and face right: him (1.2, 0), Juno (2.0, .35), A (.5, 1.1), B (1.5, 1.35). Chapel at the back"""
    R = random.Random(6); g = Big(); snowland(g, (-20, 24), (-7, 26), lambda X, Y: .07 * np.sin(X * .7 + 1) * np.sin(Y * .9) * np.clip(np.abs(Y) - .7, 0, 1) - .02, (110, 70)); g.make("snow", ink=0); g = Big()
    for i in range(34):
        x, y = -9 + 2.0 * (i % 12) + R.uniform(-.3, .3), 2.6 + 2.3 * (i // 12) + R.uniform(-.2, .2); h = R.uniform(.55, .95)
        if i % 4 == 0: g.on((.10, .10, h + .35), x, y, 0, vary("#6d7380", .1), "stone"); g.box((.52, .10, .10), (x, y, h), "#6d7380", "stone", .01)
        else: g.on((.52, .14, h * .7), x, y, 0, vary("#767c8a", .12), "stone", r=.02); g.rod((x, y - .07, h * .7), (x, y + .07, h * .7), .26, vary("#767c8a", .12), "stone", nu=22)
        g.box((.56, .18, .06), (x, y, (h * .7 + .27) if i % 4 else h + .36), "#f4f8ff", "snow", .03)
    g.on((.70, .16, .75), 3.5, .9, 0, "#8a90a0", "stone", r=.03); g.rod((3.5, .82, .75), (3.5, .98, .75), .35, "#8a90a0", "stone", nu=26); g.on((.9, 1.5, .10), 3.5, 0.0, 0, "#4a3a34", "earth", r=.05); [g.ball(.045, (3.3 + .1 * i, .1 + .12 * (i % 3), .15), "#f6f4ea", "plain", nu=10) for i in range(5)]; g.make("graves", ink=.008); g = Big(); g.box((4.6, 6, 3.6), (-4.5, 18, 1.8), "#8c94a4", "stone", .02); put(g, [(-7, 14.8, 3.6), (-2, 14.8, 3.6), (-2, 21, 3.6), (-7, 21, 3.6), (-4.5, 14.8, 6.2), (-4.5, 21, 6.2)], [(0, 4, 5, 3), (1, 2, 5, 4), (0, 1, 4), (2, 3, 5)], "#e0e6ee", "snow", smooth=False); g.box((1.5, 1.5, 6.4), (-4.5, 14.6, 3.2), "#8c94a4", "stone", .02); g.rod((-4.5, 14.6, 6.4), (-4.5, 14.6, 9.2), 1.1, "#5a6478", "stone", r2=.03, nu=4); g.box((.6, .1, 1.2), (-4.5, 13.8, 4.2), "#ffd890", "glow", .02, a=.9); g.make("chapel", ink=.01)
    g = Big(); [tree(g, x, y, h, R, "#4a4a56", "#eef3fa", r=.14) for x, y, h in ((-7, 9, 5.5), (2, 12, 6.5), (8.5, 8, 5.5), (13, 13, 6.5), (-13, 6, 5.5))]; g.make("trees", ink=0); haze(13, "#ccd4de", .30, (-30, 34), (0, 6)); WIND["yard"] = (.25, 0)

# ------------------------------------------------------------------ 14 porch
@place("porch")
def porch():
    """his house on the left with a door and three steps down to the right; snowy street to the right. Steps: top z .54 (x < -1.35), .36 (x -1.35 .. -1.0), .18 lowest (x -1.0 .. -.55). He stands on the lowest step (-.78, 0) with z=.18, sits on it with z=.18 (hip on the middle step). Juno (.45, 0). Street lamp (.95, 1.5). Hidden parts: prints (her footprints from x .6 to 9)"""
    R = random.Random(8); g = Big(); snowland(g, (-14, 30), (-7, 20), lambda X, Y: .03 * np.sin(X * .9) * np.sin(Y * 1.2) - .02, (110, 60)); g.make("snow", ink=0); g = Big()
    for i, (x0, x1) in enumerate(((-3.2, -1.35), (-1.35, -1.0), (-1.0, -.55))): h = .54 - .18 * i; g.box((x1 - x0, 1.9, h), ((x0 + x1) / 2, .15, h / 2), "#8a7a78", "stone", .012); g.box((x1 - x0 - .02, .5, .03), ((x0 + x1) / 2, .85, h + .01), "#eef3fb", "snow", .012)
    g.box((.2, 8, 5), (-3.3, 3.2, 2.5), "#7a5a5c", "wood", .01, n=1); [g.box((.02, 8, .03), (-3.19, 3.2, .3 + .3 * i), "#5f464a", "wood", .004, n=1) for i in range(15)]; g.box((.08, .95, 2.05), (-3.17, .15, 1.58), "#3f6f6a", "wood", .02); [g.box((.10, .10, 2.2), (-3.16, .15 + s * .54, 1.62), "#e8dcc4", "wood", .01) for s in (1, -1)]; g.ball(.04, (-3.10, -.18, 1.55), "#e0b34c", "metal"); g.box((2.1, 2.6, .10), (-2.25, .2, 3.05), "#5a464c", "wood", .02); g.box((2.2, 2.7, .12), (-2.25, .2, 3.16), "#eef3fb", "snow", .05); [g.box((.10, .10, 2.5), (-1.35, y, 1.80), "#e8dcc4", "wood", .015) for y in (-.72 + .25, 1.02)]; g.make("house"); g = Big(); [house(g, x, y, 5, h, c, R, 4, .4) for x, y, h, c in ((4, 9, 3.4, "#54546c"), (10.5, 9.5, 4, "#5c4e60"), (17, 9, 3.6, "#4c5670"), (24, 10, 4, "#54546c"))]; [g.box((.10, .04, .7), (2.2 + .30 * i, 5.4, .3), "#c8ccd8", "wood", .01, n=1) for i in range(60)]; g.make("street", ink=.006)
    streetlamp(.95, 1.5, 520); streetlamp(8.6, 1.9, 420); g = Big(); [g.ball(.075, (.75 + .42 * i, .02 + .11 * (1 if i % 2 else -1), .010), "#7f94bc", "plain", (1.75, 1, .10), nu=10) for i in range(21)]; g.make("prints", ink=0); hidden("porch", "prints"); lamp("POINT", (-2.4, -.1, 2.7), 60, "#ffb870", size=.5); WIND["porch"] = (.30, 0)

# ------------------------------------------------------------------ 15 birch wood
@place("birch")
def birch():
    """path through white birches along x on y 0, from x -10 to 12. Trunks in front at y -1.6 and behind up to y 9. At the right (x 14) the white lake shines"""
    R = random.Random(11); g = Big(); snowland(g, (-20, 40), (-7, 26), lambda X, Y: .08 * np.sin(X * .6 + 1) * np.sin(Y * .7) * np.clip(np.abs(Y) - .8, 0, 1) - .03 - .5 * np.clip((X - 13) / 4, 0, 1), (120, 70)); g.make("snow", ink=0); g = Big()
    for i in range(64):
        x = -14 + .47 * i + R.uniform(-.2, .2); y = R.choice((1.5, 2.6, 3.6, 5., 6.5, 8.5)) + R.uniform(-.3, .3) if i % 9 else -1.75; r = R.uniform(.07, .13)
        if x > 13: continue
        d = R.uniform(-.25, .25); g.rod((x, y, -.1), (x + d, y, 7), r, "#e9e6e2", "plain", r2=r * .6, nu=12)
        for j in range(12): z = R.uniform(.1, 5.5); a = R.uniform(-1.9, -.9 + .2); q = x + d * z / 7; g.box((r * R.uniform(.7, 1.5), .02, R.uniform(.02, .06)), (q + math.cos(a) * r * .5, y - r * .96 * (1 - .04 * z), z), "#2c2a34", "plain", .005, n=1)
        for j in range(4): z = R.uniform(3.2, 6); s = R.choice((1, -1)); g.rod((x + d * z / 7, y, z), (x + s * R.uniform(.5, 1.1), y + R.uniform(-.3, .3), z + R.uniform(.4, .9)), .022, "#6a6470", "woodz", r2=.005, nu=5)
    g.make("birches", ink=.008); g = Big(); g.box((60, 60, .05), (46, 14, -.55), "#f2f6fc", "glow", .01, n=1, a=.55); g.make("lakefar", ink=0); g = Big()
    for i in range(3): x, y = -2 + 3.1 * i, 2.2 + i; z = 4.4 + .3 * i; g.ball(.10, (x, y, z), "#1c1c26", "plain", (1.6, .8, .9), nu=12); g.ball(.055, (x + .15, y, z + .07), "#1c1c26", "plain", nu=10)
    g.make("crows", ink=0); haze(10, "#c4c4d4", .28, (-30, 40), (0, 6)); WIND["birch"] = (.2, 0)

# ------------------------------------------------------------------ things
def t_cup(g):
    g.rod((0, 0, -.055), (0, 0, .055), .044, "#e8dcc0", "plain", r2=.054, nu=22); g.rod((0, 0, .046), (0, 0, .0565), .046, "#5a2f1c", "plain", nu=22); g.rope([(-.048, 0, .035), (-.085, 0, .030), (-.088, 0, -.015), (-.046, 0, -.030)], .010, "#e8dcc0", "plain"); g.rod((0, 0, -.020), (0, 0, -.008), .0492, "#3f7a8a", "plain", nu=22)
def t_pot(g): g.rod((0, 0, 0), (0, 0, .20), .165, "#a8503a", "metal", nu=26); g.rod((0, 0, .19), (0, 0, .205), .150, "#4a2818", "plain", nu=26); [g.rope([(s * .16, 0, .16), (s * .215, 0, .16), (s * .215, 0, .12), (s * .16, 0, .12)], .012, "#2c2e38", "metal") for s in (1, -1)]
def t_spoon(g): g.rod((0, 0, -.14), (0, 0, .20), .012, "#c08a50", "wood"); g.ball(.040, (0, 0, .235), "#c08a50", "wood", (.45, 1, 1.35))
def t_bucket(g): g.rod((0, 0, 0), (0, 0, .28), .13, "#8fa4b4", "metal", r2=.165, nu=24); g.rod((0, 0, .235), (0, 0, .262), .150, "#9fd0e8", "water", nu=24); g.rod((0, 0, .27), (0, 0, .29), .172, "#b4c4d0", "metal", nu=24)
def t_book(g): g.box((.30, .44, .02), (0, 0, 0), "#2f5a8a", "paper", .006); [g.box((.28, .205, .035), (0, s * .105, .024), "#f2ead4", "paper", .010, rot=RX(-s * .10)) for s in (1, -1)]; [g.box((.010, .15, .002), (.10 - .032 * i, s * .105, .046), "#8b8478", "paper", .001, rot=RX(-s * .10), n=1) for i in range(7) for s in (1, -1)]
def t_fridge(g): g.box((.74, .68, 1.50), (0, 0, .78), "#e4dcc8", "metal", .07); g.box((.70, .02, .012), (0, -.345, 1.12), "#8f8c84", "metal", .004); [g.box((.035, .05, .26), (-.27, -.365, z), "#a8b0ba", "metal", .012) for z in (.95, 1.30)]; [g.box((.12, .008, .10), (x, -.345, z), c, "paper", .003, rot=RY(q)) for x, z, c, q in ((.10, 1.32, "#ffe08a", .1), (.18, .84, "#a8d8ff", -.12))]; [g.on((.08, .08, .04), a * .28, b * .25, 0, "#2c2e38", "rubber") for a in (1, -1) for b in (1, -1)]
def t_broom(g): g.rod((0, 0, -.62), (0, 0, .70), .016, "#c9a060", "wood"); g.box((.10, .32, .07), (0, 0, -.64), "#8a5a38", "wood", .015); g.box((.08, .32, .13), (0, 0, -.73), "#d8b868", "cloth", .02)
def t_dodgeball(g): g.ball(.15, (0, 0, 0), "#7a58b0", "rubber", nu=26); g.rod((0, 0, -.012), (0, 0, .012), .1515, "#c8b4e8", "rubber", nu=30)
def t_bike(g):
    c = "#3f86a8"
    for x in (-.40, .42): n = 26; Q = [(x + math.cos(2 * PI * i / n) * .25, 0, .27 + math.sin(2 * PI * i / n) * .25) for i in range(n + 1)]; g.rope(Q, .022, "#22222c", "rubber"); [g.rod((x, 0, .27), (x + math.cos(a) * .24, 0, .27 + math.sin(a) * .24), .004, "#c4ccd8", "metal", nu=5) for a in np.linspace(0, 2 * PI, 11)[:-1]]; g.rod((x, -.035, .27), (x, .035, .27), .03, "#c4ccd8", "metal")
    for a, b in (((-.40, .27), (-.02, .27)), ((-.40, .27), (-.12, .58)), ((-.02, .27), (-.14, .66)), ((-.02, .27), (.30, .60)), ((-.12, .58), (.30, .62)), ((.42, .27), (.28, .74))): g.rod((a[0], 0, a[1]), (b[0], 0, b[1]), .020, c, "metal")
    g.box((.20, .10, .045), (-.15, 0, .68), "#3a2a24", "cloth", .018); g.rod((.27, -.20, .77), (.27, .20, .77), .014, "#c4ccd8", "metal"); [g.rod((.27, s * .15, .77), (.27, s * .22, .77), .020, "#2c2e38", "rubber") for s in (1, -1)]; g.rod((-.02, -.07, .27), (-.02, .07, .27), .05, "#8a929e", "metal"); [g.box((.09, .06, .02), (-.02 + s * .10, s * .10, .27 - s * .08), "#2c2e38", "rubber", .005) for s in (1, -1)]
def t_snowball(g): g.rock((.15, .15, .15), (0, 0, 0), "#f4f8ff", "snow", seed=3, nu=16, rough=.12, edgy=0)
def t_bowl(g):
    g.rod((0, 0, 0), (0, 0, .02), .09, "#cfe6f0", "plain", nu=24); n = 24; Z = ((.09, .02), (.135, .08), (.140, .14), (.105, .20)); put(g, [(math.cos(2 * PI * j / n) * r, math.sin(2 * PI * j / n) * r, z) for r, z in Z for j in range(n)], [(k * n + j, k * n + (j + 1) % n, (k + 1) * n + (j + 1) % n, (k + 1) * n + j) for k in range(1) for j in range(n)], "#8fc8e0", "glass", .2)
    g.rope([(math.cos(2 * PI * j / n) * .105, math.sin(2 * PI * j / n) * .105, .20) for j in range(n + 1)], .010, "#dff2fa", "plain"); g.rope([(math.cos(a) * .138, math.sin(a) * .138, .05 + 0 * a) for a in np.linspace(0, 2 * PI, 25)], .006, "#dff2fa", "plain"); [g.rope([(math.cos(a) * r, math.sin(a) * r, z) for r, z in Z], .006, "#dff2fa", "plain") for a in np.linspace(0, 2 * PI, 9)[:-1]]
    g.ball(.036, (.0, .0, .11), "#ff8a2e", "plain", (1.5, .6, .9), nu=14); put(g, [(-.045, 0, .11), (-.095, .0, .145), (-.095, 0, .075)], [(0, 1, 2), (2, 1, 0)], "#ff8a2e", "plain", 0, False, False); g.ball(.007, (.036, -.018, .118), "#0d0a16", "plain", nu=8)
def t_sandwich(g): [g.box((.17, .11, .030), (0, 0, z), "#d8a860", "paper", .014) for z in (-.028, .034)]; g.box((.18, .12, .012), (0, 0, -.004), "#7ab04a", "leaf", .005, warp=lambda x, y, z: (x, y, z + .006 * np.sin(x * 70 + y * 50))); g.box((.165, .105, .012), (0, 0, .010), "#f0c04a", "plain", .004)
def t_umbrella(g):
    g.rod((0, 0, -.10), (0, 0, .95), .013, "#2a2834", "metal"); n = 24; P = [(0, 0, .97)]
    for r, z in ((.26, .92), (.50, .80), (.66, .64)): P += [(math.cos(2 * PI * j / n) * r, math.sin(2 * PI * j / n) * r, z + (.03 * abs(math.sin(4 * 2 * PI * j / n)) if r > .6 else 0)) for j in range(n)]
    put(g, P, [(0, 1 + j, 1 + (j + 1) % n) for j in range(n)] + [(1 + k * n + j, 1 + (k + 1) * n + j, 1 + (k + 1) * n + (j + 1) % n, 1 + k * n + (j + 1) % n) for k in (0, 1) for j in range(n)], "#23222e", "cloth", 0, True, False); g.rod((0, 0, .95), (0, 0, 1.03), .010, "#2a2834", "metal")
def t_phone(g): g.box((.17, .088, .014), (0, 0, .007), "#15171f", "metal", .006); g.box((.152, .074, .003), (0, 0, .0146), "#1c2434", "plain", .001)      # lies on its back; x = up on the screen
def t_paper(g): g.box((.42, .008, .52), (0, 0, -.26), "#f4f2e8", "paper", .002); [g.box((.30 - .05 * (i % 3), .004, .018), (-.02, -.006, -.08 - .06 * i), "#8a94a0", "paper", .001, n=1) for i in range(6)]
def t_slab(g):
    P = ragged(0, 0, .62, .46, 31, 9, .22); n = len(P); put(g, [(x, y, z) for z in (.09, -.09) for x, y in P], [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], "#a8d4ea", "plain", .10, False)
def t_hat(g): g.ball(.225, (0, 0, .02), RED, "cloth", (1, 1, .86), nu=26); g.rod((0, 0, -.12), (0, 0, -.03), .225, shade(RED, .82), "cloth", r2=.232, nu=26); g.ball(.075, (0, 0, .255), "#fff0e8", "cloth", nu=16)
def t_glove(g): g.ball(.078, (0, 0, .03), "#2c3040", "cloth", (.8, 1, 1.25)); g.rod((0, 0, -.16), (0, 0, -.03), .066, "#2c3040", "cloth", r2=.058); g.rod((0, 0, -.18), (0, 0, -.13), .076, "#4a5068", "cloth"); g.ball(.030, (.05, .02, .02), "#2c3040", "cloth", (1.4, 1, 1))
def t_cap(g): g.ball(.215, (0, 0, .0), "#4a5674", "cloth", (1.05, 1.0, .46), nu=24); g.ball(.14, (.20, 0, -.035), "#3c4660", "cloth", (1.0, 1.15, .16), nu=20); g.ball(.020, (0, 0, .10), "#3c4660", "cloth", nu=8)
def t_plate(g, eggs=True):
    g.rod((0, 0, 0), (0, 0, .015), .09, "#eceff2", "plain", r2=.15, nu=28)
    if eggs: [(g.ball(.062, (s * .058, .01 * s, .017), "#fffdf6", "plain", (1.1, 1, .16), nu=18), g.ball(.026, (s * .058, .01 * s, .026), "#ffb21e", "plain", (1, 1, .7), nu=14)) for s in (1, -1)]
def t_fork(g): g.rod((0, 0, -.08), (0, 0, .07), .007, "#c4ccd8", "metal"); g.box((.006, .036, .03), (0, 0, .085), "#c4ccd8", "metal", .002); [g.rod((0, y, .09), (0, y, .135), .0035, "#c4ccd8", "metal", nu=5) for y in (-.014, 0, .014)]
def t_bread(g): g.box((.03, .11, .11), (0, 0, .04), "#c08a48", "paper", .012); g.box((.034, .085, .085), (0, 0, .04), "#ecca88", "paper", .008)
def t_apple(g): g.ball(.052, (0, 0, .02), "#9cc24a", "plain", (1, 1, .92), nu=16); g.rod((0, 0, .06), (.01, 0, .09), .005, "#5a3a24", "wood")
def t_stool(g): g.rod((0, 0, .385), (0, 0, .42), .17, "#b07a48", "wood", nu=22); [g.rod((a * .10, b * .10, .39), (a * .15, b * .15, 0), .020, "#7a5030", "woodz") for a in (1, -1) for b in (1, -1)]
def t_tile_(g): g.box((.30, .22, .035), (0, 0, 0), "#a8503a", "stone", .01, warp=lambda x, y, z: (x, y, z + .02 * np.cos(x * 9)))
def t_pencil(g): g.rod((0, 0, -.07), (0, 0, .07), .0085, "#f0b83a", "wood", nu=6); g.rod((0, 0, .07), (0, 0, .095), .0085, "#e8d4a8", "wood", r2=.001, nu=6); g.rod((0, 0, -.085), (0, 0, -.07), .009, "#d88a8a", "rubber", nu=8)
def t_roof(g):
    """origin: middle of the front eave; 8.8 wide, 4.4 deep"""
    P = [(-4.4, 0, 0), (4.4, 0, 0), (4.4, 4.4, 0), (-4.4, 4.4, 0), (-4.4, 2.2, 1.5), (4.4, 2.2, 1.5)]; put(g, P, [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5), (3, 2, 1, 0)], "#8a4434", "stone", smooth=False)
    for i in range(20):
        for j in range(5): u = (j + .5) / 5; g.box((.42, .50, .05), (-4.18 + .44 * i, 2.2 * u, 1.5 * u + .03), vary("#a8503a", .16), "stone", .015, rot=RX(.598), n=1)
    g.box((8.9, .12, .16), (0, -.02, .0), "#5a3a30", "wood", .02); g.box((.55, .55, 1.0), (2.6, 2.6, 1.6), "#8a5a4a", "stone", .02); [g.box((.10, 4.2, .12), (-3.6 + 1.8 * i, 2.2, -.08), "#6a4a38", "wood", .01, n=1) for i in range(5)]
def t_crane(g):
    """steel arm along -x, origin at its foot (right end), 13.2 m long"""
    c = "#f0b428"; L = 13.2; S = .34
    for a in (1, -1):
        for b in (1, -1): g.box((L, .075, .075), (-L / 2, a * S, b * S), c, "metal", .012, n=1)
    for i in range(20):
        x0, x1 = -L * i / 20, -L * (i + 1) / 20; s = 1 if i % 2 else -1; [g.rod((x0, a * S, -s * S), (x1, a * S, s * S), .026, c, "metal", nu=6) for a in (1, -1)]; [g.rod((x0, -s * S, b * S), (x1, s * S, b * S), .022, c, "metal", nu=6) for b in (1, -1)]
    g.box((1.4, .9, .9), (-L * .62, 0, .72), "#e8e0d0", "metal", .06); g.box((1.0, .02, .5), (-L * .62, -.46, .78), "#4a7a98", "glass", .01); g.box((1.1, 1.0, .9), (-.4, 0, 0), "#6a6e7a", "concrete", .04)
def book_(g, L_, lines, w=.30, h=.40):
    """open notebook, flat: x = up on the page. The words stand on the right page"""
    g.box((h + .02, 2 * w + .03, .014), (0, 0, -.004), "#c8553a" if 0 else "#2f5f8f", "paper", .005); [g.box((h, w, .014), (0, s * w / 2, .010), "#f7f0dc", "paper", .005) for s in (1, -1)]; [g.box((.0022, w * .92, .0006), (h / 2 - .075 - .036 * i, s * w / 2, .0176), "#a9c0d8", "glow", .0002, n=1) for s in (1, -1) for i in range(8)]; g.box((h, .006, .004), (0, 0, .017), "#c8bfa8", "glow", .001, n=1)      # glow without strength = a surface without an ink line
    letters(g, L_[0], .034 if len(L_[0]) < 22 else .0255, TR((h / 2 - .040, -w / 2, .0185)) @ PAGE, "#20304e", align="CENTER", depth=.0004)
    for i, t in enumerate(lines): letters(g, t, .036, TR((h / 2 - .098 - .0355 * 1.13 * i, -.028, .0185)) @ PAGE, "#1c2030", depth=.0004)
def t_nbclosed(g): g.box((.30, .22, .035), (0, 0, 0), "#2f5f8f", "paper", .008); g.box((.292, .205, .027), (0, -.012, 0), "#f2ead4", "paper", .004); g.box((.07, .13, .002), (.05, 0, .0185), "#f2ead4", "paper", .001)
def t_nbfront(g): book_(g, ["THINGS THAT CAN'T HURT YOU"], ["1. Stove"])
def t_nbback(g): book_(g, ["THINGS HE CAN'T FEEL"], ["1. Warm"])
def t_nbfull(g): book_(g, ["THINGS HE CAN'T FEEL"], ["Warm", "Snow", "Tired", "Scared", "Grandpa", "Juno?"])
def t_nbblank(g): book_(g, [""], [])
def t_nbdry(g):
    """hangs down from a line, looks at the camera (-y)"""
    M = Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1))); g.box((.50, .012, .36), (0, 0, -.19), "#f2e6c8", "paper", .004, warp=lambda x, y, z: (x, y + .010 * np.sin(x * 11), z)); [g.box((.024, .035, .07), (x, -.004, -.015), "#c08a50", "wood", .005) for x in (-.18, .18)]; [letters(g, t, .042, TR((-.21, -.018, -.075 - .052 * i)) @ M, "#5a6888" if i < 5 else "#1c2030") for i, t in enumerate(("Warm", "Snow", "Scared", "Grandpa"))]; letters(g, "Juno", .062, TR((-.21, -.018, -.300)) @ M, "#1c2030"); R = random.Random(3); [g.ball(r, (x, -.012, z), "#5f86c4", "plain", (1, .10, 1), nu=14) for x, z, r in ((.0, -.30, .034), (.028, -.315, .026), (.045, -.29, .018), (.012, -.335, .020), (.055, -.32, .010))]
for _k, _f in [(k, v) for k, v in globals().items() if k.startswith("t_") and callable(v)]: setattr(PL, _k, _f)

# ------------------------------------------------------------------ marks of the people
HY, HZ = -(SP.SHY + SP.UA + SP.FA), SP.HIPZ + SP.SHZ      # right wrist at rest: the arm points to -y, the palm looks down
def tube(pts, r, n=8):
    P, F = [], []; pts = [Vector(p) for p in pts]; k = len(pts); r = r if isinstance(r, (list, tuple)) else [r] * k
    for i, p in enumerate(pts): d = pts[min(k - 1, i + 1)] - pts[max(0, i - 1)]; d = d.normalized(); u = d.cross(Vector((.13, .21, .97))).normalized(); v = d.cross(u); P += [tuple(p + (u * math.cos(2 * PI * j / n) + v * math.sin(2 * PI * j / n)) * r[i]) for j in range(n)]
    return P, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(k - 1) for j in range(n)] + [tuple(range(n))[::-1], tuple((k - 1) * n + j for j in range(n))]
def armtube(y0, y1, r0, r1): return tube([(0, y0, HZ), (0, y0 + (y1 - y0) * .33, HZ), (0, y0 + (y1 - y0) * .67, HZ), (0, y1, HZ)], [r0, mix(r0, r1, .33), mix(r0, r1, .67), r1], 18)
_marks = SP.Stick.marks
def marks(s):
    _marks(s); R = s.HR; n = s.nm; line = s.line; mk = lambda k, c, r=.8: SP.skin(f"{n}_{k}", c, rough=r)
    if n in ("Y", "YK"):
        s.line = 0; s.bit("scar", [("geo", *tube([(-.052, HY - .058, HZ - .040), (-.030, HY - .044, HZ - .064), (0, HY - .036, HZ - .074), (.030, HY - .040, HZ - .070), (.056, HY - .054, HZ - .050)], [.007, .011, .012, .011, .007]))], mk("scar", "#fff4dc"), hull=False, bone="handR"); s.line = line
    if n in ("Y", "B", "C", "D"):
        s.line = .014; m = mk("glove", "#262a3a", .9); s.bit("glove", [("ball", .090, (0, HY - .045, HZ), (1, 1.22, 1.)), ("ball", .040, (.055, HY - .040, HZ), (1.35, 1, 1))], m, bone="handR"); s.bit("cuff", [("geo", *armtube(HY + .085, HY - .005, .082, .078))], mk("cuff", "#414862", .9), bone="foreR"); s.line = line
    if n == "Y":
        s.line = .010; s.bit("watch", [("geo", *[[(p[0], -p[1], p[2]) for p in armtube(HY + .075, HY + .035, .072, .072)[0]], [f[::-1] for f in armtube(0, 1, 1, 1)[1]]])], mk("watch", "#2c3448", .5), bone="foreL"); s.bit("dial", [("ball", .038, (0, -HY - .055, HZ + .070), (1, 1, .35))], mk("dial", "#f4f0e0", .3), bone="foreL"); s.line = line
    if n in ("Y", "J", "YK", "JK"):
        s.line = .012; m = s.headm
        O = [("geo", *tube([(.052 * q, HY - .055, HZ), (.075 * q, HY - .105, HZ), (.092 * q, HY - .150 + .010 * abs(q), HZ)], [.026, .022, .017], 10)) for q in (-1, -.36, .30, .95)] + [("geo", *tube([(.050, HY - .010, HZ), (.105, HY - .045, HZ), (.128, HY - .085, HZ)], [.027, .023, .018], 10))]
        C = [("geo", *tube([(.050 * q, HY - .055, HZ + .01), (.056 * q, HY - .108, HZ - .008), (.056 * q, HY - .112, HZ - .060), (.050 * q, HY - .070, HZ - .088)], [.027, .026, .024, .020], 10)) for q in (-1, -.34, .32, .97)] + [("geo", *tube([(.050, HY - .010, HZ - .02), (.080, HY - .040, HZ - .055), (.050, HY - .070, HZ - .090)], [.027, .025, .020], 10))]
        s.bit("open", O, m, bone="handR"); s.bit("gripf", C, m, bone="handR"); s.line = line
        s.line = .018; m = mk("wrap", {"Y": "#7a8fb8", "J": "#b8926a"}.get(n, "#8a8a9a"), .95); Q = []; N = 26; Z = ((HZ + .115, .125, .115), (HZ + .02, .225, .175), (HZ - .16, .27, .215), (HZ - .34, .31, .26), (HZ - .47, .335, .285))
        for z, ry, rx in Z: Q += [(math.cos(a) * rx * -1 - .02, math.sin(a) * ry, z + .012 * math.sin(a * 5)) for a in np.linspace(-2.45, 2.45, N)]
        F = [(i * N + j, i * N + j + 1, (i + 1) * N + j + 1, (i + 1) * N + j) for i in range(len(Z) - 1) for j in range(N - 1)]; s.bit("wrap", [("geo", Q, F)], m, hull=True, bone="chest"); m.use_backface_culling = False; s.line = line
    if n in ("J", "JK"):
        s.line = .020; m = mk("hat", RED, .95); s.bit("hat", [("ball", R * 1.09, (-.012, 0, R * .16), (1, 1, .98))], m); s.cut("hat", lambda v: v.z < R * .26); s.bit("brim", [("geo", *_ring(R * 1.045, .030, R * .30, sq=1.5))], mk("brim", "#c01f26", .95)); s.bit("bobble", [("ball", .070, (-.03, 0, R * 1.32), (1, 1, 1))], mk("bobble", "#fff0ea", .95)); s.line = line
    if n == "G": s.line = .020; s.bit("gcap", [("ball", R * 1.10, (-.010, 0, R * .52), (1.05, 1.02, .52)), ("ball", R * .62, (R * .86, 0, R * .40), (1.05, 1.15, .13))], mk("gcap", "#46526e", .95)); s.line = line
    if n == "Y":
        s.line = .006; m = mk("frost", "#cdeaf8", .5); s.bit("frF", [("geo", *armtube(HY - .02, HY + SP.FA - .02, .071, .076)), ("ball", .079, (0, HY + SP.FA, HZ), (1, 1, 1))], m, hull=False, bone="foreR"); s.bit("frA", [("geo", *armtube(HY + SP.FA + .01, HY + SP.FA + SP.UA - .05, .076, .084))], m, hull=False, bone="armR"); s.bit("frH", [("ball", .088, (0, HY - .035, HZ), (1, 1.2, 1))], m, hull=False, bone="handR"); s.line = line
    if n == "YK":
        s.line = .006; Q = random.Random(4); T = []
        for i in range(46): a = Q.uniform(0, 6.28); r = Q.uniform(.12, .20); T.append(("ball", .021, (math.cos(a) * r, math.sin(a) * r * 1.15, SP.HIPZ + SP.SPINE + Q.uniform(-.07, .06)), (1.35, 1, 1)))
        s.bit("beesA", T[::2], mk("beesA", "#ffd23a"), bone="chest"); s.bit("beesB", T[1::2], mk("beesB", "#2c2430"), bone="chest"); s.line = line
def _ring(R1, r, z, sx=1., sq=1.4, n=40, k=8): return [((R1 + r * math.cos(2 * PI * j / k)) * math.cos(2 * PI * i / n) * sx, (R1 + r * math.cos(2 * PI * j / k)) * math.sin(2 * PI * i / n), z + r * sq * math.sin(2 * PI * j / k)) for i in range(n) for j in range(k)], [(i * k + j, ((i + 1) % n) * k + j, ((i + 1) % n) * k + (j + 1) % k, i * k + (j + 1) % k) for i in range(n) for j in range(k)]
SP.Stick.marks = marks

# ------------------------------------------------------------------ effects
def soft(s, m, r, right, upv, col, a, M=16): s.put("soft", [tuple(m)] + [tuple(m + (right * math.cos(2 * PI * j / M) + upv * math.sin(2 * PI * j / M)) * r * g) for g in (.5, 1.) for j in range(M)], [(0, 1 + j, 1 + (j + 1) % M) for j in range(M)] + [(1 + j, 1 + M + j, 1 + M + (j + 1) % M, 1 + (j + 1) % M) for j in range(M)], col, [a] + [a * .55] * M + [0.] * M)
def f_breath(s, e, t, tr, R, at, K, cam, right, upv, vd, CAST):
    if t > e.get("dur", 99): return
    c = CAST[e["who"]]; ev = e.get("every", 1.1); fw = (c.HD.to_3x3() @ Vector((1, 0, 0))).normalized()
    for q in range(3):
        a = t - (int(t / ev) - q) * ev; T_ = min(1.3, ev * 1.5)
        if 0 <= a < T_ and t - a >= 0: u = a / T_; soft(s, c.headP + fw * (.24 + .42 * (1 - (1 - u) ** 2)) * c.k + Vector((0, 0, -.05 + .16 * u)), (.05 + .20 * u) * K, right, upv, "#eef4ff", .55 * (1 - u))
def f_steam(s, e, t, tr, R, at, K, cam, right, upv, vd, CAST):
    for q in range(e.get("n", 5)): u = ((t + 3) / 1.7 + q * .23) % 1; soft(s, Vector(at) + Vector((.03 * math.sin(t * 2 + q * 2 + u * 4), 0, .30 * u)) * K, (.025 + .06 * u) * K, right, upv, "#f4f0ea", .50 * math.sin(PI * u))
def f_smoke(s, e, t, tr, R, at, K, cam, right, upv, vd, CAST):
    for q in range(e.get("n", 7)): u = (t / 1.5 + q * .15) % 1; t / 1.5 + q * .15 - u >= .0 and soft(s, Vector(at) + Vector((.06 * math.sin(t * 1.5 + q * 2 + u * 3), 0, .75 * u)) * K, (.04 + .13 * u) * K, right, upv, e.get("col", "#4a4650"), .75 * math.sin(PI * min(1, u * 1.15 + .05)))
def f_flames(s, e, t, tr, R, at, K, cam, right, upv, vd, CAST):
    w = e.get("w", .5)
    if t > e.get("dur", 99): return
    for q in range(e.get("n", 9)):
        x = R.uniform(-w, w); h = R.uniform(.5, 1.) * K; ph = R.uniform(0, 6); h *= .8 + .3 * math.sin(tr * 7 + ph); b = .16 * K * R.uniform(.7, 1.2); c = Vector(at) + right * x + Vector((0, 0, 0)); sw = right * .10 * K * math.sin(tr * 5 + ph)
        for k, col, a in ((1., "#ff5a1a", .85), (.62, "#ffb02a", .9), (.32, "#fff0a0", .95)):
            P = [c - right * b * k, c - right * b * .85 * k + Vector((0, 0, h * .35 * k)) + sw * .2, c + Vector((0, 0, h * k)) + sw, c + right * b * .85 * k + Vector((0, 0, h * .35 * k)) + sw * .2, c + right * b * k]; s.put("glow" if k < .5 else "soft", [tuple(p - vd * .01 / k) for p in P], [(0, 1, 2, 3, 4)], col, a)
def f_splash(s, e, t, tr, R, at, K, cam, right, upv, vd, CAST):
    for q in range(e.get("n", 26)):
        v = Vector((R.normal(0, 1.1), R.normal(0, .8), R.uniform(1.2, 4.2))) * math.sqrt(K); p = Vector(at) + v * t + Vector((0, 0, -4.9 * t * t)); r = R.uniform(.02, .06) * K
        if p.z > at[2] - .05 and t < 1.3: s.lump(BALL, tuple(p), (r * .8, r * .8, r * (1 + .25 * abs(v.z - 9.8 * t))), "#bfe0f2", line=.007)
    for i in range(3): t > .12 * i and s.f_ring(dict(flat=1, col="#d8ecfa", dur=1.4), t - .12 * i, tr, R, (at[0], at[1], at[2] + .01), K * (.55 + .2 * i), cam, right, upv, vd, CAST)
def f_bubbles(s, e, t, tr, R, at, K, cam, right, upv, vd, CAST):
    D = e.get("dur", 99); n = e.get("n", 26); fr = e.get("still"); t = min(t, fr) if fr is not None else t
    for q in range(n):
        per = R.uniform(1.3, 2.4); t0 = R.uniform(0, per); dx, dy, r = R.normal(0, .10), R.normal(0, .10), R.uniform(.010, .034) * K; k = math.floor((t - t0) / per); a = t - t0 - k * per
        if k < 0 or t - a > D: continue
        z = .75 * a + .12 * a * a; p = Vector(at) + Vector((dx + .22 * a + .04 * math.sin(a * 6 + q), dy, z))
        if p.z < CEIL - .05: s.lump(BALL, tuple(p), r * min(1, a * 5 + .2), "#a8dcf0", line=.006); s.put("glow", BALL[0] * r * .30 + np.array(p - right * r * .35 + upv * r * .4 - vd * r), BALL[1], "#ffffff")
def f_drift(s, e, t, tr, R, at, K, cam, right, upv, vd, CAST):
    """grains in the water, all go to the right. still=second at which everything stops"""
    n = e.get("n", 150); b = e.get("box", (4.2, 3., 2.8)); C = cam + vd * e.get("d", 3.6); fr = e.get("still"); u = tr if fr is None else (tr if tr < fr else fr + .25 * (1 - math.exp(-(tr - fr) * 4))); U, W = R.uniform(-1, 1, (n, 3)), R.uniform(0, 1, (n, 3))
    for q in range(n):
        x = C.x + ((U[q][0] + 1) * b[0] + u * e.get("v", .62) * (.7 + .6 * W[q][0])) % (2 * b[0]) - b[0]; p = Vector((x, C.y + U[q][1] * b[1], C.z + U[q][2] * b[2] + .05 * math.sin(u * 1.1 + q))); d = (p - cam).length; r = .005 + .010 * W[q][1]
        if d > .7: s.put("soft", [tuple(p + right * r * 1.8), tuple(p + upv * r), tuple(p - right * r * 1.8), tuple(p - upv * r)], [(0, 1, 2, 3)], "#d4eefa", .62 * min(1, (d - .7) / .8))
def f_panefall(s, e, t, tr, R, at, K, cam, right, upv, vd, CAST):
    rain = e.get("kind") == "rain"
    for q in range(e.get("n", 60)):
        x = -.83 + R.uniform(0, 1.36); v = R.uniform(2.6, 3.6) if rain else R.uniform(.22, .42); z = 2.27 - ((R.uniform(0, 1.14) + tr * v) % 1.14); y = 2.375
        if rain: s.put("soft", [(x, y, z), (x + .008, y, z), (x + .008, y, min(2.27, z + .11)), (x, y, min(2.27, z + .11))], [(0, 1, 2, 3)], "#e8f4ff", .6)
        else: r = R.uniform(.010, .020); x += .03 * math.sin(tr * 1.3 + q); s.put("soft", [(x - r, y, z), (x, y, z - r), (x + r, y, z), (x, y, z + r)], [(0, 1, 2, 3)], "#ffffff", .95)
def f_heap(s, e, t, tr, R, at, K, *_):
    """a lot of snow falls from a tree"""
    for q in range(e.get("n", 60)):
        x, y, z0, r, d = R.uniform(-1, 1) * K, R.uniform(-.6, .6) * K, R.uniform(0, 1.4), R.uniform(.05, .17) * K, R.uniform(0, .45); a = max(0., t - d); z = at[2] + z0 - 4.9 * a * a; f = r * .5; s.lump(BALL, (at[0] + x, at[1] + y, max(f, z)), (r, r, r * (1 if z > f else .55)), "#f2f6ff", line=.008)
def f_storm(s, e, t, tr, R, at, K, cam, right, upv, vd, CAST):
    """wind to the right: long streaks, and now and then a leaf or a piece of paper that tumbles. n, box=(half width, half depth, height)"""
    n = e.get("n", 200); b = e.get("box", (9, 5, 7)); C = e.get("c", (0, 0)); U, W = R.uniform(0, 1, (n, 3)), R.uniform(0, 1, (n, 3))
    for q in range(n):
        v = 9 + 6 * W[q][0]; x = C[0] - b[0] + (U[q][0] * 2 * b[0] + tr * v) % (2 * b[0]); z = .1 + U[q][2] * b[2] + .18 * math.sin(tr * 3 + q); p = Vector((x, C[1] + (U[q][1] * 2 - 1) * b[1], z)); d = (p - cam).length
        if d < 1.6: continue
        if q % 14: s.streak("soft", p - Vector((.35 + .5 * W[q][1], 0, .05)), p, .006 + .006 * W[q][2], "#dfe6f0", cam, .38 * min(1, (d - 1.6) / 1.5))
        else: m = Matrix.Rotation(tr * (6 + 5 * W[q][1]) + q, 3, Vector((U[q][0], U[q][1] + .1, .5)).normalized()); r = .07 + .07 * W[q][2]; s.put("solid", [tuple(p + m @ Vector(o) * r) for o in ((1, .7, 0), (-1, .7, .1), (-1, -.7, 0), (1, -.7, -.1))], [(0, 1, 2, 3)], ("#d8d2c0", "#8a5a38", "#6d7f4a")[q // 14 % 3])
for _f in (f_breath, f_steam, f_smoke, f_flames, f_splash, f_bubbles, f_drift, f_panefall, f_heap, f_storm): setattr(Fx, _f.__name__, _f)

# ------------------------------------------------------------------ what this film puts on every picture
G_, OWN = {}, []
def own(o): o.hide_render = True; OWN.append(o); bpy.context.scene.collection.objects.link(o); return o
def light_(col, size): d = bpy.data.lights.new("own", "POINT"); d.color = lin(col)[:3]; d.energy = 0; d.shadow_soft_size = size; return own(bpy.data.objects.new("own", d))
def init(CAST):
    G_["fire"], G_["scar"], G_["scr"] = light_("#ff8a3a", .30), light_("#ffd9a0", .10), light_("#a8d4ff", .08); a = len(stick_build.MADE); g = Big(); g.box((.152, .074, .003), (0, 0, .0155), "#7fc0f0", "glow", .001, a=1.7); letters(g, "GRANDPA", .0140, TR((.030, 0, .0180)) @ PAGE, "#10203a", "plain", font=None, align="CENTER", depth=.0006); g.ball(.017, (-.040, .0, .0185), "#4ad07a", "glow", (1, 1, .1), nu=14, a=1.6); o = g.make("screen", ink=0); del stick_build.MADE[a:]; o.hide_render = True; OWN.append(o); G_["screen"] = o; bpy.context.view_layer.update()
def state(K, tr): return K if not isinstance(K, list) else [v for a, v in K if a <= tr or a == K[0][0]][-1]
def move(s, tr, T, CAST, kv):
    """called by the engine for every picture"""
    if not G_: init(CAST)
    for o in OWN: o.hide_render = True
    F = s.get; ps = s["set"]; look = s["look"] if isinstance(s["look"], str) else s["look"][0 if tr < (s["look"][2] + s["look"][3]) / 2 else 1]; ex = 2 ** bpy.context.scene.view_settings.exposure; off = set(F("without") or ())
    # ---- which parts of the place are seen
    want = set(F("show") or ()); gone = set()
    if ps == "lake": want.add("ice_" + state(F("ice", "all"), tr)); (kv(F("crack"), tr, 0.) > .01) and want.add("crackline")
    if ps == "kitchen": want.add("pane_" + (F("pane") or DAYPANE.get(look, "dusk")))
    if ps == "garden": gone.add("summer" if look == "white" else "winter")
    if ps == "under" and F("lid") is not None: want.add("lidslab")
    fk = kv(F("fire"), tr, {"kitwarm": 1., "kitmorn": .9, "kitthin": .5, "kitwinter": .9, "kitspring": .7}.get(look, 0.)); ps == "kitchen" and fk > .04 and want.add("hot")
    for t, a, b in F("swap") or (): (want.add(b), gone.add(a)) if tr >= t else want.discard(b)
    H = HIDDEN.get(ps, set())
    for o in SETS[ps]:
        n = o.get("name", "")
        if n in H or n in gone or n in ("summer", "winter") or any(n == a for _, a, _b in F("swap") or ()): o.hide_render = (n in H and n not in want) or n in gone or n in off
        if o.get("line"): continue
        if n == "hourh" or n == "minh": h = kv(F("clock", 7.2), tr); o.matrix_world = TR((CLOCK[0], 2.328 if n == "hourh" else 2.322, CLOCK[2])) @ RY(2 * PI * (h / 12 if n == "hourh" else h % 1))
        elif n == "crackline": k = kv(F("crack"), tr, 0.); o.matrix_world = TR((-5.6, .2, 0)) @ Matrix.Diagonal((max(.02, k), .4 + .6 * k, 1, 1))
        elif n == "lidslab": k = kv(F("lid"), tr, 0.); o.matrix_world = TR((-2.9 * (1 - k), .1, CEIL - .10)) @ RZ(.3 * (1 - k))
        elif n == "roof" and ps == "fire": k = kv(F("roofdown"), tr, 0.); o.matrix_world = TR((0, .3 * k, 3.4 - 2.5 * k * k)) @ RX(.22 * k) @ RY(.06 * k)
        elif n == "swingseat": k = kv(F("swing"), tr, 0.); o.matrix_world = TR((7.6, .9, 2.33)) @ RX(.42 * k * math.sin(tr * 2.3 + .6))
    if ps == "kitchen" and fk > .02: o = G_["fire"]; o.hide_render = False; o.location = (1.02, .30, .62); o.data.energy = 58 * fk * (1 + .07 * math.sin(T * 9) + .05 * math.sin(T * 23.7))
    # ---- people: what they wear at this moment
    for n in s["act"]:
        c = CAST[n]; B = c.ob; say = lambda k, on: [setattr(B[q], "hide_render", not on) for q in (k, k + "_ink") if q in B]; f = F("fingers") or {}; g_ = kv((F("glove") or {}).get(n), tr, 1. if n == "Y" else 0.) > .5; [say(q, g_) for q in ("glove", "cuff")]; fi = None if g_ else state(f.get(n), tr); say("open", fi == "open"); say("gripf", fi == "grip")
        h = not (F("hatoff") or {}).get(n); [say(q, h) for q in ("hat", "brim", "bobble")]; say("gcap", not (F("nocap") or {}).get(n)); say("wrap", bool((F("wrap") or {}).get(n))); [say(q, bool((F("bees") or {}).get(n))) for q in ("beesA", "beesB")]
        if "frF" in B: k = kv(F("frost"), tr, 0.); say("frH", k > .08); say("frF", k > .35); say("frA", k > .7)
        if "scar" in B:
            k = kv(F("ache"), tr, 0.); say("scar", not g_); m = B["scar"].data.materials[0].node_tree.nodes["own"]; m.outputs[0].default_value = (1.25 + 5. * k * (1 + .12 * math.sin(T * 13))) / max(.6, ex * .8)
            if k > .03 and not g_: o = G_["scar"]; o.hide_render = False; o.location = c.hw[1] + (Vector(bpy.context.scene.camera.location) - c.hw[1]).normalized() * .16; o.data.energy = 3.6 * k * (1 + .10 * math.sin(T * 13))
    # ---- things at free places
    for k, K in (F("lay") or {}).items(): v = kv(K, tr); x, y, z, a, b, c = (*v, 0, 0, 0)[:6]; THINGS[k].matrix_world = TR((x, y, z)) @ RZ(math.radians(c)) @ RY(math.radians(b)) @ RX(math.radians(a)) @ Matrix.Scale(kv((F("size") or {}).get(k), tr, 1.), 4)
    p = next((q for q in s["hold"] if q.startswith("phone")), None); k = kv(F("screen"), tr, 0.)
    if p and k > .3: o = G_["screen"]; o.hide_render = False; M = THINGS[p].matrix_world; o.matrix_world = M; o = G_["scr"]; o.hide_render = False; o.location = M @ Vector((0, 0, .16)); o.data.energy = 5 * k
