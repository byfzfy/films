"""Sets, props and the recurring cast of the "Fake Friend vs Real Friend" Shorts.  Imported by pals.py after setup()."""
from storykit import *
import paint, storykit, toonrig
paint.apply(); tn, slab, obj = paint.paint, toonrig.slab, toonrig.obj
from flat2d import Flat
rnd = random.Random(5)
def G(h, k=1): return glow("g" + h + str(k), h, k)
def many(o): return o + [c for q in o for c in q.children]
def at(o, x, y, z): o.location = (x, y, z); return o
def chair(x, y, a, h="#c9783a"):
    M = Matrix.Translation((x, y, 0)) @ Matrix.Rotation(math.radians(a), 4, "Z")
    for size, loc in (((.5, .5, .08), (0, 0, .5)), ((.07, .5, .62), (-.24, 0, .85)), *[((.06, .06, .5), (p, q, .25)) for p in (-.2, .2) for q in (-.2, .2)]): o = slab("ch", size, tn(h), .02); o.matrix_world = M @ Matrix.Translation(loc)

with Set("cafe"):
    S((16, 9, .2), (0, 0, -.1), "#f0e2c4", .72, 0); [S((.96, .96, .01), (-7.5 + i, -3 + j, .006), "#dcc79c", .72, 0) for i in range(16) for j in range(7) if (i + j) % 2]
    S((16, .2, 6), (0, 3.2, 3), "#5fc0a8", .68, 0); S((16, .08, 1.1), (0, 3.08, .55), "#f7f0dc", .75, .02); S((16, .1, .1), (0, 3.06, 1.14), "#ffffff", .8, .015)
    S((3.0, .08, 1.5), (-.9, 3.06, 3.2), "#22413a", .7, .04); text("LUNCH", .5, G("#ffe14a", 1), (-.9, 3.0, 3.6)); text("PIZZA   SOUP   PIE", .2, G("#f4fff4", 1), (-.9, 3.0, 3.05))
    for x in (2.2, 4.6, -4.4): S((1.7, .06, 1.9), (x, 3.08, 3.1), G("#c4ecff", 1), hull=.05); S((.08, .08, 1.9), (x, 3.03, 3.1), "#ffffff", .8, .012)
    S((2.6, .72, .09), (1.15, .25, .74), "#ff9a4a"); [S((.1, .1, .7), (x, y, .35), "#5a6a8a", .6, .015) for x in (.05, 2.25) for y in (.0, .5)]; S((2.6, .4, .1), (1.15, .98, .5), "#4f86d8"); [S((.1, .3, .46), (x, .98, .23), "#5a6a8a", .6, .015) for x in (.1, 2.2)]
    S((3.2, .8, .09), (-3.6, 1.9, .74), "#ff9a4a"); S((3.2, .8, .09), (4.6, 2.1, .74), "#ff9a4a")
with Set("hall"):
    S((18, 8, .2), (0, 0, -.1), "#d8cfe8", .7, 0); [S((.96, .96, .01), (-8.5 + i, -3 + j, .006), "#bfb2d8", .7, 0) for i in range(18) for j in range(6) if (i + j) % 2]
    S((18, .2, 6), (0, 2.6, 3), "#ffd58a", .72, 0); S((18, .1, .4), (0, 2.46, 3.0), "#fff4dc", .8, .02)
    for i in range(19):
        x = -8.6 + i * .94; c = ["#5a7ae0", "#6a8af0"][i % 2]; S((.88, .5, 2.6), (x, 2.22, 1.3), c); [S((.5, .03, .04), (x, 1.96, z), "#34489c", .6, 0) for z in (2.25, 2.12, 2.0)]; S((.06, .06, .22), (x + .28, 1.94, 1.35), "#ffe08a", .7, .01)
    S((1.5, .04, 1.0), (-1.9, 2.44, 3.9), "#ff7a8a", .8, .025); S((1.3, .04, .95), (1.6, 2.44, 3.9), "#6ad0a0", .8, .025); text("BE KIND", .26, G("#ffffff", 1), (-1.9, 2.4, 3.9))
with Set("room"):
    S((14, 8, .2), (0, 0, -.1), "#9a5a4a", .62, 0); [S((.03, 8, .01), (-6.5 + i, 0, .006), "#7e4638", .62, 0) for i in range(14)]; S((14, .2, 6), (0, 2.6, 3), "#6a5ab8", .62, 0); S((14, .06, .9), (0, 2.48, .45), "#8a7ad0", .65, .02)
    S((1.9, .06, 1.6), (-1.3, 2.47, 2.7), G("#1c2656", 1), hull=0); [S(a[:3], (a[3], 2.42, a[4]), "#fff4e4", .75, .02) for a in ((2.1, .12, .12, -1.3, 3.55), (2.1, .12, .12, -1.3, 1.85), (.12, .12, 1.8, -2.3, 2.7), (.12, .12, 1.8, -.3, 2.7), (.07, .1, 1.7, -1.3, 2.7))]
    S((2.0, .85, .1), (0, .1, .74), "#e8a85a"); [S((.1, .1, .7), (x, y, .35), "#a86a3c", .6, .02) for x in (-.85, .85) for y in (-.2, .4)]
    chair(0, .95, -90); chair(1.35, .15, 180); chair(-1.35, .15, 0); chair(1.05, 1.15, -120); chair(-1.05, 1.15, -60)
    for i in range(11): o = cone("fl", .17, .3, tn(["#ffd34a", "#4fc3e8", "#ff6fa8", "#7ed06a"][i % 4], .75), .014); at(o, -2.6 + i * .52, 2.35, 4.25 - .3 * math.sin((i % 5) / 5 * PI)); o.rotation_mode = "XYZ"; o.rotation_euler = (PI, 0, 0)
    for x, z, h in ((1.5, 3.0, "#ff5a6a"), (1.95, 3.4, "#ffd34a"), (2.3, 2.9, "#4fc3e8")): at(ball("bal", .28, tn(h, .65), .024, scale=(1, 1, 1.2)), x, 2.0, z); rod((x, 2.0, z - .3), (1.9, 2.0, .9), .009, "#ffffff", .005)
HATS = [cone("ht", .13, .3, tn(h, .75), .014) for h in ("#ff6fa8", "#4fc3e8", "#7ed06a", "#ffd34a", "#ff6fa8")]  # four wait on the empty chairs, the last one is yours
with Set("door"):
    S((14, 8, .2), (0, 0, -.1), "#9a5a4a", .62, 0); S((6, .2, 6), (-4.0, 1.4, 3), "#6a5ab8", .62, 0); S((6, .2, 6), (4.0, 1.4, 3), "#6a5ab8", .62, 0); S((2.0, .2, 3), (0, 1.4, 4.25), "#6a5ab8", .62, 0); [S((.14, .3, 2.85), (x, 1.38, 1.42), "#fff4e4", .75, .025) for x in (-.98, .98)]; S((2.1, .3, .14), (0, 1.38, 2.85), "#fff4e4", .75, .025)
    S((9, .1, 7), (0, 6, 3), G("#1a2450", 1), hull=0); S((9, 5, .1), (0, 4.0, -.06), "#4a5890", .6, 0); at(ball("lp", .2, G("#ffdf9a", 1.4), .015), 1.0, 4.6, 3.3); rod((1.0, 4.6, 0), (1.0, 4.6, 3.2), .05, "#2a2a44"); S((1.3, .8, .03), (0, .6, .02), "#4fae8a", .7, .02); S((1.0, .04, .7), (1.9, 1.27, 2.4), "#ffd34a", .8, .025)
DOOR = many([slab("dr", (1.82, .1, 2.78), tn("#ff7a5a"), .03), ball("kb", .07, tn("#ffd34a"), .014)])
with Set("club"):
    S((14, 8, .2), (0, 0, -.1), "#3a1f5a", .6, 0); [S((.96, .96, .012), (-6.5 + i, -3 + j, .008), G(["#8a2ad0", "#2a5ad8", "#d02a8a"][(i * 2 + j) % 3], .8), hull=0) for i in range(14) for j in range(6) if (i + j) % 2]; S((14, .2, 6), (0, 2.6, 3), "#4a2a78", .55, 0)
    at(ball("disco", .42, G("#e8f0ff", 1.1), .03), 0, 1.4, 3.9); rod((0, 1.4, 4.2), (0, 1.4, 6), .02, "#1a1030"); [at(ball("lt", .12, G(["#ff5a9a", "#5ad8ff", "#ffe14a", "#8aff8a"][i % 4], 1.3), .01), -2.6 + i * .58, 2.4, 3.5 + .2 * (i % 2)) for i in range(10)]; S((1.6, .7, 1.3), (-2.0, 2.0, .65), "#20123a", .6, .03)
# ---- props
TRAY = [slab("ty", (.62, .42, .05), tn("#4f86d8"), .018)]; FOOD = [ball("ap", .09, tn("#e2382f"), .014), slab("mk", (.11, .11, .19), tn("#ffffff", .8), .014), ball("pd", .1, tn("#ffd98a"), .014, scale=(1.2, 1, .6)), slab("ck", (.16, .12, .05), tn("#b8763a"), .012)]; SPL = [cyl(.2, .012, "#ffd98a", .012, .22), cyl(.13, .012, "#e2382f", .012, .15)]
def half(): return [slab("br", (.17, .2, .045), tn("#f0c078", .7), .013), slab("lt", (.18, .215, .03), tn("#6fcf4a", .7), .006), slab("b2", (.17, .2, .045), tn("#f0c078", .7), .013)]
SWA, SWB = half(), half(); BAG = [ball("bg", .26, tn("#3a3f5a"), .024, scale=(1, .7, 1.05)), slab("bp", (.3, .06, .22), tn("#5a6088"), .015)]
NOTE = [slab("nt", (.012, .36, .3), tn("#fff48a", .85), .012)]; NTX = [text(a, .115, G("#2a1a30", 1), align="CENTER") for a in ("KICK", "ME")]
CAKE = [cyl(.34, .24, "#ffd9e6"), cyl(.355, .07, "#ff7aa8")] + [cyl(.018, .15, ["#ffe14a", "#8aff9a", "#7ad0ff"][i % 3], .007) for i in range(5)]; CFL = [ball("cf", .028, glow("cf", "#ffc24a", 1.7), 0, scale=(1, 1, 1.9), sub=2) for _ in range(5)]
FLAT = [cyl(.36, .07, "#8a5a3c", .016, .3), cyl(.33, .035, "#fff0f6", .012, .28), ball("ch", .05, tn("#e2382f"), .01)]; BOX = [slab("bx", (.62, .62, .06), tn("#ffffff", .8), .016)]
PHN = [slab("ph", (.035, .17, .32), tn("#22242e"), .015), slab("phs", (.014, .135, .265), glow("phs", "#a8dcff", 1.15), 0)]
NOSE = [ball("ns", .07, tn("#fff4fa", .85), .01, scale=(.8, 1.1, .9)) for _ in "ab"]; RAIN = [rod((0, 0, 0), (0, 0, 1), .009, G("#a8c8ff", .9), 0) for _ in range(46)]; DRIP = [ball("dp", .028, G("#a8d8ff", 1), 0, sub=1, scale=(.8, .8, 1.5)) for _ in range(10)]
PROPS = dict(tray=many(TRAY) + many(FOOD), splat=many(SPL), swa=many(SWA), swb=many(SWB), bag=many(BAG), note=many(NOTE) + NTX, cake=many(CAKE) + CFL, flat=many(FLAT) + many(BOX), phone=many(PHN), nose=many(NOSE), rain=RAIN, drip=DRIP, door=DOOR, hats=many(HATS[:4]), hat=many(HATS[4:]))
for o in CFL + RAIN + DRIP: o.visible_shadow = False
# ---- the three friends (same three as in the falling floor Short) and two classmates
CAST = {"you": (Flat("you", "#2f7bff", "#26365e", "#f6c9a2", "#4a2c1a", "neat", trim="#ffffff", off=34), .92), "fake": (Flat("fake", "#ff6a3c", "#2a2f4a", "#f3c59c", "#e0ab48", "capx", trim="#fff4e0", cap="#d8432a", off=50), 1.02), "real": (Flat("real", "#4fbf7a", "#3a4a5a", "#ecbb92", "#6b3d1c", "bun", shoe="#ffe27a", off=61), .9),
 "k1": (Flat("k1", "#ffd23c", "#3a5a8a", "#cf966c", "#1c1216", "messy", shoe="#ff5a4a", off=5), .9), "k3": (Flat("k3", "#c06af0", "#3a3a5a", "#94613f", "#1c1216", "flat", off=17), .92)}
