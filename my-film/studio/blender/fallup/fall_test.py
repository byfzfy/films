"""Grey-box proof: falling up, landing on the ceiling, hanging on the rope, somebody holding the other end.  blender -b --factory-startup -P fall_test.py -- <out> [step]"""
import math, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, H + "/.."]
from storykit import *
import storykit, motion, lib as L
from body import *
out = sys.argv[sys.argv.index("--") + 1]; os.makedirs(out, exist_ok=True); STEP = float(sys.argv[-1]) if sys.argv[-1] != out else 2
sc = setup(out, 100, (1920, 1080), "#20264a", pct=34, samples=8)
from toon25 import Toon, LOOKS, LONG
LOOKS["you"] = dict(LOOKS["hero"], top="#3f8fd0", trim="#fff0d8", pants="#4a4568", scarf=None, bag=0); LOOKS["mara"] = dict(LOOKS["sister"], top="#5a4a8a", trim="#cfc4ee", pants="#33405e", shoe="#e8e0d0", hairdef=LONG, head=1.12)
Y, M_ = Toon("Y", LOOKS["you"], 34), Toon("M", LOOKS["mara"], 61); F2 = 2.75; C2 = 5.15
for a, b in (((6.4, 3, .1), (0, .6, -.05)), ((6.4, .1, 2.6), (0, 2, 1.3)), ((3.6, 3, .12), (-1.4, .6, F2 - .06)), ((1.9, 3, .12), (2.25, .6, F2 - .06)), ((6.4, .1, 2.4), (0, 2, 3.95)), ((6.4, 3, .12), (0, .6, C2 + .06))): S(a, b, "#8a90b0" if b[1] == .6 else "#5b628c")
S((.9, .8, 1.5), (2.3, .9, .75), "#a86a4a"); ROPE = Rope("rope", tn("#d8433a"))
light("SUN", (-4, -7, 9), 2.6); cam = bpy.data.cameras.new("c"); co = bpy.data.objects.new("c", cam); sc.collection.objects.link(co); sc.camera = co; cam.sensor_fit = "VERTICAL"; cam.sensor_height = 36; cam.lens = float(os.environ.get('LENS', 60)); tz = float(os.environ.get('TZ', 2.6)); pos, tg = Vector((.6, -11.6, tz + .3)), Vector((.6, 0, tz)); co.rotation_mode = "QUATERNION"; co.location = pos; co.rotation_quaternion = (tg - pos).to_track_quat("-Z", "Y")
PO.update(air=P(hands=[(.35, .5, 1.5), (-.25, -.5, 1.35)], feet=[(-.15, .18, .12), (.25, -.18, .22)], hip=(0, 0, .9), brow=1.35, wide=1.35, open=.9, lean=-.08), landup=P(hip=(0, 0, .55), lean=.35, hands=sym(.45, .3, .5), feet=sym(.02, .22, 0), brow=1.2, wide=1.3, open=.5), pullr=P(hip=(-.10, 0, .52), lean=-.34, nod=-.12, hands=[(.46, .10, .98), (.30, -.08, .86)], feet=[(.44, .16, 0), (.30, -.16, 0)], brow=-1.35, wide=.4, open=.4), pullr2=P(hip=(-.14, 0, .48), lean=-.46, nod=-.2, hands=[(.44, .10, .96), (.28, -.08, .84)], feet=[(.44, .16, 0), (.30, -.16, 0)], brow=-1.4, wide=.15, open=.7))
N = 105; SHOT = dict(key="t", f0=0, f1=N + 1, ph=0, act=dict(Y=[(0, "idle", -.2, 0, 0), (.5, "shock", -.2, 0, 0, .2), (.75, "air", -.2, 0, 0, .25), (1.55, "landup", -.2, 0, 0, .12), (2.05, "shock", -.2, 0, 0, .35)], M=[(0, "pullr", 1.15, .0, 180), (1.5, "pullr2", 1.15, 0, 180, .15), (2.4, "pullr", 1.15, 0, 180, .6)]), cam=[(0, (0, -9, 2), (0, 0, 2), 40)])
size = dict(Y=.80, M=.95); fr = {}
for n in SHOT["act"]:
    B = motion.bake(SHOT, 5 if n == "Y" else 9, lambda n, f: size[n], [], lambda n: {n}, lambda f: (0, -9), [], lambda *a: 0)[n]; fr[n] = [(Matrix.Translation((q["x"], q["y"], 0)) @ Matrix.Rotation(q["fa"], 4, "Z") @ Matrix.Scale(size[n], 4), dict(q["p"], hp=("grip", "grip") if n == "M" else ("open", "open"))) for q in B]
Y.prep(fr["Y"], (.1, 0)); M_.prep(fr["M"], (.1, 0))
def fall(t):
    """height and turn: gravity points up from .75 s, the ceiling catches the feet"""
    u = max(0, t - .75); z = min(C2 - F2, 4.9 * u * u / .62); hit = math.sqrt((C2 - F2) * .62 / 4.9); return z, PI * ss(clamp(u / (hit * .96)))
g = 0
while g < N:
    t = g / 30; h = .86 * size["Y"]; u = rise(t - .75, C2 - F2, h, slow=.8); stand(Y, g, pos, tg, Matrix.Translation((0, 0, F2)) @ floor_to_ceiling(u, C2 - F2, h, dirn=-1)); stand(M_, g, pos, tg)
    hole = Vector((.85, 0, F2)); w = Y.waist_w; ln = (w - hole).length; hs = M_.hands_w; e = hole + Vector((0, -.05, -.12))
    ROPE.lay(hang(w, hole, max(ln, 2.45)) + [tuple(e)] + [tuple(h + Vector((0, -.04, 0))) for h in sorted(hs, key=lambda q: -q.z)] + [tuple(p) for p in hang(sorted(hs, key=lambda q: q.z)[0] + Vector((.05, 0, -.05)), (1.9, .1, .05), 1.3, 10)], slide=ln)
    sc.render.filepath = f"{out}/f_{int(g):04d}.jpg"; sc.render.image_settings.file_format = "JPEG"; bpy.ops.render.render(write_still=True); g += STEP
