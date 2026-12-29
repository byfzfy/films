"""Building kit for reusable rooms.  A film's world.py says:  from rooms import *;  bedroom("room")   and gets a finished set with lights, air, moving parts and foreground.
A room is a function room(name, **choices) in one of the files of this folder. It builds inside `with Room(name):` and uses the parts below.
Shared registers (film.py reads them):
  SETS[name]    all objects of the set            FRONT   things that stand close to the camera on purpose (blurred, may cover a face)
  AIR[name]     light beams and haze              MOVING[name]  parts that move, not melted into the rest
  LAMPS[name]   {lamp: Lamp}   a shot switches or dims them:  lamps=dict(desk=0)  or  lamps=dict(desk=[(0, 1), (.8, 0)])
  PARTS[name]   {part: function(value 0..1)}      a shot moves them:  parts=dict(door=[(0, 0), (.6, 1)])
Axes: x to the right, y away from the camera, z up, metres. The stage (where people stand) is around x = 0, y = 0; the camera looks from y < 0. Keep x -1 .. 1, y -1 .. 1 free."""
from storykit import *
import numpy as np, bmesh, storykit, paint, toonrig, lib as L, cinema
paint.apply(.42); tn, slab, obj = paint.paint, toonrig.slab, toonrig.obj
AIR, MOVING, LAMPS, PARTS, FRONT, WIND = {}, {}, {}, {}, [], {}
TR = Matrix.Translation; NOW = [None]; rnd = random.Random(7)
class Room(Set):
    def __enter__(s): NOW[0] = s.n; [d.setdefault(s.n, {}) for d in (LAMPS, PARTS)]; [d.setdefault(s.n, []) for d in (AIR, MOVING)]; rnd.seed(sum(map(ord, s.n)) * 7); return super().__enter__()
    def __exit__(s, *a): super().__exit__(*a); air = {o for o in AIR[s.n]}; SETS[s.n] = [o for o in SETS[s.n] if o not in air]; NOW[0] = None
def G(h, k=1.): return glow("g" + h + str(k), h, k)
def at(o, x, y, z): o.location = (x, y, z); return o
def rot(o, x=0, y=0, z=0): o.rotation_mode = "XYZ"; o.rotation_euler = (x, y, z); return o
def kids(o): return list(o) + [c for q in o for c in kids(q.children)]
def front(o): FRONT.extend(kids(o if isinstance(o, list) else [o])); return o
def air(*o): AIR[NOW[0]] += o; return o
def dark(h, k): c = [int(h[i:i + 2], 16) for i in (1, 3, 5)]; return "#%02x%02x%02x" % tuple(max(0, min(255, round(x * k))) for x in c)
class Lamp:
    """a light with the glowing thing that belongs to it"""
    def __init__(s, light, energy, glass=(), on="#ffe0a0", k=1.6, off="#4a4458", flick=.02): s.l, s.e, s.fl = light, energy, flick; s.on, s.k, s.off = lin(on), k, lin(off); s.m = [glow(f"lampglass{id(s)}_{i}", on, k) for i, o in enumerate(glass)]; [(o.data.materials.clear(), o.data.materials.append(m), setattr(o, "visible_shadow", False)) for o, m in zip(glass, s.m)]
    def set(s, v, T):
        v *= 1 + s.fl * (math.sin(T * 17) + .6 * math.sin(T * 41 + 1)); s.l.data.energy = s.e * max(v, 0)
        for m in s.m: e = next(n for n in m.node_tree.nodes if n.type == "EMISSION"); e.inputs[0].default_value = (*[mix(a, b, clamp(v)) for a, b in zip(s.off, s.on)], 1); e.inputs[1].default_value = mix(1, s.k, clamp(v))
def lamp(name, kind, loc, energy, col="#ffc070", glass=(), size=.3, tgt=None, spot=60, blend_=.5, **k):
    o = light(kind, loc, 0, size=size, col=col, tgt=tgt or (loc[0], loc[1], 0)); o.data.shadow_soft_size = size if kind != "AREA" else .1
    if kind == "SPOT": o.data.spot_size = math.radians(spot); o.data.spot_blend = blend_
    LAMPS[NOW[0]][name] = Lamp(o, energy, glass, **k); return o
def part(name, objs, fn): MOVING[NOW[0]] += list(objs); PARTS[NOW[0]][name] = fn
def move(s, tr, T, ni, CAST, kv):
    """called by film.py for every picture: lamps and moving parts of the set of this shot"""
    for n, d in LAMPS.items():
        for k, q in d.items(): q.set(kv((s.get("lamps") or {}).get(k, 1.), tr) if n == s["set"] else 0, T)
    for k, fn in PARTS.get(s["set"], {}).items(): fn(kv((s.get("parts") or {}).get(k, 0.), tr))

# ------------------------------------------------------------------ materials that take light and shine a little
_G = {}
def shiny(h, rough=.32, var=.12, grain=(1., 1., 1.), scale=2.2, spec=.5, bump=0.):
    """painted surface with reflections: floors, tables, tiles. grain stretches the marks (wood: (.3, 6, 1))"""
    key = (h, rough, var, grain, scale, spec, bump)
    if key not in _G:
        m, n, l = L._mat("sh" + str(len(_G))); b = n["Principled BSDF"]; b.inputs["Specular IOR Level"].default_value = spec; g = n.new("ShaderNodeNewGeometry"); mp = n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = grain; t = n.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = scale; t.inputs["Detail"].default_value = 6; t.inputs["Roughness"].default_value = .66; r = n.new("ShaderNodeValToRGB"); c = lin(h); e = r.color_ramp.elements; e[0].position = .32; e[0].color = (*[x * (1 - var * 2) for x in c], 1); e[1].position = .68; e[1].color = (*[min(1, x * (1 + var)) for x in c], 1)
        l.new(g.outputs["Position"], mp.inputs[0]); l.new(mp.outputs[0], t.inputs["Vector"]); l.new(t.outputs[0], r.inputs[0]); l.new(r.outputs[0], b.inputs["Base Color"]); mr = n.new("ShaderNodeMapRange"); mr.inputs[3].default_value = rough * .75; mr.inputs[4].default_value = min(1, rough * 1.5); l.new(t.outputs[0], mr.inputs[0]); l.new(mr.outputs[0], b.inputs["Roughness"])
        if bump: q = n.new("ShaderNodeBump"); q.inputs["Strength"].default_value = bump; l.new(t.outputs[0], q.inputs["Height"]); l.new(q.outputs[0], b.inputs["Normal"])
        _G[key] = m
    return _G[key]
def wood(h, rough=.45): return shiny(h, rough, .16, (.7, 9., 9.), 1.6, .35)
def concrete(h, rough=.42): return shiny(h, rough, .22, (1., 1., 1.), 1.3, .45, .06)
def metal(h, rough=.28): return shiny(h, rough, .06, (1., 1., 6.), 3., .9)

# ------------------------------------------------------------------ parts of rooms
def planks(x0, x1, y0, y1, h="#7a4a34", w=.26, rough=.38):
    """floor boards that run toward the camera; they shine a little so light pools and feet reflect"""
    M = [wood(dark(h, k), rough) for k in (.86, .94, 1., 1.08)]; x = x0; S((x1 - x0, y1 - y0, .1), ((x0 + x1) / 2, (y0 + y1) / 2, -.062), dark(h, .35), hull=0)
    while x < x1:
        y = y0 - rnd.uniform(0, 1.6)
        while y < y1: ln = rnd.uniform(1.5, 2.6); a, b = max(y, y0), min(y + ln, y1); b - a > .05 and S((w - .012, b - a - .012, .03), (x + w / 2, (a + b) / 2, -.013), rnd.choice(M), hull=0); y += ln
        x += w
def tiles(x0, x1, y0, y1, a="#c9d3d6", b="#aebcc2", s=.45, rough=.22):
    M = [shiny(a, rough, .05), shiny(b, rough, .05)]; S((x1 - x0, y1 - y0, .1), ((x0 + x1) / 2, (y0 + y1) / 2, -.062), dark(a, .5), hull=0)
    for i in range(math.ceil((x1 - x0) / s)):
        for j in range(math.ceil((y1 - y0) / s)): S((s - .012, s - .012, .03), (x0 + (i + .5) * s, y0 + (j + .5) * s, -.013), M[(i + j) % 2], hull=0)
def ground(x0, x1, y0, y1, h="#2a2c33", rough=.42, seams=2.): S((x1 - x0, y1 - y0, .1), ((x0 + x1) / 2, (y0 + y1) / 2, -.05), concrete(h, rough), hull=0); [S((.018, y1 - y0, .004), (x, (y0 + y1) / 2, .001), dark(h, .45), hull=0) for x in _steps(x0, x1, seams)]; [S((x1 - x0, .018, .004), ((x0 + x1) / 2, y, .001), dark(h, .45), hull=0) for y in _steps(y0, y1, seams)]
def _steps(a, b, d): return [a + d * i for i in range(1, int((b - a) / d) + 1)] if d else []
def wall(x0, x1, y, h=2.9, c="#4a4568", side=None, holes=(), base="#2f2b45", t=.16):
    """a wall along x at depth y; side=+-1: a wall along y at x = y instead. holes = [(from, to, z0, z1)] stay open (windows, doors)"""
    def B(a, b, z0, z1):
        if b - a > .01 and z1 - z0 > .01: S((b - a, t, z1 - z0) if side is None else (t, b - a, z1 - z0), ((a + b) / 2, y + t / 2, (z0 + z1) / 2) if side is None else (y + side * t / 2, (a + b) / 2, (z0 + z1) / 2), c, hull=0)
    x = x0
    for a, b, z0, z1 in sorted(holes): B(x, a, 0, h); B(a, b, 0, z0); B(a, b, z1, h); x = b
    B(x, x1, 0, h); x = x0
    for a, b, z0, z1 in [*(q for q in sorted(holes) if q[2] < .1), (x1, x1, 0, 0)]:
        if a - x > .02: S((a - x, .05, .14) if side is None else (.05, a - x, .14), ((a + x) / 2, y - .02, .07) if side is None else (y - side * .02, (a + x) / 2, .07), base, hull=.01)
        x = b
def window(x, y, z, w=1., h=1.3, side=None, glass="#1b2a5c", k=1., frame="#8d86ac", cross=True):
    """frame and panes for a hole in a wall; glass=None leaves it open so the real light comes through"""
    f = lambda a, b, sz: S((sz[0], .07, sz[1]) if side is None else (.07, sz[0], sz[1]), (x + a, y, z + b) if side is None else (x, y + a, z + b), frame, hull=.012)
    [f(g * (w / 2 + .03), 0, (.07, h + .13)) for g in (-1, 1)]; [f(0, g * (h / 2 + .03), (w + .13, .07)) for g in (-1, 1)]
    if cross: f(0, 0, (.035, h)); f(0, h * .08, (w, .035))
    if glass: S((w, .02, h) if side is None else (.02, w, h), (x, y + .05, z) if side is None else (x + side * .05, y, z), G(glass, k), hull=0)
def door(x, y, w=.92, h=2.06, c="#6d4a3c", handle="#e0c070", gap="#ffcf80", open_=True):
    """a door in the back wall with light under it. Parts: handle 0..1 (pressed down), door 0..1 (open). Lamp: door"""
    [S((.09, .12, h + .09), (x + g * (w / 2 + .045), y - .02, h / 2 + .045), dark(c, .72), hull=.012) for g in (-1, 1)]; S((w + .18, .12, .09), (x, y - .02, h + .045), dark(c, .72), hull=.012); lf = S((w, .055, h - .045), (x, y + .01, h / 2 + .02), wood(c, .5), hull=.012); P_ = [lf]
    for z0, z1 in ((.2, .86), (1.04, 1.86)): P_ += [S((w * .68, .02, z1 - z0), (x, y - .024, (z0 + z1) / 2), wood(dark(c, .84), .5), hull=.008)]
    hd = S((.17, .03, .035), (x - w / 2 + .15, y - .075, 1.02), metal(handle), hull=.008); P_ += [S((.05, .05, .05), (x - w / 2 + .08, y - .045, 1.02), metal(handle), hull=.006), hd]; line = S((w - .02, .02, .026), (x, y + .02, .016), G(gap, 1.7), hull=0); lamp("door", "AREA", (x, y - .05, .05), 5., gap, [line], size=w * .8, tgt=(x, y - 1.2, 0.), on=gap, k=1.7, off="#0c0a14"); st = {}
    def pose():
        a = -st.get("door", 0) * 1.25; hinge = Vector((x + w / 2, y, 0)); M = TR(hinge) @ Matrix.Rotation(-a, 4, "Z") @ TR(-hinge)
        for o in P_: b = o.get("m0"); o["m0"] = b = b or [v for r in o.matrix_basis for v in r]; m = Matrix([b[i:i + 4] for i in (0, 4, 8, 12)]); p = Vector((x - w / 2 + .08, y - .06, 1.02)); o.matrix_basis = M @ (TR(p) @ Matrix.Rotation(st.get("handle", 0) * .75, 4, "Y") @ TR(-p) if o is hd else Matrix()) @ m
    def setter(k):
        def f(v): st[k] = v; bpy.context.view_layer.update() if "m0" not in lf else None; pose()
        return f
    part("handle", [hd], setter("handle")); part("door", [o for o in P_ if o is not hd], setter("door"))
def shelf(x, y, z, w=1.1, books=9, c="#5a4030"):
    S((w, .24, .035), (x, y - .12, z), wood(c), hull=.01); q = x - w / 2 + .06
    for i in range(books): t = rnd.uniform(.035, .075); hh = rnd.uniform(.17, .27); q + t < x + w / 2 and S((t, .16, hh), (q + t / 2, y - .11, z + .02 + hh / 2), rnd.choice(["#b8503c", "#3f7a9a", "#d9a441", "#5b8a58", "#7a5aa0", "#c9b89a"]), hull=.008, rot=(0, rnd.choice((0, 0, 0, .14)), 0)); q += t + rnd.uniform(.004, .03)
def picture(x, y, z, w=.5, h=.66, c="#3a5a8a", mark="#ffd060"): S((w + .06, .03, h + .06), (x, y - .02, z), "#2a2438", hull=.01); S((w, .02, h), (x, y - .04, z), c, hull=0); rot(at(cyl(min(w, h) * .26, .01, mark, 0), x, y - .056, z + h * .08), PI / 2); S((w * .7, .01, .03), (x, y - .056, z - h * .3), mark, hull=0)
def rug(x, y, r=1., c="#8a3f4a", c2="#d9a45a"): [at(cyl(r * k, .012, tn(q), 0, seg=48), x, y, .006 + i * .004) for i, (k, q) in enumerate(((1, c), (.86, c2), (.80, c), (.42, c2), (.36, dark(c, .8))))]
def bed(x, y, w=1.1, ln=2., c="#4a78b0", side=1):
    """head at the back wall"""
    F = wood("#6a4432"); S((w + .1, .08, .95), (x, y, .5), F, hull=.015); S((w + .06, ln, .22), (x, y - ln / 2, .26), F, hull=.015); S((w, ln - .06, .2), (x, y - ln / 2, .44), "#e8e2f0", hull=.015); [S((.07, .07, .3), (x + g * (w / 2 - .02), y - ln + .05, .12), F, hull=.01) for g in (-1, 1)]; o = at(ball("pil", .3, tn("#f2ecf8"), .012, scale=(1.15, .62, .34)), x, y - .34, .60)
    b = slab("bl", (w + .10, ln * .66, .13), tn(c), .015); b.location = (x, y - ln * .64, .56); [at(ball("fold", .2, tn(dark(c, .92)), .01, scale=(1.5, .7, .35), sub=2), x + q * w * .3, y - ln * (.36 + .05 * q * q), .62) for q in (-1, 0, 1)]; S((.05, ln * .62, .26), (x - side * (w / 2 + .06), y - ln * .64, .47), dark(c, .85), hull=.01)
def table(x, y, w=1.2, d=.6, h=.74, c="#7a5238"): F = wood(c, .36); S((w, d, .05), (x, y, h), F, hull=.012); [S((.055, .055, h - .02), (x + a * (w / 2 - .06), y + b * (d / 2 - .06), h / 2 - .01), F, hull=.01) for a in (-1, 1) for b in (-1, 1)]
def chair(x, y, a=0., c="#7a5238", seat=.46):
    """returns its pieces, so it can also be used as a foreground thing: front(chair(...))"""
    R_ = Matrix.Rotation(a, 4, "Z"); o = []
    for sz, p in [((.42, .42, .04), (0, 0, seat))] + [((.04, .04, seat), (g * .18, q * .18, seat / 2)) for g in (-1, 1) for q in (-1, 1)] + [((.04, .035, .5), (g * .18, .19, seat + .25)) for g in (-1, 1)] + [((.38, .03, .07), (0, .19, seat + z)) for z in (.16, .30, .46)]: v = R_ @ Vector(p); o.append(S(sz, (x + v.x, y + v.y, v.z), wood(c), hull=.012, rot=(0, 0, a)))
    return o
def desklamp(x, y, z, name="desk", e=26., col="#ffb868", c="#c2543c"):
    at(cyl(.09, .025, c, .012), x, y, z + .012); rod((x, y, z + .02), (x - .07, y, z + .22), .012, "#3a3448", .006); rod((x - .07, y, z + .22), (x + .06, y - .03, z + .36), .012, "#3a3448", .006); o = cone("sh", .10, .13, tn(c), .012); rot(at(o, x + .10, y - .04, z + .30), 0, .35, 0); b = at(ball("bulb", .045, G("#ffe0a0", 1.6), 0), x + .10, y - .045, z + .275); lamp(name, "POINT", (x + .10, y - .10, z + .24), e, col, [b], size=.06)
def plant(x, y, h=1.1, c="#2f6a4a", pot="#b8643c"):
    o = [at(cyl(.13, .24, pot, .012, r2=.17), x, y, .12)]
    for i in range(11): a = i * 2.4; r = .10 + .22 * ((i * .37) % 1); z = .3 + (h - .3) * ((i * .61) % 1); o.append(rod((x, y, .22), (x + math.cos(a) * r * .8, y + math.sin(a) * r * .6, z), .009, dark(c, .7), .004)); q = ball("lf", .12, tn(dark(c, .8 + .4 * ((i * .43) % 1))), .008, scale=(.55, .2, 1.1), sub=2); o.append(rot(at(q, x + math.cos(a) * r, y + math.sin(a) * r * .7, z + .06), .3 * math.sin(a), .6 * math.cos(a), a))
    return o
def boxes(x, y, n=3, s=.5, c="#a87a4a"):
    z = 0
    for i in range(n): k = s * rnd.uniform(.8, 1.05); S((k, k * .9, k * .8), (x + rnd.uniform(-.05, .05), y, z + k * .4), dark(c, rnd.uniform(.85, 1.1)), hull=.012, rot=(0, 0, rnd.uniform(-.12, .12))); S((k * .16, k * .92, k * .81), (x, y - .005, z + k * .4), dark(c, .78), hull=0); z += k * .8
def ceiling(x0, x1, y0, y1, z=2.9, c="#2c2944"): S((x1 - x0, y1 - y0, .1), ((x0 + x1) / 2, (y0 + y1) / 2, z + .05), c, hull=0)

# ------------------------------------------------------------------ more materials and shapes
def brick(h="#4a4238", h2="#3a332c", mortar="#1c1916", side=False, size=.42, rough=.7):
    """brick wall drawn by the graphics card (no extra geometry). side=True for walls that run along y"""
    key = ("brick", h, h2, mortar, side, size)
    if key not in _G:
        m, n, l = L._mat("br" + str(len(_G))); b = n["Principled BSDF"]; g = n.new("ShaderNodeNewGeometry"); x = n.new("ShaderNodeSeparateXYZ"); c = n.new("ShaderNodeCombineXYZ"); t = n.new("ShaderNodeTexBrick"); l.new(g.outputs["Position"], x.inputs[0]); l.new(x.outputs[1 if side else 0], c.inputs[0]); l.new(x.outputs[2], c.inputs[1]); l.new(c.outputs[0], t.inputs["Vector"])
        for k, v in zip(("Color1", "Color2", "Mortar"), (h, h2, mortar)): t.inputs[k].default_value = (*lin(v), 1)
        for k, v in dict(Scale=1., **{"Mortar Size": .014, "Mortar Smooth": .3, "Brick Width": size, "Row Height": size * .42, "Bias": -.1}).items(): t.inputs[k].default_value = v
        ns = n.new("ShaderNodeTexNoise"); ns.inputs["Scale"].default_value = 1.6; ns.inputs["Detail"].default_value = 5; l.new(g.outputs["Position"], ns.inputs["Vector"]); mx = n.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs[0].default_value = .55; r = n.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position = .3; r.color_ramp.elements[0].color = (.45, .45, .5, 1); r.color_ramp.elements[1].position = .7; l.new(ns.outputs[0], r.inputs[0]); l.new(t.outputs[0], mx.inputs[6]); l.new(r.outputs[0], mx.inputs[7]); l.new(mx.outputs[2], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = rough
        q = n.new("ShaderNodeBump"); q.invert = True; q.inputs["Strength"].default_value = .5; q.inputs["Distance"].default_value = .02; l.new(t.outputs[1], q.inputs["Height"]); l.new(q.outputs[0], b.inputs["Normal"]); _G[key] = m
    return _G[key]
def poly(P, h, z0=0., z1=.02, mat=None):
    """flat shape on the ground from corner points, with a little height"""
    bm = bmesh.new(); a = [bm.verts.new((x, y, z0)) for x, y in P]; b = [bm.verts.new((x, y, z1)) for x, y in P]; bm.faces.new(b); n = len(P); [bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i])) for i in range(n)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return obj("poly", bm, mat or wood(h), 0, False)
def sunfloor(x, y, r=1.7, n=28, a="#a8743f", b="#7c4f2c", rim="#3a2416", star="#d8a860"):
    """our own floor picture: a round wooden stage of rays that point at the person in the middle, set into the boards"""
    arc = lambda r_, i, k=0: (x + r_ * math.cos(2 * PI * (i + k) / n), y + r_ * math.sin(2 * PI * (i + k) / n)); at(cyl(r + .14, .01, wood(rim), 0, seg=56), x, y, -.001); M = [wood(a, .34), wood(b, .34), wood(dark(a, .9), .34)]
    for i in range(n): poly([arc(.36, i, .03), arc(r, i, .012), arc(r, i, .988), arc(.36, i, .97)], a, .0, .008, M[i % 2 if i % 7 else 2])
    at(cyl(.34, .01, wood(star, .3), 0, seg=40), x, y, .004)
def hang(x, y, z, name="lamp", e=420., col="#ffd8a0", top=3.4, spot=84, shade="#2f3a38", r=.20, beam=.17, wide=2.5, end=.5, bulb="#ffeab8"):
    """a hanging lamp with a metal shade: light on the ground, a halo and a soft beam behind the person"""
    rod((x, y, z + .16), (x, y, top), .008, "#0c0a10", 0); o = cone("shd", r, .17, metal(shade, .4), .010); at(o, x, y, z + .06); at(cyl(.035, .07, metal(shade), .006), x, y, z + .19); b = at(ball("bulb", .055, G(bulb, 1.8), 0), x, y, z - .02); lamp(name, "SPOT", (x, y, z - .05), e, col, [b], size=.09, spot=spot, blend_=.9)
    halo = cinema.disc((x, y - .03, z - .02), .42, col, .5) if hasattr(cinema, "disc") else None; air(*(q for q in (cinema.shaft((x, y + .02, z), (x, y + .02, end), r * 2.1, wide, col, beam), halo) if q))
def rock(x, y, z, r, c="#4a4354", flat_=.8):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r); q = rnd.random() * 90
    for v in bm.verts: k = 1 + .22 * math.sin(v.co.x / r * 3.1 + q) * math.cos(v.co.y / r * 2.7 + q * 1.3) + .13 * math.sin(v.co.z / r * 5.3 + q); v.co *= k; v.co.z *= flat_
    return at(obj("rock", bm, tn(c), .014, False), x, y, z)
def tree(x, y, h=4., r=.16, c="#3a2c2a", leaf="#24483f", crown=True, hull=.016):
    at(cyl(r * 1.25, h, tn(c), hull, r2=r * .7, seg=12), x, y, h / 2 - .05); [rod((x, y, h * k), (x + g * h * .16, y - .1, h * (k + .13)), r * .28, c, .008) for g, k in ((-1, .5), (1, .62), (-1, .74))]; [rod((x + math.cos(a) * r * 2.6, y + math.sin(a) * r * 1.6, 0), (x, y, r * 2.4), r * .34, c, .008) for a in (3.6, 4.7, 5.8)]
    if crown: [at(ball("cr", h * .24 * q, tn(dark(leaf, k)), hull, scale=(1, .8, .78)), x + dx * h, y + dy, h * z) for dx, dy, z, q, k in ((0, 0, 1.02, 1.1, 1.), (-.2, .1, .88, .9, .88), (.21, .08, .90, .92, .94), (0, -.3, .84, .8, 1.1))]
def grass(x0, x1, y0, y1, n=60, c="#2f5a44", h=.22):
    bm = bmesh.new()
    for i in range(n):
        x, y, k = rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(.6, 1.3)
        for q in range(4): a = rnd.uniform(-.5, .5); v = [bm.verts.new(p) for p in ((x + q * .03, y, 0), (x + q * .03 + .02, y, 0), (x + q * .03 + a * .2, y - .02, h * k))]; bm.faces.new(v)
    return obj("grass", bm, tn(c), 0, False)
def screen(x, y, z, w=.52, h=.32, col="#7fd0ff", name="screens", e=3., stand=True): S((w + .04, .035, h + .04), (x, y + .02, z), "#17161f", hull=.008); g = S((w, .01, h), (x, y - .004, z), G(col, 1.25), hull=0); stand and (S((.05, .03, .12), (x, y + .03, z - h / 2 - .06), "#17161f", hull=.006), S((.2, .14, .015), (x, y + .01, z - h / 2 - .12), "#17161f", hull=.006)); return g
def lit_windows(x0, x1, z0, z1, y, n=(5, 9), on=.35, cols=("#ffd890", "#ffc070", "#a8d0ff")):
    a, b = n; w, h = (x1 - x0) / a, (z1 - z0) / b; [S((w * .5, .02, h * .45), (x0 + (i + .5) * w, y, z0 + (j + .5) * h), G(rnd.choice(cols), rnd.choice((.7, 1., 1.2))) if rnd.random() < on else "#10131f", hull=0) for i in range(a) for j in range(b)]
def car(x, y, c="#b8443c", side=1):
    P = [(-1.9, .32), (-1.9, .74), (-1.35, .84), (-.85, 1.30), (.55, 1.32), (1.05, .88), (1.85, .74), (1.92, .32)]; bm = bmesh.new(); A = [[bm.verts.new((x + side * px, y + q, pz)) for px, pz in P] for q in (-.75, .75)]; n = len(P); bm.faces.new(A[0]); bm.faces.new(A[1]); [bm.faces.new((A[0][i], A[0][(i + 1) % n], A[1][(i + 1) % n], A[1][i])) for i in range(n)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); obj("car", bm, shiny(c, .2, .03, spec=.8), .022, False)
    [S((w, .02, .30), (x + side * cx, y - .765, 1.05), shiny("#1a2438", .08, .02, spec=1.), hull=.008) for w, cx in ((.62, -.36), (.56, .33))]; [(rot(at(cyl(.32, .2, "#15141b", .012), x + g * 1.18, y - .70, .32), PI / 2), rot(at(cyl(.17, .21, metal("#8d8fa0"), .006), x + g * 1.18, y - .705, .32), PI / 2)) for g in (-1, 1)]; S((.06, .3, .12), (x + side * 1.90, y - .45, .62), G("#ffe9b0", 1.1), hull=.006); S((.06, .3, .10), (x - side * 1.90, y - .45, .66), G("#d8323a", .9), hull=.006)
def lockers(y0, y1, x, side, c="#3f7a8c", w=.42, h=1.85):
    y = y0
    while y + w <= y1 + .01: S((.30, w - .02, h), (x - side * .15, y + w / 2, h / 2 + .06), metal(dark(c, rnd.choice((.9, 1, 1.06))), .4), hull=.010); [S((.012, w * .5, .015), (x - side * .305, y + w / 2, h - .22 + k * .05), dark(c, .45), hull=0) for k in range(3)]; S((.02, .02, .11), (x - side * .31, y + w * .8, 1.02), metal("#d0d4dc"), hull=.004); y += w
def bottles(x0, x1, y, z, n=10, cols=("#6ad0b0", "#e0a050", "#c86a8a", "#7ab0e8", "#d8d8c0")):
    for i in range(n): x = mix(x0, x1, (i + .5) / n) + rnd.uniform(-.02, .02); h, r = rnd.uniform(.10, .22), rnd.uniform(.026, .048); c = rnd.choice(cols); at(cyl(r, h, shiny(c, .12, .04, spec=.9), .006, seg=14), x, y, z + h / 2); at(cyl(r * .45, .05, shiny(dark(c, .8), .2), .004, seg=10), x, y, z + h + .02)
def clock(x, y, z, r=.2): rot(at(cyl(r, .04, "#ece6d8", .014, seg=32), x, y, z), PI / 2); rod((x, y - .03, z), (x, y - .03, z + r * .7), .010, "#1a1722", 0); rod((x, y - .03, z), (x + r * .45, y - .03, z - r * .2), .012, "#1a1722", 0)
