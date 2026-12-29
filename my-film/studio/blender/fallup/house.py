"""One house, one set of measurements.  Rooms are open to the camera (front at y = -1), people stand on y = 0.
z: laundry room and kitchen 0 .. 2.6, bedroom and bathroom F2 = 2.75 .. C2 = 5.15, roof ridge 7.1.   x: -3.6 .. 3.6.
The rope runs straight up at x = RX: laundry room -> hole in the bedroom floor -> hole in the ceiling -> hole in the roof.  Nothing may stand in that line.
Parts (SETS): in, ceil / crack / hole (the ceiling and roof before, during, after night 44), rope hole parts fl0 / fl1 (floor before and after the hole), front (outside wall), yard, street from the strength film is not used."""
import os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../strength"))
from world import *
F2, C2, RX, X0, X1, YB = 2.75, 5.15, 1.10, -3.6, 3.6, 2.0
rnd = random.Random(71); U = rnd.uniform
def box3(x0, x1, y0, y1, z0, z1, c, hull=.02, **k): return S((x1 - x0, y1 - y0, z1 - z0), ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), c, hull=hull, **k)
def planks(x0, x1, z, cols, y0=-1.0, y1=YB, w=.26):
    """floor boards that run to the back; the front edge shows the cut through the floor"""
    box3(x0, x1, y0, y1, z - .13, z - .02, "#5a3a34", .02); x = x0; i = 0
    while x < x1 - .02: b = min(x + w, x1); box3(x + .006, b - .006, y0 + .004, y1, z - .022, z, cols[i % len(cols)] if rnd.random() < .7 else rnd.choice(cols), 0); x = b; i += 1
def wall(x0, x1, z0, z1, c, stripe=None, panel=None):
    box3(x0, x1, YB, YB + .12, z0, z1, c, 0)
    if stripe: n = int((x1 - x0) / .30); [box3(x0 + (i + .32) * (x1 - x0) / n, x0 + (i + .62) * (x1 - x0) / n, YB - .006, YB, z0, z1, stripe, 0) for i in range(n)]
    if panel: box3(x0, x1, YB - .03, YB, z0, z0 + .72, panel, .008); box3(x0, x1, YB - .06, YB, z0 + .70, z0 + .77, shade(panel, 1.12), .010); n = int((x1 - x0) / .26); [box3(x0 + i * (x1 - x0) / n - .006, x0 + i * (x1 - x0) / n + .006, YB - .036, YB, z0 + .1, z0 + .70, shade(panel, .72), 0) for i in range(1, n)]
    box3(x0, x1, YB - .05, YB, z0, z0 + .11, "#fff0d6", .010)
NIGHT = glow("nightwin", "#26305e", 1); PANE = NIGHT
def inwin(x, z, w=.95, h=1.05, cur="#c95a5a"):
    box3(x - w / 2 - .07, x + w / 2 + .07, YB - .05, YB, z - h / 2 - .07, z + h / 2 + .07, "#fff0d6", .014); box3(x - w / 2, x + w / 2, YB - .07, YB - .04, z - h / 2, z + h / 2, NIGHT, 0); box3(x - .018, x + .018, YB - .09, YB - .05, z - h / 2, z + h / 2, "#fff0d6", 0); box3(x - w / 2, x + w / 2, YB - .09, YB - .05, z - .018, z + .018, "#fff0d6", 0); box3(x - w / 2 - .14, x + w / 2 + .14, YB - .17, YB, z - h / 2 - .12, z - h / 2 - .06, "#fff0d6", .012)
    if cur: rod((x - w * .75, YB - .13, z + h * .60), (x + w * .75, YB - .13, z + h * .60), .018, "#6b4530", .008); [at(cyl(.055, h * 1.22, cur if (i + g) % 2 else shade(cur, .84), .010, r2=.040, seg=12), x + g * (w * .56 + i * .075 - .05), YB - .13, z) for g in (-1, 1) for i in range(3)]
def frame(x, z, w, h, c, k="#8a5a34"): box3(x - w / 2, x + w / 2, YB - .05, YB, z - h / 2, z + h / 2, k, .012); box3(x - w / 2 + .04, x + w / 2 - .04, YB - .06, YB - .04, z - h / 2 + .04, z + h / 2 - .04, c, 0)
CLOCKS = []
def clock(x, y, z, r=.21):
    rx(at(cyl(r, .06, "#d8433a", .016, seg=32), x, y, z)); rx(at(cyl(r * .84, .02, "#fffaf0", 0, seg=32), x, y - .035, z))
    for i in range(12): a = i * PI / 6; k = 1.6 if i % 3 == 0 else 1; S((.012 * k, .008, .030 * k), (x + math.sin(a) * r * .70, y - .048, z + math.cos(a) * r * .70), "#3a2e3c", hull=0, rot=(0, a, 0))
    h = [S((.030, .010, r * .46), (0, 0, 0), "#2a2030", hull=0), S((.020, .010, r * .66), (0, 0, 0), "#2a2030", hull=0), S((.010, .010, r * .72), (0, 0, 0), "#d8433a", hull=0)]; at(ball("ck", .020, tn("#2a2030"), 0, sub=2), x, y - .07, z); CLOCKS.append(((x, y, z), r, h))
def set_clocks(hour):
    """hour = 8.98333 is one minute to nine"""
    for (x, y, z), r, H in CLOCKS:
        for o, a, l, d in zip(H, (hour / 12, hour % 1, hour * 60 % 1), (.46, .66, .72), (.052, .058, .064)): a *= 2 * PI; o.matrix_world = Matrix.Translation((x + math.sin(a) * r * l / 2, y - d, z + math.cos(a) * r * l / 2)) @ Matrix.Rotation(a, 4, "Y")
def crackline(P, y, w=.026, c="#1d1626"):
    for a, b in zip(P, P[1:]): d = (Vector(b) - Vector(a)); S((d.length + .02, .012, w * U(.7, 1.2)), ((a[0] + b[0]) / 2, y, (a[1] + b[1]) / 2), c, hull=0, rot=(0, -math.atan2(d.y, d.x), 0))
OAK = ("#b9814f", "#a9713f", "#c48d5a", "#b27a48"); TILE = ("#e9eef2", "#cfdce4", "#e2e9ee", "#dbe5ec")
with Set("in"):
    # ---- ground floor
    planks(X0, .12, 0, ("#c9a06a", "#bb9059", "#d2ab77", "#c1975f"), w=.34); planks(.12, X1, 0, ("#8f93a6", "#9da1b2", "#868a9e", "#979bad"), w=.45)
    wall(X0, .12, 0, 2.6, "#f0c987", "#f4d59c", "#8fae8a"); wall(.24, X1, 0, 2.6, "#7f9bb0", None, None); box3(.12, .24, .50, YB, 0, 2.6, "#d8c3a0", .02); box3(.12, .24, -.3, .50, 2.12, 2.6, "#d8c3a0", .02); box3(.09, .27, .44, .54, 0, 2.18, "#a8683a", .014); box3(.09, .27, -.32, .54, 2.08, 2.18, "#a8683a", .014); box3(X0 - .12, X0, -1, YB + .12, -.13, C2 + .1, "#efcf8e", .03); box3(X1, X1 + .12, -1, YB + .12, -.13, C2 + .1, "#efcf8e", .03)
    for z in (.32, .64, .96): [box3(.24 + i * .42 + (.21 if z == .64 else 0), min(X1, .24 + (i + 1) * .42 + (.21 if z == .64 else 0)) - .02, YB - .02, YB, z - .32, z - .02, rnd.choice(("#a9c2d0", "#9bb6c6", "#b6ccd8")), 0) for i in range(8)]
    # kitchen: table, chairs, cupboards, stove, lamp
    box3(-2.75, -1.25, .35, 1.05, .70, .78, "#c98650", .018); [rod((x, y, 0), (x, y, .70), .038, "#a8683a", .012) for x in (-2.62, -1.38) for y in (.45, .95)]
    for x in (-3.05, -.95): box3(x - .2, x + .2, .5, .9, .40, .46, "#5b8a8f", .014); [rod((x + a, b, 0), (x + a, b, .42), .024, "#48737a", .01) for a in (-.16, .16) for b in (.54, .86)]; g = -1 if x < -2 else 1; box3(x + g * .16, x + g * .2, .5, .9, .46, 1.05, "#5b8a8f", .014)
    box3(-3.55, -.1, 1.45, YB, 0, .86, "#8fae8a", .016); box3(-3.58, -.07, 1.40, YB, .86, .93, "#f3e2c0", .014); [box3(-3.50 + i * .58, -3.0 + i * .58, 1.43, 1.46, .10, .78, "#a5c29f", .010) for i in range(6)]; [at(ball("kb", .022, tn("#c98650"), .006, sub=2), -3.08 + i * .58, 1.41, .62) for i in range(6)]
    box3(-3.5, -2.3, 1.70, YB, 1.55, 2.25, "#8fae8a", .016); box3(-3.44, -2.93, 1.68, 1.71, 1.60, 2.2, "#a5c29f", .010); box3(-2.87, -2.36, 1.68, 1.71, 1.60, 2.2, "#a5c29f", .010); inwin(-1.45, 1.55, 1.0, .85, "#e8a04a")
    [at(cyl(.07, .16, c, .010, seg=16), x, 1.7, 1.01) for x, c in ((-3.3, "#d8433a"), (-3.12, "#fffaf0"), (-2.94, "#4a78bc"))]; at(cyl(.12, .20, "#c8ccd8", .012, seg=20), -.55, 1.7, 1.03); rod((-.43, 1.7, 1.06), (-.30, 1.7, 1.14), .022, "#c8ccd8", .008)
    # laundry room: washing machine, dryer, shelf, basket, clothes line, boiler and its pipes, a low pipe along the wall
    for x, c in ((1.55, "#eef2f6"), (2.22, "#e2e8ee")): box3(x - .31, x + .31, 1.30, YB, 0, .88, c, .02); rx(at(cyl(.215, .05, "#b4bcc8", .014, seg=32), x, 1.29, .44)); rx(at(cyl(.165, .05, "#33405e", .008, seg=32), x, 1.27, .44)); box3(x - .27, x + .27, 1.28, 1.30, .72, .84, "#c4ccd8", .006); at(ball("kn", .028, tn("#5b6b86"), .006, sub=2), x - .18, 1.27, .78); at(ball("kn", .018, tn("#e8503e"), .005, sub=2), x + .18, 1.27, .78)
    box3(.55, 2.6, 1.62, YB, 1.52, 1.58, "#b9814f", .014)
    for x, h, r, c in ((.75, .30, .09, "#4a90c4"), (1.0, .24, .10, "#f2a03a"), (1.28, .34, .08, "#e85a70"), (1.62, .20, .12, "#6fb08a"), (2.05, .28, .09, "#fff2d8"), (2.35, .22, .11, "#8a6fc0")): at(cyl(r, h, c, .012, seg=20), x, 1.80, 1.58 + h / 2); at(cyl(r * .5, .05, "#fffaf0", .008, seg=16), x, 1.80, 1.60 + h)
    rod((.24, .95, 2.22), (3.6, .95, 2.10), .012, "#efe6d2", .005)
    for x, c, w in ((1.62, "#3f8fd0", .40), (2.12, "#f2b52e", .30), (2.52, "#e8dcc8", .34)): box3(x - w / 2, x + w / 2, .93, .97, 1.62, 2.13, c, .014); [box3(x + g * w * .40 - .03, x + g * w * .40 + .03, .91, .99, 2.10, 2.20, "#c98650", .006) for g in (-1, 1)]
    at(cyl(.40, 1.45, "#a4553c", .024, seg=36), 3.05, 1.05, .86); at(ball("bt", .40, tn("#a4553c"), .024, scale=(1, 1, .45)), 3.05, 1.05, 1.58); at(cyl(.44, .12, "#6b3a30", .018, seg=36), 3.05, 1.05, .08); [at(cyl(.415, .05, "#7e4232", .010, seg=36), 3.05, 1.05, z) for z in (.42, 1.22)]
    rx(at(cyl(.15, .05, "#4a2c2a", .012, seg=24), 3.05, .64, .50)); rx(at(cyl(.10, .05, glow("fire", "#ff9a3c", 1.25), 0, seg=24), 3.05, .62, .50)); rx(at(cyl(.10, .05, "#fffaf0", .012, seg=24), 3.05, .64, 1.02)); S((.012, .01, .08), (3.07, .60, 1.04), "#d8433a", hull=0, rot=(0, .6, 0))
    PIPE = "#c4825a"; rod((3.05, 1.05, 1.70), (3.05, 1.05, 2.6), .085, PIPE, .016); rod((2.68, .95, .30), (.42, .95, .30), .05, PIPE, .014); rod((.42, .95, .30), (.42, -.42, .30), .05, PIPE, .014); rod((.42, -.42, .0), (.42, -.42, .34), .05, PIPE, .014); [at(ball("el", .072, tn("#a8683a"), .014, sub=2), x, y, .30) for x, y in ((.42, .95), (.42, -.42))]; rod((2.66, .95, 1.35), (.42, .95, 1.35), .035, PIPE, .012); rod((.42, .95, .30), (.42, .95, 2.6), .042, PIPE, .012)
    # ---- first floor: bathroom left, bedroom right
    planks(X0, -1.06, F2, TILE, w=.36); wall(X0, -1.12, F2, C2, "#8ed0c8", None, "#e8f4f2"); box3(-1.12, -1.0, .55, YB, F2, C2, "#d8c3a0", .02); box3(-1.12, -1.0, -.3, .55, F2 + 2.02, C2, "#d8c3a0", .02); box3(-1.15, -.97, .49, .59, F2, F2 + 2.08, "#a8683a", .014); box3(-1.15, -.97, -.32, .59, F2 + 1.98, F2 + 2.08, "#a8683a", .014); wall(-1.0, X1, F2, C2, "#5d6fb0", "#6678ba", None)
    box3(-2.62, -1.78, 1.45, YB, F2, F2 + .78, "#e2b67c", .016); box3(-2.68, -1.72, 1.40, YB, F2 + .78, F2 + .86, "#fffaf0", .016); at(cyl(.25, .05, "#b8d8e0", .010, seg=28), -2.2, 1.66, F2 + .872); rod((-2.2, 1.88, F2 + .86), (-2.2, 1.88, F2 + 1.08), .022, "#c8ccd8", .008); rod((-2.2, 1.88, F2 + 1.08), (-2.2, 1.70, F2 + 1.06), .020, "#c8ccd8", .008)
    box3(-2.62, -1.78, YB - .05, YB, F2 + 1.18, F2 + 2.02, "#fffaf0", .016); box3(-2.56, -1.84, YB - .07, YB - .04, F2 + 1.24, F2 + 1.96, glow("mirror", "#9fd4dc", .92), 0); S((.05, .01, .62), (-2.36, YB - .08, F2 + 1.62), glow("mirhi", "#d4f0f2", 1), hull=0, rot=(0, .5, 0))
    box3(-3.55, -2.95, .95, YB, F2, F2 + .52, "#fffaf0", .03); box3(-3.45, -3.05, 1.05, YB - .1, F2 + .40, F2 + .53, "#8fd0dc", 0); [rod((-3.55 + i * .11, .92, F2 + .52), (-3.55 + i * .11, .92, F2 + 2.05), .052, "#f2a08a" if i % 2 else "#fff0e0", .010) for i in range(3)]; rod((-3.6, .92, F2 + 2.08), (-2.9, .92, F2 + 2.08), .018, "#c8ccd8", .008)
    box3(-1.62, -1.26, 1.93, YB, F2 + .95, F2 + 1.02, "#fffaf0", .010); box3(-1.60, -1.28, 1.90, 1.95, F2 + .50, F2 + .98, "#e85a70", .012); clock(-3.22, YB - .05, F2 + 1.60, .20)
    # bedroom: bed, night table with lamp, window, desk, shelf, posters, rug
    box3(2.0, 3.55, .55, 1.80, F2 + .16, F2 + .36, "#a8683a", .018); box3(3.44, 3.58, .50, 1.85, F2, F2 + 1.02, "#a8683a", .02); box3(1.96, 2.06, .50, 1.85, F2, F2 + .58, "#a8683a", .02); box3(2.06, 3.44, .58, 1.77, F2 + .36, F2 + .52, "#fffaf0", .03); at(ball("pw", .30, tn("#e8eefc"), .02, scale=(.75, 1.35, .42)), 3.18, 1.18, F2 + .60); box3(2.03, 2.90, .54, 1.81, F2 + .34, F2 + .57, "#e8604a", .03); [box3(2.03 + i * .29, 2.13 + i * .29, .535, 1.815, F2 + .335, F2 + .576, "#f6b84a", 0) for i in range(3)]
    inwin(2.35, F2 + 1.45, 1.05, 1.05, "#e8604a"); box3(-.92, -.02, 1.35, YB, F2 + .66, F2 + .73, "#b9814f", .016); [box3(x - .03, x + .03, 1.40, YB - .05, F2, F2 + .66, "#a9713f", .012) for x in (-.86, -.08)]; frame(-.40, F2 + 1.62, .52, .66, "#f2b52e"); S((.20, .02, .20), (-.40, YB - .07, F2 + 1.66), "#d8433a", hull=.008, rot=(0, .78, 0)); frame(.42, F2 + 1.74, .46, .36, "#8fd0dc"); clock(1.22, YB - .05, F2 + 1.72, .23)
    [box3(-.86 + i * .10, -.78 + i * .10, 1.72, YB - .04, F2 + .73, F2 + .73 + h, c, .008) for i, (h, c) in enumerate(((.30, "#d8433a"), (.26, "#4a90c4"), (.32, "#f2b52e"), (.24, "#6fb08a")))]; at(cyl(.09, .03, "#3a2e3c", .008), -.22, 1.62, F2 + .75); rod((-.22, 1.62, F2 + .75), (-.22, 1.62, F2 + 1.06), .016, "#3a2e3c", .006); LAMPSH = glow("lampsh", "#ffd890", 1.15); at(cone("lsh", .15, .17, LAMPSH, .012), -.22, 1.62, F2 + 1.12)
    at(cyl(0.53, .02, "#d87a5a", .010, seg=40), -.12, .35, F2 + .012); at(cyl(0.40, .022, "#f6d9a0", 0, seg=40), -.12, .35, F2 + .014); at(cyl(0.28, .024, "#d87a5a", 0, seg=40), -.12, .35, F2 + .016)
def flo(hole):
    cols = OAK
    if not hole: planks(-1.0, X1, F2, cols, w=.30); return
    a, b = RX - .50, RX + .28; planks(-1.0, a, F2, cols, w=.30); planks(b, X1, F2, cols, w=.30); box3(a, b, .48, YB, F2 - .13, F2, "#a9713f", .02)
    for i in range(16): y = -.95 + (i % 8) * .19; g = 1 if i < 8 else -1; S((U(.10, .22), U(.07, .14), .05), ((a if g > 0 else b) + g * U(-.02, .07), y, F2 + U(-.07, .0)), rnd.choice(OAK), hull=.008, rot=(U(-.2, .2), g * U(.0, .5), U(-.3, .3)))
    for i in range(5): S((.05, U(.10, .20), .05), (a + .08 + i * .16, .46, F2 + U(-.07, .0)), rnd.choice(OAK), hull=.008, rot=(U(-.3, .3), 0, U(-.3, .3)))
with Set("fl0"): flo(0)
with Set("fl1"): flo(1)
# ---- ceiling and roof: the ridge runs to the back, so the front shows the slope from the side
RIDGE, EAVE = 7.15, 4.05
def roofz(x): return RIDGE - (RIDGE - C2 - .02) * abs(x) / EAVE
def slope(x0, x1, y0=-1.25, y1=YB + .3, tiles=True):
    """one piece of the roof between two x on the same side of the ridge"""
    a, b = Vector((x0, 0, roofz(x0))), Vector((x1, 0, roofz(x1))); d = b - a; an = -math.atan2(d.z, d.x); m = (a + b) / 2; n = Vector((-d.z, 0, d.x)).normalized() * (1 if d.x > 0 else -1)
    S((d.length, y1 - y0, .10), tuple(m + Vector((0, (y0 + y1) / 2, 0))), "#6b4530", hull=.02, rot=(0, an, 0)); S((d.length + .02, .10, .16), tuple(m + Vector((0, y0 - .03, 0))), TRIM, hull=.016, rot=(0, an, 0))
    if tiles:
        k = max(1, round(d.length / .27)); r = int((y1 - y0) / .34)
        for i in range(k):
            for j in range(r): p = a + d * ((i + .5) / k) + n * .085; S((d.length / k + .05, (y1 - y0) / r - .02, .05), (p.x, y0 + (j + .5) * (y1 - y0) / r, p.z), shade("#a34a3c", rnd.choice((.80, .92, 1, 1.12, 1.24))), hull=.016, rot=(0, an + (.10 if x1 > 0 else -.10), 0))
def ceiling(x0, x1): box3(x0, x1, -1.0, YB, C2, C2 + .11, "#f3e7d0", .018)
H0, H1 = .34, 1.86   # the hole that night 44 leaves
with Set("top"):   # what never breaks: ceiling and roof left of the hole and right of it, attic beams, chimney
    ceiling(X0, H0); ceiling(H1, X1); slope(-EAVE, 0); slope(0, H0); slope(H1, EAVE); rod((-3.4, -.98, C2 + .16), (0, -.98, RIDGE - .16), .05, "#8a5430", .014); rod((0, -.98, C2 + .1), (0, -.98, RIDGE - .14), .06, "#8a5430", .014)
    box3(-2.15, -1.55, .55, 1.10, roofz(-1.55) - .5, 7.55, "#b06a4a", .024); box3(-2.23, -1.47, .47, 1.18, 7.50, 7.64, "#d8b08a", .02); [box3(-2.15 + (i % 3) * .2 + .01, -2.15 + (i % 3) * .2 + .19, .535, .552, 6.45 + (i // 3) * .17, 6.45 + (i // 3) * .17 + .15, shade("#b06a4a", U(.85, 1.2)), 0) for i in range(18)]
with Set("ok"): ceiling(H0, H1); slope(H0, H1)
with Set("crack"):
    for s_ in range(5):
        a = -1.0 + s_ * .52; x, z = RX, C2 + .055; P = [(x, z)]
    for a, n in ((-.3, 5), (.35, 6), (2.7, 5), (3.3, 6)):
        x, z = RX, C2 + .05; P = [(x, z)]
        for i in range(n): x += math.cos(a) * U(.09, .16); z = C2 + .05 + U(-.045, .045); P.append((x, z))
        crackline(P, -1.016, .022)
with Set("hole"):   # broken ends
    for x, g in ((H0, 1), (H1, -1)):
        for i in range(9): y = -.95 + i * .36; S((U(.10, .30), .16, .05), (x + g * U(.02, .10), y, C2 + U(.0, .10)), rnd.choice(("#f3e7d0", "#d8c3a0", "#8a5430")), hull=.010, rot=(U(-.2, .2), g * U(.1, .8), U(-.4, .4)))
        for i in range(8): y = -1.1 + i * .42; S((U(.14, .34), .10, .05), (x + g * U(.0, .12), y, roofz(x) + U(-.10, .05)), rnd.choice(("#6b4530", "#a34a3c", "#8a5430")), hull=.010, rot=(U(-.3, .3), g * U(-.2, .7), U(-.4, .4)))
# ---- the outside: front wall, garden, street lamp, hedge
WC = "#efcf8e"; FY = -1.06
with Set("front"):
    box3(X0 - .12, X1 + .12, FY - .10, FY, -.13, C2 + .06, WC, .03); n = 20
    for i in range(1, n): box3(X0 - .12, X1 + .12, FY - .115, FY - .10, i * C2 / n - .018, i * C2 / n + .018, shade(WC, .72), 0)
    b = bmesh.new(); V = [b.verts.new(q) for q in ((X0 + .05, FY - .06, C2 + .02), (X1 - .05, FY - .06, C2 + .02), (0, FY - .06, RIDGE - .16), (X0 + .05, FY + .02, C2 + .02), (X1 - .05, FY + .02, C2 + .02), (0, FY + .02, RIDGE - .16))]
    for f in ((0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)): b.faces.new([V[q] for q in f])
    bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); obj("gable", b, tn(shade(WC, .94)), .02, False); rx(at(cyl(.30, .06, TRIM, .016, seg=28), 0, FY - .08, 6.1)); rx(at(cyl(.23, .06, WINL, 0, seg=28), 0, FY - .11, 6.1)); [box3(x - .09, x + .09, FY - .14, FY - .08, -.1, C2 + .04, TRIM, .014) for x in (X0 - .04, X1 + .04)]; box3(X0 - .3, X1 + .3, FY - .2, FY - .06, C2 - .04, C2 + .10, TRIM, .016)
    d = -2.5; box3(d - .52, d + .52, FY - .16, FY - .08, 0, 2.18, TRIM, .02); box3(d - .42, d + .42, FY - .20, FY - .10, 0, 2.06, "#b0453c", .014); [box3(d + g * .20 - .13, d + g * .20 + .13, FY - .22, FY - .18, z, z + .60, "#c8584c", .010) for g in (-1, 1) for z in (.22, .98)]; at(ball("kn", .045, tn("#ffd34a"), .01), d + .32, FY - .24, 1.0); box3(d - .85, d + .85, FY - .95, FY - .10, -.02, .14, "#c4ae92", .02); box3(d - .80, d + .80, FY - .75, FY - .08, 2.30, 2.40, "#a34a3c", .02); [rod((d + g * .72, FY - .68, .14), (d + g * .72, FY - .68, 2.30), .045, TRIM, .014) for g in (-1, 1)]
    for x, z, w, h in ((-.35, 1.45, .95, 1.0), (2.1, 1.45, .95, 1.0), (-2.3, 4.05, .85, .95), (0, 4.05, .95, 1.0), (2.35, 4.05, .95, 1.0)): window(x, FY - .12, z, w, h, False, box=z < 2, sh="#4f8290")
LX, LY = 6.2, -2.35
with Set("yard"):
    box3(-22, 26, -3.0, 14, -.30, -.14, "#5f8c56", 0); box3(-22, 26, -4.35, -3.0, -.30, -.10, "#b9a58c", .01); [box3(-22 + i * .95, -21.98 + i * .95, -4.33, -3.02, -.10, -.094, "#8f7d6a", 0) for i in range(50)]; box3(-22, 26, -4.55, -4.35, -.34, -.07, "#cbb79c", .012); S((48, 8, .2), (2, -8.55, -.34), asphalt(), hull=0); [box3(-20 + i * 2.2, -18.9 + i * 2.2, -8.4, -8.25, -.24, -.232, "#f2e3b4", 0) for i in range(20)]
    box3(-3.05, -1.95, -3.0, -1.9, -.16, -.09, "#d8c8a8", .012)
    [at(cone("gr", .05, U(.12, .26), tn(rnd.choice(["#5c8a4c", "#78a85a", "#4f7c46"])), .006), U(-9, 12), U(-2.9, -1.5), -.10) for _ in range(150)]
    for i in range(17): r = U(.36, .46); at(ball("hg", r, tn(rnd.choice(["#437c40", "#4c8a42", "#3a6e3c"])), .02, sub=2), 4.55 + i * .36, -1.75 + U(-.06, .06), .26)
    for i in range(70): at(ball("hf", U(.03, .05), tn(rnd.choice(("#ff8fa8", "#fff4e0", "#ffd84a"))), .006, sub=1), U(4.4, 10.4), -2.16 + U(-.05, .10), U(.10, .62))
    rod((LX, LY - .95, -.1), (LX, LY - .95, 3.55), .06, "#3a3448", .016); rod((LX, LY - .95, 3.50), (LX - .62, LY - .95, 3.72), .042, "#3a3448", .014); rod((LX - .62, LY - .95, 3.72), (LX - .62, LY - .95, 3.58), .036, "#3a3448", .012); at(cone("ls", .24, .20, tn("#3a3448"), .016), LX - .62, LY - .95, 3.52); at(ball("lb", .13, LGLASS, .012), LX - .62, LY - .95, 3.46); at(cyl(.13, .22, "#3a3448", .016), LX, LY - .95, 0)
    for x, y, h, k in ((-6.2, 1.5, 4.6, 1.4), (9.6, 2.6, 5.0, 1.5), (13.4, .8, 4.0, 1.2), (-10.5, 3, 5.2, 1.5)): tree(x, y, h, k)
    for x, y, w, h, c, r, d_, s in ((-9.6, 7, 5.4, 4.2, "#b98a94", "#5a4a70", "#3f6f8a", "#4a5a86"), (12.5, 7, 5.6, 4.0, "#8fb8a8", "#4f6f9a", "#6a4a7a", "#efe2c0"), (19, 8, 5, 4.4, "#d98a64", "#7a4058", "#3f7a6a", "#4a5a86")): house(x, y, w, h, c, r, d_, s)
    [box3(-5.6 + i * .24, -5.48 + i * .24, -2.92, -2.87, -.12, .58, "#fff2d8", .010) for i in range(8)]; [rod((-5.7, -2.86, z), (-3.7, -2.86, z), .026, "#fff2d8", .008) for z in (.12, .42)]
with Set("door"):   # the front door stands open: warm light from inside, and a patch of it on the path
    box3(d - .42, d + .42, FY - .235, FY - .225, .02, 2.05, glow("doorlit", "#ffcf84", 1.1), 0); box3(d + .42, d + .47, FY - 1.0, FY - .2, .02, 2.05, "#b0453c", .014); b = bmesh.new(); V = [b.verts.new(q) for q in ((d - .42, FY - .95, .145), (d + .42, FY - .95, .145), (d + .30, FY - .2, .145), (d - .42, FY - .2, .145))]; b.faces.new(V); obj("dl", b, glow("doorpatch", "#e8b070", .8), 0, False)
def darkcloud():
    m, n, l = L._mat("ncloud"); out = n["Material Output"]; n.remove(n["Principled BSDF"]); g = n.new("ShaderNodeNewGeometry"); s = n.new("ShaderNodeSeparateXYZ"); r = ramp(n, [(0, "#1c2454"), (.45, "#33407c"), (.85, "#6a78b8")]); k = n.new("ShaderNodeMapRange"); k.inputs[1].default_value = -.7; k.inputs[2].default_value = 1; e = n.new("ShaderNodeEmission")
    l.new(g.outputs["Normal"], s.inputs[0]); l.new(s.outputs[2], k.inputs[0]); l.new(k.outputs[0], r.inputs[0]); l.new(r.outputs[0], e.inputs[0]); l.new(e.outputs[0], out.inputs[0]); return m
with Set("sky"):
    CL2 = darkcloud(); o_ = [at(ball("moon", 2.6, glow("moon", "#fff1c8", 1.25), 0, sub=5), -19, 60, 33)] + [at(ball("mc", r, glow("mooncr", "#f0d9a0", 1.1), 0, scale=(1, .3, 1), sub=4), -19 + x, 57.6, 33 + z) for x, z, r in ((.7, .8, .42), (-.8, .2, .55), (.3, -1.0, .34))]
    for x, z, k in ((14, 22, 1.0), (31, 30, 1.2), (-33, 24, 1.1), (4, 41, .9), (-14, 50, 1.2), (24, 58, 1.0), (-28, 68, 1.1), (10, 78, 1.3), (-8, 100, 1.2), (26, 112, 1.3), (-24, 128, 1.1), (6, 146, 1.2)):
        for dx, dz, r in ((0, 0, 2.3), (-2.4, -.5, 1.7), (2.5, -.4, 1.9), (-4.3, -.9, 1.1), (4.6, -.9, 1.2), (1.1, .9, 1.8), (-1.2, .7, 1.6)): o_.append(at(ball("cl", r * k, CL2, 0, scale=(1.25, .5, .8), sub=4), x + dx * k, 52 + dz, z + dz * k))
    for q in o_: q.visible_shadow = False
# ---- loose things
PROP = {}
def prop(n, *o): PROP[n] = kids([q for q in o]); return o
_b = set(bpy.data.objects)
def grab(n): global _b; q = [o for o in bpy.data.objects if o not in _b]; _b = set(bpy.data.objects); PROP[n] = q
at(cyl(.065, .15, "#f2a03a", .010, seg=20), 0, 0, .075); rod((.01, 0, .06), (.05, 0, .30), .012, "#e85a70", .005); S((.05, .03, .035), (.053, -.01, .30), "#fffaf0", hull=.005); grab("cup")
rod((0, 0, -.12), (0, 0, .12), .014, "#e85a70", .006); S((.03, .045, .06), (0, -.02, .12), "#fffaf0", hull=.006); grab("brush")
at(ball("so", .1, tn("#fff0dc"), .012, scale=(1.75, .72, .28), sub=3), .02, 0, .028); at(ball("sb", .1, tn("#e2483c"), .012, scale=(1.55, .62, .62), sub=3), .0, 0, .070); at(ball("st", .06, tn("#fff0dc"), .010, scale=(1.0, .98, .72), sub=3), .135, 0, .056); at(cyl(.052, .07, "#e2483c", .012, r2=.058, seg=20), -.085, 0, .125); at(cyl(.046, .012, "#3a2230", 0, seg=20), -.085, 0, .163); [S((.012, .075, .012), (x, -.012, z), "#fffaf0", hull=.004, rot=(0, .5, 0)) for x, z in ((-.02, .133), (.02, .120), (.06, .104))]; grab("shoe")
at(cyl(.13, .09, "#fffaf0", .012, r2=.17, seg=28), 0, 0, .045); grab("bowl"); at(cyl(.145, .012, glow("broth", "#ff9a3c", .95), 0, seg=28), 0, 0, .088); grab("broth")
SOUPM = glow("soupm", "#ff9a3c", .95); [at(ball("sp", r, SOUPM, .010, scale=(.8, .8, 1.7), sub=2), x, y, z) for r, x, y, z in ((.075, 0, 0, 0), (.055, .10, .02, .12), (.048, -.10, -.03, .16), (.045, .04, .03, .30), (.034, -.05, 0, -.18), (.030, .13, 0, -.06), (.028, -.14, 0, .02), (.030, -.02, 0, .46), (.022, .08, 0, .56))]; grab("soup")
S((.30, .22, .012), (0, 0, 0), "#fffaf0", hull=.006); [S((.22, .012, .004), (0, .07 - i * .035, .009), "#7a86a8", hull=0) for i in range(5)]; grab("paper")
PUDM = tn("#c8702c"); at(cyl(.36, .012, PUDM, .006, seg=30), 0, 0, 0); [at(cyl(r, .011, PUDM, .005, seg=18), x, y, 0) for r, x, y in ((.16, .44, -.05), (.12, -.42, .06), (.09, .58, .10), (.07, -.58, -.08), (.12, .10, -.34))]; grab("puddle")
rod((0, 0, -.13), (0, 0, .11), .014, "#ffc93a", .006); at(cone("pc", .014, .04, tn("#f3d6a8"), .004), 0, 0, -.15); at(cyl(.015, .03, "#e85a70", .004), 0, 0, .12); grab("pencil")
rod((0, 0, -.12), (0, 0, .08), .010, "#dfe4ec", .005); at(ball("spn", .034, tn("#dfe4ec"), .006, scale=(1, .5, 1.4), sub=2), 0, 0, .12); grab("spoon")
at(ball("kb", .058, tn("#d8433a"), .010, scale=(1.2, .8, 1), sub=3), 0, 0, 0); [at(ball("kl", .060, tn("#d8433a"), .010, scale=(1.5, .5, .75), sub=3), g * .095, 0, .02) for g in (-1, 1)]; rod((-.01, -.02, 0), (-.07, -.03, -.17), .022, "#d8433a", .008); grab("knotb")
at(cyl(.27, .26, "#e2c08a", .016, r2=.32, seg=24), 0, 0, .13); [at(ball("cl", .13, tn(c), .012, scale=(1.2, 1, .7), sub=2), x, y, .28) for x, y, c in ((-.10, 0, "#3f8fd0"), (.12, .05, "#fff0d8"), (.02, -.09, "#e8604a"))]; grab("basket")
STUDS = [S((U(.06, .20), U(.05, .12), U(.03, .06)), (0, 0, 0), rnd.choice(("#f3e7d0", "#8a5430", "#a34a3c", "#d8c3a0")), hull=.010) for _ in range(26)]; grab("bits")
LEAVES = [S((U(.07, .15), .012, U(.05, .09)), (0, 0, 0), rnd.choice(("#5f9a4c", "#437c40", "#78b45a", "#ff8fa8")), hull=.008) for _ in range(30)]; grab("leaves")
FNT = "C:/Windows/Fonts/impact.ttf"
for k_, t_ in (("n16", "16 FEET"), ("n64", "64 FEET"), ("n400", "400 FEET"), ("n800", "800 FEET")):
    q0 = text(t_, 1.0, glow("num", "#fffaf0", 1.15), (0, 0, 0)); q0.data.extrude = .01; q0.data.space_character = 1.12; q0.data.font = bpy.data.fonts.load(FNT, check_existing=True); bpy.context.view_layer.update(); me_ = bpy.data.meshes.new_from_object(q0.evaluated_get(bpy.context.evaluated_depsgraph_get())); q = bpy.data.objects.new("num_" + k_, me_); q.matrix_world = q0.matrix_world.copy(); bpy.context.scene.collection.objects.link(q); bpy.data.objects.remove(q0)
    q.name = "num_" + k_; S((1.5, .05, .045), (-2.6, 0, -.02), glow("numl", "#ffd257", 1.1), hull=0); grab(k_)
for x, z, r, s_ in ((.0, .0, .026, 1.5), (.040, .022, .013, 1.2), (-.034, -.012, .012, 1.3)): q = rx(at(cyl(r, .004, glow("tear1", "#8a5a18", .9), 0, seg=14), x, .002, z)); q.scale.x *= s_; q = rx(at(cyl(r * .82, .005, glow("tear2", "#f0b590", .95), 0, seg=14), x, 0, z)); q.scale.x *= s_
grab("worn")
rod((0, 0, 0), (0, 0, 2.15), .035, "#c4ccd8", .012); box3(-.02, .52, -.03, .03, 1.62, 2.12, "#2f7fc4", .016); box3(.05, .45, -.045, -.025, 1.80, 2.0, "#fffaf0", .006); [box3(.09 + i * .12, .17 + i * .12, -.055, -.04, 1.88, 1.96, "#2f7fc4", 0) for i in range(3)]; [rx(at(cyl(.035, .02, "#3a2e3c", 0, seg=14), x, -.05, 1.79)) for x in (.14, .36)]; grab("stop")
