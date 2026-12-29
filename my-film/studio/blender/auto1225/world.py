"""World of "The Water Climbs When You Climb": one tower alone in a golden sea. FINISHED: animators do not change this file.
Numbers (metres), the same as in shots.py:  step n = -3 (the ledge) .. 3, landing = 4.  top of step n = .28 * (n + 3).  middle of step n: x = 1.07 + .42 * (n + 2).  You walk on y = -.80.
The water always stands two steps under your feet: .28 * (n + 1).
A scene moves these things:
  parts=dict(gate=0..1)      0 shut, .05 a hand's width, 1 wide open. It opens outwards, to the left. Hinge at x -.86
  parts=dict(bell=-1..1)     the bell and its rope swing to the left or right (without it they only breathe in the wind)
  wet=1.12                   the wall is dark up to this height (number or keys). What lies under the water is not seen, so it shows by itself when the water falls
  lines=[.84, .56]           up to six wet edges on the wall, one for every height where the water stood"""
import math
from places import *
import places, people, fxmore, classic
# only in this film: a shocked mouth is a round hole (the shared one has a flat top and reads as a laugh), and who stares in fear does not blink
classic.FACES["shock_"] = (*classic.FACES["shocked"][:2], "none", ())
_face = classic.draw_face
def draw_face(name, vis, blink, *a):
    if name not in ("shocked", "scared"): return _face(name, vis, blink, *a)
    if name == "scared" or vis: return _face(name, vis, False, *a)
    D = _face("shock_", vis, False, *a); D.oval(0, -.132, .043, .056, classic.INK); D.oval(0, -.132, .034, .046, classic.RED); D.oval(0, -.155, .021, .018, classic.TONGUE); return D
classic.draw_face = draw_face
RISE, TREAD, X0, FRONT_Y = .28, .42, .86, -1.20
top = lambda n: RISE * (n + 3)
edge = lambda n: X0 + TREAD * (n + 2)      # left edge of step n
STONE, STONE2, DARK, WOOD, IRON = "#b3a294", "#c9b7a4", "#6f6572", "#8d5c36", "#3b3646"

def bricks(g, x0, x1, z0, z1, y0, y1, hole=None, c=STONE, L=1.12, H=.56, seed=1):
    """rows of big blocks, two steps high, with a dark joint"""
    R = random.Random(seed); g.box((x1 - x0 - .04, y1 - y0 - .06, z1 - z0 - .04), ((x0 + x1) / 2, (y0 + y1) / 2 + .02, (z0 + z1) / 2), DARK, "stone", r=.01) if not hole else None
    z = z0; j = 0
    while z < z1 - .01:
        x = x0 - (L / 2 if j % 2 else 0)
        while x < x1 - .01:
            a, b = max(x, x0), min(x + L, x1); cut = [(a, b)]
            if hole and z < hole[2] - .01 and z >= -.01: cut = [(a, min(b, hole[0])), (max(a, hole[1]), b)]
            for p, q in cut:
                if q - p > .03: g.box((q - p - .014, y1 - y0, H - .014), ((p + q) / 2, (y0 + y1) / 2, z + H / 2), shade(c, R.uniform(.93, 1.07)), "stone", r=.022)
            x += L
        z += H; j += 1

def wetmat():
    m = people._M.get("wet")
    if m: return m
    m = bpy.data.materials.new("bk_wet"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*lin("#1c2a3c"), 1); b.inputs["Alpha"].default_value = .66; b.inputs["Roughness"].default_value = .22; b.inputs["Specular IOR Level"].default_value = .6; m.surface_render_method = "BLENDED"; people._M["wet"] = m; return m
def film(size, at):
    """a thin wet skin on the stone; its upper edge is the origin"""
    g = Big(); g.box(size, (0, 0, -size[2] / 2), "#1c2a3c", "block", r=.001); o = g.make("wet"); o.data.materials.clear(); o.data.materials.append(wetmat()); o.visible_shadow = False; o.location = at; MOVING[NOW[0]].append(o); return o
def strip(w, d, at, pale=False):
    """the edge the water leaves: dark, with short runs of drops under it"""
    g = Big(); R = random.Random(int(at[0] * 10)); g.box((w, d, .045), (0, 0, -.022), "#1b2433", "block", r=.004); n = max(1, int(w / .26)); [g.box((.045, d, h), (-w / 2 + (i + .5) * w / n + R.uniform(-.05, .05), 0, -.03 - h / 2), "#263247", "block", r=.004) for i in range(n) for h in (R.uniform(.05, .17),)]; pale and g.box((w, d + .006, .026), (0, 0, .010), "#c4e8ee", "block", r=.004); o = g.make("edge"); o.visible_shadow = False; o.location = at; MOVING[NOW[0]].append(o); return o   # the pale line marks how high the water stood

WETS, EDGES, FAR = [], [], []
def tower(name):
    with Room(name):
        g = Big(); B = g.box
        # ---- the sea bed, so that the clear water has a deep colour under it
        B((420, 420, .4), (0, 60, -4.7), "#1f6f8c", "block")
        # ---- the tower: high wall on the left, a terrace with the bell on the right
        bricks(g, -3.36, 3.36, -4.48, 5.04, 0, .5, hole=(-.98, .98, 1.68)); bricks(g, 3.38, 6.16, -4.48, 1.68, 0, 4.2, seed=5)
        for x0, x1, y0, y1, z0, z1 in ((-3.34, -.95, .3, 4.2, -4.4, 5.0), (.95, 3.34, .3, 4.2, -4.4, 5.0), (-1., 1., .3, 4.2, 1.70, 5.0), (-1., 1., 1.6, 4.2, -4.4, 1.72), (-1., 1., .02, 1.7, -4.4, -.01)): B((x1 - x0, y1 - y0, z1 - z0), ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), shade(STONE, .80), "stone", r=.01)
        [B((.62, .62, .56), (x, .28, 5.32), shade(STONE2, k), "stone", r=.03) for x, k in ((-3.04, 1.), (-1.84, .96), (-.62, 1.03), (.62, .97), (1.84, 1.02), (3.04, .98))]; B((6.9, .72, .16), (0, .27, 5.06), STONE2, "stone", r=.03)
        # ---- terrace floor and its low wall
        B((2.80, 5.5, .28), (4.77, 1.5, 1.82), STONE2, "stone", r=.02); [B((.40, .40, .44), (5.96, y, 2.18), shade(STONE, 1.05), "stone", r=.03) for y in (-.98, -.1, .8, 1.7)]; [B((.40, .40, .44), (x, 4.0, 2.18), STONE, "stone", r=.03) for x in (3.7, 4.5, 5.3)]
        B((2.78, 1.2, 6.1), (4.77, -.6, -1.38), shade(STONE, .97), "stone", r=.02)
        # ---- the ledge in front of the gate and the steps
        B((3.86, 2.2, 4.4), (-1.07, -1.1, -2.28), shade(STONE, .95), "stone", r=.02); [B((.95, 1.08, .08), (-2.51 + .963 * i, -.555 - 1.10 * j, -.04), shade(STONE2, (.95, 1.04)[(i + j) % 2]), "stone", r=.012) for i in range(4) for j in range(2)]
        for n in range(-2, 4):
            x = edge(n); z = top(n); B((TREAD, 1.2, z + 4.4), (x + TREAD / 2, -.6, (z - .08 - 4.4) / 2 - .0), shade(STONE, (.90, .98)[n % 2]), "stone", r=.008); B((TREAD + .02, 1.24, .08), (x + TREAD / 2 - .01, -.61, z - .04), shade(STONE2, (1.02, 1.12)[n % 2]), "stone", r=.014)
        # ---- frame of the gate
        [B((.13, .16, 1.70), (q * .925, -.02, .85), WOOD, "woodz", r=.02) for q in (-1, 1)]; B((2.10, .20, .20), (0, -.03, 1.77), shade(WOOD, .92), "wood", r=.025); [B((.09, .06, .09), (q * .925, -.11, z), IRON, "metalb", r=.015) for q in (-1, 1) for z in (.35, 1.4)]
        # ---- gallows of the bell, ring and little boat sign (what the bell is for)
        B((.24, .24, 2.66), (4.92, -.6, 3.29), WOOD, "woodz", r=.03); B((1.62, .22, .22), (4.24, -.6, 4.52), shade(WOOD, .95), "wood", r=.03); B((.72, .13, .13), (4.62, -.6, 4.18), shade(WOOD, .85), "wood", r=.02, rot=RY(PI / 4)); B((.44, .44, .12), (4.92, -.6, 2.02), DARK, "stone", r=.02)
        for i in range(8): a = i * PI / 4; B((.17, .10, .245), (4.92 + .25 * math.cos(a), -.77, 2.95 + .25 * math.sin(a)), ("#e2402f", "#fdf6ea")[i % 2], "block", r=.03, rot=RY(-a))
        S = 4.50; [B((.09, .09, .95), (S + q * .36, .55, 2.43), WOOD, "woodz", r=.015) for q in (-1, 1)]; B((1.10, .08, .84), (S, .50, 3.12), "#fdf0d6", "wood", r=.03); B((.96, .03, .70), (S, .455, 3.12), "#2f8fb8", "block", r=.01); B((.56, .04, .13), (S, .435, 2.98), "#e2402f", "block", r=.02); B((.36, .04, .07), (S, .435, 2.89), "#e2402f", "block", r=.02); B((.04, .04, .36), (S - .02, .435, 3.20), "#fdf6ea", "block", r=.008); B((.22, .04, .24), (S + .11, .435, 3.22), "#fdf6ea", "block", r=.01)
        g.make("tower")
        # ---- the gate: solid boards below, thin bars above
        p = Big(); [p.box((.335, .06, .46), (.20 + .345 * i, 0, .26), shade("#a06a3c", (.94, 1.06)[i % 2]), "woodz", r=.015) for i in range(5)]; [p.box((1.72, .09, .08), (.875, 0, z), IRON, "metalb", r=.015) for z in (.08, .47, 1.60)]; [p.box((.07, .085, 1.60), (x, 0, .83), IRON, "metalb", r=.015) for x in (.05, 1.70)]; [p.box((.045, .045, 1.14), (x, 0, 1.03), IRON, "metalb", r=.012) for x in (.24, .66, 1.06, 1.48)]   # evenly over the whole gate: an arm fits through, a body does not
        po = p.make("gate"); po.location = (-.86, -.06, 0); po.rotation_mode = "XYZ"
        part("gate", [po], lambda v: setattr(po, "rotation_euler", (0, 0, -math.radians(116) * v)))
        # ---- bell and rope hang on the beam
        c = "#f0b838"; b = Big(); b.box((.10, .10, .16), (0, 0, -.06), IRON, "metalb", r=.015); [b.box((w, w, h), (0, 0, z), shade(c, k), "metalb", r=.05) for w, h, z, k in ((.30, .14, -.18, 1.06), (.44, .30, -.36, 1.), (.52, .16, -.54, .97), (.66, .10, -.64, 1.08))]; b.ball(.085, (0, 0, -.73), IRON, "metalb"); bo = b.make("bell"); bo.location = (3.86, -.6, 4.42)
        r = Big(); [r.box((.055, .055, .13), (0, 0, -.80 - .125 * i), ("#e8d2a0", "#cdb27c")[i % 2], "block", r=.02) for i in range(7)]; r.box((.12, .12, .15), (0, 0, -1.70), "#e2402f", "block", r=.035); ro = r.make("rope"); ro.location = (3.86, -.6, 4.42)
        for o in (bo, ro): o.rotation_mode = "XYZ"
        BELL[:] = [bo, ro]; part("bell", [bo, ro], lambda v: BV.__setitem__(0, v))
        # ---- wet skins: (object, highest place it may reach)
        W = WETS; H = 1.75
        for a, e in ((-3.36, -.99), (.99, 3.37)): W.append((film((e - a, .010, H), ((a + e) / 2, -.012, 0)), 9.))
        for q in (-1, 1): W.append((film((.12, .010, 1.6), (q * .925, -.108, 0)), 1.6))
        for n in range(-2, 4): W.append((film((TREAD, .010, H), (edge(n) + TREAD / 2, -1.243, 0)), top(n) - .004)); W.append((film((TREAD, 1.2, .006), (edge(n) + TREAD / 2, -.605, 0)), top(n) + .005))
        W.append((film((2.78, .010, H), (4.77, -1.212, 0)), 1.6)); W.append((film((3.86, .010, H), (-1.07, -2.212, 0)), -.004)); W.append((film((3.84, 2.2, .006), (-1.07, -1.10, 0)), .005))
        for i in range(6):
            o = [(strip(e - a, .016, ((a + e) / 2, -.018, 0), i == 0), 9.) for a, e in ((-3.36, -.99), (.99, 3.37))] + [(strip(TREAD, .016, (edge(n) + TREAD / 2, -1.250, 0), i == 0), top(n) - .02) for n in range(-2, 4)] + [(strip(2.78, .016, (4.77, -1.220, 0), i == 0), 1.6)]; EDGES.append(o)
        # ---- the far sea joins the moving one and goes up and down with it
        f = Big(); [f.box((w, d, .3), (x, y, -.17), "#2c8fae", "water", r=.001) for w, d, x, y in ((400, 170, 0, 113), (400, 60, 0, -62), (170, 60, -115, -2), (170, 60, 115, -2))]; fo = f.make("farsea"); fo.visible_shadow = False; MOVING[name].append(fo); FAR.append(fo)
        [cloud(x, y, z, k, .10, -50, 50) for x, y, z, k in ((-24, 44, 13, 1.7), (-9, 50, 18, 1.3), (12, 46, 15, 1.9), (27, 44, 10, 1.4))]
BELL, BV = [], [None]
tower("tower")
_move = places.move
def move(s, tr, T, ni, CAST, kv):
    BV[0] = None; _move(s, tr, T, ni, CAST, kv)
    v = (.05 * math.sin(T * 1.3)) if "bell" not in (s.get("parts") or {}) else BV[0] or 0.
    BELL[0].rotation_euler = (0, .42 * v, 0); BELL[1].rotation_euler = (.02 * math.sin(T * 1.7), .55 * v + .02 * math.sin(T * 1.1 + 1), 0)
    w = next((e for e in s.get("fx") or () if e["k"] == "water"), None); FAR[0].location.z = fxmore.level(w, tr) if w else L0
    a = s.get("wet"); a = -40. if a is None else kv(a, tr)
    for o, m in WETS: o.location.z = min(a, m) if a > m - 1.2 or m > 2 else -40.
    L_ = [a if a > -30 else 99.] + list(s.get("lines") or ())   # the first one is the highest and carries the pale line
    for i, E in enumerate(EDGES):
        for o, m in E: o.location.z = L_[i] if i < len(L_) and L_[i] < m else -40.
L0 = .56
CAST = dict(
    You=(dict(skin="#e9b48a", hair="swoop", hairc="#6a3f24", top="#fbf4e6", jacket="#1b9c97", trim="#f4f1ea", pants="#37324c", shoe="#f6f1e6", sole="#e8803a", wear=["jacket"]), 21),
    Bro=(dict(skin="#e9b48a", hair="messy", hairc="#221c26", top="#fbf6ec", trim="#dd3b30", pants="#4a4f78", shoe="#f0c040", sole="#7a4a2a", wear=["vest"]), 8))
LOOKS = dict(gold=ALL["gold"], late=dict(ALL["gold"], low="#f59a68", high="#5870c0", sun=2.3, suncol="#ffd9b8", expo=.10, fog=("#c98a80", 13, 55, .38), people=((11, "#fff6ee"), (13, "#b8c0ff"), (36, "#ff9c58"))))
WIND = dict(tower=(.15, 0))
