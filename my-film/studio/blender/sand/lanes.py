"""Quicksand Short: four mindsets, one tide. One lane per run. Pure function of the frame.
  blender -b --factory-startup -P studio/blender/sand/lanes.py -- <panic|ego|discipline|lazy> <out> [all|"0,50"] [scale%]
Real physics: a body is lighter than quicksand, so you only sink to the waist and you float if you lie back. The tide is the danger."""
import math, os, sys, time, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, ".."))
from storykit import *
args = sys.argv[sys.argv.index("--") + 1:]; LANE, OUT = args[0], args[1]; FR = args[2] if len(args) > 2 else "all"; PCT = int(args[3]) if len(args) > 3 else 100
TOTAL = 840; sc = setup(OUT, TOTAL, (1080, 286), "#ffb98a", pct=PCT); L.add_glare(threshold=.96, size=.5, strength=.25); random.seed(4)
def lerpc(a, b, t): a, b = [int(a[i:i + 2], 16) for i in (1, 3, 5)], [int(b[i:i + 2], 16) for i in (1, 3, 5)]; return "#" + "".join("%02x" % int(mix(p, q, t)) for p, q in zip(a, b))
for i in range(14): t = i / 13; box("sky", (-40, 12, -.3 + i * .16), (40, 12.1, -.14 + i * .16 + .02), glow("sky%d" % i, lerpc("#ffd98a", "#e8627e", min(1, t * 1.5)) if t < .66 else lerpc("#e8627e", "#7a4a9c", (t - .66) * 3), 1))
ball("sun", .62, glow("sun", "#fff2c0", 1.15), 0).location = (-1.9, 11.9, .3)
box("sea", (-40, 4.6, -1), (40, 11.9, -.02), glow("sea", "#3fa9cf", .95)); [box("gl", (x := random.uniform(-8, 7), y := random.uniform(5, 11.5), -.01), (x + random.uniform(.3, 1), y + .12, 0), glow("gli", "#ffe2a8", 1)) for _ in range(26)]
sand, wet = toon("sand", "#e8b468", .62), toon("wet", "#a8743c", .6)
box("ground", (-14, -5, -3), (2.7, 4.6, 0), sand); [setattr(ball("d", 1, sand, 0, scale=(2.2, 1.2, .35)), "location", (x, y, -.1)) for x, y in ((-6, 3.9), (-3.4, 4.3), (1.2, 4.2))]
# firm ground on the right: a raised bank with a palm and a sign
bank = toon("bank", "#d99a4e", .6); slab("bk", (9, 9, 3.6), bank, .035).location = (7.25, 1, -1.42); slab("bkt", (9, 9, .16), toon("grass", "#6fbf4a", .6), .03).location = (7.25, 1, .42)
for i in range(46): x, y = random.uniform(-7, 2.4), random.uniform(-1.9, 4.3); o = ball("fk", .05, tn(["#c98f4a", "#f6d79a", "#c98f4a"][i % 3], .8), 0, scale=(1.6, 1, .25), sub=2); o.location = (x, y, .005)
for x, y in ((-3.9, 1.6), (1.5, .7), (1.0, 2.6)): o = star(.16, .06, tn("#ff7a5a"), .015); o.rotation_mode = "XYZ"; o.rotation_euler = (0, PI / 2 - .25, .4 + x); o.location = (x, y, .05)
for i in range(16): x, y = random.uniform(3, 7), random.uniform(-1.8, 3.4); o = cone("gr", .05, .2, tn("#4f9f38"), .012); o.location = (x, y, .5)
trunk = [rod((5.0 + .1 * i * i * .35, 2.3, .45 + i * .32), (5.0 + .1 * (i + 1) ** 2 * .35, 2.3, .79 + i * .32), .13 - .01 * i, "#9a6a3c") for i in range(5)]
for i in range(7): a = i * .9; o = ball("leaf", .5, tn("#3f9a4a"), .02, scale=(1.7, .3, .12)); o.matrix_world = Matrix.Translation((5.85 + .6 * math.cos(a), 2.3 + .5 * math.sin(a), 1.98)) @ Matrix.Rotation(a, 4, "Z") @ Matrix.Rotation(.45, 4, "Y")
rod((-3.2, 1.0, -.3), (-3.2, 1.0, .5), .05, "#8a5a34"); S((1.25, .08, .5), (-3.2, .94, .5), "#ffd34a", .8, .025, (0, .06, 0)); text("DANGER", .27, glow("tx", "#3a1a10", 1), (-3.2, .88, .5), (PI / 2, .06, 0))
WX = -.7; patch = ball("patch", 1, wet, 0, scale=(1.75, 1.35, .02)); patch.location = (WX, -.35, .004); rings = []
for i in range(3): bm = bmesh.new(); bmesh.ops.create_circle(bm, segments=48, radius=1); o = obj("ring", bm, wet, 0); rings.append(o)
RG = [cyl(1, .014, toon("rg%d" % i, "#8a5a2c", .7), 0, 1, 40) for i in range(3)]; RG2 = [cyl(1, .02, wet, 0, 1, 40) for _ in range(3)]
[bpy.data.objects.remove(o) for o in rings]
waterM, waterX = ghost("water", "#2fb4e0", .74, 1); WATER = slab("wa", (16.6, 14, 2), waterM, 0); WATER.visible_shadow = False
topM = glow("wtop", "#7fd4ea", 1); FOAM = [slab("fo", (random.uniform(.35, 1.1), .07, .015), glow("foam", "#f2fdff", 1.0), 0) for _ in range(26)]; FP = [(random.uniform(-8, 2.4), random.uniform(-2.4, 3), random.random()) for _ in FOAM]
light("SUN", (-5, -6, 7), 2.7, col="#ffe2b8"); light("AREA", (-4, 3, 4), 260, 4, "#ff9a7a")
KIT = {"panic": ("#ffd23c", "#5a4312", "messy", "#ff7a3a", "#6b3d1c"), "ego": ("#ff8a1e", "#43210e", "crown", "#ff4a3a", "#d9a441"), "discipline": ("#2f6fe0", "#16264a", "band", "#f4f4f4", "#3a2416"), "lazy": ("#9a6be8", "#4a3a7a", "messy", "#e8e0ff", "#2c2036")}[LANE]
K = Rig("k", KIT[0], KIT[1], "#f0bf94", KIT[4], KIT[2], boot=KIT[3])
CROWN = [o for o, _, _ in K.bits if o.name.startswith(("cr", "cp"))]
crab = [ball("cb", .17, tn("#ff5a3a"), .02, scale=(1.3, 1, .7))] + [ball("cl", .085, tn("#ff7a4a"), .015) for _ in "ab"] + [ball("ce", .035, glow("ce", "#1a1014", 1), 0) for _ in "ab"]
drops = [ball("dr", .05, wet, .012, sub=2) for _ in range(12)]
cam = bpy.data.cameras.new("cam"); co = bpy.data.objects.new("cam", cam); sc.collection.objects.link(co); sc.camera = co

def Q(**k): return P(**{"yaw": -.75, **k})
PO.update({"stand": Q(), "cocky": Q(lean=-.1, hands=[(.22, .1, 1.18), (.26, -.12, 1.12)], brow=.35, smile=1, yaw=-.95), "cocky2": Q(lean=-.06, hands=[(-.02, .5, 1.05), (.3, -.62, 1.9)], brow=.5, smile=1, yaw=-1.0), "worry": Q(hands=[(.2, .3, 1.5), (.2, -.3, 1.5)], brow=1.1, wide=1.25, yaw=-.9), "up": Q(hands=[(.05, .4, 1.95), (.1, -.4, 2.0)], brow=1.2, wide=1.2, nod=-.25, yaw=-.8),
 "pullleg": Q(lean=.5, hands=[(.42, .12, .95), (.42, -.12, .95)], brow=-1, open=.3, yaw=-.5), "still": Q(hands=[(.2, .5, 1.1), (.2, -.5, 1.1)], brow=-.35, yaw=-.95), "yawn": Q(hands=[(-.05, .62, 1.85), (.22, -.12, 1.62)], open=1.3, wide=.2, brow=.4, nod=-.15, yaw=-.9), "sleep": Q(hands=[(-.12, .34, 1.72), (.12, -.05, 1.05)], wide=.1, yaw=-.35, feet=[(0, .16, 0), (.05, -.12, .06)]), "sleepy": Q(wide=.35, hands=[(.1, .3, .9), (.12, -.3, .9)], yaw=-.8, brow=.3),
 "float": Q(hands=[(.0, .75, 1.3), (.0, -.75, 1.3)], brow=-.3, yaw=-.3, feet=[(.02, .22, .02), (.02, -.22, .02)]), "win": Q(lean=-.08, hands=[(.05, .74, 1.85), (.05, -.74, 1.85)], brow=.5, open=1.2, yaw=-1.0), "situp": Q(hip=(0, 0, .3), lean=-.1, feet=[(.55, .16, .02), (.6, -.16, .02)], hands=[(-.3, .4, .12), (.22, -.12, 1.0)], wide=1.2, brow=.8, yaw=-1.05)})
# frame, pose, x, height of the feet (0 = on the sand, -.9 = waist deep), lean-back angle in degrees, transition frames
KEYS = {
 "panic": [(0, "thrash", WX, -.32, 0, 1), (95, "thrash", WX, -.72, 0, 70), (200, "thrash", WX, -.9, 0, 80), (330, "up", WX, -.93, 0, 14), (384, "thrash", WX, -.93, 0, 10), (520, "worry", WX, -.95, 0, 16)],
 "ego": [(0, "cocky", WX, -.28, 0, 1), (60, "cocky2", WX, -.36, 0, 12), (150, "cocky", WX, -.52, 0, 60), (300, "cocky2", WX, -.72, 0, 90), (400, "worry", WX, -.9, 0, 14), (478, "cocky", WX, -.92, 0, 12), (560, "up", WX, -.93, 0, 14), (660, "worry", WX, -.95, 0, 14)],
 "discipline": [(0, "pullleg", WX, -.32, 0, 1), (70, "pullleg", WX, -.62, 0, 50), (128, "still", WX, -.78, 0, 14), (250, "still", WX, -.8, 0, 10), (330, "float", WX - .15, -.3, 68, 130), (470, "swim", WX, .02, 80, 70), (545, "swim", 3.0, .02, 80, 185), (736, "stand", 3.3, .5, 0, 24), (764, "win", 3.3, .5, 0, 12)],
 "lazy": [(0, "sleepy", WX, -.3, 0, 1), (46, "yawn", WX, -.4, 0, 12), (100, "sleep", WX - .1, -.02, 84, 42), (385, "sleep", 3.4, -.02, 84, 245), (742, "situp", 3.4, .5, 0, 10)],
}[LANE]
def water(f): return -.3 + .7 * ss((f - 205) / 470) + .015 * math.sin(f * .09)
def pose(nm, f):
    if nm == "thrash": w = f * .62; p = dict(PO["up"]); p["hands"] = [(.25 + .25 * math.sin(w), .5, 1.45 + .5 * math.cos(w)), (.25 + .25 * math.sin(w + 2.6), -.5, 1.45 + .5 * math.cos(w + 2.6))]; p["lean"] = .16 * math.sin(w * .5); p["side"] = .16 * math.sin(w * .5 + 1); p["open"] = .7 + .5 * math.sin(w); p["yaw"] = -.75 + .3 * math.sin(w * .5); return p
    if nm == "swim": w = f * .16; p = dict(PO["float"]); p["hands"] = [(.05, .62 + .2 * math.sin(w), 1.25 + .45 * math.cos(w)), (.05, -.62 - .2 * math.sin(w), 1.25 + .45 * math.cos(w))]; k = .12 * math.sin(f * .5); p["feet"] = [(.05 + k, .18, .04), (.05 - k, -.18, .04)]; return p
    return PO[nm]
def state(f):
    i = max(j for j, k in enumerate(KEYS) if k[0] <= f); a = KEYS[max(0, i - 1)]; b = KEYS[i]; u = clamp((f - b[0]) / max(1, b[5])) if i else 1; e = ss(u)
    return blend(pose(a[1], f), pose(b[1], f), clamp(bk(u, 1.1), 0, 1.1) if b[5] < 40 else ss(u * 1.6)), mix(a[2], b[2], e if b[5] < 100 else mix(u, e, .5)), mix(a[3], b[3], e), mix(a[4], b[4], e), b[1]
def setframe(f):
    p, x, z, tilt, nm = state(f); wl = water(f); br = .012 * math.sin(f * .12); p["hip"] = (p["hip"][0], p["hip"][1], p["hip"][2] + br)
    lying = tilt > 60; surf = max(0, wl) if x < 2.6 else .5
    if lying: z = max(z, 0) + (max(wl, 0) + .03 * math.sin(f * .08) if x < 2.35 else mix(max(wl, 0), .5, ss((x - 2.35) / .8)))
    hz = .9; T_ = Matrix.Translation((x, -.35, z + .1 * ss(tilt / 80))) @ (Matrix.Translation((0, 0, hz * (1 - ss(tilt / 80)))) @ Matrix.Rotation(-math.radians(tilt), 4, "Y") @ Matrix.Translation((0, 0, -hz)))
    if lying: T_ = T_ @ Matrix.Rotation(.03 * math.sin(f * .08), 4, "X")
    p["hands"] = [tuple(h) for h in p["hands"]]; K.set(T_, p, f)
    under = LANE in ("panic", "ego") and f > 470; K.tint((.55, .78, .95), .28 * ss((f - 470) / 160) if under else 0)
    WATER.location = (2.72 - 8.3, 2, wl - 1); WATER.hide_render = wl < .005
    for o, (fx, fy, r) in zip(FOAM, FP): o.hide_render = wl < .01; o.location = ((fx + f * .012 * (.5 + r) + 8) % 10.4 - 8, fy, wl + .008); o.scale = (.6 + .4 * math.sin(f * .07 + r * 9), 1, 1)
    # ripples in the wet sand, faster when somebody fights it
    fast = {"panic": 2.2, "ego": .8, "discipline": 1.5 if f < 128 else .5, "lazy": .4}[LANE]
    for i, (a, b) in enumerate(zip(RG, RG2)): q = (f * .012 * fast + i / 3) % 1; r = .35 + 1.15 * q; k = -.35; a.matrix_world = Matrix.Translation((WX, k, .012 - .0035 * i * 0 + .004 * (1 - q))) @ Matrix.Diagonal((r, r * .78, 1, 1)); b.matrix_world = Matrix.Translation((WX, k, .012 + .004 * (1 - q))) @ Matrix.Diagonal((r - .07, (r - .07) * .78, 1, 1)); a.hide_render = b.hide_render = False
    n = 0
    for i, o in enumerate(drops):
        on = nm == "thrash" and wl < .2; o.hide_render = not on; [setattr(c, "hide_render", not on) for c in o.children]
        if on: q = (f * .055 + i * .083) % 1; a = i * 2.4; o.matrix_world = Matrix.Translation((x + .4 * math.cos(a) * (1 + 2 * q), -.35 + .4 * math.sin(a) * (1 + 2 * q), .1 + 2.6 * q * (1 - q)))
    # a crab climbs on Panic, the crown floats off Ego
    H = K.head.matrix_world.translation; cx = LANE == "panic" and f > 560; [hide(o, not cx) for o in crab]
    if cx:
        q = ss((f - 560) / 60); hop = abs(math.sin(f * .35)) * .05; c = Vector((mix(-3.6, H.x - .02, q), -.35, max(wl + .1, mix(wl + .1, H.z + .47, ss((q - .7) / .3))) + hop)); snap = .25 * math.sin(f * .5)
        for o, d in zip(crab, ((0, 0, 0), (-.27, -.06, .1 + .06 * snap), (.27, -.06, .1 - .06 * snap), (-.07, -.14, .13), (.07, -.14, .13))): o.matrix_world = Matrix.Translation(c + Vector(d))
    if LANE == "ego" and f > 600:
        q = f - 600; dx = -.013 * q; base = K.head.matrix_world
        for o in CROWN: o.matrix_world = Matrix.Translation((dx, -.25 * ss(q / 30), -(H.z + .36 - wl) * ss(q / 26) + .02 * math.sin(f * .1))) @ o.matrix_world
    shake = .02 * math.exp(-f / 4) * math.sin(f * 2.2); sway = .05 * math.sin(f * .02)
    t = clamp((x - WX) / 3.6); c = Vector((.6 + .7 * t + sway * .3, 0, .86 + shake + {"discipline": .72 * ss((f - 736) / 26), "lazy": .32 * ss((f - 742) / 14)}.get(LANE, 0))); d = Vector((-.04, -1, .125)).normalized() * 22; co.location = c + d; co.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler(); cam.lens = 36 * 22 / (9.3 - .5 * math.exp(-f / 9))
os.makedirs(OUT, exist_ok=True); t0 = time.time(); n = 0
for f in (range(TOTAL) if FR == "all" else [int(v) for v in FR.split(",")]):
    path = f"{OUT}/f_{f:04d}.png"
    if FR == "all" and os.path.exists(path) and os.path.getsize(path) > 1000: continue
    setframe(f); sc.render.filepath = path; bpy.ops.render.render(write_still=True); n += 1
print(f"DONE {n} {time.time() - t0:.1f}s", flush=True)
