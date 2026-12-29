"""Freezer Short: same trap, four mindsets. One lane per run. Pure function of the frame.
  blender -b --factory-startup -P studio/blender/freezer/lanes.py -- <motivation|ego|anger|discipline> <out> [all|"0,50"] [scale%]"""
import math, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, ".."))
import bpy, random
import toonrig as R
from toonrig import *
args = sys.argv[sys.argv.index("--") + 1:]
LANE, OUT = args[0], args[1]; FR = args[2] if len(args) > 2 else "all"; PCT = int(args[3]) if len(args) > 3 else 100
TOTAL = 900
COL = {"motivation": "#ffd23c", "ego": "#ff9a2e", "anger": "#ff4a3a", "discipline": "#2f8cff"}[LANE]
sc = setup(OUT, TOTAL, (1080, 286), "#0b1a2c", pct=PCT)
# ---- the freezer
wall = toon("wall", "#3f7ba6", .55); seam = toon("seam", "#2b5a80", .6); floor = toon("floor", "#2d5574", .5); steel = toon("steel", "#9fb8cc", .5); dark = toon("dark", "#22384c", .6)
box("floor", (-7, -3, -.2), (9, 2.4, 0), floor); box("back", (-7, 2.2, 0), (9, 2.4, 4), wall)
for i in range(12): box("s", (-6.6 + i * 1.3, 2.17, 0), (-6.54 + i * 1.3, 2.2, 4), seam)
box("rail", (-7, 2.1, 1.1), (3.8, 2.2, 1.22), steel, .02); frost = glow("frost", "#d8f2ff", .8)
random.seed(5)
for i in range(16):
    x = -6.4 + i * .82; o = cone("ic", .07 + random.random() * .05, .25 + random.random() * .5, frost, .015); o.matrix_world = Matrix.Translation((x, 1.9 - random.random() * .3, 2.92)) @ Matrix.Rotation(math.pi, 4, "X")
# shelf with boxes, a hook rail with hams
for z in (.55, 1.35): box("sh", (-4.6, 1.35, z), (-2.5, 2.1, z + .07), steel, .025)
for x in (-4.6, -2.56): box("leg", (x, 1.35, 0), (x + .07, 1.45, 2), steel, .02)
for i, (x, z, c) in enumerate([(-4.2, .62, "#c98b4a"), (-3.4, .62, "#b8763a"), (-3.9, 1.42, "#d9a25e"), (-3.0, 1.42, "#c98b4a")]): slab("bx", (.62, .5, .5 + .08 * (i % 2)), toon("bx%d" % i, c)).location = (x, 1.75, z + .27)
for x in (-1.5, .1, 1.7):
    between(limb("hk", .02, .02, steel, .015), Vector((x, 1.75, 3.1)), Vector((x, 1.75, 2.45))); h = ball("ham", .3, toon("ham", "#d0665a"), .03, scale=(.8, .8, 1.35)); h.location = (x, 1.75, 2.1)
# door on the right, turned to the camera; hinges on the near edge
DC, DA = Vector((5.55, .75, 0)), Vector((.6, -.8, 0)).normalized(); DN = Vector((-DA.y * -1, 0, 0)); ang = math.atan2(DA.y, DA.x)
DM = Matrix.Translation(DC) @ Matrix.Rotation(ang, 4, "Z")  # local x runs along the door, local -y faces the room
for x0, x1, z0, z1 in ((-1.2, -.9, 0, 2.75), (.9, 1.2, 0, 2.75), (-1.2, 1.2, 2.45, 2.8)):
    o = slab("fr", (x1 - x0, .3, z1 - z0), steel); o.matrix_world = DM @ Matrix.Translation(((x0 + x1) / 2, .1, (z0 + z1) / 2))
sidew = slab("sw", (5, .2, 4), seam, 0); sidew.matrix_world = DM @ Matrix.Translation((3.7, .15, 2)); s2 = slab("sw2", (4, .2, 4), seam, 0); s2.matrix_world = DM @ Matrix.Translation((-3.2, .15, 2))
warm = glow("warm", "#ffcf70", 1.6); back = slab("light", (1.8, .02, 2.5), warm, 0); back.matrix_world = DM @ Matrix.Translation((0, .45, 1.23))
door = slab("door", (1.8, .2, 2.42), toon("door", "#c9d6e2", .55)); dbits = []
for loc, size, m in (((-.62, -.16, 1.2), (.12, .12, .6), dark), ((0, -.11, 1.75), (1.2, .04, .5), steel), ((0, -.11, .6), (1.2, .04, .7), steel)): dbits.append((slab("db", size, m, .02), Matrix.Translation(loc)))
hinges = [slab("hi", (.3, .22, .24), toon("hin", "#ffb43c"), .03) for _ in range(3)]
beamM, beamX = ghost("beam", "#ffd890", 0, 1); beam = slab("beam", (1.7, 4.4, 2.3), beamM, 0); beam.matrix_world = DM @ Matrix.Translation((0, -2.1, 1.16)); beam.visible_shadow = False
light("SUN", (-3, -6, 8), 2.4); rim = light("AREA", (2, 1.8, 3.4), 160, 4, "#9fdcff"); key = light("AREA", (6.3, .2, 1.6), 0, 2, "#ffc060", (0, -.6, .8))
flakes = [(ball("fl", .025 + .02 * random.random(), frost, 0, sub=1), random.random() * 12 - 5.5, random.random() * 3 - 1.4, random.random() * 3, .6 + random.random()) for _ in range(34)]
KIT = {"motivation": ("#ffd23c", "#5a4312", "messy", "#ff7a3a", "#6b3d1c"), "ego": ("#ff8a1e", "#43210e", "crown", "#ff4a3a", "#d9a441"), "anger": ("#e8392c", "#3a1210", "messy", "#22161a", "#1c1216"), "discipline": ("#2f6fe0", "#16264a", "band", "#f4f4f4", "#3a2416")}[LANE]
K = Rig("k", KIT[0], KIT[1], "#f0bf94", KIT[4], KIT[2], boot=KIT[3])
iceM, iceX = ghost("ice", "#a9e6ff", 0, .95); ice = slab("ice", (1.25, 1.05, 2.5), iceM, 0); ice.visible_shadow = False
bar = limb("bar", .045, .045, steel, .022); bits = [slab("chip", (.07, .07, .07), toon("ch", "#ffb43c"), .015) for _ in range(10)]
cam = bpy.data.cameras.new("cam"); co = bpy.data.objects.new("cam", cam); sc.collection.objects.link(co); sc.camera = co
L.add_glare(threshold=.95, size=.5, strength=.3)

# ---- acting: pose-to-pose keys with a small wind-up and overshoot
IDLE = dict(hip=(0, 0, .9), lean=.03, side=0, feet=[(-.05, .15, 0), (.08, -.15, 0)], hands=[(.08, .36, .92), (.1, -.36, .92)], yaw=-.55, nod=0, brow=0, open=0, wide=1)
def P(**k): d = dict(IDLE); d.update(k); return d
COLD = P(lean=.12, hands=[(.2, .02, 1.22), (.2, -.02, 1.22)], hip=(0, 0, .87), brow=.7)
POSES = {
 "idle": IDLE, "cold": COLD, "look": P(yaw=-1.25, nod=-.12, brow=.3), "look2": P(yaw=.5, brow=-.3), "proud": P(lean=-.1, hands=[(-.02, .5, 1.02), (-.02, -.5, 1.02)], brow=.35, yaw=-.95),
 "point": P(lean=.1, hands=[(-.05, .45, 1.0), (.85, -.2, 1.5)], brow=-.2, yaw=-.6, open=.9), "wave": P(lean=-.06, hands=[(0, .5, 1.0), (.3, -.62, 1.95)], brow=.5, open=.8, yaw=-1.0),
 "push": P(lean=.42, hip=(-.1, 0, .84), feet=[(-.55, .15, 0), (.1, -.15, 0)], hands=[(.72, .18, 1.35), (.72, -.18, 1.35)], brow=-1, open=.4, yaw=-.35), "bang": P(lean=.22, hands=[(.6, .2, 1.75), (.62, -.2, 1.45)], brow=1.1, open=1.2, wide=1.25, yaw=-.4),
 "sit": P(hip=(0, 0, .3), lean=.16, feet=[(.5, .14, 0), (.56, -.14, 0)], hands=[(.5, .1, .62), (.5, -.1, .62)], brow=.9, nod=.18, yaw=-.75), "kneel": P(hip=(-.05, 0, .45), lean=.35, feet=[(-.45, .15, 0), (.32, -.15, 0)], hands=[(.7, .1, .95), (.62, -.3, .1)], brow=1, open=.5, yaw=-.5),
 "wind": P(lean=-.22, hip=(-.08, 0, .86), feet=[(.05, .15, 0), (-.55, -.15, .32)], hands=[(.4, .4, 1.35), (-.35, -.5, 1.2)], brow=-1.2, open=.5, yaw=-.35), "kick": P(lean=-.34, hip=(.1, 0, .88), feet=[(.02, .15, 0), (.8, -.13, .85)], hands=[(-.3, .55, 1.2), (.3, -.55, 1.15)], brow=-1.3, open=1.3, yaw=-.35),
 "hop": P(lean=.2, hip=(0, 0, .92), feet=[(0, .12, 0), (.3, -.1, .5)], hands=[(.34, .1, .75), (.36, -.12, .75)], brow=1.2, open=1.2, wide=1.2, yaw=-.7),
 "pull": P(lean=-.4, hip=(-.25, 0, .8), feet=[(.2, .15, 0), (.05, -.15, 0)], hands=[(.62, .12, 1.22), (.62, -.12, 1.18)], brow=-1, open=.3, yaw=-.4), "think": P(lean=.05, hands=[(.18, .3, .98), (.3, -.08, 1.52)], brow=-.6, yaw=-.95),
 "reach": P(lean=.2, hands=[(.2, .4, 1.1), (.55, -.05, 1.35)], brow=-.3, yaw=-.4), "grab": P(lean=.25, hands=[(.45, .12, 1.3), (.6, -.08, 1.15)], brow=-.5, yaw=-.5), "carry": P(hands=[(.3, .2, 1.1), (.34, -.2, 1.0)], brow=-.6),
 "pryA": P(lean=.05, hip=(-.05, 0, .86), feet=[(-.35, .15, 0), (.2, -.15, 0)], hands=[(.42, .1, 1.45), (.55, -.08, 1.2)], brow=-1, yaw=-.4), "pryB": P(lean=-.38, hip=(-.24, 0, .8), feet=[(-.35, .15, 0), (.2, -.15, 0)], hands=[(.12, .1, 1.2), (.4, -.08, 1.05)], brow=-1.2, open=.7, yaw=-.4),
 "fall": P(hip=(-.35, 0, .24), lean=-.75, feet=[(.4, .16, .1), (.55, -.16, .3)], hands=[(-.75, .5, .15), (-.6, -.55, .15)], brow=1.1, open=1.2, wide=1.3, yaw=-.8), "win": P(lean=-.08, hands=[(.05, .74, 1.85), (.05, -.74, 1.85)], brow=.5, open=1.3, yaw=-1.0), "back": P(yaw=-1.5, lean=-.03, hands=[(.05, .4, .95), (.25, -.6, 1.55)], brow=.3, open=.3),
}
S = {  # frame, pose, x, facing (0 right, pi left), transition frames
 "motivation": [(0, "idle", -1.2, 0, 1), (22, "look2", -1.2, 0, 8), (48, "wave", -1.2, 0, 9), (90, "jack", -1.2, 0, 8), (235, "jack2", -1.2, 0, 8), (312, "cold", -1.2, 0, 14), (352, "sit", -1.2, 0, 16)],
 "ego": [(0, "idle", -1.6, 0, 1), (18, "proud", -1.6, 0, 9), (62, "proud", 3.5, 0, 74), (140, "point", 3.7, 0, 8), (215, "proud", 3.5, 0, 12), (330, "cold", 3.4, 0, 14), (395, "proud", 3.4, 0, 12), (478, "bang", 4.05, 0, 9), (590, "proud", 3.7, 0, 14)],
 "anger": [(0, "idle", -1.0, 0, 1), (14, "bang", -1.0, 0, 7), (34, "carry", 3.75, 0, 40), (78, "K", 3.75, 0, 5), (430, "hop", 3.3, 0, 7), (505, "K", 3.75, 0, 9), (690, "push", 4.0, 0, 12), (752, "kneel", 3.9, 0, 14)],
 "discipline": [(0, "idle", -1.4, 0, 1), (20, "look", -1.4, 0, 10), (52, "look2", -1.4, 0, 9), (78, "carry", 3.9, 0, 62), (144, "pull", 3.95, 0, 8), (212, "think", 3.6, 0, 11), (262, "carry", -2.2, math.pi, 66), (332, "grab", -2.35, math.pi, 9), (356, "carry", 4.3, 0, 74), (434, "pry", 4.45, 0, 8), (512, "fall", 3.6, 0, 7), (556, "think", 3.9, 0, 13), (584, "pry", 4.45, 0, 11), (790, "win", 4.1, 0, 8), (822, "carry", 5.35, 0, 40), (866, "back", 5.4, 0, 9)],
}[LANE]
POP = [560 + 72, 632 + 60, 692 + 62]  # hinges come off one at a time
FALLD = 770; FROZEN = {"motivation": 420, "ego": 640, "anger": 790, "discipline": 9999}[LANE]
KICKS = [92 + i * 34 for i in range(10)] + [530 + i * 42 for i in range(4)]
def back(t, s=1.4): t = clamp(t) - 1; return t * t * ((s + 1) * t + s) + 1
def blend(a, b, t):
    o = {}
    for k in IDLE:
        x, y = a.get(k, IDLE[k]), b.get(k, IDLE[k])
        o[k] = [[mix(p, q, t) for p, q in zip(m, n)] for m, n in zip(x, y)] if k in ("feet", "hands") else [mix(p, q, t) for p, q in zip(x, y)] if k == "hip" else mix(x, y, t)
    return o
def live(name, f):
    if name in ("jack", "jack2"):
        w = f * (.46 if name == "jack" else .26); a = (1 - math.cos(w)) / 2; h = abs(math.sin(w)) * (.22 if name == "jack" else .07)
        return P(hip=(0, 0, .88 + h), feet=[(0, mix(.12, .4, a), h * .9), (0, -mix(.12, .4, a), h * .9)], hands=[(.05, mix(.42, .6, a), mix(.85, 1.95, a)), (.05, -mix(.42, .6, a), mix(.85, 1.95, a))], brow=.4 if name == "jack" else 1, open=1.1 if name == "jack" else .6, yaw=-1.05)
    if name == "K":
        n = [k for k in KICKS if k > f - 12]; k = n[0] if n else 9999; d = f - k  # wind up, strike, recover
        if d < -9: return POSES["reach"] if d < -14 else blend(POSES["reach"], POSES["wind"], ss((d + 14) / 5))
        if d < -3: return POSES["wind"]
        if d < 1: return blend(POSES["wind"], POSES["kick"], ss((d + 3) / 3.5))
        return blend(POSES["kick"], POSES["reach"], ss((d - 3) / 8))
    if name == "pry":
        w = math.sin(f * .27); return blend(POSES["pryA"], POSES["pryB"], ss(.5 + .75 * w))
    return POSES[name]
def state(f):
    i = max(j for j, k in enumerate(S) if k[0] <= f); f0, nm, x, fa, tr = S[i]; prev = S[max(0, i - 1)]
    t = (f - f0) / max(1, tr); dist = x - prev[2]; moving = abs(dist) > .9 and t < 1
    px = mix(prev[2], x, ss(t)) if moving else mix(prev[2], x, back(t, .6))
    if moving:
        p = blend(live(prev[1], f), POSES["carry"] if nm != "proud" else POSES["proud"], ss(t * 6)); run = abs(dist) / tr > .09
        ph = abs(px) * (3.6 if run else 4.6); st = math.sin(ph); L_ = .5 if run else .36
        p["feet"] = [(L_ * st, .13, max(0, math.cos(ph)) * (.26 if run else .13)), (-L_ * st, -.13, max(0, -math.cos(ph)) * (.26 if run else .13))]
        p["hip"] = [0, 0, .88 + .035 * abs(math.cos(ph))]; p["lean"] = .3 if run else .12 if nm != "proud" else -.06; p["yaw"] = -.75
        if nm != "proud": p["hands"] = [(-.34 * st + .12, .38, 1.0), (.34 * st + .12, -.38, 1.0)]
        fac = prev[3] + (fa - prev[3]) * ss(t * 7)
    else: p = blend(live(prev[1], f), live(nm, f), clamp(back(t), 0, 1.12)); fac = prev[3] + (fa - prev[3]) * ss(t * 1.4)
    return p, px, fac, nm
def setframe(f):
    cold = ss((f - 60) / 620); fz = ss((f - FROZEN) / 70); g = min(f, FROZEN + 24)  # frozen characters stop moving
    p, x, fac, nm = state(g); br = math.sin(g * .13) * .012; p["hip"] = [p["hip"][0], p["hip"][1], p["hip"][2] + br]
    sh = (1 - fz) * cold * (.014 if nm not in ("jack", "K") else .004) * math.sin(f * 2.7); p["side"] = p.get("side", 0) + sh * 2; x += sh
    root = Matrix.Translation((x, -.35, 0)) @ Matrix.Rotation(-fac if fac else 0, 4, "Z")
    if fac: p["yaw"] = -p["yaw"] * ss(fac / math.pi * 2 - 1) if fac > math.pi / 2 else p["yaw"] * (1 - fac / math.pi * 2)
    K.set(root, p, f if fz < .5 else 40); K.tint((.42, .78, .95), max(.5 * cold * (LANE != "discipline" or f < FALLD), .82 * fz))
    low = nm in ("sit", "kneel"); ice.matrix_world = Matrix.Translation((x + (.2 if low else .08), -.35, .85 if low else 1.22)) @ Matrix.Diagonal((1.25 if low else 1, 1, .68 if low else 1, 1)); iceX.inputs[0].default_value = .42 * fz; ice.hide_render = fz < .01
    # door: dents and shakes with hits, then the three hinges go
    jolt = 0
    if LANE == "anger": jolt = sum(math.exp(-(f - k) / 3) * math.sin((f - k) * 2.2) for k in KICKS if 0 <= f - k < 16) * .05
    if LANE == "ego" and 487 < f < 590: jolt = .012 * math.sin(f * 1.9)
    op = ss((f - FALLD) / 16) if LANE == "discipline" else 0; q = op ** 1.8
    if LANE == "discipline": jolt = .015 * math.sin(f * .54) * (nm == "pry")
    D = DM @ Matrix.Translation((0, .02 + jolt, 0)) @ Matrix.Rotation(-1.5 * q, 4, "X") @ Matrix.Translation((0, 0, 1.23)); door.matrix_world = D
    for o, m in dbits: o.matrix_world = D @ Matrix.Translation((0, 0, -1.23)) @ m
    for i, o in enumerate(hinges):
        z = (2.05, 1.23, .42)[i]; v = f - POP[i] if LANE == "discipline" else -1; m = DM @ Matrix.Translation((.93, -.16, z))
        if v > 0: m = DM @ Matrix.Translation((.93 - .05 * v, -.16 - .09 * v, max(.12, z + .11 * v - .012 * v * v))) @ Matrix.Rotation(min(v, 22) * .45, 4, "Y")
        o.matrix_world = m
    n = [k for k in ([] if LANE != "discipline" else POP) if 0 <= f - k < 26]
    for i, o in enumerate(bits):
        o.hide_render = not n
        if n:
            v = f - n[0]; a = i * .63; z = (2.05, 1.23, .42)[POP.index(n[0])]; o.matrix_world = DM @ Matrix.Translation((.93 + .07 * v * math.cos(a), -.2 - .07 * v, max(.04, z + .1 * v * math.sin(a) + .05 * v - .011 * v * v))) @ Matrix.Rotation(v * .5, 4, "Y")
    beamX.inputs[0].default_value = .13 * op; key.data.energy = 1300 * op; back.hide_render = op < .02; beam.hide_render = True
    # the pry bar: on the floor by the shelf, then in his hands
    held = LANE == "discipline" and 341 < f < 800 and not 512 <= f < 566
    if LANE != "discipline" or f <= 341: a, b_ = Vector((-3.2, -.1, .05)), Vector((-2.2, .1, .05))
    elif held:
        h1 = root @ Vector(p["hands"][1]); h0 = root @ Vector(p["hands"][0]); d = (h1 - h0); d = d.normalized() if d.length > .05 else Vector((0, 0, -1))
        if nm == "pry" and x > 4.3: tip = DM @ Vector((.86, -.26, (2.05, 1.23, .42)[sum(f >= k for k in POP)] if sum(f >= k for k in POP) < 3 else .5)); d = (tip - h0).normalized(); a, b_ = h0 - d * .15, tip
        else: a, b_ = h0 - d * .3, h0 + d * .95
    else: a, b_ = Vector((4.4, -.9, .05)), Vector((5.3, -1.1, .05))
    between(bar, a, b_)
    for i, (o, fx, fy, fz_, sp) in enumerate(flakes): o.location = (fx + math.sin(f * .02 + i) * .4 - (f * .012 * sp) % 1, fy, (fz_ - f * .016 * sp) % 3)
    rim.data.energy = 160 + 90 * cold
    # camera: drifts with the character a little, small push on the big beats
    t = clamp((x + 1.5) / 7, -.1, 1); zoom = .3 * ss((f - FALLD) / 40) if LANE == "discipline" else .35 * fz * (1 - ss((f - FROZEN - 110) / 40)); s_ = jolt * .6
    c = Vector((1.05 + .35 * t, 0, 1.3 + s_)); d = Vector((-.1, -1, .2)).normalized() * 22; co.location = c + d; co.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler(); cam.lens = 36 * 22 / (11 - zoom)
os.makedirs(OUT, exist_ok=True); t0 = time.time(); n = 0
for f in (range(TOTAL) if FR == "all" else [int(v) for v in FR.split(",")]):
    path = f"{OUT}/f_{f:04d}.png"
    if FR == "all" and os.path.exists(path) and os.path.getsize(path) > 1000: continue
    setframe(f); sc.render.filepath = path; bpy.ops.render.render(write_still=True); n += 1
print(f"DONE {n} {time.time() - t0:.1f}s", flush=True)
