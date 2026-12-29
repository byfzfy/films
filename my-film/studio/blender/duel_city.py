"""Duel Short: ruined night city set, cameras and environment light reactions (hybrid 2.5D BG plates).

Run (headless):
  blender -b --factory-startup -P studio/blender/duel_city.py -- [--render] [--scale 50] [--step 2] [--frames 0-719]
Builds the set from code (no downloaded assets), saves D:/studio/blender/duel/city.blend, exports the
per-frame camera to src/films/gojo-sukuna/camera.json (Remotion matches the 2D character layers to it),
and with --render writes PNG plates to D:/studio/renders/duel/env/.
Look: anime background (cel ramps from anime_kit, ink outlines, flat value bands, glowing windows and
neon, volumetric blue fog). Rain and VFX are 2D layers added in Remotion.
Timing comes from src/films/gojo-sukuna/SHOTLIST.md (v2, 130 BPM, drop on frame 576).
"""
import json
import math
import os
import random
import sys

import bpy
from mathutils import Euler, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anime_kit as ak  # noqa: E402

ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def arg(k, d=None):
    return ARGS[ARGS.index(k) + 1] if k in ARGS else d


ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT_BLEND = "D:/studio/blender/duel/city.blend"
OUT_RENDER = "D:/studio/renders/duel/env/"
CAM_JSON = os.path.join(ROOT, "src", "films", "gojo-sukuna", "camera.json")
rng = random.Random(7)

# ------------------------------------------------------------------ scene
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE"
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.resolution_percentage = int(arg("--scale", "50"))
sc.render.fps = 24
sc.frame_start, sc.frame_end = 0, 719
sc.view_settings.view_transform = "Standard"
sc.view_settings.look = "None"
ee = sc.eevee
ee.taa_render_samples = 24
for k, v in (("use_raytracing", True), ("volumetric_tile_size", "8"), ("volumetric_samples", 48),
             ("use_volumetric_shadows", True), ("volumetric_end", 220.0)):
    if hasattr(ee, k):
        setattr(ee, k, v)
sc.render.film_transparent = False
sc.render.image_settings.file_format = "PNG"

col = bpy.data.collections.new("City")
sc.collection.children.link(col)


def link(o):
    col.objects.link(o)
    return o


def box(name, loc, size, mat, rot=(0, 0, 0), ol=0.06):
    me = bpy.data.meshes.new(name)
    sx, sy, sz = (s / 2 for s in size)
    v = [(-sx, -sy, -sz), (sx, -sy, -sz), (sx, sy, -sz), (-sx, sy, -sz),
         (-sx, -sy, sz), (sx, -sy, sz), (sx, sy, sz), (-sx, sy, sz)]
    f = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    me.from_pydata(v, [], f)
    me.update()
    o = link(bpy.data.objects.new(name, me))
    o.location, o.rotation_euler = loc, rot
    o.data.materials.append(mat)
    if ol:
        ak.outline(o, ol)
    return o


def plane(name, loc, size, mat, rot=(0, 0, 0)):
    me = bpy.data.meshes.new(name)
    sx, sy = size[0] / 2, size[1] / 2
    me.from_pydata([(-sx, -sy, 0), (sx, -sy, 0), (sx, sy, 0), (-sx, sy, 0)], [], [(0, 1, 2, 3)])
    me.update()
    o = link(bpy.data.objects.new(name, me))
    o.location, o.rotation_euler = loc, rot
    o.data.materials.append(mat)
    return o


def emit_mat(name, color, strength):
    m, nt = ak._nodes(name)
    e = nt.nodes.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = (*color, 1)
    e.inputs["Strength"].default_value = strength
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(e.outputs[0], o.inputs["Surface"])
    return m


def add_windows(m, scale_u, scale_v, lit_frac, warm, cool, seed):
    """Insert a procedural window grid into a mat_cel material: lit windows glow warm or cool."""
    nt = m.node_tree
    N, L = nt.nodes, nt.links
    em = next(n for n in N if n.type == "EMISSION")
    src = em.inputs["Color"].links[0].from_socket
    tc = N.new("ShaderNodeTexCoord")
    sep = N.new("ShaderNodeSeparateXYZ")
    L.new(tc.outputs["Object"], sep.inputs[0])
    u = N.new("ShaderNodeMath"); u.operation = "ADD"
    L.new(sep.outputs[0], u.inputs[0]); L.new(sep.outputs[1], u.inputs[1])
    us = N.new("ShaderNodeMath"); us.operation = "MULTIPLY"; us.inputs[1].default_value = scale_u
    vs = N.new("ShaderNodeMath"); vs.operation = "MULTIPLY"; vs.inputs[1].default_value = scale_v
    L.new(u.outputs[0], us.inputs[0]); L.new(sep.outputs[2], vs.inputs[0])
    comb = N.new("ShaderNodeCombineXYZ")
    L.new(us.outputs[0], comb.inputs[0]); L.new(vs.outputs[0], comb.inputs[1])
    comb.inputs[2].default_value = seed
    fl = N.new("ShaderNodeVectorMath"); fl.operation = "FLOOR"
    fr = N.new("ShaderNodeVectorMath"); fr.operation = "FRACTION"
    L.new(comb.outputs[0], fl.inputs[0]); L.new(comb.outputs[0], fr.inputs[0])
    wn = N.new("ShaderNodeTexWhiteNoise"); wn.noise_dimensions = "3D"
    L.new(fl.outputs[0], wn.inputs["Vector"])
    lit = N.new("ShaderNodeMath"); lit.operation = "GREATER_THAN"; lit.inputs[1].default_value = 1 - lit_frac
    L.new(wn.outputs["Value"], lit.inputs[0])
    # window pane = inner part of each cell
    fsep = N.new("ShaderNodeSeparateXYZ")
    L.new(fr.outputs[0], fsep.inputs[0])
    mk = []
    for i, (lo, hi) in enumerate(((0.18, 0.82), (0.22, 0.72))):
        a = N.new("ShaderNodeMath"); a.operation = "GREATER_THAN"; a.inputs[1].default_value = lo
        b = N.new("ShaderNodeMath"); b.operation = "LESS_THAN"; b.inputs[1].default_value = hi
        L.new(fsep.outputs[i], a.inputs[0]); L.new(fsep.outputs[i], b.inputs[0])
        ab = N.new("ShaderNodeMath"); ab.operation = "MULTIPLY"
        L.new(a.outputs[0], ab.inputs[0]); L.new(b.outputs[0], ab.inputs[1])
        mk.append(ab)
    pane = N.new("ShaderNodeMath"); pane.operation = "MULTIPLY"
    L.new(mk[0].outputs[0], pane.inputs[0]); L.new(mk[1].outputs[0], pane.inputs[1])
    # vertical faces only (no windows on roofs)
    geo = N.new("ShaderNodeNewGeometry")
    nsep = N.new("ShaderNodeSeparateXYZ"); L.new(geo.outputs["Normal"], nsep.inputs[0])
    vert = N.new("ShaderNodeMath"); vert.operation = "LESS_THAN"; vert.inputs[1].default_value = 0.5
    absz = N.new("ShaderNodeMath"); absz.operation = "ABSOLUTE"
    L.new(nsep.outputs[2], absz.inputs[0]); L.new(absz.outputs[0], vert.inputs[0])
    m1 = N.new("ShaderNodeMath"); m1.operation = "MULTIPLY"
    L.new(pane.outputs[0], m1.inputs[0]); L.new(vert.outputs[0], m1.inputs[1])
    m2 = N.new("ShaderNodeMath"); m2.operation = "MULTIPLY"
    L.new(m1.outputs[0], m2.inputs[0]); L.new(lit.outputs[0], m2.inputs[1])
    # warm or cool per window
    hue = N.new("ShaderNodeMix"); hue.data_type = "RGBA"
    hue.inputs["A"].default_value = (*warm, 1); hue.inputs["B"].default_value = (*cool, 1)
    pick = N.new("ShaderNodeMath"); pick.operation = "GREATER_THAN"; pick.inputs[1].default_value = 0.5
    L.new(wn.outputs["Color"], pick.inputs[0])
    L.new(pick.outputs[0], hue.inputs["Factor"])
    # dark unlit panes (glass) and glowing lit ones
    glass = N.new("ShaderNodeMix"); glass.data_type = "RGBA"
    glass.inputs["B"].default_value = (0.004, 0.006, 0.014, 1)
    L.new(src, glass.inputs["A"]); L.new(m1.outputs[0], glass.inputs["Factor"])
    win = N.new("ShaderNodeMix"); win.data_type = "RGBA"
    L.new(glass.outputs["Result"], win.inputs["A"]); L.new(hue.outputs["Result"], win.inputs["B"])
    L.new(m2.outputs[0], win.inputs["Factor"])
    L.new(win.outputs["Result"], em.inputs["Color"])
    return m


def mat_env(name, base, base2=None, tex=None, rim=0.0):
    """Environment toon: light intensity is posterised into hard steps (0.12/0.35/0.8/1.6/3.2) and coloured
    by the light's hue, so street lamps, neon and hit flashes make readable cel-shaded light pools.
    tex: None | 'asphalt' (two-tone patches + cracks) | 'concrete' (stains)."""
    m, nt = ak._nodes(name)
    N, L = nt.nodes, nt.links
    diff = N.new("ShaderNodeBsdfDiffuse"); diff.inputs["Color"].default_value = (1, 1, 1, 1)
    s2r = N.new("ShaderNodeShaderToRGB"); L.new(diff.outputs[0], s2r.inputs[0])
    bw = N.new("ShaderNodeRGBToBW"); L.new(s2r.outputs[0], bw.inputs[0])
    band = N.new("ShaderNodeValToRGB"); band.color_ramp.interpolation = "CONSTANT"
    el = band.color_ramp.elements
    steps = [(0.0, 0.12), (0.04, 0.35), (0.18, 0.8), (0.6, 1.6), (2.0, 3.2)]
    el[0].position, el[0].color = 0.0, (0.12, 0.12, 0.12, 1)
    el[1].position, el[1].color = 0.04 / 4, (0.35, 0.35, 0.35, 1)
    for pos, v in steps[2:]:
        e = el.new(pos / 4); e.color = (v, v, v, 1)
    sc4 = N.new("ShaderNodeMath"); sc4.operation = "MULTIPLY"; sc4.inputs[1].default_value = 0.25
    L.new(bw.outputs[0], sc4.inputs[0]); L.new(sc4.outputs[0], band.inputs[0])
    sep = N.new("ShaderNodeSeparateColor"); L.new(s2r.outputs[0], sep.inputs[0])
    a1 = N.new("ShaderNodeMath"); a1.operation = "MAXIMUM"; L.new(sep.outputs[0], a1.inputs[0]); L.new(sep.outputs[1], a1.inputs[1])
    a2 = N.new("ShaderNodeMath"); a2.operation = "MAXIMUM"; L.new(a1.outputs[0], a2.inputs[0]); L.new(sep.outputs[2], a2.inputs[1])
    a3 = N.new("ShaderNodeMath"); a3.operation = "MAXIMUM"; a3.inputs[1].default_value = 1e-3; L.new(a2.outputs[0], a3.inputs[0])
    hue = N.new("ShaderNodeVectorMath"); hue.operation = "DIVIDE"; L.new(s2r.outputs[0], hue.inputs[0]); L.new(a3.outputs[0], hue.inputs[1])
    # keep a little ambient (unlit areas read as deep blue, not black)
    hmix = N.new("ShaderNodeMix"); hmix.data_type = "RGBA"; hmix.inputs["Factor"].default_value = 0.0
    L.new(hue.outputs[0], hmix.inputs["A"])
    basec = N.new("ShaderNodeRGB"); basec.outputs[0].default_value = (*base, 1)
    col = basec.outputs[0]
    if tex:
        tc = N.new("ShaderNodeTexCoord")
        nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.35 if tex == "asphalt" else 0.6
        nz.inputs["Detail"].default_value = 3
        L.new(tc.outputs["Object"], nz.inputs["Vector"])
        st = N.new("ShaderNodeValToRGB"); st.color_ramp.interpolation = "CONSTANT"
        st.color_ramp.elements[0].color = (*base, 1)
        st.color_ramp.elements[1].position = 0.55; st.color_ramp.elements[1].color = (*(base2 or [c * 0.7 for c in base]), 1)
        L.new(nz.outputs["Fac"], st.inputs[0]); col = st.outputs[0]
        if tex == "asphalt":
            vo = N.new("ShaderNodeTexVoronoi"); vo.feature = "DISTANCE_TO_EDGE"; vo.inputs["Scale"].default_value = 0.22
            L.new(tc.outputs["Object"], vo.inputs["Vector"])
            dn = N.new("ShaderNodeTexNoise"); dn.inputs["Scale"].default_value = 1.5
            L.new(tc.outputs["Object"], dn.inputs["Vector"])
            ck = N.new("ShaderNodeMath"); ck.operation = "LESS_THAN"; ck.inputs[1].default_value = 0.018
            L.new(vo.outputs["Distance"], ck.inputs[0])
            cm = N.new("ShaderNodeMath"); cm.operation = "GREATER_THAN"; cm.inputs[1].default_value = 0.5
            L.new(dn.outputs["Fac"], cm.inputs[0])
            cr = N.new("ShaderNodeMath"); cr.operation = "MULTIPLY"; L.new(ck.outputs[0], cr.inputs[0]); L.new(cm.outputs[0], cr.inputs[1])
            mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs["B"].default_value = (0.002, 0.002, 0.005, 1)
            L.new(col, mx.inputs["A"]); L.new(cr.outputs[0], mx.inputs["Factor"]); col = mx.outputs["Result"]
    lit = N.new("ShaderNodeMix"); lit.data_type = "RGBA"; lit.blend_type = "MULTIPLY"; lit.inputs["Factor"].default_value = 1
    L.new(col, lit.inputs["A"]); L.new(hmix.outputs["Result"], lit.inputs["B"])
    lit2 = N.new("ShaderNodeMix"); lit2.data_type = "RGBA"; lit2.blend_type = "MULTIPLY"; lit2.inputs["Factor"].default_value = 1
    L.new(lit.outputs["Result"], lit2.inputs["A"]); L.new(band.outputs[0], lit2.inputs["B"])
    amb = N.new("ShaderNodeMix"); amb.data_type = "RGBA"; amb.blend_type = "ADD"; amb.inputs["Factor"].default_value = 1
    amb.inputs["B"].default_value = (base[0] * 0.15 + 0.002, base[1] * 0.15 + 0.003, base[2] * 0.2 + 0.008, 1)
    L.new(lit2.outputs["Result"], amb.inputs["A"])
    em = N.new("ShaderNodeEmission"); L.new(amb.outputs["Result"], em.inputs["Color"])
    out = N.new("ShaderNodeOutputMaterial"); L.new(em.outputs[0], out.inputs["Surface"])
    return m


# ------------------------------------------------------------------ materials (linear RGB)
M = {}
for i, base in enumerate(((0.16, 0.15, 0.26), (0.2, 0.13, 0.17), (0.11, 0.16, 0.24), (0.22, 0.19, 0.17))):
    m = mat_env(f"Wall{i}", base, tex="concrete")
    M[f"wall{i}"] = add_windows(m, 1.1, 0.62, 0.22 + 0.08 * i, (1.0, 0.55, 0.22), (0.45, 0.75, 1.0), i * 13.0)
M["roof"] = mat_env("Roof", (0.09, 0.09, 0.14))
M["asphalt"] = mat_env("Asphalt", (0.13, 0.13, 0.17), (0.09, 0.09, 0.125), tex="asphalt")
M["walk"] = mat_env("Sidewalk", (0.2, 0.19, 0.22), tex="concrete")
M["rubble"] = mat_env("Rubble", (0.24, 0.21, 0.22), tex="concrete")
M["metal"] = mat_env("Metal", (0.15, 0.16, 0.2))
M["car"] = mat_env("CarPaint", (0.4, 0.06, 0.08))
M["lamp"] = emit_mat("LampHead", (1.0, 0.62, 0.3), 12.0)
M["core"] = emit_mat("CraterCore", (1.0, 0.1, 0.05), 2.2)
NEON = [emit_mat(f"Neon{i}", c, 9.0) for i, c in enumerate(((1.0, 0.1, 0.55), (0.1, 0.8, 1.0), (1.0, 0.55, 0.08), (0.6, 0.2, 1.0)))]

# puddles: dark glossy mirror for neon reflections
pm, pnt = ak._nodes("Puddle")
g = pnt.nodes.new("ShaderNodeBsdfGlossy"); g.inputs["Roughness"].default_value = 0.04
g.inputs["Color"].default_value = (0.25, 0.3, 0.45, 1)
po = pnt.nodes.new("ShaderNodeOutputMaterial"); pnt.links.new(g.outputs[0], po.inputs["Surface"])
M["puddle"] = pm

# ------------------------------------------------------------------ ground
plane("Street", (0, 60, 0), (16, 260), M["asphalt"])
for sx in (-1, 1):
    box(f"Curb{sx}", (sx * 8.6, 60, 0.09), (1.2, 260, 0.18), M["walk"], ol=0.03)
    plane(f"Walk{sx}", (sx * 10.6, 60, 0.18), (3.0, 260), M["walk"])
    # lane dashes
for y in range(-20, 200, 6):
    plane(f"Dash{y}", (0, y, 0.005), (0.18, 2.6), emit_mat("LaneDash", (0.55, 0.52, 0.45), 0.35))
def puddle(name, loc, rx, ry):
    n = 28
    pts = []
    for k in range(n):
        a = k / n * math.tau
        r = 1 + 0.22 * math.sin(3 * a + rx * 5) + 0.12 * math.sin(7 * a + ry * 3) + rng.uniform(-0.05, 0.05)
        pts.append((rx * r * math.cos(a), ry * r * math.sin(a), 0))
    me = bpy.data.meshes.new(name); me.from_pydata(pts, [], [list(range(n))]); me.update()
    o = link(bpy.data.objects.new(name, me)); o.location = loc; o.rotation_euler = (0, 0, rng.uniform(0, 3.14))
    o.data.materials.append(M["puddle"])
for i in range(16):
    puddle(f"Puddle{i}", (rng.uniform(-6.5, 6.5), rng.uniform(-8, 120), 0.012), rng.uniform(0.6, 1.8), rng.uniform(0.4, 1.1))

# ------------------------------------------------------------------ buildings (both sides, broken tops near the crater)
for side in (-1, 1):
    y = -24.0
    while y < 210:
        w = rng.uniform(7, 13)
        d = rng.uniform(9, 16)
        h = rng.uniform(14, 46) if abs(y - 40) > 18 else rng.uniform(9, 22)
        x = side * (12.5 + d / 2 + rng.uniform(0, 1.5))
        mat = M[f"wall{rng.randrange(4)}"]
        b = box(f"Bld{side}_{int(y)}", (x, y + w / 2, h / 2), (d, w, h), mat, ol=0.1)
        b.data.materials.append(M["roof"])
        # rooftop clutter and a broken crown near the crater
        for k in range(rng.randrange(1, 4)):
            box(f"Roof{side}_{int(y)}_{k}", (x + rng.uniform(-d / 3, d / 3), y + w / 2 + rng.uniform(-w / 3, w / 3), h + 0.8),
                (rng.uniform(1, 3), rng.uniform(1, 3), rng.uniform(0.8, 2.4)), M["metal"], ol=0.05)
        if abs(y - 40) < 30:
            for k in range(4):
                box(f"Crown{side}_{int(y)}_{k}", (x + rng.uniform(-d / 2.5, d / 2.5), y + w / 2 + rng.uniform(-w / 2.5, w / 2.5),
                    h + rng.uniform(0.2, 2.5)), (rng.uniform(1.5, 4), rng.uniform(1.5, 4), rng.uniform(1, 4)), M["rubble"],
                    rot=(rng.uniform(-0.5, 0.5), rng.uniform(-0.5, 0.5), rng.uniform(0, 3)), ol=0.06)
        # vertical neon sign on the street face (abstract glyph strip, no text)
        if rng.random() < 0.55:
            nx = side * (12.4 + rng.uniform(0, 0.6))
            nz = rng.uniform(5, min(h - 2, 18))
            nm = rng.choice(NEON)
            box(f"SignBack{side}_{int(y)}", (nx, y + w / 2, nz), (0.35, 1.3, 5.0), M["metal"], ol=0.04)
            for gi in range(5):
                box(f"Glyph{side}_{int(y)}_{gi}", (nx - side * 0.2, y + w / 2 + rng.uniform(-0.3, 0.3), nz - 2 + gi * 0.95),
                    (0.08, rng.uniform(0.4, 0.95), rng.uniform(0.25, 0.6)), nm, ol=0)
            L = bpy.data.lights.new(f"SignL{side}_{int(y)}", "POINT")
            L.color = nm.node_tree.nodes["Emission"].inputs["Color"].default_value[:3]
            L.energy, L.shadow_soft_size = 900, 1.5
            lo = link(bpy.data.objects.new(L.name, L)); lo.location = (nx - side * 2.0, y + w / 2, nz)
        y += w + rng.uniform(0.3, 2.5)

# ------------------------------------------------------------------ street furniture: lamps, wires, wreck, debris
poles = []
for i, y in enumerate(range(-16, 200, 22)):
    for side in (-1, 1):
        if (i + (side > 0)) % 2:
            continue
        x = side * 9.6
        box(f"Pole{side}_{y}", (x, y, 4.0), (0.22, 0.22, 8.0), M["metal"], ol=0.03)
        box(f"Arm{side}_{y}", (x - side * 1.1, y, 7.9), (2.2, 0.16, 0.16), M["metal"], ol=0.03)
        box(f"Head{side}_{y}", (x - side * 2.0, y, 7.75), (0.7, 0.35, 0.2), M["lamp"], ol=0.02)
        sl = bpy.data.lights.new(f"Street{side}_{y}", "SPOT")
        sl.color, sl.energy, sl.spot_size, sl.spot_blend, sl.shadow_soft_size = (1.0, 0.6, 0.3), 2600, 1.1, 0.6, 0.3
        so = link(bpy.data.objects.new(sl.name, sl)); so.location = (x - side * 2.0, y, 7.6)
        poles.append(Vector((x, y, 7.6)))
# sagging power lines between consecutive poles on each side
for side in (-1, 1):
    ps = sorted([p for p in poles if p.x * side > 0], key=lambda p: p.y)
    for a, b in zip(ps, ps[1:]):
        cu = bpy.data.curves.new("Wire", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.025
        sp = cu.splines.new("POLY"); sp.points.add(10)
        for k in range(11):
            t = k / 10
            p = a.lerp(b, t) + Vector((0, 0, 0.45 - 1.6 * t * (1 - t) * 4 * 0.5))
            sp.points[k].co = (p.x, p.y, p.z + 0.3, 1)
        wo = link(bpy.data.objects.new("Wire", cu)); wo.data.materials.append(ak._outline_mat((0.01, 0.01, 0.02)) if False else M["metal"])

CLEAR = [(1.8, 31.5), (1.4, 33.5), (0.4, 37.3), (0, 33.5), (0.5, 19.0), (0.3, 30.2), (1.6, 21.0), (1.9, 15.5), (0.6, -6), (0.6, -4)]


def clear(x, y, r=2.2):
    return all((x - cx) ** 2 + (y - cy) ** 2 > r * r for cx, cy in CLEAR)


# crater at y=40: ring of tilted asphalt slabs, glowing red core, smoke-lit rubble
CR = Vector((0, 40, 0))
for k in range(26):
    a = k / 26 * math.tau + rng.uniform(-0.08, 0.08)
    r = rng.uniform(2.6, 7.2) * (1 + 0.25 * math.sin(3 * a))
    box(f"Slab{k}", (CR.x + r * math.cos(a), CR.y + r * math.sin(a), rng.uniform(0.2, 0.9)),
        (rng.uniform(0.9, 3.6), rng.uniform(0.6, 2.6), rng.uniform(0.2, 0.5)), M["asphalt"],
        rot=(rng.uniform(-0.2, 0.2) + 0.55 * math.sin(a), -0.55 * math.cos(a) + rng.uniform(-0.2, 0.2), a), ol=0.05)
bpy.ops.mesh.primitive_circle_add(vertices=48, radius=2.4, fill_type="NGON", location=(CR.x, CR.y, 0.03))
core = bpy.context.active_object; core.name = "CraterCore"
for c in core.users_collection:
    c.objects.unlink(core)
col.objects.link(core); core.data.materials.append(M["core"])
for k in range(14):
    a = rng.uniform(0, math.tau); ln = rng.uniform(4, 13)
    seg = 3
    x0, y0 = CR.x + 2.0 * math.cos(a), CR.y + 2.0 * math.sin(a)
    for j in range(seg):
        a2 = a + rng.uniform(-0.35, 0.35); l2 = ln / seg
        x1, y1 = x0 + l2 * math.cos(a2), y0 + l2 * math.sin(a2)
        fis = box(f"Fissure{k}_{j}", ((x0 + x1) / 2, (y0 + y1) / 2, 0.02), (l2, 0.12 * (1 - j / seg) + 0.04, 0.03), M["core"], rot=(0, 0, a2), ol=0)
        x0, y0 = x1, y1
cl = bpy.data.lights.new("CraterLight", "POINT"); cl.color, cl.energy, cl.shadow_soft_size = (1.0, 0.12, 0.06), 9000, 2.5
clo = link(bpy.data.objects.new("CraterLight", cl)); clo.location = (CR.x, CR.y, 1.2)
for k in range(140):
    a = rng.uniform(0, math.tau); r = rng.uniform(2.5, 16)
    s = rng.uniform(0.12, 0.6) * (1.6 if r < 7 else 1)
    if not clear(CR.x + r * math.cos(a), CR.y + r * math.sin(a) * 1.4):
        continue
    box(f"Debris{k}", (CR.x + r * math.cos(a), CR.y + r * math.sin(a) * 1.4, s / 3), (s, s * rng.uniform(0.6, 1.4), s * 0.6),
        M["rubble"], rot=(rng.uniform(0, 3), rng.uniform(0, 3), rng.uniform(0, 3)), ol=0.02 if s > 0.3 else 0)
for k in range(90):
    y = rng.uniform(-8, 110); x = rng.uniform(-8, 8); s = rng.uniform(0.08, 0.5)
    if abs(y - 40) < 16 or not clear(x, y):
        continue
    box(f"Litter{k}", (x, y, s / 3), (s, s * rng.uniform(0.6, 1.6), s * 0.5), M["rubble"],
        rot=(rng.uniform(0, 3), rng.uniform(0, 3), rng.uniform(0, 3)), ol=0.015 if s > 0.25 else 0)
for k, (x, y) in enumerate(((-3.6, -1.0), (3.4, 1.5), (-2.2, 5.5))):
    box(f"FgSlab{k}", (x, y, 0.25), (rng.uniform(1.4, 2.4), rng.uniform(0.9, 1.6), 0.28), M["asphalt"],
        rot=(rng.uniform(-0.35, 0.35), rng.uniform(-0.35, 0.35), rng.uniform(0, 3)), ol=0.04)
sm = bpy.data.materials.new("CraterSmoke"); sm.use_nodes = True
snt = sm.node_tree; snt.nodes.clear()
pv = snt.nodes.new("ShaderNodeVolumePrincipled"); pv.inputs["Color"].default_value = (0.35, 0.3, 0.35, 1)
tcs = snt.nodes.new("ShaderNodeTexCoord"); nzs = snt.nodes.new("ShaderNodeTexNoise")
nzs.inputs["Scale"].default_value = 2.2; nzs.inputs["Detail"].default_value = 4
snt.links.new(tcs.outputs["Generated"], nzs.inputs["Vector"])
grs = snt.nodes.new("ShaderNodeTexGradient"); grs.gradient_type = "SPHERICAL"
snt.links.new(tcs.outputs["Generated"], grs.inputs["Vector"]) if False else None
mp2 = snt.nodes.new("ShaderNodeMapping"); mp2.inputs["Location"].default_value = (-0.5, -0.5, -0.5); mp2.inputs["Scale"].default_value = (2, 2, 1.2)
snt.links.new(tcs.outputs["Generated"], mp2.inputs[0]); snt.links.new(mp2.outputs[0], grs.inputs["Vector"])
den = snt.nodes.new("ShaderNodeMath"); den.operation = "MULTIPLY"
snt.links.new(nzs.outputs["Fac"], den.inputs[0]); snt.links.new(grs.outputs["Fac"], den.inputs[1])
th = snt.nodes.new("ShaderNodeMath"); th.operation = "MULTIPLY"; th.inputs[1].default_value = 0.9
snt.links.new(den.outputs[0], th.inputs[0]); snt.links.new(th.outputs[0], pv.inputs["Density"])
so_ = snt.nodes.new("ShaderNodeOutputMaterial"); snt.links.new(pv.outputs[0], so_.inputs["Volume"])
smoke = box("CraterSmoke", (CR.x, CR.y + 1.5, 11), (8, 8, 16), sm, ol=0)
# wrecked car on its side and a fallen sign
car = box("CarBody", (-5.2, 52, 0.9), (2.0, 4.4, 1.0), M["car"], rot=(0.0, 1.35, 0.25), ol=0.06)
box("CarCabin", (-4.55, 52.2, 1.3), (1.3, 2.4, 0.9), M["metal"], rot=(0.0, 1.35, 0.25), ol=0.05)
box("FallenSign", (4.5, 28, 0.3), (0.3, 5.0, 1.4), M["metal"], rot=(1.45, 0, 0.3), ol=0.05)
for gi in range(4):
    box(f"FallenGlyph{gi}", (4.2 + gi * 0.35, 26.6 + gi * 0.9, 0.5), (0.25, 0.7, 0.06), NEON[1], rot=(0, 0, 0.3), ol=0)

# ------------------------------------------------------------------ world: deep blue night + volumetric fog
w = bpy.data.worlds.new("Night"); sc.world = w; w.use_nodes = True
wn = w.node_tree; wn.nodes.clear()
bg = wn.nodes.new("ShaderNodeBackground"); bg.inputs["Strength"].default_value = 1.0
grad = wn.nodes.new("ShaderNodeTexGradient"); tc = wn.nodes.new("ShaderNodeTexCoord")
mp = wn.nodes.new("ShaderNodeMapping"); mp.inputs["Rotation"].default_value = (0, -math.pi / 2, 0)
ramp = wn.nodes.new("ShaderNodeValToRGB")
ramp.color_ramp.elements[0].color = (0.004, 0.004, 0.014, 1)
ramp.color_ramp.elements[1].position = 0.62
ramp.color_ramp.elements[1].color = (0.03, 0.025, 0.08, 1)
wn.links.new(tc.outputs["Generated"], mp.inputs[0]); wn.links.new(mp.outputs[0], grad.inputs[0])
wn.links.new(grad.outputs["Fac"], ramp.inputs[0])
star = wn.nodes.new("ShaderNodeTexVoronoi"); star.inputs["Scale"].default_value = 260
wn.links.new(tc.outputs["Generated"], star.inputs["Vector"])
sth = wn.nodes.new("ShaderNodeMath"); sth.operation = "LESS_THAN"; sth.inputs[1].default_value = 0.035
wn.links.new(star.outputs["Distance"], sth.inputs[0])
sadd = wn.nodes.new("ShaderNodeMix"); sadd.data_type = "RGBA"; sadd.blend_type = "ADD"
sadd.inputs["B"].default_value = (0.5, 0.55, 0.8, 1)
wn.links.new(ramp.outputs[0], sadd.inputs["A"]); wn.links.new(sth.outputs[0], sadd.inputs["Factor"])
wn.links.new(sadd.outputs["Result"], bg.inputs["Color"])
vol = wn.nodes.new("ShaderNodeVolumePrincipled")
vol.inputs["Density"].default_value = 0.0055
vol.inputs["Color"].default_value = (0.5, 0.58, 1.0, 1)
wo_ = wn.nodes.new("ShaderNodeOutputWorld")
wn.links.new(bg.outputs[0], wo_.inputs["Surface"]); wn.links.new(vol.outputs[0], wo_.inputs["Volume"])

# moon key (cool, from behind-right) and a soft cyan sky fill
moon = bpy.data.lights.new("Moon", "SUN"); moon.color, moon.energy, moon.angle = (0.55, 0.65, 1.0), 0.9, 0.02
mo = link(bpy.data.objects.new("Moon", moon)); mo.rotation_euler = Euler((math.radians(58), 0, math.radians(150)))
bpy.ops.mesh.primitive_circle_add(vertices=64, radius=9, fill_type="NGON", location=(-8, 270, 118), rotation=(math.radians(80), 0, 0))
moonDisc = bpy.context.active_object; moonDisc.name = "MoonDisc"
for c in moonDisc.users_collection:
    c.objects.unlink(moonDisc)
col.objects.link(moonDisc); moonDisc.data.materials.append(emit_mat("MoonGlow", (0.75, 0.82, 1.0), 5.0))

# hit light at the collision point (keyed below): colour flashes for 199 / 354 / 443 / 487-520 / 576 / 620 / white-out
HIT = Vector((0, 31, 2.0))
hl = bpy.data.lights.new("HitLight", "POINT"); hl.shadow_soft_size = 1.0
hlo = link(bpy.data.objects.new("HitLight", hl)); hlo.location = HIT


def key_light(frame, energy, color):
    hl.energy, hl.color = energy, color
    hl.keyframe_insert("energy", frame=frame); hl.keyframe_insert("color", frame=frame)


BLUE, RED, VIOLET, WHITE = (0.3, 0.6, 1.0), (1.0, 0.12, 0.08), (0.65, 0.3, 1.0), (1.0, 0.95, 1.0)
key_light(0, 0, WHITE)
for f, e, c in ((143, 0, RED), (144, 2500, RED), (150, 0, RED), (198, 0, BLUE), (199, 5000, BLUE), (210, 0, BLUE),
                (353, 0, BLUE), (354, 2000, BLUE), (366, 0, BLUE), (442, 0, WHITE), (443, 7000, WHITE), (456, 600, VIOLET),
                (487, 3000, BLUE), (492, 0, BLUE), (498, 3000, RED), (503, 0, RED), (509, 3000, BLUE), (514, 0, BLUE),
                (520, 3000, RED), (525, 0, RED), (575, 0, VIOLET), (576, 12000, VIOLET), (600, 4000, VIOLET),
                (619, 2500, VIOLET), (620, 14000, WHITE), (650, 5000, WHITE), (665, 5000, WHITE), (700, 60000, WHITE), (708, 0, WHITE)):
    key_light(f, e, c)
# crater glow breathes; it flares on the drop and dies in the gap
cl.energy = 9000; cl.keyframe_insert("energy", frame=0)
for f, e in ((222, 9000), (300, 4000), (392, 5000), (549, 14000), (566, 1500), (575, 1500), (576, 30000), (640, 18000), (719, 9000)):
    cl.energy = e; cl.keyframe_insert("energy", frame=f)
for fc in (hl.animation_data.action.fcurves if hl.animation_data and hasattr(hl.animation_data.action, "fcurves") else []):
    for kp in fc.keyframe_points:
        kp.interpolation = "LINEAR"

# ------------------------------------------------------------------ cameras: one per shot, bound with timeline markers
cams = {}


def look(cam_obj, target):
    d = Vector(target) - cam_obj.location
    cam_obj.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


def cam(name, lens, keys, frame0, dof=None):
    """keys: [(frame, loc, target, lens_or_None)]; marker at frame0."""
    cd = bpy.data.cameras.new(name)
    cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36.0; cd.lens = lens
    cd.clip_start, cd.clip_end = 0.05, 600
    if dof:
        cd.dof.use_dof = True; cd.dof.focus_distance = dof[0]; cd.dof.aperture_fstop = dof[1]
    o = link(bpy.data.objects.new(name, cd))
    for f, loc, tgt, ln in keys:
        o.location = loc
        look(o, tgt)
        o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f)
        if ln:
            cd.lens = ln; cd.keyframe_insert("lens", frame=f)
    m = sc.timeline_markers.new(name, frame=frame0)
    m.camera = o
    cams[name] = o
    return o


C = CR + Vector((0, 0, 2.2))
cam("S01_city", 24, [(0, (0.6, -6, 1.0), (0, 40, 4.5), None), (43, (0.6, -4, 5.5), (0, 40, 3.0), None)], 0)
cam("S02_red_low", 18, [(44, (1.8, 31.5, 0.45), (0, 40, 2.8), None), (88, (1.4, 33.5, 0.45), (0, 40, 2.6), None)], 44, dof=(7.5, 4))
cam("S03_red_cu", 85, [(89, (0.4, 37.3, 2.05), (0, 40, 2.15), None), (132, (0.35, 37.6, 2.05), (0, 40, 2.15), None)], 89, dof=(2.7, 2.0))
cam("S04_slash", 35, [(133, (0, 33.5, 1.6), (-9, 36, 2.5), None), (139, (0, 33.5, 1.6), (0, 40, 2.0), None),
                      (176, (0, 34.2, 1.6), (0, 40, 2.0), None)], 133)
cam("S05_block", 50, [(177, (0.5, 19.0, 1.7), (0, 40, 1.9), 30), (181, (0.5, 19.0, 1.7), (0, 40, 1.9), 60),
                      (222, (0.5, 19.2, 1.7), (0, 40, 1.9), 64)], 177, dof=(1.6, 2.8))
cam("S06_blind_ecu", 135, [(223, (0.05, 23.6, 1.78), (0, 22, 1.76), None), (310, (0.05, 23.45, 1.78), (0, 22, 1.76), None)], 223, dof=(1.5, 2.0))
cam("S07_face_cu", 85, [(311, (0.1, 24.2, 1.86), (0, 22, 1.74), None), (353, (0.1, 24.2, 1.76), (0, 22, 1.70), None)], 311, dof=(2.2, 2.0))
cam("S08_eyes_ecu", 135, [(354, (0.02, 23.1, 1.78), (0, 22, 1.78), None), (392, (0.02, 23.05, 1.78), (0, 22, 1.78), None)], 354, dof=(1.1, 2.0))
cam("S09_two_shot", 18, [(393, (9.6, 28.5, 2.4), (0, 31, 1.8), None), (442, (9.6, 33.5, 2.4), (0, 31, 1.8), None)], 393)
orb = [(443 + 4 * i, (HIT.x + 13 * math.sin(a), HIT.y - 13 * math.cos(a), 1.4 + 0.25 * math.sin(i * 1.7)), HIT, None)
       for i, a in enumerate([math.radians(-20 + 40 * k / 10) for k in range(11)])]
cam("S10_clash_orbit", 24, orb, 443)
for i, (f, pos) in enumerate(((487, (2.5, 28, 1.0)), (498, (-3, 34, 2.8)), (509, (4, 33, 0.6)), (520, (-2, 27, 2.2)))):
    cam(f"S11_mont{i}", 28 + 8 * i, [(f, pos, HIT, None), (f + 10, Vector(pos) * 0.97 + HIT * 0.03, HIT, None)], f)
cam("S12_blue_cu", 85, [(532, (0.3, 30.2, 1.8), (0, 28, 1.76), None), (575, (0.3, 29.9, 1.78), (0, 28, 1.76), None)], 532, dof=(2.1, 2.0))
cam("S13_drop", 35, [(576, (1.6, 21.0, 1.5), (0, 40, 2.8), None), (619, (1.9, 15.5, 1.9), (0, 40, 3.2), None)], 576)
orb2 = [(620 + 4 * i, (HIT.x + 15 * math.sin(a), HIT.y - 15 * math.cos(a), 2.0 + 2.0 * i / 11), HIT + Vector((0, 0, 1)), None)
        for i, a in enumerate([math.radians(-90 + 180 * k / 11) for k in range(12)])]
cam("S14_orbit180", 24, orb2, 620)
cam("S15_aerial", 24, [(665, (0, 22, 9), (0, 33, 0), None), (708, (0, 4, 78), (0, 38, 0), None)], 665)
m16 = sc.timeline_markers.new("S16_loop", frame=709); m16.camera = cams["S01_city"]
# shot 16 reuses shot 1's FIRST framing: hold that pose for 709-719
s1 = cams["S01_city"]; s1.location = (0.6, -6, 1.0); look(s1, (0, 40, 4.5))
s1.keyframe_insert("location", frame=709); s1.keyframe_insert("rotation_euler", frame=709)
s1.keyframe_insert("location", frame=719); s1.keyframe_insert("rotation_euler", frame=719)
sc.camera = s1

# ------------------------------------------------------------------ save, camera export, render
os.makedirs(os.path.dirname(OUT_BLEND), exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=OUT_BLEND)
frames = []
for f in range(720):
    sc.frame_set(f)
    c = sc.camera
    frames.append({"f": f, "cam": c.name, "matrix": [list(r) for r in c.matrix_world], "lens": c.data.lens,
                   "sensor_h": c.data.sensor_height})
json.dump({"res": [1080, 1920], "fps": 24, "frames": frames}, open(CAM_JSON, "w"))
print("camera json ->", CAM_JSON)

if "--render" in ARGS:
    step = int(arg("--step", "2"))
    a, b = (int(x) for x in arg("--frames", "0-719").split("-"))
    os.makedirs(OUT_RENDER, exist_ok=True)
    for f in range(a, b + 1, step):
        sc.frame_set(f)
        sc.render.filepath = os.path.join(OUT_RENDER, f"{f:04d}.png")
        bpy.ops.render.render(write_still=True)
        print("rendered", f, flush=True)
