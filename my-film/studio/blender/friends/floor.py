"""Real friend Short: one falling floor, one stuck foot, three friends. Vertical, one arena. Pure function of the frame.
  blender -b --factory-startup -P studio/blender/friends/floor.py -- <out> [all|"0,50"|"a-b"] [scale%]     also writes <out>/../heads.json (label positions)"""
import json, math, os, sys, time, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, ".."))
from storykit import *
from bpy_extras.object_utils import world_to_camera_view
args = sys.argv[sys.argv.index("--") + 1:]; OUT = args[0]; FR = args[1] if len(args) > 1 else "all"; PCT = int(args[2]) if len(args) > 2 else 100
TOTAL = 840; sc = setup(OUT, TOTAL, (1080, 1920), "#58aef0", pct=PCT); L.add_glare(threshold=.96, size=.5, strength=.25); random.seed(8)
# ---- sky far below, clouds, tiny fields
cl = glow("cl", "#ffffff", 1); cl2 = glow("cl2", "#cfe8fb", 1)
box("land", (-90, -40, -60), (90, 120, -59), glow("land", "#4f9ed8", 1))
for i in range(26):
    x, y, z = random.uniform(-26, 26), random.uniform(-14, 46), random.uniform(-30, -15); s = random.uniform(1.2, 2.6)
    for j in range(4): o = ball("c", s * (1 - .15 * abs(j - 1.5)), cl if j % 2 else cl2, 0, scale=(1.3, 1, .55), sub=2); o.location = (x + j * s * .95, y + random.random(), z)
# ---- the tower with the exit
S((9, 6, 26), (0, 6.98, -13), "#8d86b8", .6, .04); S((9.3, 6.2, .3), (0, 6.98, -.14), "#b9b2dc", .7, .035)
for i in range(7): S((.9, .05, .5), (-3.4 + (i * 2.1) % 7, 3.95, -1.2 - i * .8), "#736ca0", .6, .02)
S((9, .4, 5.4), (0, 8.4, 2.6), "#a49ccc", .65); S((1.9, .3, 2.9), (0, 8.15, 1.45), "#4a4470", .6); EX = glow("exit", "#8dffb0", 1.15); S((1.5, .1, 2.6), (0, 8.0, 1.3), EX, hull=0)
S((1.7, .12, .55), (0, 7.95, 3.35), "#1f7a48", .7, .03); text("EXIT", .42, glow("ext", "#ffffff", 1.1), (0, 7.86, 3.35)); light("AREA", (0, 7.4, 2), 90, 2, "#8dffb0", (0, 5, 0))
for x in (-3.4, 3.4): S((.5, .5, 1.1), (x, 7.6, .55), "#ffb43c", .6); setattr(ball("bush", .55, tn("#4fae4a"), .03), "location", (x, 7.6, 1.4))
# ---- tiles: when each one falls (row 0 is nearest the camera)
FALL = {(0, 3): 8, (0, 0): 22, (0, 2): 40, (0, 1): 62, (1, 3): 84, (1, 0): 108, (1, 2): 128, (2, 3): 152, (2, 2): 216, (2, 0): 238, (3, 3): 262, (3, 0): 286, (3, 2): 306, (4, 0): 326, (4, 3): 342, (2, 1): 374, (3, 1): 412, (4, 2): 428, (5, 0): 444, (4, 1): 458, (5, 3): 474, (5, 1): 494, (5, 2): 514, (1, 1): 716}
TX = lambda c: -1.65 + 1.1 * c; TY = lambda r: -2.2 + 1.1 * r
TILES = {}
for (r, c), t in FALL.items():
    m = toon("tile%d%d" % (r, c), "#fff3d6" if (r + c) % 2 else "#4fc3c8", .6); TILES[r, c] = (slab("tl", (1.02, 1.02, .24), m, .032), TOONS[-1])
HOLE = [cyl(.27, .012, glow("hole", "#20142a", 1), 0, None, 9)] + [slab("ck", (.42, .035, .01), glow("hole2", "#20142a", 1), 0) for _ in range(5)]
CHIP = [slab("cp", (.13, .1, .09), tn("#e8dcc0", .7), .014) for _ in range(9)]
light("SUN", (-5, -6, 10), 2.9, col="#fff0d6"); light("AREA", (4, -4, 5), 180, 4, "#ffd0a0")
C = {"you": (Rig("you", "#2f7bff", "#26365e", "#f3c39a", "#4a2c1a", "neat", boot="#ffffff", off=34), .98), "fun": (Rig("fun", "#ffd23c", "#3a5a8a", "#c98f64", "#1c1216", "messy", boot="#ff5a4a", off=5), .98), "best": (Rig("best", "#ff6a3c", "#2a2f4a", "#f0bf94", "#d9a441", "capx", boot="#ffffff", off=50), 1.04), "quiet": (Rig("quiet", "#4fbf7a", "#3a4a5a", "#e8b48c", "#6b3d1c", "bun", boot="#ffe27a", off=61), .93)}
PH = [slab("ph", (.04, .18, .34), tn("#22242e"), .016), slab("phs", (.015, .14, .28), glow("phs", "#bfe6ff", 1.1), 0), ball("pl", .035, glow("pl", "#ffffff", 3), 0)]
LEN = 5.1; LAD = [(slab("rl", (.09, LEN, .11), tn("#ffb43c"), .02), Matrix.Translation((sx, LEN / 2, 0))) for sx in (-.27, .27)] + [(slab("rg", (.5, .08, .07), tn("#ffd27a"), .016), Matrix.Translation((0, .3 + i * .5, 0))) for i in range(10)]
cam = bpy.data.cameras.new("cam"); co = bpy.data.objects.new("cam", cam); sc.collection.objects.link(co); sc.camera = co; cam.clip_end = 300; cam.sensor_width = 36; cam.sensor_fit = "VERTICAL"; cam.sensor_height = 36
stuck = dict(hip=(0, 0, .42), feet=[(.02, .13, -.6), (.42, -.24, 0)])
PO.update({"st_help": P(**stuck, hands=[(.1, .55, 1.35), (.1, -.55, 1.3)], brow=1.2, wide=1.25, yaw=.2, nod=-.2), "st_reach": P(**stuck, hands=[(-.55, .3, 1.15), (-.5, -.1, 1.05)], lean=-.25, brow=1.1, yaw=2.2, nod=-.2), "st_pull": P(**stuck, hands=[(.42, .2, .5), (.42, -.12, .5)], lean=.5, brow=-1, open=.3, yaw=0), "st_low": P(**stuck, hands=[(.36, .2, .55), (.36, -.2, .5)], lean=.3, nod=.4, brow=1.2, yaw=0),
 "st_up": P(**stuck, hands=[(-.35, .35, 1.2), (.2, -.35, .8)], lean=-.18, brow=1, yaw=2.3, wide=1.3, nod=-.3), "film": P(hands=[(.42, .06, 1.38), (.08, -.4, .95)], smile=1, brow=.4, lean=-.06), "laugh": P(hands=[(.34, .2, .95), (.55, -.35, 1.15)], lean=.28, open=1.1, brow=.5, wide=.5), "bye": P(hands=[(.1, .5, 1.95), (.1, -.36, .95)], smile=1, brow=.4),
 "grab": P(hands=[(.5, .14, .95), (.5, -.14, .95)], lean=.42, brow=-.2, smile=1, hip=(-.1, 0, .84)), "heave": P(hands=[(.42, .14, 1.05), (.42, -.14, 1.05)], lean=-.22, brow=-1.1, open=.4, hip=(-.2, 0, .78), feet=[(.15, .2, 0), (-.2, -.2, 0)]), "look": P(hands=[(.45, .14, .95), (.4, -.14, .9)], lean=.15, brow=1.2, wide=1.25, yaw=2.4), "guilty": P(hands=[(.2, .3, 1.2), (.2, -.3, 1.2)], lean=-.1, brow=1.1, nod=.15), "shy": P(hands=[(.16, .1, .95), (.16, -.1, .92)], brow=.5, nod=.08, lz=-.4),
 "ladder": P(hands=[(.3, .1, 1.1), (.2, -.4, 1.35)], brow=-.6, lean=.1), "drop": P(hands=[(.6, .2, .55), (.6, -.2, .55)], lean=.7, hip=(-.2, 0, .68), brow=-.7), "crawl": P(hip=(-.35, 0, .42), lean=1.1, feet=[(-.75, .16, .05), (-.55, -.16, .05)], hands=[(.45, .2, .05), (.3, -.2, .05)], nod=-.8, brow=-.5), "crawl2": P(hip=(-.35, 0, .42), lean=1.1, feet=[(-.55, .16, .05), (-.75, -.16, .05)], hands=[(.3, .2, .05), (.45, -.2, .05)], nod=-.8, brow=-.5), "give": P(hip=(-.25, 0, .42), lean=.75, feet=[(-.65, .16, .05), (-.6, -.16, .05)], hands=[(.62, .1, .75), (.3, -.25, .1)], nod=-.45, brow=-.2, smile=1), "free": P(hands=[(-.5, .2, 1.4), (-.3, -.3, 1.2)], lean=-.2, brow=.8, open=.8, wide=1.2, feet=[(.1, .16, .3), (.25, -.16, .2)], hip=(0, 0, .98)), "five": P(hands=[(.1, .4, .95), (.7, .02, 1.28)], smile=1, brow=.5)})
F = lambda *k: [(a / 30, *b) for a, *b in k]
UY, UX = -1.1, -.55
ACT = {
 "you": F((0, "st_help", UX, UY, -62, .1), (62, "st_pull", UX, UY, -62, .3), (118, "st_help", UX, UY, -62, .25), (150, "st_reach", UX, UY, -40, .3), (318, "st_help", UX, UY, -40, .15), (352, "st_reach", UX, UY, -40, .3), (436, "st_low", UX, UY, -75, .5), (560, "st_up", UX, UY, -50, .3), (672, "st_reach", UX, UY, -30, .3), (694, "free", UX, UY + .25, 60, .22), (712, "idle", UX, .35, 90, .3), (724, "idle", -.3, 4.9, 90, 1.5), (780, "five", -.66, 5.3, -30, .3)),
 "fun": F((0, "laugh", .62, .02, 215, .1), (50, "film", .62, .02, 222, .3), (128, "guilty", .62, .1, 215, .15), (142, "bye", .62, .25, 230, .2), (166, "idle", .1, 7.6, 90, 1.35), (770, "guilty", 1.62, 7.0, 240, .1)),
 "best": F((0, "shock", -1.6, 1.1, -60, .1), (60, "talk", -1.6, 1.1, -50, .3), (176, "grab", UX - .02, -.12, -90, .75), (232, "heave", UX - .02, -.05, -90, .2), (250, "grab", UX - .02, -.05, -90, .16), (266, "heave", UX - .02, -.02, -90, .2), (296, "look", UX - .02, -.05, -90, .15), (320, "guilty", UX - .02, .12, -90, .15), (352, "idle", -.05, 7.6, 90, 1.7), (770, "sad", -1.6, 7.0, 300, .1)),
 "quiet": F((0, "shy", 1.5, 4.9, 250, .1), (392, "shy", 1.45, 4.95, 235, .3), (408, "sad", 1.5, 4.9, 90, .3), (418, "idle", .1, 7.6, 100, 1.2), (536, "ladder", .1, 7.6, -90, .05), (540, "ladder", UX, 4.75, -90, 1.3), (584, "drop", UX, 4.6, -90, .3), (618, "crawlx", UX, 2.6, -90, .55), (636, "crawlx", UX, .45, -90, .9), (664, "give", UX, .3, -90, .2), (694, "heave", UX, .35, -90, .16), (714, "idle", -.2, 6.0, 90, 1.5), (780, "five", .62, 5.35, 212, .3)),
}
SHOW = {"fun": (0, 206), "best": (0, 404), "quiet": (0, 456)}; BACK = {"fun": 774, "best": 774, "quiet": 536}
_live = live
def live2(nm, t): return blend(PO["crawl"], PO["crawl2"], .5 - .5 * math.cos(t * 15)) if nm == "crawlx" else _live(nm, t)
import storykit; storykit.live = live2
# camera: frame, position, target, lens, cut
CAM = [(0, (1.0, -6.7, 5.4), (-.05, .7, .1), 27, 1), (48, (.8, -6.0, 4.4), (0, .2, .4), 28, 0), (70, (1.0, -4.9, 2.9), (.02, -.4, .75), 30, 1), (135, (.95, -4.7, 2.8), (.05, -.3, .8), 31, 0), (150, (1.6, -5.6, 4.2), (-.1, 1.4, .3), 27, 0), (205, (1.4, -5.4, 3.8), (-.3, .9, .5), 28, 0), (212, (.5, -4.4, 2.3), (-.5, -.5, .85), 31, 1), (312, (.2, -3.9, 2.1), (-.52, -.5, .9), 33, 0), (350, (-1.9, -5.0, 3.4), (-.3, 1.4, .5), 28, 1), (404, (-1.8, -5.2, 3.6), (-.1, 2.0, .5), 28, 0), (406, (-1.35, -4.0, 2.2), (.35, 3.2, .8), 33, 1), (450, (-1.3, -4.2, 2.4), (.2, 2.8, .7), 32, 0), (452, (-.2, -5.0, 6.8), (-.4, .5, -.4), 27, 1), (534, (-.3, -5.6, 8.6), (-.45, .3, -.4), 27, 0), (536, (-1.5, -4.0, 2.3), (-.2, 3.2, .8), 31, 1), (612, (-1.6, -4.3, 2.4), (-.3, 2.6, .6), 31, 0), (622, (2.5, -3.6, 2.7), (-.5, .4, .4), 28, 1), (662, (2.0, -3.7, 2.2), (-.5, -.4, .6), 31, 0), (712, (1.9, -3.6, 2.2), (-.5, -.3, .65), 32, 0), (724, (2.2, -4.2, 4.2), (-.3, 1.6, .2), 27, 1), (768, (1.8, -2.6, 4.3), (-.2, 3.6, .3), 27, 0), (774, (.4, .9, 2.0), (0, 5.4, 1.05), 28, 1), (839, (.25, 1.3, 1.9), (0, 5.4, 1.1), 30, 0)]
VO = json.load(open(os.path.join(HERE, "../../../src/films/friends/voice.json"))); SAY = [("b301", 4, "you"), ("b302", 60, "fun"), ("b303", 146, "fun"), ("b304", 206, "best"), ("b305", 324, "best"), ("b306", 392, "you"), ("b307", 634, "you"), ("b308", 682, "quiet")]
def bnd(t): return bk(t, 1.2)
def setframe(f):
    t = f / 30; W = {}
    for n, (rig, k) in C.items():
        on = f < SHOW[n][1] or f >= BACK[n] if n in SHOW else True; rig.show(on)
        p, x, y, fa = actor(ACT[n], t); z = 0
        for i, f0, who in SAY:
            j = f - f0; e = VO[i]["env"]
            if who == n and 0 <= j < len(e) and e[j] > .12: p["open"] = .35 + .85 * e[j]; p["nod"] += .05 * e[j]
        if n == "you" and f < 694: s = .02 * math.sin(f * 1.3) if any(q[1] in ("st_pull", "st_help") for q in [max((k_ for k_ in ACT["you"] if k_[0] <= t), key=lambda q: q[0])]) else 0; x += s; z = 0
        if n == "you" and 232 < f < 296: z = .05 * max(0, math.sin((f - 232) * .19)); 
        if n == "you" and 694 <= f < 712: z = .26 * math.sin((f - 694) / 18 * PI)
        if n == "you" and f >= 712 and f < 724: z = 0
        if n == "you" and f < 716 and f > 694: z = max(z, .1)
        root = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(fa), 4, "Z") @ Matrix.Scale(k, 4); rig.set(root, p, f); W[n] = root
    # tiles
    for (r, c), (o, (m, e, col, dark)) in TILES.items():
        d = f - FALL[r, c]; warn = (1 if d > -6 or math.sin(f * 1.1) > -.35 else .3) if d > -24 else 0; q = [mix(a, b, .96 * warn) for a, b in zip(col, (1, .075, .05))]; e[1].color = (*q, 1); e[0].color = (q[0] * dark * .8, q[1] * dark * .75, q[2] * dark, 1)
        jx = .025 * math.sin(f * 2.7 + c) if -24 < d < 0 else 0; dz = -.012 * d * d if d > 0 else 0; dip = -.03 * ss((d + 24) / 24) if d > -24 else 0; tl = .045 * d if d > 0 else 0
        if (r, c) == (1, 1) and 440 < f < 716: tl = .05 * math.sin(f * .16) * ss((f - 440) / 60)
        o.matrix_world = Matrix.Translation((TX(c) + jx, TY(r), -.13 + dz + dip)) @ Matrix.Rotation(tl * (1 if c > 1 else -1), 4, "Y") @ Matrix.Rotation(tl * .6, 4, "X"); hide(o, d > 70)
    M = TILES[1, 1][0].matrix_world @ Matrix.Translation((.0, 0, .127)); HOLE[0].matrix_world = M @ Matrix.Translation((0, -.02, .002))
    for i, o in enumerate(HOLE[1:]): a = .4 + i * 1.3; o.matrix_world = M @ Matrix.Rotation(a, 4, "Z") @ Matrix.Translation((.33, 0, .003))
    for i, o in enumerate(CHIP):
        d = f if f < 40 else f - 694; on = 0 <= d < 30; hide(o, not on); a = i * .7
        if on: o.matrix_world = Matrix.Translation((UX + .05 * d * math.cos(a), UY + .05 * d * math.sin(a), .1 + .13 * d * (.6 + .4 * math.sin(i * 2)) - .0075 * d * d)) @ Matrix.Rotation(d * .3 + i, 4, "X")
    on = 52 < f < 166; [hide(o, not on) for o in PH]
    if on: h = C["fun"][0].hw[0]; m = Matrix.Translation(h + Vector((0, 0, .14))) @ Matrix.Rotation(math.radians(222), 4, "Z"); PH[0].matrix_world = m; PH[1].matrix_world = m @ Matrix.Translation((-.026, 0, 0)); PH[2].matrix_world = m @ Matrix.Translation((.03, .05, .12))
    # ladder: carried upright, dropped across the gap, falls after everyone is over
    lon = 536 <= f < 810; [hide(o, not lon) for o, _ in LAD]
    if lon:
        qp = W["quiet"].translation; far = Matrix.Translation((UX, 4.25, .1)) @ Matrix.Rotation(PI, 4, "Z")  # runs toward the camera
        if f < 584: A = Matrix.Translation((qp.x + .42, qp.y + .1, .5 + .04 * math.sin(f * .6))) @ Matrix.Rotation(PI, 4, "Z") @ Matrix.Rotation(math.radians(62), 4, "X") @ Matrix.Translation((0, -.6, 0))
        else:
            e = clamp((f - 584) / 24); e = e * e; bo = .09 * abs(math.sin((f - 608) * .5)) * math.exp(-(f - 608) / 5) if f > 608 else 0
            B = Matrix.Rotation(math.radians(mix(62, 0, e)) + bo, 4, "X"); A = far @ B
        if f > 776: d = f - 776; A = Matrix.Translation((0, 0, -.012 * d * d)) @ A @ Matrix.Rotation(-.03 * d, 4, "X")
        for o, m in LAD: o.matrix_world = A @ m
    # camera
    i = max(j for j, c in enumerate(CAM) if c[0] <= f); a = CAM[i]; b = CAM[i + 1] if i + 1 < len(CAM) and not CAM[i + 1][4] else None
    if b: u = (f - a[0]) / (b[0] - a[0]); u = .4 * u + .6 * ss(u)
    pos, tg, ln = (Vector(a[1]), Vector(a[2]), a[3]) if not b else (Vector(a[1]).lerp(Vector(b[1]), u), Vector(a[2]).lerp(Vector(b[2]), u), mix(a[3], b[3], u))
    if not b and i + 1 < len(CAM): pos = pos + (tg - pos) * .0006 * (f - a[0])
    sh = sum(.05 * math.exp(-(f - k) / 5) for k in (*FALL.values(), 608) if 0 <= f - k < 25) + (.05 * math.exp(-(f - 694) / 6) if 0 <= f - 694 < 30 else 0) + .1 * math.exp(-f / 5)
    j = Vector((math.sin(f * 2.3), 0, math.sin(f * 2.9 + 1))) * min(sh, .11); co.location = pos + j; co.rotation_mode = "QUATERNION"; co.rotation_quaternion = (tg + j * .5 - pos - j).to_track_quat("-Z", "Y"); cs = [c[0] for c in CAM if c[4] and c[0] <= f][-1]; cam.lens = ln * (1 + .05 * math.exp(-(f - cs) / 5)) * .8
    bpy.context.view_layer.update(); out = {}
    for n, (rig, k) in C.items():
        h = rig.head.matrix_world.translation + Vector((0, 0, .62 * k)); v = world_to_camera_view(sc, co, h); on = f < SHOW[n][1] or f >= BACK[n] if n in SHOW else True; out[n] = [round(v.x, 4), round(1 - v.y, 4), round((h - co.location).length, 2)] if on and v.z > 0 else None
    return out
os.makedirs(OUT, exist_ok=True); t0 = time.time(); n = 0
if FR == "heads":
    json.dump([setframe(f) for f in range(TOTAL)], open(os.path.join(HERE, "../../../src/films/friends/heads.json"), "w")); print("DONE heads"); sys.exit(0)
rg = range(TOTAL) if FR == "all" else range(*[int(v) for v in FR.split("-")]) if "-" in FR else [int(v) for v in FR.split(",")]
for f in rg:
    path = f"{OUT}/f_{f:04d}.png"
    if "," not in FR and os.path.exists(path) and os.path.getsize(path) > 1000: continue
    setframe(f); sc.render.filepath = path; bpy.ops.render.render(write_still=True); n += 1
print(f"DONE {n} {time.time() - t0:.1f}s", flush=True)
