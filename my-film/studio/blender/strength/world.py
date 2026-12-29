"""Sets and props of "What If You Had Superhuman Strength but Your Bones Stayed Normal?".  Imported by film.py after setup().
Sets: street (golden hour, one small parked car) and lab (the big arm that shows how a lever works).  The first helpers come from ../shadow/world.py."""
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
WINL = glow("winwarm", "#ffc65c", 1.05); DR = random.Random(23)   # own dice, so new details never move the old ones
def shade(h, k): return "#" + "".join(f"{int(clamp(int(h[i:i + 2], 16) * k, 0, 255)):02x}" for i in (1, 3, 5))
def ramp(n, stops):
    r = n.new("ShaderNodeValToRGB"); e = r.color_ramp.elements; e[0].position, e[0].color = stops[0][0], (*lin(stops[0][1]), 1); e[1].position, e[1].color = stops[-1][0], (*lin(stops[-1][1]), 1)
    for p, h in stops[1:-1]: q = e.new(p); q.color = (*lin(h), 1)
    return r
def asphalt():
    """dark road with worn patches and small light and dark stones"""
    m, n, l = L._mat("asphalt"); b = n["Principled BSDF"]; b.inputs["Roughness"].default_value = .8; g = n.new("ShaderNodeNewGeometry"); a = n.new("ShaderNodeTexNoise"); a.inputs["Scale"].default_value = .9; a.inputs["Detail"].default_value = 6; r = ramp(n, [(.36, "#403b50"), (.50, "#565066"), (.64, "#6f677c")])
    v = n.new("ShaderNodeTexVoronoi"); v.inputs["Scale"].default_value = 17; s = ramp(n, [(0, "#ffffff"), (.17, "#d8d4e0"), (.24, "#808080"), (1, "#606060")]); x = n.new("ShaderNodeMix"); x.data_type = "RGBA"; x.blend_type = "OVERLAY"; x.inputs[0].default_value = .55; I = [q for q in x.inputs if q.type == "RGBA"]
    l.new(g.outputs["Position"], a.inputs["Vector"]); l.new(g.outputs["Position"], v.inputs["Vector"]); l.new(a.outputs[0], r.inputs[0]); l.new(v.outputs["Distance"], s.inputs[0]); l.new(r.outputs[0], I[0]); l.new(s.outputs[0], I[1]); l.new([q for q in x.outputs if q.type == "RGBA"][0], b.inputs["Base Color"]); return m
def cloudmat():
    """clouds: warm on top, violet underneath"""
    m, n, l = L._mat("cloud"); out = n["Material Output"]; n.remove(n["Principled BSDF"]); g = n.new("ShaderNodeNewGeometry"); s = n.new("ShaderNodeSeparateXYZ"); r = ramp(n, [(0, "#a07fae"), (.35, "#e09a9c"), (.8, "#ffd9a8")]); k = n.new("ShaderNodeMapRange"); k.inputs[1].default_value = -.7; k.inputs[2].default_value = 1; e = n.new("ShaderNodeEmission")
    l.new(g.outputs["Normal"], s.inputs[0]); l.new(s.outputs[2], k.inputs[0]); l.new(k.outputs[0], r.inputs[0]); l.new(r.outputs[0], e.inputs[0]); l.new(e.outputs[0], out.inputs[0]); return m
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
    S((w + .13, .07, h + .12), (x, y + .02, z), TRIM, hull=.02); S((w, .06, h), (x, y - .03, z), WINL, hull=0)
    [S((w * .20, .02, h), (x + g * w * .40, y - .062, z), "#d8705a", hull=0) for g in (-1, 1)]; S((w, .02, h * .14), (x, y - .064, z + h * .43), "#e88a6a", hull=0)
    S((.035, .05, h), (x, y - .06, z), "#a87a4a", hull=0); S((w, .05, .035), (x, y - .06, z + h * .12), "#a87a4a", hull=0); S((w + .26, .2, .08), (x, y - .06, z - h / 2 - .08), TRIM, hull=.02)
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
# ------------------------------------------------------------------ street
def tree(x, y, h=2.6, k=1.):
    rod((x, y, 0), (x + .05, y, h * .62), .11 * k, "#7a4a30", .02)
    for dx, dy, dz, r, c in ((0, 0, 0, .78, "#5f9a4c"), (-.52, -.1, -.22, .52, "#4c8a42"), (.55, .05, -.18, .56, "#6aa852"), (.1, -.25, .42, .56, "#78b45a"), (-.22, -.35, .05, .46, "#6aa852")): at(ball("tr", r * k, tn(c), .02), x + dx * k, y + dy * k, h * .82 + dz * k)
def house(x, y, w, h, c, roof, door, sh, floors=2):
    S((w, 3, h), (x, y + 1.5, h / 2), c, hull=.03); S((w + .1, 3.1, .34), (x, y + 1.5, .17), "#a98d72", hull=.02); S((w + .24, 3.2, .16), (x, y + 1.5, h), TRIM, hull=.02)
    b = bmesh.new(); V = [b.verts.new(q) for q in ((-w / 2 - .22, -.25, 0), (w / 2 + .22, -.25, 0), (w / 2 + .22, 3.2, 0), (-w / 2 - .22, 3.2, 0), (-w / 2 + .5, 1.4, 1.25), (w / 2 - .5, 1.4, 1.25))]
    for f in ((0, 1, 5, 4), (1, 2, 5), (2, 3, 4, 5), (3, 0, 4), (3, 2, 1, 0)): b.faces.new([V[q] for q in f])
    bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); at(obj("roof", b, tn(roof), .03, False), x, y, h + .08); S((.34, .34, .9), (x + w * .28, y + 1.0, h + 1.0), "#b06a4a", hull=.02)
    S((.46, .46, .12), (x + w * .28, y + 1.0, h + 1.46), "#d8b08a", hull=.02); n = int(h / .27)
    for i in range(1, n): S((w + .01, .022, .036), (x, y, i * h / n), shade(c, .66), hull=0); S((w + .006, .016, h / n - .04), (x, y, (i + .5) * h / n), shade(c, DR.choice((.92, 1, 1.07))), hull=0)   # wooden boards
    for sx in (-1, 1): S((.16, .05, h), (x + sx * (w / 2 - .06), y - .01, h / 2), TRIM, hull=.014)
    for j in range(8):   # rows of roof tiles
        t = (j + .5) / 8; hw = mix(w / 2 + .20, w / 2 - .50, t); k = int(2 * hw / .36); tw = 2 * hw / k
        for i in range(k + j % 2):
            a, b_ = max(-hw, -hw + (i - .5 * (j % 2)) * tw), min(hw, -hw + (i + 1 - .5 * (j % 2)) * tw); S((b_ - a - .02, .29, .05), (x + (a + b_) / 2, y - .27 + 1.65 * t, h + .11 + 1.25 * t), shade(roof, DR.choice((.80, .92, 1.0, 1.12, 1.24))), hull=.02, rot=(.58, 0, 0))
    d = x - w * .26; S((.86, .1, 1.75), (d, y - .02, 1.05), TRIM, hull=.02); S((.68, .08, 1.62), (d, y - .07, 1.0), door, hull=.015); S((.40, .04, .34), (d, y - .12, 1.48), WIN, hull=.012); at(ball("kn", .04, tn("#ffd34a"), .01), d + .24, y - .13, .98); S((1.1, .6, .16), (d, y - .3, .08), "#c4ae92", hull=.018); S((1.15, .5, .08), (d, y - .22, 2.08), roof, hull=.02)
    window(x + w * .20, y, 1.32, .82, .95, False, box=True, sh=sh)
    for q in ((-.26, .20) if floors > 1 else ()): window(x + w * q, y, 3.05, .70, .92, False, sh=sh)
with Set("street"):
    S((26, 7.0, .2), (0, -1.5, -.115), asphalt(), hull=0)           # road
    for i in range(70): x, y = rnd.uniform(-7, 9), rnd.uniform(-4.4, 1.7); S((rnd.uniform(.10, .34), rnd.uniform(.05, .13), .012), (x, y, -.012), rnd.choice(["#646073", "#524d5e", "#6a6678"]), hull=0, rot=(0, 0, rnd.uniform(-.2, .2)))
    for i in range(-5, 7): S((1.0, .13, .012), (i * 1.9 + .3, -2.7, -.006), "#f2e3b4", hull=0)
    S((26, .24, .30), (0, 2.02, .03), "#cbb79c", hull=.014); S((26, 1.7, .26), (0, 2.98, .02), "#b9a58c", hull=0)
    for i in range(-10, 14): S((.02, 1.66, .01), (i * .95, 2.98, .152), "#8f7d6a", hull=0)
    S((26, 6, .24), (0, 6.6, .03), "#7fa85a", hull=0); [at(cone("gr", .05, rnd.uniform(.12, .24), tn(rnd.choice(["#6a9a4c", "#8ab864", "#5f8c46"])), .006), rnd.uniform(-7, 9), rnd.uniform(3.9, 4.7), .14) for _ in range(110)]
    house(-4.7, 5.3, 3.7, 4.0, "#d98a64", "#7a4058", "#3f6f8a", "#4a5a86"); house(-.4, 5.5, 3.8, 4.3, "#efcf8e", "#4f6f9a", "#b0453c", "#4f8290"); house(4.0, 5.3, 3.8, 3.9, "#8fb8a8", "#a34a3c", "#6a4a7a", "#efe2c0"); house(8.4, 5.4, 3.7, 4.2, "#d6a0a0", "#5a4a70", "#3f7a6a", "#5a4a70")
    for x0, x1 in ((-6.8, -5.95), (-4.9, -2.05), (-.80, 2.35), (3.65, 6.8)):  # picket fences with a gap in front of every door
        [rod((x0, 4.05, z), (x1, 4.05, z), .028, "#fff2d8", .01) for z in (.42, .72)]; n = int((x1 - x0) / .21); [(S((.11, .045, .72), (x0 + (i + .5) * (x1 - x0) / n, 4.01, .50), "#fff2d8", hull=.012)) for i in range(n)]
    tree(-2.55, 3.35, 3.0); tree(5.6, 3.3, 3.3, 1.1)
    rod((2.55, 2.35, .1), (2.55, 2.35, 3.5), .05, "#3a3448", .014); rod((2.55, 2.35, 3.48), (2.0, 2.2, 3.62), .035, "#3a3448", .012); at(cone("ls", .2, .18, tn("#3a3448"), .014), 1.95, 2.18, 3.52); at(ball("lb", .11, LGLASS, .012), 1.95, 2.18, 3.50)
    rod((-1.25, 2.4, .1), (-1.25, 2.4, .95), .035, "#7a5a44", .012); S((.26, .42, .24), (-1.25, 2.36, 1.06), "#4a78bc", hull=.018); S((.03, .03, .2), (-1.09, 2.28, 1.24), "#e2483c", hull=.01)   # letter box
    at(cyl(.13, .52, "#e2483c", .02), 4.3, 2.35, .38); at(ball("hy", .13, tn("#e2483c"), .02, sub=2), 4.3, 2.35, .66); [rx(at(cyl(.055, .36, "#ffd34a", .014), 4.3, 2.35, .48), a) for a in (PI / 2,)]
    for x, c in ((-3.55, "#4c8a5a"), (-3.05, "#4a78bc")): S((.40, .42, .72), (x, 2.75, .50), c, hull=.02); S((.46, .48, .08), (x, 2.74, .90), c, hull=.018)
    [at(ball("hd", rnd.uniform(.24, .34), tn(rnd.choice(["#4c8a42", "#5f9a4c", "#437c40"])), .018, sub=2), 6.2 + i * .33, 3.9, .38) for i in range(8)]
    U = DR.uniform
    for i in range(-20, 22): S((.03, .25, .306), (i * .62, 2.02, .032), "#7d6c60", hull=0)   # joints between the kerb stones
    for x, y, a, n in ((-2.6, -1.9, .3, 9), (.2, -2.1, -.25, 8), (1.2, 1.0, .1, 9), (-1.9, 1.1, -.2, 8), (3.6, -1.4, .5, 8), (-4.6, -.6, .1, 8)):   # cracks in the road
        for i in range(n): a += U(-.75, .75); q = U(.12, .26); S((q + .02, .024 * (1 - i / n) + .010, .006), (x + math.cos(a) * q / 2, y + math.sin(a) * q / 2, -.010), "#29243a", hull=0, rot=(0, 0, a)); x += math.cos(a) * q; y += math.sin(a) * q; a *= .8
    at(cyl(.36, .012, "#2f2a3e", 0, seg=30), -.55, -1.75, -.010); at(cyl(.31, .014, "#77718a", 0, seg=30), -.55, -1.75, -.008); [S((.46, .035, .006), (-.55, -1.75 + q * .10, .001), "#3d374e", hull=0) for q in (-1.5, -.5, .5, 1.5)]   # manhole cover
    for i in range(90):   # fallen leaves, none where the kitten and the hands need room
        x, y = U(-6, 7), DR.choice((U(-3.6, 1.8), U(1.45, 1.86), U(2.2, 3.7)))
        if -1.9 < x < .9 and -1.0 < y < .6: continue
        S((U(.07, .12), U(.04, .06), .008), (x, y, .165 if y > 2.1 else -.004), DR.choice(("#f0a032", "#e0662e", "#f6cf4a", "#b8482e")), hull=.006, rot=(U(-.25, .25), U(-.2, .2), U(0, 3.1)))
    for i in range(46):   # bushes and flowers in front of the fences
        x = -6.6 + i * .29
        if any(abs(x - q) < .62 for q in (-5.45, -1.40, 3.0)): continue
        r = U(.13, .23); at(ball("bu", r, tn(DR.choice(("#3f7d40", "#4f934a", "#68a850"))), .018, sub=2), x, 3.80, .16 + r * .7)
        for _ in range(4): at(ball("fw", U(.032, .05), tn(DR.choice(("#ff6f8f", "#ffd84a", "#fff4e0", "#c47cf0"))), .008, sub=1), x + U(-r, r) * .8, 3.80 - r * .92, .16 + r * U(.5, 1.4))
    for x in (-3.95, 4.80): rod((x, 2.45, .1), (x, 2.45, 4.75), .065, "#6b4530", .018); S((.9, .09, .09), (x, 2.45, 4.45), "#6b4530", hull=.016)   # poles with a string of lights over the street
    CB = [glow("bulb" + h, h, 1.25) for h in ("#ffd257", "#ff7a5a", "#ffe9a8", "#6fe0d0")]; W_ = [Vector((mix(-3.95, 4.80, i / 40), 2.40, 4.45 - .55 * (1 - (i / 20 - 1) ** 2))) for i in range(41)]
    for i in range(40): rod(W_[i], W_[i + 1], .013, "#2c2438", 0)
    for i in range(1, 40, 2): at(cyl(.032, .06, "#2c2438", 0, seg=10), W_[i].x, 2.40, W_[i].z - .04); at(ball("bl", .078, CB[(i // 2) % 4], .014, sub=2), W_[i].x, 2.40, W_[i].z - .13)
    CL = cloudmat(); sky_ = []
    for x, z, k in ((1, 27, 1.0), (15, 33, 1.25), (22, 23, .9), (-13, 31, 1.1), (-22, 21, 1.0), (36, 29, 1.2), (6, 40, .8), (-34, 29, 1.2), (48, 21, 1.1)):
        for dx, dz, r in ((0, 0, 2.3), (-2.4, -.5, 1.7), (2.5, -.4, 1.9), (-4.3, -.9, 1.1), (4.6, -.9, 1.2), (1.1, .9, 1.8), (-1.2, .7, 1.6)): sky_.append(at(ball("cl", r * k, CL, 0, scale=(1.25, .5, .8), sub=4), x + dx * k, 45 + dz, z + dz * k))
    for o in sky_: o.visible_shadow = False
merge_later = ("street",)

# ------------------------------------------------------------------ the car.  Origin: where the back wheel touches the road; the front points to -x
def extr(pts, y0, y1, h, hull=.03):
    """a side view (x, z) pushed through the width"""
    b = bmesh.new(); A = [b.verts.new((x, y0, z)) for x, z in pts]; B = [b.verts.new((x, y1, z)) for x, z in pts]; n = len(pts); b.faces.new(A); b.faces.new(B[::-1]); [b.faces.new((A[i], A[(i + 1) % n], B[(i + 1) % n], B[i])) for i in range(n)]
    bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); bmesh.ops.triangulate(b, faces=[f for f in b.faces if len(f.verts) > 4]); return obj("ex", b, h if not isinstance(h, str) else tn(h), hull, False)
def rnd_poly(P, r=.12, k=5):
    """round the corners of a side view"""
    o = []; n = len(P)
    for i in range(n):
        a, p, c = Vector(P[i - 1]), Vector(P[i]), Vector(P[(i + 1) % n]); q = min(r, (a - p).length * .45, (c - p).length * .45); u, v = p + (a - p).normalized() * q, p + (c - p).normalized() * q; o += [tuple((1 - t) ** 2 * u + 2 * t * (1 - t) * p + t * t * v) for t in [j / k for j in range(k + 1)]]
    return o
RED, GLS = "#e0503c", glow("glass", "#3f5f86", 1); HLT = glow("headl", "#fff2b8", 1.25); BUMP = dict(under=(-2.12, .26, .27), hood=(-2.33, .24, .74), bump=(-2.36, .24, .45)); WH = [(0, .30), (-1.72, .30)]
def carpaint():
    """glossy red that is deep below and bright on top, with road dust along the bottom; it sticks to the car when the car moves"""
    m, n, l = L._mat("carpaint"); b = n["Principled BSDF"]; b.inputs["Roughness"].default_value = .24; t = n.new("ShaderNodeTexCoord"); s = n.new("ShaderNodeSeparateXYZ"); k = n.new("ShaderNodeMapRange"); k.inputs[2].default_value = 1.6; r = ramp(n, [(.18, "#8e1c2a"), (.36, "#cf2c2c"), (.56, "#ee4632"), (.66, "#ff6a42"), (1, "#ff7a4a")])
    if "Coat Weight" in b.inputs: b.inputs["Coat Weight"].default_value = .6
    q = n.new("ShaderNodeTexNoise"); q.inputs["Scale"].default_value = 7; q.inputs["Detail"].default_value = 6; h = n.new("ShaderNodeMapRange"); h.inputs[1].default_value = .30; h.inputs[2].default_value = .52; h.inputs[3].default_value = .62; h.inputs[4].default_value = 0; u = n.new("ShaderNodeMath"); u.operation = "MULTIPLY"; x = n.new("ShaderNodeMix"); x.data_type = "RGBA"; I = [c for c in x.inputs if c.type == "RGBA"]; I[1].default_value = (*lin("#b08a62"), 1)
    l.new(t.outputs["Object"], s.inputs[0]); l.new(s.outputs[2], k.inputs[0]); l.new(k.outputs[0], r.inputs[0]); l.new(t.outputs["Object"], q.inputs["Vector"]); l.new(s.outputs[2], h.inputs[0]); l.new(h.outputs[0], u.inputs[0]); l.new(q.outputs[0], u.inputs[1]); l.new(u.outputs[0], x.inputs[0]); l.new(r.outputs[0], I[0]); l.new([c for c in x.outputs if c.type == "RGBA"][0], b.inputs["Base Color"]); return m
def band(x, z, r0, r1, a0, a1, y0, y1, h, hull=.016, n=28):
    """a flat piece of a ring in the side view"""
    A = [a0 + (a1 - a0) * i / n for i in range(n + 1)]; b = bmesh.new(); V = [[b.verts.new((x + r * math.cos(a), y, z + r * math.sin(a))) for r, y in ((r0, y0), (r1, y0), (r1, y1), (r0, y1))] for a in A]
    [b.faces.new((p[i], p[(i + 1) % 4], q[(i + 1) % 4], q[i])) for p, q in zip(V, V[1:]) for i in range(4)]; b.faces.new(V[0]); b.faces.new(V[-1][::-1]); bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); return obj("bd", b, h if not isinstance(h, str) else tn(h), hull, False)
def grow(P, k): cx, cz = sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P); return [(cx + (x - cx) * k, cz + (z - cz) * k) for x, z in P]
CHR, CREAM = "#e6e4f0", "#fff0d2"; SHN, GLO = glow("shine", "#a9cdee", 1), glow("gloss", "#ffc0a0", 1)
with Set("car"):
    RED = carpaint(); W2 = .66; body = [(-2.28, .30), (-2.32, .72), (-2.10, .90), (-1.52, .98), (.38, 1.0), (.52, .86), (.52, .54), (.30, .34)]; extr(rnd_poly(body, .14), -W2, W2, RED)   # the tail is cut up at the bottom: it must clear the road when the nose is lifted
    extr(rnd_poly([(-1.62, .92), (-1.10, 1.50), (.12, 1.52), (.44, .94)], .16), -W2 + .07, W2 - .07, RED); extr(rnd_poly([(-1.06, 1.50), (-.98, 1.57), (.02, 1.58), (.12, 1.50)], .05), -W2 + .12, W2 - .12, "#fff0dc", .02)
    for sy in (-1, 1):
        side = lambda P, a, b, h, hull=.014, r=.05: extr(rnd_poly(P, r), min(sy * a, sy * b), max(sy * a, sy * b), h, hull)
        for q in ([(-1.40, 1.00), (-1.02, 1.42), (-.62, 1.43), (-.62, 1.00)], [(-.52, 1.00), (-.52, 1.43), (.04, 1.43), (.28, 1.00)]): side(grow(q, 1.10), .59, .608, CHR, .014, .07); side(q, .59, .618, GLS, 0, .07)   # windows in bright frames
        for q in ([(-1.20, 1.08), (-.98, 1.35), (-.89, 1.35), (-1.11, 1.08)], [(-1.04, 1.08), (-.82, 1.35), (-.79, 1.35), (-1.01, 1.08)], [(-.36, 1.08), (-.14, 1.35), (-.03, 1.35), (-.25, 1.08)]): side(q, .61, .624, SHN, 0, .01)   # reflections
        side([(-1.27, .36), (-1.27, .66), (-.45, .66), (-.45, .36)], .65, .674, CREAM, .010); side([(-2.24, .725), (-2.24, .765), (.46, .765), (.46, .725)], .65, .684, CHR, .010, .015); side([(-2.02, .855), (-1.90, .885), (.20, .905), (.34, .875)], .65, .667, GLO, 0, .01)   # cream door panel, chrome strip, painted shine
        yy = sy * (W2 + .018); [rod((x, yy, .34), (x, yy, .97), .010, toonrig.INKM, 0) for x in (-1.24, -.57)]; S((.19, .05, .045), (-.72, sy * (W2 + .025), .82), CHR, hull=.02); at(ball("ti", .045, tn("#ffa02e"), .014, scale=(1.3, .5, .8)), -2.17, sy * W2, .64)
        [rx(at(cyl(.40, .05, "#1d1828", 0, seg=30), x, sy * (W2 - .005), z + .04)) for x, z in WH]; [band(x, z + .04, .385, .455, .14 if x == 0 else -.10, PI + .10, sy * .60, sy * .735, RED) for x, z in WH]
        for x, z in WH:
            c = sy * .60; rx(at(cyl(.285, .21, "#2a2634", .02, seg=36), x, c, z)); band(x, z, .20, .285, 0, 2 * PI, c + sy * .10, c + sy * .118, "#37323f", 0, 40); band(x, z, .192, .226, 0, 2 * PI, c + sy * .10, c + sy * .126, CREAM, 0, 40)
            [S((.050, .20, .030), (x + .288 * math.sin(a), c, z + .288 * math.cos(a)), "#3d3848", hull=.012, rot=(0, a, 0)) for a in [i * PI / 11 for i in range(22)]]
            rx(at(cyl(.188, .23, CHR, .014, seg=30), x, c, z)); rx(at(cyl(.150, .24, "#3a3547", 0, seg=30), x, c, z)); [S((.058, .03, .135), (x + .092 * math.sin(a), c + sy * .118, z + .092 * math.cos(a)), CHR, hull=.010, rot=(0, a, 0)) for a in [i * PI / 2.5 for i in range(5)]]; rx(at(cyl(.052, .28, "#e8402e", .012, seg=18), x, c, z))
        o = cyl(.175, .10, CHR, .022, seg=28); o.rotation_mode = "XYZ"; o.rotation_euler = (0, PI / 2, 0); at(o, -2.29, sy * .44, .71); at(ball("hl", .145, HLT, .016, scale=(.45, 1, 1)), -2.34, sy * .44, .71); at(ball("tl", .08, tn("#ff8a3c"), .016, scale=(.5, 1, 1.3)), .52, sy * .48, .72); S((.10, .06, .10), (-1.30, sy * (W2 + .06), 1.02), RED, hull=.016)
    o = S((.03, 1.08, .56), (-1.36, 0, 1.20), GLS, hull=.012); o.rotation_mode = "XYZ"; o.rotation_euler = (0, .72, 0)
    extr(rnd_poly([(-2.42, .33), (-2.42, .51), (-2.26, .51), (-2.26, .33)], .06), -.70, .70, CHR, .03); S((.03, 1.30, .045), (-2.425, 0, .42), "#3a3547", hull=0); S((.12, 1.34, .16), (.54, 0, .60), "#e8e4ee", hull=.022); [S((.03, .56, .035), (-2.31, 0, z), "#4a4054", hull=0) for z in (.60, .67, .74)]; S((.02, .36, .13), (-2.41, 0, .43), "#fff8e0", hull=.01)
    S((2.3, 1.1, .1), (-.86, 0, .27), "#463f56", hull=0)
    for x, z in WH: rod((x, -.52, z - .06), (x, .52, z - .06), .050, "#8d879c", .016); at(ball("df", .10, tn("#6f6980"), .016, sub=2), x, 0, z - .05)   # axles
    for x in (-1.36, -1.02, -.68, -.34): S((.09, 1.08, .05), (x, 0, .205), "#5f5872", hull=.014)   # ribs under the floor
    rod((-1.45, -.30, .185), (.18, -.30, .20), .034, "#b9b2c4", .014); o = cyl(.085, .52, "#a59db2", .018, seg=20); o.rotation_mode = "XYZ"; o.rotation_euler = (0, PI / 2, 0); at(o, -.62, -.30, .175)   # exhaust pipe

# ------------------------------------------------------------------ the kitten: small pieces around its own origin, looking at the camera (-y)
FUR, FUR2 = "#f2a04a", "#fff0d8"; KEY_ = glow("kiteye", "#eaff9a", 1.25); PUP = glow("kitpup", "#17121f", 1); PINK = tn("#ff9a9a")
KIT = {}
def piece(k, o, *loc): at(o, *loc); KIT.setdefault(k, []).append(o)
def fur_stripe(R, P, w, lift=1.012, n=14):
    """a painted stripe that lies on an egg-shaped body: R = the three half sizes, P(t) = direction at t 0..1, w = half width; pointed at both ends, never thicker than the outline"""
    b = bmesh.new(); V = []
    for i in range(n + 1):
        t = i / n; d = Vector(P(t)).normalized(); e = (Vector(P(min(t + .02, 1))) - Vector(P(max(t - .02, 0)))).normalized(); s = d.cross(e).normalized(); q = w * max(.04, math.sin(PI * t)) ** .7
        V.append([b.verts.new([c * r * lift for c, r in zip((d + s * q * j).normalized(), R)]) for j in (-1, -.5, 0, .5, 1)])
    for p, q in zip(V, V[1:]): [b.faces.new((p[j], p[j + 1], q[j + 1], q[j])) for j in range(4)]
    return obj("kst", b, tn("#c26a22"), 0)
piece("body", ball("kb", .115, tn(FUR), .014, scale=(.95, 1.05, 1.05)), 0, .03, .125); piece("body", ball("kc", .075, tn(FUR2), .0, scale=(.85, .6, 1.1)), 0, -.055, .115)
[piece("body", fur_stripe((.109, .121, .121), lambda t, sx=sx, u=u: (sx * math.cos(-.75 + 1.9 * t), math.sin(-.75 + 1.9 * t), u), .13), 0, .03, .125) for sx in (-1, 1) for u in (-.12, .40)]
piece("head", ball("kh", .118, tn(FUR), .014, scale=(1.12, .95, .95)), 0, -.03, .30); piece("head", ball("km", .05, tn(FUR2), 0, scale=(1.3, .7, .8)), 0, -.125, .268); piece("head", ball("kn", .015, PINK, .005), 0, -.165, .285)
for sx in (-1, 1): o = cone("ke", .050, .095, tn(FUR), .012); o.rotation_mode = "XYZ"; o.rotation_euler = (0, sx * .32, 0); piece("head", o, sx * .070, -.02, .375); piece("eyes", ball("ky", .034, KEY_, .009, scale=(1, .45, 1.1)), sx * .050, -.128, .315); piece("eyes", ball("kp", .017, PUP, 0, scale=(.8, .5, 1.25)), sx * .050, -.143, .315)
[piece("head", fur_stripe((.132, .112, .112), lambda t, x=x: (x, -math.cos(.72 + t * (1.25 if x else 1.5)), math.sin(.72 + t * (1.25 if x else 1.5))), .10), 0, -.03, .30) for x in (-.32, 0, .32)]
for i, (x, y) in enumerate(((-.055, -.06), (.055, -.06), (-.06, .08), (.06, .08))): piece(f"leg{i}", ball("kl", .038, tn(FUR2), .012, scale=(1, 1.15, .95)), x, y, .035)
for i in range(6): piece(f"tail{i}", ball("kt", .032 - .001 * i, tn(FUR if i < 5 else FUR2), .011, sub=2), 0, .12, .1)
KITO = kids([o for L_ in KIT.values() for o in L_])

# ------------------------------------------------------------------ the car jack: a low trolley, an arm that lifts and a long handle
JK = {}; BLU = "#3f8fd0"
JK["base"] = [S((.62, .24, .09), (.05, 0, .10), BLU, hull=.016), S((.16, .28, .10), (-.22, 0, .14), "#2f6fa8", hull=.014)] + [rx(at(cyl(.055, .05, "#2c2836", .010, seg=18), x, sy * .14, .055)) for x in (-.22, .30) for sy in (-1, 1)]
JK["arm"] = [limb("ja", .045, .035, tn("#ffd34a"), .012)]; JK["pad"] = [cyl(.085, .04, "#2c2836", .012, seg=18)]; JK["bar"] = [limb("jh", .026, .026, tn("#e8e4ee"), .011)]; JK["grip"] = [limb("jg", .036, .036, tn("#e2483c"), .011)]
JKO = kids([o for L_ in JK.values() for o in L_])

# ------------------------------------------------------------------ arrows and rings of light
def arrow(h):
    m = glow("ar" + h, h, 1.05); return [cyl(.05, 1, m, .016, seg=18), cone("ah", .13, .22, m, .016)]
ARR = {k: arrow(h) for k, h in dict(you="#ffd83c", car="#4fc3ff", big="#ff5a4a", small="#8dff9a", down="#ffd83c").items()}; ARRO = kids([o for L_ in ARR.values() for o in L_])
SWT = [ball("sw", .030, glow("sweat", "#bfeaff", 1.0), .008, scale=(.8, .8, 1.25), sub=2) for _ in range(8)]

# ------------------------------------------------------------------ lab: one big arm.  Elbow at EL, the hand holds the car
#   Everything soft is a "sweep": a tube along a curve in the x-z plane whose points are written again on every picture, so a muscle really gets shorter and thicker.
import numpy as np
EL, FA, UA = Vector((-.62, 0, .95)), 1.50, 1.42
def _vcm(name, rough, spec):
    """a lit material that takes its colour from the points of the mesh"""
    m, n, l = L._mat(name); b = n["Principled BSDF"]; b.inputs["Roughness"].default_value = rough
    if "Specular IOR Level" in b.inputs: b.inputs["Specular IOR Level"].default_value = spec
    a = n.new("ShaderNodeAttribute"); a.attribute_name = "Col"; l.new(a.outputs["Color"], b.inputs["Base Color"]); return m
FLESH, BONEM, SKINM = _vcm("flesh", .42, .35), _vcm("boneM", .7, .15), _vcm("skinM", .75, .12)
def _s(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def curve(P, n):
    """a smooth curve through the points, n samples"""
    P = np.array(P, float); Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); u = np.linspace(0, len(P) - 1, n); i = np.minimum(u.astype(int), len(P) - 2); t = (u - i)[:, None]; a, b, c, d = Q[i], Q[i + 1], Q[i + 2], Q[i + 3]
    return .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)
class Sweep:
    def __init__(s, name, mat, nr=40, ns=32, hull=.011, col=None, relief=None):
        s.nr, s.ns, s.hull = nr, ns, hull; s.t = np.linspace(0, 1, nr)[:, None]; s.a = np.linspace(0, 2 * PI, ns, endpoint=False)[None, :]; s.rel = relief(s.a, s.t) if relief else 1.
        F = [(i * ns + j, (i + 1) * ns + j, (i + 1) * ns + (j + 1) % ns, i * ns + (j + 1) % ns) for i in range(nr - 1) for j in range(ns)] + [tuple(range(ns)), tuple((nr - 1) * ns + j for j in range(ns))[::-1]]; V = [(0, 0, 0)] * (nr * ns); s.objs = []
        for k, fs, m in ((0, F, mat), (1, [f[::-1] for f in F], toonrig.INKM)):
            if k and not hull: continue
            me = bpy.data.meshes.new(name); me.from_pydata(V, [], fs); me.polygons.foreach_set("use_smooth", [True] * len(fs)); me.materials.append(m); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.visible_shadow = not k; s.objs.append(o)
        if col is not None:
            c = np.ones((nr, ns, 4)); c[..., :3] = col(s.a, s.t); s.objs[0].data.color_attributes.new("Col", "FLOAT_COLOR", "POINT").data.foreach_set("color", c.ravel())
    def put(s, P, rx, ry):
        """P: curve points, rx: half width in the picture, ry: half depth (numbers for every ring)"""
        C = curve(P, s.nr); T = np.gradient(C, axis=0); T[:, 1] = 0; T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9; N = np.stack([-T[:, 2], 0 * T[:, 0], T[:, 0]], 1)[:, None, :]; Y = np.array([0, 1., 0])[None, None, :]
        for k, o in enumerate(s.objs):
            h = k * s.hull; c = C + T * h * (np.linspace(0, 1, s.nr)[:, None] * 2 - 1); V = c[:, None, :] + N * (np.cos(s.a) * (np.reshape(rx, (-1, 1)) * s.rel + h))[..., None] + Y * (np.sin(s.a) * (np.reshape(ry, (-1, 1)) * s.rel + h))[..., None]
            o.data.vertices.foreach_set("co", V.ravel()); o.data.update()
def _c(h): return np.array(lin(h)[:3])
def flesh(t0, t1, n=11, split=0, dark=0, seed=0):
    """red muscle fibres that run into a pale tendon at both ends (t0, t1 = where the red starts and stops)"""
    A, B, D, W, W2 = _c("#e8604e"), _c("#b8352f"), _c("#7e1f24"), _c("#fbeedd"), _c("#d9c3ae")
    def red(a, t): j = .030 * np.cos(a * n + seed) + .018 * np.cos(a * (n * 2 + 1)); return _s((t - t0 + j) / .07) * _s((t1 - t + j) / .07)
    def cut(a, t): d = (a - 1.42 * PI + PI) % (2 * PI) - PI; return split * np.exp(-(d / .13) ** 2) * (1 - _s((t - .50) / .20))
    def col(a, t):
        w = .5 + .5 * np.cos(a * n * 2 + seed + 1.2 * np.sin(t * 5 + seed)); w2 = .5 + .5 * np.cos(a * n * 5 + 2 * np.sin(t * 7)); f = np.clip(.74 * w ** .6 + .26 * w2, 0, 1)[..., None]; c = B * (1 - f) + A * f; k = np.clip(cut(a, t) * 1.1 + dark, 0, 1)[..., None]; c = c * (1 - k) + D * k
        g = (.5 + .5 * np.cos(a * n * 3))[..., None] ** 2 * .45; w_ = W * (1 - g) + W2 * g; r = red(a, t)[..., None]; return w_ * (1 - r) + c * r
    def rel(a, t): return 1 - red(a, t) * (.045 * (.5 - .5 * np.cos(a * n * 2 + seed + 1.2 * np.sin(t * 5 + seed))) + .20 * cut(a, t))
    return dict(col=col, relief=rel)
def flat(h, h2=None):
    a_, b_ = _c(h), _c(h2 or h); return lambda a, t: a_ * (1 - (.5 + .5 * np.sin(a))[..., None] * np.ones_like(t)[..., None]) + b_ * ((.5 + .5 * np.sin(a))[..., None] * np.ones_like(t)[..., None])
BN = dict(col=flat("#fff4de", "#dcc6a4"), ns=24)
ARM = dict(
    hum=Sweep("hum", BONEM, 46, hull=.012, **BN), head=Sweep("hhead", BONEM, 18, hull=.012, **BN), ulna=Sweep("ulna", BONEM, 50, hull=.012, **BN), rad=Sweep("rad", BONEM, 46, hull=.012, **BN),
    bic=Sweep("bic", FLESH, 64, 132, .013, **flesh(.10, .76, 11, 1.)), bra=Sweep("bra", FLESH, 40, 88, .010, **flesh(.08, .82, 7, 0, .30, 1)), tri=Sweep("tri", FLESH, 56, 110, .012, **flesh(.07, .68, 9, 0, .10, 2)),
    flx=Sweep("flx", FLESH, 56, 110, .011, **flesh(.05, .60, 9, 0, .06, 3)), ext=Sweep("ext", FLESH, 48, 88, .010, **flesh(.10, .58, 7, 0, 0, 4)),
    palm=Sweep("palm", SKINM, 30, 28, .013, flat("#f6c8a0", "#d99a74")), cuff=Sweep("cuff", SKINM, 8, 28, .010, flat("#e8a884", "#c98562")),
    **{f"f{i}": Sweep(f"f{i}", SKINM, 30, 20, .011, flat("#f6c8a0", "#d99a74")) for i in range(4)}, thumb=Sweep("thumb", SKINM, 26, 20, .011, flat("#f8cea8", "#d99a74")))
LABA = dict(joint=[ball("jo", .118, tn("#ffcf5a"), .024, sub=4)], bar=[limb("hb", .036, .036, tn("#e2483c"), .012)], rope=[limb("rp", .013, .013, tn("#d8d4de"), .008)])
_sil = {k: glow("sil" + k, h, 1) for k, h in dict(a="#2c4f9c", b="#5b8ae0").items()}   # the arm around it, as on an X-ray: flat, behind everything
SIL = [(Sweep("sil", _sil[k], 40, 20, 0), Sweep("sil", _sil[k], 40, 20, 0), y, w) for k, y, w in (("a", .30, 0.), ("b", .36, .018))]
LABO = kids([o for L_ in LABA.values() for o in L_]) + [o for q in ARM.values() for o in q.objs] + [o for q in SIL for z in q[:2] for o in z.objs]
for q in SIL: [setattr(o, "visible_shadow", False) for z in q[:2] for o in z.objs]
def rnd_ends(n, e0=.05, e1=.05): t = np.linspace(0, 1, n); f = lambda q, e: np.sqrt(np.clip(1 - (1 - np.minimum(q / e, 1)) ** 2, .0004, 1)); return t, f(t, e0) * f(1 - t, e1)
def belly(n, r0, r1, R, c, w0, w1): t = np.linspace(0, 1, n); g = np.where(t < c, np.exp(-np.abs((t - c) / w0) ** 2.4), np.exp(-np.abs((t - c) / w1) ** 2.4)); return r0 * (1 - t) + r1 * t + R * g
def pose_arm(a, pu):
    """bones, muscles and hand for forearm angle a and pull pu (0..1)"""
    fd = Vector((math.cos(a), 0, math.sin(a))); nn = Vector((-fd.z, 0, fd.x)); S0 = EL + Vector((0, 0, UA)); W = lambda f, n, y=0.: EL + fd * f + nn * n + Vector((0, y, 0)); U = lambda x, z, y=0.: EL + Vector((x, y, z))
    t, e = rnd_ends(46, .04, .04); r = (.062 + .045 * np.exp(-(t / .09) ** 2) + .050 * np.exp(-((1 - t) / .08) ** 2)) * e; ARM["hum"].put([U(0, UA), U(-.012, 1.0), U(.008, .5), U(0, .05)], r, r)
    t, e = rnd_ends(18, .5, .5); ARM["head"].put([U(-.10, UA - .07), U(.0, UA), U(.09, UA + .07)], .122 * e, .122 * e)
    t, e = rnd_ends(50, .04, .03); r = (.060 - .026 * t + .018 * np.exp(-((1 - t) / .05) ** 2)) * e; ARM["ulna"].put([W(-.135, .10), W(-.165, -.03), W(-.05, -.155), W(.16, -.105), W(.60, -.085), W(1.0, -.075), W(1.34, -.045)], r, r)
    t, e = rnd_ends(46, .045, .03); r = (.043 + .022 * np.exp(-(t / .075) ** 2) + .028 * np.exp(-((1 - t) / .09) ** 2)) * e; ARM["rad"].put([W(.105, .040), W(.30, .036), W(.70, .060), W(1.05, .050), W(1.34, .025)], r, r)
    # biceps: shorter and thicker when it pulls; its tendon ends on the forearm right beside the joint
    r = belly(64, .034, .026, .122 + .050 * pu, .40 - .03 * pu, .27, .25 - .02 * pu) + .012 * np.exp(-((1 - np.linspace(0, 1, 64) - .05) / .04) ** 2); ARM["bic"].put([U(.075, UA + .02, -.05), U(.165 + .02 * pu, UA - .27, -.07), U(.205 + .045 * pu, UA - .62, -.08), U(.225 + .02 * pu, UA - .92, -.07), W(.285, .085, -.045), W(.315, .036, .0)], r, r * .95)
    r = belly(40, .020, .018, .060 + .012 * pu, .42, .26, .30); ARM["bra"].put([U(.045, .86, -.02), U(.090, .55, -.03), U(.125, .28, -.03), W(.195, -.060, .0)], r, r)
    r = belly(56, .030, .024, .100 - .016 * pu, .34, .24, .26); ARM["tri"].put([U(-.055, UA - .08, -.02), U(-.125, UA - .36, -.04), U(-.150, UA - .66, -.04), U(-.115, .36, -.03), W(-.140, .110, -.02), W(-.145, .03, .0)], r, r)
    r = belly(56, .028, .017, .072 + .012 * pu, .27, .20, .27); ARM["flx"].put([W(.03, -.120, -.04), W(.30, -.150, -.06), W(.62, -.130, -.06), W(1.0, -.085, -.05), W(1.36, -.050, -.04)], r, r)
    r = belly(48, .010, .015, .042 + .008 * pu, .32, .20, .26); ARM["ext"].put([W(.40, .062, -.02), W(.66, .112, -.04), W(.98, .092, -.04), W(1.36, .055, -.03)], r, r)
    # hand: a fist around an upright red handle; the back of the hand is behind it, four fingers lie on top of each other in front, the thumb closes above them
    w = 1.34; t, e = rnd_ends(30, .05, .20); ARM["palm"].put([W(w - .04, 0, .02), W(w + .08, .005, .03), W(w + .20, .005, .05), W(w + .33, .0, .05)], (.070 + .095 * _s(t * 1.9)) * e, .075 * e)
    ARM["cuff"].put([W(w - .055, 0), W(w - .03, 0), W(w - .005, 0)], np.full(8, .080), np.full(8, .084))
    for i in range(4):
        n = (.108, .034, -.040, -.110)[i]; k = (.96, 1.04, 1.0, .84)[i]; t, e = rnd_ends(30, .10, .16); ARM[f"f{i}"].put([W(w + .24, n, .03), W(w + .21 + .150 * k, n, -.03), W(w + .20 + .115 * k, n, -.10), W(w + .20, n, -.135), W(w + .20 - .110 * k, n, -.115)], (.043 - .005 * t) * e, (.045 - .008 * t) * e)
    t, e = rnd_ends(26, .10, .16); ARM["thumb"].put([W(w + .0, .040, -.05), W(w + .075, .105, -.10), W(w + .160, .165, -.13), W(w + .270, .178, -.13)], (.050 - .010 * t) * e, (.046 - .008 * t) * e)
    for up, fo, y, g in SIL:
        t = np.linspace(0, 1, 40); t, e = rnd_ends(40, .20, .14); up.put([U(-.01, UA + .30 + g, y), U(.0, UA, y), U(.045, .85, y), U(.02, .40, y), U(0, .05, y), U(0, -.27 - g, y)], (.36 - .09 * _s((t - .45) * 2.4) + .07 * np.exp(-((t - .43) / .15) ** 2) + .03 * pu) * e + g * e, np.full(40, .004)); t, e = rnd_ends(40, .16, .02); fo.put([W(-.27 - g, -.0, y), W(.25, -.035, y), W(.75, -.015, y), W(1.42, 0, y)], (.27 - .125 * _s(t * 1.05)) * e + g * e, np.full(40, .004))
    return fd, nn, W(w + .20, 0, -.05)   # the middle of the handle
with Set("lab"):
    S((16, .1, 12), (0, 2.6, 3), glow("labw", "#1c2f66", 1), hull=0); S((16, 9, .1), (0, -1, -.05), glow("labf", "#16264f", 1), hull=0); g1, g2 = glow("lg1", "#2f4c94", 1), glow("lg2", "#4468bc", 1)
    for i in range(-14, 15): S((.018 if i % 4 else .034, .02, 12), (i * .45, 2.53, 3), g2 if i % 4 == 0 else g1, hull=0)
    for i in range(0, 20): S((13, .02, .018 if i % 4 else .034), (0, 2.53, i * .45), g2 if i % 4 == 0 else g1, hull=0)
    for i in range(-14, 15): S((.018, 8, .012), (i * .45, -1.4, .004), g1, hull=0)
    S((.9, .5, .16), (EL.x, .0, .08), "#4468bc", hull=.024); S((.14, .14, .62), (EL.x, .0, .45), "#4468bc", hull=.022)
