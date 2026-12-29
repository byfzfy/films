"""Stair demo scene. Run headless:
  blender -b --factory-startup -P build.py -- OUTDIR [frame_start frame_end] [samples] [save.blend]
Renders PNG frames (720x1280, EEVEE) of: rival rushes and gets crushed, hero adapts, boulder, clock portal, lightning.
"""
import bpy, bmesh, math, random, sys, os
from mathutils import Vector, Matrix, Euler

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import events as E

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = argv[0] if argv else "D:/studio/blender/stair_demo/frames"
F0 = int(argv[1]) if len(argv) > 2 else 1
F1 = int(argv[2]) if len(argv) > 2 else E.N_FRAMES
SAMPLES = int(argv[3]) if len(argv) > 3 else 24
SAVE = argv[4] if len(argv) > 4 else ""

random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE"
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.fps = E.FPS
sc.frame_start, sc.frame_end = 1, E.N_FRAMES
sc.render.image_settings.file_format = "PNG"
sc.view_settings.view_transform = "Standard"
sc.view_settings.look = "None"
sc.eevee.taa_render_samples = SAMPLES
try:
    sc.eevee.use_raytracing = False
except Exception:
    pass

COL = sc.collection


def link(o):
    COL.objects.link(o)
    return o


def new_mat(name, color=(0.5, 0.5, 0.5, 1), rough=0.8, emit=None, strength=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = color
    p.inputs["Roughness"].default_value = rough
    if emit is not None:
        p.inputs["Emission Color"].default_value = emit
        p.inputs["Emission Strength"].default_value = strength
    return m


def emit_mat(name, color, strength):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = color
    e.inputs["Strength"].default_value = strength
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(e.outputs[0], o.inputs["Surface"])
    return m, e


def toon_mat(name, base, shadow=0.42, tint=None):
    """Diffuse -> Shader to RGB -> constant ramp -> emission (cel shading that still takes light colour)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    d = nt.nodes.new("ShaderNodeBsdfDiffuse")
    d.inputs["Color"].default_value = (1, 1, 1, 1)
    s2r = nt.nodes.new("ShaderNodeShaderToRGB")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "CONSTANT"
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (shadow, shadow, shadow * 1.1, 1)
    ramp.color_ramp.elements[1].position = 0.06
    ramp.color_ramp.elements[1].color = (0.78, 0.78, 0.8, 1)
    e3 = ramp.color_ramp.elements.new(0.3)
    e3.color = (1, 1, 1, 1)
    bw = nt.nodes.new("ShaderNodeRGBToBW")
    mul = nt.nodes.new("ShaderNodeMix")
    mul.data_type = "RGBA"
    mul.blend_type = "MULTIPLY"
    mul.inputs[0].default_value = 1.0
    mul.inputs[6].default_value = base
    em = nt.nodes.new("ShaderNodeEmission")
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(d.outputs[0], s2r.inputs[0])
    nt.links.new(s2r.outputs[0], bw.inputs[0])
    nt.links.new(bw.outputs[0], ramp.inputs[0])
    nt.links.new(ramp.outputs[0], mul.inputs[7])
    nt.links.new(mul.outputs[2], em.inputs["Color"])
    nt.links.new(em.outputs[0], out.inputs["Surface"])
    return m


def outline_mat(name, color):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission")
    e.inputs["Color"].default_value = color
    t = nt.nodes.new("ShaderNodeBsdfTransparent")
    lp = nt.nodes.new("ShaderNodeLightPath")
    mix = nt.nodes.new("ShaderNodeMixShader")
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(lp.outputs["Is Shadow Ray"], mix.inputs[0])
    nt.links.new(e.outputs[0], mix.inputs[1])
    nt.links.new(t.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], o.inputs["Surface"])
    m.use_backface_culling = True
    try:
        m.use_transparent_shadow = True
    except Exception:
        pass
    return m, e


def smooth_mesh(me):
    for p in me.polygons:
        p.use_smooth = True


def capsule(name, r, L, mats, outline=0.03, top_pivot=True):
    """Capsule hanging down from its origin (joint)."""
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=False, segments=14, radius1=r, radius2=r, depth=L,
                          matrix=Matrix.Translation((0, 0, -L / 2)))
    bmesh.ops.create_uvsphere(bm, u_segments=14, v_segments=8, radius=r, matrix=Matrix.Translation((0, 0, 0)))
    bmesh.ops.create_uvsphere(bm, u_segments=14, v_segments=8, radius=r, matrix=Matrix.Translation((0, 0, -L)))
    bm.to_mesh(me)
    bm.free()
    smooth_mesh(me)
    for m in mats:
        me.materials.append(m)
    ob = link(bpy.data.objects.new(name, me))
    add_outline(ob, outline)
    return ob


def blob(name, r, scale, mats, outline=0.03):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=r)
    bmesh.ops.transform(bm, matrix=Matrix.Diagonal((scale[0], scale[1], scale[2], 1)), verts=bm.verts)
    bm.to_mesh(me)
    bm.free()
    smooth_mesh(me)
    for m in mats:
        me.materials.append(m)
    ob = link(bpy.data.objects.new(name, me))
    add_outline(ob, outline)
    return ob


def add_outline(ob, t):
    md = ob.modifiers.new("Outline", "SOLIDIFY")
    md.thickness = -t
    md.use_flip_normals = True
    md.offset = 1.0
    md.material_offset = len(ob.data.materials) - 1


def keyf(ob, f, **kw):
    for k, v in kw.items():
        setattr(ob, k, v)
        ob.keyframe_insert(k, frame=f)


# ---------------------------------------------------------------- world, floor, curtain
w = bpy.data.worlds.new("W")
sc.world = w
w.use_nodes = True
bg = w.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.012, 0.010, 0.022, 1)
bg.inputs[1].default_value = 1.0

stone = new_mat("Stone", (0.42, 0.40, 0.39, 1), 0.85)
nt = stone.node_tree
noise = nt.nodes.new("ShaderNodeTexNoise")
noise.inputs["Scale"].default_value = 5.0
noise.inputs["Detail"].default_value = 12.0
ramp = nt.nodes.new("ShaderNodeValToRGB")
ramp.color_ramp.elements[0].color = (0.22, 0.21, 0.21, 1)
ramp.color_ramp.elements[1].color = (0.62, 0.59, 0.57, 1)
bump = nt.nodes.new("ShaderNodeBump")
bump.inputs["Strength"].default_value = 0.35
tc = nt.nodes.new("ShaderNodeTexCoord")
nt.links.new(tc.outputs["Object"], noise.inputs["Vector"])
nt.links.new(noise.outputs["Fac"], ramp.inputs[0])
nt.links.new(ramp.outputs[0], nt.nodes["Principled BSDF"].inputs["Base Color"])
nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
nt.links.new(bump.outputs[0], nt.nodes["Principled BSDF"].inputs["Normal"])

floor_m = new_mat("Floor", (0.10, 0.10, 0.12, 1), 0.55)
fn = floor_m.node_tree
n2 = fn.nodes.new("ShaderNodeTexNoise")
n2.inputs["Scale"].default_value = 1.4
n2.inputs["Detail"].default_value = 8.0
r2 = fn.nodes.new("ShaderNodeValToRGB")
r2.color_ramp.elements[0].color = (0.035, 0.035, 0.05, 1)
r2.color_ramp.elements[1].color = (0.20, 0.19, 0.22, 1)
tc2 = fn.nodes.new("ShaderNodeTexCoord")
fn.links.new(tc2.outputs["Object"], n2.inputs["Vector"])
fn.links.new(n2.outputs["Fac"], r2.inputs[0])
fn.links.new(r2.outputs[0], fn.nodes["Principled BSDF"].inputs["Base Color"])

bm = bmesh.new()
bmesh.ops.create_grid(bm, x_segments=2, y_segments=2, size=60)
me = bpy.data.meshes.new("Floor")
bm.to_mesh(me)
bm.free()
me.materials.append(floor_m)
floor = link(bpy.data.objects.new("Floor", me))
floor.location = (12, 0, -0.02)

curtain_m = new_mat("Curtain", (0.07, 0.065, 0.08, 1), 0.95)
bm = bmesh.new()
bmesh.ops.create_grid(bm, x_segments=160, y_segments=24, size=1)
for v in bm.verts:
    x, z = v.co.x * 50 + 12, (v.co.y + 1) * 9
    v.co = Vector((x, 5.0 + 0.55 * math.sin(x * 2.4) + 0.25 * math.sin(x * 5.3 + 1), z))
bm.faces.ensure_lookup_table()
me = bpy.data.meshes.new("Curtain")
bm.to_mesh(me)
bm.free()
smooth_mesh(me)
me.materials.append(curtain_m)
link(bpy.data.objects.new("Curtain", me))

# ---------------------------------------------------------------- staircase (one extruded profile)
prof = [(0, 0)]
for i in range(E.N_STEPS):
    prof += [(i, E.RISE * (i + 1)), (i + 1, E.RISE * (i + 1))]
prof += [(24, E.RISE * E.N_STEPS), (24, 0)]
bm = bmesh.new()
vs = [bm.verts.new((x, -1.2, z)) for x, z in prof]
face = bm.faces.new(vs)
ext = bmesh.ops.extrude_face_region(bm, geom=[face])
bmesh.ops.translate(bm, vec=(0, 2.4, 0), verts=[e for e in ext["geom"] if isinstance(e, bmesh.types.BMVert)])
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
me = bpy.data.meshes.new("Stairs")
bm.to_mesh(me)
bm.free()
me.materials.append(stone)
stairs = link(bpy.data.objects.new("Stairs", me))
bv = stairs.modifiers.new("Bevel", "BEVEL")
bv.width = 0.035
bv.segments = 2
bv.limit_method = "ANGLE"

glow_m, glow_e = emit_mat("StepGlow", (1.0, 0.42, 0.08, 1), 3.2)
num_m, _ = emit_mat("Num", (1.0, 0.95, 0.8, 1), 1.6)
font_curve_cache = {}
for i in range(E.N_STEPS):
    top = E.RISE * (i + 1)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Diagonal((0.05, 2.3, 0.025, 1)))
    me = bpy.data.meshes.new(f"strip{i}")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(glow_m)
    s = link(bpy.data.objects.new(f"strip{i}", me))
    s.location = (i + 0.05, 0.0, top + 0.012)
    cu = bpy.data.curves.new(f"n{i}", "FONT")
    cu.body = str(i + 1)
    cu.size = 0.3
    cu.align_x = "CENTER"
    cu.materials.append(num_m)
    t = link(bpy.data.objects.new(f"n{i}", cu))
    t.location = (i + 0.5, -1.215, top - 0.3)
    t.rotation_euler = (math.pi / 2, 0, 0)

# warm lights along the stairs (every 3rd step) + follow key
def add_light(name, kind, energy, color, loc, radius=0.25, size=None):
    l = bpy.data.lights.new(name, kind)
    l.energy = energy
    l.color = color
    if kind == "POINT":
        l.shadow_soft_size = radius
    if size:
        l.size = size
    o = link(bpy.data.objects.new(name, l))
    o.location = loc
    return o


for i in range(1, E.N_STEPS, 3):
    add_light(f"stepL{i}", "POINT", 90, (1.0, 0.68, 0.34), (i + 0.2, -0.6, E.RISE * (i + 1) + 0.7), 0.3)
key = add_light("HeroKey", "POINT", 420, (1.0, 0.80, 0.55), (0, -2.5, 3), 0.4)
rim = add_light("Rim", "AREA", 700, (0.45, 0.4, 1.0), (10, 5.5, 12), size=8)
rim.rotation_euler = (math.radians(-60), 0, 0)
flash = add_light("Flash", "POINT", 0, (0.8, 0.7, 1.0), (14.6, -1.5, 12), 0.6)

# ---------------------------------------------------------------- characters
def build_figure(prefix, body_col, ink_col, scarf=None, headband=None, scale=1.0):
    body = toon_mat(prefix + "Body", body_col)
    ink, ink_e = outline_mat(prefix + "Ink", ink_col)
    mats = [body, ink]
    root = link(bpy.data.objects.new(prefix + "Root", None))
    hip = link(bpy.data.objects.new(prefix + "Hip", None))
    hip.parent = root
    hip.location = (0, 0, 0.92 * scale)
    parts = {}
    torso = blob(prefix + "Torso", 0.24, (0.85, 0.8, 1.55), mats, 0.028)
    torso.parent = hip
    torso.location = (0, 0, 0.36 * scale)
    chest = link(bpy.data.objects.new(prefix + "Chest", None))
    chest.parent = hip
    chest.location = (0, 0, 0.62 * scale)
    head = blob(prefix + "Head", 0.27, (1, 1, 1), mats, 0.03)
    head.parent = chest
    head.location = (0.03, 0, 0.42 * scale)
    parts.update(root=root, hip=hip, chest=chest, head=head, torso=torso, ink_e=ink_e)
    # face (dark slits toward +x)
    eye_m, _ = emit_mat(prefix + "Eye", (0.02, 0.02, 0.03, 1), 1.0)
    for sy in (-1, 1):
        me = bpy.data.meshes.new("eye")
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Diagonal((0.025, 0.04, 0.085, 1)))
        bm.to_mesh(me)
        bm.free()
        me.materials.append(eye_m)
        eye = link(bpy.data.objects.new("eye", me))
        eye.parent = head
        eye.location = (0.25, 0.1 * sy, 0.03)
        brow = link(bpy.data.objects.new("brow", me.copy()))
        brow.data.transform(Matrix.Diagonal((1, 2.4, 0.22, 1)))
        brow.parent = head
        brow.location = (0.24, 0.1 * sy, 0.14)
        brow.rotation_euler = (math.radians(14 * sy), 0, 0)
    for side, sy in (("L", -1), ("R", 1)):
        th = capsule(prefix + "Thigh" + side, 0.105, 0.45 * scale, mats, 0.024)
        th.parent = hip
        th.location = (0, 0.12 * sy, 0.0)
        sh = capsule(prefix + "Shin" + side, 0.09, 0.45 * scale, mats, 0.024)
        sh.parent = th
        sh.location = (0, 0, -0.45 * scale)
        ua = capsule(prefix + "Arm" + side, 0.08, 0.34 * scale, mats, 0.022)
        ua.parent = chest
        ua.location = (0, 0.3 * sy, 0.2 * scale)
        fa = capsule(prefix + "Fore" + side, 0.075, 0.32 * scale, mats, 0.022)
        fa.parent = ua
        fa.location = (0, 0, -0.34 * scale)
        parts[side] = dict(th=th, sh=sh, ua=ua, fa=fa)
    if scarf:
        sm = toon_mat(prefix + "Scarf", scarf)
        sm_ink = ink
        sc_ob = blob(prefix + "Scarf", 0.17, (1.1, 1.5, 0.45), [sm, sm_ink], 0.02)
        sc_ob.parent = chest
        sc_ob.location = (0, 0, 0.18 * scale)
        tail = blob(prefix + "ScarfTail", 0.07, (0.4, 0.7, 2.4), [sm, sm_ink], 0.016)
        tail.parent = chest
        tail.location = (-0.18, 0.05, 0.02)
        tail.rotation_euler = (0, math.radians(35), 0)
        parts["scarf_tail"] = tail
    if headband:
        hm = toon_mat(prefix + "Band", headband)
        hb = blob(prefix + "Band", 0.285, (1.0, 1.0, 0.17), [hm, ink], 0.014)
        hb.parent = head
        hb.location = (0, 0, 0.11)
        parts["band"] = hb
    return parts


hero = build_figure("H", (0.94, 0.94, 0.96, 1), (0.03, 0.04, 0.09, 1), headband=(0.22, 0.55, 1.0, 1))
rival = build_figure("R", (0.30, 0.30, 0.34, 1), (0.60, 0.20, 1.0, 1), scarf=(1.0, 0.35, 0.12, 1))
# ink strength for the rival purple outline
rival["ink_e"].inputs["Strength"].default_value = 3.0
hero["ink_e"].inputs["Strength"].default_value = 1.0


def rot(ob, **ang):
    """Forward-positive swing about Y (ob hangs down): rot_y = -angle."""
    return ob


def pose_figure(P, f, path, mode):
    """mode 'hero' or 'rival'. Writes keyframes for frame f."""
    x = path(f)
    sp = (path(f + 1) - path(f - 1)) / 2.0
    amp = max(0.0, min(1.7, abs(sp) / 0.074))
    fast = mode == "rival"
    ph = math.pi * x
    z = E.body_z(x)
    A = 0.62 * min(1.0, amp) + (0.25 if fast else 0)
    lean = 0.10 * amp + (0.22 if fast else 0)
    bob = 0.035 * amp * abs(math.sin(ph))
    kneeL = max(0.0, math.sin(ph + 0.9))
    kneeR = max(0.0, math.sin(ph + 0.9 + math.pi))
    aL, aR = A * math.sin(ph), A * math.sin(ph + math.pi)
    lift = 0.55 * min(1.0, amp)
    aL += lift * max(0.0, math.sin(ph + 0.4)) * 0.7
    aR += lift * max(0.0, math.sin(ph + 0.4 + math.pi)) * 0.7
    kL, kR = (0.25 + 1.05 * kneeL) * min(1, amp + 0.1), (0.25 + 1.05 * kneeR) * min(1, amp + 0.1)
    armL, armR = -0.9 * A * math.sin(ph) + 0.1, -0.9 * A * math.sin(ph + math.pi) + 0.1
    elbL = elbR = 0.25 + (1.1 if fast else 0.45) * min(1, amp)
    breathe = math.sin(f * 0.18) * 0.03
    head_yaw, head_pitch, sx, sy_, sz = 0.0, 0.0, 1.0, 1.0, 1.0
    zextra, back = 0.0, 0.0
    jmp = E.HERO_JUMP if mode == "hero" else E.RIVAL_JUMP
    if jmp[0] <= f <= jmp[1]:
        t = (f - jmp[0]) / (jmp[1] - jmp[0])
        zextra += 1.55 * 4 * t * (1 - t)
        tuck = math.sin(math.pi * t)
        aL = aR = 0.9 * tuck
        kL = kR = 1.3 * tuck
        armL = armR = 2.1 * tuck
        lean = 0.1
    if mode == "hero":
        g = E.bump(f, 116, 122, 134, 142)       # gasp at the crush
        armL += 1.3 * g
        armR += 1.3 * g
        lean -= 0.28 * g
        back = 0.22 * g
        head_pitch -= 0.25 * g
        c = E.bump(f, 144, 151, 154, 157)       # crouch before the dash
        lean += 0.55 * c
        aL += 0.5 * c
        aR += 0.9 * c
        kL += 0.9 * c
        kR += 1.3 * c
        zextra -= 0.28 * c
        u = E.bump(f, 194, 198, 216, 224)       # lightning: arms up, trembling
        armL = armL * (1 - u) + 3.0 * u + 0.08 * math.sin(f * 2.1) * u
        armR = armR * (1 - u) + 3.0 * u + 0.08 * math.sin(f * 2.4) * u
        head_pitch -= 0.5 * u
        lean -= 0.3 * u
        v = E.smooth((f - E.VICTORY) / 6)
        armL = armL * (1 - v) + 3.0 * v
        armR = armR * (1 - v) + 3.0 * v
        zextra += v * 0.16 * abs(math.sin((f - E.VICTORY) * 0.35))
        elbL = elbL * (1 - max(u, v))
        elbR = elbR * (1 - max(u, v))
    if mode == "rival" and f >= E.CRUSH_DOWN[0][0]:
        t = E.smooth((f - E.CRUSH_DOWN[0][0]) / 4.0)
        sz = 1 - 0.94 * t
        sx = 1 + 0.75 * t
        sy_ = 1 + 0.6 * t
        amp = 0
    root = P["root"]
    keyf(root, f, location=(x - back, 0, z + bob + zextra), rotation_euler=(0, -lean, 0), scale=(sx, sy_, sz))
    hip = P["hip"]
    hip.keyframe_insert("rotation_euler", frame=f)
    P["chest"].rotation_euler = (0, -0.05 * amp - 0.08 + breathe, 0)
    P["chest"].keyframe_insert("rotation_euler", frame=f)
    P["head"].rotation_euler = (0, -head_pitch, head_yaw)
    P["head"].keyframe_insert("rotation_euler", frame=f)
    for side, a, k, ar, el in (("L", aL, kL, armL, elbL), ("R", aR, kR, armR, elbR)):
        d = P[side]
        d["th"].rotation_euler = (0, -a, 0)
        d["th"].keyframe_insert("rotation_euler", frame=f)
        d["sh"].rotation_euler = (0, k, 0)
        d["sh"].keyframe_insert("rotation_euler", frame=f)
        d["ua"].rotation_euler = (0, -ar, 0)
        d["ua"].keyframe_insert("rotation_euler", frame=f)
        d["fa"].rotation_euler = (0, -el, 0)
        d["fa"].keyframe_insert("rotation_euler", frame=f)
    if "scarf_tail" in P:
        P["scarf_tail"].rotation_euler = (0, math.radians(35) + 0.5 * amp + 0.12 * math.sin(f * 0.6), 0)
        P["scarf_tail"].keyframe_insert("rotation_euler", frame=f)


# ---------------------------------------------------------------- props: boulder, crusher, clock, labels
rock_m = new_mat("Rock", (0.35, 0.33, 0.33, 1), 0.9)
rn = rock_m.node_tree
rno = rn.nodes.new("ShaderNodeTexNoise")
rno.inputs["Scale"].default_value = 3.0
rno.inputs["Detail"].default_value = 10.0
rr = rn.nodes.new("ShaderNodeValToRGB")
rr.color_ramp.elements[0].color = (0.16, 0.15, 0.15, 1)
rr.color_ramp.elements[1].color = (0.55, 0.52, 0.5, 1)
rtc = rn.nodes.new("ShaderNodeTexCoord")
rn.links.new(rtc.outputs["Object"], rno.inputs["Vector"])
rn.links.new(rno.outputs["Fac"], rr.inputs[0])
rn.links.new(rr.outputs[0], rn.nodes["Principled BSDF"].inputs["Base Color"])
rock_ink, _ = outline_mat("RockInk", (0.02, 0.02, 0.04, 1))
bm = bmesh.new()
bmesh.ops.create_icosphere(bm, subdivisions=3, radius=0.72)
for v in bm.verts:
    n = v.co.normalized()
    v.co += n * 0.07 * (random.random() - 0.5) * 2
me = bpy.data.meshes.new("Boulder")
bm.to_mesh(me)
bm.free()
smooth_mesh(me)
me.materials.append(rock_m)
me.materials.append(rock_ink)
boulder = link(bpy.data.objects.new("Boulder", me))
add_outline(boulder, 0.03)

# crusher
conc = new_mat("Concrete", (0.30, 0.28, 0.27, 1), 0.9)
cb = bmesh.new()
bmesh.ops.create_cube(cb, size=1.0, matrix=Matrix.Diagonal((0.9, 2.3, 1.5, 1)) @ Matrix.Translation((0, 0, 0.5)))
cme = bpy.data.meshes.new("Crusher")
cb.to_mesh(cme)
cb.free()
cme.materials.append(conc)
cme.materials.append(rock_ink)
crusher = link(bpy.data.objects.new("Crusher", cme))
cbev = crusher.modifiers.new("Bevel", "BEVEL")
cbev.width = 0.03
cbev.segments = 2
add_outline(crusher, 0.03)
haz = new_mat("Hazard", (1, 0.8, 0.1, 1), 0.6)
hn = haz.node_tree
chk = hn.nodes.new("ShaderNodeTexChecker")
chk.inputs["Scale"].default_value = 14
chk.inputs["Color1"].default_value = (0.95, 0.72, 0.05, 1)
chk.inputs["Color2"].default_value = (0.04, 0.04, 0.04, 1)
htc = hn.nodes.new("ShaderNodeTexCoord")
hn.links.new(htc.outputs["Object"], chk.inputs["Vector"])
hn.links.new(chk.outputs["Color"], hn.nodes["Principled BSDF"].inputs["Base Color"])
hb = bmesh.new()
bmesh.ops.create_cube(hb, size=1.0, matrix=Matrix.Diagonal((0.92, 2.32, 0.24, 1)) @ Matrix.Translation((0, 0, 0.12 / 0.24 * 0.5)))
hme = bpy.data.meshes.new("Hazard")
hb.to_mesh(hme)
hb.free()
hme.materials.append(haz)
hazard = link(bpy.data.objects.new("Hazard", hme))
hazard.parent = crusher
pole_m = new_mat("Pole", (0.15, 0.15, 0.17, 1), 0.5)
pb = bmesh.new()
bmesh.ops.create_cone(pb, cap_ends=True, segments=12, radius1=0.14, radius2=0.14, depth=14, matrix=Matrix.Translation((0, 0, 7.5)))
pme = bpy.data.meshes.new("Pole")
pb.to_mesh(pme)
pb.free()
pme.materials.append(pole_m)
pole = link(bpy.data.objects.new("Pole", pme))
pole.parent = crusher

# clock portal
clock_root = link(bpy.data.objects.new("ClockRoot", None))
clock_root.location = (5.0, 3.2, 8.6)
clock_root.rotation_euler = (math.pi / 2, 0, math.radians(-14))
clk_m, clk_e = emit_mat("ClockGlow", (0.62, 0.30, 1.0, 1), 9.0)
face_m, face_e = emit_mat("ClockFace", (0.12, 0.04, 0.3, 1), 1.2)


def torus_obj(name, R, r, mat, parent):
    bmx = bmesh.new()
    segs, rings = 64, 10
    for i in range(segs):
        for j in range(rings):
            pass
    bmx.free()
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=64, minor_segments=10)
    o = bpy.context.active_object
    for c in list(o.users_collection):
        c.objects.unlink(o)
    COL.objects.link(o)
    o.name = name
    o.data.materials.append(mat)
    o.parent = parent
    return o


ring1 = torus_obj("Ring1", 1.5, 0.06, clk_m, clock_root)
ring2 = torus_obj("Ring2", 1.28, 0.03, clk_m, clock_root)
disc_b = bmesh.new()
bmesh.ops.create_circle(disc_b, cap_ends=True, radius=1.26, segments=48)
dme = bpy.data.meshes.new("Disc")
disc_b.to_mesh(dme)
disc_b.free()
dme.materials.append(face_m)
disc = link(bpy.data.objects.new("Disc", dme))
disc.parent = clock_root
disc.location = (0, 0, -0.03)
for i in range(12):
    a = i * math.pi / 6
    tb = bmesh.new()
    bmesh.ops.create_cube(tb, size=1.0, matrix=Matrix.Diagonal((0.04, 0.16 if i % 3 == 0 else 0.09, 0.03, 1)))
    tme = bpy.data.meshes.new("tick")
    tb.to_mesh(tme)
    tb.free()
    tme.materials.append(clk_m)
    t = link(bpy.data.objects.new("tick", tme))
    t.parent = clock_root
    t.location = (math.sin(a) * 1.12, math.cos(a) * 1.12, 0.02)
    t.rotation_euler = (0, 0, -a)
hands = []
for L, wd in ((0.95, 0.07), (0.65, 0.09)):
    piv = link(bpy.data.objects.new("hand", None))
    piv.parent = clock_root
    hb2 = bmesh.new()
    bmesh.ops.create_cube(hb2, size=1.0, matrix=Matrix.Diagonal((wd, L, 0.04, 1)) @ Matrix.Translation((0, 0.5, 0)))
    hme2 = bpy.data.meshes.new("handm")
    hb2.to_mesh(hme2)
    hb2.free()
    hme2.materials.append(clk_m)
    h = link(bpy.data.objects.new("hando", hme2))
    h.parent = piv
    h.location = (0, 0, 0.04)
    hands.append(piv)
add_light("ClockL", "POINT", 600, (0.55, 0.3, 1.0), (5.0, -1.0, 8.4), 0.5)

# labels (billboard to camera)
cam_data = bpy.data.cameras.new("Cam")
cam_data.lens = 26
cam = link(bpy.data.objects.new("Cam", cam_data))
sc.camera = cam
look = link(bpy.data.objects.new("Look", None))
tr = cam.constraints.new("TRACK_TO")
tr.target = look
tr.track_axis = "TRACK_NEGATIVE_Z"
tr.up_axis = "UP_Y"


def make_label(text, color, wheel_color):
    r = link(bpy.data.objects.new("Label", None))
    cu = bpy.data.curves.new("lab", "FONT")
    cu.body = text
    cu.size = 0.27
    cu.align_x = "CENTER"
    cu.space_character = 1.5
    m, _ = emit_mat("LabM", color, 3.0)
    cu.materials.append(m)
    t = link(bpy.data.objects.new("LabT", cu))
    t.parent = r
    t.location = (0, 0.0, 0)
    wm, we = emit_mat("Wheel", wheel_color, 7.0)
    rg = torus_obj("WheelRing", 0.17, 0.022, wm, r)
    rg.location = (0, 0.55, 0)
    for k in range(8):
        sb = bmesh.new()
        bmesh.ops.create_cube(sb, size=1.0, matrix=Matrix.Diagonal((0.018, 0.17, 0.018, 1)) @ Matrix.Translation((0, 0.5, 0)))
        sm = bpy.data.meshes.new("sp")
        sb.to_mesh(sm)
        sb.free()
        sm.materials.append(wm)
        sp = link(bpy.data.objects.new("sp", sm))
        sp.parent = rg
        sp.rotation_euler = (0, 0, k * math.pi / 4)
    con = r.constraints.new("TRACK_TO")
    con.target = cam
    con.track_axis = "TRACK_Z"
    con.up_axis = "UP_Y"
    return r, we, rg


lab_h, wheel_h, wring_h = make_label("ADAPTATION", (1, 1, 1, 1), (1.0, 0.55, 0.12, 1))
lab_r, wheel_r, wring_r = make_label("RUSH", (1.0, 0.45, 0.25, 1), (1.0, 0.2, 0.1, 1))

# lightning bolts (3 shapes), hidden except around the strike
bolt_m, bolt_e = emit_mat("Bolt", (0.85, 0.8, 1.0, 1), 40.0)
bolts = []
for vi in range(3):
    cv = bpy.data.curves.new(f"bolt{vi}", "CURVE")
    cv.dimensions = "3D"
    cv.bevel_depth = 0.06
    cv.materials.append(bolt_m)
    sp = cv.splines.new("POLY")
    pts = 18
    sp.points.add(pts - 1)
    rnd = random.Random(40 + vi)
    for i in range(pts):
        t = i / (pts - 1)
        sp.points[i].co = (14.6 + rnd.uniform(-0.5, 0.5) * (1 - t * 0.7) * (0 if i in (0, pts - 1) else 1),
                           -0.2 + rnd.uniform(-0.15, 0.15), 14.0 - t * (14.0 - 8.7), 1)
    sp.points[pts - 1].co = (14.6, -0.2, 8.4, 1)
    b = link(bpy.data.objects.new(f"bolt{vi}", cv))
    b.hide_render = True
    bolts.append(b)

# particle bursts (hand-integrated, one cube per particle)
dust_m, _ = emit_mat("Dust", (0.55, 0.5, 0.45, 1), 0.6)
spark_m, _ = emit_mat("Spark", (0.8, 0.6, 1.0, 1), 20.0)
gold_m, _ = emit_mat("Gold", (1.0, 0.8, 0.25, 1), 8.0)
pme_cube = bmesh.new()
bmesh.ops.create_cube(pme_cube, size=1.0)
cube_me = bpy.data.meshes.new("pc")
pme_cube.to_mesh(cube_me)
pme_cube.free()


def burst(f0, origin, n, speed, life, mat, size=0.08, up=2.0, g=-14.0, spread=1.0):
    rnd = random.Random(int(f0 * 13 + n))
    for i in range(n):
        o = link(bpy.data.objects.new("p", cube_me))
        o.data.materials.clear() if False else None
        o.active_material = mat
        a = rnd.uniform(0, math.tau)
        sp = rnd.uniform(0.3, 1.0) * speed
        v = Vector((math.cos(a) * sp * spread, math.sin(a) * sp * 0.5, up * rnd.uniform(0.3, 1.0) + sp * 0.3))
        s0 = size * rnd.uniform(0.5, 1.5)
        p = Vector(origin)
        o.scale = (0, 0, 0)
        o.keyframe_insert("scale", frame=max(1, f0 - 1))
        for k in range(life + 1):
            t = k / E.FPS
            pos = p + v * t + Vector((0, 0, 0.5 * g * t * t))
            o.location = pos
            o.rotation_euler = (t * 7 * (i % 3 + 1), t * 5, 0)
            sc_ = s0 * (1 - (k / life) ** 2)
            o.scale = (sc_, sc_, sc_)
            for kk in ("location", "rotation_euler", "scale"):
                o.keyframe_insert(kk, frame=f0 + k)


top_c = E.stair_top(E.CRUSH_X)
burst(E.CRUSH_DOWN[0][1], (E.CRUSH_X, -1.0, top_c + 0.1), 34, 4.5, 26, dust_m, 0.13, up=2.5)
burst(E.CRUSH_DOWN[1][1], (E.CRUSH_X, -1.0, top_c + 0.1), 18, 3.5, 22, dust_m, 0.11, up=2.0)
burst(E.LIGHTNING, (14.6, -0.3, E.stair_top(14.6) + 1.0), 36, 5.5, 20, spark_m, 0.07, up=4.0, g=-9)
burst(E.VICTORY + 2, (18.4, -0.3, E.RISE * 16 + 2.0), 40, 3.5, 40, gold_m, 0.07, up=4.5, g=-7)


# ---- fog volume
fb = bmesh.new(); bmesh.ops.create_cube(fb, size=1.0, matrix=Matrix.Diagonal((46, 9, 14, 1)))
fme = bpy.data.meshes.new("Fog"); fb.to_mesh(fme); fb.free()
fm = bpy.data.materials.new("FogM"); fm.use_nodes = True
fnt = fm.node_tree; fnt.nodes.clear()
vs_ = fnt.nodes.new("ShaderNodeVolumeScatter"); vs_.inputs["Density"].default_value = 0.035
vs_.inputs["Color"].default_value = (0.55, 0.45, 0.8, 1)
fo = fnt.nodes.new("ShaderNodeOutputMaterial"); fnt.links.new(vs_.outputs[0], fo.inputs["Volume"])
fme.materials.append(fm)
fog = link(bpy.data.objects.new("Fog", fme)); fog.location = (12, 1.5, 6)
fog.display_type = "WIRE"
try:
    sc.eevee.volumetric_tile_size = "4"
    sc.eevee.volumetric_samples = 48
except Exception:
    pass

# ---- blood splat on the crush step + green ghost trail
blood_m, _ = emit_mat("Blood", (0.55, 0.02, 0.03, 1), 0.8)
bl = bmesh.new(); bmesh.ops.create_circle(bl, cap_ends=True, radius=0.55, segments=18)
for v in bl.verts:
    if v.co.length > 0.1: v.co *= 0.6 + 0.9 * random.random()
bme = bpy.data.meshes.new("Blood"); bl.to_mesh(bme); bl.free(); bme.materials.append(blood_m)
blood = link(bpy.data.objects.new("Blood", bme)); blood.location = (E.CRUSH_X, 0, E.stair_top(E.CRUSH_X) + 0.02)
ghost_m, _ = emit_mat("Ghost", (0.3, 1.0, 0.55, 1), 4.0)
ghosts = []
for gi in range(14):
    g = blob("ghost%d" % gi, 0.2, (1, 1, 1), [ghost_m, ghost_m], 0.0001)
    ghosts.append(g)

# ---------------------------------------------------------------- animate
for f in range(1, E.N_FRAMES + 1):
    pose_figure(hero, f, E.hero_x, "hero")
    pose_figure(rival, f, E.rival_x, "rival")
    hx, rx = E.hero_x(f), E.rival_x(f)
    hz, rz = E.body_z(hx), E.body_z(rx)
    # boulder
    bx = E.boulder_x(f)
    if E.BOULDER[0] <= f <= E.BOULDER[1] and bx > -3:
        bz = E.stair_top(bx) + 0.72 + 0.28 * abs(math.sin(math.pi * bx))
        keyf(boulder, f, location=(bx, 0, bz), rotation_euler=(0, bx / 0.72, 0), scale=(1, 1, 1))
    else:
        keyf(boulder, f, location=(bx if f < E.BOULDER[0] else -20, 0, 30), rotation_euler=(0, 0, 0), scale=(1, 1, 1))
    # crusher
    cz = E.crusher_bottom(f)
    keyf(crusher, f, location=(E.CRUSH_X, 0, cz))
    # clock: pop in, hands spin
    appear = E.smooth((f - 24) / 14)
    pulse = 1 + 0.05 * math.sin(f * 0.5) + (0.18 * E.bump(f, 114, 118, 120, 134))
    clock_root.scale = (appear * pulse,) * 3
    clock_root.keyframe_insert("scale", frame=f)
    hands[0].rotation_euler = (0, 0, -f * 0.07)
    hands[1].rotation_euler = (0, 0, -f * 0.07 / 12)
    for h in hands:
        h.keyframe_insert("rotation_euler", frame=f)
    ring2.rotation_euler = (0, 0, f * 0.02)
    ring2.keyframe_insert("rotation_euler", frame=f)
    # labels: above heads, wheel colour changes
    keyf(lab_h, f, location=(hx, 0, hz + 2.75 + 0.06 * math.sin(f * 0.2)))
    keyf(lab_r, f, location=(rx, 0, rz + (3.55 if f < E.CRUSH_DOWN[0][0] else 0.9)))
    if f >= E.CRUSH_DOWN[0][0] + 14:
        lab_r.hide_render = True
    lab_r.keyframe_insert("hide_render", frame=f)
    wring_h.rotation_euler = (0, 0, -f * 0.09)
    wring_h.keyframe_insert("rotation_euler", frame=f)
    wring_r.rotation_euler = (0, 0, f * 0.22)
    wring_r.keyframe_insert("rotation_euler", frame=f)
    # hero wheel colour: orange -> green (after crush) -> violet (lightning)
    c1 = E.smooth((f - 126) / 6)
    c2 = E.smooth((f - E.LIGHTNING) / 3)
    orange, green, violet = (1.0, 0.55, 0.12), (0.2, 1.0, 0.5), (0.7, 0.4, 1.0)
    col = [orange[i] * (1 - c1) + green[i] * c1 for i in range(3)]
    col = [col[i] * (1 - c2) + violet[i] * c2 for i in range(3)]
    wheel_h.inputs["Color"].default_value = (*col, 1)
    wheel_h.inputs["Color"].keyframe_insert("default_value", frame=f)
    # hero outline glows violet after lightning
    ink = hero["ink_e"]
    g = E.smooth((f - E.LIGHTNING) / 6)
    ink.inputs["Color"].default_value = (0.03 + 0.6 * g, 0.04 + 0.3 * g, 0.09 + 1.0 * g, 1)
    ink.inputs["Strength"].default_value = 1.0 + 6.0 * g * (0.8 + 0.2 * math.sin(f * 0.7))
    ink.inputs["Color"].keyframe_insert("default_value", frame=f)
    ink.inputs["Strength"].keyframe_insert("default_value", frame=f)

    # blood pops at slam, stays
    bs = E.smooth((f - E.CRUSH_DOWN[0][1]) / 4)
    blood.scale = (bs, bs, bs); blood.keyframe_insert("scale", frame=f)
    # ghost: spiral of green orbs rising from the rival after the crush
    for gi, g in enumerate(ghosts):
        t = (f - E.CRUSH_DOWN[0][1] - gi * 2) / 60.0
        if t < 0 or t > 1:
            g.scale = (0, 0, 0)
        else:
            a = t * 9 + gi
            g.location = (E.CRUSH_X + 0.35 * math.sin(a), 0.2 * math.cos(a), E.stair_top(E.CRUSH_X) + 0.2 + 3.2 * t)
            r_ = 0.7 * (1 - t) * (0.5 + 0.5 * math.sin(gi + 1))
            g.scale = (r_, r_, r_)
        g.keyframe_insert("location", frame=f); g.keyframe_insert("scale", frame=f)
    # follow key light + flash
    keyf(key, f, location=(hx + 0.8, -3.0, hz + 2.6))
    fl = 0.0
    if E.LIGHTNING <= f < E.LIGHTNING + 9:
        fl = 9000 * (1 - (f - E.LIGHTNING) / 9) ** 2
    if E.CRUSH_DOWN[0][0] <= f < E.CRUSH_DOWN[0][0] + 3:
        fl = 9000
    flash.data.energy = fl
    flash.data.keyframe_insert("energy", frame=f)
    # lightning bolt visibility (rotate shapes each frame)
    for i, b in enumerate(bolts):
        vis = E.LIGHTNING <= f < E.LIGHTNING + 8 and ((f - E.LIGHTNING) // 2) % 3 == i
        b.hide_render = not vis
        b.keyframe_insert("hide_render", frame=f)

# camera follow with smoothing + shake
cx = cy = None
sm_x, sm_z = E.hero_x(1) + 1.5, E.body_z(E.hero_x(1))
for f in range(1, E.N_FRAMES + 1):
    hx, rx = E.hero_x(f), E.rival_x(f)
    wgt = 0.5 * (1 - E.smooth((f - 104) / 26))
    fx = hx * (1 - wgt) + rx * wgt + 2.2
    fz = E.body_z(hx) * (1 - wgt) + E.body_z(rx) * wgt + 1.3
    k = 0.12
    sm_x += (fx - sm_x) * k
    sm_z += (fz - sm_z) * k
    sx = sy_ = sz = 0.0
    for (sf, amp_, dec) in E.SHAKES:
        if sf <= f < sf + dec:
            t = (f - sf) / dec
            a = amp_ * (1 - t) ** 2
            sx += a * math.sin(f * 7.1)
            sz += a * math.cos(f * 9.3)
            sy_ += a * 0.5 * math.sin(f * 5.3)
    look.location = (sm_x, 0, sm_z)
    look.keyframe_insert("location", frame=f)
    cam.location = (sm_x - 3.6 + sx, -8.6 + sy_, sm_z + 2.6 + sz)
    cam.keyframe_insert("location", frame=f)

for ob in bpy.data.objects:
    if ob.animation_data and ob.animation_data.action:
        for fc in ob.animation_data.action.fcurves if hasattr(ob.animation_data.action, "fcurves") else []:
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"

if SAVE:
    bpy.ops.wm.save_as_mainfile(filepath=SAVE)

os.makedirs(OUT, exist_ok=True)
sc.render.filepath = os.path.join(OUT, "f_")
if F0 == F1:
    sc.frame_set(F0)
    sc.render.filepath = os.path.join(OUT, f"f_{F0:04d}.png")
    bpy.ops.render.render(write_still=True)
else:
    sc.frame_start, sc.frame_end = F0, F1
    bpy.ops.render.render(animation=True)
print("DONE", F0, F1)
