"""THE ONE WHO STAYED: the shared prototype scene (Wemmbu + Eggchan by a campfire, 18 s, 5 shots).

blender -b --factory-startup -P studio/blender/scene_stayed.py -- --style A|B|D [--frames 540] [--res 1280x720] [--out D:/studio/renders/stayed_A] [--only 1-540]
Styles: A = cinematic 3D block world, B = anime cel-shaded blocks, D = stylized rounded 3D movie.
Fan-made, original models. Same beats, dialogue and timing in every style.
"""
import json
import math
import os
import random
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
arg = lambda k, d: argv[argv.index(k) + 1] if k in argv else d
STYLE = arg("--style", "A")
FRAMES = int(arg("--frames", "540"))
RES = tuple(int(v) for v in arg("--res", "1280x720").split("x"))
OUT = arg("--out", f"D:/studio/renders/stayed_{STYLE}")
VOICE = json.load(open(arg("--voice", "D:/studio/voice/scene/scene.json"))) if os.path.exists(arg("--voice", "D:/studio/voice/scene/scene.json")) else {}

lib.reset()
sc = lib.setup_render(OUT, FRAMES, RES, samples={"A": 24, "B": 12, "D": 32}[STYLE])

# ------------------------------------------------------------- palettes / materials
def C(h):
    h = h.lstrip("#")
    return tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4))


P = {
    "w_skin": C("#f1c9a5"), "w_skin2": C("#e2b08c"), "w_top": C("#6a3fc8"), "w_top2": C("#5532a8"), "w_pants": C("#2a2340"), "w_pants2": C("#221c34"),
    "w_shoe": C("#1c1828"), "w_hair": C("#3a2416"), "w_hair2": C("#2c1a10"), "scarf": C("#f2b630"), "scarf2": C("#d89a1c"),
    "e_skin": C("#f6ecd2"), "e_skin2": C("#e8dab8"), "e_top": C("#f6ecd2"), "e_pants": C("#d8c8a0"), "e_shoe": C("#8a6a40"),
    "ink": C("#120c18"), "white": C("#fbf8f2"), "mouth": C("#4a1820"),
    "grass": C("#4f8a3a"), "grass2": C("#3f7330"), "dirt": C("#7a5232"), "dirt2": C("#664328"), "stone": C("#6f7078"), "stone2": C("#5d5e66"),
    "log": C("#6b4a2a"), "log2": C("#563a20"), "leaves": C("#2f6a2c"), "leaves2": C("#25561f"),
    "flame": C("#ffb02e"), "flame2": C("#ff7a1a"), "bread": C("#d79a4a"),
}

if STYLE == "A":
    px = lambda n, a, b, **k: lib.mat_pixel(n, P[a], P[b], **k)
    M = {
        "grass": px("grass", "grass", "grass2", space="Object"), "dirt": px("dirt", "dirt", "dirt2"), "stone": px("stone", "stone", "stone2"),
        "log": px("log", "log", "log2"), "leaves": px("leaves", "leaves", "leaves2"),
        "flame": lib.mat_pixel("flame", P["flame"], P["flame2"], emit=True, strength=12),
        "spark": lib.mat_flat("spark", (1, 0.6, 0.2), emit=(1, 0.55, 0.15), strength=8),
    }
    charm = {
        "wemmbu": {"hair": px("w_hair", "w_hair", "w_hair2", texels=8), "skin": px("w_skin", "w_skin", "w_skin2", texels=8), "top": px("w_top", "w_top", "w_top2", texels=8), "pants": px("w_pants", "w_pants", "w_pants2", texels=8), "shoe": lib.mat_flat("w_shoe", P["w_shoe"]), "scarf": px("scarf", "scarf", "scarf2", texels=8)},
        "eggchan": {"skin": px("e_skin", "e_skin", "e_skin2", texels=8), "top": px("e_top", "e_skin", "e_skin2", texels=8), "pants": lib.mat_flat("e_pants", P["e_pants"]), "shoe": lib.mat_flat("e_shoe", P["e_shoe"])},
    }
    outline = None
elif STYLE == "B":
    tn = lambda n, c, **k: lib.mat_toon(n, P[c], **k)
    rim = (1.0, 0.62, 0.32)
    M = {
        "grass": tn("grass", "grass", shade=0.35), "dirt": tn("dirt", "dirt", shade=0.4), "stone": tn("stone", "stone", shade=0.4),
        "log": tn("log", "log"), "leaves": tn("leaves", "leaves", shade=0.3),
        "flame": lib.mat_flat("flame", P["flame"], emit=P["flame"], strength=16),
        "spark": lib.mat_flat("spark", (1, 0.8, 0.4), emit=(1, 0.75, 0.35), strength=10),
    }
    charm = {
        "wemmbu": {"hair": tn("w_hair", "w_hair", rim=rim), "skin": tn("w_skin", "w_skin", rim=rim), "top": tn("w_top", "w_top", rim=rim), "pants": tn("w_pants", "w_pants"), "shoe": tn("w_shoe", "w_shoe"), "scarf": tn("scarf", "scarf", rim=(1, 0.9, 0.6))},
        "eggchan": {"skin": tn("e_skin", "e_skin", rim=rim, shade=0.6), "top": tn("e_top", "e_skin", rim=rim, shade=0.6), "pants": tn("e_pants", "e_pants"), "shoe": tn("e_shoe", "e_shoe")},
    }
    outline = lib.mat_outline()
else:  # D
    fl = lambda n, c, **k: lib.mat_flat(n, P[c], **k)
    M = {
        "grass": fl("grass", "grass", rough=0.9), "dirt": fl("dirt", "dirt"), "stone": fl("stone", "stone"), "log": fl("log", "log", rough=0.8), "leaves": fl("leaves", "leaves", rough=0.8, sss=0.2),
        "flame": lib.mat_flat("flame", P["flame"], emit=P["flame"], strength=14),
        "spark": lib.mat_flat("spark", (1, 0.6, 0.2), emit=(1, 0.55, 0.15), strength=6),
    }
    charm = {
        "wemmbu": {"skin": fl("w_skin", "w_skin", rough=0.45, sss=0.25), "top": fl("w_top", "w_top", rough=0.85), "pants": fl("w_pants", "w_pants", rough=0.8), "shoe": fl("w_shoe", "w_shoe", rough=0.5), "scarf": fl("scarf", "scarf", rough=0.95)},
        "eggchan": {"skin": fl("e_skin", "e_skin", rough=0.3, sss=0.3), "top": fl("e_top", "e_skin", rough=0.3, sss=0.3), "pants": fl("e_pants", "e_pants"), "shoe": fl("e_shoe", "e_shoe", rough=0.6)},
    }
    outline = None
if STYLE == "B":  # cel style: eyes and mouth are flat unlit colours, exact view transform
    common = {k: lib.mat_flat(k, P[k], emit=P[k], strength=1.0) for k in ("ink", "white", "mouth")}
    for k in common.values():
        k.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0, 0, 0, 1)
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.look = "None"
else:
    common = {"ink": lib.mat_flat("ink", P["ink"], rough=0.3), "white": lib.mat_flat("white", P["white"], rough=0.15), "mouth": lib.mat_flat("mouth", P["mouth"])}
M["bread"] = lib.mat_flat("bread", P["bread"], rough=0.7) if STYLE != "B" else lib.mat_toon("bread", P["bread"])


def mf(who):
    return lambda k: charm[who].get(k) or common[k]


# ------------------------------------------------------------- world
if STYLE == "D":
    lib.night_world(top=(0.003, 0.006, 0.025), horizon=(0.05, 0.04, 0.12), fog=0.006, fog_color=(0.45, 0.45, 0.7))
else:
    lib.night_world(fog=0.014 if STYLE == "A" else 0.006, fog_color=(0.4, 0.42, 0.65))

if STYLE in "AB":
    terrain, H = lib.voxel_terrain(M, n=60 if STYLE == "A" else 48, seed=5)
    if outline:
        lib.add_outline(terrain, outline, 0.03)
    r = random.Random(4)
    for (tx, ty) in [(-7, 6), (6, 8), (-11, 2), (9, 3), (-4, 12), (3, 14), (12, 11), (-13, 9), (8, -6), (-9, -5)]:
        h = H.get((tx, ty), 0)
        t = lib.block_tree(tx, ty, h, M, h=r.randint(4, 6), seed=tx * 7 + ty)
        if outline:
            lib.add_outline(t, outline, 0.03)
    seat = lib.box("seatLog", (2.6, 0.5, 0.45), (0, 0.05, 0.225), M["log"])
    if outline:
        lib.add_outline(seat, outline, 0.02)
else:
    # smooth stylized ground: displaced subdivided plane + rounded rocks + blob trees
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=120, y_subdivisions=120, size=70, location=(0, 10, 0))
    g = bpy.context.object
    for v in g.data.vertices:
        x, y = v.co.x, v.co.y + 10
        d = math.hypot(x, y)
        v.co.z = 0 if d < 4.5 else (math.sin(x * 0.25) * math.cos(y * 0.2) * 0.8 + max(0, d - 4.5) * 0.12 + max(0, y - 6) * 0.25)
    bpy.ops.object.shade_smooth()
    g.data.materials.append(M["grass"])
    r = random.Random(4)
    for (tx, ty) in [(-7, 6), (6, 8), (-11, 2), (9, 3), (-4, 12), (3, 14), (12, 11), (-13, 9), (8, -6), (-9, -5)]:
        d = math.hypot(tx, ty)
        z = max(0, d - 4.5) * 0.12 + max(0, ty - 6) * 0.25
        trunk = lib.blob("trunk", 0.25, (tx, ty, z + 1.2), (1, 1, 5), M["log"])
        for k in range(3):
            lib.blob("canopy", 1.1 - k * 0.25, (tx + r.uniform(-0.4, 0.4), ty + r.uniform(-0.4, 0.4), z + 2.6 + k * 0.9), (1.2, 1.2, 0.9), M["leaves"])
    for k in range(14):
        a = r.uniform(0, 6.28)
        d = r.uniform(2.6, 4.2)
        lib.blob("stone", r.uniform(0.15, 0.32), (math.cos(a) * d, math.sin(a) * d * 0.8, 0.05), (1.3, 1, 0.7), M["stone"])
    seat = lib.blob("seatLog", 0.26, (0, 0.05, 0.24), (5.2, 1, 1), M["log"])

camp, firelight = lib.campfire((0, -1.55, 0), FRAMES, style="round" if STYLE == "D" else "block", mats=M, energy={"A": 1100, "B": 900, "D": 520}[STYLE])

# lights: cool moon key from behind-left, warm fire key from the front, rim
moon = lib.sun("Moon", (52, 0, 150), {"A": 1.4, "B": 1.8, "D": 1.1}[STYLE], (0.6, 0.7, 1.0), angle=0.03)
lib.area("FaceFill", (0, -4.5, 2.2), (70, 0, 0), {"A": 90, "B": 60, "D": 60}[STYLE], (1.0, 0.75, 0.55), size=3)
sc.view_settings.exposure = {"A": 0.6, "B": 0.3, "D": 0.15}[STYLE]
if STYLE == "D":  # r2: cool moon back-rim keeps the round forms sculpted
    lib.area("MoonRim", (0.5, 4.0, 3.0), (-60, 0, 180), 120, (0.55, 0.65, 1.0), size=4)
if STYLE == "D":
    lib.area("SoftFill", (-4, -5, 3), (60, 0, -35), 40, (0.5, 0.55, 1.0), size=4)
    lib.area("RimBack", (0, 4, 3.5), (-60, 0, 180), 120, (0.65, 0.6, 1.0), size=3)
elif STYLE == "B":
    lib.area("RimBack", (0, 4, 3), (-65, 0, 180), 300, (0.55, 0.65, 1.0), size=2)
else:
    lib.area("RimBack", (0, 4, 3), (-60, 0, 180), 90, (0.55, 0.6, 1.0), size=3)
lib.add_glare(1.2 if STYLE != "B" else 0.9, 0.5, 0.3 if STYLE != "B" else 0.45)

# ------------------------------------------------------------- characters
SEAT_Z = 0.47


def round_character(name, loc, mats, egg=False, scarf=False):
    """Stylized rounded 3D character (style D). Same Rig interface as block_character."""
    R = lib.Rig(name)
    skin, top, pants, shoe, ink, white, mouthm = (mats(k) for k in ("skin", "top", "pants", "shoe", "ink", "white", "mouth"))
    root = lib.empty(name, loc)
    lh = 0.55 if egg else 0.68
    hips = lib.empty(name + "_hips", (0, 0, lh), root)
    torso = lib.empty(name + "_torso", (0, 0, 0), hips)
    parts = []
    if egg:
        body = lib.blob(name + "_body", 0.45, (0, 0, 0.55), (1, 0.92, 1.38), skin, torso)  # the whole egg
        neck = lib.empty(name + "_neck", (0, 0, 0.55), torso)
        head = lib.empty(name + "_head", (0, 0, 0.3), neck)
        hr, fz = 0.42, 0.3
    else:
        body = lib.blob(name + "_body", 0.3, (0, 0, 0.32), (1, 0.75, 1.2), top, torso)
        lib.blob(name + "_hood", 0.24, (0, 0.14, 0.62), (1.25, 0.7, 0.55), top, torso)
        neck = lib.empty(name + "_neck", (0, 0, 0.66), torso)
        head = lib.blob(name + "_head", 0.36, (0, 0, 0.36), (1, 0.95, 1.0), skin, neck)
        hair = lib.blob(name + "_hair", 0.37, (0, 0.05, 0.5), (1.04, 1.0, 0.72), mats("pants"), neck)
        tuft = lib.blob(name + "_tuft", 0.12, (0.08, -0.12, 0.8), (1.6, 0.8, 0.8), mats("pants"), neck)
        tuft.rotation_euler = (0.4, 0.3, 0.5)
        parts += [hair, tuft]
        hr, fz = 0.36, 0.36
    parts += [body, head]
    sw = 0.43 if egg else 0.3
    shL = lib.empty(name + "_shL", (-sw, 0, 0.5 if egg else 0.55), torso)
    shR = lib.empty(name + "_shR", (sw, 0, 0.5 if egg else 0.55), torso)
    al = 0.42 if egg else 0.52
    for s, side in ((shL, "L"), (shR, "R")):
        a = lib.blob(f"{name}_arm{side}", 0.075, (0, 0, -al / 2), (1, 1, al / 0.15), top if not egg else skin, s)
        h = lib.blob(f"{name}_hand{side}", 0.09, (0, 0, -al), (1, 1, 1), skin, s)
        parts += [a, h]
        R.p["hand" + side] = h
    hipL = lib.empty(name + "_hipL", (-0.12, 0, 0), hips)
    hipR = lib.empty(name + "_hipR", (0.12, 0, 0), hips)
    for s, side in ((hipL, "L"), (hipR, "R")):
        lg = lib.blob(f"{name}_leg{side}", 0.085, (0, 0, -lh / 2), (1, 1, lh / 0.17), pants, s)
        ft = lib.blob(f"{name}_foot{side}", 0.11, (0, -0.06, -lh + 0.04), (1, 1.5, 0.6), shoe, s)
        parts += [lg, ft]
    F = R.face
    fy = -hr * 0.92
    if egg:
        # one big eye on the top-front of the egg (original design)
        eye = lib.blob(name + "_eye", 0.15, (0, -0.2, 0.5), (1, 0.75, 1), white, neck)
        pup = lib.blob(name + "_pupil", 0.075, (0, -0.3, 0.5), (1, 0.5, 1), ink, neck)
        shine = lib.blob(name + "_shine", 0.022, (0.03, -0.34, 0.535), (1, 1, 1), white, neck)
        shine.parent = pup
        lid = lib.blob(name + "_lid", 0.155, (0, -0.19, 0.51), (1.02, 0.77, 1.02), skin, neck)
        lid.scale[2] = 0.001
        F.update(pupilL=pup, pupilR=pup, pupilLx=0, pupilRx=0, pupilZ=0.5, lookAmp=0.05, lidL=lid, lidR=lid)
        ez = 0.5
        bz, bx = 0.68, 0.08
        mz = 0.2
    else:
        ez = fz + 0.04
        for side, sx in (("L", -0.13), ("R", 0.13)):
            w = lib.blob(f"{name}_eye{side}", 0.075, (sx, fy + 0.03, ez), (1, 0.6, 1.15), white, neck)
            pu = lib.blob(f"{name}_pupil{side}", 0.04, (sx, fy - 0.005, ez - 0.005), (1, 0.5, 1.15), ink, neck)
            sh = lib.blob(f"{name}_shine{side}", 0.012, (sx + 0.015, fy - 0.03, ez + 0.025), (1, 1, 1), white, neck)
            sh.parent = pu
            lid = lib.blob(f"{name}_lid{side}", 0.08, (sx, fy + 0.03, ez + 0.005), (1.02, 0.65, 1.2), skin, neck)
            lid.scale[2] = 0.001
            F.update(**{f"pupil{side}": pu, f"pupil{side}x": sx, f"lid{side}": lid})
        F.update(pupilZ=ez - 0.005, lookAmp=0.025)
        bz, bx = ez + 0.12, 0.13
        mz = fz - 0.12
    for side, sx in (("L", -bx), ("R", bx)):
        br = lib.blob(f"{name}_brow{side}", 0.022, (sx, fy - 0.01 if not egg else -0.31, bz), (2.6, 0.8, 0.8), ink, neck)
        F["brow" + side] = br
    F["browZ"] = bz
    my = fy + 0.012 if not egg else -0.395  # slightly inset: reads as an opening, not a lump
    F["mouth"] = lib.blob(name + "_mouth", 0.045, (0, my, mz), (1.5, 0.5, 0.45), mouthm, neck)
    F["cornerL"] = lib.blob(name + "_cornerL", 0.014, (-0.065, my, mz), (1, 1, 1), ink, neck)
    F["cornerR"] = lib.blob(name + "_cornerR", 0.014, (0.065, my, mz), (1, 1, 1), ink, neck)
    for o in (F["cornerL"], F["cornerR"]):  # r2: corner dots read as "mushy" (Gemini) -> hidden in render
        o.hide_render = True
    F["mouthZ"] = mz
    if scarf:
        sm = mats("scarf")
        bpy.ops.mesh.primitive_torus_add(major_radius=0.2, minor_radius=0.07, location=(0, 0, 0.62))
        ring = bpy.context.object
        ring.name = name + "_scarf"
        ring.scale = (1, 0.85, 1)
        ring.parent = torso
        ring.data.materials.append(sm)
        bpy.ops.object.shade_smooth()
        tail = lib.empty(name + "_scarfTail", (0.12, 0.16, 0.6), torso)
        t1 = lib.blob(name + "_scarfT1", 0.06, (0, 0.03, -0.17), (1.2, 0.5, 3.0), sm, tail)
        R.p["scarfTail"] = tail
        parts += [ring, t1]
    R.p.update(root=root, hips=hips, torso=torso, neck=neck, head=head, shL=shL, shR=shR, hipL=hipL, hipR=hipR)
    R.parts = parts
    R.lh = lh
    return R


if STYLE == "D":
    W = round_character("Wemmbu", (-0.75, 0, 0), mf("wemmbu"), scarf=True)
    E = round_character("Eggchan", (4.6, 0.3, 0), mf("eggchan"), egg=True)
    W_LH, E_LH = W.lh, E.lh
    SEAT = 0.5
else:
    W = lib.block_character("Wemmbu", (-0.75, 0, 0), {}, mf("wemmbu"), proportions="anime" if STYLE == "B" else "classic", outline=outline, scarf=True, eye_scale=1.25 if STYLE == "B" else 1.0, hair="hair")
    E = lib.block_character("Eggchan", (4.6, 0.3, 0), {}, mf("eggchan"), proportions="anime" if STYLE == "B" else "classic", outline=outline, top_eye=True, eye_scale=1.25 if STYLE == "B" else 1.0)
    W_LH = E_LH = 0.78 if STYLE == "B" else 0.72
    SEAT = SEAT_Z

# bread: one in Eggchan's hand, one in Wemmbu's; visibility swap at the hand-off
def bread(name, parent, z):
    b = lib.box(name, (0.2, 0.12, 0.1), (0, -0.05, z), M["bread"], parent, bevel=0.0 if STYLE == "A" else 0.03)
    if outline:
        lib.add_outline(b, outline, 0.012)
    return b


hand_z = -0.72 if STYLE == "A" else (-0.6 if STYLE == "B" else -0.52)
bE = bread("breadE", E.p["shR"], hand_z)
bW = bread("breadW", W.p["shR"], hand_z)
HANDOFF = 412
for o, vis in ((bE, [(1, False), (300, False), (301, True), (HANDOFF, True), (HANDOFF + 1, False)]), (bW, [(1, False), (HANDOFF, False), (HANDOFF + 1, True)])):
    for f, v in vis:
        o.hide_render = not v
        o.hide_viewport = not v
        o.keyframe_insert("hide_render", frame=f)
        o.keyframe_insert("hide_viewport", frame=f)

# ------------------------------------------------------------- performance
def sit(R, f, lh, seat):
    R.pose(f, z=seat, legL=-84, legR=-84)


# Wemmbu: alone, hunched, staring at the fire
sit(W, 1, W_LH, SEAT)
W.pose(1, turn=14, lean=16, head=14, armL=-52, armR=-52, brow=0.7, smile=-0.6, look=0.0, lookY=-0.6, mouth=0.15)
W.pose(60, head=17, lean=18)
W.pose(120, head=14)
W.pose(140, headTurn=0)
W.pose(158, headTurn=24, look=0.9, lookY=-0.1, head=6)  # hears steps, glances
W.pose(182, headTurn=6, look=0.2, lookY=-0.5, head=14)
# line 1 window
W.pose(188, head=12, headTurn=8, look=0.5, lookY=-0.2, brow=0.9)
W.pose(214, head=6, headTurn=18, look=0.8, lookY=0.0)
W.pose(270, head=8, headTurn=22, brow=1.0)
W.pose(300, headTurn=26, look=0.9, smile=-0.4)
W.pose(388, headTurn=28, brow=0.6, smile=-0.1)
# takes the bread, relief
W.pose(398, armR=-52, armRz=0)
W.pose(410, armR=-78, armRz=10, lean=10, head=4)
W.pose(424, armR=-60, armRz=4, smile=0.4, brow=0.3)
W.pose(452, smile=0.9, brow=0.15, head=2, headTurn=30)
W.pose(500, headTurn=10, look=0.1, lookY=-0.4, head=8, smile=0.7)
W.pose(540, headTurn=8, lean=12)
W.blinks(FRAMES, seed=1)
W.breathe(FRAMES, amp=0.015, period=110)

# Eggchan: walks in from the right, sits, offers bread
E.pose(1, turn=-90, x=4.6, y=0.3)
E.pose(95, x=4.6)
E.pose(150, x=0.95, y=0.05, turn=-90)
cyc = 16
for f in range(95, 151, cyc // 2):
    ph = 1 if ((f - 95) // (cyc // 2)) % 2 == 0 else -1
    E.pose(f, legL=26 * ph, legR=-26 * ph, armL=-20 * ph, armR=20 * ph, z=E_LH + 0.0)
    E.pose(f + cyc // 4, z=E_LH + 0.04)
E.pose(151, legL=0, legR=0, armL=0, armR=0, z=E_LH)
E.pose(160, turn=-24)
E.pose(176, z=SEAT, legL=-84, legR=-84, turn=-22, lean=4)
E.pose(150, smile=0.3, brow=0.0, look=-0.4, lookY=0.0, mouth=0.15)
E.pose(190, head=6, headTurn=-20, look=-0.7, smile=0.1, brow=0.3)  # listens
E.pose(270, headTurn=-26, smile=0.0, brow=0.5)
E.pose(292, smile=0.55, brow=-0.1)
E.pose(300, armR=-20)
E.pose(326, armR=-74, armRz=-12, headTilt=-8)
E.pose(360, armR=-78, armRz=-14)
E.pose(HANDOFF, armR=-70, armRz=-12)
E.pose(HANDOFF + 14, armR=-12, armRz=0, headTilt=0)
E.pose(452, smile=0.8, look=-0.6)
E.pose(500, headTurn=-8, look=0.0, lookY=-0.3, lean=8)
E.pose(540, lean=10)
E.blinks(FRAMES, seed=2)
E.breathe(FRAMES, amp=0.012, period=96, phase=1.0)

# scarf sway (secondary motion)
tail = W.p.get("scarfTail")
if tail:
    for f in range(1, FRAMES + 1, 8):
        tail.rotation_euler[0] = math.radians(10 + 6 * math.sin(f * 0.11))
        tail.rotation_euler[1] = math.radians(4 * math.sin(f * 0.07 + 1))
        tail.keyframe_insert("rotation_euler", frame=f)

# lip sync from the real dialogue takes
for who, R in (("w1", W), ("e1", E), ("w2", W)):
    v = VOICE.get(who)
    if v and os.path.exists(v["wav"]):
        R.lipsync(v["wav"], v["frame"], gain=2.0 if STYLE != "A" else 1.8)

# ------------------------------------------------------------- cameras (5 shots)
focusW = W.p["head"]
focusE = E.p["head"]
if STYLE == "A":
    c1, t1 = lib.camera("C1_wide", (6.8, -9.4, 3.4), (0, 0, 0.9), lens=28, fstop=5.6)
    lib.move(c1, 1, 92, (6.8, -9.4, 3.4), (5.4, -7.6, 2.9))
    c2, _ = lib.camera("C2_arrive", (3.8, -4.4, 1.6), (1.2, 0, 1.0), lens=40, fstop=4)
    c3, _ = lib.camera("C3_wemmbu", (0.7, -2.9, 1.55), (-0.75, 0, 1.4), lens=45, fstop=2.2, focus=focusW)
    c4, _ = lib.camera("C4_eggchan", (-0.6, -2.9, 2.15), (0.9, 0, 1.45), lens=45, fstop=2.2, focus=focusE)
    c5, _ = lib.camera("C5_two", (0, -4.6, 1.4), (0, 0, 1.0), lens=45, fstop=2.8)
    lib.move(c5, 393, 540, (0, -4.6, 1.4), (0, -6.4, 2.1))
elif STYLE == "B":
    # anime grammar: low wide, dutch close-ups, tight eyes, push-ins
    c1, t1 = lib.camera("C1_wide", (5.5, -8.5, 0.8), (0, 0, 1.6), lens=24, fstop=None)
    lib.move(c1, 1, 92, (5.5, -8.5, 0.8), (4.6, -7.0, 0.9))
    c2, _ = lib.camera("C2_arrive", (5.0, -2.5, 1.2), (1.0, 0.2, 1.3), lens=35, fstop=None)
    c3, _ = lib.camera("C3_wemmbu", (0.5, -2.4, 1.15), (-0.75, 0, 1.55), lens=40, fstop=1.8, focus=focusW)
    c4, _ = lib.camera("C4_eggchan", (-0.5, -2.4, 2.1), (0.9, 0, 1.55), lens=40, fstop=1.8, focus=focusE)
    c5, _ = lib.camera("C5_two", (0, -3.6, 0.7), (0, 0, 1.3), lens=32, fstop=None)
    lib.move(c5, 393, 540, (0, -3.6, 0.7), (0, -3.0, 0.75))
    for c, roll in ((c3, 8), (c4, -8)):
        c.constraints[0].up_axis = "UP_Y"
        c.delta_rotation_euler[2] = math.radians(roll)
else:
    c1, t1 = lib.camera("C1_wide", (7.5, -10, 2.4), (0, 0, 1.0), lens=32, fstop=2.8)
    lib.move(c1, 1, 92, (7.5, -10, 2.4), (6.0, -8.0, 2.1))
    c2, _ = lib.camera("C2_arrive", (3.0, -4.6, 1.3), (0.5, 0, 0.95), lens=35, fstop=2.8)  # r2: keep Wemmbu on the left third
    c3, _ = lib.camera("C3_wemmbu", (0.6, -2.7, 1.3), (-0.75, 0, 1.3), lens=50, fstop=1.6, focus=focusW)
    c4, _ = lib.camera("C4_eggchan", (-0.6, -2.7, 1.4), (0.95, 0, 1.25), lens=50, fstop=1.6, focus=focusE)
    c5, _ = lib.camera("C5_two", (0, -4.2, 1.2), (0, 0, 0.95), lens=50, fstop=2.0)
    lib.move(c5, 393, 540, (0, -4.2, 1.2), (0, -5.8, 1.7))
for f, c in ((1, c1), (93, c2), (186, c3), (291, c4), (393, c5)):
    lib.cut(f, c)

os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=f"{OUT}/stayed_{STYLE}.blend")
only = arg("--only", None)
if only:
    a, b = (int(v) for v in only.split("-"))
    sc.frame_start, sc.frame_end = a, b
if "--stills" in argv:
    for f in [int(v) for v in arg("--stills", "1").split(",")]:
        sc.frame_set(f)
        sc.render.filepath = f"{OUT}/still_{f:04d}.png"
        bpy.ops.render.render(write_still=True)
elif "--norender" not in argv:
    bpy.ops.render.render(animation=True)
print("DONE", STYLE)
