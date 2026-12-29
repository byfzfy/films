"""Part r1f: the scenes climb, stride, climb2. Everything in ../shots.py can be used here as it is. New names begin with r1f_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
def r1f_with(move, why, frm, to, lens, hand=.35):
    """runs along with him at full speed from the first picture on (track() starts from rest, that was the jolt). frm, to: (camera, target) counted from the road under him; it drifts from one to the other"""
    def f(c, t):
        e = ss(t / c["dur"]); x, y, z, k = c["where"]("Y", t); o = Vector((x, y, z))
        return o + Vector(frm[0]).lerp(Vector(to[0]), e), o + Vector(frm[1]).lerp(Vector(to[1]), e), lens, 0.
    return dict(move=move, why=why, fn=f, hand=hand)
r1f_S = 1.242                                   # one step; the three scenes are one run without a gap: climb2 lands at -7.5, everything before counts back from there
r1f_X3 = -7.5; r1f_X2 = r1f_X3 - 2 * r1f_S; r1f_X1 = r1f_X3 - 8 * r1f_S + 2 * r1f_S
r1f_UP = dict(Y=.05)                            # uphill he runs on the balls of his feet: without this the toes of the flat shoes stand inside the steep road
SHOTS = [
    sh(AT, "climb", "hill", r1f_with("track", "low on the wet road in front of him: the hill that broke him drops away behind", ((1.62, -1.62, .95), (.12, 0, 1.05)), ((1.42, -1.66, .95), (.02, 0, 1.05)), 24), Y(*b8_run(0., r1f_X1, y=0, nm="b8_drive")), **GO, z=r1f_UP, blur=.4,
       fx=[dict(k="trail", who="Y", t=0), b8_wet(.02, r1f_X1, .42, n=22), b8_wet(B / 2, r1f_X1 + r1f_S, .46, n=22, seed=3)]),
    sh(AT, "stride", "hill", r1f_with("track", "one planted foot carries him up the steep wet road", ((.36, -1.34, .44), (-.06, 0, .29)), ((.36, -1.34, .44), (-.06, 0, .29)), 39), Y(*b8_run(round(B, 3), r1f_X2, y=0, nm="b8_drive")), **GO, z=r1f_UP, blur=.6, hit=[round(B, 3)], hitk=.5,
       fx=[b8_wet(B, r1f_X2 + .08, .62, n=40, lean=(-.35, .10)), dict(k="sparks", t=round(B, 3), at=up(r1f_X2 + .05, 0, .04), n=16, size=.7)]),
    sh(AT, "climb2", "hill", r1f_with("crane", "we rise behind his back until the lamp stands before him", ((-2.35, .13, .10), (.70, .34, 1.22)), ((-2.65, .13, .62), (.70, .34, 1.30)), 28), Y(*b8_run(0., r1f_X3, y=0, nm="b8_drive")), **GO, z=r1f_UP, blur=.3, fx=[dict(k="trail", who="Y", t=0, a=.4)]),
]
