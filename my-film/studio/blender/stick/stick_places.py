"""Places of the Stickman worlds, all modelled here: foreground, middle, background, one lamp that matters, something that moves.
  set="gym" in a scene is enough. A film's world.py may add places:  from stick_places import *;  @place("roof")  def roof(): ...
Axes: x right, y away from the camera, z up. People act around x -2 .. 2, y -1 .. 1; the camera looks from y < 0, best a little from one side into the corner of a room.
SEATS / SPOTS[place] = named spots (x, y, degrees) that fit the furniture.  THINGS = things people hold or push (thing name = a function below, numbers behind it make copies: "box2")."""
import math, random, os, sys
import bpy, numpy as np
from mathutils import Matrix, Vector
from toonrig import clamp, lin, mix, ss
import cinema, stick_build
from stick_build import *
SETS, LAMPS, WIND, GROUND, SPOTS, THINGS, MOVE, WHEELS, MAKERS = {}, {}, {}, {}, {}, {}, {}, {}, {}
CUR = [None]; NOFLOOR = set()   # places without a floor: no shadow under the feet
def place(name): return lambda f: MAKERS.__setitem__(name, f) or f
def build(name):
    assert name in MAKERS, f"no place called {name!r}: {', '.join(sorted(MAKERS))}"; CUR[0] = name; LAMPS[name], MOVE[name] = [], []; a = len(stick_build.MADE); stick_build.rnd.seed(sum(map(ord, name))); MAKERS[name](); SETS[name] = stick_build.MADE[a:]; return SETS[name]
def lamp(kind, loc, e, col="#ffd9a0", to=None, size=.4, spot=70, flicker=0., blend=.6):
    """a real lamp of the place; its strength follows the mood (lamps=)"""
    d = bpy.data.lights.new("lamp", kind); d.energy = e; d.color = lin(col); kind == "AREA" and setattr(d, "size", size); kind == "SPOT" and (setattr(d, "spot_size", math.radians(spot)), setattr(d, "spot_blend", blend)); kind in ("POINT", "SPOT") and setattr(d, "shadow_soft_size", size * .25); o = bpy.data.objects.new("lamp", d); bpy.context.scene.collection.objects.link(o); o.location = loc
    if to is not None: o.rotation_euler = (Vector(to) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    LAMPS[CUR[0]].append((o, e, flicker)); stick_build.MADE.append(o); return o
def lamps(name, k, T):
    for o, e, f in LAMPS.get(name, ()): o.data.energy = e * k * (1 - f * (.5 + .5 * math.sin(T * 11 + o.location.x * 5)) * (.5 + .5 * math.sin(T * 27)))
def card(o): stick_build.MADE.append(o); return o
def shaft(*a, **k): return card(cinema.shaft(*a, **k))
def glow(*a, **k): return card(cinema.disc(*a, **k))
def haze(*a, **k): return card(cinema.haze(*a, **k))
def moving(o, f): MOVE[CUR[0]].append((o, o.matrix_world.copy(), f)); return o
def live(s, tr, T, kv):
    for o, m, f in MOVE.get(s["set"], ()): o.matrix_world = f(m, T)
def swing(amp, sp=1., ax="Y", ph=0.): return lambda m, T: m @ Matrix.Rotation(amp * math.sin(T * sp + ph) + amp * .4 * math.sin(T * sp * 2.3 + ph), 4, ax)
def pivot(o, p): o.data.transform(Matrix.Translation(-Vector(p))); [c.data.transform(Matrix.Translation(-Vector(p))) for c in o.children]; o.matrix_world = Matrix.Translation(p); return o
def wheels(k, d):
    for o, r in WHEELS.get(k, ()): o.rotation_euler = (0, d / r, 0)

# ------------------------------------------------------------------ parts of rooms
def tiles(g, x, y, a, b, size=.6, kind="tile", z=0.):
    """a floor of plates, two tones, single ones lighter or darker"""
    nx, ny = round((x[1] - x[0]) / size), round((y[1] - y[0]) / size)
    for i in range(nx):
        for j in range(ny): g.box((size - .012, size - .012, .06), (x[0] + (i + .5) * size, y[0] + (j + .5) * size, z - .03), vary((a, b)[(i + j) % 2], .07), kind, .006, n=1)
def planks(g, x, y, c, w=.22, kind="wood"):
    for j in range(round((y[1] - y[0]) / w)):
        a = x[0] - rnd.uniform(0, 1.4)
        while a < x[1]: L_ = rnd.uniform(1.6, 2.8); g.box((min(L_, x[1] - a) - .01, w - .012, .05), (a + min(L_, x[1] - a) / 2, y[0] + (j + .5) * w, -.025), vary(c, .12), kind, .006, n=1); a += L_
def bricks(g, x0, x1, z0, z1, y, c, face="y", bw=.46, bh=.19, holes=(), kind="stone", few=1.):
    """a wall of bricks. face "y": looks at the camera, "x": a side wall that looks to the left. holes = (from, to, from z, to z)"""
    n = int((x1 - x0) / bw) + 2; m = int((z1 - z0) / bh); wall = shade(c, .42); k = (x1 - x0, .1, z1 - z0) if face == "y" else (.1, x1 - x0, z1 - z0); 
    if not holes: g.box(k, ((x0 + x1) / 2, y + .09, (z0 + z1) / 2) if face == "y" else (y + .09, (x0 + x1) / 2, (z0 + z1) / 2), wall, "concrete", .002, n=1)
    for j in range(m):
        for i in range(n):
            a = max(x0, x0 + (i - .5 * (j % 2)) * bw); b = min(x1, x0 + (i + 1 - .5 * (j % 2)) * bw)
            if b - a < .06 or any(h[0] < (a + b) / 2 < h[1] and h[2] < z0 + (j + .5) * bh < h[3] for h in holes): continue
            d = rnd.uniform(0, .018); L_ = b - a - .022; p = ((a + b) / 2, y - d, z0 + (j + .5) * bh); s_ = (L_, .09, bh - .022)
            if face == "x": p = (y - d, (a + b) / 2, p[2]); s_ = (.09, L_, bh - .022)
            g.box(s_, p, vary(c, .20), kind, .010, n=1)
    if holes:
        for h in holes: pass
def panel(g, w, h, at, c, face="y", kind="concrete", t=.12):
    s_ = (w, t, h) if face == "y" else (t, w, h); g.box(s_, at, c, kind, .008, n=1)
def window(g, x, y, z, w, h, frame="#3a4152", pane="#35507c", a=.45, n=2, m=2):
    """a window with a glowing sky behind it"""
    g.box((w, .04, h), (x, y + .03, z), pane, "glow", .004, n=1, a=a); f = .06; [g.box((w + 2 * f, .12, f), (x, y - .02, z + q * (h / 2 + f / 2)), frame, "wood", .012) for q in (1, -1)]; [g.box((f, .12, h), (x + q * (w / 2 + f / 2), y - .02, z), frame, "wood", .012) for q in (1, -1)]; [g.box((.03, .07, h), (x - w / 2 + w * i / n, y - .01, z), frame, "wood", .006) for i in range(1, n)]; [g.box((w, .07, .03), (x, y - .01, z - h / 2 + h * i / m), frame, "wood", .006) for i in range(1, m)]; g.box((w + .3, .22, .05), (x, y - .06, z - h / 2 - f), shade(frame, 1.2), "wood", .012)
def sign(t, at, size=.3, bg="#1d2b4a", fg="#f4ead6", w=None, h=None, face="y", a=0.):
    g = Big(); w = w or size * .62 * max(map(len, t.split("\n"))) + .2; h = h or size * 1.25 * len(t.split("\n")) + .14; rot = (PI / 2, 0, 0) if face == "y" else (PI / 2, 0, -PI / 2); s_ = (w, .05, h) if face == "y" else (.05, w, h); g.box(s_, at, bg, "metal", .02); o = g.make("sign"); off = (at[0], at[1] - .034, at[2]) if face == "y" else (at[0] - .034, at[1], at[2]); words(t, size, fg, off, rot, "paper" if not a else "glow", .004, a=a); return o
def shelf(g, x, y, z, w, items=6, c="#5a3d2a"):
    g.box((w, .24, .04), (x, y, z), c, "wood", .008); a = x - w / 2 + .07
    while a < x + w / 2 - .06: q = rnd.uniform(.035, .07); h = rnd.uniform(.17, .27); g.box((q, .17, h), (a, y, z + .02 + h / 2), rnd.choice(("#a8443c", "#3f6d8c", "#c99a4a", "#5b7c58", "#d8cbb2", "#6a4a78")), "paper", .006, rot=RY(rnd.choice((0, 0, 0, .10)))); a += q + .012 + (rnd.random() < .15) * .16

# ------------------------------------------------------------------ 1 bedroom
@place("bedroom")
def bedroom():
    """a small room at night: bed right, desk with the lamp left, window, clock. SPOTS: bed (lie), bedside (sit), desk (sit), door"""
    g = Big(); planks(g, (-8, 3.4), (-4.6, 2.4), "#6a4c39"); g.make("floor"); g = Big(); W_ = "#505b80"
    panel(g, 12, 5.2, (-2.5, 2.46, 2.6), W_); panel(g, 7.4, 5.2, (3.46, -1.2, 2.6), shade(W_, .88), "x"); g.box((12, .05, .16), (-2.5, 2.38, .08), "#2c3350", "wood", .01); g.box((.05, 7.4, .16), (3.38, -1.2, .08), "#2c3350", "wood", .01); g.box((12, .04, .07), (-2.5, 2.385, 1.15), "#39425f", "wood", .01); g.on((1.25, .55, 2.15), -4.3, 2.08, 0, "#5b3f2d", "wood", r=.03); [g.box((.58, .03, 1.95), (-4.3 + a * .30, 1.795, 1.08), "#6f4e38", "wood", .02) for a in (1, -1)]; [g.ball(.022, (-4.3 + a * .06, 1.76, 1.05), "#d9b46a", "metal") for a in (1, -1)]; g.box((.6, .4, .32), (-4.35, 2.05, 2.31), "#a37a4c", "paper", .02, rz=.1)
    for i in range(12): g.box((.02, .02, 1.02), (-3.4 + i * .6, 2.39, .62), "#3a4360", "wood", .004)
    window(g, -.15, 2.38, 2.05, 1.25, 1.35, "#cfc6b4", "#5f86c8", .8)
    # bed
    B = (2.35, 1.25); g.box((1.35, 2.25, .22), (B[0], B[1], .30), "#6b4a34", "wood", .03); [g.on((.10, .10, .22), B[0] + a * .60, B[1] + b * 1.04, 0, "#4a3224", "woodz") for a in (1, -1) for b in (1, -1)]; g.box((1.42, .10, 1.05), (B[0], 2.33, .62), "#6b4a34", "wood", .04); g.box((1.28, 2.15, .20), (B[0], B[1], .47), "#e6e0d2", "cloth", .08); g.box((1.34, 1.45, .13), (B[0], B[1] - .38, .55), "#3f6aa5", "cloth", .06); g.box((1.35, .22, .15), (B[0], B[1] + .36, .56), "#dfe7f2", "cloth", .06); g.box((.78, .42, .17), (B[0], 2.02, .63), "#f4f0e6", "cloth", .08, rot=RX(.18))
    # night table with the alarm clock
    g.on((.46, .42, .50), 1.32, 2.10, 0, "#5b3f2d", "wood", r=.02); g.box((.36, .02, .16), (1.32, 1.885, .34), "#6f4e38", "wood", .01); g.ball(.018, (1.32, 1.865, .34), "#d9b46a", "metal"); g.rod((1.32, 2.02, .60), (1.32, 2.10, .60), .085, "#d9483b", "plain"); g.rod((1.32, 2.012, .60), (1.32, 2.022, .60), .070, "#f6f1df", "glow", a_=.25); [g.ball(.032, (1.32 + q * .055, 2.06, .69), "#d9b46a", "metal") for q in (1, -1)]; g.box((.008, .01, .05), (1.32, 2.008, .62), "#201a1a", r=.002); g.box((.035, .01, .008), (1.335, 2.008, .60), "#201a1a", r=.002)
    # desk with lamp, books and paper
    D = -2.35; g.on((1.55, .72, .06), D, 1.95, .70, "#7a5640", "wood", r=.015); [g.on((.06, .06, .70), D + a * .70, 1.95 + b * .28, 0, "#4e3626", "woodz") for a in (1, -1) for b in (1, -1)]; g.on((.42, .60, .52), D + .48, 1.97, .18, "#684833", "wood", r=.015); [g.box((.36, .02, .13), (D + .48, 1.655, .32 + .16 * i), "#7d5a44", "wood", .008) for i in range(3)]
    g.rod((D - .55, 2.05, .76), (D - .55, 2.05, .79), .09, "#c94f3a", "metal"); g.rod((D - .55, 2.05, .79), (D - .42, 2.03, 1.12), .014, "#c94f3a", "metal"); g.rod((D - .42, 2.03, 1.12), (D - .22, 1.98, 1.22), .014, "#c94f3a", "metal"); g.rod((D - .22, 1.98, 1.22), (D - .13, 1.95, 1.12), .035, "#c94f3a", "metal", r2=.105); g.ball(.05, (D - .135, 1.95, 1.115), "#ffe2a6", "glow", a=6.)
    g.box((.30, .22, .012), (D + .02, 1.80, .766), "#f2ecda", "paper", .003, rz=.12); g.box((.30, .22, .012), (D + .04, 1.81, .778), "#fbf7ea", "paper", .003, rz=-.08); [g.box((.24, .17, .045), (D + .42, 2.05, .785 + .047 * i), ("#a8443c", "#3f6d8c", "#c99a4a", "#5b7c58")[i], "paper", .008, rz=(.1, -.2, .15, -.05)[i]) for i in range(4)]; g.rod((D + .22, 2.12, .76), (D + .22, 2.12, .88), .04, "#e9e2d0", "plain"); [g.rod((D + .22, 2.12, .86), (D + .22 + q * .03, 2.12 + q * .01, 1.0), .006, c) for q, c in ((-1, "#e0b13c"), (0, "#c94f3a"), (1, "#4d7ec0"))]
    shelf(g, D - .05, 2.28, 1.78, 1.25); shelf(g, D + .1, 2.28, 2.22, .95)
    # chair, rug, things on the floor, door in the side wall
    C = (D - .05, 1.12); g.on((.44, .44, .05), C[0], C[1], .44, "#8a4a3c", "wood", r=.02); [g.on((.045, .045, .44), C[0] + a * .19, C[1] + b * .19, 0, "#5a3226", "woodz") for a in (1, -1) for b in (1, -1)]; [g.on((.045, .045, .52), C[0] + a * .19, C[1] - .19, .49, "#5a3226", "woodz") for a in (1, -1)]; [g.box((.40, .03, .09), (C[0], C[1] - .19, .72 + .17 * i), "#8a4a3c", "wood", .012) for i in range(2)]
    g.make("furniture"); g = Big(); g.box((2.3, 1.5, .02), (.05, .45, .012), "#7c3b44", "cloth", .008); g.box((2.0, 1.2, .024), (.05, .45, .012), "#c9a06a", "cloth", .008); g.box((1.86, 1.06, .028), (.05, .45, .012), "#8d4650", "cloth", .008); g.box((.10, 1.0, 2.15), (3.40, -.45, 1.075), "#7d5a44", "wood", .02); [g.box((.03, .34, .70), (3.335, -.45 + a * .22, z), "#6b4b38", "wood", .02) for a in (1, -1) for z in (.55, 1.5)]; g.ball(.04, (3.30, -.05, 1.02), "#e0b34c", "metal"); g.box((.14, 1.2, .10), (3.40, -.45, 2.21), "#cfc6b4", "wood", .02); [g.box((.14, .09, 2.2), (3.40, -.45 + a * .56, 1.1), "#cfc6b4", "wood", .02) for a in (1, -1)]
    [g.box((.11, .27, .09), (.92 + a * .07, 1.35 + a * .05, .05), "#d8d8e0", "cloth", .035, rz=.2 * a) for a in (1, -1)]; g.make("rug")
    for x, t, c, z in ((-1.30, "DAY\nONE", "#243252", 2.05), (1.32, "GET\nUP", "#7c2f34", 1.95)): sign(t, (x, 2.37, z), .13, c, "#f4ead6", .50, .66)
    g = Big(); g.box((.62, .015, 1.55), (0, 0, -.78), "#8c94b8", "cloth", .006, warp=lambda x, y, z: (x * (1 - .12 * (z + .78)), y + .035 * np.sin(x * 26), z)); 
    for x in (-.98 + .02, .66 + .02):
        q = Big(); q.box((.34, .012, 1.60), (x + .15, 2.28, 2.02), "#8089ad", "cloth", .005, n=4, warp=None); o = q.make("curtain"); pivot(o, (x + .15, 2.28, 2.82)); moving(o, swing(.03, .8, "X", x))
    lamp("SPOT", (D - .13, 1.93, 1.10), 260, "#ffc27a", (D + .05, 1.55, 0), .3, 118); lamp("POINT", (D - .10, 1.60, 1.25), 26, "#ffb566", size=.5); lamp("AREA", (-.15, 2.2, 2.1), 34, "#8fb2ff", (.2, -.6, 0), 1.1); shaft((-.15, 2.25, 2.35), (.55, .3, .1), .9, 1.9, "#8fb4ff", .16); glow((D - .13, 1.9, 1.12), .55, "#ffc27a", .34); SPOTS["bedroom"] = dict(bed=(2.30, 1.28, -90, .625), bedside=(1.60, .9, 180, 0), desk=(D - .05, 1.10, 90, 0), door=(2.7, -.45, 180, 0), rug=(0, .4, 0, 0)); WIND["bedroom"] = (.05, 0)

# ------------------------------------------------------------------ 2 gym
@place("gym")
def gym():
    """an old brick gym at night: rack with weights, bench, sandbag, pull-up bar (bar at z 2.02, x -2.2, y .9), mirror, one lamp row. Barbell is a thing"""
    g = Big(); [g.box((.98, .98, .05), (-4 + i, -3 + j, -.025), vary("#2f3340", .10), "rubber", .012, n=1) for i in range(-9, 9) for j in range(-2, 6)]; g.make("floor", ink=.004); g = Big(); bricks(g, -13.5, 4.6, 0, 6.8, 2.55, "#7a4a40"); g.box((.12, 8, 5.2), (4.62, -1.3, 2.6), "#4b4058", "concrete", .01); g.make("wall", ink=.004); g = Big(); g.box((18.1, .10, .30), (-4.45, 2.46, .15), "#2a2632", "concrete", .02); g.box((.10, 8, .30), (4.54, -1.3, .15), "#2a2632", "concrete", .02)
    window(g, 1.05, 2.44, 3.2, 2.3, 1.1, "#24212c", "#6b86b8", .55, 5, 2); window(g, -2.5, 2.44, 3.2, 1.5, 1.1, "#24212c", "#6b86b8", .55, 3, 2)
    # dumbbell rack
    R_ = 2.55; [g.box((2.3, .30, .06), (R_, 2.12 - .08 * i, .42 + .40 * i), "#454b5c", "metal", .015, rot=RX(.25)) for i in range(3)]; [g.box((.07, .50, 1.45), (R_ + a * 1.12, 2.10, .72), "#5a2c30", "metal", .015) for a in (1, -1)]
    for i in range(3):
        for j in range(5): x = R_ - .90 + j * .45; z = .53 + .40 * i; r = .075 + .012 * j - .01 * i; g.rod((x - .12, 2.02 - .08 * i, z), (x + .12, 2.02 - .08 * i, z), .018, "#b9c0cc", "metal"); [g.rod((x + a * .075, 2.02 - .08 * i, z), (x + a * .155, 2.02 - .08 * i, z), r, "#20222c", "rubber") for a in (1, -1)]
    # pull-up frame
    P_ = -2.2; [g.box((.09, .09, 2.35), (P_, .9 + a * .78, 1.17), "#8c2f33", "metal", .015) for a in (1, -1)]; [g.box((.9, .09, .08), (P_, .9 + a * .78, .04), "#8c2f33", "metal", .015) for a in (1, -1)]; [g.rod((P_ - .38, .9 + a * .78, .06), (P_, .9 + a * .78, .65), .03, "#8c2f33", "metal") for a in (1, -1)]; g.rod((P_, .05, 2.02), (P_, 1.75, 2.02), .022, "#c7cedb", "metal")
    # bench
    b = (.35, 1.55); g.box((1.25, .32, .11), (b[0], b[1], .47), "#a8322f", "rubber", .04); [g.box((.07, .30, .42), (b[0] + a * .48, b[1], .21), "#3a3f4e", "metal", .015) for a in (1, -1)]
    [g.box((.85, .42, 1.95), (-5.0 - .90 * i, 2.22, .98), ("#3f5f8c", "#35507a")[i % 2], "metal", .02) for i in range(4)]; [g.box((.34, .02, .03), (-5.0 - .90 * i, 2.0, 1.55 + .09 * q), "#243252", "metal", .004) for i in range(4) for q in range(3)]; [g.rod((-3.75 + .02 * i, 2.18 - .05 * i, .30), (-3.70 + .02 * i, 2.10 - .05 * i, .30), .30 - .03 * i, ("#20222c", "#8c2f33", "#2f4d78", "#20222c")[i], "rubber") for i in range(4)]
    g.box((.36, .60, .30), (3.75, .75, .15), "#a37a4c", "wood", .02); g.box((.36, .60, .30), (3.72, .78, .46), "#8d6840", "wood", .02, rz=.12); g.box((.45, .22, .20), (1.35, 1.35, .10), "#3f4d6b", "cloth", .07, rz=.3); g.rod((1.10, 1.02, 0), (1.10, 1.02, .23), .038, "#8fd0e8", "plain"); g.rod((1.10, 1.02, .23), (1.10, 1.02, .27), .02, "#e8f4f8", "plain"); g.make("things")
    g = Big(); g.rod((0, 0, -.55), (0, 0, -1.70), .20, "#8a3a34", "rubber", nu=24); [g.rod((0, 0, -.70 - .45 * i), (0, 0, -.74 - .45 * i), .206, "#d9cdb8", "cloth", nu=24) for i in range(3)]; [g.rod((0, 0, 0), (q * .15, w * .15, -.56), .008, "#9aa2b0", "metal", nu=6) for q, w in ((1, 0), (-1, 0), (0, 1), (0, -1))]; o = g.make("sandbag"); o.matrix_world = TR((3.35, .55, 2.95)); moving(o, swing(.035, 1.4, "Y")); g = Big(); g.box((.9, .10, .08), (3.35, .55, 2.98), "#3a3f4e", "metal", .012); g.rod((3.35, .55, 2.98), (3.35, .55, 5.2), .02, "#3a3f4e", "metal"); [(g.box((1.6, .16, .10), (x, .7, 3.75), "#2a2d38", "metal", .012), g.box((1.5, .10, .03), (x, .7, 3.69), "#fff0cf", "glow", .006, a=7.), [g.rod((x + a * .6, .7, 3.8), (x + a * .6, .7, 5.2), .008, "#20222c", "metal", nu=6) for a in (1, -1)]) for x in (-1.9, 1.4)]; g.make("lamps")
    sign("NO EXCUSES", (-.55, 2.42, 2.12), .26, "#20222c", "#ffe14a", 2.3, .46); g = Big(); g.rod((-3.6, 2.44, 2.35), (-3.6, 2.40, 2.35), .24, "#e9e2d0", "plain", nu=28); g.rod((-3.6, 2.45, 2.35), (-3.6, 2.42, 2.35), .27, "#20222c", "metal", nu=28); g.box((.014, .01, .15), (-3.6, 2.39, 2.42), "#20222c", r=.003); g.box((.11, .01, .014), (-3.55, 2.39, 2.35), "#c23b34", r=.003); g.make("clock")
    [lamp("SPOT", (x, .6, 3.65), 520, "#ffdba6", (x, .5, 0), .7, 112) for x in (-1.9, 1.4)]; [shaft((x, .9, 3.7), (x, .9, .05), 1.2, 3.4, "#ffdba6", .10) for x in (-1.9, 1.4)]; lamp("AREA", (1.05, 2.3, 3.2), 40, "#86a6ff", (.6, -1, 0), 1.8); SPOTS["gym"] = dict(bar=(P_, .9, 180, 0), bench=(.35, 1.55, -90, 0), bag=(2.75, .55, 0, 0), middle=(-.3, .3, 0, 0)); WIND["gym"] = (.03, 0)

# ------------------------------------------------------------------ 3 street in the night
def house(g, x, w, h, c, y=3.2, lit=.4, door=None, rng=None):
    bricks(g, x - w / 2, x + w / 2, 0, h, y, c, bw=.52, bh=.21); n = max(1, int(w / 1.5)); g.box((w + .16, .34, .20), (x, y - .06, h + .08), shade(c, 1.25), "concrete", .02); g.box((w + .04, .16, .34), (x, y - .04, .17), "#3d3f4c", "concrete", .02)
    for f in range(int(h / 2.5)):
        for i in range(n):
            wx = x - w / 2 + w * (i + .5) / n; z = 1.75 + f * 2.45
            if door is not None and f == 0 and i == door: g.box((1.0, .14, 2.12), (wx, y - .06, 1.06), "#4a2f28", "wood", .02); [g.box((.36, .04, .74), (wx + a * .22, y - .14, zz), "#5f3d33", "wood", .02) for a in (1, -1) for zz in (.55, 1.45)]; g.ball(.04, (wx + .38, y - .17, 1.02), "#e0b34c", "metal"); g.box((1.25, .20, .12), (wx, y - .06, 2.2), "#8a7a68", "concrete", .02); g.box((1.5, .75, .08), (wx, y - .40, 2.62), "#7c3b38", "metal", .02, rot=RX(.28)); g.on((1.3, .5, .14), wx, y - .25, 0, "#6d6f7c", "concrete"); continue
            on = rnd.random() < lit; window(g, wx, y - .12, z, .78, 1.15, "#9a8c78", "#ffc978" if on else "#26304a", 1.7 if on else .35)
@place("street")
def street():
    """a wet street at night: brick houses, one street lamp (x 1.7), puddles, far houses in the haze. Rain with fx rain"""
    g = Big(); tiles(g, (-19, 19), (1.35, 3.2), "#565a6a", "#4d5161", .62, "wet", .12); g.box((38, .16, .16), (0, 1.27, .05), "#7a7d8b", "concrete", .03); g.make("pavement", ink=.005); g = Big(); g.box((40, 9, .06), (0, -3.25, -.03), "#2c303d", "wet", .004, n=1); [g.box((1.1, .10, .004), (-8 + i * 2.6, -2.0, .003), "#a9a48f", "wet", .001, n=1) for i in range(8)]; g.box((.62, .42, .01), (-1.7, .55, .004), "#1b1d26", "metal", .004); [g.box((.55, .025, .014), (-1.7, .40 + .06 * i, .006), "#3d4150", "metal", .004) for i in range(6)]; g.make("road", ink=0)
    g = Big(); house(g, -4.6, 4.4, 6.0, "#5d4149", lit=.35, door=1); house(g, .15, 4.8, 7.6, "#6d4538", lit=.3, door=0); house(g, 5.2, 4.9, 5.2, "#4c4a5c", lit=.4, door=2); house(g, -9.4, 4.8, 7.4, "#54505e", lit=.35, door=1); house(g, 10.2, 4.7, 6.6, "#5d4149", lit=.35, door=0); house(g, -14.3, 4.7, 5.8, "#6d4538", lit=.35, door=0); house(g, 15.0, 4.6, 7.2, "#4c4a5c", lit=.35, door=1); [(g.box((.50, .5, 7.4), (x, 3.55, 3.7), "#2c2f40", "concrete", .01), g.rod((x, 3.16, 0), (x, 3.16, 7), .05, "#3a4058", "metal")) for x in (-11.9, -6.9, -2.33, 2.65, 7.75, 12.65)]; g.make("houses", ink=.006)
    g = Big(); X = 1.75; g.on((.34, .34, .30), X, 1.62, .12, "#2b2e3a", "metal", r=.05); g.rod((X, 1.62, .3), (X, 1.62, 3.55), .052, "#2b2e3a", "metal", r2=.040); g.rod((X, 1.62, 3.5), (X - .25, 1.45, 3.80), .032, "#2b2e3a", "metal"); g.rod((X - .25, 1.45, 3.80), (X - .62, 1.30, 3.82), .030, "#2b2e3a", "metal"); g.rod((X - .62, 1.30, 3.84), (X - .62, 1.30, 3.66), .07, "#2b2e3a", "metal", r2=.21); g.ball(.10, (X - .62, 1.30, 3.63), "#ffe0a4", "glow", a=9.); g.rod((-3.1, 1.75, .12), (-3.1, 1.75, .72), .13, "#a03a34", "metal", r2=.11); g.ball(.125, (-3.1, 1.75, .74), "#a03a34", "metal"); [g.rod((-3.1, 1.75, .52), (-3.1 + a * .20, 1.75, .52), .05, "#a03a34", "metal") for a in (1, -1)]
    g.rod((3.35, 2.45, .12), (3.35, 2.45, .95), .27, "#4d5a5e", "metal", nu=20); g.rod((3.35, 2.45, .95), (3.35, 2.45, 1.02), .295, "#5d6b70", "metal", nu=20); g.box((.42, .34, .30), (3.95, 2.35, .27), "#8a6a48", "paper", .02, rz=.2); g.box((.40, .32, .28), (3.92, 2.40, .56), "#7c5e40", "paper", .02, rz=-.15); g.on((1.5, .42, .06), -.9, 2.55, .56, "#6b4a34", "wood", r=.015); g.box((1.5, .05, .34), (-.9, 2.76, .90), "#6b4a34", "wood", .015, rot=RX(-.15)); [g.on((.06, .40, .44), -.9 + a * .62, 2.56, .12, "#2b2e3a", "metal") for a in (1, -1)]; [g.rod((-8 + i * 1.3, -1.35 - .5, .0), (-8 + i * 1.3, -1.85, .0), .01, "#000000") for i in range(0)]; g.make("things")
    g = Big()
    for i, (x, w, h) in enumerate(((-12, 5, 9), (-6.8, 4, 11), (-2, 5, 13), (3.6, 4, 10), (8.4, 5, 12), (13, 4, 9))):
        g.on((w, 3, h), x, 11 + (i % 2) * 2, 0, "#333a55", "concrete", r=.02)
        for a in range(int(w)):
            for b in range(int(h / 1.5)):
                if rnd.random() < .4: g.box((.45, .02, .7), (x - w / 2 + .6 + a, 9.48 + (i % 2) * 2, 1.2 + b * 1.5), "#ffcf8a", "glow", .004, n=1, a=1.1)
    g.make("far", ink=0); lamp("SPOT", (X - .62, 1.28, 3.55), 900, "#ffc987", (X - .75, .6, 0), .5, 122); shaft((X - .62, 1.35, 3.62), (X - .70, 1.0, .05), .5, 3.6, "#ffd39a", .20); glow((X - .62, 1.2, 3.63), .95, "#ffd39a", .5); lamp("POINT", (-4.0, 2.5, 2.35), 60, "#ffb870", size=.6); haze(7.5, "#3a4468", .35, (-20, 20), (0, 8)); SPOTS["street"] = dict(lamp=(1.1, .4, 180, 0), door=(-1.0, 2.0, 90, 0), bench=(-.9, 2.5, -90, .10)); WIND["street"] = (.35, 0)

# ------------------------------------------------------------------ 4 running track
@place("track")
def track():
    """a stadium track at dawn, six lanes along x, stand and flood lights behind, empty stand"""
    g = Big(); g.box((90, 7.6, .04), (0, .1, -.02), "#a8483a", "track", .004, n=1); [g.box((90, .055, .006), (0, -3.4 + i * 1.22, .003), "#f2ead8", "track", .001, n=1) for i in range(7)]; [g.box((.07, 7.3, .007), (-30 + i * 5, .1, .004), "#f2ead8", "track", .001, n=1) for i in range(13)]; g.make("track", ink=0); g = Big(); g.box((90, 14, .04), (0, 10.9, -.035), "#4d6a42", "grass", .004, n=1); g.box((90, 9, .04), (0, -8.2, -.035), "#4d6a42", "grass", .004, n=1); g.make("grass", ink=0)
    g = Big(); [g.box((6.4, .62, .34), (-22.4 + 6.6 * i, 9.0 + .62 * r, .17 + .34 * r), vary("#6a6f82", .06), "concrete", .02) for i in range(8) for r in range(9)]; [g.box((.42, .34, .06), (-24.9 + i * .72, 8.94 + .62 * r, .38 + .34 * r), ("#c2513f", "#d9a04a", "#4b74a8")[(i // 9 + r) % 3], "plain", .02, n=1) for i in range(70) for r in range(1, 9) if rnd.random() < .93]; [g.box((.16, .16, 3.2), (-24 + 6.6 * i, 14.5, 4.4), "#3e4356", "metal", .02) for i in range(8)]; g.box((54, 6.6, .20), (0, 12.6, 6.1), "#8b90a4", "metal", .03, rot=RX(-.10)); g.make("stand", ink=.012)
    for x in (-19, 4, 21): g = Big(); g.rod((x, 16.5, 0), (x, 16.5, 11.5), .16, "#5a6076", "metal", r2=.09); g.box((2.6, .25, 1.5), (x, 16.4, 12.2), "#3e4356", "metal", .03); [g.box((.42, .08, .42), (x - .9 + .6 * a, 16.2, 11.85 + .7 * b), "#fff0cf", "glow", .02, a=5.) for a in range(4) for b in range(2)]; g.make("flood", ink=.012); glow((x, 16.0, 12.2), 3.6, "#ffe2b0", .34)
    for k, x in enumerate((-13, -6.5, 0, 6.5, 13)): g = Big(); [g.rod((x + a * .48, 4.62, 0), (x + a * .48, 4.62, .84), .018, "#dfe3ea", "metal") for a in (1, -1)]; [g.rod((x + a * .48, 4.62, .015), (x + a * .48, 4.20, .015), .018, "#dfe3ea", "metal") for a in (1, -1)]; g.box((1.12, .03, .10), (x, 4.60, .88), "#f4efe2", "plain", .01); [g.box((.18, .034, .102), (x - .37 + .37 * a, 4.598, .88), "#c23b34", "plain", .01) for a in range(3)]; g.make("hurdle")
    sign("LAST LAP", (-2.4, 8.55, 2.1), .55, "#1d2b4a", "#ffe14a", 4.0, .95); g = Big(); [g.box((1.9, .06, .85), (-20 + 5 * i, 4.98 + 2.9, .45), ("#29406b", "#7c2f34", "#2f5d4a")[i % 3], "plain", .02) for i in range(9)]; g.make("boards"); haze(14, "#ffb98a", .28, (-45, 45), (0, 9)); lamp("AREA", (0, 9, 11), 900, "#ffdcae", (0, 0, 0), 6); SPOTS["track"] = {f"lane{i + 1}": (0, -2.79 + 1.22 * i, 0, 0) for i in range(6)}; WIND["track"] = (.30, 0)

# ------------------------------------------------------------------ 5 mountain path
def _ridge(X, Y): return .0
@place("mountain")
def mountain():
    """a path that climbs to the right (slope .24) along a rock wall, a deep valley in front, peaks behind, a flag far up. GROUND knows the height"""
    H = lambda x, y=0.: .24 * x + .06 * math.sin(x * 1.1) + .03 * math.sin(x * 2.7 + 1); GROUND["mountain"] = H; Z = lambda X, Y: .24 * X + .06 * np.sin(X * 1.1) + .03 * np.sin(X * 2.7 + 1)
    def path(X, Y): e = np.clip((np.abs(Y - .15) - 1.15) / 1.2, 0, 1); return Z(X, Y) + e ** 1.5 * np.where(Y > 0, 1.4, -2.6) + e * .35 * noise(np.stack([X.ravel(), Y.ravel(), X.ravel() * 0], 1) * 1.6, 3).reshape(X.shape)
    g = Big(); g.land((-16, 18), (-3.4, 2.6), path, "#8f8078", "earth", (150, 40)); R_ = random.Random(4)
    for i in range(58):   # a stone lies as deep as the lowest ground under it, or it floats on the downhill side
        x = -15 + i * .56; w, d, h = R_.uniform(.12, .5), R_.uniform(.12, .4), R_.uniform(.10, .34); x += R_.uniform(-.3, .3); y = R_.choice((-.98, 1.25)) + R_.uniform(-.12, .12)
        low = min(float(path(np.array([[x + a * w * .42]]), np.array([[y + b * d * .42]]))[0, 0]) for a in (-1, 0, 1) for b in (-1, 0, 1)); g.rock((w, d, h), (x, y, low + h * .12), vary("#8d8890", .15), seed=i, nu=14)
    g.make("path", ink=.006); g = Big()
    for i in range(22): x = -16 + i * 1.65; h = R_.uniform(2.4, 5.6); g.rock((R_.uniform(2.2, 3.4), 2.2, h), (x, 3.5 + R_.uniform(-.2, .5), H(x) + h * .28), vary("#6f6a78", .14), seed=40 + i, nu=26, edgy=.9, rough=.42)
    g.make("wall", ink=.012); g = Big()
    for i in range(16): x = -15 + i * 2.1; g.rock((R_.uniform(1.2, 2.4), 1.4, R_.uniform(1.4, 2.6)), (x, -3.6 + R_.uniform(-.4, .2), H(x) - 2.2), vary("#4c4856", .12), seed=80 + i, nu=20, edgy=.9)
    g.make("edge", ink=.012); g = Big()
    for i in range(16): a = R_.uniform(8, 21); g.rock((R_.uniform(10, 17), 9, a * 1.7), (-52 + i * 7.6, 34 + (i % 3) * 13, a * .22 - 2), ("#6a5f7c", "#565072", "#75647c")[i % 3], seed=(320 if i in (3, 4) else 120) + i, nu=30, edgy=.6 if i in (3, 4) else 1.2, rough=.55)
    g.make("peaks", ink=0); g = Big()
    for i in range(13): x = -14 + i * 2.6 + R_.uniform(-.5, .5); y = 1.75 + R_.uniform(0, .3); z = H(x) + .35; [g.rod((x, y, z), (x + R_.uniform(-.22, .22), y + R_.uniform(-.1, .1), z + R_.uniform(.22, .5)), .012, "#7a8446", "leaf", r2=.002, nu=5) for _ in range(9)]
    g.make("grass"); X = 13.6; z = H(X); g = Big(); g.rod((X, .5, z - .1), (X, .5, z + 2.5), .03, "#d8d2c4", "metal"); g.make("pole"); g = Big(); g.box((1.0, .02, .56), (.52, 0, 0), "#e2483c", "cloth", .008, n=1, warp=None); n_ = 14; g = Big(); g.land((0, 1.05), (-.28, .28), lambda X, Y: X * 0, "#e2483c", "cloth", (n_, 5)); o = g.make("flag", ink=0); P0 = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get("co", P0); P0 = P0.reshape(-1, 3).copy(); B = TR((X + .02, .5, z + 2.18)) @ RX(PI / 2)
    def wave(m, T, o=o, P0=P0): Q = P0.copy(); Q[:, 2] = .13 * P0[:, 0] * np.sin(P0[:, 0] * 6 - T * 7) + .04 * np.sin(P0[:, 1] * 5 + T * 5) * P0[:, 0]; Q[:, 1] -= .10 * P0[:, 0] ** 2; o.data.vertices.foreach_set("co", Q.ravel()); o.data.update(); return B
    o.data.materials[0].use_backface_culling = False; moving(o, wave); [o_.__setitem__("name", "evening") for o_ in (haze(20, "#ff9a62", .55, (-70, 70), (-12, 12)), haze(9, "#ff9a62", .22, (-40, 40), (-6, 9)), glow((-24, 33, 7), 15, "#ffb36b", .7))]; SPOTS["mountain"] = dict(start=(-6, .1, 0, 0), top=(13, .1, 0, 0)); WIND["mountain"] = (.55, .1)

# ------------------------------------------------------------------ 6 training hall / dark stage
@place("hall")
def hall():
    """an almost empty dark hall: round light on a wet dark floor, pillars that vanish in the haze. For contests, metaphors and lanes"""
    g = Big(); [g.box((1.98, 1.98, .06), (-15 + 2 * i, -7 + 2 * j, -.03), vary("#262a3c", .08), "wet", .008, n=1) for i in range(16) for j in range(12)]; g.make("floor", ink=.004); g = Big()
    for i, x in enumerate((-9, -5.4, -1.8, 1.8, 5.4, 9)):
        for y in (4.4, 9.0): g.on((.9, .9, .35), x, y, 0, "#3a4058", "stone", r=.03); g.rod((x, y, .3), (x, y, 7.6), .30, "#343a52", "stone", nu=18); g.rod((x, y, .35), (x, y, .52), .37, "#454c68", "stone", nu=18)
    g.make("pillars", ink=.010); g = Big(); [g.box((.26, .12, 1.5), (x, 4.0, 4.4), ("#8a2f3a", "#2f4d8a", "#8a6a2f")[i % 3], "cloth", .01) for i, x in enumerate(())]; g.box((34, .3, 9), (0, 15.5, 4.5), "#1a1c2c", "concrete", .01); [g.box((.10, .12, 6.4), (-15 + i * 3, 15.2, 3.4), "#6f86c8", "glow", .01, a=.9) for i in range(11)]; g.make("back", ink=0); [(lamp("SPOT", (x, .9, 6.6), e, c, (x, .5, 0), .7, 46, blend=.35), shaft((x, 1.2, 6.8), (x, 1.2, .05), .35, 3.9, c, .15)) for x, e, c in ((0, 1700, "#dfe6ff"), (-5.4, 700, "#8fa8ff"), (5.4, 700, "#8fa8ff"))]; haze(6.6, "#2c3558", .42, (-20, 20), (0, 6)); haze(12, "#2c3558", .5, (-24, 24), (0, 8)); SPOTS["hall"] = dict(middle=(0, 0, 0, 0)); WIND["hall"] = (.05, 0)

# ------------------------------------------------------------------ 7 office
@place("office")
def office():
    """an office corner on a cold day: desks with screens, chart, coat stand, clock, green door, wooden floor. SPOTS: desk (sit), door, chart"""
    g = Big(); planks(g, (-9.0, 4.2), (-4.8, 2.4), "#86765f", .30); g.make("floor", ink=.004); g = Big(); W_ = "#5f7b7a"; panel(g, 13.4, 5.2, (-2.4, 2.46, 2.6), W_); panel(g, 7.4, 5.2, (4.26, -1.2, 2.6), shade(W_, .84), "x"); g.box((13.3, .06, 1.05), (-2.4, 2.39, .52), "#3f5a5c", "wood", .01); g.box((.06, 7.4, 1.05), (4.19, -1.2, .52), "#385052", "wood", .01); g.box((13.3, .09, .07), (-2.4, 2.37, 1.08), "#36424e", "wood", .012); g.box((.09, 7.4, .07), (4.17, -1.2, 1.08), "#36424e", "wood", .012); [g.box((.012, .02, 1.0), (-8.8 + .8 * i, 2.352, .53), "#36424e", "wood", .003) for i in range(17)]; [g.on((.62, .55, 1.35), -4.75 - .66 * i, 2.08, 0, "#7f8b96", "metal", r=.015) for i in range(3)]; [g.box((.54, .02, .38), (-4.75 - .66 * i, 1.795, .28 + .43 * q), "#8d99a4", "metal", .01) for i in range(3) for q in range(3)]; [g.box((.16, .03, .025), (-4.75 - .66 * i, 1.775, .36 + .43 * q), "#3a4049", "metal", .004) for i in range(3) for q in range(3)]
    window(g, -2.7, 2.38, 2.35, 1.7, 1.5, "#d6cfbf", "#b9d3e6", 1.1, 3, 1); [g.on((.5, .02, h), -3.3 + .3 * i, 2.395, 1.62, "#8fa4b6", "paper", r=.002) for i, h in enumerate((.5, .8, .4, .95, .6))]
    for x, c in ((-1.55, "#8a6a4c"), (1.05, "#8a6a4c")):   # desks with screens
        g.on((1.5, .72, .06), x, 1.65, .70, c, "wood", r=.015); [g.on((.06, .62, .70), x + a * .70, 1.65, 0, "#3a4049", "metal") for a in (1, -1)]; g.box((.62, .04, .40), (x, 1.86, 1.12), "#23272f", "metal", .015); g.box((.56, .01, .34), (x, 1.835, 1.12), "#9fd0ea", "glow", .004, a=1.4); [g.box((w, .012, .018), (x - .23 + w / 2, 1.828, 1.22 - .055 * i), "#2f5c7c", "glow", .002, a=.2) for i, w in enumerate((.40, .30, .36, .20))]; g.box((.05, .05, .16), (x, 1.88, .84), "#23272f", "metal", .008); g.box((.42, .15, .025), (x, 1.52, .772), "#d6dbe0", "plain", .008); [g.box((.28, .21, .02), (x + .52, 1.62, .77 + .022 * i), "#f2ecda", "paper", .003, rz=rnd.uniform(-.2, .2)) for i in range(6)]; g.rod((x - .55, 1.55, .76), (x - .55, 1.55, .85), .036, ("#c23b34", "#e0b34c")[x > 0], "plain")
        c_ = (x, .98); g.box((.46, .46, .07), (x, c_[1], .48), "#c06a34" if x < 0 else "#3f74a0", "cloth", .03); g.box((.44, .06, .50), (x, c_[1] - .25, .84), "#c06a34" if x < 0 else "#3f74a0", "cloth", .03); g.rod((x, c_[1], .08), (x, c_[1], .45), .03, "#23272f", "metal"); [g.rod((x, c_[1], .10), (x + math.cos(a) * .26, c_[1] + math.sin(a) * .26, .04), .018, "#23272f", "metal") for a in (0, 1.26, 2.5, 3.77, 5.0)]
    g.rod((2.75, 2.0, 0), (2.75, 2.0, .05), .24, "#4a3527", "wood", nu=20); g.rod((2.75, 2.0, 0), (2.75, 2.0, 1.86), .026, "#4a3527", "wood"); [g.rod((2.75, 2.0, 1.66), (2.75 + a * .20, 2.0 - .05, 1.78), .016, "#4a3527", "wood") for a in (1, -1)]; g.box((.36, .16, .86), (2.93, 1.93, 1.28), "#a4553c", "cloth", .07); g.rod((2.56, 1.90, .10), (2.56, 1.94, .92), .035, "#3d6f8f", "cloth", r2=.055); g.rod((2.56, 1.94, .92), (2.56, 1.94, 1.10), .012, "#23272f", "metal"); g.box((.10, 1.0, 2.12), (4.20, .35, 1.06), "#4f7f63", "wood", .02); [g.box((.03, .62, h), (4.14, .35, z), "#5c8f71", "wood", .015) for z, h in ((.58, .70), (1.50, .80))]; g.ball(.04, (4.10, -.02, 1.02), "#e0b34c", "metal"); [g.box((.14, .09, 2.2), (4.18, .35 + a * .55, 1.1), "#36424e", "wood", .02) for a in (1, -1)]; g.box((.14, 1.25, .12), (4.18, .35, 2.24), "#36424e", "wood", .02); g.rod((-3.75, 1.9, 0), (-3.75, 1.9, .34), .16, "#a8583c", "stone", r2=.20); [g.rod((-3.75, 1.9, .3), (-3.75 + math.cos(a) * .34, 1.9 + math.sin(a) * .2, .95 + .12 * (i % 3)), .02, "#4d7a4a", "leaf", r2=.05) for i, a in enumerate(np.linspace(0, 6, 9))]; g.make("things")
    sign("7", (4.13, .35, 2.56), .22, "#c9793a", "#fff6e2", .34, .34, face="x"); g = Big(); g.box((1.15, .04, .85), (-.25, 2.37, 2.35), "#e9e4d6", "paper", .01); [g.box((.10, .02, h), (-.65 + .19 * i, 2.345, 2.02 + h / 2), "#4b84b8", "paper", .004) for i, h in enumerate((.14, .22, .20, .34, .48))]; g.rod((1.6, 2.40, 2.75), (1.6, 2.36, 2.75), .25, "#e9e4d6", "plain", nu=28); g.rod((1.6, 2.42, 2.75), (1.6, 2.38, 2.75), .28, "#23272f", "metal", nu=28); g.box((.015, .01, .17), (1.6, 2.35, 2.83), "#23272f", r=.003); g.box((.12, .01, .015), (1.65, 2.35, 2.75), "#c23b34", r=.003); g.make("walls"); g = Big(); [(g.box((1.5, .22, .07), (x, .8, 3.7), "#c9d2d8", "metal", .012), g.box((1.4, .14, .02), (x, .8, 3.66), "#f4fbff", "glow", .004, a=5.), [g.rod((x + a * .6, .8, 3.7), (x + a * .6, .8, 5.2), .008, "#23272f", "metal", nu=6) for a in (1, -1)]) for x in (-1.8, 1.5)]; g.make("tubes"); [lamp("AREA", (x, .8, 3.6), 190, "#e6f2ff", (x, .8, 0), 1.3) for x in (-1.8, 1.5)]; shaft((-2.7, 2.3, 2.7), (-1.5, .6, .1), 1.4, 2.4, "#dcebf6", .10); SPOTS["office"] = dict(desk=(-1.55, .98, 90, 0), desk2=(1.05, .98, 90, 0), door=(3.4, .35, 180, 0), chart=(-.25, 1.6, 90, 0)); WIND["office"] = (.02, 0)

# ------------------------------------------------------------------ 8 pit of lava
@place("pit")
def pit(bridge=True):
    """a stone bridge over lava between two cliffs, chains, hot haze. For survival. The bridge runs along x at z 0, y -1 .. 1, from -20 to 20"""
    g = Big(); R_ = random.Random(9); bridge and [g.box((1.18, 2.2, .34), (-20 + 1.22 * i, 0, -.17), vary("#6b6470", .16), "stone", .035, rz=R_.uniform(-.015, .015)) for i in range(34)]; bridge and [g.box((.34, .26, R_.uniform(.32, .52)), (-20 + 2.44 * i, y, .20), vary("#7b7480", .14), "stone", .04) for i in range(17) for y in (1.02,)]; bridge and [g.box((1.4, 1.5, 4.0), (x, 0, -2.4), vary("#4a3a3c", .1), "stone", .06) for x in (-14.6, -4.9, 4.9, 14.6)]; bridge and g.make("bridge", ink=.009); g = Big()
    for i in range(24): x = -26 + i * 2.3; h = R_.uniform(5, 11); g.rock((R_.uniform(3, 4.6), 3.4, h + 4), (x, 8.5 + R_.uniform(-1, 1.6), h * .22 - 5), vary("#454357", .14), seed=i, nu=26, edgy=1., rough=.5)
    for i in range(18): x = -24 + i * 2.9; g.rock((R_.uniform(1.4, 2.8), 2., R_.uniform(1.6, 3.4)), (x, -7.5 + R_.uniform(-.6, .6), -4.2), vary("#3a3340", .12), seed=60 + i, nu=20, edgy=1.)
    g.make("rock", ink=.014); g = Big(); g.box((80, 26, .1), (0, 1, -4.6), "#ff7a2a", "lava", .01, n=1); g.make("lava", ink=0); g = Big()
    for x in (-9.7, 0, 9.7) if bridge else ():
        for k in range(26): g.box((.10, .035, .17), (x + .9, 1.9, .4 + k * .19), "#3c3438", "metal", .015, rz=(k % 2) * PI / 2)
    bridge and g.make("chains"); [lamp("AREA", (x, .6, -4.2), 1900, "#ff7a30", (x, .5, 4), 7, flicker=.12) for x in (-9, 0, 9)]; [lamp("AREA", (x, 4.6, 3.6), 320, "#ff9a50", (x, 0, .8), 2.6, flicker=.10) for x in (-6, 6)]; SPOTS["pit"] = dict(middle=(0, 0, 0, 0)); WIND["pit"] = (.1, 0)
@place("empty")
def empty(): g = Big(); g.box((60, 40, .1), (0, 6, -.05), "#2a2f42", "wet", .01, n=1); g.make("floor", ink=0); WIND["empty"] = (.05, 0)

# ------------------------------------------------------------------ things.  origin = where the hand (or the ground, for things that stand) is
def thing(name, kind=None):
    k = kind or name; a = len(stick_build.MADE); assert "t_" + k in globals(), f"no thing called {k!r}: {', '.join(q[2:] for q in globals() if q.startswith('t_'))}"; g = Big(); globals()["t_" + k](g); o = g.make(name); del stick_build.MADE[a:]; o.rotation_mode = "QUATERNION"; THINGS[name] = o; return o
def t_barbell(g): g.rod((0, -.80, 0), (0, .80, 0), .018, "#cfd6e2", "metal"); [g.rod((0, a * (.50 + .07 * i), 0), (0, a * (.555 + .07 * i), 0), (.225, .19)[i], ("#1f2230", "#a8322f")[i], "rubber", nu=26) for a in (1, -1) for i in (0, 1)]; [g.rod((0, a * .47, 0), (0, a * .50, 0), .035, "#cfd6e2", "metal") for a in (1, -1)]
def t_dumbbell(g): g.rod((0, -.14, 0), (0, .14, 0), .020, "#cfd6e2", "metal"); [g.rod((0, a * .09, 0), (0, a * .19, 0), .085, "#1f2230", "rubber", nu=8) for a in (1, -1)]
def t_box(g): g.box((.42, .42, .34), (0, 0, 0), "#b0834f", "wood", .02); [g.box((.44, .05, .36), (0, y, 0), "#8a6239", "wood", .01) for y in (-.15, .15)]
def t_crate(g): g.on((.8, .8, .8), 0, 0, 0, "#a57a48", "wood", r=.03); [g.box((.84, .84, .09), (0, 0, z), "#7d5930", "wood", .015) for z in (.06, .74)]; [g.box((.09, .84, .8), (x, 0, .4), "#7d5930", "wood", .015) for x in (-.36, .36)]
def t_sled(g): [g.box((1.3, .08, .10), (0, y, .05), "#3a3f4e", "metal", .02) for y in (-.32, .32)]; g.box((1.1, .72, .06), (0, 0, .13), "#5a2c30", "metal", .02); g.rod((0, 0, .16), (0, 0, .62), .03, "#cfd6e2", "metal"); [g.rod((0, 0, .17 + .085 * i), (0, 0, .245 + .085 * i), .30, ("#1f2230", "#2f4d78")[i % 2], "rubber", nu=26) for i in range(5)]; [g.rod((-.50, y, .15), (-.50, y, 1.12), .025, "#cfd6e2", "metal") for y in (-.24, .24)]
def t_boulder(g): g.rock((1.9, 1.9, 1.9), (0, 0, 0), "#7d7284", seed=5, nu=40, rough=.16, edgy=.6)
def t_ball(g): g.ball(.12, (0, 0, 0), "#e07a34", "rubber")
def t_phone(g): g.box((.012, .075, .145), (0, 0, .03), "#15171f", "metal", .006); g.box((.004, .064, .128), (-.008, 0, .03), "#bfe6ff", "glow", .002, a=2.6)
def t_book(g): g.box((.17, .24, .012), (.0, .0, 0), "#a8443c", "paper", .004); [g.box((.16, .11, .022), (0, a * .058, .014), "#f2ecda", "paper", .006, rot=RX(-a * .12)) for a in (1, -1)]
def t_pen(g): g.rod((0, 0, -.05), (.03, 0, .09), .006, "#e0b13c")
def t_cup(g): g.rod((0, 0, -.045), (0, 0, .05), .032, "#f2ecda", "plain", r2=.040); g.rod((0, 0, .042), (0, 0, .047), .034, "#4a2c1c", "plain")
def t_bag(g): g.box((.18, .34, .42), (0, 0, 0), "#3f5f8c", "cloth", .07); g.box((.08, .24, .18), (-.10, 0, -.08), "#35507a", "cloth", .04)
def t_hammer(g): g.rod((0, 0, -.12), (0, 0, .62), .018, "#8a6239", "wood"); g.box((.30, .13, .13), (0, 0, .64), "#8d95a5", "metal", .02)
def t_chisel(g): g.rod((-.05, 0, 0), (.16, 0, 0), .016, "#aeb6c4", "metal", r2=.010); g.rod((-.12, 0, 0), (-.05, 0, 0), .022, "#8a6239", "wood")
def t_trophy(g): g.on((.16, .16, .07), 0, 0, 0, "#3a2a24", "wood"); g.rod((0, 0, .07), (0, 0, .18), .022, "#e0b34c", "metal"); g.rod((0, 0, .17), (0, 0, .36), .05, "#e0b34c", "metal", r2=.115, nu=20); [g.rod((0, a * .10, .31), (0, a * .15, .24), .012, "#e0b34c", "metal") for a in (1, -1)]
def t_flagpole(g): g.rod((0, 0, 0), (0, 0, 2.2), .024, "#d8d2c4", "metal"); g.box((.02, .75, .45), (0, .39, 1.94), "#e2483c", "cloth", .008)
def t_rope(g): g.rod((0, 0, 0), (3.2, 0, .0), .022, "#c9ab78", "cloth")
def t_door(g): g.on((1.05, .09, 2.15), 0, 0, 0, "#8a5a36", "wood", r=.02); [g.box((.36, .12, .74), (a * .23, 0, z), "#744a2c", "wood", .02) for a in (1, -1) for z in (.58, 1.52)]; g.ball(.045, (.42, -.08, 1.04), "#e0b34c", "metal")
def t_stone(g): g.rock((.62, .52, .46), (0, 0, 0), "#8b8090", seed=11, nu=22, rough=.2)
def t_lantern(g): g.rod((0, 0, -.30), (0, 0, -.27), .075, "#2b2e3a", "metal"); g.rod((0, 0, -.12), (0, 0, -.05), .080, "#2b2e3a", "metal", r2=.02); g.ball(.052, (0, 0, -.20), "#ffcf7a", "glow", (1, 1, 1.3), a=8.); [g.rod((math.cos(a) * .06, math.sin(a) * .06, -.28), (math.cos(a) * .06, math.sin(a) * .06, -.11), .006, "#2b2e3a", "metal", nu=5) for a in (0, 1.57, 3.14, 4.71)]; g.rod((0, 0, -.05), (0, 0, .02), .008, "#2b2e3a", "metal")
