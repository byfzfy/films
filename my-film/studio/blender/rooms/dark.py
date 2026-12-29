"""Dark places where light tells the story: presentation studio, laboratory, underground, graph space."""
from rooms.kit import *
from rooms.kit import np, bmesh, cinema
def studio(name="studio", wallh="#4b463a", board=True, foreground=True):
    """dark presentation stage with one hanging lamp. Our own place: brick wall, round floor of rays, chalk board on wheels. Look: dark. Lamps: lamp, board, wall (soft light on the bricks)."""
    with Room(name):
        planks(-3.6, 3.6, -5.5, 2.5, "#4a2e1e", .24, .42); S((7.4, .16, 3.5), (0, 2.6, 1.75), brick(wallh, dark(wallh, .8)), hull=0); [S((.16, 8, 3.5), (g * 3.65, -1.5, 1.75), brick(wallh, dark(wallh, .8), side=True), hull=0) for g in (-1, 1)]; S((7.4, .10, .85), (0, 2.5, .42), wood("#3a2a20", .5), hull=0); S((7.4, .13, .05), (0, 2.48, .87), wood("#5c4430", .4), hull=.006); [S((.05, .12, .8), (x, 2.47, .42), wood("#2c1f18"), hull=0) for x in (-3, -2, -1, 0, 1, 2, 3)]; ceiling(-3.7, 3.7, -5.5, 2.7, 3.45, "#0c0a10"); [S((.2, 8, .22), (x, -1.5, 3.34), wood("#22160f"), hull=0) for x in (-2.4, -.8, .8, 2.4)]
        sunfloor(0, .15, 1.75); hang(0, .75, 2.42, end=.75)
        if board:
            [S((.05, .05, 1.9), (1.35 + g * .72, 1.95, 1.0), wood("#6a4a30"), hull=.010) for g in (-1, 1)]; S((1.36, .05, .95), (1.35, 1.93, 1.36), shiny("#1f3a34", .6, .10), hull=.012); [S((1.44, .07, .05), (1.35, 1.92, z), wood("#6a4a30"), hull=.008) for z in (.88, 1.86)]; [rot(at(cyl(.06, .04, "#15141b", .006), 1.35 + g * .72, 1.95, .06), PI / 2) for g in (-1, 1)]
            c = G("#d8e0d0", .62); rod((.85, 1.895, 1.05), (.85, 1.895, 1.68), .006, c, 0); rod((.85, 1.895, 1.05), (1.75, 1.895, 1.05), .006, c, 0); [rod((.88 + i * .14, 1.895, 1.10 + .5 * (i / 6) ** 1.8), (.88 + (i + 1) * .14, 1.895, 1.10 + .5 * ((i + 1) / 6) ** 1.8), .007, G("#ffd070", .8), 0) for i in range(6)]; lamp("board", "AREA", (1.35, 1.5, 2.2), 2.5, "#ffd8a0", size=.9, tgt=(1.35, 1.95, 1.3))
        [S((.45, .36, .5), (-1.7, 1.95, .25), wood("#5a3c26"), hull=.012), S((.36, .3, .34), (-1.62, 1.95, .67), wood("#6e4c30"), hull=.012)]; at(ball("globe", .19, shiny("#4a8a9a", .25), .010), -1.62, 1.9, 1.06); shelf(-1.9, 2.52, 1.72, 1.2, 12); picture(-.55, 2.52, 1.75, .5, .62, "#5a3a34", "#e0a050")
        if foreground: front(chair(-1.5, -1.35, .8, "#5a3c26")); front(boxes_(1.62, -1.5))
        lamp("wall", "AREA", (0, .9, 2.9), 48, "#d8a878", size=4.2, tgt=(0, 2.6, 1.5)); air(cinema.haze(2.2, "#6a5a48", .05, (-3.5, 3.5), (0, 3)))
def boxes_(x, y): return [S((.46, .42, .36), (x, y, .18), wood("#4e3422"), hull=.012), S((.38, .34, .30), (x + .04, y, .51), wood("#5e4028"), hull=.012)]
def lab(name="lab", glow_="#5ae0d0"):
    """old laboratory: long bench with glass, rows of bottles, a round machine that wakes up. Looks: dark, xray. Lamps: lamp, back, machine. Part: machine 0..1 (turns)"""
    with Room(name):
        tiles(-3.6, 3.6, -5, 3, "#4a4238", "#3a332c", .5, .3); S((7.4, .16, 3.4), (0, 3.1, 1.7), concrete("#4a3a30", .7), hull=0); [S((.16, 8.2, 3.4), (g * 3.65, -1, 1.7), concrete("#40322a", .7), hull=0) for g in (-1, 1)]; ceiling(-3.7, 3.7, -5, 3.2, 3.4, "#140d0a"); [S((7.3, .2, .2), (0, y, 3.28), wood("#2a1810"), hull=0) for y in (-1, .4, 1.8, 3)]
        S((4.4, .62, .07), (-1.0, 2.55, .92), wood("#7a4e30", .3), hull=.012); [S((.7, .5, .84), (x, 2.6, .43), wood("#4e301e"), hull=.012) for x in (-2.8, -1.6, -.4, .8)]; bottles(-2.9, .9, 2.5, .955, 13); [(S((3.9, .22, .04), (-1.0, 2.95, z), wood("#5e3c26"), hull=.008), bottles(-2.8, .8, 2.92, z + .02, 17)) for z in (1.5, 1.95, 2.4)]
        x, z = 2.05, 1.35; rot(at(cyl(.78, .3, metal("#5a4a3c", .35), .018, seg=44), x, 2.75, z), PI / 2); gl = rot(at(cyl(.55, .05, G(glow_, 1.3), 0, seg=40), x, 2.60, z), PI / 2); lamp("machine", "POINT", (x, 2.1, z), 34, glow_, [gl], size=.4, on=glow_, k=1.3, off="#122826"); ring = [rot(at(cyl(.045, .08, metal("#d8a860"), .005, seg=12), x + math.cos(a) * .66, 2.58, z + math.sin(a) * .66), PI / 2) for a in np.linspace(0, 2 * PI, 12, endpoint=False)]; ring += [S((1.02, .03, .07), (x, 2.56, z), metal("#8a6a48"), hull=.006), S((.07, .03, 1.02), (x, 2.56, z), metal("#8a6a48"), hull=.006)]; R0 = [q.matrix_basis.copy() for q in ring]
        def turn(v):
            M = TR((x, 0, z)) @ Matrix.Rotation(v * 2 * PI, 4, "Y") @ TR((-x, 0, -z))
            for q, m in zip(ring, R0): q.matrix_basis = M @ m
        part("machine", ring, turn); S((1.2, .6, .5), (x, 2.75, .25), metal("#4a3c32", .4), hull=.014); [rod((x + g * .3, 2.8, z + .7), (x + g * .3, 2.8, 3.4), .06, metal("#6a5644"), .008) for g in (-1, 1)]
        hang(0, .7, 2.45, wide=2.2, end=.8, e=300); bs = [at(ball("sb", .04, G("#ffd890", 1.5), 0), q, 2.2, 2.75) for q in (-2.4, -.9, 1.1)]; [rod((q, 2.2, 2.78), (q, 2.2, 3.4), .006, "#0c0a10", 0) for q in (-2.4, -.9, 1.1)]; lamp("back", "AREA", (-.8, 1.9, 2.7), 60, "#ffb060", bs, size=2.6, tgt=(-.8, 2.9, 1.2)); front(table_(-1.75, -1.6)); air(cinema.haze(2.0, "#c07a40", .06, (-3.5, 3.5), (0, 3)))
def table_(x, y): o = [S((.9, .5, .05), (x, y, .78), wood("#5e3c26"), hull=.012)] + [S((.05, .05, .76), (x + a * .38, y + b * .2, .38), wood("#5e3c26"), hull=.008) for a in (-1, 1) for b in (-1, 1)]; o += [at(cyl(.07, .2, shiny("#e0a050", .12, .04, spec=.9), .006, seg=18), x + .22, y, .91), at(cyl(.05, .28, shiny("#6ad0b0", .12, .04, spec=.9), .006, seg=18), x + .02, y, .95)]; return o
def underground(name="underground"):
    """mine tunnel that goes into the dark: beams, rails, lanterns, glowing stones. Look: under. Lamps: lantern, mid, far, crystals, fill"""
    with Room(name):
        S((6, 16, .1), (0, 3, -.05), concrete("#3a2f34", .8), hull=0); C = ("#5a4a50", "#4c4048", "#665058")
        for j in range(9):
            y = -3.2 + j * 1.45
            for a in np.linspace(.12, PI - .12, 9): r = 2.15 + rnd.uniform(-.1, .14); rock(math.cos(a) * r, y + rnd.uniform(-.2, .2), math.sin(a) * 2.6 + .1, rnd.uniform(.62, .82), rnd.choice(C), .9)
        for y in (-1.6, .9, 3.4, 5.9, 8.4): [S((.17, .17, 2.3), (g * 1.32, y, 1.15), wood("#7a5232"), hull=.014, rot=(0, -g * .06, 0)) for g in (-1, 1)]; S((3.0, .19, .19), (0, y, 2.33), wood("#6a4428"), hull=.014)
        [S((.05, 15, .06), (g * .34 - .1, 3, .07), metal("#8a7a78", .3), hull=.006) for g in (-1, 1)]; [S((1.0, .15, .04), (-.1, -3.5 + i * .6, .03), wood("#4e3424"), hull=.006, rot=(0, 0, rnd.uniform(-.04, .04))) for i in range(24)]; [rock(rnd.choice((-1, 1)) * rnd.uniform(.9, 1.4), rnd.uniform(-1, 7), .05, rnd.uniform(.08, .2), "#5a4a50") for i in range(16)]
        gl = []
        for x, y in ((1.08, .82), (-1.08, 3.3), (1.08, 5.8)): S((.13, .13, .02), (x, y, 1.78), "#2a2230", hull=.006); S((.13, .13, .03), (x, y, 1.52), "#2a2230", hull=.006); gl.append(S((.09, .09, .20), (x, y, 1.65), G("#ffc060", 1.7), hull=0)); rod((x, y, 1.8), (x, y, 2.24), .008, "#1a1420", 0)
        lamp("lantern", "POINT", (.9, .3, 1.62), 95, "#ffa850", gl[:1], size=.12, flick=.07); lamp("mid", "POINT", (-.9, 2.8, 1.62), 60, "#ffa850", gl[1:2], size=.12, flick=.07); lamp("far", "POINT", (.8, 5.4, 1.62), 70, "#ff9a48", gl[2:], size=.12, flick=.07); cs = []
        for x, y, h in ((-1.28, 1.35, .42), (-1.12, 1.55, .28), (-1.42, 1.62, .32), (1.3, 3.7, .4)): o = cone("cry", .07, h, G("#8a6aff", 1.2), .008); cs.append(rot(at(o, x, y, h / 2), 0, rnd.uniform(-.3, .3), 0))
        lamp("fill", "AREA", (0, -2.2, 2.0), 75, "#a87ad0", size=2.6, tgt=(0, 3, .8)); lamp("crystals", "POINT", (-1.0, 1.1, .4), 14, "#8a6aff", cs, size=.15, on="#8a6aff", k=1.2, off="#1c1630", flick=.01); front([rock(-1.5, -2.0, .2, .5, "#3a3038"), rock(1.62, -2.2, .1, .42, "#3a3038")]); [air(cinema.haze(y, "#a8683c", a, (-2.4, 2.4), (0, 2.8))) for y, a in ((4.4, .16), (7.6, .30))]
def graph(name="graph", bars=3, cols=("#4ad0c0", "#ffc04a", "#ff6a5a", "#a88aff", "#6ab0ff")):
    """black space with a shining grid floor: the idea itself becomes the place. Looks: dark, xray. Lamp: top. Parts: bar0, bar1, ... 0..1 (they grow out of the ground), line 0..1 (a curve that draws itself)"""
    with Room(name):
        S((24, 24, .1), (0, 5, -.055), shiny("#0b0d18", .18, .05, spec=.7), hull=0); g = G("#2a5a8a", .55); [S((.012, 22, .003), (x, 5, .0), g, hull=0) for x in np.arange(-8, 8.1, .8)]; [S((18, .012, .003), (0, y, .0), g, hull=0) for y in np.arange(-5, 15, .8)]
        w = min(.62, 2.6 / bars * .62); B = []
        for i in range(bars): x = (i - (bars - 1) / 2) * w * 1.6; c = cols[i % len(cols)]; b = S((w, w * .8, 2.2), (x, 1.9, 1.1), shiny(c, .3, .04), hull=.014); e = S((w * 1.03, w * .83, .03), (x, 1.9, 2.21), G(c, 1.5), hull=0); part(f"bar{i}", [b, e], (lambda b, e: lambda v: (setattr(b, "scale", (1, 1, max(v, .001))), setattr(b.location, "z", 1.1 * v), setattr(e.location, "z", 2.2 * v + .012)))(b, e))
        P_ = [(-1.5 + 3 * u, 2.6, .35 + 2.0 * (u ** 2.2)) for u in np.linspace(0, 1, 25)]; sg = [rod(a, b, .018, G("#ffffff", 1.2), 0) for a, b in zip(P_, P_[1:])]; part("line", sg, lambda v: [setattr(o, "hide_render", (i + .5) / len(sg) > v) for i, o in enumerate(sg)])
        lamp("top", "SPOT", (0, -.6, 3.6), 260, "#d8e8ff", size=.4, spot=80, blend_=1., tgt=(0, .8, 0)); air(cinema.haze(6, "#2a5a8a", .20, (-9, 9), (0, 2.4)))
