"""Neutral test head for the anime kit: a generic, original mannequin (no real character).
Renders one 540x960 frame per lighting preset, plus front/side/3-4 under studio light.
  blender -b --factory-startup -P studio/blender/test_neutral_head.py -- D:/studio/blender/gojo-sukuna/tests/neutral
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh
from mathutils import Vector
import anime_kit as K
import anime_hair as H

out = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else "D:/studio/blender/gojo-sukuna/tests/neutral"
os.makedirs(out, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE"
sc.render.resolution_x, sc.render.resolution_y = 540, 960
sc.view_settings.view_transform = "Standard"
sc.eevee.taa_render_samples = 16
w = bpy.data.worlds.new("W"); w.use_nodes = True; sc.world = w

HC = Vector((0, 0, 1.62))  # head centre
# ---- head: sphere deformed into an anime head (big cranium, tapered jaw, small chin)
bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=40, radius=0.12, location=HC)
head = bpy.context.object; head.name = "Head"
for v in head.data.vertices:
    x, y, z = v.co
    zn = z / 0.12
    if zn < 0.1:  # lower face: taper to a narrow chin and pull it forward
        k = (0.1 - zn) / 1.1
        x *= 1 - 0.5 * k ** 1.3
        y = y * (1 - 0.35 * k) - 0.012 * k
        z -= 0.03 * k
    if y < 0:  # flatten the face plane slightly
        y *= 0.92
    v.co = (x * 0.88, y * 0.95, z * 1.08)
bpy.ops.object.shade_smooth()
skin = K.mat_cel("Skin", lit=(1.0, 0.80, 0.68), shadow=(0.78, 0.48, 0.48), rim=(1, 0.9, 0.85), rim_strength=0.25)
head.data.materials.append(skin)
K.face_normals(head, HC + Vector((0, 0, -0.005)), (0.105, 0.115, 0.13))
K.outline(head, 0.0025)

# ---- neck + torso stub
bpy.ops.mesh.primitive_cylinder_add(radius=0.045, depth=0.14, location=HC + Vector((0, 0.01, -0.17)))
neck = bpy.context.object; bpy.ops.object.shade_smooth(); neck.data.materials.append(skin); K.outline(neck, 0.0025)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.2, location=HC + Vector((0, 0.02, -0.42)))
torso = bpy.context.object; torso.scale = (1.0, 0.55, 0.7); bpy.ops.object.shade_smooth()
cloth = K.mat_cel("Shirt", lit=(0.18, 0.2, 0.26), shadow=(0.06, 0.06, 0.12), rim=(0.6, 0.7, 1.0))
torso.data.materials.append(cloth); K.outline(torso, 0.004)

# ---- eyes: anime proportions (large, low on the head)
eyes = []
for s in (-1, 1):
    # unit-radius mesh scaled down, so the iris maths (radius in object units) works at any size
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1.0, location=HC + Vector((s * 0.043, -0.088, -0.018)))
    e = bpy.context.object; e.scale = (0.022 * 0.85, 0.022 * 0.5, 0.022 * 1.15); e.name = f"Eye.{'L' if s > 0 else 'R'}"
    bpy.ops.object.shade_smooth()
    e.data.materials.append(K.mat_iris("Iris", inner=(0.55, 0.75, 0.35), outer=(0.12, 0.3, 0.08)))
    eyes.append(e)
# brows + mouth as thin dark strokes (curves)
def stroke(name, pts, width=0.0022):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = width
    sp = cu.splines.new("POLY"); sp.points.add(len(pts) - 1)
    for p, c in zip(sp.points, pts): p.co = (*c, 1)
    o = bpy.data.objects.new(name, cu); sc.collection.objects.link(o)
    o.data.materials.append(bpy.data.materials["AK_Outline"]); return o
for s in (-1, 1):
    stroke("Brow", [HC + Vector((s * 0.02, -0.1, 0.022)), HC + Vector((s * 0.045, -0.103, 0.028)), HC + Vector((s * 0.07, -0.09, 0.02))])
stroke("Mouth", [HC + Vector((-0.016, -0.107, -0.078)), HC + Vector((0, -0.109, -0.08)), HC + Vector((0.018, -0.106, -0.076))], 0.0016)

# ---- hair: generic brown fringe from the procedural generator
hair = H.build("Hair", H.fringe_down(seed=3), HC + Vector((0, 0.006, 0.012)), 0.128)
sc.collection.objects.link(hair)
hair.data.materials.append(K.mat_cel("Hair", lit=(0.38, 0.22, 0.12), shadow=(0.14, 0.07, 0.06), rim=(1, 0.8, 0.6), rim_strength=0.4, mid=(0.26, 0.14, 0.09)))
K.outline(hair, 0.0022)

# ---- camera
cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.lens = 85
def aim(azim_deg, dist=1.45, h=0.0):
    a = math.radians(azim_deg)
    cam.location = HC + Vector((math.sin(a) * dist, -math.cos(a) * dist, h - 0.05))
    d = (HC + Vector((0, 0, -0.12))) - cam.location
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()

shots = [("front", 0, "studio"), ("side", 90, "studio"), ("threequarter", 35, "studio")] + [(f"light_{n}", 25, n) for n in K.LIGHTS]
for name, az, light in shots:
    aim(az)
    K.light_preset(light, HC)
    sc.render.filepath = f"{out}/{name}.png"
    bpy.ops.render.render(write_still=True)
print("NEUTRAL_HEAD_OK", out)
