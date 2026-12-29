"""An old fault of the engine, not of stick_mocap.py: two ways on foot without a pause between them. Which ones break, and does stick_mocap.py repair them?  blender -b --factory-startup -P studio/blender/zzmocap/seam.py"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "../stick"), os.path.join(HERE, "..")]
import stick_motion as SMO, stick_body, stick_mocap
S = "stand"
def test(n, d1, d2, gap, new, g=None):
    s = dict(at=0, key=n, f0=0, f1=170, act=dict(Y=[(0, S, 0, 0, 0), (.5, S, d1, 0, 0, 2.), (2.5 + gap, S, d1 + d2, 0, 0, 2.)]), views=None, **(dict(gait=dict(Y=g)) if g else {})); SHOTS = [s]; stick_body.on(dict(SHOTS=SHOTS), check=False); new and stick_mocap.on(dict(SHOTS=SHOTS))
    F, act = SMO.bake(s, lambda n, f: 1., {}); F, a = F["Y"], act["Y"]; sl = 0; was = None
    for q in range(170):
        now = [a.foot(a.idx(q / 30), j, q / 30) for j in (0, 1)]
        if was: sl = max([sl] + [math.dist(x[0][:2], y[0][:2]) for x, y in zip(now, was) if x[1] and y[1]])
        was = now
    return a.W[1]["name"] + ">" + a.W[2]["name"], a.W[1]["N"], a.W[1]["lead"], a.W[2]["lead"], f"lowest hips {min(f['p']['hip'][2] for f in F):.2f} planted foot moves {sl:.2f} m a tick", "BROKEN" if sl > .02 else "ok"
for new in (0, 1):
    for d1, d2, gap in ((2.6, 2.6, 0), (3.2, 2.6, 0), (2.6, 7, 0), (3.2, 7, 0), (2.6, 7, .1), (3.2, 7, .1), (7, 2.6, 0), (7.9, 2.6, 0), (7, 2.6, .1), (7, 7, 0), (7.9, 7, 0), (7, 13, 0), (7.9, 13, 0), (2.0, 2.6, 0), (5.8, 7, 0)): print("NEW" if new else "OLD", "SEAM", d1, d2, "pause", gap, *test(f"q{d1}{d2}{gap}", d1, d2, gap, new))
