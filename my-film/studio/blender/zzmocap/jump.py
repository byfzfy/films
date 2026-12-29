"""How deep our figure lands after a jump. Draws nothing; takes the one function leaping() out of ../stick/engine.py as it is.
  blender -b --factory-startup -P studio/blender/zzmocap/jump.py"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "../stick"), os.path.join(HERE, "..")]
from mathutils import Matrix
from toonrig import clamp, mix, ss
import stick_motion as SMO, stick_body, stick_jointcheck as JC
T = open(os.path.join(HERE, "../stick/engine.py"), encoding="utf8").read(); a = T.index("def leaping("); ns = dict(math=math, PI=math.pi, ss=ss, mix=mix, clamp=clamp); exec(T[a:T.index("\nTHINGAT", a)], ns); B = JC.Bare()
s = dict(at=0, key="j", f0=0, f1=90, act=dict(Y=[(0, "stand", 0, 0, 0)]), views=None); SHOTS = [s]; stick_body.on(dict(SHOTS=SHOTS), check=False); F = SMO.bake(s, lambda n, f: 1., {})[0]["Y"]
for h, dur in ((.15, .35), (.3, .50), (.5, .64), (.8, .81)):
    R = []
    for g in range(90):
        t = g / 30 - .5; p = dict(F[40]["p"]); m = Matrix.Identity(4); ns["leaping"](m, p, t, dur, h); legs = B.bones(p)["J"][0]; R.append((t, [round(180 - math.degrees((q[0] - q[1]).angle(q[2] - q[1]))) for q in legs], p["hip"][2]))
    i = min(range(90), key=lambda i: abs(R[i][0] - dur)); L = R[i:i + 13]; peak = max(L, key=lambda r: max(r[1]))
    print("JUMP", h, "m, in the air", dur, "s | knee standing", R[0][1], "touch", L[0][1], "deepest", peak[1], "after", round(peak[0] - dur, 2), "s | hips drop", round(R[0][2] - min(r[2] for r in L), 2), "m | knee", [max(r[1]) for r in L])
