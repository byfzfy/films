"""Place, umbrella, rain and running colour of "Big Enough for Both of Us". FINISHED: the animators use it and do not change it (every change here draws all scenes again).
PLACE   rainlane: one street along y. Far corner with a lamp at y 30, the door on the right side at y 0. Pavement x -1.1 .. 2.9 at z 0, kerb x -1.18, running water x -1.55 .. -1.26, road to x -7.
  steps |y| < .9: x 1.15, 1.50, 1.85, each .15 high, landing z .45 to the door at x 2.9.   HANDLE = the point for a hand on the door handle.   STEPPUD = middle of the puddle in the way
LOOKS   eve1 eve2 eve3 porch morning
FIELDS a scene may carry (seconds of the scene, keys = [(s, value), ...], soft in between; a plain number also works)
  um=dict(by="P", hands={"P": ("L", 0.)}, k=[(s, dx, dy, height, leanx, leany), ...], gust=keys 0..1)
        the umbrella. dx, dy, height: where the grip is, counted from the feet of `by` in directions of the WORLD (x right, y away); by=None: a point of the world.
        leanx in radians: + = leans to the picture right (over M), - = to the left (over P). leany + = to the back.   gust: the cloth beats and one side is blown up
        hands={person: (hand, metres above the grip[, keys 0..1])}: that hand is put on the handle, 1 = holds, 0 = free. The first one carries it.
  wash={"P": keys}      how far the grey has eaten its way over the OUTER half: .05 nothing, .30 hand to elbow, .47 whole arm and shoulder, 1.1 half of him from head to foot
  run={"P": keys}       how much colour runs down the outer arm and falls from the hand, 0..1 (P blue, M yellow)
  street=dict(blue=, yel=, gut=, pool=, pud=, wide=, front=)     colour in the wet: blue trail on P's side, yellow trail on M's side, kerb water, pool at the foot of the steps, puddles (all 0..1),
        wide = width of the trails (1), front="P": only behind him (y larger than his), or a number / keys for that y
  rain=dict(n=, slant=)  drops in the air (460), slant + = blown to the picture right (number or keys). It rains by itself in every scene and nobody gets wet under the umbrella
  splash=[(second, (x, y), "blue" | "yel" | "water", size), ...]       water jumps up from the ground
  bead=[(second it lands, (x, y), "blue" | "yel"), ...]                one big drop falls and leaves a spot of colour"""
import math, random, sys
import bpy, numpy as np
from mathutils import Matrix, Vector
from stick_places import *
import stick_places as PL, stick_fx, stick_looks, stick_people as SP
from stick_looks import mood
BLUE, YEL, GREY = "#1f7dff", "#ffc21a", "#a3a6ad"; COLS = dict(blue=BLUE, yel=YEL, water="#a9c2e4")
OUTER = dict(P=-1, M=1)      # which side of the body is the wet one: P his right, M his left
HANDLE = (2.79, -.34, 1.45); STEPPUD = (.02, 6.05); DROPR = 9.8
_rain = dict(mist=.25, fogat=5., foglen=20., lamps=1.)
LOOKS = dict(
    eve1=mood("rain", low="#5a6a90", high="#2a3558", sky=1.45, fog="#465478", key=130, keycol="#a9bbe6", flat=.52, rimc="#c4d4ff", tint="#eef2fb", exp=.95, **_rain),
    eve2=mood("rain", low="#47527a", high="#1f2745", sky=1.35, fog="#384468", key=120, keycol="#9fb0e0", flat=.49, rimc="#b8caff", tint="#e8edfa", exp=.95, **_rain),
    eve3=mood("storm", low="#3a4560", high="#161d30", sky=1.25, fog="#2f3a54", key=110, flat=.46, rimc="#a8bcf0", tint="#e2e9f8", exp=.95, mist=.4, fogat=4., foglen=15., lamps=1.),
    porch=mood("rain", low="#323b58", high="#141a2e", sky=1.15, fog="#28314c", key=85, keycol="#93a5d2", flat=.50, rimc="#ffcf96", rimk=90, rim=.8, tint="#fff0de", exp=.95, mist=.2, fogat=5., foglen=20., lamps=1.5),
    morning=mood("cold", low="#cfd9e0", high="#93a5b8", sky=1.0, sun=.5, key=70, fog="#a9b8c4", fogat=5., foglen=22., fogk=.85, mist=.2, lamps=.25, flat=.86, rimc="#ffffff", rimk=30, rim=.35, tint="#fbfaf6", exp=.08))
stick_looks.DEFAULT.update(rainlane="eve1")
SHN = lambda k, d=0.: shared("fr_" + k, d)

# ------------------------------------------------------------------ own surfaces: wet colour on stone, kerb water, puddles
def _nodes(m):
    n, l = m.node_tree.nodes, m.node_tree.links
    def M(op, *a, clamp_=False):
        q = n.new("ShaderNodeMath"); q.operation = op; q.use_clamp = clamp_
        for k, v in enumerate(a): l.new(v, q.inputs[k]) if not isinstance(v, (int, float)) else setattr(q.inputs[k], "default_value", v)
        return q.outputs[0]
    def soft(x, a, b): q = n.new("ShaderNodeMapRange"); q.interpolation_type = "SMOOTHSTEP"; l.new(x, q.inputs[0]); q.inputs[1].default_value, q.inputs[2].default_value = a, b; return q.outputs[0]
    def grain(vec, sc, det=2.): t = n.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = sc; t.inputs["Detail"].default_value = det; l.new(vec, t.inputs["Vector"]); return t.outputs[0]
    def xyz(x, y, z=0.): q = n.new("ShaderNodeCombineXYZ"); [l.new(v, q.inputs[i]) if not isinstance(v, (int, float)) else setattr(q.inputs[i], "default_value", v) for i, v in enumerate((x, y, z))]; return q.outputs[0]
    def rgbmix(f, a, b):
        q = n.new("ShaderNodeMix"); q.data_type = "RGBA"; I = [s for s in q.inputs if s.type == "RGBA"]; l.new(f, q.inputs[0])
        for s, v in zip(I, (a, b)): l.new(v, s) if not isinstance(v, (str, tuple)) else setattr(s, "default_value", (*lin(v)[:3], 1))
        return next(s for s in q.outputs if s.type == "RGBA")
    return n, l, M, soft, grain, xyz, rgbmix
def num(m, k): return number(m, "fr_" + k, 0.)
def watery(kind):
    """kind: paint = see-through colour that lies on the wet stone, gutter = running water, puddle"""
    m = bpy.data.materials.new("fr_" + kind); m.use_nodes = True; n, l, M, soft, grain, xyz, rgbmix = _nodes(m); b = n["Principled BSDF"]; o = n["Material Output"]; g = n.new("ShaderNodeNewGeometry"); s = n.new("ShaderNodeSeparateXYZ"); l.new(g.outputs["Position"], s.inputs[0]); X, Y = s.outputs[0], s.outputs[1]; T = number(m, "time")
    flow = M("SUBTRACT", Y, M("MULTIPLY", T, .55)); wob = M("SUBTRACT", grain(xyz(M("MULTIPLY", X, .6), flow), 1.3), .5); fine = grain(xyz(M("MULTIPLY", X, 5.), M("MULTIPLY", flow, 1.1)), 1.6, 3.); behind = soft(M("SUBTRACT", Y, num(m, "front")), 0., .45)
    b.inputs["Roughness"].default_value = .09; b.inputs["Specular IOR Level"].default_value = .8; bu = n.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = .35; bu.inputs["Distance"].default_value = .03; l.new(grain(xyz(M("MULTIPLY", X, 3.), flow, M("MULTIPLY", T, .3)), 3.2, 3.), bu.inputs["Height"]); l.new(bu.outputs[0], b.inputs["Normal"]); em = M("MULTIPLY", number(m, "flat", .5), 1.25)
    if kind == "paint":
        def trail(x0, k):
            wd = M("MULTIPLY", num(m, "wide"), M("ADD", .10, M("MULTIPLY", k, .17))); d = M("DIVIDE", M("ABSOLUTE", M("SUBTRACT", M("SUBTRACT", X, x0), M("MULTIPLY", wob, .42))), M("MAXIMUM", wd, .01)); return M("MULTIPLY", M("MULTIPLY", M("SUBTRACT", 1., soft(d, .55, 1.15)), soft(M("ADD", fine, M("MULTIPLY", k, .28)), .40, .62)), soft(k, 0., .35))
        blue, yel = num(m, "blue"), num(m, "yel"); side = M("MULTIPLY", soft(M("ADD", grain(xyz(.3, M("MULTIPLY", Y, 1.)), 1.1), M("MULTIPLY", blue, .10)), .60, .66), M("MULTIPLY", M("SUBTRACT", 1., soft(X, -.75, -.5)), soft(blue, .2, .9)))   # little streams that find the kerb
        A = M("MULTIPLY", M("MAXIMUM", trail(-.70, blue), M("MULTIPLY", side, soft(fine, .30, .5))), behind); px, py = M("SUBTRACT", X, .28), M("MULTIPLY", M("ADD", Y, .12), .8); r = M("SQRT", M("ADD", M("MULTIPLY", px, px), M("MULTIPLY", py, py))); pool = M("SUBTRACT", 1., soft(M("ADD", r, M("MULTIPLY", wob, .5)), .55, .66)); way = M("MULTIPLY", M("SUBTRACT", 1., soft(M("ABSOLUTE", M("SUBTRACT", M("ADD", X, M("MULTIPLY", Y, .55)), M("ADD", .10, M("MULTIPLY", wob, .4)))), .16, .24)), M("MULTIPLY", soft(Y, -.1, .2), M("SUBTRACT", 1., soft(Y, 1.3, 1.6))))
        A = M("MAXIMUM", A, M("MULTIPLY", M("MAXIMUM", pool, way), num(m, "pool"))); B = M("MULTIPLY", trail(.78, yel), behind); col = rgbmix(soft(M("SUBTRACT", B, A), -.05, .05), BLUE, YEL); l.new(col, b.inputs["Base Color"]); l.new(col, b.inputs["Emission Color"]); l.new(M("MULTIPLY", em, .75), b.inputs["Emission Strength"]); t = n.new("ShaderNodeBsdfTransparent"); x = n.new("ShaderNodeMixShader"); l.new(M("MULTIPLY", M("MAXIMUM", A, B), .88), x.inputs[0]); l.new(t.outputs[0], x.inputs[1]); l.new(b.outputs[0], x.inputs[2]); l.new(x.outputs[0], o.inputs[0]); m.surface_render_method = "BLENDED"
    else:
        k = num(m, "gut" if kind == "gutter" else "pud"); f = M("MULTIPLY", soft(M("ADD", fine, M("MULTIPLY", k, .55)), .52, .80), soft(k, 0., .3)); f = M("MULTIPLY", f, soft(M("SUBTRACT", Y, num(m, "gfront")), 0., .8)) if kind == "gutter" else f; col = rgbmix(f, "#26324c", BLUE); foam = soft(fine, .70, .80); col2 = rgbmix(M("MULTIPLY", foam, .5 if kind == "gutter" else .15), col, "#b9cdea"); l.new(col2, b.inputs["Base Color"]); l.new(col2, b.inputs["Emission Color"]); l.new(M("MULTIPLY", em, M("ADD", .12, M("MULTIPLY", f, .62))), b.inputs["Emission Strength"])
    return airy(m)
def flat(name, P, F, mat): me = bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in P], [], F); me.materials.append(mat); me.polygons.foreach_set("use_smooth", [True] * len(F)); me.update(); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.visible_shadow = False; o["name"] = name; return card(o)

# ------------------------------------------------------------------ the street
def steps(x, y): return sum(.15 * ss((x - a + .05) / .10) for a in (1.15, 1.50, 1.85)) if abs(y) < .92 else 0.
def turned(o, x, deg): o.matrix_world = TR((x, 0, 0)) @ RZ(math.radians(deg)); return o
def tarp(g, x, y, c):
    """a parked car under a cover"""
    for w, d, h, z, dy in ((1.62, 3.7, .62, .44, 0), (1.42, 2.1, .55, .92, .15)): g.box((w, d, h), (x, y + dy, z - .12), c, "cloth", .20, n=3)
    [g.rod((x + a * .62, y + b * 1.15, .14), (x + a * .80, y + b * 1.15, .14), .27, "#14161f", "rubber", nu=18) for a in (1, -1) for b in (1, -1)]
@place("rainlane")
def rainlane():
    GROUND["rainlane"] = steps; R = random.Random(3); Y0, Y1 = -22., 34.
    g = Big(); tiles(g, (-1.10, 2.90), (Y0, Y1), "#59607a", "#4e556d", .50, "wet"); g.make("pavement", ink=.004); g = Big(); [g.box((.17, 1.18, .22), (-1.185, Y0 + .6 + 1.2 * i, -.06), vary("#8b91a4", .10), "concrete", .025) for i in range(47)]; g.make("kerb", ink=.006)
    g = Big(); g.box((6.0, Y1 - Y0 + 8, .06), (-4.2, 6, -.15), "#2c3142", "wet", .004, n=1); [g.box((.10, 1.3, .004), (-4.1, Y0 + 2.7 * i, -.118), "#8f8c80", "wet", .001, n=1) for i in range(22)]; g.box((1.6, Y1 - Y0, .10), (-7.9, 6, -.05), "#4a5068", "wet", .01, n=1); g.make("road", ink=0)
    xs = np.linspace(-1.60, -1.262, 5); ys = np.linspace(Y0, Y1, 60); flat("gutter", [(x, y, -.108) for y in ys for x in xs], [(5 * j + i, 5 * j + i + 1, 5 * j + i + 6, 5 * j + i + 5) for j in range(59) for i in range(4)], watery("gutter")); flat("paint", [(-1.10, Y0, .006), (1.14, Y0, .006), (1.14, Y1, .006), (-1.10, Y1, .006)], [(0, 1, 2, 3)], watery("paint")); PM = watery("puddle")
    for i, (x, y, w, d) in enumerate(((*STEPPUD, .98, .52), (1.7, 9.6, .8, .7), (1.5, 14.4, .7, .9), (-.2, 21.5, .9, .8), (1.3, 19., .7, .6), (1.9, 3.6, .7, .8), (.9, -3.2, .9, .7), (-3.0, 5.0, 1.3, 1.0), (-2.6, 15.5, 1.1, 1.4))): z = .009 if x > -1.2 else -.112; flat("puddle", [(x, y, z)] + [(x + math.cos(a) * w * k / 2, y + math.sin(a) * d * k / 2, z) for j in range(40) for a in [2 * PI * j / 40] for k in [1 + .10 * math.sin(3 * a + i) + .06 * math.sin(5 * a + 2 * i)]], [(0, 1 + j, 1 + (j + 1) % 40) for j in range(40)], PM)
    C = ("#5d4a5c", "#4f5570", "#66504a", "#474f63")
    g = Big(); y = -4.6      # right side, local x = -y. The house with the door is empty between -2.3 and 2.3
    for i, (cx, w, h) in enumerate(((-31.7, 4.6, 6.6), (-26.9, 4.7, 7.8), (-22.1, 4.7, 6.2), (-17.3, 4.7, 7.4), (-12.5, 4.7, 5.8), (-7.7, 4.7, 7.6), (-3.85, 2.8, 6.4), (4.7, 4.6, 7.4), (9.5, 4.7, 6.2), (14.3, 4.7, 7.6), (19.1, 4.7, 6.4))): house(g, cx, w, h, C[i % 4], y=0., lit=.10, door=None if i in (5, 6) else 1)
    turned(g.make("houses", ink=.006), 2.9, -90); g = Big()
    for i in range(12): house(g, -19.5 + i * 4.8, 4.7, (6.4, 7.6, 5.9, 8.0)[(i * 3) % 4], C[(i + 2) % 4], y=0., lit=.12, door=i % 3)
    turned(g.make("houses", ink=.006), -8.6, 90)
    g = Big(); [house(g, -10.2 + i * 4.8, 4.7, (7.0, 8.2, 6.4, 7.6, 6.8)[i], C[i % 4], y=34., lit=.25, door=1) for i in range(5)]; g.make("corner", ink=.006); g = Big(); [house(g, -10.2 + i * 4.8, 4.7, (7.0, 8.2, 6.4, 7.6, 6.8)[i], C[i % 4], y=22., lit=.12, door=1) for i in range(5)]; g.make("end", ink=.006).matrix_world = RZ(PI)
    # the house with the door
    g = Big(); bricks(g, -2.40, 2.40, 0, 7.8, 0., "#6d4a44", bw=.52, bh=.21); g.box((5.0, .34, .20), (0, -.06, 7.88), "#86604f", "concrete", .02); g.box((4.8, .10, .34), (0, -.06, .17), "#3d3f4c", "concrete", .02); [window(g, x, -.12, z, .82, 1.2, "#9a8c78", "#26304a" if (x, z) != (-1.4, 4.4) else "#ffc978", .35 if (x, z) != (-1.4, 4.4) else 1.3) for x in (-1.4, 0, 1.4) for z in (4.4, 6.5)]; [window(g, x, -.12, 2.0, .74, 1.15, "#9a8c78", "#26304a", .35) for x in (-1.78, 1.78)]
    g.box((1.20, .14, 2.30), (0, -.04, 1.60), "#d8ccb4", "wood", .02); g.box((1.0, .10, 2.05), (0, -.08, 1.475), "#7a2f36", "wood", .015); [g.box((.36, .04, h), (a * .23, -.135, z), "#8d3b41", "wood", .02) for a in (1, -1) for z, h in ((.98, .72), (1.95, .85))]; g.box((.90, .03, .16), (0, -.10, 2.64), "#ffc070", "glow", .01, a=.9); g.rod((.34, -.11, 1.45), (.34, -.17, 1.45), .022, "#e8bd5c", "metal"); g.rod((.35, -.17, 1.45), (.20, -.17, 1.45), .019, "#e8bd5c", "metal"); g.box((.07, .02, .20), (.34, -.125, 1.42), "#e8bd5c", "metal", .008)
    g.box((1.9, 1.15, .09), (0, -.60, 3.02), "#4a4f66", "metal", .02, rot=RX(.10)); [g.rod((a * .85, -.04, 2.55), (a * .85, -.95, 2.98), .025, "#2b2e3a", "metal") for a in (1, -1)]; g.rod((0, -.55, 2.98), (0, -.55, 2.86), .018, "#2b2e3a", "metal"); g.rod((0, -.55, 2.86), (0, -.55, 2.74), .05, "#2b2e3a", "metal", r2=.15); g.ball(.075, (0, -.55, 2.72), "#ffe0a4", "glow", a=9.); turned(g.make("doorhouse", ink=.006), 2.9, -90)
    g = Big()
    for i, x in enumerate((1.15, 1.50, 1.85)): g.box((2.95 - x, 1.8, .15), ((x + 2.95) / 2, 0, .075 + .15 * i), vary("#8a8fa2", .05), "concrete", .015); g.box((.05, 1.82, .03), (x + .02, 0, .135 + .15 * i), "#a7abba", "concrete", .010)
    g.box((.62, .9, .02), (2.42, 0, .462), "#3b3340", "cloth", .008); g.make("steps", ink=.007); g = Big()
    for s_ in (.86,): g.rod((1.22, s_, .15), (1.22, s_, 1.05), .022, "#23263a", "metal"); g.rod((1.92, s_, .45), (1.92, s_, 1.35), .022, "#23263a", "metal"); g.rod((1.22, s_, 1.05), (1.92, s_, 1.35), .026, "#23263a", "metal"); g.rod((1.92, s_, 1.35), (2.85, s_, 1.35), .026, "#23263a", "metal"); [g.rod((x, s_, steps(x, 0)), (x, s_, z), .012, "#23263a", "metal", nu=6) for x, z in ((1.45, 1.15), (1.68, 1.25), (2.2, 1.35), (2.5, 1.35))]
    o = g.make("rail", ink=.007); [q.__setitem__("name", "rail") for q in (o, *o.children)]   # without=("rail",) takes the handrail away where the camera goes through it
    # things of the street
    g = Big()
    for y in (1.35, -1.35): g.rod((2.55, y, 0), (2.55, y, .36), .15, "#a8583c", "stone", r2=.20); [g.rod((2.55, y, .34), (2.55 + math.cos(a) * .24, y + math.sin(a) * .24, .80 + .10 * (i % 3)), .018, "#3f6a48", "leaf", r2=.05) for i, a in enumerate(np.linspace(0, 6, 9))]
    for y in (9.6, 24.2, -9.): g.rod((-1.0, y, 0), (-1.0, y, .85), .045, "#2b2e3a", "metal"); g.ball(.06, (-1.0, y, .87), "#2b2e3a", "metal")
    for y in (11.4,): [g.box((.10, 1.6, .035), (2.32 + .13 * i, y, .46), "#6b4a34", "wood", .01) for i in range(3)]; [g.box((.04, 1.6, .10), (2.70, y, .64 + .14 * i), "#6b4a34", "wood", .01) for i in range(2)]; [g.box((.44, .05, .44), (2.48, y + a * .62, .22), "#2b2e3a", "metal", .01) for a in (1, -1)]
    g.rod((2.55, 7.6, 0), (2.55, 7.6, .82), .24, "#4d5a5e", "metal", nu=20); g.rod((2.55, 7.6, .82), (2.55, 7.6, .88), .26, "#5d6b70", "metal", nu=20); g.box((.44, .30, .04), (-1.40, 3.0, -.09), "#1b1d26", "metal", .004); [g.rod((2.82, y, 0), (2.82, y, 6), .045, "#3a4058", "metal") for y in (2.55, 5.3, 14.9, 19.7, -2.55)]; tarp(g, -3.3, 12.2, "#5a6484"); tarp(g, -6.6, 4.4, "#6a5a5e"); tarp(g, -3.3, 24.0, "#565f70"); tarp(g, -6.6, -8., "#5a6484")
    for x, y in ((-1.02, 30.), (-7.3, 17.)): g.rod((x, y, -.05), (x, y, 4.0), .06, "#2b2e3a", "metal", r2=.045); g.rod((x, y, 4.0), (x + .7, y - .1, 4.25), .032, "#2b2e3a", "metal"); g.rod((x + .7, y - .1, 4.28), (x + .7, y - .1, 4.10), .07, "#2b2e3a", "metal", r2=.22)
    g.ball(.12, (-.32, 29.9, 4.06), "#ffe2b0", "glow", a=6.); [g.rope([(-8.5, y, 6.3), (-5, y + .2, 5.8), (-2, y + .3, 5.6), (2.9, y + .5, 6.2)], .014, "#171a26", "rubber", nu=5) for y in (8.2, 16.8, 25.5)]; g.make("things")
    g = Big()
    for i, (x, w, h) in enumerate(((-13, 6, 12), (-6, 5, 14), (1, 6, 16), (8, 6, 13), (14, 6, 11))): g.on((w, 4, h), x, 44 + (i % 2) * 5, 0, "#4a5474", "concrete", r=.02)
    g.make("far", ink=0); glow((-.32, 29.8, 4.0), 2.1, "#ffdfae", .55); shaft((-.32, 29.8, 4.0), (-.32, 29.4, 0), .5, 4.4, "#ffdfae", .20); lamp("SPOT", (-.32, 29.8, 4.0), 900, "#ffd9a4", (-.3, 27.5, 0), .5, 120)
    haze(26, "#7384ac", .30, (-12, 6), (0, 8)); haze(33, "#7384ac", .40, (-16, 14), (0, 10))
    lamp("POINT", (2.33, 0, 2.60), 30, "#ffb765", size=.7); lamp("SPOT", (2.05, 0, 2.75), 520, "#ffbd70", (.35, 0, .75), .6, 74); glow((2.35, -.12, 2.72), .75, "#ffc27a", .5); o = glow((0, 0, 0), .75, "#ffc27a", .42); o.matrix_world = TR((2.22, 0, 2.72)) @ RZ(PI / 2); shaft((2.35, -.2, 2.75), (1.55, -.2, .15), .3, 2.0, "#ffc27a", .16); WIND["rainlane"] = (.35, .30)

# ------------------------------------------------------------------ the umbrella
UR, UTOP, UEDGE = .60, 1.03, .80; NA, NR = 48, 9
def domez(r): return UTOP - (UTOP - UEDGE) * (1 - math.cos(1.25 * r / UR)) / (1 - math.cos(1.25))
def _own(name, P, F, mat): me = bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in P], [], F); me.materials.append(mat); me.polygons.foreach_set("use_smooth", [True] * len(F)); me.update(); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.visible_shadow = False; o.hide_render = True; o["front"] = 1; return o
def tube(pts, r, n=8):
    P = []; k = len(pts); pts = [Vector(p) for p in pts]; r = r if isinstance(r, (list, tuple)) else [r] * k
    for i, p in enumerate(pts): d = pts[min(k - 1, i + 1)] - pts[max(0, i - 1)]; d = d.normalized() if d.length > 1e-6 else Vector((0, 0, 1)); u = d.cross(Vector((.13, .21, .97))).normalized(); v = d.cross(u); P += [tuple(p + (u * math.cos(2 * PI * j / n) + v * math.sin(2 * PI * j / n)) * r[i]) for j in range(n)]
    return P, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(k - 1) for j in range(n)] + [tuple(range(n))[::-1], tuple((k - 1) * n + j for j in range(n))]
def join(L):
    P, F = [], []
    for p, f in L: m = len(P); P += list(p); F += [tuple(m + i for i in q) for q in f]
    return P, F
def canopy(dz=0., k=1.):
    P = [(0, 0, UTOP + dz)]
    for j in range(1, NR + 1):
        for i in range(NA): a = 2 * PI * i / NA; w = abs(math.sin(4 * a)) * (j / NR) ** 3; r = UR * k * j / NR * (1 - .065 * w); P.append((r * math.cos(a), r * math.sin(a), domez(UR * j / NR) + dz + .022 * w))
    return P, [(0, 1 + i, 1 + (i + 1) % NA) for i in range(NA)] + [(1 + (j - 1) * NA + i, 1 + j * NA + i, 1 + j * NA + (i + 1) % NA, 1 + (j - 1) * NA + (i + 1) % NA) for j in range(1, NR) for i in range(NA)]
def make_umbrella():
    out, inn, met, wood = SP.skin("um_out", "#f6e6c6"), SP.skin("um_in", "#d3ab80"), SP.skin("um_rib", "#5b4a55"), SP.skin("um_grip", "#8a4a30"); line = SP.ink("um"); O = []; P, F = canopy(); down = lambda q: [f[::-1] for f in q]
    ribs = join([tube([(math.cos(a) * r, math.sin(a) * r, domez(r) - .016) for r in np.linspace(.02, UR * .985, 7)], .0075, 6) for a in (2 * PI * i / 8 for i in range(8))] + [tube([(0, 0, .66), (math.cos(a) * UR * .5, math.sin(a) * UR * .5, domez(UR * .5) - .02)], .006, 6) for a in (2 * PI * i / 8 for i in range(8))])
    Q, _ = canopy(-.006, .995); H, _ = canopy(.016, 1.030); H2, _ = canopy(-.012, 1.030); O += [(_own("um_out", P, F, out), 1), (_own("um_in", Q, down(F), inn), 1), (_own("um_ribs", *ribs, met), 1), (_own("um_line", H, down(F), line), 1), (_own("um_line2", H2, F, line), 1)]
    stick = [(0, 0, -.14), (0, 0, UTOP + .09)]; hook = [(0, 0, -.06), (0, 0, -.17)] + [(0, -.055 + .055 * math.cos(a), -.17 - .055 * math.sin(a)) for a in np.linspace(.3, PI + .4, 9)]
    for p, r, m in ((stick, .013, met), (hook, .023, wood)): q, f = tube(p, r, 10); O.append((_own("um_stick", q, f, m), 0)); q, f = tube(p, r + .011, 10); O.append((_own("um_stickline", q, down(f), line), 0))
    return [(o, d, np.array([v.co[:] for v in o.data.vertices])) for o, d in O]
UMB = make_umbrella(); REG = {}; KV = [None]
def kvv(k, t, d=0.):
    if k is None: return d
    if isinstance(k, (int, float)): return k
    v = k[0][1:] if len(k[0]) > 2 else k[0][1]
    for a, b in zip(k, k[1:]):
        x, y = (a[1:], b[1:]) if len(a) > 2 else (a[1], b[1])
        if t >= b[0]: v = y
        elif t > a[0]: e = ss((t - a[0]) / (b[0] - a[0])); return mix(x, y, e) if isinstance(x, (int, float)) else tuple(mix(p, q, e) for p, q in zip(x, y))
    return v
def um_at(s, tr):
    """matrix of the umbrella: origin = grip, z along the stick"""
    u = s["um"]; K = u["k"]; dx, dy, h, tx, ty = kvv(K if isinstance(K, list) else [(0, *K)], tr); g = kvv(u.get("gust"), tr); T = tr + s.get("ph", 0); o = REG[u["by"]].F and _at(REG[u["by"]], tr * 30)[0].translation if u.get("by") else Vector(); G = Vector((o.x + dx, o.y + dy, o.z + h + .008 * math.sin(T * 5.2))); tx += .022 * math.sin(T * 2.3) + .05 * g * math.sin(T * 17); ty += .018 * math.sin(T * 1.9 + 1) + .04 * g * math.sin(T * 13 + 1); d = Vector((math.sin(tx), math.sin(ty) * math.cos(tx), math.cos(tx) * math.cos(ty))).normalized(); return TR(G) @ Vector((0, 0, 1)).rotation_difference(d).to_matrix().to_4x4()
_at, _prep, _init = SP.Stick.at, SP.Stick.prep, SP.Stick.__init__
def init_(s, nm, *a, **k): _init(s, nm, *a, **k); REG[nm] = s; s.scene = None; nm in OUTER and washable(s, OUTER[nm])
def prep_(s, *a, **k): s.scene = sys._getframe(1).f_locals.get("s") or s.scene; return _prep(s, *a, **k)
def at_(s, i):
    """the pose of the engine; a hand that holds the umbrella is put on its handle"""
    root, p, m = _at(s, i); u = (s.scene or {}).get("um")
    if not u or s.nm not in u["hands"]: return root, p, m
    h = u["hands"][s.nm]; w = kvv(h[2], i / 30) if len(h) > 2 else 1.
    if w <= 0: return root, p, m
    j = "LR".index(h[0]); sy = 1 - 2 * j; q = root.inverted() @ (um_at(s.scene, i / 30) @ Vector((0, 0, h[1]))); up = Vector((math.sin(p.get("lean", 0)), 0, math.cos(p.get("lean", 0)))); sh = Vector(p["hip"]) + up * SP.SHZ + Vector((0, sy * SP.SHY, 0)); d = q - sh; q = sh + d.normalized() * min(d.length - .05, .605)   # the mitt closes round the handle, the wrist stays before it
    H = list(p["hands"]); H[j] = tuple(mix(a, b, w) for a, b in zip(H[j], q)); E = list(p.get("el") or [(-.7, .7, -.3)] * 2); E[j] = tuple(mix(a, b, w) for a, b in zip(E[j], (-.35, .85, -.60))); return root, dict(p, hands=H, el=E), m
SP.Stick.__init__, SP.Stick.prep, SP.Stick.at = init_, prep_, at_

# ------------------------------------------------------------------ colour that is washed out of one half
def washable(c, side):
    for o in (c.body, c.ob["head"]):
        me = o.data; P = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", P); P = P.reshape(-1, 3); yo = P[:, 1] * side
        if o is c.body: arm = np.clip((yo - .10) / .05, 0, 1) * np.clip((P[:, 2] - 1.20) / .05, 0, 1); W = (1 - arm) * (.46 + .50 * (1.42 - P[:, 2]) / 1.42) + arm * (.44 - .34 * (yo - .118) / .80)
        else: W = .60 - .5 * P[:, 2]
        for k, v in (("WO", W), ("WY", yo)): me.attributes.new(k, "FLOAT", "POINT").data.foreach_set("value", v.astype(np.float32))
    for m in (c.mat, c.headm):
        n, l, M, soft, grain, xyz, rgbmix = _nodes(m); col = n["col"]; to = [q.to_socket for q in col.outputs[0].links]; A = lambda k: (lambda q: (setattr(q, "attribute_name", k), q.outputs["Fac"])[1])(n.new("ShaderNodeAttribute")); w = n.new("ShaderNodeValue"); w.name = "wash"; w.outputs[0].default_value = 0; tc = n.new("ShaderNodeTexCoord").outputs["Object"]; no = M("SUBTRACT", grain(tc, 9.), .5); d = M("ADD", M("SUBTRACT", w.outputs[0], A("WO")), M("MULTIPLY", no, .10)); half = soft(M("ADD", A("WY"), M("MULTIPLY", no, .055)), -.006, .010); f = M("MULTIPLY", soft(d, 0., .035), half); edge = M("MULTIPLY", M("SUBTRACT", soft(d, -.05, 0.), soft(d, 0., .035)), half); dark = n.new("ShaderNodeVectorMath"); dark.operation = "SCALE"; l.new(col.outputs[0], dark.inputs[0]); dark.inputs["Scale"].default_value = .45; out = rgbmix(f, rgbmix(M("MULTIPLY", edge, .8), col.outputs[0], dark.outputs[0]), GREY); [l.new(out, q) for q in to]

# ------------------------------------------------------------------ rain, drops, running colour (drawn here because they have to know the umbrella)
class Wet(stick_fx.Fx):
    def begin(s): s.B = {k: ([], [], []) for k in s.o}
    def end(s):
        for k, o in s.o.items():
            V, F, C = s.B[k]; me = o.data; me.clear_geometry(); o.hide_render = not V
            if V: me.from_pydata([tuple(p) for p in np.concatenate(V)], [], F); a = me.color_attributes.get("Col") or me.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); a.data.foreach_set("color", np.concatenate(C).astype(np.float32).ravel()); me.update()
W = Wet(); [o.__setitem__("front", 1) for o in W.objs]; RND = np.random.default_rng(11); RA = RND.random((1600, 5)); BALL = stick_fx.BALL
def shield(P, sl, U):
    """height at which the umbrella stops the drop that would come to P, or -9. P (n, 3)"""
    if U is None: return np.full(len(P), -9.)
    n = np.array(U.to_3x3() @ Vector((0, 0, 1))); c = np.array(U @ Vector((0, 0, UEDGE + .06))); d = np.array((-sl, 0, 1.)); u = ((c - P) @ n) / float(d @ n); X = P + u[:, None] * d; r = np.linalg.norm(X - c, axis=1); return np.where(r < UR * 1.02, X[:, 2], -9.)
def spout(at, cam, k, t, col="#cfe0f8", al=.7):
    """a drop bursts: three tiny lines"""
    for a in (-.9, 0., .9): d = Vector((math.sin(a + k * 3), .4 * math.cos(k * 9), 1.1)).normalized(); p = Vector(at) + d * (.02 + .10 * t); W.streak("soft", p, p + d * .045 * (1 - t), .0045, col, cam, al * (1 - t))
def rainfall(s, tr, cam, tg, U):
    r = s.get("rain") or {}; n = int(r.get("n", 460)); sl = kvv(r.get("slant"), tr, .12); T = tr + s["ph"]; vd = (tg - cam).normalized(); c = np.array((cam.x + vd.x * 4.2, cam.y + vd.y * 4.2)); b = np.array((3.2, 4.4)); H = 5.2; A = RA[:n]; z = H - ((A[:, 2] * H + T * 10.5 * (.85 + .3 * A[:, 3])) % H); xy = c - b + ((A[:, :2] * 2 * b - (c - b)) % (2 * b)); G = np.stack([xy[:, 0], xy[:, 1], np.zeros(n)], 1); P = G + np.stack([-z * sl, z * 0, z], 1); stop = shield(P, sl, U); dr = Vector((sl, 0, -1)).normalized()
    for i in range(n):
        p = Vector(P[i]); L_ = .20 + .16 * A[i, 4]; near = (p - cam).length
        if stop[i] > p.z or near < 1.5 or p.z < steps(p.x, p.y) or (abs(p.y) < .95 and p.x > 1.72 and p.z < 3.0): continue
        W.streak("soft", p - dr * L_, p, .0032 + .0022 * A[i, 3], "#cfdef6", cam, .46 * min(1., (near - 1.5) / .9))
    m = min(1500, int(n * .55)); A = RA[-m:]; per = .42; ph = (T / per + A[:, 2]); u = ph % 1; k = np.floor(ph); q = np.stack([(A[:, 0] + k * .618) % 1, (A[:, 1] + k * .383) % 1], 1); xy = c - b + ((q * 2 * b - (c - b)) % (2 * b)); P = np.stack([xy[:, 0], xy[:, 1], xy[:, 0] * 0], 1); P[:, 2] = [steps(x, y) if x > -1.25 else -.105 for x, y, _ in P]; stop = shield(P, sl, U)
    for i in range(m):
        p = Vector(P[i])
        if stop[i] > 0 or u[i] > .55 or (p - cam).length < .9 or (abs(p.y) < .95 and p.x > 1.72): continue
        e = u[i] / .55; spout(p, cam, A[i, 4], e, al=.5); rr = .012 + .06 * e; W.put("soft", [(p.x + math.cos(2 * PI * j / 14) * w, p.y + math.sin(2 * PI * j / 14) * w, p.z + .012) for w in (rr, rr + .006) for j in range(14)], [(j, (j + 1) % 14, 14 + (j + 1) % 14, 14 + j) for j in range(14)], "#cfdef6", .45 * (1 - e))
    if U is None: return
    lowest = (U.to_3x3() @ Vector((0, 0, 1)));
    for i in range(34): ph = T / .26 + RA[i, 0]; k = math.floor(ph); a, rr = 2 * PI * ((RA[i, 1] + k * .618) % 1), UR * math.sqrt((RA[i, 2] + k * .383) % 1) * .95; spout(U @ Vector((math.cos(a) * rr, math.sin(a) * rr, domez(rr) + .01)), cam, RA[i, 3], ph - k)
    for i in range(16):   # water runs off the ribs, most of it where the edge is lowest
        a = 2 * PI * i / 16; e = U @ Vector((math.cos(a) * UR, math.sin(a) * UR, UEDGE - .01)); low = clamp(.55 + (U.translation.z + UEDGE - e.z) * 3.); m = 1 + round(3 * low) if i % 2 == 0 else round(2 * low)
        for j in range(m): u = (T * 1.55 + RA[i * 5 + j, 0]) % 1; f = u * .66; p = Vector((e.x + sl * f * 1.2, e.y, e.z - 4.9 * f * f)); p.z > steps(p.x, p.y) + .02 and W.lump(BALL, tuple(p), (.008, .008, .014 + .03 * f), "#c4d8f4", line=0)
def bodywet(s, tr, cam, CAST, U, sl):
    """whoever is not covered gets hit: small splashes on head and shoulders"""
    T = tr + s["ph"]
    for j, n in enumerate(s["act"]):
        c = CAST[n]; J = c.bones(c.root, c.p, c.m)["J"]; S = J[2]; L_ = [S @ J[1][0][0], S @ J[1][1][0]]; Q = [(q.lerp(p, .75) + Vector((0, 0, .075 * c.k))) for q in (c.neckW,) for p in L_] + [(S @ J[1][i][0]).lerp(S @ J[1][i][1], f) + Vector((0, 0, .06 * c.k)) for i in (0, 1) for f in (.15, .55)] + [c.headP + Vector((x * c.HR * c.k, y * c.HR * c.k, .86 * c.HR * c.k)) for x, y in ((0, -.3), (.42, -.1), (-.42, -.1))]; P = np.array([tuple(q) for q in Q]); stop = shield(P, sl, U)
        for i, q in enumerate(Q):
            if stop[i] > 0 or (q.x > 1.72 and abs(q.y) < .95): continue
            for h in (0, 1): ph = T / .21 + RA[i * 7 + j * 31 + h, 0]; u = ph - math.floor(ph); spout(q + Vector((.05 * math.sin(math.floor(ph) * 5 + h), -.03, 0)), cam, RA[i + h, 1], u, al=.85)
def running(c, n, k, tr, ph, cam, floor=0.):
    """colour runs down the outer arm in broad streams and falls from elbow and hand"""
    if k < .02: return
    i = 1 if OUTER[n] < 0 else 0; J = c.bones(c.root, c.p, c.m)["J"]; S = J[2]; A, B, C = (S @ q for q in J[1][i]); out = (c.root.to_3x3() @ Vector((0, OUTER[n], 0))).normalized(); T = tr + ph; col = COLS["blue" if n == "P" else "yel"]; deep = "#0b4fd0" if n == "P" else "#e08a00"
    for q in range(4):
        if k < (0, .10, .35, .6)[q]: continue
        an = (-.15, .75, -.95, 1.5)[q]; pts, rad = [], []; N = 22; end = (1., .93, .98, .62)[q]
        for h in range(N):
            u = h / (N - 1) * end; a, b, v = (A, B, u * 2) if u < .5 else (B, C, u * 2 - 1); d = (b - a).normalized(); f = (cam - a); f = (f - d * f.dot(d)).normalized(); o = out - d * out.dot(d); o = o.normalized() if o.length > .05 else f; o = (o - f * o.dot(f)); o = o.normalized() if o.length > .05 else d.cross(f); p = a.lerp(b, v); w = an + .30 * math.sin(u * 9 + q * 2 - T * 2.2); top = (1 - ss(u / .14)) * .05
            pts.append(p + (f * math.cos(w) + o * math.sin(w)) * (.064 if u < .5 else .060) * c.k + Vector((0, 0, top * c.k))); rad.append(c.k * (.013 + .012 * k) * (.75 + .45 * math.sin(u * 16 - T * 9 + q * 1.7)) * (ss(u / .08) * .8 + .2))
        P, F = tube(pts, rad, 8); W.put("solid", P, F, (col, deep)[q % 2]); P2, F2 = tube(pts, [r + .006 for r in rad], 8); W.put("ink", P2, [f[::-1] for f in F2], "#000000")
    vel = (c.at((tr) * 30)[0].translation - c.at((tr - .1) * 30)[0].translation) / .1 if tr > .1 else (c.at(3)[0].translation - c.at(0)[0].translation) / .1
    for q in range(int(3 + 11 * k)):
        per = .62; x = (T / per + RA[q * 3, 1]) % 1 * per; o = (C, C, B)[q % 3]; p0 = o + Vector((.03 * math.sin(q * 5), .03 * math.cos(q * 3), -.07 * c.k)); r = (.012 + .014 * RA[q, 2]) * (.7 + .5 * k); hang = .10
        if x < hang: W.lump(BALL, tuple(p0), (r * x / hang, r * x / hang, r * 1.2 * x / hang), col, line=.005); continue
        t = x - hang; z = p0.z - 4.9 * t * t; g = floor + .01
        if z > g: W.lump(BALL, tuple(p0 - vel * t + Vector((0, 0, -4.9 * t * t))), (r * .85, r * .85, r * (1.3 + 3 * t)), col, line=.005)
        else: tf = math.sqrt(max(.01, (p0.z - g) / 4.9)); e = clamp((t - tf) / .16); q0 = p0 - vel * t; spot((q0.x, q0.y, g), .02 + .07 * e, col, .75 * (1 - e))
def spot(at, r, col, al=.8, sx=1.): W.put("soft", [(at[0], at[1], at[2] + .004)] + [(at[0] + math.cos(2 * PI * j / 24) * r * sx * (1 + .10 * math.sin(3 * 2 * PI * j / 24 + r * 9)), at[1] + math.sin(2 * PI * j / 24) * r, at[2] + .004) for j in range(24)], [(0, 1 + j, 1 + (j + 1) % 24) for j in range(24)], col, al)
def ring(at, r, w, col, al): W.put("soft", [(at[0] + math.cos(2 * PI * j / 40) * q, at[1] + math.sin(2 * PI * j / 40) * q * .85, at[2] + .008) for q in (r, r + w) for j in range(40)], [(j, (j + 1) % 40, 40 + (j + 1) % 40, 40 + j) for j in range(40)], col, al)
def splashes(s, tr, cam):
    for i, (t0, at, col, size) in enumerate(s.get("splash") or ()):
        t = tr - t0; c = COLS[col]
        if t < 0 or t > 1.5: continue
        [ring((*at, .010), size * (.10 + .75 * (t - d) ** .7), .030 * size * (1 - (t - d) / 1.5), c if q else "#d6e6ff", .8 * (1 - (t - d) / 1.5)) for q, d in enumerate((0, .12, .26)) if t > d]
        for q in range(26): a = 2 * PI * RA[q, 0]; v = (.5 + 1.1 * RA[q, 1]) * size; vz = (1.5 + 1.9 * RA[q, 2]) * math.sqrt(size); z = vz * t - 4.9 * t * t; r = (.012 + .020 * RA[q, 3]) * size; z > 0 and W.lump(BALL, (at[0] + math.cos(a) * (.08 + v * t), at[1] + math.sin(a) * (.05 + v * t) * .7, z + .01), (r, r, r * 1.5), c, line=.004)
    for i, (t0, at, col) in enumerate(s.get("bead") or ()):
        t = tr - t0; c = COLS[col]
        if -.45 < t < 0: h = 4.9 * ((t + .55) ** 2 - .55 ** 2); W.lump(BALL, (*at, max(.03, -h)), (.021, .021, .036), c, line=.006)
        elif t >= 0:
            spot((*at, .010), .17 * (1 - math.exp(-t * 6)) + .02, c, .9, 1.25); [ring((*at, .011), .05 + .42 * (t - d), .014, c, .85 * max(0, 1 - (t - d) / .8)) for d in (0, .13) if t > d]
            for q in range(9): a = 2 * PI * q / 9; vz = 1.0 + .5 * RA[q, 1]; z = vz * t - 4.9 * t * t; z > 0 and W.lump(BALL, (at[0] + math.cos(a) * (.03 + .35 * t), at[1] + math.sin(a) * (.03 + .35 * t), z + .012), .010, c, line=.004)

# ------------------------------------------------------------------ called by the engine for every picture
def move(s, tr, T, CAST, kv):
    cam = bpy.context.scene.camera.location.copy(); f = sys._getframe(1).f_locals; cam, tg = f["pos"], f["tg"]; u = s.get("um"); U = None
    if u:
        U = um_at(s, tr); D = Vector(); w0 = 0.
        for n, h in u["hands"].items():   # the handle lies in the hand that really is there
            w = kvv(h[2], tr) if len(h) > 2 else 1.
            if w > .5 and n in s["act"]: c = CAST[n]; j = "LR".index(h[0]); J = c.bones(c.root, c.p, c.m)["J"]; el, ha = J[2] @ J[1][j][1], J[2] @ J[1][j][2]; D += (ha + (ha - el).normalized() * .05 * c.k - U @ Vector((0, 0, h[1]))) * (w - .5); w0 += w - .5
        U = TR(D / w0) @ U if w0 else U; g = kvv(u.get("gust"), tr); am = .008 + .055 * g; R_ = U.to_3x3(); wx = R_.inverted() @ Vector((1, 0, 0))
        for o, cloth, P0 in UMB:
            o.hide_render = False; o.matrix_world = U
            if cloth: r = np.hypot(P0[:, 0], P0[:, 1]) / UR; an = np.arctan2(P0[:, 1], P0[:, 0]); Q = P0.copy(); lee = (P0[:, 0] * wx.x + P0[:, 1] * wx.y) / UR; Q[:, 2] += am * r ** 3 * np.sin(4 * an + T * (7 + 12 * (g > .02))) + .26 * g * r ** 2 * np.clip(lee, -.2, 1); Q[:, :2] *= (1 - .10 * g * r ** 2)[:, None]; o.data.vertices.foreach_set("co", Q.astype(np.float32).ravel()); o.data.update()
    else: [setattr(o, "hide_render", True) for o, _, _ in UMB]
    st = s.get("street") or {}; [setnum("fr_" + k, kvv(st.get(k), tr, d)) for k, d in (("blue", 0.), ("yel", 0.), ("gut", 0.), ("pool", 0.), ("pud", 0.), ("wide", 1.), ("gfront", -99.))]; fr = st.get("front"); setnum("fr_front", CAST[fr].root.translation.y + .10 if isinstance(fr, str) else kvv(fr, tr, -99.))
    for n in s["act"]:
        if n in OUTER: c = CAST[n]; c.mat.node_tree.nodes["far"].outputs[0].default_value = 0.; [setattr(m.node_tree.nodes["wash"].outputs[0], "default_value", kvv((s.get("wash") or {}).get(n), tr, 0.)) for m in (c.mat, c.headm)]
    W.begin()
    if s["set"] == "rainlane":
        sl = kvv((s.get("rain") or {}).get("slant"), tr, .12); rainfall(s, tr, cam, tg, U); bodywet(s, tr, cam, CAST, U, sl); splashes(s, tr, cam)
        for n, k in (s.get("run") or {}).items(): n in s["act"] and running(CAST[n], n, kvv(k, tr), tr, s["ph"], cam, steps(*CAST[n].root.translation.xy))
    W.end()
