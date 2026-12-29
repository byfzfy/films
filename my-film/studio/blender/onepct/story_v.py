"""VERTICAL cut (1080x1920) of story.py for the promo Short: same shots, only the lines in VL. Args: <out> shots|all [scale%]
3D story film "What If You Got 1% Stronger Every Day?"  Shots are data; every frame is a pure function of its number.
  blender -b --factory-startup -P studio/blender/onepct/story.py -- <out> <first> <last> [scale%]      render a range (resumes)
  blender -b --factory-startup -P studio/blender/onepct/story.py -- <out> shots [scale%]               one still from every shot
Timing comes from src/films/onepct/timeline.json (scripts/onepct-timeline.py)."""
import json, math, os, random, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, ".."))
import bpy, bmesh
from toonrig import *
args = sys.argv[sys.argv.index("--") + 1:]; OUT = args[0]
T = json.load(open(os.path.join(HERE, "../../../src/films/onepct/timeline.json"))); LN = {x["id"]: x for x in T["lines"]}
VL = ["n001", "n004", "b009", "n019", "n021", "n023", "b024", "n025", "b032", "n034"]
STILLS = args[1] == "shots"; PCT = int(args[2]) if len(args) > 2 else 100
sc = setup(OUT, T["total"], (1080, 1920), "#7fc4ee", pct=PCT, samples=16); WB = sc.world.node_tree.nodes["Background"].inputs[0]
L.add_glare(threshold=.97, size=.5, strength=.25)
PI = math.pi; rnd = random.Random(7)
SETS = {}
class Set:
    """objects created inside the block belong to this set and are only rendered in its shots"""
    def __init__(s, n): s.n = n
    def __enter__(s): s.b = set(bpy.data.objects); return s
    def __exit__(s, *a): SETS[s.n] = [o for o in bpy.data.objects if o not in s.b]
def tn(h, d=.55): return toon("m" + h + str(d), h, d)
def text(body, size, mat, loc, rot=(PI / 2, 0, 0)):
    c = bpy.data.curves.new("t", "FONT"); c.body = body; c.size = size; c.align_x = "CENTER"; c.align_y = "CENTER"; c.extrude = .01; o = bpy.data.objects.new("t", c); sc.collection.objects.link(o); c.materials.append(mat); o.location = loc; o.rotation_euler = rot; return o
def S(size, loc, h, d=.55, hull=.03, rot=None):
    o = slab("s", size, h if not isinstance(h, str) else tn(h, d), hull); o.location = loc
    if rot: o.rotation_mode = "XYZ"; o.rotation_euler = rot
    return o
def rod(a, b, r, h, hull=.02): o = limb("r", r, r, h if not isinstance(h, str) else tn(h), hull); between(o, Vector(a), Vector(b)); return o

# ---------------------------------------------------------------- sets
with Set("kitchen"):
    S((14, 8, .2), (0, 0, -.1), "#c98a52", .6, 0)
    for i in range(14): S((.03, 8, .01), (-6.5 + i, 0, .006), "#a8703f", .6, 0)
    S((14, .2, 5), (0, 2.6, 2.5), "#f2b872", .7, 0); S((14, .06, .9), (0, 2.48, .45), "#d98a4a", .6, .02)
    S((5.2, .9, .95), (-3.2, 2.05, .47), "#4f9e98"); S((5.4, 1.0, .1), (-3.2, 2.0, 1.0), "#fff0d8")
    for i in range(4): S((1.1, .04, .7), (-5.1 + i * 1.27, 1.58, .46), "#5fb3ac", .6, .02); S((.3, .05, .05), (-5.1 + i * 1.27, 1.53, .7), "#ffe0a0", .7, .015)
    S((5.2, .6, 1.1), (-3.2, 2.2, 3.1), "#4f9e98")
    for i in range(4): S((1.1, .04, .9), (-5.1 + i * 1.27, 1.88, 3.1), "#5fb3ac", .6, .02)
    S((1.4, 1.1, 2.7), (3.9, 1.9, 1.35), "#e9f1f4"); S((.06, .08, .8), (3.35, 1.3, 1.9), "#8fa6b2", .6, .015); S((1.42, .04, .04), (3.9, 1.33, 1.25), "#8fa6b2", .6, 0)
    S((.35, .03, .42), (4.1, 1.33, 2.0), "#ffe27a", .8, .015); S((.3, .03, .36), (3.8, 1.33, 1.75), "#ff9d8a", .8, .015)
    WIN = glow("win", "#bfe9ff", 1.0); S((2.1, .06, 1.5), (1.1, 2.47, 2.55), WIN, hull=0)
    for a in ((2.3, .12, .12, 1.1, 3.35), (2.3, .12, .12, 1.1, 1.75), (.12, .12, 1.7, 0, 2.55), (.12, .12, 1.7, 2.2, 2.55), (.07, .1, 1.6, 1.1, 2.55)): S(a[:3], (a[3], 2.42, a[4]), "#fff6e4", .7, .02)
    S((2.3, 1.3, .1), (.55, -.05, .98), "#b5653a"); [S((.12, .12, .95), (x, y, .47), "#8f4c2a", .6, .02) for x in (-.45, 1.55) for y in (-.55, .45)]
    S((.16, .16, .22), (-4.4, 1.95, 1.16), "#ff7a5a"); S((.5, .4, .3), (-2.2, 2.0, 1.2), "#8a98a8")
    ball("lamp", .22, glow("lampg", "#ffe6a8", 1.1), .02).location = (.55, .3, 3.5); rod((.55, .3, 3.6), (.55, .3, 5), .015, "#3a2a2a")
CLOCKK = None
with Set("hall"):
    S((26, 7, .2), (0, 0, -.1), "#e6dcc4", .7, 0)
    for i in range(26): S((.96, .96, .01), (-12 + i, (i % 2) - 1.5, .006), "#cfc09c", .7, 0); S((.96, .96, .01), (-12 + i, (i % 2) + .5, .006), "#cfc09c", .7, 0)
    S((26, .2, 5), (0, 2.6, 2.5), "#8fd0c4", .7, 0); S((26, .08, .35), (0, 2.46, 3.05), "#f4f0dd", .7, .02)
    for i in range(24):
        x = -10.8 + i * .92
        if abs(x) < .3: continue
        c = "#e2503f" if i % 2 else "#d8453a"; S((.86, .5, 2.5), (x, 2.2, 1.27), c); S((.5, .03, .04), (x, 1.94, 2.15), "#8f2a22", .6, 0); S((.5, .03, .04), (x, 1.94, 2.03), "#8f2a22", .6, 0); S((.06, .06, .2), (x + .28, 1.92, 1.3), "#ffd9a0", .7, .01)
    S((.86, .06, 2.5), (.05, 2.45, 1.27), "#3a1512", .6, .02); S((.04, .5, 2.5), (-.37, 2.2, 1.27), "#a8352b", .6, .01); S((.04, .5, 2.5), (.47, 2.2, 1.27), "#a8352b", .6, .01)
    for x in (-6, 0, 6): S((2.2, .5, .08), (x, .4, 4.6), glow("tube", "#ffffff", 1.05), hull=.02)
    S((1.4, .04, 1.0), (-5.2, 2.44, 3.8), "#ffd34a", .8, .02); S((1.4, .04, 1.0), (4.8, 2.44, 3.8), "#6fa8ff", .8, .02)
LDOOR = slab("ldoor", (.86, .07, 2.5), tn("#ff5f4c"), .03); lv = [slab("lv", (.5, .03, .04), tn("#8f2a22"), 0) for _ in "ab"]
with Set("room"):
    S((14, 8, .2), (0, 0, -.1), "#5a4378", .6, 0); S((14, .2, 5), (0, 2.6, 2.5), "#46509c", .6, 0); S((4.6, 3, .02), (.2, -.3, .02), "#d8574f", .6, .02); S((3.9, 2.3, .03), (.2, -.3, .025), "#f0a05a", .6, 0)
    S((3.0, 1.6, .5), (-4.1, 1.5, .3), "#7a4a38"); S((2.9, 1.5, .28), (-4.1, 1.5, .68), "#e8edff"); S((2.0, 1.55, .32), (-3.6, 1.5, .72), "#4a78e8"); S((.6, 1.0, .25), (-5.2, 1.5, .95), "#ffffff", .7)
    MOON = glow("moonw", "#24327a", 1); S((2.0, .06, 1.7), (1.8, 2.47, 2.6), MOON, hull=0); ball("moon", .26, glow("moon", "#fff3c8", 1.1), 0).location = (2.2, 2.4, 2.95)
    for a in ((2.2, .12, .12, 1.8, 3.5), (2.2, .12, .12, 1.8, 1.72), (.12, .12, 1.9, .75, 2.6), (.12, .12, 1.9, 2.85, 2.6), (.07, .1, 1.8, 1.8, 2.6)): S(a[:3], (a[3], 2.42, a[4]), "#e6e2ff", .7, .02)
    S((.9, .6, 1.3), (4.6, 1.9, .65), "#8a5a3c"); ball("lp", .24, glow("lp", "#ffd98a", 1.15), .02).location = (4.6, 1.8, 1.7); S((1.1, .03, .8), (-1.3, 2.46, 2.7), "#ff8a5a", .8, .02)
TREE = []
with Set("room_tree"):
    for i in range(3): o = cone("tr", .95 - i * .24, 1.1, tn("#2f9a5c"), .03); o.location = (3.3, 1.2, .3 + i * .62)
    for i in range(12): a = i * 2.4; ball("or", .07, glow("or%d" % (i % 3), ["#ffd34a", "#ff5a6a", "#6fd0ff"][i % 3], 1.1), .01).location = (3.3 + (.8 - .055 * i) * math.cos(a), 1.2 - abs((.8 - .055 * i) * math.sin(a)) - .05, .45 + i * .14)
RAIN = [rod((0, 0, 0), (0, 0, 1), .008, glow("rain", "#a8c8ff", .8), 0) for _ in range(26)]
with Set("drive"):
    S((60, 60, .2), (0, 10, -.12), "#6cc24a", .65, 0); S((5.4, 12, .06), (1.2, -1, 0), "#c9cdd6", .7, 0); S((13, 3, 4.6), (1, 7.5, 2.3), "#fff0cf", .7); S((13.6, 3.6, .3), (1, 7.5, 4.7), "#c9553f")
    for i in range(5): S((13.8 - i * 1.6, 3.4 - i * .5, .42), (1, 7.5, 5.05 + i * .42), "#d9624a", .6, .02)
    S((4, .1, 2.7), (1.2, 5.95, 1.35), "#8fb8d8"); [S((4, .04, .04), (1.2, 5.88, .5 + i * .55), "#6d94b4", .6, 0) for i in range(5)]
    S((1.3, .1, 2.4), (-3.4, 5.95, 1.2), "#3f7a8a"); S((1.5, .1, 1.3), (5.3, 5.95, 2.4), glow("hw", "#cfefff", .95), hull=.05)
    for x, y, k in ((-8, 6, 1.2), (9.5, 7, 1.4), (-11, 12, 1.6), (13, 13, 1.7)): rod((x, y, 0), (x, y, 2.2 * k), .2 * k, "#8a5a3c"); [setattr(ball("lf", .95 * k, tn("#4fae4a"), .03, sub=3), "location", (x + a * k, y, (2.7 + b) * k)) for a, b in ((0, .6), (-.7, 0), (.7, .1))]
    for x, y, z in ((-9, 26, 11), (4, 30, 13), (15, 27, 10)): [setattr(ball("cl", 1.5, glow("cloud", "#ffffff", 1), 0, sub=2), "location", (x + i * 1.5, y, z + .5 * (i % 2))) for i in range(3)]
CAR = []
def cb(size, loc, h, hull=.03, d=.55): o = slab("car", size, h if not isinstance(h, str) else tn(h, d), hull); CAR.append((o, Matrix.Translation(loc)))
cb((4.0, 1.8, .7), (0, 0, .75), "#ff5a48"); cb((2.2, 1.6, .7), (-.15, 0, 1.4), "#ff7a62"); cb((1.9, 1.64, .5), (-.15, 0, 1.42), glow("cw", "#bfe6ff", .9), .01); cb((.1, .4, .18), (2.0, .55, .85), glow("hl", "#fff3b0", 1.1), .015); cb((.1, .4, .18), (2.0, -.55, .85), glow("hl2", "#fff3b0", 1.1), .015); cb((.12, 1.7, .2), (2.02, 0, .5), "#cfd6de"); cb((.12, 1.7, .2), (-2.02, 0, .5), "#cfd6de")
for x in (-1.25, 1.25):
    for y in (-.85, .85):
        bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=.42, radius2=.42, depth=.3); o = obj("wh", bm, tn("#2a2a34"), .02, False); CAR.append((o, Matrix.Translation((x, y, .42)) @ Matrix.Rotation(PI / 2, 4, "X")))
BALL = ball("sb", .2, tn("#ffd23c"), .025)
with Set("bridge"):
    S((90, 60, .1), (0, 20, -9), "#3f8fd0", .7, 0); [S((rnd.uniform(1, 4), .1, .02), (rnd.uniform(-30, 30), rnd.uniform(-4, 40), -8.93), glow("wv", "#a8dcff", .9), hull=0) for _ in range(40)]
    S((22, 5.6, .7), (-9, 0, -.35), "#8b93a4"); S((22, 5.0, .02), (-9, 0, .01), "#5b6274", .6, 0); [S((1.3, .14, .02), (-19 + i * 2.4, 0, .025), "#ffe27a", .8, 0) for i in range(9)]
    for y in (2.75,): S((22, .14, .14), (-9, y, .95), "#e2584a"); [S((.12, .12, .95), (-19.5 + i * 1.5, y, .47), "#e2584a", .55, .02) for i in range(15)]
    for y in (-3.1, 3.1): S((.8, .7, 17), (-6, y, 2.5), "#d9503f"); rod((-6, y, 10.6), (-24, y, 1.2), .07, "#c94636"); [rod((-6 - i * 2, y, 10.6 - i * 1.04), (-6 - i * 2, y, .9), .03, "#c94636", .012) for i in range(1, 8)]
    S((.6, 6.8, .6), (-6, 0, 8.6), "#d9503f"); S((.6, 6.8, .6), (-6, 0, 10.2), "#d9503f")
    for i in range(26): h = rnd.uniform(4, 15); S((rnd.uniform(2, 3.6), 2, h), (-34 + i * 2.8, 44 + rnd.random() * 8, h / 2 - 9), ["#8fb3e0", "#a8c4ea", "#7fa3d4"][i % 3], .8, 0)
    for x, z in ((-16, 15), (2, 18), (20, 14)): [setattr(ball("cl", 2.2, glow("cloud2", "#ffffff", 1), 0, sub=2), "location", (x + i * 2.2, 50, z + .7 * (i % 2))) for i in range(4)]
    S((24, 5.6, .7), (26, 0, -.35), "#8b93a4")
with Set("bridge_front"):
    S((22, .14, .14), (-9, -2.75, .95), "#e2584a"); [S((.12, .12, .95), (-19.5 + i * 1.5, -2.75, .47), "#e2584a", .55, .02) for i in range(15)]
CRACKS = [slab("ck", (.5 + .4 * rnd.random(), .05, .012), tn("#23262f"), 0) for _ in range(12)]
DECK = [slab("dk", (12, 5.6, .7), tn("#8b93a4"), .03), slab("dk2", (12, 5.0, .02), tn("#5b6274", .6), 0)]
BUS = []
def bb(size, loc, h, hull=.03, d=.6): o = slab("bus", size, h if not isinstance(h, str) else tn(h, d), hull); BUS.append((o, Matrix.Translation(loc)))
bb((6.6, 2.3, 1.9), (0, 0, 1.55), "#ffc21f"); bb((1.0, 2.1, 1.0), (3.7, 0, 1.05), "#ffc21f"); bb((6.64, 2.34, .12), (0, 0, 1.25), "#22242c", .0); bb((6.4, 2.1, .16), (0, 0, 2.56), "#ffe08a")
for i in range(5): bb((.95, 2.36, .7), (-2.5 + i * 1.2, 0, 1.95), glow("bw", "#bfe6ff", .85), .015)
bb((.08, 1.5, 1.4), (-3.32, 0, 1.6), "#ff9d1f"); bb((.1, .4, .25), (-3.36, .8, 1.0), glow("tl", "#ff5a4a", 1.2), .01); bb((.1, .4, .25), (-3.36, -.8, 1.0), glow("tl", "#ff5a4a", 1.2), .01)
for x in (-2.1, 2.3):
    for y in (-1.05, 1.05): bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=.5, radius2=.5, depth=.34); o = obj("bwh", bm, tn("#2a2a34"), .02, False); BUS.append((o, Matrix.Translation((x, y, .5)) @ Matrix.Rotation(PI / 2, 4, "X")))
KHEAD = [(ball("kh", .22, tn(["#f0bf94", "#c98f64", "#8f5d3e"][i % 3]), .02), ball("khh", .23, tn(["#3a2416", "#d9a441", "#1c1216"][i % 3]), .02), i) for i in range(5)]
CABLE = [limb("cb", .055, .055, tn("#4a4f5e"), .02) for _ in range(3)]
with Set("hospital"):
    S((14, 8, .2), (0, 0, -.1), "#3f6f86", .55, 0); S((14, .2, 5), (0, 2.6, 2.5), "#3b7a96", .6, 0); S((14, .06, .5), (0, 2.48, 1.2), "#58a6bd", .6, .015)
    S((3.3, 1.7, .22), (-.9, .75, .72), "#e9f3f8", .7); S((3.0, 1.55, .26), (-.9, .75, .92), "#ffffff", .75); S((.12, 1.75, 1.2), (-2.6, .75, .95), "#8fb0c0"); S((.12, 1.75, .8), (.8, .75, .8), "#8fb0c0"); S((.7, 1.2, .24), (-2.15, .75, 1.12), "#ffffff", .8)
    for x in (-2.4, .6): [S((.08, .08, .62), (x, y, .31), "#6d8b9a", .6, .01) for y in (.05, 1.45)]
    HN = glow("hn", "#16235a", 1); S((2.4, .06, 1.7), (2.9, 2.47, 2.7), HN, hull=0); ball("m2", .24, glow("m2", "#fff3c8", 1.15), 0).location = (3.5, 2.4, 3.05); [setattr(ball("st", .025, glow("st", "#ffffff", 1.2), 0, sub=1), "location", (rnd.uniform(1.9, 3.9), 2.42, rnd.uniform(2.0, 3.4))) for _ in range(12)]
    for a in ((2.6, .12, .12, 2.9, 3.6), (2.6, .12, .12, 2.9, 1.8), (.12, .12, 1.9, 1.65, 2.7), (.12, .12, 1.9, 4.15, 2.7)): S(a[:3], (a[3], 2.42, a[4]), "#dff0f6", .7, .02)
    S((.8, .6, 1.0), (-3.5, 1.4, .5), "#a8744c"); ball("hl", .24, glow("hlamp", "#ffd48a", 1.25), .02).location = (-3.5, 1.35, 1.35); S((.12, .12, 2.6), (-3.2, 2.2, 1.3), "#8fb0c0", .6, .015); S((.35, .12, .5), (-3.2, 2.05, 2.45), "#c8f0ff", .8, .015)
    S((.9, .3, .7), (-1.0, 2.3, 2.35), "#20303c"); S((.8, .02, .58), (-1.0, 2.13, 2.35), glow("mon", "#0c2a22", 1), hull=0); S((1.5, .16, .62), (-.9, 2.44, 3.45), "#16202a"); S((.62, .5, .1), (-.98, 2.02, .52), "#5a8fb0")
BLANKET = slab("bl", (2.3, 1.6, .34), tn("#6fc0d8"), .03); BLANKET.location = (-.45, .75, 1.17)
PULSE = [slab("pl", (.055, .02, .03), glow("pl", "#5affa0", 1.4), 0) for _ in range(14)]
CL = {k: text(k, .42, glow("clk", "#ff6a4a", 1.4), (-.9, 2.33, 3.45)) for k in ("11:40", "11:58", "11:59", "12:00")}
with Set("chart"):
    S((200, 60, .2), (60, 0, -.1), "#1c2350", .6, 0); [S((.04, 60, .01), (-12 + i * 4, 0, .01), glow("grid", "#4a5ab8", .8), hull=0) for i in range(40)]
BARS = [slab("br", (.8, 1.4, 1), tn(["#4aa8ff", "#58c8ff", "#ffd34a"][min(2, i // 13)], .6), .03) for i in range(34)]
JAR = [obj("jar", (lambda b: (bmesh.ops.create_cone(b, cap_ends=True, segments=20, radius1=.13, radius2=.13, depth=.28), b)[1])(bmesh.new()), tn("#8fd06a", .7), .018), obj("lid", (lambda b: (bmesh.ops.create_cone(b, cap_ends=True, segments=20, radius1=.135, radius2=.135, depth=.07), b)[1])(bmesh.new()), tn("#ff6a4a"), .016)]
SHARD = [slab("sh", (.07, .05, .08), tn("#e4f2ea", .8), .01) for _ in range(12)]
PHONE = [slab("ph", (.03, .16, .3), tn("#22242e"), .014), slab("phs", (.012, .13, .25), glow("phs", "#a8dcff", 1.1), 0)]
CUP = ball("cup", .11, tn("#ff9dbd"), .016, scale=(1, 1, 1.1)); PLATE = obj("pl", (lambda b: (bmesh.ops.create_cone(b, cap_ends=True, segments=24, radius1=.26, radius2=.3, depth=.04), b)[1])(bmesh.new()), tn("#ffffff", .75), .015)
KNOB = [slab("kn", (1.4, .1, 2.9), tn("#9a5f3c"), .03), ball("knb", .1, tn("#ffd34a"), .02)]
STARS = [ball("dst", .02 + .025 * rnd.random(), glow("dst", "#fff0c8", 1), 0, sub=1) for _ in range(26)]
PROPS = dict(ldoor=[LDOOR] + lv, rain=RAIN, car=[o for o, _ in CAR], ball=[BALL], cracks=CRACKS, deck=DECK, bus=[o for o, _ in BUS], kids=[o for a in KHEAD for o in a[:2]], cable=CABLE, blanket=[BLANKET], pulse=PULSE, clock=list(CL.values()), bars=BARS, jar=JAR, shard=SHARD, phone=PHONE, cup=[CUP], plate=[PLATE], knob=KNOB, dust=STARS)
for k_ in PROPS: PROPS[k_] = PROPS[k_] + [c for o in PROPS[k_] for c in o.children]  # outlines are children: hide them together
for o in PROPS["dust"] + PROPS["rain"] + PROPS["pulse"]: o.visible_shadow = False

# ---------------------------------------------------------------- cast
CAST = {
 "you": (Rig("you", "#2f7bff", "#26365e", "#f3c39a", "#4a2c1a", "neat", boot="#ffffff", off=34), .86),
 "gp": (Rig("gp", "#3f9a6e", "#5a4a3a", "#f0c0a0", "#e8e8ee", "old", boot="#4a3020", off=11), .98),
 "bro": (Rig("bro", "#d8392c", "#1f2438", "#d99a6c", "#2a1a12", "flat", boot="#f4f4f4", off=50), 1.2),
 "mom": (Rig("mom", "#ff9a5a", "#4a4a7a", "#f3c39a", "#8a4224", "bun", boot="#7a3a4a", off=23), 1.0),
 "k1": (Rig("k1", "#ffd23c", "#3a5a8a", "#c98f64", "#1c1216", "messy", boot="#ff5a4a", off=5), .6),
 "k2": (Rig("k2", "#ff7ab8", "#5a3a8a", "#f3c39a", "#d9a441", "bun", boot="#ffffff", off=44), .56),
 "k3": (Rig("k3", "#5ad0a0", "#3a3a5a", "#8f5d3e", "#1c1216", "flat", boot="#ffd23c", off=61), .62),
}
IDLE = dict(hip=(0, 0, .9), lean=.02, side=0, feet=[(-.04, .15, 0), (.07, -.15, 0)], hands=[(.06, .37, .92), (.08, -.37, .92)], yaw=0, nod=0, brow=0, open=0, wide=1, smile=0, lx=0, lz=0)
def P(**k): d = dict(IDLE); d.update(k); return d
def sym(x, y, z, z2=None): return [(x, y, z), (x, -y, z2 if z2 is not None else z)]
PO = {
 "idle": IDLE, "sad": P(lean=.12, nod=.22, brow=1, hands=sym(.1, .3, .85), hip=(0, 0, .88)), "happy": P(smile=1, brow=.4, lean=-.03), "proud": P(smile=1, brow=.2, lean=-.1, hands=sym(-.02, .5, 1.02)), "shock": P(lean=-.14, brow=1.3, open=1.2, wide=1.3, hands=sym(.3, .42, 1.55)), "scared": P(lean=-.12, brow=1.2, wide=1.2, hands=sym(.25, .2, 1.4), hip=(-.05, 0, .86)),
 "hold": P(hands=sym(.42, .13, 1.12), nod=.18, lz=-1), "strain": P(hands=sym(.4, .12, 1.16), lean=.2, nod=.15, brow=-1.3, side=.06, hip=(0, 0, .84), feet=sym(0, .24, 0), open=.35), "strain2": P(hands=sym(.3, .13, 1.3), lean=-.22, nod=-.15, brow=-1.2, wide=.6, hip=(-.05, 0, .82), feet=sym(.02, .26, 0), open=.6), "give": P(hands=[(.12, .36, .95), (.62, -.1, 1.2)], smile=1, brow=.3, lean=.08), "openj": P(hands=sym(.36, .1, 1.15), smile=1, brow=.3, nod=.1),
 "talk": P(hands=[(.25, .42, 1.15), (.34, -.3, 1.2)], brow=.2), "finger": P(hands=[(.05, .4, .95), (.3, -.32, 1.62)], brow=-.35, lean=.06), "think": P(hands=[(.15, .3, .98), (.28, -.06, 1.5)], brow=-.3, nod=.1),
 "upA": P(hip=(0, 0, .44), lean=1.28, feet=[(-.82, .13, .02), (-.82, -.13, .02)], hands=sym(.44, .27, .04), nod=-.75, brow=-.8), "upB": P(hip=(0, 0, .22), lean=1.42, feet=[(-.82, .13, .02), (-.82, -.13, .02)], hands=sym(.44, .33, .04), nod=-.8, brow=-1.2, open=.5), "flop": P(hip=(0, 0, .17), lean=1.5, feet=[(-.84, .16, .02), (-.84, -.16, .02)], hands=[(.6, .6, .05), (.5, -.62, .05)], nod=-.3, brow=1.1, open=.8, wide=.5),
 "shove": P(hands=sym(.62, .2, 1.3), lean=.3, brow=-.8, smile=1, feet=[(-.4, .15, 0), (.25, -.15, 0)]), "squash": P(hands=sym(.15, .28, 1.3), lean=.05, brow=1.1, wide=1.2, open=.6, hip=(0, 0, .82)), "side": P(hands=[(.12, .4, 1.0), (.12, -.62, 1.15)], brow=.3, lean=-.03, smile=0), "carryd": P(hands=sym(.45, .34, 1.05), brow=.2, lean=-.06), "lift": P(hands=sym(.42, .3, 1.72), lean=-.12, brow=-.2, smile=1, feet=sym(0, .22, 0)), "liftlow": P(hands=sym(.5, .32, .5), lean=.75, hip=(-.2, 0, .6), brow=-.7, feet=sym(0, .24, 0)), "reachd": P(hands=[(.1, .36, .95), (.5, -.12, 1.02)], brow=.1), "lookp": P(hands=[(.12, .34, .95), (.4, -.1, 1.38)], nod=.12, brow=.9, lz=-.6),
 "arms": P(hands=[(.3, .72, 1.35), (.3, -.72, 1.35)], smile=1, brow=.5, lean=.05), "stepb": P(lean=-.16, hands=sym(.18, .22, 1.35), brow=1.1, hip=(-.08, 0, .88)), "hug": P(lean=.16, hands=[(.42, .14, 1.42), (.44, -.1, 1.28)], nod=.2, brow=.8, wide=.12, smile=1, hip=(.04, 0, .88)),
 "sit": P(hip=(0, 0, .56), feet=[(.42, .14, 0), (.44, -.14, 0)], hands=sym(.42, .2, .86), nod=.12), "sitsad": P(hip=(0, 0, .56), lean=.16, feet=[(.42, .14, 0), (.44, -.14, 0)], hands=[(.4, .22, .84), (.42, -.18, .86)], nod=.3, brow=1.1), "sithold": P(hip=(0, 0, .56), lean=.3, feet=[(.42, .14, 0), (.44, -.14, 0)], hands=[(.68, .1, 1.05), (.66, -.12, 1.03)], nod=.15, brow=1), "sithug": P(hip=(.2, 0, .6), lean=.95, feet=[(.35, .14, 0), (.4, -.14, 0)], hands=[(1.0, .3, 1.15), (1.05, -.25, 1.15)], nod=.1, brow=1, wide=.12, smile=1),
 "grip": P(hands=[(.52, .06, 1.12), (.3, -.06, 1.06)], lean=-.42, hip=(-.22, 0, .76), feet=[(.38, .2, 0), (-.12, -.22, 0)], brow=-1.4, open=.2, wide=.72), "grip2": P(hands=[(.5, .06, 1.16), (.28, -.06, 1.1)], lean=-.52, hip=(-.3, 0, .7), feet=[(.42, .2, 0), (-.05, -.22, 0)], brow=-1.5, open=.45, wide=.6, side=.04), "catch": P(hands=[(.72, .08, 1.3), (.6, -.08, 1.2)], lean=.25, hip=(.05, 0, .84), feet=[(.45, .16, 0), (-.5, -.16, 0)], brow=-1, open=1, wide=1.2), "cheer": P(hands=[(.05, .5, 1.98), (.05, -.5, 1.98)], open=1.2, brow=.6, lean=-.05), "lie": P(hip=(0, 0, .16), lean=-.24, feet=sym(.86, .13, .02), hands=[(.72, .56, .36), (.42, -.3, .22)], yaw=-.5, brow=.7, nod=.1, wide=.6), "liesm": P(hip=(0, 0, .16), lean=-.26, feet=sym(.86, .13, .02), hands=[(.52, .34, .3), (.42, -.3, .22)], yaw=-.35, brow=.6, smile=1, wide=.62), "liehug": P(hip=(0, 0, .16), lean=-.2, feet=sym(.86, .13, .02), hands=[(.42, .5, .72), (.42, -.3, .22)], yaw=-.15, nod=.14, brow=.8, smile=1, wide=.12), "sithug2": P(hip=(.02, 0, 1.0), lean=.34, feet=[(.1, .16, .1), (.02, -.16, .1)], hands=[(.56, .2, 1.45), (.58, -.22, 1.36)], nod=.15, brow=.9, smile=1, wide=.12), "sitr": P(hip=(0, 0, 1.0), lean=.14, feet=sym(.42, .14, .45), hands=[(.64, .06, 1.56), (.6, -.12, 1.53)], nod=.12, brow=1), "sitlow": P(hip=(-.02, 0, .95), lean=.24, feet=sym(.42, .14, .45), hands=[(.5, .2, 1.26), (.5, -.2, 1.25)], nod=.34, brow=1.2, wide=.7),
}
def bk(t, s=1.5): t = clamp(t) - 1; return t * t * ((s + 1) * t + s) + 1
def blend(a, b, t):
    o = {}
    for k in IDLE:
        x, y = a.get(k, IDLE[k]), b.get(k, IDLE[k])
        o[k] = [[mix(p, q, t) for p, q in zip(m, n)] for m, n in zip(x, y)] if k in ("feet", "hands") else [mix(p, q, t) for p, q in zip(x, y)] if k == "hip" else mix(x, y, t)
    return o
def live(nm, t):
    if nm == "pushup": return blend(PO["upA"], PO["upB"], .5 - .5 * math.cos(t * 4.6))
    if nm == "pushslow": return blend(PO["upA"], PO["upB"], ss(clamp(t / 1.6)) if t < 2 else 1 - .55 * ss((t - 2) / 1.6))
    if nm == "pushfast": return blend(PO["upA"], PO["upB"], .5 - .5 * math.cos(t * 13))
    if nm == "jumpy": p = dict(PO["cheer"]); h = abs(math.sin(t * 7)) * .22; p["hip"] = (0, 0, .9 + h); p["feet"] = [(x, y, z + h * .9) for x, y, z in p["feet"]]; p["hands"] = [(x, y, z + h) for x, y, z in p["hands"]]; return p
    if nm == "strainx": return blend(PO["strain"], PO["strain2"], ss(.5 + .7 * math.sin(t * 5)))
    if nm == "gripx": return blend(PO["grip"], PO["grip2"], ss(.5 + .6 * math.sin(t * 3.2)))
    return PO[nm]
def actor(keys, t):
    """keys: (time s, pose, x, y, facing deg, transition s). Walks when the distance is large; otherwise a pose change with overshoot."""
    i = max([j for j, k in enumerate(keys) if k[0] <= t] or [0]); k = keys[i]; pv = keys[max(0, i - 1)]; tr = k[5] if len(k) > 5 else .3; u = clamp((t - k[0]) / tr) if i else 1
    d = math.hypot(k[2] - pv[2], k[3] - pv[3]); mv = i > 0 and d > .55 and u < 1; e = ss(u) if mv else bk(u, .8) if u < 1 else 1
    x, y = mix(pv[2], k[2], e), mix(pv[3], k[3], e); a0, a1 = pv[4], k[4]; a1 += 360 * round((a0 - a1) / 360); fa = mix(a0, a1, ss(u * (4 if mv else 1.3)))
    p = blend(live(pv[1], t), live(k[1], t), ss(u) if mv else bk(u)) if u < 1 else dict(live(k[1], t - k[0] if k[1] == "pushslow" else t))
    if mv:
        run = d / tr > 3.4; ph = d * e * (4.4 if run else 5.6); st = math.sin(ph); q = .46 if run else .32
        p["feet"] = [(q * st, .14, max(0, math.cos(ph)) * (.26 if run else .12)), (-q * st, -.14, max(0, -math.cos(ph)) * (.26 if run else .12))]; p["hip"] = (0, 0, .88 + .035 * abs(math.cos(ph))); p["lean"] = .3 if run else .1
        if k[1] not in ("carryd", "hold"): p["hands"] = [(-.32 * st + .08, .38, 1.0), (.32 * st + .08, -.38, 1.0)]
    br = math.sin(t * 3.6 + k[2]) * .01; p["hip"] = (p["hip"][0], p["hip"][1], p["hip"][2] + br); p["hands"] = [(a, b, c + br * 1.4) for a, b, c in p["hands"]]
    return p, x, y, fa

# ---------------------------------------------------------------- shots.  cam: (pos, target, lens) start -> end
def sh(l, a, st, cam, act, **k): return dict(l=l, a=a, set=st, cam=cam, act=act, **k)
CK = lambda *a: a
BR = dict(you=[(0, "gripx", -1.2, 0, 0)])
SH = [
 sh("n001", 0, "bridge", [((-3.6, -9.5, 3.4), (1.6, 0, .3), 32), ((-2.6, -8.2, 2.5), (1.2, 0, .5), 35)], BR, tilt=1, cable=1, hit=0),
 sh("n001", .45, "bridge", [((-.2, -2.0, 1.5), (-.75, 0, 1.0), 55), ((-.1, -1.7, 1.35), (-.75, 0, 1.0), 60)], BR, tilt=1, cable=1, dof=1.2),
 sh("n001", .74, "bridge", [((1.0, -2.6, 1.3), (-1.35, 0, 1.45), 60), ((.7, -2.2, 1.35), (-1.35, 0, 1.45), 66)], BR, tilt=1, cable=1, dof=1.5),
 sh("n002", 0, "bridge", [((9, -9, 1.0), (5.5, 0, -1.2), 34), ((8.2, -7.6, .4), (5.5, 0, -1.4), 36)], BR, tilt=1, cable=1, kids="scared"),
 sh("n002", .52, "bridge", [((-4.6, -4.2, .5), (1.8, 0, .9), 28), ((-4.2, -3.8, .5), (1.8, 0, .9), 30)], BR, tilt=1, cable=1, cracks=1),
 sh("n003", 0, "bridge", [((1.6, -3.6, 1.7), (-1.3, 0, 1.2), 50), ((1.3, -3.2, 1.6), (-1.3, 0, 1.25), 54)], BR, tilt=1, cable=1),
 sh("n003", .45, "bridge", [((.4, -4.2, 1.5), (-1.9, 0, 1.25), 50), ((-1.0, -3.6, 1.6), (-2.6, 0, 1.5), 56)], dict(you=[(0, "gripx", -1.2, 0, 0)], bro=[(0, "gripx", -2.7, 0, 0)]), tilt=1, cable=1),
 sh("n004", 0, "kitchen", [((.2, -4.6, 1.9), (.2, 0, 1.15), 42), ((.2, -3.9, 1.7), (.1, 0, 1.15), 45)], dict(you=[(0, "strainx", -.55, -.75, -60)]), jar="you", smallyou=1),
 sh("b005", 0, "kitchen", [((-1.6, -3.4, 1.7), (.4, -.3, 1.2), 45), ((-1.3, -3.2, 1.65), (.4, -.3, 1.2), 47)], dict(gp=[(0, "give", 1.1, -.8, 200)], you=[(0, "idle", -.5, -.75, 0), (.7, "reachd", -.4, -.75, 0)]), jar="gp", smallyou=1),
 sh("n006", 0, "kitchen", [((.6, -3.0, 1.6), (-.45, -.7, 1.2), 50), ((.4, -2.4, 1.45), (-.45, -.7, 1.25), 55)], dict(you=[(0, "hold", -.5, -.75, -50), (.8, "strain", -.5, -.75, -50)], gp=[(0, "happy", 1.35, -.6, 190)]), jar="you", smallyou=1),
 sh("n006", .52, "kitchen", [((-.2, -2.1, 1.35), (-.5, -.75, 1.3), 62), ((-.25, -1.85, 1.35), (-.5, -.75, 1.35), 68)], dict(you=[(0, "strainx", -.5, -.75, -75)]), jar="you", smallyou=1, red=1, dof=1.5),
 sh("n007", 0, "kitchen", [((-.6, -3.2, 1.6), (.9, -.7, 1.2), 50), ((-.3, -2.7, 1.5), (1.0, -.7, 1.3), 56)], dict(gp=[(0, "openj", 1.1, -.8, 215)], you=[(0, "shock", -.45, -.7, 0)]), jar="gp", lid=.9, smallyou=1),
 sh("b008", 0, "kitchen", [((1.0, -2.2, 1.35), (-.45, -.7, 1.35), 58), ((.9, -2.05, 1.35), (-.45, -.7, 1.35), 60)], dict(you=[(0, "shock", -.45, -.7, -20)]), smallyou=1),
 sh("b009", 0, "kitchen", [((-.5, -2.5, 1.5), (1.1, -.75, 1.55), 58), ((-.3, -2.3, 1.5), (1.1, -.75, 1.6), 62)], dict(gp=[(0, "finger", 1.1, -.8, 215)]), dof=1.8),
 sh("n010", 0, "kitchen", [((1.9, -4.2, 1.5), (-.2, -1.6, .6), 45), ((1.6, -3.9, 1.2), (-.2, -1.6, .5), 48)], dict(gp=[(0, "proud", 1.5, -1.2, 200)], you=[(0, "idle", -.6, -1.7, 0), (.9, "upA", -.6, -1.7, 0, .5)]), smallyou=1),
 sh("n010", .58, "kitchen", [((1.5, -2.9, .4), (.1, -1.7, .32), 55), ((1.3, -2.7, .35), (.1, -1.7, .3), 60)], dict(you=[(0, "pushslow", -.6, -1.7, 0)]), smallyou=1, red=1, dof=1.6),
 sh("b011", 0, "kitchen", [((1.5, -2.8, .5), (.1, -1.7, .25), 58), ((1.45, -2.75, .5), (.1, -1.7, .25), 60)], dict(you=[(0, "flop", -.6, -1.7, 0)]), smallyou=1, red=1, dof=1.6),
 sh("b012", 0, "kitchen", [((-.4, -3.6, .5), (1.3, -1.2, 1.3), 45), ((-.3, -3.4, .5), (1.3, -1.2, 1.35), 47)], dict(gp=[(0, "happy", 1.3, -1.2, 215), (1.4, "finger", 1.3, -1.2, 215)], you=[(0, "flop", -.6, -1.7, 0)]), smallyou=1),
 sh("n013", 0, "kitchen", [((-.2, -2.4, 1.6), (1.3, -1.2, 1.65), 62), ((0, -2.2, 1.65), (1.3, -1.2, 1.7), 70)], dict(gp=[(0, "think", 1.3, -1.2, 215)]), dof=1.8),
 sh("n014", 0, "hall", [((-3, -4.8, 1.8), (0, 0, 1.1), 40), ((-1.8, -4.6, 1.6), (.8, 0, 1.1), 42)], dict(you=[(0, "idle", -3.4, -.3, 0), (.1, "idle", 1.8, -.3, 0, 4.6)], k1=[(0, "happy", -1.4, 1.2, -60)], mom=[(0, "idle", 40, 0, 0)], k3=[(0, "happy", 3.0, 1.1, 200)]), smallyou=1),
 sh("n015", 0, "hall", [((-1.6, -3.4, .7), (.9, -.2, 1.5), 34), ((-1.4, -3.1, .6), (.9, -.2, 1.6), 36)], dict(bro=[(0, "proud", 1.4, -.2, 180)], you=[(0, "scared", -.3, -.3, 0)]), smallyou=1, dutch=.07),
 sh("n015", .55, "hall", [((-2.7, -2.6, 1.6), (.2, 1.0, 1.2), 42), ((-2.3, -2.1, 1.5), (.15, 1.4, 1.2), 45)], dict(bro=[(0, "proud", .9, .2, 120), (.25, "shove", .35, .55, 95, .25)], you=[(0, "scared", .1, .7, -90), (.4, "squash", .05, 2.15, -90, .3)]), smallyou=1, door=[(0, 1.9), (.95, 1.9), (1.25, 0)], hit=1.25, inside=1.12),
 sh("b016", 0, "hall", [((-1.1, -1.8, 1.4), (.35, .9, 1.7), 48), ((-1.0, -1.6, 1.4), (.35, .9, 1.72), 50)], dict(bro=[(0, "proud", .5, .9, 215)]), door=[(0, 0)], dof=2),
 sh("n017", 0, "kitchen", [((.6, -2.6, 1.5), (-.4, -.7, 1.2), 52), ((.5, -2.3, 1.45), (-.4, -.7, 1.25), 56)], dict(you=[(0, "strainx", -.45, -.75, -60), (1.6, "sad", -.45, -.75, -60)]), jar="you", smallyou=1, red=1),
 sh("n018", 0, "room", [((2.6, -3.6, 1.1), (.2, -.4, .5), 44), ((2.3, -3.3, .9), (.2, -.4, .5), 46)], dict(you=[(0, "pushup", -.5, -.4, 0)]), rain=1, smallyou=1),
 sh("n018", .2, "room", [((-2.6, -3.2, .8), (.1, -.4, .5), 48), ((-2.4, -3.0, .7), (.1, -.4, .5), 50)], dict(you=[(0, "pushup", -.5, -.4, 0)]), smallyou=1, red=1),
 sh("n018", .36, "room", [((-1.2, -4.0, 1.3), (1.2, .2, .9), 40), ((-1.0, -3.7, 1.2), (1.2, .2, .9), 42)], dict(you=[(0, "pushup", -.5, -.5, 0)]), tree=1, smallyou=1),
 sh("n018", .6, "room", [((1.7, -1.9, .35), (.2, -.4, .4), 55), ((1.5, -1.7, .3), (.2, -.4, .42), 60)], dict(you=[(0, "pushup", -.5, -.4, 0)]), smallyou=1, dof=1.6),
 sh("n019", 0, "room", [((2.2, -3.0, .7), (.2, -.4, .6), 46), ((1.8, -2.4, .5), (.2, -.4, .5), 52)], dict(you=[(0, "pushfast", -.5, -.4, 0)])),
 sh("n019", .5, "room", [((.9, -2.2, 1.2), (-.3, -.4, 1.35), 55), ((.8, -2.0, 1.25), (-.3, -.4, 1.4), 60)], dict(you=[(0, "upA", -.3, -.4, 0), (.05, "think", -.3, -.4, -50, .4), (1.2, "happy", -.3, -.4, -60, .3)]), dof=1.8),
 sh("n020", 0, "chart", [((-1, -7, 1.7), (1.5, 0, .9), 40), ((9, -9, 2.0), (12, 0, .9), 38)], dict(you=[(0, "idle", -2, -1.6, 0), (.05, "idle", 11.5, -1.6, 0, 4.4)]), grow=[0, .45]),
 sh("n020", .52, "chart", [((10, -11, 2.4), (15, 0, 2.0), 36), ((2, -40, 13), (22, 0, 13), 30)], dict(you=[(0, "shock", 11.5, -1.6, 0)]), grow=[.45, 1]),
 sh("n021", 0, "kitchen", [((.9, -3.2, 1.6), (-.3, -.7, 1.15), 48), ((.6, -2.6, 1.5), (-.4, -.7, 1.2), 54)], dict(you=[(0, "hold", -.5, -.75, -45)], gp=[(0, "happy", 1.3, -.6, 195)]), jar="you"),
 sh("n021", .72, "kitchen", [((.2, -2.2, 1.3), (-.4, -.8, 1.3), 52), ((.2, -2.1, 1.3), (-.4, -.8, 1.32), 54)], dict(you=[(0, "strain", -.5, -.75, -45), (.35, "shock", -.5, -.75, -45, .15)]), jar="you", smash=.32, hit=.32),
 sh("b022", 0, "kitchen", [((-.5, -2.5, 1.5), (1.1, -.75, 1.55), 56), ((-.4, -2.35, 1.5), (1.1, -.75, 1.55), 60)], dict(gp=[(0, "happy", 1.1, -.8, 210)]), dof=1.8),
 sh("n023", 0, "hall", [((-1.4, -3.0, 1.5), (.2, 1.0, 1.3), 42), ((-1.2, -2.8, 1.5), (.2, 1.0, 1.35), 44)], dict(bro=[(0, "shove", .35, .55, 95), (.9, "proud", .7, .4, 200, .4)], you=[(0, "squash", .05, 2.15, -90)]), door=[(0, 1.2), (.45, 0)], hit=.45, inside=.3),
 sh("n023", .56, "hall", [((1.2, -3.6, 1.4), (.1, .8, 1.25), 42), ((.9, -3.0, 1.4), (0, .8, 1.25), 46)], dict(bro=[(0, "proud", 1.6, .2, 170), (.9, "shock", 1.9, .1, 170, .2)], you=[(0, "squash", .05, 2.15, -90), (.55, "side", -.1, .75, -70, .6)]), door="carry", dt=.5, hit=.5, outside=.5),
 sh("b024", 0, "hall", [((1.5, -2.6, 1.4), (-.1, .6, 1.35), 50), ((1.3, -2.4, 1.4), (-.1, .6, 1.35), 53)], dict(you=[(0, "side", -.1, .75, -55)], bro=[(0, "shock", 1.6, .5, 190)]), door="carry"),
 sh("n025", 0, "drive", [((-6.5, -6.5, 2.0), (.6, 0, .9), 38), ((-5.6, -5.8, 1.7), (.6, 0, .9), 40)], dict(you=[(0, "idle", -4.2, -.6, 0), (1.2, "liftlow", -1.55, 0, 0, 1.3)]), car=0, ball=[(-3.4, -.8), (.8, 0)]),
 sh("n025", .62, "drive", [((-4.6, -4.6, .5), (.3, 0, 1.4), 32), ((-4.9, -5.0, .6), (.3, 0, 1.6), 32)], dict(you=[(0, "liftlow", -1.55, 0, 0), (.35, "lift", -1.55, 0, 0, .7)]), car=[.35, 1.0], ball=[(.8, 0), (.8, 0)], hit=1.0),
 sh("n026", 0, "drive", [((-2.9, -2.6, 1.5), (-1.55, 0, 1.45), 55), ((-2.7, -2.2, 1.5), (-1.55, 0, 1.5), 62)], dict(you=[(0, "lift", -1.55, 0, -40), (1.8, "lift", -1.55, 0, -70)]), car=[-9, -8], dof=1.8, worry=1),
 sh("n027", 0, "room", [((1.6, -2.6, 1.5), (.2, .3, 1.1), 48), ((1.3, -2.2, 1.4), (.3, .3, 1.1), 52)], dict(you=[(0, "reachd", -.35, .2, 0), (.7, "shock", -.4, .2, 0, .2)]), knob=.6, hit=.6),
 sh("n027", .38, "room", [((.8, -1.9, 1.5), (-.1, -.3, 1.3), 58), ((.7, -1.75, 1.5), (-.1, -.3, 1.3), 62)], dict(you=[(0, "lookp", -.4, -.3, -40)]), phone="you", crush=.45, hit=.45),
 sh("n027", .58, "kitchen", [((.7, -2.3, 1.4), (-.35, -.75, 1.28), 48), ((.6, -2.15, 1.38), (-.35, -.75, 1.3), 52)], dict(you=[(0, "hold", -.5, -.75, -45), (1.0, "sad", -.5, -.75, -45, .3)]), cup="you", crush=.95, hit=.95),
 sh("n028", 0, "kitchen", [((-.1, -4.2, 1.5), (.05, -.8, 1.1), 37), ((-.15, -3.9, 1.45), (-.1, -.8, 1.12), 38)], dict(mom=[(0, "idle", 1.5, -.8, 180), (.2, "arms", 1.0, -.8, 180, .5)], you=[(0, "idle", -.6, -.8, 0), (1.5, "stepb", -1.3, -.8, 0, .5)])),
 sh("b029", 0, "kitchen", [((-.5, -2.4, 1.45), (1.0, -.8, 1.5), 56), ((-.4, -2.25, 1.45), (1.0, -.8, 1.5), 60)], dict(mom=[(0, "arms", 1.0, -.8, 205), (.15, "sad", 1.0, -.8, 205, .5)]), dof=1.8),
 sh("n030", 0, "kitchen", [((.3, -2.3, 1.4), (-1.3, -.8, 1.35), 58), ((.2, -2.1, 1.4), (-1.3, -.8, 1.35), 62)], dict(you=[(0, "stepb", -1.3, -.8, -20), (1.2, "sad", -1.3, -.8, -30, .5)]), dof=1.8),
 sh("n030", .55, "hall", [((-4, -5.2, 2.4), (0, 0, 1.0), 38), ((-3.2, -5.2, 2.5), (.2, 0, 1.0), 36)], dict(you=[(0, "sad", 0, -1.2, -90)], k1=[(0, "hug", -1.5, .9, 180)], k3=[(0, "hug", -2.05, .9, 0)], k2=[(0, "happy", 2.4, 1.0, 200)], bro=[(0, "scared", 3.6, .9, 200)])),
 sh("n031", 0, "kitchen", [((3.2, -4.6, 2.2), (.4, 0, 1.0), 38), ((2.6, -4.0, 1.9), (.3, 0, 1.0), 40)], dict(you=[(0, "sitsad", -.95, -.05, 0)], gp=[(0, "sad", 2.35, -.1, 190)]), night=1, plate=1),
 sh("b032", 0, "kitchen", [((1.2, -2.0, 1.45), (2.6, .2, 1.55), 52), ((1.3, -1.9, 1.5), (2.6, .2, 1.58), 56)], dict(gp=[(0, "sad", 2.6, .2, 210)]), night=1, dof=2),
 sh("n033", 0, "kitchen", [((.5, -1.9, 1.35), (-.95, -.05, 1.15), 56), ((.3, -1.7, 1.3), (-.95, -.05, 1.15), 64)], dict(you=[(0, "sitsad", -.95, -.05, -30)]), night=1, plate=1, dof=1.8),
 sh("n034", 0, "bridge", [((-3.8, -11, 2.8), (-2, 0, 1.0), 34), ((-1.5, -10.5, 2.2), (.5, 0, .9), 36)], dict(you=[(0, "idle", -9.5, -1.6, 0), (.05, "idle", -5.5, -1.6, 0, 4.4)]), tilt=0, busx=[-6, 3.6]),
 sh("n035", 0, "bridge", [((-3, -10, 1.6), (4.5, 0, 1.0), 34), ((-2, -9.4, .9), (5, 0, .2), 34)], dict(you=[(0, "shock", -5, -1.4, 0)]), tilt=[.7, 1.8], hit=.7, kids="scared", snap=.6),
 sh("n035", .5, "bridge", [((8.6, -6.6, .4), (5.4, 0, -.9), 40), ((8.0, -5.8, 0), (5.4, 0, -1.2), 42)], dict(you=[(0, "shock", -5, -1.4, 0)]), tilt=1, kids="scared"),
 sh("n035", .74, "bridge", [((-1.0, -5.2, 1.1), (-1.6, 0, 1.1), 40), ((1.2, -4.0, 1.2), (-1.1, 0, 1.1), 44)], dict(you=[(0, "idle", -5.5, -.6, 0), (.02, "catch", -1.5, 0, 0, .75), (.95, "grip", -1.2, 0, 0, .15)]), tilt=1, cable=[.7], hit=1.0),
 sh("n036", 0, "bridge", [((-.4, -2.0, .35), (-1.1, 0, .25), 48), ((-.4, -1.8, .3), (-1.1, 0, .25), 52)], BR, tilt=1, cable=1, cracks=1, hit=.2),
 sh("n036", .38, "bridge", [((0, -1.8, 1.4), (-.8, 0, 1.08), 60), ((0, -1.6, 1.35), (-.8, 0, 1.08), 66)], BR, tilt=1, cable=1, red=1, dof=1.4),
 sh("n036", .68, "bridge", [((.6, -2.0, 1.4), (-1.4, 0, 1.42), 60), ((.4, -1.7, 1.42), (-1.4, 0, 1.45), 68)], BR, tilt=1, cable=1, red=1, dof=1.5),
 sh("n037", 0, "bridge", [((.8, -4.4, 1.4), (-2.1, 0, 1.2), 44), ((.4, -4.0, 1.4), (-2.2, 0, 1.25), 46)], dict(you=[(0, "gripx", -1.2, 0, 0)], bro=[(0, "idle", -6.5, -.8, 0), (.05, "catch", -3.0, 0, 0, 1.1), (1.25, "grip", -2.7, 0, 0, .2)]), tilt=1, cable=1),
 sh("n038", 0, "bridge", [((-.8, -2.8, 1.6), (-2.8, 0, 1.6), 54), ((-1.0, -2.5, 1.6), (-2.8, 0, 1.65), 58)], dict(you=[(0, "gripx", -1.2, 0, 0)], bro=[(0, "gripx", -2.7, 0, 0)]), tilt=1, cable=1, dof=2),
 sh("b039", 0, "bridge", [((1.2, -3.4, 1.5), (-1.9, 0, 1.35), 50), ((1.0, -3.1, 1.5), (-1.9, 0, 1.4), 53)], dict(you=[(0, "grip", -1.2, 0, 0), (.9, "grip2", -1.2, 0, -25, .3)], bro=[(0, "gripx", -2.7, 0, 0)]), tilt=1, cable=1),
 sh("n040", 0, "bridge", [((-1.6, -3.0, .4), (-1.8, 0, .5), 42), ((-2.2, -3.0, .4), (-2.2, 0, .5), 42)], dict(you=[(0, "grip", -1.2, 0, 0), (.3, "grip2", -1.7, 0, 0, .4), (1.4, "grip", -2.2, 0, 0, .4)], bro=[(0, "gripx", -2.7, 0, 0), (.4, "gripx", -3.2, 0, 0, .4), (1.5, "gripx", -3.7, 0, 0, .4)]), tilt=[0, 2.6, 1, .45], cable=1, cracks=1),
 sh("n040", .55, "bridge", [((-1.5, -9, 2.6), (.6, 0, .8), 34), ((-1.8, -9.6, 2.9), (.2, 0, .9), 34)], dict(you=[(0, "gripx", -3.2, 0, 0)], bro=[(0, "gripx", -4.7, 0, 0)]), tilt=[0, 1.6, .45, 0], cable=1),
 sh("n041", 0, "bridge", [((-.6, -6.4, 1.9), (-1.9, 0, 1.0), 38), ((-1.2, -5.6, 1.7), (-2.2, 0, 1.05), 42)], dict(you=[(0, "sad", -2.6, -.4, 200)], bro=[(0, "jumpy", -4.2, .8, -60)], k1=[(0, "jumpy", -1.4, -1.0, 200)], k2=[(0, "jumpy", -1.0, .6, 200)], k3=[(0, "jumpy", -3.4, -1.5, 40)]), tilt=0, busx=[3.2, 3.2], confetti=1),
 sh("n042", 0, "bridge", [((-3.9, -2.3, 1.5), (-2.6, -.4, 1.35), 54), ((-3.7, -2.0, 1.45), (-2.6, -.4, 1.35), 60)], dict(you=[(0, "lookp", -2.6, -.4, 215)], k1=[(0, "jumpy", -1.2, .7, 200)]), tilt=0, busx=[3.2, 3.2], phone="you", dof=1.6),
 sh("n042", .5, "bridge", [((-3.3, -1.5, 1.4), (-2.6, -.4, 1.5), 70), ((-3.2, -1.4, 1.42), (-2.6, -.4, 1.52), 78)], dict(you=[(0, "lookp", -2.6, -.4, 230), (.5, "scared", -2.6, -.4, 230, .5)]), tilt=0, busx=[3.2, 3.2], dof=1.4),
 sh("n043", 0, "hospital", [((2.6, -4.4, 2.2), (-.9, .9, 1.25), 38), ((1.7, -3.7, 1.95), (-1.0, .9, 1.3), 42)], dict(gp=[(0, "lie", 0, 0, 0)], you=[(0, "sad", 1.5, .2, 170), (.6, "sad", 1.25, .3, 170, .5)]), bed=1, clock="11:40"),
 sh("b044", 0, "hospital", [((-.7, -1.5, 1.7), (-1.75, .7, 1.75), 50), ((-.8, -1.3, 1.7), (-1.75, .7, 1.75), 54)], dict(gp=[(0, "liesm", 0, 0, 0)]), bed=1, clock="11:40", dof=2),
 sh("n045", 0, "hospital", [((.1, -3.0, 2.0), (-.9, 2.3, 2.7), 40), ((0, -2.7, 2.1), (-.9, 2.3, 3.0), 46)], dict(gp=[(0, "lie", 0, 0, 0)], you=[(0, "sitr", -.98, 1.9, -112)]), bed=1, clock="11:40"),
 sh("n045", .5, "hospital", [((-.4, -.7, 1.6), (-.8, 1.7, 1.42), 46), ((-.45, -.45, 1.6), (-.8, 1.7, 1.42), 50)], dict(you=[(0, "sitr", -.98, 1.9, -112)], gp=[(0, "lie", 0, 0, 0)]), bed=1, clock="11:40", dof=2),
 sh("b046", 0, "hospital", [((-.6, -1.4, 1.7), (-1.75, .7, 1.75), 52), ((-.7, -1.2, 1.7), (-1.75, .7, 1.75), 56)], dict(gp=[(0, "lie", 0, 0, 0)]), bed=1, clock="11:40", dof=2),
 sh("n047", 0, "hospital", [((.5, -3.0, 1.9), (-1.15, 1.0, 1.4), 44), ((.2, -2.6, 1.8), (-1.15, 1.0, 1.42), 47)], dict(gp=[(0, "lie", 0, 0, 0)], you=[(0, "sitr", -.98, 1.9, -112)]), bed=1, clock="11:58"),
 sh("n047", .3, "hospital", [((-.6, -.9, 1.75), (-1.0, 1.2, 1.3), 58), ((-.65, -.7, 1.7), (-1.0, 1.2, 1.3), 64)], dict(gp=[(0, "lie", 0, 0, 0)], you=[(0, "sitr", -.98, 1.9, -112)]), bed=1, clock="11:58", dof=1.8),
 sh("n047", .55, "hospital", [((-.35, -.5, 1.55), (-.78, 1.8, 1.45), 52), ((-.4, -.25, 1.55), (-.78, 1.8, 1.45), 57)], dict(gp=[(0, "lie", 0, 0, 0)], you=[(0, "sitr", -.98, 1.9, -112)]), bed=1, clock="11:58", dof=1.8),
 sh("n048", 0, "hospital", [((-.5, -1.4, 2.9), (-.9, 2.3, 3.4), 60), ((-.5, -1.2, 2.95), (-.9, 2.3, 3.42), 64)], dict(), bed=0, clock="11:58"),
 sh("n049", 0, "hospital", [((-.7, -.4, 3.1), (-.9, 2.3, 3.44), 64), ((-.7, -.2, 3.15), (-.9, 2.3, 3.45), 70)], dict(), bed=0, clock="11:59"),
 sh("n050", 0, "hospital", [((-.4, -.3, 1.55), (-.78, 1.8, 1.45), 56), ((-.5, .1, 1.52), (-.78, 1.8, 1.46), 64)], dict(gp=[(0, "liesm", 0, 0, 0)], you=[(0, "sitr", -.98, 1.9, -112)]), bed=1, clock="11:59", dof=1.7),
 sh("n051", 0, "hospital", [((-.6, -.6, 3.05), (-.9, 2.3, 3.44), 60), ((-.6, -.6, 3.05), (-.9, 2.3, 3.44), 62)], dict(), bed=0, clock="12:00", hit=.1),
 sh("n051", .3, "hospital", [((-.2, -1.6, 1.75), (-.85, 1.5, 1.35), 48), ((-.25, -1.4, 1.75), (-.85, 1.5, 1.35), 50)], dict(gp=[(0, "lie", 0, 0, 0)], you=[(0, "sitr", -.98, 1.9, -112), (1.2, "sitlow", -.98, 1.9, -108, 1.0)]), bed=1, clock="12:00", drain=1),
 sh("n052", 0, "hospital", [((.6, -3.0, 1.95), (-1.1, 1.0, 1.45), 44), ((.1, -2.1, 1.8), (-1.25, 1.0, 1.5), 52)], dict(gp=[(0, "liesm", 0, 0, 0), (1.3, "liehug", 0, 0, 0, .6)], you=[(0, "sitlow", -.98, 1.9, -112), (.9, "sithug2", -1.12, 1.42, -138, .8)]), bed=1, clock="12:00"),
 sh("b053", 0, "hospital", [((-.6, -1.2, 1.75), (-1.45, .95, 1.62), 52), ((-.65, -1.0, 1.75), (-1.45, .95, 1.64), 56)], dict(gp=[(0, "liehug", 0, 0, 0)], you=[(0, "sithug2", -1.12, 1.42, -138)]), bed=1, clock="12:00", dof=2.4),
 sh("n054", 0, "kitchen", [((.5, -2.8, 1.5), (.45, -.1, 1.1), 50), ((.3, -3.4, 1.6), (.1, -.4, 1.1), 48)], dict(you=[(0, "idle", -2.6, -.75, 0), (.4, "idle", -.6, -.6, 0, 1.6)]), jar="table"),
 sh("n054", .55, "kitchen", [((-.2, -2.2, 1.35), (-.5, -.75, 1.3), 60), ((-.25, -1.95, 1.35), (-.5, -.75, 1.33), 66)], dict(you=[(0, "strainx", -.5, -.75, -75)]), jar="you", red=1, dof=1.5),
 sh("n055", 0, "kitchen", [((.2, -3.7, 1.55), (0, -.8, 1.3), 44), ((.1, -3.2, 1.5), (-.02, -.8, 1.36), 48)], dict(you=[(0, "strain", -.45, -.8, 0), (1.3, "happy", -.45, -.8, -10, .4)], mom=[(0, "idle", 1.6, -.7, 185), (.1, "openj", .42, -.8, 180, .9)]), jar="mid", lid=1.7),
 sh("n056", 0, "kitchen", [((2.2, -4.4, 1.8), (-.1, -1.5, .7), 42), ((1.9, -4.0, 1.4), (-.1, -1.6, .5), 44)], dict(mom=[(0, "happy", 1.6, -.9, 200)], you=[(0, "happy", -.6, -1.7, 0), (.7, "upA", -.6, -1.7, 0, .6)]), jar="table"),
 sh("n056", .6, "kitchen", [((1.6, -2.9, .4), (.1, -1.7, .36), 54), ((1.4, -2.7, .36), (.1, -1.7, .36), 58)], dict(you=[(0, "pushup", -.6, -1.7, 0)]), dof=1.6),
 sh("n057", 0, "kitchen", [((1.2, -2.5, .34), (.2, -1.7, .36), 62), ((1.0, -2.3, .34), (.2, -1.7, .38), 70)], dict(you=[(0, "pushslow", -.6, -1.7, 0)]), dof=1.5, smileend=1),
]
for i, s in enumerate(SH):
    ln = LN[s["l"]]; s["f0"] = ln["from"] + int(ln["dur"] * s["a"])
SH.sort(key=lambda s: s["f0"])
for i, s in enumerate(SH): s["f1"] = SH[i + 1]["f0"] if i + 1 < len(SH) else T["total"]
VO = {0: (.74, .3, .35), 1: (1.0, -.42, .3), 2: (1.12, .1, 0), 7: (1.2, -.35, -.1), 28: (1.0, -.25, .1), 35: (1.0, .45, 0), 36: (1.05, .1, 0), 38: (1.0, .3, .5), 39: (1.0, .3, .5), 51: (.8, .4, .6)}  # vertical reframing: zoom, x, z
for i, s in enumerate(SH): s["vz"], s["vx"], s["vu"] = VO.get(i, (1.12, 0, 0))
missing = [x["id"] for x in T["lines"] if not any(s["l"] == x["id"] for s in SH)]; assert not missing, missing

# ---------------------------------------------------------------- lights and camera
SUN = light("SUN", (-4, -7, 9), 2.6); KEY = light("AREA", (0, 0, 4), 0, 3); cam = bpy.data.cameras.new("cam"); co = bpy.data.objects.new("cam", cam); sc.collection.objects.link(co); sc.camera = co; cam.clip_end = 300; cam.sensor_width = 36
LOOK = {"kitchen": ("#7a5638", 2.5, "#ffe2b8", (.6, -1, 3.6), 120, "#ffd9a0"), "hall": ("#6fb0a8", 2.6, "#fff6e8", (0, 0, 4.4), 160, "#ffffff"), "room": ("#141a44", .9, "#8fa8ff", (3.6, .6, 2.2), 260, "#ffc878"), "drive": ("#8fd0f8", 3.1, "#fff2d8", (0, 0, 9), 0, "#ffffff"), "bridge": ("#a8dcf8", 3.1, "#ffe9c8", (0, 0, 9), 0, "#ffffff"), "hospital": ("#0c2436", .75, "#8fc4ff", (-2.4, -.6, 2.6), 230, "#ffc27a"), "chart": ("#0d1230", 1.6, "#c8d4ff", (0, -6, 6), 300, "#7fb0ff")}
TILT = math.radians(24); PIV = Vector((2.05, 0, 0))
cur = [None]
def vis(s):
    if cur[0] is s: return
    cur[0] = s; on = {s["set"]} | ({"bridge_front"} if s["l"] == "n034" else set()) | ({"room_tree"} if s.get("tree") else set())
    for n, os_ in SETS.items():
        for o in os_: o.hide_render = n not in on
    pr = set()
    if s["set"] == "hall": pr |= {"ldoor"}
    if s["set"] == "bridge": pr |= {"deck", "bus", "kids", "dust"} | ({"cable"} if s.get("cable") else set()) | ({"cracks"} if s.get("cracks") else set())
    if s["set"] == "hospital": pr |= {"pulse", "clock", "dust"} | ({"blanket"} if s.get("bed") else set())
    if s["set"] == "chart": pr |= {"bars"}
    if s["set"] == "drive": pr |= {"car", "ball"}
    if s["set"] in ("kitchen", "room"): pr |= {"dust"}
    for k in ("rain", "jar", "phone", "cup", "plate", "knob"): pr |= {k} if s.get(k) is not None else set()
    if s.get("smash") or s.get("crush"): pr |= {"shard"}
    for n, os_ in PROPS.items():
        for o in os_: o.hide_render = n not in pr
    for n, (r, k) in CAST.items(): r.show(n in s["act"])
    w, se, sc_, kl, ke, kc = LOOK[s["set"]]
    if s.get("night"): w, se, sc_, ke, kc = "#1c1a34", .55, "#8f9cff", 260, "#ffb868"
    WB.default_value = (*lin(w), 1); SUN.data.energy = se; SUN.data.color = lin(sc_); KEY.location = kl; KEY.data.energy = ke; KEY.data.color = lin(kc)
    WIN.node_tree.nodes["Emission"].inputs[0].default_value = (*lin("#1c2a66" if s.get("night") else "#bfe9ff"), 1)
    for k, o in CL.items(): o.hide_render = s.get("clock") != k or "clock" not in pr
def hide(o, h):
    o.hide_render = h
    for c in o.children: c.hide_render = h
def deck_m(k): a = TILT * k; return Matrix.Translation(PIV) @ Matrix.Rotation(a, 4, "Y")
def setframe(f):
    s = next(q for q in reversed(SH) if q["f0"] <= f); vis(s); t = (f - s["f0"]) / 30; dur = (s["f1"] - s["f0"]) / 30; u = clamp(t / max(dur, .01)); ln = LN[s["l"]]
    for n, keys in s["act"].items():
        rig, k = CAST[n]; p, x, y, fa = actor(keys, t); role = {"you": "you", "gp": "gramps", "bro": "coach", "mom": "mom"}.get(n)
        if n == "you": k = .8 if s.get("smallyou") else .9
        if ln["r"] == role and ln["env"]:
            j = f - ln["say"]; e = ln["env"][j] if 0 <= j < len(ln["env"]) else 0
            if e > .12: p["open"] = .35 + .9 * e
            p["nod"] = p["nod"] + .05 * e
        if s.get("worry"): p["brow"] = mix(p["brow"], 1.2, ss((t - 1.6) / .6)); p["smile"] = 0 if t > 1.7 else p["smile"]
        if s.get("smileend") and t > 1.2: p["smile"] = 1; p["open"] = 0; p["brow"] = .2
        root = Matrix.Translation((x, y, 0)) @ Matrix.Rotation(math.radians(fa), 4, "Z") @ Matrix.Scale(k, 4)
        if n == "gp" and s["set"] == "hospital": root = Matrix.Translation((-1.75, .72, 1.06)) @ Matrix.Scale(.98, 4)
        rig.set(root, p, f)
        if n == "you" and ("inside" in s or "outside" in s): rig.show(t < s["inside"] if "inside" in s else t >= s["outside"])
        elif n == "you": rig.show(True)
        if n == "you": rig.tint((.95, .32, .22), (.22 + .06 * math.sin(t * 9)) if s.get("red") else 0) if not s.get("drain") else rig.tint((.75, .85, 1), .35 * ss(t / 2.2) * (1 - ss((t - 2.6) / 1)))
        if n == "gp": rig.tint((.8, .88, .95), .22 if s["set"] == "hospital" else 0)
    H = {n: (CAST[n][0].hw[0] + CAST[n][0].hw[1]) / 2 for n in s["act"]}
    if s.get("jar") is not None:
        j = s["jar"]; c = H[j] if j in H else Vector((.75, -.35, 1.18)) if j == "table" else (H["you"] + H["mom"]) / 2; lid = ss((t - s["lid"]) / .35) if s.get("lid") else 0; gone = s.get("smash") and t > s["smash"]
        if j == "gp" and s["l"] == "b005": c = CAST["gp"][0].hw[1]
        JAR[0].matrix_world = Matrix.Translation(c); JAR[1].matrix_world = Matrix.Translation(c + Vector((.12 * lid, -.05 * lid, .17 + .3 * lid - .12 * lid * lid))) @ Matrix.Rotation(lid * 1.2, 4, "Y"); hide(JAR[0], bool(gone)); hide(JAR[1], bool(gone))
    if s.get("phone"): c = CAST["you"][0].hw[1]; a = math.radians(s["act"]["you"][0][4]); m = Matrix.Translation(c + Vector((0, 0, .12))) @ Matrix.Rotation(a, 4, "Z"); PHONE[0].matrix_world = m; PHONE[1].matrix_world = m @ Matrix.Translation((-.018, 0, 0)); g = bool(s.get("crush") and t > s["crush"]); hide(PHONE[0], g); hide(PHONE[1], g)
    if s.get("cup"): CUP.matrix_world = Matrix.Translation(H["you"] + Vector((0, 0, .03))); hide(CUP, t > s["crush"])
    if s.get("plate"): PLATE.location = (-.25, -.05, 1.05)
    ev = s.get("smash") or s.get("crush")
    if ev:
        c = H["you"]; v = max(0, t - ev) * 30
        for i, o in enumerate(SHARD): a = i * .52; hide(o, v <= 0); o.matrix_world = Matrix.Translation(c + Vector((math.cos(a) * .035 * v, math.sin(a) * .03 * v, .05 * v * (.6 + .4 * math.sin(i * 2)) - .0055 * v * v))) @ Matrix.Rotation(v * .3 + i, 4, "X")
    if s.get("knob") is not None: c = t > s["knob"]; KNOB[0].matrix_world = Matrix.Translation((.75, .3, 1.45)) @ Matrix.Rotation(PI / 2, 4, "Z"); KNOB[1].matrix_world = Matrix.Translation((.6 if not c else .56, -.1, 1.02)) @ Matrix.Diagonal((1, 1, 1, 1) if not c else (.55, 1.5, .5, 1)) @ Matrix.Rotation(0 if not c else .7, 4, "X")
    if s["set"] == "hall":
        d = s.get("door", [(0, 0)])
        if d == "carry" and t >= s.get("dt", 0): h1 = CAST["you"][0].hw[1]; m = Matrix.Translation((h1.x - .34, h1.y - .02, 1.3)) @ Matrix.Rotation(.25 + .04 * math.sin(t * 3), 4, "Z") @ Matrix.Rotation(.05, 4, "Y")
        else:
            an = 0
            if d != "carry":
                for (a, b), (c_, e) in zip(d, d[1:] + [d[-1]]): an = mix(b, e, ss((t - a) / max(c_ - a, .01))) if t >= a else an
            m = Matrix.Translation((-.38, 1.93, 1.27)) @ Matrix.Rotation(-an, 4, "Z") @ Matrix.Translation((.43, 0, 0))
        LDOOR.matrix_world = m; [setattr(o, "matrix_world", m @ Matrix.Translation((0, -.045, .88 - .12 * i))) for i, o in enumerate(lv)]
    if s["set"] == "drive":
        c = s["car"]; k = 0 if c == 0 else bk((t - c[0]) / (c[1] - c[0]), .7); M = Matrix.Translation((1.75, 0, .42)) @ Matrix.Rotation(-.36 * k * -1, 4, "Y") @ Matrix.Translation((-1.25, 0, -.42))
        for o, m in CAR: o.matrix_world = M @ m
        if s.get("ball"): (ax, ay), (bx, by) = s["ball"]; e = ss(t / 1.5); BALL.location = (mix(ax, bx, e), mix(ay, by, e), .22); BALL.rotation_mode = "XYZ"; BALL.rotation_euler = (0, e * 14, 0)
        hide(BALL, not s.get("ball"))
    if s["set"] == "bridge":
        q = s.get("tilt", 0); k = q if isinstance(q, (int, float)) else (mix(q[2], q[3], ss((t - q[0]) / (q[1] - q[0]))) if len(q) == 4 else bk((t - q[0]) / (q[1] - q[0]), .5) if t > q[0] else 0); sw = .012 * math.sin(f * .19) * k
        D = deck_m(k + sw); DECK[0].matrix_world = D @ Matrix.Translation((6, 0, -.35)); DECK[1].matrix_world = D @ Matrix.Translation((6, 0, .01)); bx = s.get("busx"); B = D @ Matrix.Translation((mix(3.9, 5.2, clamp(k)), 0, 0)) if not bx else Matrix.Translation((mix(bx[0], bx[1], ss(u)), 0, 0)) if bx[0] < 2 else Matrix.Translation((5.6, 0, 0))
        for o, m in BUS: o.matrix_world = B @ m
        for hd, hr, i in KHEAD: z = 1.9 + .05 * math.sin(f * .33 + i * 2); m = B @ Matrix.Translation((-2.5 + i * 1.2, -1.19, z)); hd.matrix_world = m @ Matrix.Diagonal((1, .35, 1, 1)); hr.matrix_world = m @ Matrix.Translation((0, .03, .09)) @ Matrix.Diagonal((1, .35, .8, 1))
        if s.get("cable"):
            on = not isinstance(s["cable"], list) or t > s["cable"][0]; h = CAST["you"][0].hw; e = B @ Vector((-3.35, 0, 1.0)); tail = CAST["bro"][0].hw if "bro" in s["act"] and (t > 1.2 or s["l"] != "n037") else None; vb = .02 * math.sin(f * 2.1)
            if on: between(CABLE[0], h[0], e + Vector((0, 0, vb))); between(CABLE[1], h[1], h[0]); between(CABLE[2], (tail[0] if tail else h[1] + Vector((-.9, -.25, -1.02))), h[1])
            else: g = Vector((-.9, -.1, .25 + .5 * math.sin(t * 5))); between(CABLE[0], g, e); between(CABLE[1], g, g + Vector((-.3, 0, .1))); between(CABLE[2], g, g + Vector((-.2, 0, .1)))
        if s.get("cracks"):
            for i, o in enumerate(CRACKS): a = i * .55; g = ss((t + (1 if s["l"] != "n036" else 0) - i * .05) / .5); r = (.25 + .35 * (i % 3)) * g; o.matrix_world = Matrix.Translation((-1.0 + r * math.cos(a), r * math.sin(a) * .9, .03)) @ Matrix.Rotation(a, 4, "Z") @ Matrix.Diagonal((max(g, .01), 1, 1, 1))
    if s.get("rain"):
        for i, o in enumerate(RAIN): x = .85 + (i * .37) % 1.9; z = 3.4 - ((t * 3.4 + i * .43) % 1.7); between(o, Vector((x, 2.38, z)), Vector((x - .03, 2.38, z - .16)))
    if s["set"] == "hospital":
        BLANKET.scale = (1, 1, 1 + .035 * math.sin(f * .07))
        for i, o in enumerate(PULSE): x = i / 13; ph = (x * 2 - f * .025) % 1; o.location = (-1.36 + x * .72, 2.11, 2.35 + (.2 * math.exp(-((ph - .5) / .05) ** 2) - .1 * math.exp(-((ph - .6) / .05) ** 2)))
    if s["set"] == "chart":
        g = mix(s["grow"][0], s["grow"][1], ss(u) if s["grow"][1] < 1 else u ** 1.4) * 34
        for i, o in enumerate(BARS): h = .22 * 1.01 ** (i * 14); e = bk(g - i, 1.2) if g > i else 0; o.matrix_world = Matrix.Translation((i * 1.15, .6, max(h * e, .02) / 2)) @ Matrix.Diagonal((1, 1, max(h * e, .02), 1))
    for i, o in enumerate(STARS):
        r1, r2, r3 = (i * .618) % 1, (i * .381) % 1, (i * .757) % 1; cx, cy = s["cam"][0][1][0], s["cam"][0][1][1]
        if s.get("confetti"): o.location = (cx - 4 + r1 * 8, cy - 2.5 + r2 * 5, 4.5 - ((t * (.8 + r3) + r2 * 5) % 4.6)); o.scale = (3, 1, 3)
        else: o.location = (cx - 3 + r1 * 6 + .2 * math.sin(f * .011 + i), cy + .35 + r2 * 1.8, .3 + (r3 * 2.6 + f * .0016 * (1 + r1)) % 2.6); o.scale = (.6, .6, .6)
    # camera: eased move, tiny breathing drift, a shake only when something hits
    (p0, g0, l0), (p1, g1, l1) = s["cam"]; e = .45 * u + .55 * ss(u); hx = s.get("hit"); k = .11 * math.exp(-(t - hx) * 7) if hx is not None and t >= hx else 0; con = .008 if s["set"] == "bridge" and s.get("cable") else 0
    j = Vector((math.sin(f * 2.3), math.cos(f * 1.9), math.sin(f * 2.9 + 1))) * (k + con); br = Vector((math.sin(f * .031), 0, math.cos(f * .024))) * .012
    pos = Vector(p0).lerp(Vector(p1), e) + j + br; tg = Vector(g0).lerp(Vector(g1), e) + j * .6 + Vector((s["vx"], 0, s["vu"])); co.location = pos
    q = (tg - pos).to_track_quat("-Z", "Y"); co.rotation_mode = "QUATERNION"; co.rotation_quaternion = q @ Quaternion((0, 0, 1), s.get("dutch", 0)); punch = 1 + .05 * math.exp(-t * 6); cam.lens = mix(l0, l1, e) * .62 * punch * s.get("vz", 1.12)
    cam.dof.use_dof = bool(s.get("dof")); cam.dof.focus_distance = (tg - pos).length; cam.dof.aperture_fstop = s.get("dof", 2) * 1.5
    return s
os.makedirs(OUT, exist_ok=True); t0 = time.time(); n = 0
if args[1] == "thumb":  # 1280x720 picture for the thumbnail: small kid, whole bus, one hand
    PO["one"] = P(hands=[(-.02, .5, 1.02), (.02, -.42, 2.38)], smile=1, brow=-.5, lean=-.06, feet=sym(0, .26, 0), yaw=.1, wide=.9)
    q = sh("n001", 0, "bridge", [((-.35, -5.6, .62), (-.5, 0, 1.72), 45)] * 2, dict(you=[(0, "one", .62, -.6, -92)]), tilt=0, busx=[3, 3]); q["f0"], q["f1"] = 0, 10 ** 6
    keep = SH[:]; SH[:] = [q]; sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1280, 720, 100; sc.eevee.taa_render_samples = 64; setframe(20)
    pp = dict(PO["one"]); pp["al"] = (1, 1.75); CAST["you"][0].set(Matrix.Translation((.62, -.6, 0)) @ Matrix.Rotation(math.radians(-92), 4, "Z") @ Matrix.Scale(.98, 4), pp, 20)
    h = CAST["you"][0].hw[1]; B = Matrix.Translation((h.x - .55, h.y + .3, h.z + .03)) @ Matrix.Rotation(-.07, 4, "Y") @ Matrix.Rotation(-.16, 4, "Z") @ Matrix.Scale(.56, 4)
    for o, m in BUS: o.matrix_world = B @ m
    for hd, hr, i in KHEAD: m = B @ Matrix.Translation((-2.5 + i * 1.2, -1.19, 1.92)); hd.matrix_world = m @ Matrix.Diagonal((1, .35, 1, 1)); hr.matrix_world = m @ Matrix.Translation((0, .03, .09)) @ Matrix.Diagonal((1, .35, .8, 1))
    for o in PROPS["deck"]: o.hide_render = False
    sc.render.filepath = OUT + "/thumb.png"; bpy.ops.render.render(write_still=True); print("DONE thumb", flush=True); sys.exit(0)
ONLY = set(int(x) for x in args[3].split(",")) if STILLS and len(args) > 3 else None
if STILLS: todo = [(i, s["f0"] + int((s["f1"] - s["f0"]) * .62)) for i, s in enumerate(SH) if s["l"] in VL]; print("SHOTS", len(SH), "frames", T["total"], flush=True)
else: todo = [(None, f) for l in VL for f in range(LN[l]["from"], LN[l]["from"] + LN[l]["dur"])][(int(args[3]) if len(args) > 3 else 0)::(int(args[4]) if len(args) > 4 else 1)]
for i, f in todo:
    path = f"{OUT}/s_{i:03d}.png" if STILLS else f"{OUT}/f_{f:05d}.png"
    if not STILLS and os.path.exists(path) and os.path.getsize(path) > 5000: continue
    try: setframe(f)
    except Exception as e:
        import traceback; print("FAIL shot", i, f, next(q for q in reversed(SH) if q["f0"] <= f)["l"]); traceback.print_exc()
        if STILLS: continue
        raise
    sc.render.filepath = path; bpy.ops.render.render(write_still=True); n += 1
print(f"DONE {n} frames {time.time() - t0:.1f}s", flush=True)
