"""Sets, props and cast for "What If Every Lie Made You One Year Older?".  Imported by story.py after setup()."""
from storykit import *
rnd = random.Random(11)
def G(h, k=1): return glow("g" + h + str(k), h, k)
def many(objs): return objs + [c for o in objs for c in o.children]
def at(o, x, y, z): o.location = (x, y, z); return o

with Set("kitchen"):
    S((30, 8, .2), (0, 0, -.1), "#e0a878", .65, 0); [S((.03, 8, .01), (-14.5 + i, 0, .006), "#c48a5c", .65, 0) for i in range(30)]
    S((30, .2, 5), (0, 2.6, 2.5), "#f58f7c", .7, 0); S((1.2, .1, 2.4), (6.2, 2.45, 1.2), "#a85f3a"); S((1.3, .04, 1.0), (8.4, 2.46, 2.6), "#ffd97a", .75, .025); S((30, .06, 1.0), (0, 2.48, .5), "#fff1dc", .75, .02)
    [S((.35, .02, .35), (-6.6 + i * .9, 2.49, 1.6 + (i % 2) * .9 + (i % 3) * .7), "#ffb09a", .75, 0) for i in range(15)]
    S((4.2, .9, .95), (-4.2, 2.05, .47), "#3f7f6a"); S((4.4, 1.0, .1), (-4.2, 2.0, 1.0), "#fff6e4"); [S((1.2, .04, .7), (-5.6 + i * 1.35, 1.58, .46), "#549a82", .6, .02) for i in range(3)]
    S((1.6, .7, .9), (-5.0, 2.15, 3.1), "#3f7f6a"); S((1.3, 1.1, 2.6), (3.6, 1.95, 1.3), "#7fc6d8"); S((.06, .08, .8), (3.1, 1.35, 1.8), "#e8f6fa", .6, .015)
    KWIN = glow("kwin", "#bfe4ff", 1); S((2.3, .06, 1.6), (.6, 2.47, 2.75), KWIN, hull=0)
    [S(a[:3], (a[3], 2.42, a[4]), "#ffffff", .75, .02) for a in ((2.5, .12, .12, .6, 3.6), (2.5, .12, .12, .6, 1.9), (.12, .12, 1.8, -.6, 2.75), (.12, .12, 1.8, 1.8, 2.75), (.07, .1, 1.7, .6, 2.75))]
    S((2.5, 1.2, .1), (0, -.1, .74), "#a85f3a"); [S((.12, .12, .7), (x, y, .35), "#7e4428", .6, .02) for x in (-1.1, 1.1) for y in (-.55, .35)]
    at(ball("lamp", .24, G("#ffe6a8", 1.1), .02), 0, .3, 3.7); rod((0, .3, 3.8), (0, .3, 5), .015, "#3a2a2a")
with Set("party"):
    for i in range(13):
        o = cone("fl", .2, .34, tn(["#ffd34a", "#4fc3e8", "#ff6fa8", "#7ed06a"][i % 4], .7), .015); at(o, -4.5 + i * .75, 2.3, 4.05 - .35 * math.sin((i % 6) / 6 * PI)); o.rotation_mode = "XYZ"; o.rotation_euler = (PI, 0, 0)
    for x, z, h in ((-2.6, 3.0, "#ff5a6a"), (-2.1, 3.4, "#ffd34a"), (2.6, 3.2, "#4fc3e8"), (2.2, 2.8, "#8a6aff")):
        at(ball("bal", .3, tn(h, .6), .025, scale=(1, 1, 1.2)), x, 1.6, z); rod((x, 1.6, z - .3), (x, 1.6, z - 1.6), .01, "#ffffff", .006)
with Set("bed"):
    S((30, 8, .2), (0, 0, -.1), "#8a6a5a", .6, 0); S((30, .2, 5), (0, 2.6, 2.5), "#2f8f96", .6, 0); S((4.4, 2.8, .02), (0, -.6, .02), "#ffb43c", .7, .02); S((3.7, 2.1, .03), (0, -.6, .025), "#fff0d0", .7, 0)
    S((3.0, 1.6, .5), (-4.0, 1.5, .3), "#e8dcc8"); S((2.9, 1.5, .28), (-4.0, 1.5, .68), "#ffffff", .75); S((2.0, 1.55, .32), (-3.5, 1.5, .72), "#ff7a4a"); S((.6, 1.0, .25), (-5.1, 1.5, .95), "#fff8e8", .75)
    BWIN = glow("bwin", "#22306e", 1); S((1.9, .06, 1.7), (-1.0, 2.47, 2.7), BWIN, hull=0)
    [S(a[:3], (a[3], 2.42, a[4]), "#eaf6f6", .75, .02) for a in ((2.1, .12, .12, -1.0, 3.6), (2.1, .12, .12, -1.0, 1.8), (.12, .12, 1.9, -2.0, 2.7), (.12, .12, 1.9, 0, 2.7), (.07, .1, 1.8, -1.0, 2.7))]
    S((2.0, .9, .1), (2.6, 1.6, 1.0), "#c98a52"); [S((.1, .1, .95), (x, 1.6, .47), "#a06a3c", .6, .02) for x in (1.75, 3.45)]
    at(ball("dl", .2, G("#ffd98a", 1.2), .02), 3.3, 1.75, 1.5); rod((3.3, 1.75, 1.05), (3.3, 1.75, 1.4), .03, "#3a3a4a")
    S((1.2, .03, .9), (2.4, 2.46, 2.8), "#ffd34a", .8, .02); S((.8, .03, 1.0), (3.9, 2.46, 2.9), "#ff6f8a", .8, .02); S((.62, .3, .34), (2.15, 1.45, 1.22), "#22242e", .6, .025); S((.54, .02, .26), (2.15, 1.29, 1.22), G("#1a0f18", 1), hull=0)
CLK = {k: text(k, .19, glow("clk", "#ff6a4a", 1.5), (2.15, 1.27, 1.22)) for k in ("4:59", "5:01")}
with Set("mirror"):  # we look out of the mirror: a gold frame right in front of the lens
    MF = [slab("mf", s_, tn("#d9a441", .6), .012) for s_ in ((1.24, .05, .09), (1.24, .05, .09), (.09, .05, .72), (.09, .05, .72))]
with Set("gym"):
    S((26, 9, .2), (0, 0, -.1), "#e8a85a", .7, 0); [S((26, .05, .01), (0, -3 + i * 1.1, .006), "#cf8f42", .7, 0) for i in range(6)]; S((26, .08, .012), (0, -1.6, .008), "#ffffff", .8, 0)
    S((26, .2, 6), (0, 3.4, 3), "#5a78d8", .65, 0); S((26, .12, 1.7), (0, 3.25, .85), "#2f4aa8", .6, .02); [S((.04, .14, 1.7), (-12 + i * 1.6, 3.24, .85), "#243a88", .6, 0) for i in range(16)]
    S((3.4, .04, 1.1), (-3, 3.24, 4.2), "#ffd34a", .8, .02); [S((1.5, .05, .9), (3.5 + i * 3, 3.26, 4.6), G("#d8f0ff", 1), hull=.03) for i in range(3)]; text("HOME", .5, G("#2f4aa8", 1), (-3, 3.18, 4.2))
    S((.12, 1.7, 1.15), (4.5, 0, 3.35), "#ffffff", .75); rod((4.9, 0, 0), (4.9, 0, 3.3), .09, "#3a3a4a"); S((.04, .6, .45), (4.42, 0, 3.15), "#ff6a4a", .7, .01)
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=False, segments=24, radius1=.3, radius2=.3, depth=.05); at(obj("ring", bm, tn("#ff5a2a"), .02), 4.1, 0, 2.95)
    [rod((4.1 + .28 * math.cos(a), .28 * math.sin(a), 2.93), (4.1 + .18 * math.cos(a + .3), .18 * math.sin(a + .3), 2.5), .012, "#ffffff", .006) for a in [i * PI / 5 for i in range(10)]]
BB = ball("bb", .19, tn("#ff8a2e"), .024)
with Set("class"):
    S((16, 9, .2), (0, 0, -.1), "#d8c8a8", .7, 0); S((16, .2, 5.4), (0, 3, 2.7), "#ffe2a0", .75, 0); S((6.4, .12, 2.3), (0, 2.85, 2.95), "#a8703c"); S((6.1, .04, 2.0), (0, 2.77, 2.95), "#2f6a50", .7, 0)
    W1, W2 = G("#f4fff4", 1), G("#ffe14a", 1); text("LIES TODAY", .5, W1, (-1.3, 2.72, 3.45)); text("I  I", .8, W2, (-1.3, 2.72, 2.6)); text("AVERAGE", .32, W1, (1.75, 2.72, 3.4)); text("2 a day", .62, W2, (1.75, 2.72, 2.7))
    for x in (-2.1, 0, 2.1):
        S((1.2, .7, .08), (x, -.55, .78), "#e8a85a"); [S((.07, .07, .75), (x + a, -.55, .37), "#6d7b8a", .6, .012) for a in (-.5, .5)]; S((.4, .5, .5), (x, .35, .26), "#4f7fc8"); S((.34, .26, .03), (x, -.55, .84), "#ffffff", .8, .012)
with Set("split"):
    S((8, 7, .2), (-4.07, 0, -.1), "#4a3a6a", .6, 0); S((8, 7, .2), (4.07, 0, -.1), "#d8965a", .65, 0); S((8, .2, 5), (-4.07, 1.8, 2.5), "#3a3f86", .6, 0); S((8, .2, 5), (4.07, 1.8, 2.5), "#ffc870", .75, 0)
    S((.14, 1.4, 5), (0, 1.0, 2.5), "#efe2d0", .7, .025); S((.1, .8, 2.6), (0, -.1, 1.3), "#9a5f3c", .6, .03); S((.14, .8, 2.4), (0, -.1, 3.8), "#efe2d0", .7, .025); [at(ball("kb", .07, tn("#ffd34a"), .015), x, -.36, 1.15) for x in (-.12, .12)]
    S((1.0, .04, .8), (2.4, 1.68, 2.5), "#ff7a8a", .75, .025); S((.7, .04, .9), (3.8, 1.68, 2.6), "#5fb8d8", .75, .025); S((1.6, .05, 1.3), (-2.6, 1.68, 2.6), G("#22307a", 1), hull=.04); at(ball("ld", .2, G("#ffe6a8", 1.15), .02), 2.6, .6, 3.9)
with Set("void"): S((60, 60, .2), (0, 10, -.1), "#2a1f4e", .6, 0)
BLK = [slab("bk", (.86, .8, .46), tn(["#ff6a5a", "#ffb43c", "#5fb8ff", "#8ad06a", "#c88aff"][i % 5]), .03) for i in range(9)]; BLT = [text("LIE", .32, G("#fffaf0", 1)) for _ in range(9)]
INKT = G("#1a1630", 1)
with Set("phone"):
    S((40, .1, 40), (0, 3, 0), G("#1a1438", 1), hull=0); [at(ball("bk", rnd.uniform(.15, .5), G(["#3a2a78", "#5a3a98", "#2a3a88"][i % 3], 1), 0, sub=2), rnd.uniform(-6, 6), 2.8, rnd.uniform(-3, 4)) for i in range(24)]
    S((2.5, .24, 4.7), (0, 0, 0), "#22242e", .6, .05); S((2.24, .02, 4.3), (0, -.13, 0), G("#f4f6ff", .98), hull=0); S((.6, .03, .1), (0, -.15, 2.02), "#22242e", .6, 0)
with Set("ph_party"):
    S((2.0, .02, 1.5), (0, -.15, .75), G("#4a1f8a", 1), hull=0); [at(ball("dz", .05 + .025 * (i % 3), G(["#ffe14a", "#ff5a9a", "#5ad8ff", "#8aff8a"][i % 4], 1.1), 0, sub=2), -.85 + (i * .37) % 1.7, -.17, .85 + (i * .23) % .6) for i in range(16)]
    for i in range(5): S((.2, .02, .42), (-.7 + i * .35, -.17, .24), G("#1a0a3a", 1), hull=0); at(ball("hd", .12, G("#1a0a3a", 1), 0, sub=2), -.7 + i * .35, -.17, .55)
    text("BEST NIGHT EVER!", .235, INKT, (0, -.16, -.3)); at(ball("av", .13, tn("#e2382f"), .012), -.9, -.2, 1.68); text("you", .17, INKT, (-.55, -.16, 1.68))
with Set("ph_truth"): at(ball("av", .13, tn("#e2382f"), .012), -.9, -.2, 1.45); text("you", .17, INKT, (-.55, -.16, 1.45)); text("There was\nno party.\nI was hiding.", .32, INKT, (0, -.16, .45))
with Set("ph_mom"):
    text("MOM", .24, INKT, (0, -.16, 1.65)); S((2.0, .03, .02), (0, -.15, 1.45), G("#c8cce0", 1), hull=0); S((1.95, .03, .95), (0, -.15, .8), G("#7ad08a", 1), hull=.02); text("Thanks for\npicking up Mia!", .235, INKT, (0, -.19, .8))
    S((1.95, .03, .55), (0, -.15, -.15), G("#7ad08a", 1), hull=.02); text("I'm stuck at work", .215, INKT, (0, -.19, -.15))
SEEN = [ball("ht", .15, glow("ht", "#ff4a5a", 1.1), .02), text("0", .5, INKT, (.25, -.16, -1.0)), text("BELIEVE IT", .19, INKT, (0, -.16, -1.45))]
def house(x, y, h, roof):
    S((4.4, 3, 3), (x, y, 1.5), h, .5); S((4.9, 3.6, .3), (x, y, 3.05), roof, .55); [S((4.5 - i * 1.05, 3.2 - i * .5, .42), (x, y, 3.35 + i * .4), "#e6eeff", .7, .025) for i in range(4)]
    for a in (-1.3, 1.3): S((.95, .06, .95), (x + a, y - 1.52, 1.7), G("#ffcf6a", 1.15), hull=.045); S((.05, .08, .95), (x + a, y - 1.55, 1.7), "#5a3a4a", .6, 0)
    S((.8, .08, 1.7), (x, y - 1.52, .85), "#8a3a3a", .6); [at(ball("xl", .055, G(["#ff5a4a", "#ffe14a", "#5affa0", "#5ab8ff"][i % 4], 1.4), 0, sub=1), x - 2.2 + i * .44, y - 1.75, 2.95 - .12 * (i % 2)) for i in range(11)]
with Set("street"):
    S((140, 60, .2), (-20, 20, -.1), "#b8c8f4", .62, 0); S((140, 3.4, .03), (-20, -3.9, .01), "#6d7aa8", .6, 0); [S((1.5, .16, .01), (-60 + i * 3.2, -3.9, .03), "#e8ecff", .8, 0) for i in range(26)]; S((140, .3, .14), (-20, -2.1, .05), "#8f9cc8", .65, .02)
    for i, (h, rf) in enumerate([("#6a5aa8", "#4a3a7a"), ("#4a7aa8", "#2f4f78"), ("#a85a6a", "#743a4a"), ("#5a8a7a", "#3a5f58"), ("#8a6a9a", "#5a4468"), ("#4f6fb0", "#34487c"), ("#a8745a", "#744a3a")]): house(-42 + i * 6.4, 8.5, h, rf)
    S((11, 4, 5), (8.5, 9.5, 2.5), "#7a5a8a", .55); S((11.6, 4.6, .4), (8.5, 9.5, 5.1), "#e6eeff", .7); text("SCHOOL", .8, G("#fff0c8", 1.1), (8.5, 7.42, 4.2)); [S((1.1, .06, 1.1), (4.3 + i * 2.1, 7.47, 1.4), G("#ffcf6a", 1.1) if i % 2 else "#3a3560", hull=.045) for i in range(5)]
    for x in (-39, -31, -23, -15, -7.4, 5.6): rod((x, 1.9, 0), (x, 1.9, 3.7), .06, "#2a2a44"); S((.7, .2, .1), (x + .25, 1.8, 3.75), "#2a2a44"); at(ball("lp", .17, G("#ffdf9a", 1.5), .015), x + .5, 1.75, 3.62)
    for x, y, k in ((-28, 5, 1.1), (-19.5, 4.6, .9), (-9.5, 5, 1.2), (4.2, 5.2, 1.0), (13, 4.5, 1.2)):
        [at(cone("pn", (.95 - j * .24) * k, 1.1 * k, tn("#2f6a6a" if j % 2 else "#347a74"), .03), x, y, (.3 + j * .6) * k) for j in range(3)]; at(ball("sn", .3 * k, tn("#e6eeff", .7), .02), x, y, 2.45 * k)
    for i in range(20): at(ball("pile", rnd.uniform(.4, .9), tn("#d4defc", .68), .02, scale=(1.5, .9, .4)), rnd.uniform(-44, 12), rnd.choice((2.8, 3.4)), 0)
    at(ball("moon", 1.6, G("#fff6d8", 1.15), 0), -14, 40, 17); [at(ball("st", rnd.uniform(.05, .11), G("#ffffff", 1.2), 0, sub=1), rnd.uniform(-60, 30), 45, rnd.uniform(9, 30)) for _ in range(70)]
with Set("shelter"):
    S((5.0, .08, 2.2), (0, 1.35, 1.45), "#5f86b8", .7, .025); [S((.1, .12, 2.7), (x, 1.3, 1.35), "#2f3a5a") for x in (-2.5, 0, 2.5)]; S((5.6, 2.0, .16), (0, .75, 2.75), "#2f3a5a"); S((5.6, 2.0, .16), (0, .75, 2.9), "#eef3ff", .75, .02)
    S((4.6, .16, .04), (0, .75, 2.65), G("#ffe8b8", 1.3), hull=0); S((3.8, .55, .1), (0, .72, .5), "#b86a3a"); S((3.8, .08, .35), (0, 1.02, .85), "#b86a3a"); [S((.1, .4, .46), (x, .72, .23), "#2f3a5a", .6, .02) for x in (-1.6, 1.6)]
    S((.9, .05, 1.3), (1.75, 1.28, 1.6), "#ff8a5a", .75, .02); rod((3.2, .2, 0), (3.2, .2, 2.7), .05, "#2f3a5a"); S((.75, .06, .75), (3.2, .15, 2.6), "#ffd34a", .75); text("BUS", .27, G("#2a2a44", 1), (3.2, .1, 2.6))

# ---- props
CAN = [cyl(.05, .34, tn("#3f7bff"), .014), rod((0, 0, 0), (0, 0, .06), .008, "#1a1630", 0)]
FL = [ball("f1", .055, glow("f1", "#ffb03a", 1.6), 0, scale=(1, 1, 1.9)), ball("f2", .03, glow("f2", "#fff6c8", 2.2), 0, scale=(1, 1, 1.7))]; FLM, FLX = ghost("halo", "#ffb84a", .25, 1); HALO = ball("halo", .2, FLM, 0); SMK = [ball("sm", .03, tn("#c8c8d8", .8), 0, sub=2) for _ in range(5)]
FLIGHT = light("POINT", (0, 0, 0), 0, col="#ffb050"); FLIGHT.data.shadow_soft_size = .2
CAKE = [cyl(.5, .3, "#ffd9e6"), cyl(.52, .09, "#ff7aa8")] + [cyl(.022, .17, ["#ffe14a", "#8aff9a", "#ff9a5a"][i % 3], .008) for i in range(11)]; CFL = [ball("cf", .03, glow("cf", "#ffc24a", 1.7), 0, scale=(1, 1, 1.8), sub=2) for _ in range(11)]
GIFT = [slab("gf", (.7, .55, .36), tn("#4fc3e8"), .025), slab("gr", (.12, .57, .37), tn("#ffe14a"), .01), slab("gl", (.76, .61, .1), tn("#6fd4f4"), .02)]
SWT = [slab("sw", (.1, .62, .62), tn("#e2382f"), .03), slab("sl1", (.09, .5, .2), tn("#e2382f"), .028), slab("sl2", (.09, .5, .2), tn("#e2382f"), .028), slab("co", (.11, .26, .08), tn("#4fae4a"), .015), slab("hm", (.11, .64, .1), tn("#4fae4a"), .015), star(.2, .05, tn("#ffe14a", .75), .02)]
PHN = [slab("ph", (.035, .17, .32), tn("#22242e"), .015), slab("phs", (.014, .135, .265), glow("phs", "#a8dcff", 1.15), 0)]
GLV = [ball("gv", .085, tn("#ff7ab8"), .015, scale=(1, .8, 1.25)), ball("gt", .035, tn("#ff7ab8"), .012), cyl(.075, .06, "#ffffff", .012)]
CANE = [limb("cane", .028, .028, tn("#7a4a2c"), .015)]; BOWL = [cyl(.1, .12, "#ffffff", .015, .2)]; PLT = [cyl(.24, .04, "#ffffff", .012) for _ in range(3)]
SNOW = [ball("sn", .022 + .025 * rnd.random(), G("#ffffff", 1), 0, sub=1) for _ in range(120)]; HAIR = [ball("hr", .045, tn("#8a5a3a"), .01, sub=2) for _ in range(16)]; DUST = [ball("dst", .02, G("#fff0c8", 1), 0, sub=1) for _ in range(18)]; POOF = [star(.09, .03, glow("pf", "#ffe14a", 1.3), 0) for _ in range(12)]
PROPS = dict(candle=many(CAN), cake=many(CAKE), gift=many(GIFT), sweater=many(SWT), phone=many(PHN), glove=many(GLV), cane=many(CANE), bowl=many(BOWL), plates=many(PLT), snow=SNOW, hair=many(HAIR), dust=DUST, ball=many([BB]), blocks=many(BLK) + BLT, seen=many(SEEN))
for o in FL + [HALO] + SMK + CFL + SNOW + DUST + POOF: o.visible_shadow = False

# ---- cast: one body per age, always the same red sweater with a star
def sweater(r, z=-.02):
    st = star(.115, .04, tn("#ffe14a", .75), .014); st.parent = r.chest; st.location = (.225, 0, z); st.rotation_quaternion = Quaternion((0, 1, 0), -.12); r.objs += [st, *st.children]
def beard(r, h, long=0):
    m = tn(h, .65); L_ = [(ball("bd", 1, m, .02), (0, 0, -.245), (.322, .368, .205))] + ([(ball("bd2", 1, m, .02), (.12, 0, -.39), (.19, .22, .17))] if long else [])
    for o, loc, sca in L_:
        me = o.data; [setattr(v, "co", Vector((v.co.x * sca[0], v.co.y * sca[1], v.co.z * sca[2]))) for v in me.vertices]; me.update()
        for c in o.children: [setattr(v, "co", Vector((v.co.x * (sca[0] + .02), v.co.y * (sca[1] + .02), v.co.z * (sca[2] + .02)))) for v in c.data.vertices]; c.data.update()
        r.bits.append((o, Matrix.Translation(loc), "")); r.objs += [o, *o.children]
SK, RED, PT = "#f3c39a", "#e2382f", "#2a3560"
B = {"blue": Rig("y0", "#2f7bff", PT, SK, "#4a2c1a", "neat", boot="#ffffff", off=34)}
for k, st, hr in (("kid", "neat", "#4a2c1a"), ("teen", "messy", "#4a2c1a"), ("man", "neat", "#4a2c1a"), ("mid", "neat", "#7a6a62"), ("old", "old", "#a8a4a8"), ("eld", "old", "#f4f4fa")):
    B[k] = Rig("y" + k, RED, PT, SK if k != "eld" else "#eab890", hr, st, boot="#ffffff" if k in ("kid", "teen") else "#6a4a34", off=34); sweater(B[k], -.2 if k == "eld" else -.02)
beard(B["man"], "#4a2c1a"); beard(B["mid"], "#8a7c76"); beard(B["eld"], "#f4f4fa", 1)
def form(n): return ("kid", .8 + .036 * (n - 12)) if n < 18 else ("teen", 1.04) if n < 25 else ("man", 1.1) if n < 39 else ("mid", 1.08) if n < 56 else ("old", 1.03) if n < 71 else ("eld", .97)
CAST = {"mom": (Rig("mom", "#8a5ad8", "#4a3a6a", SK, "#8a4224", "bun", boot="#7a3a4a", off=23), 1.05), "mia": (Rig("mia", "#ff7ab8", "#5a4a9a", SK, "#4a2c1a", "bun", boot="#ffe27a", off=44), .62), "dex": (Rig("dex", "#ffd23c", "#2f5a4a", "#8f5d3e", "#1c1216", "flat", boot="#ffffff", off=50), 1.02),
 "k1": (Rig("k1", "#5ad0a0", "#3a3a5a", "#c98f64", "#1c1216", "messy", boot="#ff5a4a", off=5), .84), "k3": (Rig("k3", "#5fa8ff", "#5a3a8a", "#f0bf94", "#d9a441", "capx", boot="#ffd23c", off=61), .86)}

# ---- extra poses
LAP = dict(hip=(0, 0, .56), feet=[(.42, .14, 0), (.44, -.14, 0)]); KID = dict(hip=(0, 0, .56), feet=[(.4, .1, .02), (.42, -.1, .04)])
PO.update({"wish": P(hands=sym(.3, .07, 1.18), wide=.12, smile=1, nod=.1), "blow": P(hands=sym(.1, .35, .95), lean=.28, open=.55, brow=.5, nod=.1), "holdsw": P(hands=sym(.45, .3, 1.42), smile=1, brow=.5), "dead": P(brow=.5, wide=.75, hands=sym(.08, .36, .9)),
 "grinf": P(hands=[(.2, .45, 1.2), (.2, -.45, 1.2)], smile=1, brow=1.1, wide=1.25), "sleeve": P(hands=[(.5, .22, 1.2), (.5, -.22, 1.2)], nod=.25, brow=.8, wide=1.2, lz=-.6), "holdc": P(hands=[(.1, .36, .92), (.6, -.22, 1.22)], brow=.4, nod=.08, lz=-.3), "holdcl": P(hands=[(.1, .36, .92), (.6, -.22, 1.22)], brow=.9, nod=.14, lz=-.4),
 "far": P(hands=[(.1, .36, .92), (.72, -.16, 1.42)], lean=-.24, nod=-.06, brow=-.7, wide=.5), "phone": P(hands=[(.12, .34, .95), (.4, -.1, 1.3)], nod=.16, lz=-.6, brow=.2), "ear": P(hands=[(.12, .34, .95), (.1, -.36, 1.62)], brow=.7), "face": P(hands=[(.3, .26, 1.5), (.3, -.26, 1.5)], brow=1.1, wide=1.25),
 "spoon": P(hands=[(.38, .16, 1.08), (.34, -.2, 1.5)], brow=1.2, wide=1.3), "tower": P(hands=sym(.02, .4, 1.96), lean=0, brow=1, wide=1.2, feet=sym(0, .22, 0)), "peek": P(hands=[(.3, .4, 1.4), (.1, -.36, .95)], lean=.18, brow=1), "pointc": P(hands=[(.05, .42, .98), (.62, -.16, 1.42)], smile=1, brow=.3, lean=.05),
 "lean_ear": P(hands=[(.5, .14, 1.35), (.1, -.36, .95)], lean=.2, brow=-.2), "cough": P(hands=[(.12, .36, .95), (.34, 0, 1.42)], lean=.2, open=.8, brow=.8, wide=.4), "dunk": P(hands=[(.1, .42, 1.2), (.42, -.12, 2.05)], lean=.1, open=1, brow=-.2, feet=[(-.25, .15, .25), (.25, -.15, .4)]),
 "stoop": P(lean=.2, hands=[(.2, .3, 1.0), (.4, -.2, 1.0)], brow=.6), "warm": P(hands=sym(.3, .1, 1.05), brow=.7), "pat": P(hands=[(.1, .4, .95), (.35, -.4, 1.0)], smile=1, brow=.4), "laughm": P(hands=[(.2, .2, 1.1), (.3, -.25, 1.4)], lean=-.12, smile=1, brow=.6, wide=.4),
 "typing": P(**LAP, hands=[(.4, .12, 1.02), (.42, -.08, 1.06)], nod=.28, brow=.5, lz=-.6), "write": P(hip=(0, 0, .56), lean=.3, feet=sym(.4, .14, 0), hands=[(.62, .16, .9), (.66, -.12, .92)], nod=.35, lz=-.6),
 "sitcold": P(**KID, hands=[(.2, -.05, .95), (.2, .05, .9)], nod=.18, brow=1, lean=.1), "sitaway": P(**KID, lean=.02, side=.22, hands=[(.22, -.05, 1.15), (.24, .05, 1.1)], brow=1.2, wide=1.25, yaw=-.75), "sitlook": P(**KID, hands=sym(.34, .14, .82), brow=.8, wide=1.2, yaw=-.95),
 "sitpoint": P(**KID, lean=.08, side=.14, hands=[(.3, .16, .84), (.34, -.52, 1.12)], brow=.7, wide=1.25, yaw=-.9), "sitgive": P(**KID, side=.12, hands=[(.3, .16, .84), (.38, -.46, .95)], smile=1, brow=.4, yaw=-.85),
 "sitphone": P(**LAP, hands=[(.38, .14, 1.0), (.42, -.1, 1.1)], nod=.22, brow=.9, lz=-.5), "sitear": P(**LAP, hands=[(.36, .2, .84), (.1, -.36, 1.28)], brow=.8), "sitto": P(**LAP, hands=[(.42, .34, .9), (.36, -.16, .84)], brow=1, yaw=.85, nod=.08), "sittake": P(**LAP, hands=[(.4, .5, .95), (.36, -.16, .84)], brow=.7, yaw=.8, nod=.12, smile=1),
 "sitarms": P(**LAP, hands=sym(.5, .2, 1.1), nod=.2, brow=1.1, wide=1.3, lz=-.6)})
