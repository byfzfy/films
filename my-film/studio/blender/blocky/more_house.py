"""A house without its front wall: one sees all rooms at once, like a doll's house.  Part of more.py (needs its line in world.py too):
  import more
  from more_house import *
  cuthouse("home")                                   tall: 6.4 m wide, two rooms on every floor, an attic under the roof
  cuthouse("home", cols=3)                           wide: 9.5 m, three rooms on every floor, stairs in the hall
  cuthouse("home", rooms=(("kitchen", "living"), ("kids", "study")))      ground floor first, from left to right:  living kitchen hall bedroom kids bath study empty
The ground floor is at 0, the upper floor at 3, the attic at 6: scene key z=dict(Bo=3).  The rooms are 3.4 m deep, y from 0 (open side) to 3.4 (back wall); people stand well at y .6 to 1.6. middles(cols) = the x of the rooms.
Lamps: every room has one, named after it (living, kitchen, ...), the attic has "attic": scene key lamps=dict(kitchen=0).
Camera: tall hold((0, -13.5, 3.6), (0, 1, 3.7), 37), wide hold((0, -12, 3.6), (0, 1, 3.6), 40).  Inside one room: hold((x, -4, z + 1.5), (x, 1.2, z + 1.2), 32)"""
from places import *
import places
from people import shade
S_, D_ = 3., 3.4; CW, WT = 3.0, .2
def middles(cols=2): return [(i - (cols - 1) / 2) * (CW + WT) for i in range(cols)]
def _living(g, x, a, b, z, y=D_): boards(g, a, b, 0, y); rug(g, x, 1.35, 2.2, 1.5, "#d9594c"); sofa(g, x - .2, y - .5, 0, "#4f8f8a", 2.1); pic(g, x - .35, y, 1.85, .9, .55); plant(g, b - .35, y - .4, 1.); standlamp(g, a + .3, y - .35, f"glow{x:.0f}{z:.0f}", 1.5, z=z) if z == 0 else None
def _kitchen(g, x, a, b, z, y=D_):
    tiles(g, a, b, 0, y, "#f6ecd8", "#d98a5c", .5); C = "#4f9a94"; v = y - .34; w = (b - a - .9) / 3
    for i in range(3): q = a + .04 + w * (i + .5); st = i == 1; g.on((w - .03, .62, .86), q, v, 0, "#e8ecf2" if st else C, "metalb" if st else "wood", r=.02); g.box((w - .16, .03, .46), (q, v - .32, .42), "#22263a" if st else shade(C, 1.14), "glass" if st else "wood", .02, a=.3 * st); g.on((w - .03, .34, .66), q, y - .18, 1.75, "#cfd4dc" if st else C, "metalb" if st else "wood", r=.02)
    g.box((3 * w, .68, .07), (a + .04 + 1.5 * w, v - .01, .90), "#f7efe0", "tile", .015); g.on((.30, .30, .20), a + w * 1.5, v - .05, .935, "#e2483c", "metalb", r=.05); g.on((.80, .70, 1.95), b - .44, y - .37, 0, "#e4574a", "metalb", r=.05); g.box((.81, .02, .03), (b - .44, y - .725, 1.30), "#8a2f2a", r=.004); g.box((.05, .05, .5), (b - .76, y - .76, .95), "#f0f2f6", "metalb", .02); g.on((.34, .24, .22), a + w * .5, v, .935, "#ffd84a", "metalb", r=.06, n=2)
def _bedroom(g, x, a, b, z, y=D_): boards(g, a, b, 0, y, "#c08a58"); bed(g, b - 1.02, y, 1.7, 2.3, "#5a7ad0"); g.on((.46, .42, .50), a + .75, y - .24, 0, "#a8693c", "wood", r=.03); standlamp(g, a + .75, y - .24, f"night{x:.0f}{z:.0f}", .30, e=16, z=z + .5) ; g.on((.28, .28, .05), a + .75, y - .24, .5, "#4a4452", "metalb", r=.015); pic(g, b - 1.0, y, 1.95, .8, .5, "#4f8a7a", "#ffb46a"); rug(g, a + .7, 1.2, 1.1, 1.5, "#7a6ad0")
def _kids(g, x, a, b, z, y=D_): boards(g, a, b, 0, y, "#d0a068"); bed(g, a + .92, y, 1.5, 2.2, "#e2574c"); shelf(g, b - .62, y, 1.1, 1.9); rug(g, b - .85, 1.2, 1.3, 1.3, "#f0b429"); [g.on((.2, .2, .2), b - .5 + q, 2.2 + w, h, c, "plastic", rz=r, r=.025) for q, w, h, c, r in ((0, 0, 0, "#3f8fd0", .3), (.24, .06, 0, "#4fa86a", .1), (.12, .03, .2, "#ffd84a", .5))]; [g.box((.14, .03, .14), (a + .4 + .42 * i, y - .012, 2.05 + .28 * (i % 2)), "#ffe08a", "block", .012, rot=RY(PI / 4)) for i in range(4)]
def _bath(g, x, a, b, z, y=D_):
    tiles(g, a, b, 0, y, "#ffffff", "#9fd0dc", .4); W = "#f6f8fb"; [g.box(s, p, W, "tile", .05) for s, p in (((1.9, .10, .62), (a + 1.02, y - 1.02, .31)), ((1.9, .10, .62), (a + 1.02, y - .12, .31)), ((.12, .98, .62), (a + .13, y - .57, .31)), ((.12, .98, .62), (a + 1.91, y - .57, .31)))]; g.box((1.7, .84, .06), (a + 1.02, y - .57, .50), "#8fd4f0", "glass", .01, a=.12); [g.ball(r, (a + .5 + q, y - .55 + w, .56), "#ffffff", "plastic") for q, w, r in ((0, 0, .13), (.2, .12, .11), (.16, -.14, .10), (.95, .05, .12))]
    g.on((.58, .44, .14), b - .50, y - .24, .78, W, "tile", r=.05); g.on((.16, .16, .78), b - .50, y - .2, 0, W, "tile", r=.03); g.box((.66, .03, .80), (b - .50, y - .02, 1.65), "#a8d4ea", "glass", .02, a=.10); g.box((.74, .02, .88), (b - .50, y - .008, 1.65), "#f0c75a", "metalb", .02); g.rod((b - .5, y - .12, .92), (b - .5, y - .12, 1.08), .025, "#cfd4dc", "metalb")
def _study(g, x, a, b, z, y=D_): boards(g, a, b, 0, y, "#a8743f"); shelf(g, a + .75, y, 1.25, 2.1, toys=False); shelf(g, a + 2.05, y, 1.15, 2.1); desk(g, b - .8, 1.9, 0); g.box((.50, .04, .34), (b - .8, 2.02, 1.0), "#22263a", "plastic", .02); g.box((.44, .01, .28), (b - .8, 1.995, 1.0), "#7ac8ff", "face", .005, a=.5); g.on((.14, .10, .13), b - .8, 2.04, .71, "#22263a", "plastic", r=.02)
def _hall(g, x, a, b, z, y=D_):
    """stairs along the back wall up to the opening in the ceiling (only useful on the ground floor)"""
    boards(g, a, b, 0, y, "#b98a5a"); n = 10; r = (b - a - .5) / n
    for i in range(n): g.on((r + .02, 1.0, S_ * (i + 1) / n - .02), a + .1 + r * (i + .5), y - .52, 0, "#fbf5e6" if i % 2 else "#f2e8d4", "wood", r=.015); g.box((r + .05, 1.0, .05), (a + .1 + r * (i + .5), y - .52, S_ * (i + 1) / n - .02), "#a8693c", "wood", .015)
    [g.rod((a + .1 + r * (i + .5), y - 1.0, S_ * (i + 1) / n), (a + .1 + r * (i + .5), y - 1.0, min(S_ * (i + 1) / n + .8, S_ - .25)), .025, "#fbf5e6", "wood") for i in range(0, n - 2, 2)]; g.on((.9, .4, .8), a + .75, y - 1.35, 0, "#a8693c", "wood", r=.03); g.on((.16, .16, .24), a + .75, y - 1.35, .8, "#5a8ad0", "plastic", r=.05); [g.ball(.08, (a + .75 + q, y - 1.35, 1.1 + w), c, "leaf") for q, w, c in ((-.06, 0, "#ff7a8a"), (.07, .02, "#ffd84a"), (0, .09, "#ffffff"))]
def _empty(g, x, a, b, z, y=D_): boards(g, a, b, 0, y)
ROOMS = dict(living=(_living, "#f0c98a"), kitchen=(_kitchen, "#ffe0a0"), hall=(_hall, "#c8d8b0"), bedroom=(_bedroom, "#8fb0d8"), kids=(_kids, "#a8d8b8"), bath=(_bath, "#bfe4ea"), study=(_study, "#c89a8a"), empty=(_empty, "#e8dcc8"))
def cuthouse(name, cols=2, rooms=None, wall="#d8785a", roof="#4a5a8c", garden=True):
    rooms = rooms or {2: (("living", "kitchen"), ("bedroom", "bath")), 3: (("living", "hall", "kitchen"), ("bedroom", "study", "kids"))}[cols]; cols = len(rooms[0]); W = cols * CW + (cols + 1) * WT; X = middles(cols); T = "#fbf5e6"; hx = next((x for x, r in zip(X, rooms[0]) if r == "hall"), None); top = S_ * len(rooms)
    with Room(name):
        for f, row in enumerate(rooms):
            g = Big(); z = f * S_
            for x, r in zip(X, row):
                fn, c = ROOMS[r]; a, b = x - CW / 2, x + CW / 2; win = r not in ("hall", "kitchen", "study", "bath", "living") and f > 0; fn(g, x, a, b, z)
                g.box((CW, .06, S_ - .2), (x, D_ + .03, (S_ - .2) / 2), c, "block", .004); [g.box((.05, D_, S_ - .2), (q, D_ / 2, (S_ - .2) / 2), shade(c, .93), "block", .004) for q in (a - .02, b + .02)]; g.box((CW, .05, .13), (x, D_ - .02, .065), T, "wood", .015) if r != "hall" else None
                if r in ("living", "kitchen", "empty") and r != "living": pane(g, x - .25, D_, 1.45, .8, .6, lit=.9)
                plainlamp(r if [q for w in rooms for q in w].count(r) == 1 else f"{r}{f}", (x, 1.4, z + S_ - .30), .3, 42, s=(.7, .5))
            [g.box((WT, D_ + .1, S_), (x, D_ / 2, S_ / 2), wall if e else T, "wood", .01) for x, e in ((-W / 2 + WT / 2, 1), (W / 2 - WT / 2, 1), *((p + (CW + WT) / 2, 0) for p in X[:-1]))]; [g.box((WT + .02, .06, S_), (x, -.05, S_ / 2), T, "wood", .02) for x in (-W / 2 + WT / 2, W / 2 - WT / 2, *(p + (CW + WT) / 2 for p in X[:-1]))]; g.box((W, .2, S_), (0, D_ + .16, S_ / 2), wall, "block", .01); g.make("storey").location.z = z
            # the ceiling: with a hole over the stairs
            C = Big(); hole = f == 0 and hx is not None and len(rooms) > 1; full = lambda x0, x1, y0, y1, h=.2, c="#f2ead8": C.box((x1 - x0, y1 - y0, h), ((x0 + x1) / 2, (y0 + y1) / 2, z + S_ - .05 - h / 2), c, "wood", .01)
            if hole: full(-W / 2, hx - CW / 2, 0, D_); full(hx + CW / 2, W / 2, 0, D_); full(hx - CW / 2, hx + CW / 2, 0, D_ - 1.05)
            else: full(-W / 2, W / 2, 0, D_)
            C.box((W + .04, .08, .24), (0, -.06, z + S_ - .12), T, "wood", .02); nokey(C.make("ceiling"))
        # the attic: a roof that looks at us with its open side, made of steps
        g = Big(); hr = 1.7 + .22 * (cols - 2); n = 8; w2 = W / 2 + .45; boards(g, -W / 2 + .1, W / 2 - .1, 0, D_, "#a07848"); R = Big()
        for i in range(n):
            u = w2 / n; [R.box((u * 1.35, D_ + .7, hr / n + .10), (q * (w2 - (i + .5) * u), D_ / 2, top + (i + .5) * hr / n + .06), shade(roof, .92 + .10 * (i % 2)), "block", .03) for q in (-1, 1)]; [R.box((u * 1.35 + .02, .08, hr / n + .12), (q * (w2 - (i + .5) * u), -.38, top + (i + .5) * hr / n + .06), T, "wood", .02) for q in (-1, 1)]; e = w2 - (i + 1) * u; e > .1 and g.box((2 * e + u, .06, hr / n + .02), (0, D_ + .02, (i + .5) * hr / n), "#c8a070", "wood", .004)
        R.box((.55, D_ + .75, .16), (0, D_ / 2, top + hr + .12), shade(roof, .75), "block", .04); R.on((.6, .6, 1.3), W * .27, 2.4, top + hr * .35, "#a5604a", "stone", r=.04); R.on((.74, .74, .16), W * .27, 2.4, top + hr * .35 + 1.3, "#7d4a3a", "stone", r=.03); nokey(R.make("roof"))
        [(g.on((s, s * .8, s * .75), x, y, z, c, "wood", rz=a, r=.02), g.box((s * .16, s * .82, s * .76), (x, y, z + s * .375), shade(c, 1.2), "wood", .01, a and rz_(a))) for x, y, z, s, c, a in ((-W * .20, 2.5, 0, .62, "#b98248", 0), (-W * .20 + .1, 2.5, .47, .46, "#c89458", 0), (-W * .20 + .75, 2.6, 0, .5, "#a8743f", 0), (W * .16, 2.7, 0, .55, "#b98248", 0))]; g.make("attic").location.z = top; plainlamp("attic", (0, 1.5, top + hr - .55), .2, 22, "#ffc070", s=(.22, .22))
        if garden:
            g = Big(); lawn(g, -16, 16, -9, 0, tufts=900, flowers=60, clear=lambda x, y: abs(x) < .8 or y > -.35); [g.on((1.0 - .1 * (i % 2), .62, .05), .06 * (-1) ** i, -.75 - .95 * i, 0, "#b9b3aa", "stone", r=.02, rz=.05 * (-1) ** i) for i in range(8)]; lawn(g, -30, 30, D_ + .1, 26, tufts=700, flowers=40); lawn(g, -30, -W / 2 - .02, 0, D_ + .1, tufts=90); lawn(g, W / 2 + .02, 30, 0, D_ + .1, tufts=90); [fence(g, s * (W / 2 + .3) if s > 0 else -11, 11 if s > 0 else -W / 2 - .3, D_ - .3) for s in (-1, 1)]; [tree(g, *q) for q in ((-W / 2 - 1.9, 5.5, 4.6, "round"), (W / 2 + 2.1, 6.2, 5.4, "round"), (-W / 2 - 6, 9, 6, "pine"), (W / 2 + 6.4, 9.5, 6, "birch"), (-1.5, 11, 7, "round"))]; [bush(g, s * (W / 2 + q), .9, .8) for s in (-1, 1) for q in (.7, 1.6)]; ridge(g, 30, 6, seed=2.); g.make("garden"); sky(7)
def rz_(a): return a
