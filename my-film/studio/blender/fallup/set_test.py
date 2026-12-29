"""Look at the sets.  blender -b --factory-startup -P set_test.py -- <out> [name,name]"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, H + "/.."]
ARG = sys.argv[sys.argv.index("--") + 1:]; import bpy; from storykit import *; sc = setup(ARG[0], 10, (1920, 1080), "#0f1636", pct=50, samples=16)
A_ = ARG
from house import *
ARG = A_
os.makedirs(ARG[0], exist_ok=True); bpy.context.view_layer.update()
SHOW = dict(cut=(("in", "fl1", "top", "ok"), (0, -14.5, 3.6), (0, 0, 3.4), 40), wash=(("in", "fl1", "top", "ok"), (1.9, -5.6, 1.5), (1.9, 0, 1.25), 40), bed=(("in", "fl1", "top", "hole"), (1.3, -6.2, 4.2), (1.3, 0, 4.05), 40), bath=(("in", "fl0", "top", "ok"), (-2.3, -5.0, 4.1), (-2.3, 0, 3.95), 40), kit=(("in", "fl0", "top", "ok"), (-1.75, -5.4, 1.5), (-1.75, 0, 1.25), 40), out=(("in", "fl1", "top", "ok", "front", "yard"), (2.4, -17, 3.4), (2.4, 0, 3.1), 40), roof=(("in", "fl1", "top", "hole", "front", "yard"), (.8, -13, 9.2), (.8, 0, 8.4), 40))
ALL = [o for n in SETS for o in SETS[n]] + [o for v in PROP.values() for o in v]; light("SUN", (-4, -7, 9), 1.1, col="#a8b8ff"); K = light("AREA", (0, -5, 5), 130, 4, col="#ffdcae"); set_clocks(8.98)
P1 = light("POINT", (1.6, -.2, 2.3), 45, col="#ffcf8a"); P2 = light("POINT", (.6, -.2, 4.9), 45, col="#ffcf8a"); P3 = light("POINT", (-1.9, -.2, 2.3), 45, col="#ffcf8a"); P4 = light("POINT", (-2.3, -.2, 4.9), 40, col="#e8f4ff")
cam = bpy.data.cameras.new("c"); co = bpy.data.objects.new("c", cam); sc.collection.objects.link(co); sc.camera = co; cam.sensor_height = 36; cam.sensor_fit = "VERTICAL"; co.rotation_mode = "QUATERNION"; cam.clip_end = 300
for n, (st, p, t, ln) in SHOW.items():
    if len(ARG) > 1 and n not in ARG[1].split(","): continue
    on = {o for q in st for o in SETS[q]}; [setattr(o, "hide_render", o not in on) for o in ALL]; out = "front" in st
    p, t = Vector(p), Vector(t); co.location = p; co.rotation_quaternion = (t - p).to_track_quat("-Z", "Y"); cam.lens = ln; K.location = (t.x - 1, p.y * .6, t.z + 2); K.data.energy = 40 if out else 120; wmat(LGLASS, "#ffe090", 1.4); sc.render.image_settings.file_format = "JPEG"; sc.render.filepath = f"{ARG[0]}/{n}.jpg"; bpy.ops.render.render(write_still=True)
