"""Part b2: the scenes loosen, drop. Everything in ../shots.py can be used here as it is. New names begin with b2_ . See studio/tools/parts.py."""
import motion
from storykit import P, PO, sym
from cinema import *
b2_free = A.FREE.update({"b2_trust", "b2_see", "b2_hand", "b2_know", "b2_plead", "b2_fall", "b2_grab", "b2_jerk", "b2_sway"})   # carried by the hand, or in the air
b2_low = A.LOW.update({"b2_glance", "b2_push"})                                                                                 # on the plate
def b2_hang(left, fl, fr, **k): return Q(_OH, **{**dict(hip=(-.02, -.02, .915), hands=two(left, (.03, -.16, 1.98)), feet=two(fl, fr), toe=(.5, .7), tilt=.06, lz=1., brow=1.45, wide=1.3), **k})     # on his right hand
def b2_strut(right, fl, fr, **k): return Q(A.mirror(_OH), **{**dict(hands=two((.03, .16, 1.98), right), feet=two(fl, fr), toe=(.6, .6), brow=1.5, wide=1.35), **k})                                # on his left hand
POSES = dict(
    b2_trust=b2_hang((.28, .16, 1.06), (.08, .08, .10), (-.08, -.09, .06), nod=-.86, yaw=.10, side=.13, tilt=-.10, brow=.55, wide=1.15, lz=.5),      # exactly how "redcome" leaves him
    b2_see=b2_hang((.30, .18, 1.14), (.14, .08, .16), (-.12, -.09, .10), nod=-.72, yaw=.04, side=.08, tilt=-.04, brow=1.5, wide=1.35),
    b2_hand=b2_hang((.30, .18, 1.14), (.14, .08, .16), (-.12, -.09, .10), nod=-.60, yaw=-.10, side=.06, brow=1.5, wide=1.35),
    b2_know=b2_hang((.26, .20, 1.24), (.02, .09, .12), (.04, -.09, .16), nod=-.34, yaw=.06, side=.04, brow=1.65, wide=1.2),
    b2_plead=b2_hang((.36, .20, 1.22), (.20, .10, .24), (-.10, -.10, .18), nod=-.42, yaw=-.12, side=0., brow=1.75, wide=1.35),
    b2_fall=Q(_OH, hip=(-.04, 0, .92), lean=-.10, side=0., tilt=0., hands=two((.40, .24, 1.62), (.12, -.16, 1.92)), el=[(.6, .15, -.8), (-.25, .55, -.8)], feet=two((.30, .13, .34), (-.16, -.13, .20)), nod=-.40, yaw=0., toe=(.4, .8), brow=1.7, wide=1.35),
    b2_grab=b2_strut((.26, -.30, 1.66), (.22, .12, .36), (-.22, -.12, .26), hip=(-.02, -.02, .935), side=-.10, nod=-.30, el=[(.6, .15, -.8), (-.25, .55, -.8)]),
    b2_jerk=b2_strut((.20, -.34, 1.20), (.02, .10, .02), (-.04, -.10, .0), hip=(-.01, .02, .955), side=.10, nod=-.08, brow=1.2, wide=.7),
    b2_sway=b2_strut((.10, -.42, 1.00), (.34, .10, .16), (.20, -.10, .08), hip=(.02, .02, .955), side=.12, nod=-.32),
    b2_glance=P(hip=(0, 0, .13), lean=1.42, curl=-.5, feet=sym(-.80, .11, .03), toe=(1.4, 1.4), hands=two((.68, .15, -.30), (.32, -.40, .06)), nod=.18, yaw=1.60, tilt=-1.1, brow=.5, wide=1.2),   # chin up, over his left shoulder to the finish
    b2_push=P(hip=(-.28, 0, .42), lean=1.02, curl=.4, feet=sym(-.72, .12, .02), toe=(1.2, 1.2), hands=two((.26, .20, .05), (.28, -.24, .05)), nod=-.10, brow=.2))
# loosen: with every finger that goes the wrist slides a little farther
b2_S = [(0, 0.), (.12, 0.), (.24, -.007), (.40, -.007), (.54, -.018), (.64, -.018), (.80, -.032), (.90, -.035)]
b2_open = [[(.10, 1), (.24, .04)], [(.38, 1), (.52, .07)], [(.63, 1), (.77, .10)], [(0, 1), (.70, 1), (.9, .85)]]
# drop: he hangs by one finger, falls freely (4.9 t t), the arm is stretched on the beat 7.20 and the strut gives way under him and springs back
b2_T0, b2_T1 = .53, .90
b2_D = [(.88, 0.), (.96, 6.2), (1.08, 3.0), (1.21, 4.5), (1.33, 4.)]
b2_zf = lambda t: max(GS[2], G0[2] - .05 - 4.9 * (t - b2_T0) ** 2)
b2_Z = [(0, G0[2] - .035), (.40, G0[2] - .038), (b2_T0, G0[2] - .05)] + [(round(b2_T0 + .037 * i, 3), round(b2_zf(b2_T0 + .037 * i), 4)) for i in range(1, 10)] + [(t, round(under(strutw(d), "L")[2], 4)) for t, d in ((b2_T1, 0.), *b2_D[1:])]
SHOTS = [
    sh(5.4, "loosen", "canyon", push(add(W0, (-.10, -1.02, .06)), add(W0, (-.015, 0, .005)), 52, "the friendship ends finger by finger", by=.18),
       dict(G=[(0, "b2_trust", *G0[:2], GA), (.42, "b2_see", *G0[:2], GA, .22)], B=[(0, "b2_glance", *BLIE)]), z=dict(G=[(t, round(G0[2] + d, 4)) for t, d in b2_S]),
       cling=dict(B=held("L", W0, off=TOPOFF), G=held("R", [(t, add(W0, (0, 0, d))) for t, d in b2_S])),
       fingers=[WRAP("B", "L", "G", "R", b2_open), WRAP("G", "R", "B", "L")], focus=add(W0, (0, -.06, .03)), fstop=3.2, fx=[DRIFT]),
    sh(6.3, "drop", "canyon", travel([(0, (-1.55, -.94, -.55), (-.36, -.12, -.52), 33), (.36, (-1.46, -.88, -.57), (-.36, -.12, -.56), 33), (.70, (-2.35, -1.85, -1.28), (-.26, -.36, -1.24), 28), (1, (-2.62, -2.10, -1.30), (-.12, -.32, -.98), 27)], "we fall with him and stop as hard as he does", hand=.25),
       dict(G=[(0, "b2_hand", *G0[:2], GA), (.10, "b2_know", *G0[:2], GA, .20), (.33, "b2_plead", *G0[:2], GA, .17), (.52, "b2_fall", *G0[:2], GA, .14), (.66, "b2_grab", GS[0], -.28, GA, .17), (.835, "b2_jerk", *GS[:2], GA, .11), (1.0, "b2_sway", *GS[:2], GA, .18), (1.18, "strut2", *GS[:2], GA, .20)],
            B=[(0, "b2_glance", *BLIE), (.56, "b2_push", *BLIE, .20), (.78, "crouch", .85, .17, 180, .20), (.99, "ready", .95, .17, 0, .28)]),
       z=dict(G=b2_Z), cling=dict(B=held("L", W0, -1, .52, TOPOFF), G=held("R", add(W0, (0, 0, -.038)), -1, .49) + [(.80, 9., "L", strutw(0))] + [(t, 9., "L", strutw(d)) for t, d in ((.90 + .03 * i, at_(b2_D, .90 + .03 * i)) for i in range(15))]),
       strut=b2_D, fingers=[WRAP("B", "L", "G", "R", [[(0, .04), (1, .0)], [(0, .07), (1, .0)], [(0, .10), (1, .0)], [(0, .85), (.38, .62), (.50, 0)]]), WRAP("G", "R", "B", "L", [(0, 1), (.42, .85), (.54, .05)]), WRAP("G", "L", "strut", None, [(.74, .1), (.88, 1)])],
       hit=[b2_T1], fx=[FALLBITS(b2_T1, 14, (-.4, -.6, -1.0), size=1.3), dict(k="dust", t=b2_T1, at=(-.36, -.62, -.95), n=7, size=.6), DRIFT], focus="G", fstop=3.6, blur=.6),
]
