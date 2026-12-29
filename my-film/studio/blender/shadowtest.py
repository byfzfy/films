import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from storykit import *
from shadow25 import *
out = sys.argv[sys.argv.index("--") + 1]
sc = setup(os.path.dirname(out), 10, (1800, 1000), "#4a4470", samples=16); cam = bpy.data.cameras.new("c"); co = bpy.data.objects.new("c", cam); sc.collection.objects.link(co); sc.camera = co; cam.lens = 40; co.location = (4.6, -13.5, 1.9); tg = Vector((4.6, 0, 1.9)); co.rotation_euler = ((tg - co.location).to_track_quat("-Z", "Y")).to_euler(); C = Vector(co.location)
import lib as L; L.add_glare(threshold=.9, size=.5, strength=.5)
BP = [P(hands=[(.25, .62, .75), (.25, -.62, .75)], lean=.35, nod=.3), P(hands=[(.5, .55, .9), (.05, -.5, 1.9)], lean=.05, open=.9), P(hands=[(.2, .5, .9), (.95, -.1, .5)], lean=.9, open=1), P(hands=[(.3, .3, 1.5), (.3, -.3, 1.5)], lean=-.2, wide=1.4)]
for i, p in enumerate(BP):
    b = Beast(f"b{i}"); a = [-90, -60, -15, -90][i]; k = 1.35; R = Matrix.Translation((i * 2.6, 0, 0)) @ Matrix.Rotation(math.radians(a), 4, "Z") @ Matrix.Scale(k, 4); b.hands = [["claw", "claw"], ["claw", "fist"], ["claw", "fist"], ["open", "open"]][i]; b.rage = [0, .8, 1, 0][i]; b.puddle = [0, 0, 0, .45][i]; b.prep([(R, p)] * 3); b.tail = Vector((i * 2.6 - .7, .2, 0)); b.set(1, C, tg)
for i in range(4):
    w = Wisp(f"w{i}"); a = [-90, -30, 10, -90][i]; R = Matrix.Translation((8.0 + (i % 2) * 1.0 - 9 * (i > 1) + (i > 1) * (i - 2) * 7.2, -3.2, 0)) @ Matrix.Rotation(math.radians(a), 4, "Z") @ Matrix.Scale(.62, 4); w.pull = (0, 0) if i != 2 else (-1.3, 0); w.prep([(R, [IDLE, P(hands=sym(.1, .7, 1.3), smile=1), P(lean=.5, hands=[(.7, .2, 1.3), (.6, -.3, 1.0)]), IDLE][i])] * 3); w.puddle = .5 * (i == 3); w.set(1, C, tg)
sc.render.image_settings.file_format = "PNG"; sc.render.filepath = os.path.abspath(out); bpy.ops.render.render(write_still=True); print("DONE")
