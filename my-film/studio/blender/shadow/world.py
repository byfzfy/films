"""Sets and props of "What If Shadows Could Fight?" version 2: a richer painted 3D city.  Imported by film.py after setup().
Sets: plaza (day, noon and night by light alone) and gate (the fire night).  The town hall at the back is one big flat wall on purpose: the lamp throws a shadow on it."""
from storykit import *
import paint, storykit, toonrig, lib as L
paint.apply(.42); tn, slab, obj = paint.paint, toonrig.slab, toonrig.obj
rnd = random.Random(11); WALLY = 5.9; TR = Matrix.Translation
def G(h, k=1): return glow("g" + h + str(k), h, k)
def at(o, x, y, z): o.location = (x, y, z); return o
def rx(o, a=PI / 2): o.rotation_mode = "XYZ"; o.rotation_euler = (a, 0, 0); return o
def kids(o): return o + [c for q in o for c in q.children]
WARM = ["#e9c98e", "#d9ab6c", "#f0dcb0", "#c98f5a", "#e2b67c"]; TRIM, WOOD, DARK = "#fff0cc", "#8a5430", "#4a3044"
WIN = glow("winlit", "#2c2352", 1)   # every window shares it, so night can switch the lights on
def wmat(m, h, k): e = next(n for n in m.node_tree.nodes if n.type == "EMISSION"); e.inputs[0].default_value = (*lin(h), 1); e.inputs[1].default_value = k
def cobbles(x0, x1, y0, y1, a="#b3976a", b=("#c6ab7a", "#d6c093", "#bda06e", "#cbb084", "#b79a70")):
    S((x1 - x0, y1 - y0, .2), ((x0 + x1) / 2, (y0 + y1) / 2, -.11), a, hull=0); y = y0; j = 0
    while y < y1:
        h = rnd.uniform(.42, .62); x = x0 + rnd.uniform(-.6, 0); j += 1
        while x < x1:
            w = rnd.uniform(.48, 1.0); q = S((w - .05, h - .05, .03), (x + w / 2, y + h / 2, rnd.uniform(-.012, .004)), rnd.choice(b), hull=.004); q.rotation_mode = "XYZ"; q.rotation_euler = (rnd.uniform(-.012, .012), rnd.uniform(-.012, .012), rnd.uniform(-.02, .02)); x += w
        y += h
def shutter(x, y, z, w, h, c): [S((w * .46, .05, h), (x + g * (w * .5 + w * .25), y - .02, z), c, hull=.016) for g in (-1, 1)]; [S((w * .34, .03, .03), (x + g * (w * .75), y - .06, z + q * h), DARK, hull=0) for g in (-1, 1) for q in (-.3, -.1, .1, .3)]
def window(x, y, z, w=.5, h=.85, arch=True, box=None, sh=None):
    """dark arched window that faces the camera: frame, bars, sill, sometimes shutters or a flower box"""
    S((w + .13, .07, h + .12), (x, y + .02, z), TRIM, hull=.02); S((w, .06, h), (x, y - .03, z), WIN, hull=0); S((.035, .05, h), (x, y - .06, z), "#a87a4a", hull=0); S((w, .05, .035), (x, y - .06, z + h * .12), "#a87a4a", hull=0); S((w + .26, .2, .08), (x, y - .06, z - h / 2 - .08), TRIM, hull=.02)
    if arch: rx(at(cyl(w / 2 + .07, .07, TRIM, .02), x, y + .02, z + h / 2)); rx(at(cyl(w / 2, .06, WIN, 0), x, y - .03, z + h / 2))
    if sh: shutter(x, y, z, w, h, sh)
    if box: S((w + .2, .2, .16), (x, y - .18, z - h / 2 + .02), WOOD, hull=.02); [at(ball("fl", rnd.uniform(.06, .1), tn(rnd.choice(["#e2483c", "#ffd34a", "#ff8fb0", "#5fa84a", "#4c9440"])), .01, sub=2), x + (i - 3) * (w + .1) / 7, y - .2 + rnd.uniform(-.05, .05), z - h / 2 + .13 + rnd.uniform(0, .05)) for i in range(7)]
def sidewin(sx, y, z, w=.5, h=.9, sh=None):
    x = sx * 2.74; S((.07, w + .14, h + .12), (x + sx * .02, y, z), TRIM, hull=.02); S((.06, w, h), (x - sx * .03, y, z), WIN, hull=0); S((.05, .035, h), (x - sx * .06, y, z), "#a87a4a", hull=0); S((.05, w, .035), (x - sx * .06, y, z + .1), "#a87a4a", hull=0); S((.2, w + .24, .08), (x - sx * .06, y, z - h / 2 - .08), TRIM, hull=.02)
    if sh: [S((.05, w * .46, h), (x - sx * .02, y + g * w * .75, z), sh, hull=.016) for g in (-1, 1)]
def ivy(x, y, z0, z1, n, face="y", sx=1):
    for _ in range(n): q = rnd.random(); z = mix(z1, z0, q ** 1.3); d = rnd.gauss(0, .10 + .22 * (1 - q)); r = rnd.uniform(.05, .11); at(ball("iv", r, tn(rnd.choice(["#4c8a42", "#3c7440", "#64a24c"])), .008, sub=1), x + (d if face == "y" else -sx * rnd.uniform(0, .06)), y + (d if face != "y" else -rnd.uniform(0, .06)), z)
def lantern(x, y, z, sx):
    """wall lantern on an iron arm; the glass is switched on by the film"""
    rod((x + sx * .30, y, z + .30), (x, y, z + .30), .022, "#3a2e3c", .01); rod((x + sx * .30, y, z + .05), (x + sx * .1, y, z + .29), .016, "#3a2e3c", .008); at(cone("lt", .13, .12, tn("#3a2e3c"), .01), x, y, z + .10); at(cyl(.09, .22, LGLASS, .012, r2=.10, seg=6), x, y, z - .01); at(cyl(.07, .05, "#3a2e3c", .01), x, y, z - .15); LPOS.append((x, y, z))
LGLASS = glow("lglass", "#5a4a58", 1); LPOS = []
with Set("plaza"):
    cobbles(-5, 5, -6.5, WALLY)
    # ---- town hall: one wide pale wall, the clock tower grows out of it
    S((11, .8, 6.3), (0, WALLY + .4, 3.15), "#ecd6a6"); S((11.2, 1.0, .24), (0, WALLY + .35, 6.35), TRIM, hull=.03); S((11.1, .9, .16), (0, WALLY + .36, 3.45), TRIM, hull=.02); S((11.1, .95, .5), (0, WALLY + .34, .25), "#b98a58", hull=.02)
    for i in range(12): S((.42, .1, .22), (-4.7 + i * .85, WALLY - .02, 6.12), TRIM, hull=.015)
    for sx in (-1, 1):
        for z in (4.75,): window(sx * 1.95, WALLY, z, .56, 1.0, True, box=True, sh="#4f8290"); window(sx * 3.6, WALLY, z, .56, 1.0, True, sh="#4f8290")
        window(sx * 2.25, WALLY, 2.0, .6, 1.15, True, sh="#4f8290"); S((.3, .12, 5.9), (sx * 1.2, WALLY - .02, 3.1), "#f4e2b8", hull=.02); S((.42, .16, .16), (sx * 1.2, WALLY - .04, 6.0), TRIM, hull=.015)
    S((1.35, .12, 2.1), (0, WALLY - .02, 1.05), TRIM, hull=.02); S((1.12, .1, 1.95), (0, WALLY - .08, .97), "#6a3a2a", hull=.02); rx(at(cyl(.56, .1, "#6a3a2a", .02), 0, WALLY - .08, 1.95)); [S((.03, .06, 2.2), (x, WALLY - .14, 1.2), "#4a2418", hull=0) for x in (-.28, 0, .28)]; at(ball("dk", .05, tn("#ffd34a"), .01), .12, WALLY - .18, 1.05); [S((1.7 + q * .3, .35 + q * .3, .12), (0, WALLY - .2 - q * .1, .30 - q * .11), "#d8c49a", hull=.015) for q in (0, 1, 2)]
    S((2.3, 1.8, 4.6), (0, WALLY + 1.1, 8.3), "#e2c288"); S((2.6, 2.1, .22), (0, WALLY + 1.1, 6.6), TRIM, hull=.03); S((2.6, 2.1, .26), (0, WALLY + 1.1, 10.6), TRIM, hull=.03); o = cone("tw", 1.7, 2.3, tn("#4f7fae"), .03); at(o, 0, WALLY + 1.1, 10.7); rod((0, WALLY + 1.1, 12.9), (0, WALLY + 1.1, 13.7), .03, "#ffd34a", .012)
    CZ = 8.7; CY = WALLY + .16; rx(at(cyl(.98, .12, "#3a2a5a", .03, seg=40), 0, CY, CZ)); rx(at(cyl(.92, .12, "#ffd34a", 0, seg=40), 0, CY - .015, CZ)); rx(at(cyl(.84, .12, G("#fff8e0", 1), 0, seg=40), 0, CY - .03, CZ))
    for i in range(12): a = i * PI / 6; S((.06, .03, .14 if i % 3 else .24), (.70 * math.sin(a), CY - .10, CZ + .70 * math.cos(a)), G("#3a2a5a", 1), hull=0, rot=(0, a, 0))
    # ---- streets behind, left and right of the hall
    for x, y, h, c in ((-6.3, 7.6, 8.4, 3), (6.2, 7.8, 9.2, 1)): S((3.2, 2, h), (x, y, h / 2), WARM[c]); S((2.6, 1.4, .9), (x, y, h + .4), "#a84e38", hull=.03)
    # ---- side houses run toward the camera
    for sx, h, c, sh in ((-1, 6.6, WARM[1], "#3f7a6a"), (1, 5.7, WARM[4], "#a34a3c")):
        S((2, 6.6, h), (sx * 3.75, 2.2, h / 2), c); S((2.3, 6.9, .2), (sx * 3.75, 2.2, h), TRIM, hull=.02); S((2.1, 6.64, .55), (sx * 3.75, 2.2, .27), "#a87a4e", hull=.015); S((2.12, 6.66, .12), (sx * 3.75, 2.2, 3.15), TRIM, hull=.015)
        for y in (.2, 2.0, 3.9):
            sidewin(sx, y, 4.35, sh=sh)
            if not (sx < 0 and y == 2.0): sidewin(sx, y, 2.05, .55, 1.0)
        for i in range(9): S((.42, .62, .10), (sx * 2.72, -.9 + i * .72, h + .16 + (i % 2) * .03), rnd.choice(["#b8583c", "#c46a46", "#a84e38"]), hull=.012)
        lantern(sx * 2.42, 1.1, 3.0, sx); lantern(sx * 2.42, 4.6, 3.0, sx)
    ivy(2.7, 4.9, .4, 5.0, 70, "x", 1); ivy(-3.0, WALLY - .02, 3.6, 6.1, 45)
    # ---- market: stall, barrels, crates, cart, well, sacks
    S((.8, 1.7, .09), (-2.1, 3.0, .82), "#b8763a"); [S((.08, .08, .82), (x, y, .41), WOOD, hull=.012) for x in (-2.4, -1.78) for y in (2.25, 3.75)]; [rod((-1.74, y, .8), (-1.74, y, 2.05), .035, WOOD) for y in (2.2, 3.8)]
    for i in range(7): S((1.1, .26, .05), (-2.18, 2.2 + i * .27, 2.12), ["#d9483a", "#fff0d8"][i % 2], hull=.012, rot=(0, .28, 0)); at(ball("sc", .13, tn(["#d9483a", "#fff0d8"][i % 2]), .012, scale=(.3, 1, .8), sub=2), -1.66, 2.2 + i * .27, 1.95)
    for i in range(24): at(ball("ap", .085, tn(["#e2382f", "#ff7a3c", "#8ac84a", "#ffc83c"][(i // 6) % 4]), .01, sub=2), -2.35 + (i % 3) * .19 + rnd.uniform(-.02, .02), 2.3 + (i // 3) * .19, .93 + rnd.uniform(0, .02))
    for x, y, h in ((2.15, 3.5, .85), (2.32, 2.9, .72), (1.85, 4.2, .85)): o = cyl(.30, h, "#a8683c", r2=.26); at(o, x, y, h / 2); [at(cyl(.305, .05, "#5a4a5a", .008), x, y, z) for z in (h * .25, h * .75)]; at(cyl(.24, .03, "#8a5430", 0), x, y, h + .01)
    for x, y, z, q, a in ((-2.35, 4.9, .25, .5, .1), (-1.85, 5.2, .22, .44, -.2), (-2.2, 5.0, .70, .4, .3)): S((q, q, q), (x, y, z), "#b98248", hull=.018, rot=(0, 0, a)); [S((q * 1.03, q * 1.03, .04), (x, y, z + g * q * .4), "#94602f", hull=0, rot=(0, 0, a)) for g in (-1, 1)]
    for x, y in ((2.05, -.55), (2.35, -.25)): at(ball("sk", .26, tn("#d8c094"), .015, scale=(1, .9, 1.1)), x, y, .24); at(cone("st", .1, .14, tn("#c9ae7c"), .01), x, y, .46)
    # flags over the street and washing on a line: the film moves them
BUNT = []; WASH = []
with Set("strings"):
    for y, z, sag in ((4.9, 5.3, .5), (.9, 5.05, .55)):
        for i in range(12): a, b = i / 12, (i + 1) / 12; rod((-2.7 + 5.4 * a, y, z + .02 - sag * math.sin(PI * a)), (-2.7 + 5.4 * b, y, z + .02 - sag * math.sin(PI * b)), .012, "#5a4a3a", 0)
with Set("plaza2"):
    for r, (y, z, sag) in enumerate(((4.9, 5.3, .5), (.9, 5.05, .55))):
        for i in range(13): u = i / 12; o = cone("bf", .15, .30, tn(["#e2483c", "#4f7fae", "#ffd34a", "#3f9a6a"][(i + r) % 4]), .010); BUNT.append((o, (-2.7 + 5.4 * u, y, z - sag * math.sin(PI * u)), i + r * 5))
    rod((-2.74, 3.1, 3.72), (2.74, 3.1, 3.72), .010, "#5a4a3a", 0)
    for i, (x, w, h, c) in enumerate(((-1.7, .5, .62, "#f4ead8"), (-1.05, .42, .5, "#7fa8d0"), (-.45, .36, .7, "#f0b0a0"), (1.35, .55, .6, "#f4ead8"), (1.95, .4, .5, "#e8c45a"))): WASH.append((S((w, .025, h), (0, 0, 0), c, hull=.008), (x, 3.1, 3.72), h, i))
HANDS = [S((.055, .03, .44), (0, 0, 0), G("#3a2a5a", 1), hull=0), S((.042, .03, .72), (0, 0, 0), G("#e2382f", 1), hull=0)]
# ---- the gate on the fire night, seen from the side: fire left, dark road right
with Set("gate"):
    cobbles(-7, .4, -4.2, 7.5, "#5a3c40", ("#7a5450", "#8e6658", "#6c4a4a", "#805a50")); S((9, 12, .2), (4.9, 1.8, -.1), "#39464e", hull=0); [S((rnd.uniform(.3, .9), .12, .02), (rnd.uniform(.8, 7), rnd.uniform(-3.5, 5), .0), "#4a5a5e", hull=0) for _ in range(26)]
    for sy, h in ((1.95, 7.5), (-9, 0)):
        if h:
            for j in range(12):
                for i in range(3): S((1.06, .72, .56), (.1 + rnd.uniform(-.03, .03), sy + .36 + i * .74 + (.3 if j % 2 else 0), .29 + j * .6), rnd.choice(["#7c6a84", "#87738e", "#72607c", "#8f7c98"]), hull=.018)
    for i in range(9): a = PI * i / 8; o = S((1.1, .62, .5), (.1, .2 + 1.72 * math.cos(a), 3.05 + 1.35 * math.sin(a)), rnd.choice(["#9a88a4", "#8d7a98"]), hull=.018); o.rotation_mode = "XYZ"; o.rotation_euler = (-(PI / 2 - a), 0, 0)
    S((1.0, 7, 3.2), (.1, 1.5, 6.1), "#7c6a84"); [S((1.1, .5, .5), (.1, -1.7 + i * .95, 7.9), "#8d7a98", hull=.018) for i in range(7)]
    for x, y, w, h in ((-2.4, 5.0, 2.1, 3.9), (-4.6, 4.0, 2.0, 5.4), (-1.2, 6.6, 1.6, 5.2), (-6.2, 2.0, 1.8, 4.6)):
        S((w, 1.4, h), (x, y, h / 2), "#4a2638"); o = S((w * .74, 1.5, .9), (x, y, h + .3), "#33182a", hull=.03); [S((.36, .05, .6), (x + q, y - .72, z), G("#ffb03a", 1.25), hull=.03) for q in (-w / 4, w / 4) for z in (1.4, 2.6, 3.8) if z < h - .4]; [S((w + .1, .08, .1), (x, y - .72, z), "#2c1424", hull=0) for z in (2.0, 3.25) if z < h]
    for i, (x, y, a, l) in enumerate(((-3.2, 1.2, .5, 1.4), (-2.9, 1.5, -.7, 1.1), (-4.6, .4, .2, 1.3), (-1.9, 2.6, 1.1, .9))): S((l, .13, .12), (x, y, .1 + i * .02), "#3a2028", hull=.015, rot=(0, .12, a))
    o = cyl(.42, .1, "#6a4430", .02); at(o, -2.8, 2.4, .42); rx(o, 1.1); S((.9, .6, .4), (-3.6, 2.6, .55), "#6a4430", hull=.02, rot=(0, .25, .3))
    S((18, .1, 11), (-8.6, 9.6, 5.5), G("#b8402a", 1), hull=0); S((18, .1, 5), (-8.6, 9.5, 1.5), G("#e2682e", 1), hull=0); S((16, .1, 11), (8.4, 9.6, 5.5), G("#1c2354", 1), hull=0); [at(ball("hl", 1, G("#141a40", 1), 0, scale=(3, .4, 1.3)), x, 8.6, .2) for x in (3.0, 7.2)]; at(ball("mn", .62, G("#fff2c8", 1.1), .0), 3.4, 9.2, 5.2); [at(ball("sr", rnd.uniform(.015, .035), G("#e8ecff", 1.2), 0, sub=1), rnd.uniform(1.2, 8), 9.3, rnd.uniform(2.5, 9)) for _ in range(50)]
    for x, y, h in ((3.6, 5.4, 2.6), (5.2, 4.2, 3.2), (2.3, 6.4, 2.2)): rod((x, y, 0), (x, y, h * .5), .09, "#2a2436"); [at(ball("tr", h * .24, tn("#25354a"), .02, scale=(1, .8, 1), sub=2), x + a * h * .17, y, h * (.6 + b * .2)) for a, b in ((0, 1), (-1, .1), (1, .2))]
BARS = [rod((0, y, 0), (0, y, 3.1), .042, "#6a648a", .014) for y in (-1.58, -1.06, -.54, -.02, .50, 1.02, 1.54)] + [S((.08, 3.6, .09), (0, .15, z), "#6a648a", hull=.014) for z in (.55, 1.45, 2.5)] + [at(cone("sp", .05, .16, tn("#6a648a"), .008), 0, y, 0) for y in (-1.58, -1.06, -.54, -.02, .50, 1.02, 1.54)]
def flame(h):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=.3)
    for v in bm.verts: q = clamp((v.co.z + .3) / .6); v.co.x *= (1 - q) ** .7 * 1.5 + .02; v.co.y *= .4; v.co.z = v.co.z * 1.2 + q * q * .5; v.co.x += .09 * math.sin(q * 5)
    o = obj("fr", bm, fmat(h), 0); o["n"] = len(o.data.vertices); return o
_F = {}
def fmat(h):
    """fire: light at the root, its own colour in the middle, dark red at the tip, with soft bands that climb (time comes from the film as 'ft')"""
    if h in _F: return _F[h]
    m = bpy.data.materials.new("fire" + h); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; n.clear(); tc = n.new("ShaderNodeTexCoord"); sp = n.new("ShaderNodeSeparateXYZ"); mp = n.new("ShaderNodeMapping"); mp.name = "ft"; mp.inputs["Scale"].default_value = (5, 5, 2.4); ns = n.new("ShaderNodeTexNoise"); ns.inputs["Scale"].default_value = 1.3
    ad = n.new("ShaderNodeMath"); ad.operation = "MULTIPLY_ADD"; ad.inputs[1].default_value = .55; r = n.new("ShaderNodeValToRGB"); r.color_ramp.interpolation = "EASE"; e = n.new("ShaderNodeEmission"); e.inputs[1].default_value = 1.35; o = n.new("ShaderNodeOutputMaterial"); hot = h == "#ffe08a"
    for (p, c), k in zip(((.28, "#fff2b0"), (.55, "#ffd45a" if hot else h), (.86, "#ff9a30" if hot else "#d8321c")), (r.color_ramp.elements[0], r.color_ramp.elements.new(.5), r.color_ramp.elements[-1])): k.position = p; k.color = (*lin(c), 1)
    l.new(tc.outputs["Generated"], sp.inputs[0]); l.new(tc.outputs["Generated"], mp.inputs[0]); l.new(mp.outputs[0], ns.inputs["Vector"]); l.new(ns.outputs[0], ad.inputs[0]); mu = n.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; mu.inputs[1].default_value = .8; l.new(sp.outputs[2], mu.inputs[0]); l.new(mu.outputs[0], ad.inputs[2]); l.new(ad.outputs[0], r.inputs[0]); l.new(r.outputs[0], e.inputs[0]); l.new(e.outputs[0], o.inputs[0]); _F[h] = m; return m
FPOS = [(-3.1, 4.1, .3, 1.2), (-2.4, 4.1, .4, 1.5), (-1.7, 4.2, .3, 1.1), (-4.2, 3.1, .3, 1.4), (-5.2, 3.0, .4, 1.6), (-2.5, 4.9, 4.2, 1.6), (-1.9, 5.0, 4.1, 1.3), (-4.6, 3.9, 5.8, 1.7), (-1.2, 6.4, 5.6, 1.4), (-6.2, 1.2, .3, 1.5), (-3.3, 1.3, .1, .8), (-3.7, 2.5, .8, .9), (-4.1, 4.1, 5.6, 1.3), (-6.0, 1.9, 5.0, 1.6)]
FIRE = [(flame(h), flame("#ffe08a")) for h in ("#ff7a2c", "#ff9a34", "#ff5a2c", "#ff8a30", "#ff7a2c", "#ff9a34", "#ff5a2c", "#ff8a30", "#ff7a2c", "#ff9a34", "#ff6a2c", "#ff8a30", "#ff7a2c", "#ff5a2c")]
BEAM = [S((2.5, .26, .24), (0, 0, 0), "#4a2a22", hull=.022), S((.62, .28, .05), (.5, 0, .11), G("#ff8a30", 1.3), hull=0), S((.40, .28, .05), (-.7, 0, .11), G("#ffb040", 1.3), hull=0), S((.10, .30, .26), (1.22, 0, 0), G("#ff6a2c", 1.2), hull=0)]
BFIRE = [(flame(h), flame("#ffe08a")) for h in ("#ff7a2c", "#ff9a34", "#ff5a2c")]
LAMP = [cyl(.13, .05, "#5a4668", .012), cyl(.095, .22, glow("lampon", "#ffd070", 1.5), .016, seg=8), cyl(.13, .05, "#5a4668", .012), cone("lh", .13, .13, tn("#5a4668"), .012)]
_h = []; [_h.append(rod((.10 * math.cos(a), 0, .10 * math.sin(a)), (.10 * math.cos(b), 0, .10 * math.sin(b)), .013, "#3a2e3c", .006)) for a, b in ((i * PI / 6, (i + 1) * PI / 6) for i in range(6))]; HOOP = _h
def stone(k):
    """a broken cobble: angular, no two alike, from dust-size chips to one big slab"""
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=k); f = (rnd.uniform(.8, 1.5), rnd.uniform(.7, 1.2), rnd.uniform(.35, .75))
    for v in bm.verts: q = rnd.uniform(.68, 1.18); v.co.x *= f[0] * q; v.co.y *= f[1] * q; v.co.z *= f[2] * q
    return obj("sd", bm, tn(rnd.choice(["#b3976a", "#c6ab7a", "#a88a5c", "#8f7a5c", "#d4bd8e"])), min(.012, k * .14))
SHARD = [stone(.20 if i % 10 == 0 else rnd.uniform(.09, .14) if i % 3 == 0 else rnd.uniform(.03, .07)) for i in range(30)]
CRACK = [S((.9, .03, .012), (0, 0, 0), G("#2a1c34", 1), hull=0) for _ in range(9)]
def bird():
    """a pigeon: body, head, two wings"""
    b = ball("pg", .10, tn("#8890a8"), .010, scale=(1.35, .8, .9), sub=2); h = ball("ph", .055, tn("#6a7494"), .008, sub=2); w = [slab("pw", (.13, .20, .018), tn("#a4acc2"), .006) for _ in (0, 1)]; k = cone("pk", .018, .05, tn("#ffb03a"), .003); return [b, h, *w, k]
BIRDS = [bird() for _ in range(6)]
