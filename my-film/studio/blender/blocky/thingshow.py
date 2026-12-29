"""One picture of all things:   blender -b --factory-startup -P thingshow.py -- [body=toon] <picture.jpg>"""
import sys, os, math
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, "..")]
import bpy, toonrig, lib as L, places as P; P.BODYIS[0] = "toon" if "body=toon" in sys.argv else "classic"
from mathutils import Matrix, Vector
OUT = sys.argv[-1]; sc = toonrig.setup(os.path.dirname(OUT), 1, (1920, 1080), "#8fc8f0", pct=80, samples=32); [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]; sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"; E = sc.eevee; E.use_raytracing = True; E.use_fast_gi = True
g = P.Big(); g.box((60, 60, .2), (0, 0, -.1), "#5a6488", "stone"); g.make("floor")
S = ["ball", "book", "ballotbox", "ballot", "crate", "gift", "phone", "torch", "lantern", "key", "cup", "trophy", "crystal", "umbrella", "sign", "chair", "stool", "scooter"]; low = dict(ballotbox=0, umbrella=.1, sign=.7, chair=0, stool=0, scooter=0, crate=.26, gift=.16, ball=.17, book=.17, trophy=.22, lantern=.19)
for i, k in enumerate(S): o = P.thing(k, k); x = -4.3 + (i % 9) * 1.07; y = 0 if i < 9 else 1.9; z = low.get(k, .45); o.matrix_world = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(-65), 4, "Z") if k != "ballotbox" else Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(20), 4, "Z")
for i, (k, x, y, c) in enumerate((("car", -6.2, 5.2, None), ("taxi", -2.2, 5.4, None), ("police", 1.8, 5.4, None), ("boat", 5.8, 5.0, None), ("truck", -5, 9, None), ("bus", 2.8, 9.4, None))): o = P.thing(k, k); o.matrix_world = Matrix.Translation((x, y, .1 if k == "boat" else 0)) @ Matrix.Rotation(math.radians(-28), 4, "Z"); P.wheels(k, 1.)
def lt(k, loc, e, c, **q): d = bpy.data.lights.new("l", k); d.energy = e; d.color = P.lin(c); [setattr(d, a, v) for a, v in q.items()]; o = bpy.data.objects.new("l", d); sc.collection.objects.link(o); o.location = loc; o.rotation_mode = "QUATERNION"; o.rotation_quaternion = (Vector((0, 3, 0)) - o.location).to_track_quat("-Z", "Y")
lt("SUN", (-5, -6, 9), 3.5, "#fff0d8", angle=.05); lt("AREA", (5, -4, 6), 300, "#a8c0ff", size=4.)
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam; cam.location = (0, -7.6, 4.6); cam.data.lens = 30; cam.rotation_mode = "QUATERNION"; cam.rotation_quaternion = (Vector((0, 3.0, .5)) - cam.location).to_track_quat("-Z", "Y")
P._shared("night").nodes["v"].outputs[0].default_value = 0.; sc.render.image_settings.file_format = "JPEG"; sc.render.filepath = OUT; bpy.ops.render.render(write_still=True)
