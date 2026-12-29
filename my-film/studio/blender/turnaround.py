"""Character sheet: every look in eight views, an expression row and a hand row.
  blender -b --factory-startup -P studio/blender/turnaround.py -- <out.png> views|faces|hands [look,look]"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from storykit import *
import toon25
from toon25 import Toon, LOOKS
args = sys.argv[sys.argv.index("--") + 1:]; out, mode = args[0], args[1]; who = args[2].split(",") if len(args) > 2 else ["hero", "sister", "magnus"]
rows = len(who); cols = 8 if mode != "faces" else 8; H = 2.3 if mode != "faces" else 2.4; W = 1.35 if mode != "faces" else 1.0
sc = setup(os.path.dirname(out) or ".", 10, (int(200 * cols), int(200 * cols * rows * H / (cols * W))), "#8f8ab8", samples=16)
cam = bpy.data.cameras.new("c"); co = bpy.data.objects.new("c", cam); sc.collection.objects.link(co); sc.camera = co; cam.type = "ORTHO"; cam.ortho_scale = cols * W if cols * W > rows * H else rows * H; co.location = ((cols - 1) * W / 2, -20, -(rows - 1) * H / 2 + (1.02 if mode != "faces" else 1.3)); co.rotation_euler = (PI / 2, 0, 0)
FACES = [dict(), dict(brow=.95, wide=1.3, open=.9), dict(brow=-1.2, wide=.85), dict(brow=1.1, wide=.8, tear=1), dict(smile=1, brow=.3), dict(smile=1, open=1, brow=.4, wide=.6), dict(wide=.1), dict(brow=-.8, open=.8, wide=1.1)]
for r, w in enumerate(who):
    for c in range(cols):
        t = Toon(f"{w}{c}", LOOKS[w]); p = dict(IDLE); p = {k: v for k, v in p.items()}; p["hip"] = (0, 0, .93); p["hands"] = [(.05, .30, .84), (.05, -.30, .84)]
        if mode == "views": a = -90 + c * 45
        elif mode == "faces": a = -90 + [18, -20, 25, -15, 30, -30, 10, 60][c]; p.update(FACES[c])
        else: a = -70; k = ["relax", "open", "fist", "point", "grip", "claw", "open", "fist"][c]; p["hp"] = (k, k); p["hands"] = [(.35, .35, 1.3), (.45, -.25, 1.2)]
        root = Matrix.Translation((c * W, 0, -r * H)) @ Matrix.Rotation(math.radians(a), 4, "Z"); t.light((1, 1, 1), 1); t.prep([(root, p)] * 3); t.blink = []; t.set(0, Vector((c * W, -20, 1.2)), Vector((c * W, 0, 1.2)))
sc.render.image_settings.file_format = "PNG"; sc.render.filepath = os.path.abspath(out); bpy.ops.render.render(write_still=True); print("DONE")
