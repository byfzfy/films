"""One picture with every person and every feeling, before any scene is made.
  blender -b --factory-startup -P studio/blender/base-next/turntable.py -- <out folder> people | faces <name> [name ...]"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..")]
from storykit import *
import motion, people2
from people2 import Simple, PEOPLE
a = sys.argv[sys.argv.index("--") + 1:]; OUT, MODE, NM = a[0], a[1], a[2:]
sc = setup(OUT, 10, (1920, 1080), "#e9e4d8", pct=100, samples=16); motion.relax(PO)
def person(look, x, z, ang, pose, k=1., y=0.):
    r = Simple(f"{look}{x:.2f}{z:.2f}", PEOPLE[look]); root = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(ang), 4, "Z") @ Matrix.Scale(k, 4); p = dict(pose); p["feet"] = pose["feet"]; r.prep([(root, p)] * 3); r.blink = []; r.cs = 0; r.set(1, Vector((CX, -90, CZ)), Vector((CX, 0, CZ))); return r
ANG = (-90, -60, -30, -115, -140, 180, 90, 0, -75)
CX, CZ = 0, 0
FE = dict(calm={}, happy=dict(smile=1, brow=.3), laugh=dict(smile=1, open=.9, wide=.95, brow=.5), bored=dict(wide=.62, brow=-.1, smile=-.2), worried=dict(brow=1.1, smile=-.3), angry=dict(brow=-1.1, smile=-.5), shock=dict(wide=1.3, brow=1.1, open=.7), pain=dict(pain=1, teeth=1, brow=-.8), smirk=dict(smirk=1, cock=1, wide=.9), blow=dict(oo=1, wide=.9, brow=.2, blush=.6), cry=dict(brow=1.4, tear=True, open=.35, smile=-.6, wide=.9), shy=dict(wide=.3, smile=.6, blush=1))
if MODE == "people":
    n = list(PEOPLE); W = 1.5; CX = (len(n) - 1) * W / 2; CZ = 2.35
    for i, q in enumerate(n): k = .70 if people2.KID["kind"] and PEOPLE[q]["head"] > 1 else 1.; person(q, i * W, 2.5, -62 if i % 2 else -110, P(hands=sym(.06, .33, .82), smile=.6, brow=.2), k); person(q, i * W, 0, 0 if i % 2 else 90, P(hands=[(.30, .30, 1.2), (.05, -.33, .80)], brow=.6), k)
    span = len(n) * W + .4
else:
    F = list(FE); W, H = .86, .92; CX = 5.5 * W; CZ = 1.4 + (3 * H if len(NM) == 1 else 1.5 * H) / 1.
    rows = [(NM[0], g) for g in (-90, -60, -35, -10, -128, 185)] if len(NM) == 1 else [(q, g) for q in NM for g in (-72,)]
    CZ = 1.55 + (len(rows) - 1) * H / 2; span = 12 * W + .3
    for j, (q, g) in enumerate(rows):
        for i, f in enumerate(F): person(q, i * W, (len(rows) - 1 - j) * H, g, P(**{**dict(hands=sym(.05, .33, .8)), **FE[f]}), y=-1. * j)
    # only heads are wanted: a card hides the bodies of the row above
    for j in range(len(rows)): o = S((span + 3, .02, .52), (CX, -.5 - 1. * j, (len(rows) - 1 - j) * H + .84), "#e9e4d8", hull=0); o.data.materials.clear(); o.data.materials.append(glow("card", "#e9e4d8", 1))
c = bpy.data.cameras.new("c"); co = bpy.data.objects.new("c", c); sc.collection.objects.link(co); sc.camera = co; w_ = max(span, (6.2 if MODE == "people" else len(rows) * H + .2) * 16 / 9); c.lens = 36 * 90 / w_; co.location = (CX, -90, CZ); co.rotation_euler = (math.pi / 2, 0, 0); c.clip_end = 200
sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 92; sc.render.filepath = f"{OUT}/{MODE}{'-'.join(NM)}.jpg"; bpy.ops.render.render(write_still=True); print("DONE", sc.render.filepath)
