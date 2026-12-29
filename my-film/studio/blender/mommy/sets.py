"""Places of the Mommy Shorts.  bedroom() builds Tater's room, bistro() the restaurant under his bed.  Units: metres; the camera side is -Y.
Bed: long side to the camera, x BED[0]..BED[1], y BED[2]..BED[3], mattress top z .50, free space under it up to z .335."""
import math, random
import bpy
from mathutils import Matrix, Vector
from cast import RX, RY, RZ, TR, PI, ball, base, clamp, curve, felt, lin, mesh, mix, plain, tubeV
BED = (-.10, 1.78, .35, 1.42); TOP, GAP = .50, .335
def slab(name, a, b, mat, bev=.012, coll=None, seg=3):
    """box from corner a to corner b with soft edges"""
    V = [(x, y, z) for x in (a[0], b[0]) for y in (a[1], b[1]) for z in (a[2], b[2])]; F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]; o = mesh(name, V, F, mat, bev > 0, coll)
    if bev: m = o.modifiers.new("b", "BEVEL"); m.width = bev; m.segments = seg; m.limit_method = "NONE"; o.modifiers.new("n", "WEIGHTED_NORMAL")
    return o
def lathe(name, prof, mat, seg=28, coll=None):
    """turns a list of (radius, height) around z"""
    V = [(r * math.cos(2 * PI * j / seg), r * math.sin(2 * PI * j / seg), z) for r, z in prof for j in range(seg)]; F = [(i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j) for i in range(len(prof) - 1) for j in range(seg)]; return mesh(name, V, F, mat, coll=coll)
def tube(name, P, r, mat, seg=8, coll=None, closed=False): V, F = tubeV(P, r, seg, closed); return mesh(name, V, F, mat, coll=coll)
def at(o, M): o.matrix_world = M; return o
def wood(name, a, b, sc=(1.2, 14, 1.2), rough=.55):
    m, n, l, bs = base(name, rough); tc = n.new("ShaderNodeTexCoord"); mp = n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = sc; l.new(tc.outputs["Object"], mp.inputs[0]); nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 3.2; nz.inputs["Detail"].default_value = 5; nz.inputs["Distortion"].default_value = .7; l.new(mp.outputs[0], nz.inputs["Vector"]); rp = n.new("ShaderNodeValToRGB"); rp.color_ramp.elements[0].position = .36; rp.color_ramp.elements[0].color = (*lin(a), 1); rp.color_ramp.elements[1].position = .66; rp.color_ramp.elements[1].color = (*lin(b), 1); l.new(nz.outputs[0], rp.inputs[0]); l.new(rp.outputs[0], bs.inputs["Base Color"]); bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .12; l.new(nz.outputs[0], bp.inputs["Height"]); l.new(bp.outputs[0], bs.inputs["Normal"]); return m
def check(name, a, b, k, rough=.85):
    m, n, l, bs = base(name, rough); tc = n.new("ShaderNodeTexCoord"); c = n.new("ShaderNodeTexChecker"); c.inputs["Scale"].default_value = k; c.inputs["Color1"].default_value = (*lin(a), 1); c.inputs["Color2"].default_value = (*lin(b), 1); l.new(tc.outputs["Object"], c.inputs["Vector"]); l.new(c.outputs[0], bs.inputs["Base Color"]); return m
def paper(name, a, b):
    """wallpaper: quiet green with small leaves"""
    m, n, l, bs = base(name, .9); tc = n.new("ShaderNodeTexCoord"); mp = n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (5.5, 5.5, 5.5); l.new(tc.outputs["Object"], mp.inputs[0]); v = n.new("ShaderNodeTexVoronoi"); v.inputs["Randomness"].default_value = .32; l.new(mp.outputs[0], v.inputs["Vector"]); r = n.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position = .13; r.color_ramp.elements[0].color = (*lin(b), 1); r.color_ramp.elements[1].position = .17; r.color_ramp.elements[1].color = (*lin(a), 1); l.new(v.outputs["Distance"], r.inputs[0]); l.new(r.outputs[0], bs.inputs["Base Color"]); return m
def lamp(kind, name, loc, energy, col, size=.1, to=None, spot=None, coll=None):
    l = bpy.data.lights.new(name, kind); l.energy = energy; l.color = lin(col); o = bpy.data.objects.new(name, l); (coll or bpy.context.scene.collection).objects.link(o); o.location = loc
    if kind == "AREA": l.size = size
    else: l.shadow_soft_size = size
    if spot: l.spot_size, l.spot_blend = spot
    if to is not None: o.rotation_euler = (Vector(to) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return o
class Room:
    """what can change: door (0..1 open), lights, blanket shape, socks"""
def bedroom():
    R = Room(); rnd = random.Random(4); wd, wd2, wl = wood("oak", "#5d3a22", "#8a5a34"), wood("oak2", "#4b2d1b", "#754827"), paper("wall", "#2f5a4c", "#3f7160"); fl = wood("floor", "#6b4329", "#96653d", (1, 9, 1)); cream = plain("cream", "#efe3cd", .6); brass = plain("brass", "#d9a648", .3, metal=.9)
    for i in range(11): slab("plank", (-2.5, -2.6 + i * .42, -.05), (2.3, -2.6 + i * .42 + .414, 0), fl, .006)
    # back wall with the door hole, panelling and rail
    for a, b in (((-2.5, 1.85, 0), (-1.62, 1.95, 2.7)), ((-1.62, 1.85, 2.04), (-.78, 1.95, 2.7)), ((-.78, 1.85, 0), (2.3, 1.95, 2.7))): slab("wall", a, b, wl, 0)
    slab("wallR", (2.2, -2.6, 0), (2.3, 1.95, 2.7), wl, 0); slab("wallL", (-2.5, -2.6, 0), (-2.4, 1.95, 2.7), wl, 0); slab("ceil", (-2.5, -2.6, 2.66), (2.3, 1.95, 2.74), plain("ceil", "#cfc7b4", .9), 0)
    for i in range(16):
        x = -.74 + i * .185
        if x < 2.15: slab("panel", (x, 1.825, .10), (x + .175, 1.86, .86), wd, .008)
    slab("skirt", (-.78, 1.80, 0), (2.2, 1.86, .11), wd2, .008); slab("rail", (-.78, 1.79, .85), (2.2, 1.86, .905), wd2, .012)
    # door with hallway
    for a, b in (((-1.70, 1.80, 0), (-1.60, 1.88, 2.12)), ((-.80, 1.80, 0), (-.70, 1.88, 2.12)), ((-1.70, 1.80, 2.03), (-.70, 1.88, 2.13))): slab("frame", a, b, cream, .012)
    R.door = bpy.data.objects.new("door", None); bpy.context.scene.collection.objects.link(R.door); R.door.location = (-1.60, 1.90, 0); dm = plain("doorp", "#c9563f", .5)
    for o in [slab("doorl", (0, -.022, .01), (.80, .022, 2.02), dm, .008)] + [slab("dpan", (x, -.034, z), (x + .27, .034, z + h), plain("doorp2", "#b5482f", .5), .014) for x in (.09, .44) for z, h in ((.16, .72), (1.02, .82))] + [at(ball("knob", .032, brass), TR((.73, s * .06, .98))) for s in (-1, 1)]: o.parent = R.door
    slab("hall", (-2.6, 3.1, 0), (.6, 3.2, 2.7), plain("hallw", "#d9b98a", .9), 0); slab("hallf", (-2.6, 1.95, -.05), (.6, 3.2, 0), fl, 0); slab("frameh", (-1.35, 3.07, 1.25), (-.95, 3.1, 1.75), wd2, .01); slab("pich", (-1.32, 3.06, 1.28), (-.98, 3.075, 1.72), plain("pich", "#7fb0c9", .7), 0)
    # round window with the moon
    wx, wz, wr = 1.02, 1.72, .36; at(lathe("win", [(wr, -.02), (wr + .07, -.02), (wr + .07, .05), (wr, .05), (wr, -.02)], cream, 48), TR((wx, 1.84, wz)) @ RX(PI / 2)); R.night = plain("night", "#1b2f5e", 1, 1.0); at(lathe("glass", [(.001, 0), (wr, 0)], R.night, 48), TR((wx, 1.838, wz)) @ RX(PI / 2)); at(lathe("moon", [(.001, 0), (.105, 0)], plain("moon", "#fff3cf", 1, 4), 32), TR((wx + .10, 1.834, wz + .09)) @ RX(PI / 2))
    for i in range(14): a, q = rnd.uniform(0, 2 * PI), wr * math.sqrt(rnd.random()) * .92; at(ball("star", rnd.uniform(.003, .007), plain("star", "#dfe8ff", 1, 5), seg=8), TR((wx + q * math.cos(a), 1.832, wz + q * math.sin(a))))
    for a, b in (((wx - .012, 1.80, wz - wr), (wx + .012, 1.825, wz + wr)), ((wx - wr, 1.80, wz - .012), (wx + wr, 1.825, wz + .012))): slab("bar", a, b, cream, .004)
    cu = felt("curtain", "#c8703f", .1, 90)
    for sg in (-1, 1): V = [(wx + sg * (.44 + .22 * i / 30) + .0, 1.775 + .022 * math.sin(i * 1.35), z) for z in (1.16, 1.5, 1.85, 2.2) for i in range(31)]; F = [(j * 31 + i, j * 31 + i + 1, (j + 1) * 31 + i + 1, (j + 1) * 31 + i) for j in range(3) for i in range(30)]; mesh("curtain", V, F, cu)
    tube("rod", [(wx - .78, 1.775, 2.22), (wx + .78, 1.775, 2.22)], .014, brass)
    # bed
    x0, x1, y0, y1 = BED; sheet, quilt = felt("sheet", "#f3ead9", .06, 60), felt("quilt", "#3e6fa3", .12, 70)
    for x in (x0 + .03, x1 - .07):
        for y in (y0 + .02, y1 - .09): slab("leg", (x, y, 0), (x + .07, y + .07, GAP + .05), wd2, .014)
    slab("side", (x0, y0, GAP), (x1, y0 + .04, GAP + .10), wd, .012); slab("side", (x0, y1 - .04, GAP), (x1, y1, GAP + .10), wd, .012)
    for i in range(12): slab("slat", (x0 + .06 + i * .15, y0 + .03, GAP + .012), (x0 + .15 + i * .15, y1 - .03, GAP + .03), wd, .004)
    slab("matt", (x0 + .05, y0 + .015, GAP + .06), (x1 - .02, y1 - .015, TOP), sheet, .05, seg=5); slab("foot", (x0 - .06, y0 - .01, 0), (x0 + .02, y1 + .01, .66), wd, .03, seg=4)
    V = [(x1 - .02 + d, y, z) for d in (0, .07) for i in range(17) for y in (mix(y0 - .02, y1 + .02, i / 16),) for z in (0, .86 + .16 * math.sin(PI * i / 16))]; n = 34; F = [(i * 2, i * 2 + 2, i * 2 + 3, i * 2 + 1) for i in range(16)] + [(n + i * 2, n + i * 2 + 1, n + i * 2 + 3, n + i * 2 + 2) for i in range(16)] + [(i * 2 + 1, i * 2 + 3, n + i * 2 + 3, n + i * 2 + 1) for i in range(16)] + [(0, 1, n + 1, n), (32, n + 32, n + 33, 33)]; o = mesh("head", V, F, wd, False); m = o.modifiers.new("b", "BEVEL"); m.width = .02; m.segments = 3
    pl = ball("pillow", 1, felt("pillow", "#fff8ea", .06, 50), (.17, .34, .095), 36); at(pl, TR((x1 - .24, (y0 + y1) / 2, TOP + .13)) @ RY(-.55)); R.pillow = pl
    # the quilt: a grid whose heights are set per shot by quilt()
    R.qn = (56, 40); nx, ny = R.qn; V = [(0, 0, 0)] * ((nx + 1) * (ny + 1)); F = [(i * (ny + 1) + j, (i + 1) * (ny + 1) + j, (i + 1) * (ny + 1) + j + 1, i * (ny + 1) + j + 1) for i in range(nx) for j in range(ny)]; qm = check("quiltm", "#3e6fa3", "#dfb85a", 1); ob = R.quilt = mesh("quilt", V, F, quilt); at_ = ob.data.attributes.new("patch", "FLOAT_VECTOR", "POINT"); at_.data.foreach_set("vector", [c for i in range(nx + 1) for j in range(ny + 1) for c in (i / nx * 9, j / ny * 7, 0)]); mm, nd, l, bs = base("quilts", .9); an = nd.new("ShaderNodeAttribute"); an.attribute_name = "patch"; ck = nd.new("ShaderNodeTexChecker"); ck.inputs["Scale"].default_value = 1.0; ck.inputs["Color1"].default_value = (*lin("#33638f"), 1); ck.inputs["Color2"].default_value = (*lin("#5b8fb8"), 1); l.new(an.outputs["Vector"], ck.inputs["Vector"]); l.new(ck.outputs[0], bs.inputs["Base Color"]); bs.inputs["Sheen Weight"].default_value = .4; nz = nd.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 60; bp = nd.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .25; bp.inputs["Distance"].default_value = .01; l.new(nz.outputs[0], bp.inputs["Height"]); l.new(bp.outputs[0], bs.inputs["Normal"]); ob.data.materials[0] = mm; sd = ob.modifiers.new("t", "SOLIDIFY"); sd.thickness = .022; sd.offset = 1; quilt_(R)
    # bedside table with the mushroom lamp, clock and book
    tx, ty = -.42, 1.40; lathe_t = lathe("table", [(.001, .43), (.21, .43), (.22, .445), (.21, .46), (.001, .46)], wd, 36); at(lathe_t, TR((tx, ty, 0))); at(lathe("tleg", [(.14, 0), (.10, .03), (.03, .08), (.028, .43)], wd2), TR((tx, ty, 0)))
    at(lathe("stem", [(.055, 0), (.045, .02), (.032, .08), (.036, .15)], cream), TR((tx - .03, ty, .46))); R.cap = plain("cap", "#e2543f", .45, 1.2); at(lathe("cap", [(.02, .13), (.10, .135), (.122, .155), (.112, .20), (.07, .245), (.001, .262)], R.cap, 36), TR((tx - .03, ty, .46)))
    for a, u in ((.3, .5), (1.6, .75), (3.0, .55), (4.4, .72), (5.5, .5), (2.3, .25)): r_ = .118 * math.sin(u * PI / 2); at(ball("dot", .016, plain("dots", "#fff6e2", .5, 1.0), (1, 1, .5), 14), TR((tx - .03 + r_ * math.cos(a), ty + r_ * math.sin(a), .46 + .152 + .108 * math.cos(u * PI / 2))))
    slab("book", (tx + .07, ty - .12, .46), (tx + .20, ty + .03, .485), plain("book", "#3b6d8f", .6), .006)
    # toys, rug, shelf, slippers, picture
    rg = [felt(f"rug{i}", c, .2, 60) for i, c in enumerate(("#a84f3c", "#e3b765", "#3f7160"))]; [at(lathe("rug", [(r0, .012), (r1, .012), (r1, 0)], rg[i], 48), TR((-.55, -.35, 0)) @ Matrix.Diagonal((1.35, .85, 1, 1))) for i, (r0, r1) in enumerate(((.42, .62), (.20, .42), (.0, .20)))]
    slab("shelf", (-2.38, .70, 1.25), (-2.14, 1.75, 1.29), wd, .008); [slab("bk", (-2.36, .78 + i * .075, 1.29), (-2.20, .78 + i * .075 + .062, 1.29 + h), plain(f"bk{i}", c, .7), .004) for i, (h, c) in enumerate(((.22, "#c9563f"), (.19, "#e3b765"), (.24, "#33638f"), (.20, "#8a5a9b"), (.17, "#3f7160"), (.23, "#d98a5a")))]
    tb = felt("robot", "#7f93a8", .02, 30, 0, .5); [slab("rb", a, b, m, .014) for a, b, m in (((-2.34, 1.38, 1.33), (-2.20, 1.54, 1.49), tb), ((-2.32, 1.41, 1.50), (-2.22, 1.51, 1.58), tb), ((-2.33, 1.40, 1.29), (-2.22, 1.45, 1.34), wd2), ((-2.33, 1.47, 1.29), (-2.22, 1.52, 1.34), wd2))]
    at(ball("ball", .11, plain("ballm", "#e3b765", .5), seg=28), TR((-1.95, .55, .11))); [slab("blk", a, b, plain(f"blk{i}", c, .6), .010) for i, (a, b, c) in enumerate((((-2.2, .95, 0), (-2.05, 1.10, .15), "#c9563f"), ((-2.18, 1.13, 0), (-2.03, 1.28, .15), "#33638f"), ((-2.19, 1.03, .15), (-2.05, 1.17, .29), "#e3b765")))]
    slab("pf", (-.42, 1.80, 1.35), (.10, 1.845, 1.76), wd2, .012); slab("pp", (-.385, 1.79, 1.385), (.065, 1.803, 1.725), plain("pp", "#f2dfb6", .8), 0); at(ball("carrot", .05, plain("carrot", "#e8782f", .7), (.8, .15, 1.9), 20), TR((-.16, 1.788, 1.53)) @ RY(.5)); [at(ball("leaf", .035, plain("leafm", "#4f8a4a", .7), (.5, .15, 1.6), 14), TR((-.105 + .02 * i, 1.787, 1.64)) @ RY(.2 + .4 * i)) for i in range(3)]
    slab("switch", (-.60, 1.835, 1.10), (-.52, 1.86, 1.23), cream, .008); slab("switchb", (-.572, 1.822, 1.145), (-.548, 1.84, 1.185), cream, .004)
    # light: ceiling lamp, night lamp, moon, hallway, soft fill
    R.L = dict(ceil=lamp("AREA", "ceil", (.0, -.5, 2.55), 85, "#ffd9a6", 1.1, (0, .3, 0)), key=lamp("AREA", "key", (-1.7, -1.9, 2.0), 45, "#ffe2b8", 1.0, (.6, .8, .6)), lamp=lamp("POINT", "lamp", (tx - .03, ty - .02, .80), 9, "#ff9d57", .09), moon=lamp("SPOT", "moon", (1.02, 1.74, 1.74), 0, "#8fb0ff", .12, (.55, .1, .35), (1.9, .5)), fill=lamp("AREA", "fill", (1.2, -2.4, 1.7), 14, "#7fa0e8", 2.0, (.5, .8, .5)), hall=lamp("AREA", "hall", (-1.2, 2.9, 2.2), 60, "#ffcf8f", .7, (-1.1, 1.0, .3)), rim=lamp("AREA", "rim", (.9, 1.45, 2.5), 14, "#a9c0ff", .6, (.6, .3, .4)), under=lamp("AREA", "under", (.85, 1.38, .30), 0, "#ffc07a", .5, (.85, -.3, .10)))
    # what a camera under the bed sees when it looks back into the room
    R.front = [slab("fw", (-2.5, -2.7, 0), (2.3, -2.6, 2.7), wl, 0), slab("fp", (-2.4, -2.62, .10), (2.2, -2.57, .86), wd, .008), slab("fr", (-2.4, -2.64, .85), (2.2, -2.56, .905), wd2, .01), slab("chest", (.2, -2.58, 0), (1.5, -2.15, .72), plain("chest", "#c9563f", .6), .02), slab("chestl", (.17, -2.60, .72), (1.53, -2.12, .77), cream, .012)] + [slab("dr", (.26 + .62 * i, -2.15, .08 + .31 * j), (.82 + .62 * i, -2.13, .35 + .31 * j), plain("dr", "#b5482f", .6), .012) for i in range(2) for j in range(2)]
    [setattr(o, "hide_render", True) for o in R.front]; bed = ("leg", "side", "slat", "matt", "foot", "head", "pillow", "quilt"); R.bed = [(o, o.matrix_world.copy()) for o in bpy.data.objects if o.name.split(".")[0] in bed]
    return R
def quilt_(R, body=None, pull=0., feet=.0, breathe=0., wide=0.):
    """shape of the blanket. body=(x, y, height, radius) of the one under it, pull 0..1 = pulled up to the chin"""
    x0, x1, y0, y1 = BED; nx, ny = R.qn; bx, by, bh, br = body or (1.15, .88, 0, .2); P = []; e = mix(1.30, bx + br * .9, pull if body else 0)
    for i in range(nx + 1):
        u = i / nx; x = mix(x0 + .02, e, u)
        for j in range(ny + 1):
            v = j / ny * 2 - 1; half = (y1 - y0) / 2 + .03; s = v * (half + .20); yy = max(-half, min(half, s)); drop = abs(s) - half if abs(s) > half else 0; h = TOP + .02
            if body: d2 = ((x - bx) / (br * 1.25)) ** 2 + ((yy + (y0 + y1) / 2 - by) / br) ** 2; h += bh * math.exp(-d2 * .9); lg = math.exp(-((yy + (y0 + y1) / 2 - by) / .15) ** 2 * .8); h += (.105 + feet * .03) * lg * clamp((bx - x) / .2) * clamp((x - (bx - .62)) / .10)
            h += .010 * math.sin(x * 19 + yy * 7) * math.sin(yy * 15 + x * 4) + .006 * math.sin(x * 41 + yy * 23) + breathe * .008 * math.exp(-((x - bx) ** 2) / .05); y = (y0 + y1) / 2 + yy + (math.copysign(.02 + .014 * math.sin(x * 24), s) if drop else 0); P += [x, y, h - drop - .03 * (abs(v) > .7) * (abs(v) - .7) / .3]
    R.quilt.data.vertices.foreach_set("co", P); R.quilt.data.update()
def bistro():
    """the restaurant under the bed. Everything is a thing that a hamster could find in this house"""
    B = Room(); B.obs = []; rnd = random.Random(8); before = set(bpy.data.objects); z = 0; cx, cy = .84, .84; wd, dk = wood("mini", "#7a4a2a", "#a8703f", (6, 30, 6)), plain("dark", "#2a1c18", .7); red, wh = check("cloth", "#c93f3a", "#fbf3e4", 46), plain("china", "#fbf8f0", .25); br = plain("brassm", "#e0b050", .28, metal=.9); st = plain("steel", "#b9c0c8", .3, metal=.9); fire = plain("flame", "#ffb347", 1, 12)
    slab("carpet", (cx - .52, cy - .40, .001), (cx + .52, cy + .40, .006), felt("carpetm", "#7d2733", .15, 200), .003); slab("carpet2", (cx - .49, cy - .37, .004), (cx + .49, cy + .37, .008), felt("carpetn", "#9d3440", .15, 200), .003)
    B.flames = []
    def table(x, y, s=1.0):
        at(lathe("spool", [(.030, 0), (.030, .008), (.012, .014), (.012, .055), (.030, .061), (.030, .068)], wd, 22), TR((x, y, .006))); at(lathe("clothm", [(.001, .076), (.050, .076), (.054, .072), (.060, .048), (.058, .046)], red, 32), TR((x, y, 0))); at(lathe("plate", [(.001, .0785), (.012, .0785), (.018, .082), (.0165, .083)], wh, 24), TR((x - .022, y - .018, 0))); at(lathe("plate", [(.001, .0785), (.012, .0785), (.018, .082), (.0165, .083)], wh, 24), TR((x + .024, y - .012, 0))); at(lathe("candle", [(.001, .078), (.005, .078), (.005, .100), (.001, .101)], plain("wax", "#fff3d8", .5, .4), 14), TR((x, y + .016, 0))); f = ball("flame", .0042, fire, (1, 1, 2.0), 12); B.flames.append((f, Vector((x, y + .016, .109)))); at(ball("pea", .005, plain("pea", "#7fb04a", .5), seg=10), TR((x - .022, y - .018, .085))); at(ball("cheese", .008, plain("cheese", "#f2c14a", .5), (1, .8, .6), 6), TR((x + .024, y - .012, .087)))
    B.tables = [(cx - .125, cy - .13), (cx + .135, cy - .05), (cx - .165, cy + .13)]; [table(*t) for t in B.tables]
    def stool(x, y): at(lathe("cork", [(.001, 0), (.020, 0), (.023, .038), (.001, .038)], plain("cork", "#c79a63", .9), 18), TR((x, y, .006)))
    B.seats = [(cx - .135, cy - .045), (cx + .150, cy + .035), (cx - .24, cy + .13)]; [stool(*t) for t in B.seats]
    # counter of dominoes and books, stove of a tea light, pots, bell, sign
    kx, ky = cx + .045, cy + .29; slab("bar", (kx - .16, ky - .03, .006), (kx + .16, ky + .03, .085), wd, .004); slab("barT", (kx - .17, ky - .04, .085), (kx + .17, ky + .04, .094), dk, .003); [slab("domino", (kx - .15 + i * .052, ky - .038, .012), (kx - .15 + i * .052 + .046, ky - .030, .080), wh, .002) for i in range(6)]; [at(ball("pip", .0036, dk, (1, .3, 1), 8), TR((kx - .15 + i * .052 + .023 + a, ky - .0385, .046 + b))) for i in range(6) for a, b in ((-.01, .018), (.01, .018), (0, -.018), (.01, -.026), (-.01, -.010))[: 2 + (i * 7) % 4]]
    at(lathe("bell", [(.020, 0), (.020, .003), (.017, .010), (.009, .017), (.001, .019)], br, 24), TR((kx - .12, ky - .012, .094))); B.bell = at(ball("bellb", .0036, br, seg=10), TR((kx - .12, ky - .012, .1155))); at(lathe("pot", [(.001, 0), (.022, 0), (.024, .028), (.026, .029), (.0245, .0265), (.001, .024)], st, 24), TR((kx + .03, ky + .004, .100))); B.pan = at(lathe("pan", [(.001, 0), (.026, 0), (.030, .008), (.028, .008), (.025, .0025), (.001, .0025)], dk, 24), TR((kx + .105, ky, .100))); B.panh = at(tube("panh", [(0, 0, 0), (.028, 0, .003), (.055, 0, .005)], .0032, dk), TR((kx + .133, ky, .1055)))
    at(lathe("pancake", [(.001, 0), (.019, 0), (.021, .002), (.019, .004), (.001, .004)], plain("pancakem", "#d99a4e", .7), 22), TR((kx + .105, ky, .1035))); B.stack = [at(lathe("pancake", [(.001, 0), (.019, 0), (.021, .0025), (.019, .005), (.001, .005)], plain("pancakem", "#d99a4e", .7), 22), TR((kx - .055, ky + .002, .0965 + i * .0052)) @ RZ(i)) for i in range(5)]; at(ball("butter", .006, plain("butter", "#ffe07a", .4), (1, 1, .5), 6), TR((kx - .055, ky + .002, .125)))
    slab("sign", (kx - .13, cy + .375, .19), (kx + .13, cy + .383, .285), dk, .004); slab("signf", (kx - .137, cy + .380, .183), (kx + .137, cy + .388, .292), wd, .004); c = bpy.data.curves.new("name", "FONT"); c.body = "CHEZ CRUMB"; c.size = .033; c.align_x = "CENTER"; c.align_y = "CENTER"; c.extrude = .0008; o = bpy.data.objects.new("name", c); bpy.context.scene.collection.objects.link(o); c.materials.append(plain("chalk", "#ffe9b8", .8, 1.6)); o.matrix_world = TR((kx, cy + .3735, .238)) @ RX(PI / 2)
    # a string of lights along the slats and back wall of cloth
    P = [Vector((cx - .52 + 1.04 * i / 60, cy - .33 + .06 * math.sin(i * .21), .318 - .030 * abs(math.sin(i * PI / 12)))) for i in range(61)]; tube("wire", P, .0016, dk, 6); cols = ("#ffd27a", "#ff9a6a", "#ffe7a8", "#ffc05a"); B.bulbs = [at(ball("bulb", .0085, plain(f"bulb{i % 4}", cols[i % 4], 1, 9), (1, 1, 1.25), 12), TR(P[i * 3 + 2] + Vector((0, 0, -.010)))) for i in range(19)]; P2 = [p + Vector((0, .52, 0)) for p in P]; tube("wire", P2, .0016, dk, 6); B.bulbs += [at(ball("bulb", .0085, plain(f"bulb{i % 4}", cols[i % 4], 1, 9), (1, 1, 1.25), 12), TR(P2[i * 3 + 2] + Vector((0, 0, -.010)))) for i in range(19)]
    V = [(cx - .60 + 1.20 * i / 80, cy + .41 + .012 * math.sin(i * .9), zz) for zz in (.0, .335) for i in range(81)]; mesh("drape", V, [(i, i + 1, 82 + i, 81 + i) for i in range(80)], felt("drapem", "#5a2530", .1, 150))
    B.L = [lamp("POINT", "tea", (cx - .10, cy - .10, .26), 2.2, "#ffb060", .05), lamp("POINT", "tea2", (kx, cy + .16, .24), 2.0, "#ff9f4d", .04), lamp("AREA", "front", (cx - .12, cy - .62, .30), 3.2, "#ffd9ac", .3, (cx, cy, .08))]
    B.lights = [(l, l.data.energy) for l in B.L]; B.obs = [o for o in bpy.data.objects if o not in before]
    return B
def socks():
    """the curtain of forgotten socks along the front of the bed: closed it hides the restaurant, open it frames it"""
    C = []; cols = ("#e8dcc6", "#c9563f", "#e3b765", "#5b8fb8", "#8a5a9b", "#e8dcc6", "#3f7160", "#d98a5a", "#5b8fb8", "#c9563f", "#e8dcc6", "#e3b765")
    for i, c in enumerate(cols):
        P, R_ = curve([(0, 0, 0), (0, 0, -.10), (0, -.004, -.19), (.012, -.012, -.235), (.055, -.014, -.255), (.085, -.012, -.250)], [.030, .031, .033, .036, .031, .020], 6); V, F = tubeV(P, R_, 16); V = [(x, y * .55, z) for x, y, z in V]; o = mesh("sock", V, F, felt(f"sock{i % 7}", c, .3, 130)); cf = lathe("cuffs", [(.031, 0), (.035, -.004), (.035, -.026), (.031, -.030)], felt("sockc", "#fbf3e4", .3, 130), 18); cf.parent = o; cf.matrix_local = Matrix.Diagonal((1, .6, 1, 1)); C.append((o, i))
    return C
def hang(C, t, open_=0., sway=0., lift=0.):
    """open_ 0..1: the socks slide to both sides"""
    n = len(C); x0, x1 = BED[0] + .16, BED[1] - .20
    for o, i in C:
        u = (i + .5) / n; x = mix(x0, x1, u); side = x0 + .03 + .035 * i if u < .5 else x1 - .03 - .035 * (n - 1 - i); open_i = min(max(open_ * 1.45 - .45 * abs(u - .5) * 2, 0), 1); k = open_i * open_i * (3 - 2 * open_i); o.matrix_world = TR((mix(x, side, k), BED[2] + .055 + .012 * (i % 2), .325 + lift)) @ RY(.05 * math.sin(t * .11 + i) * (1 + sway * 3) + .35 * math.sin(PI * open_) * (1 if u < .5 else -1)) @ RZ(PI if i % 3 == 1 else 0)

def props():
    """small things people hold; every one is an object at the origin, y = away from the holder's palm, z = up"""
    P = {}; st = plain("silver", "#dfe5ec", .22, metal=1); pp = plain("menu", "#7a1f2b", .6); wh = plain("paper", "#fff6e2", .8)
    def group(name, L): e = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(e); [setattr(o, "parent", e) for o in L]; P[name] = (e, L)
    group("fork", [tube("fk", [(0, 0, -.030), (0, 0, .020)], .0024, st), slab("fk", (-.0075, -.0012, .019), (.0075, .0012, .025), st, .001)] + [tube("fk", [(x, 0, .024), (x, 0, .043)], .0013, st, 6) for x in (-.006, -.002, .002, .006)])
    P["fork"][1].extend(paw := [ball("paw", .0125, felt("pawf", "#e09a3c", .3, 160), seg=18), *[ball("paw", .0052, felt("pawf", "#e09a3c", .3, 160), seg=12) for _ in range(3)], tube("pawa", [(0, .006, -.028), (0, .030, -.036), (0, .100, -.034)], .0085, felt("pawa", "#f4efe6", .2, 160))]); P["paw"] = (None, paw)   # Crumb's own hand and sleeve: only shown when he holds it himself
    for o, q in zip(paw[:4], ((0, .002, -.026), (-.0055, -.0085, -.022), (0, -.0095, -.026), (.0050, -.0085, -.030))): o.location = q
    for o in paw: o.parent = P["fork"][0]
    group("menu", [slab("mn", (-.11, -.012, 0), (.11, 0, .30), pp, .008), slab("mn", (-.09, -.016, .02), (.09, -.011, .28), wh, .003)] + [slab("mn", (-.06, -.0185, z), (.06, -.0155, z + .010), pp, .001) for z in (.07, .10, .13, .16, .19)] + [slab("mn", (-.035, -.0185, .235), (.035, -.0155, .255), pp, .001)])
    group("cup", [lathe("cp", [(.001, 0), (.022, 0), (.030, .035), (.027, .035), (.020, .004), (.001, .004)], plain("china2", "#fbf8f0", .25), 24), lathe("cp", [(.001, .029), (.026, .029)], plain("coffee", "#3a2114", .2), 24)])
    return P
