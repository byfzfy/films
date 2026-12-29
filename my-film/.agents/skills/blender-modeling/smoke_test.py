"""Headless proof that every bpy recipe quoted in the studio skills runs on this Blender (5.2.x).
Run:  blender -b --factory-startup -P .claude/skills/blender-modeling/smoke_test.py -- D:/studio/blender/smoke.png
Builds: voxel terrain (noise), blocky original character with shoulder/hip pivots, armature + leg IK,
face shape keys, 12-frame walk keys with Cycles modifier, three-point lights, sky + volumetric fog,
camera 50 mm f/2.8 DOF, dust particles, cel shader (Shader to RGB + constant ramp), inverted-hull outline.
Prints a JSON line SMOKE {...} with per-step OK/FAIL and the rendered image mean brightness."""
import bpy, bmesh, sys, json, math
from mathutils import Matrix, Vector, noise

out = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else "D:/studio/blender/smoke.png"
res = {}
def step(name):
    def wrap(fn):
        try:
            fn(); res[name] = "OK"
        except Exception as e:
            res[name] = f"FAIL {type(e).__name__}: {e}"
        return fn
    return wrap

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE"
sc.render.fps = 30
sc.view_settings.view_transform = "Standard"   # flat toon colours (AgX desaturates)

# ---------- materials ----------
def toon_mat(name, rgb):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    bsdf = nt.nodes.new("ShaderNodeBsdfDiffuse"); bsdf.inputs["Color"].default_value = (*rgb, 1)
    s2r = nt.nodes.new("ShaderNodeShaderToRGB")
    ramp = nt.nodes.new("ShaderNodeValToRGB"); cr = ramp.color_ramp
    cr.interpolation = "CONSTANT"
    cr.elements[0].position, cr.elements[0].color = 0.0, (*[c * 0.45 for c in rgb], 1)   # shadow band
    cr.elements[1].position, cr.elements[1].color = 0.35, (*rgb, 1)                       # lit band
    emit = nt.nodes.new("ShaderNodeEmission"); outn = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(bsdf.outputs[0], s2r.inputs[0]); nt.links.new(s2r.outputs["Color"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], emit.inputs["Color"]); nt.links.new(emit.outputs[0], outn.inputs["Surface"])
    return m

def outline_mat():
    m = bpy.data.materials.new("Outline"); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission"); e.inputs["Color"].default_value = (0.05, 0.04, 0.09, 1)
    o = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(e.outputs[0], o.inputs["Surface"])
    m.use_backface_culling = True
    return m

def add_outline(obj, width=0.03):
    obj.data.materials.append(OUT)
    mod = obj.modifiers.new("Outline", "SOLIDIFY")
    mod.thickness = -width; mod.use_flip_normals = True; mod.offset = 1.0
    mod.material_offset = len(obj.data.materials) - 1

OUT = outline_mat()
DOT = bpy.data.materials.new("Dot"); DOT.use_nodes = True
DOT.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (1.0, 0.7, 0.3, 1)
DOT.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 8.0

# ---------- voxel terrain ----------
@step("voxel_terrain")
def _():
    bm = bmesh.new(); size = 24
    for x in range(size):
        for y in range(size):
            h = int(2 + 3 * (noise.noise(Vector((x * 0.12, y * 0.12, 0.0))) + 0.5))
            for z in range(max(0, h - 2), h):          # only the top 2 layers: hidden blocks waste memory
                bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Translation((x - size / 2, y - size / 2, z - 3)))
    me = bpy.data.meshes.new("Terrain"); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new("Terrain", me); sc.collection.objects.link(ob)
    me.materials.append(toon_mat("Grass", (0.35, 0.62, 0.25)))
    res["terrain_faces"] = len(me.polygons)

# ---------- blocky character with pivots ----------
def block(name, dims, pivot, top_pivot=True, col=(0.9, 0.6, 0.3)):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0); bm.to_mesh(me); bm.free()
    me.transform(Matrix.Diagonal((*dims, 1)))
    if top_pivot:                                   # origin at the top face = shoulder / hip joint
        me.transform(Matrix.Translation((0, 0, -dims[2] / 2)))
    ob = bpy.data.objects.new(name, me); ob.location = pivot
    sc.collection.objects.link(ob); me.materials.append(toon_mat(name + "_m", col))
    return ob

parts = {}
@step("block_character")
def _():
    parts["torso"] = block("Torso", (0.5, 0.25, 0.75), (0, 0, 1.5), col=(0.25, 0.45, 0.85))
    parts["head"] = block("Head", (0.5, 0.5, 0.5), (0, 0, 1.75), top_pivot=False, col=(0.95, 0.75, 0.6))
    parts["head"].location.z = 1.75   # head sits on the shoulders (1.5..2.0)
    for side, x in (("L", 0.375), ("R", -0.375)):
        parts["arm." + side] = block("Arm." + side, (0.25, 0.25, 0.75), (x, 0, 1.5), col=(0.25, 0.45, 0.85))
        parts["leg." + side] = block("Leg." + side, (0.25, 0.25, 0.75), (x / 3, 0, 0.75), col=(0.2, 0.2, 0.3))
    for ob in parts.values():
        add_outline(ob)

# ---------- face shape keys ----------
@step("shape_keys")
def _():
    h = parts["head"]
    h.shape_key_add(name="Basis")
    sk = h.shape_key_add(name="Squash", from_mix=False)
    for v in sk.data:                               # squash 15% / stretch: keep volume, cap at 20%
        v.co.z *= 0.85; v.co.x *= 1.08; v.co.y *= 1.08
    sk.value = 0.0
    sk.keyframe_insert("value", frame=1); sk.value = 1.0; sk.keyframe_insert("value", frame=4)

# ---------- armature + leg IK ----------
rig = {}
@step("armature_ik")
def _():
    arm = bpy.data.armatures.new("Rig"); ob = bpy.data.objects.new("Rig", arm)
    sc.collection.objects.link(ob); bpy.context.view_layer.objects.active = ob
    bpy.ops.object.mode_set(mode="EDIT")
    eb = arm.edit_bones
    root = eb.new("root"); root.head, root.tail = (0, 0, 0), (0, 0.5, 0)
    hips = eb.new("hips"); hips.head, hips.tail = (0, 0, 0.75), (0, 0, 1.5); hips.parent = root
    for s, x in (("L", 0.125), ("R", -0.125)):
        th = eb.new("thigh." + s); th.head, th.tail = (x, 0, 0.75), (x, -0.02, 0.38); th.parent = hips
        sh = eb.new("shin." + s); sh.head, sh.tail = (x, -0.02, 0.38), (x, 0, 0.0); sh.parent = th; sh.use_connect = True
        ik = eb.new("foot_ik." + s); ik.head, ik.tail = (x, 0, 0.0), (x, 0.25, 0.0); ik.parent = root
        pole = eb.new("knee_pole." + s); pole.head, pole.tail = (x, -1.0, 0.4), (x, -1.0, 0.6); pole.parent = root
    bpy.ops.object.mode_set(mode="POSE")
    for s in ("L", "R"):
        c = ob.pose.bones["shin." + s].constraints.new("IK")
        c.target, c.subtarget = ob, "foot_ik." + s
        c.pole_target, c.pole_subtarget = ob, "knee_pole." + s
        c.pole_angle = math.radians(-90); c.chain_count = 2
    bpy.ops.object.mode_set(mode="OBJECT")
    for s in ("L", "R"):                            # rigid block skinning: whole part -> one bone
        leg = parts["leg." + s]; vg = leg.vertex_groups.new(name="thigh." + s)
        vg.add([v.index for v in leg.data.vertices], 1.0, "REPLACE")
        m = leg.modifiers.new("Armature", "ARMATURE"); m.object = ob
        leg.modifiers.move(len(leg.modifiers) - 1, 0)   # armature before the outline solidify
    rig["ob"] = ob

# ---------- 12-frame walk with Cycles modifier ----------
@step("walk_cycle_keys")
def _():
    ob = rig["ob"]; sc.frame_start, sc.frame_end = 1, 48
    for s, ph in (("L", 0), ("R", 6)):              # contact 1, passing 4, contact 7, passing 10; loop at 13
        pb = ob.pose.bones["foot_ik." + s]
        for f, y, z in ((1, 0.25, 0.0), (4, 0.0, 0.08), (7, -0.25, 0.0), (10, 0.0, 0.0), (13, 0.25, 0.0)):
            pb.location = (0, y if ph == 0 else -y, z if ph == 0 else (0.08 if f == 10 else 0.0))
            pb.keyframe_insert("location", frame=f)
    from bpy_extras import anim_utils
    ad = ob.animation_data
    cb = anim_utils.action_get_channelbag_for_slot(ad.action, ad.action_slot)
    for fc in cb.fcurves:
        fc.modifiers.new("CYCLES")
    res["walk_fcurves"] = len(cb.fcurves)

# ---------- lights: three-point + practical ----------
def light(name, kind, energy, loc, rgb=(1, 1, 1), size=1.0):
    ld = bpy.data.lights.new(name, kind); ld.energy = energy; ld.color = rgb
    if kind == "AREA": ld.size = size
    ob = bpy.data.objects.new(name, ld); ob.location = loc; sc.collection.objects.link(ob)
    t = ob.constraints.new("TRACK_TO"); t.target = parts["torso"]
    t.track_axis, t.up_axis = "TRACK_NEGATIVE_Z", "UP_Y"
    return ob

@step("three_point_lights")
def _():
    light("Key", "AREA", 400, (3, -3, 4), (1.0, 0.92, 0.8), 2.0)     # warm key 45 deg
    light("Fill", "AREA", 80, (-4, -2, 2), (0.7, 0.8, 1.0), 4.0)     # cool fill, ~1/4 key (ratio 4:1)
    light("Rim", "SPOT", 600, (-1, 4, 3.5), (0.6, 0.8, 1.0))         # back/rim separates silhouette
    light("Lantern", "POINT", 60, (1.2, -0.6, 1.0), (1.0, 0.55, 0.2)) # practical: motivated warm glow

# ---------- world: sky + volumetric fog ----------
@step("sky_and_fog")
def _():
    w = bpy.data.worlds.new("World"); sc.world = w; w.use_nodes = True; nt = w.node_tree
    bg = nt.nodes["Background"]; sky = nt.nodes.new("ShaderNodeTexSky")
    nt.links.new(sky.outputs["Color"], bg.inputs["Color"]); bg.inputs["Strength"].default_value = 0.6
    vol = nt.nodes.new("ShaderNodeVolumePrincipled"); vol.inputs["Density"].default_value = 0.02
    nt.links.new(vol.outputs[0], nt.nodes["World Output"].inputs["Volume"])
    sc.eevee.volumetric_end = 60.0; sc.eevee.volumetric_tile_size = "8"

# ---------- camera with DOF ----------
@step("camera_dof")
def _():
    cd = bpy.data.cameras.new("Cam"); cd.lens = 50                   # 24 wide / 50 medium / 85 close
    cd.dof.use_dof = True; cd.dof.focus_object = parts["head"]; cd.dof.aperture_fstop = 2.8
    cam = bpy.data.objects.new("Cam", cd); cam.location = (4.5, -6.5, 2.6); sc.collection.objects.link(cam)
    t = cam.constraints.new("TRACK_TO"); t.target = parts["torso"]; t.track_axis, t.up_axis = "TRACK_NEGATIVE_Z", "UP_Y"
    sc.camera = cam

# ---------- dust / spark particles ----------
@step("particles")
def _():
    bpy.ops.mesh.primitive_plane_add(size=6, location=(0, 0, 0.2)); em = bpy.context.object; em.name = "DustEmitter"
    em.modifiers.new("Dust", "PARTICLE_SYSTEM"); p = em.particle_systems[0].settings
    p.count = 300; p.frame_start, p.frame_end = 1, 48; p.lifetime = 40
    p.normal_factor = 0.4; p.factor_random = 0.3; p.effector_weights.gravity = 0.05
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=1.0, location=(0, 0, -50)); dot = bpy.context.object
    dot.name = "DustDot"; dot.data.materials.append(DOT); dot.hide_render = True   # template, hidden at origin
    p.render_type = "OBJECT"; p.instance_object = dot; p.particle_size = 0.04
    em.show_instancer_for_render = False

# ---------- render ----------
@step("render")
def _():
    sc.eevee.taa_render_samples = 16
    sc.render.resolution_x, sc.render.resolution_y = 640, 360
    sc.frame_set(4); sc.render.filepath = out
    bpy.ops.render.render(write_still=True)
    img = bpy.data.images.load(out); px = list(img.pixels)
    lum = [0.2126 * px[i] + 0.7152 * px[i + 1] + 0.0722 * px[i + 2] for i in range(0, len(px), 4 * 37)]
    res["mean_luma"] = round(sum(lum) / len(lum), 3)

res["blender"] = bpy.app.version_string
print("SMOKE " + json.dumps(res))
