"""Part b7: the scenes leap, fall. Everything in ../shots.py can be used here as it is. New names begin with b7_ . See studio/tools/parts.py.
One flight over two scenes. The hips of Purple follow one curve: up from 19.55, highest at 19.71, on the plate at 20.08 (b7_h). Last places: exactly the first ones of "reach" (part b8)."""
import motion
from storykit import P, PO, sym
from cinema import *
def b7_h(t): return 1.10 - 6.5 * t * t                     # height of the hips, t counted from the highest point
b7_JZ = [(0, 0), (.17, 0)] + [(round(.20 + i / 30, 3), round(b7_h(.20 + i / 30 - .36) - .90, 4)) for i in range(10)]
b7_FZ = [(round(i / 30, 3), round(max(b7_h(i / 30 + .09) - .115, 0), 4)) for i in range(9)] + [(.30, .03), (.36, 0.), (.45, 0.)]
b7_EL = [(-.1, .95, .25), (.5, .8, .3)]
b7_G = under(strutw(6), "L")[:2]                           # Gold's place at the end of "tear"
b7_GZ = [(0, under(strutw(14), "L", h=1.92)[2]), (.28, -2.86), (.45, -2.935)]   # he pulls himself up on the strut, it goes, for a moment he hangs in the air, then he sinks
POSES = dict(
    # hips of who stands are lifted by .04 when they are loaded
    b7_plant=P(hip=(-.02, 0, .87), lean=.42, nod=-.05, brow=-.9, wide=1.2),
    b7_spring=P(hip=(0, 0, .86), lean=.92, curl=-.5, el=b7_EL, hands=two((.86, .26, 1.08), (.76, -.28, .98)), feet=two((-.70, .10, .24), (.10, -.10, .46)), toe=(1.2, .3), nod=-.60, brow=-.9, wide=1.2),
    b7_dive=P(hip=(0, 0, .86), lean=1.38, curl=-.6, el=b7_EL, hands=two((1.17, .24, .86), (1.13, -.27, .90)), feet=two((-.93, .10, 1.04), (-.90, -.13, .84)), toe=(1.4, 1.4), nod=-.85, brow=-.9, wide=1.2),
    b7_fly=P(hip=(0, 0, .115), lean=1.38, curl=-.6, hands=two((1.17, .24, .075), (1.13, -.27, .115)), feet=two((-.93, .10, .26), (-.90, -.13, .06)), toe=(1.4, 1.4), nod=-.85, brow=-.9, wide=1.2, el=b7_EL),
    b7_land=P(hip=(0, 0, .115), lean=1.60, curl=-.5, hands=two((.92, .16, -.16), (.62, -.30, .10)), feet=two((-.93, .10, .44), (-.94, -.15, .30)), toe=(1.5, 1.4), nod=-.80, yaw=.2, brow=-1., wide=1.2, el=b7_EL),
    b7_skid=P(hip=(0, 0, .115), lean=1.78, curl=-.35, hands=two((.60, .16, -.36), (.12, -.35, .05)), feet=two((-.985, .10, .28), (-.98, -.16, .10)), toe=(1.55, 1.35), nod=-.78, yaw=.35, brow=-.8, wide=1.2, el=b7_EL),
    b7_lunge=P(hip=(0, 0, .115), lean=1.90, curl=-.3, feet=two((-1.005, .10, .205), (-1.0, -.16, .03)), toe=(1.55, 1.35), hands=two((.30, .15, -.40), (.0, -.35, .05)), nod=-.80, yaw=.5, brow=-.7, wide=1.15, el=b7_EL),
    # Gold: the last pull, the hand off the strut, the air
    b7_up=Q(A.mirror(_OH), hip=(-.02, .02, .915), side=-.22, hands=two((.03, .16, 1.92), (.17, -.38, 1.96)), feet=two((-.16, .09, .22), (.16, -.10, .10)), toe=(.8, .4), nod=-.62, yaw=-.10, tilt=-.12, el=[(.1, .9, -.6), (-.1, .6, -.7)], **FEAR),
    b7_pull=P(hip=(.02, -.05, .915), side=-.36, lean=.05, hands=two((.03, .16, 1.52), (.12, -.42, 1.94)), feet=two((.26, .12, .46), (.02, -.10, .34)), toe=(.4, .8), nod=-.60, yaw=0., tilt=-.10, el=[(.1, .9, -.6), (-.1, .6, -.7)], brow=.9, wide=1.2),
    b7_loose=P(hip=(-.02, -.03, .915), side=-.16, lean=-.04, hands=two((.16, .52, 1.50), (.06, -.22, 1.93)), feet=two((.34, .14, .30), (-.20, -.12, .28)), toe=(.3, .9), nod=-.52, yaw=.05, brow=1.6, wide=1.35),
    b7_float=P(hip=(-.02, -.02, .955), side=-.06, hands=two((-.08, .44, 1.62), (.05, -.16, 1.90)), feet=two((.24, .12, .30), (.02, -.10, .20)), toe=(.5, .8), nod=-.48, yaw=.10, brow=1.3, wide=1.35))
b7_air = A.AIRY.update({"b7_spring", "b7_dive", "b7_fly", "b7_land", "b7_skid", "b7_lunge"})
b7_free = A.FREE.update({"b7_up", "b7_pull", "b7_loose", "b7_float"})
b7_low = A.LOW.update({"b7_fly", "b7_land", "b7_skid", "b7_lunge"})
SHOTS = [
    sh(19.35, "leap", "canyon", hold((-1.55, -1.45, .16), (1.15, -.15, .80), 27, "he does not slow down where every other one would"),
       dict(P=[(-1, "b7_plant", 7.39, -.17, 180), (-.95, "b7_plant", 3.15, -.17, 180, .95), (0, "b7_plant", 2.10, -.17, 180, .20), (.20, "b7_spring", 1.68, -.17, 180, .10), (.30, "b7_dive", 1.05, -.17, 180, .13)]),
       gait=dict(P="sprint"), z=dict(P=b7_JZ), eyelight=dict(P=1), strut=[(0, 14)], fx=[dict(k="trail", who="P", t=-1), dict(k="dust", t=.20, at=(2.2, -.17, 0), n=16, size=1.2), DRIFT], focus="P", fstop=4., blur=.8),
    sh(19.8, "fall", "canyon", push((-2.85, -2.65, -.90), (-.05, -.25, -.72), 27, "both must be in one picture or nobody believes it", to=((-2.18, -1.90, -.50), (-.32, -.25, -.76), 31), t=(.15, 1.)),
       dict(G=[(0, "b7_up", *b7_G, GA), (.02, "b7_pull", b7_G[0] - .07, b7_G[1] + .05, GA, .16), (.19, "b7_loose", *G1[:2], GA, .15), (.31, "b7_float", *G1[:2], GA, .16)],
            P=[(0, "b7_fly", 1.05, -.17, 180), (.01, "b7_land", .20, -.17, 180, .27), (.28, "b7_skid", .09, -.17, 180, .08), (.36, "b7_lunge", .04, -.17, 180, .09)]),
       z=dict(G=b7_GZ, P=b7_FZ), cling=dict(P=[(.38, 9, "L", (W1[0] + .11, W1[1] - .07, -.365)), (.36, 9, "R", (.055, .20, .055))], G=[(-1, .17, "L", strutw(14)), (.36, 9, "R", (W1[0] - .02, W1[1], -.995))]),   # they do NOT touch yet: "reach" starts with exactly this distance
       strut=[(0, 14)], strutgone=.20, eyelight=dict(P=1), fingers=[WRAP("G", "L", "strut", None, [(.12, 1), (.20, 0)]), dict(WRAP("P", "L", "G", "R", .02), free=1), dict(WRAP("G", "R", "P", "L", .02), free=1)],
       hit=[.28], hitk=.4, fx=[dict(k="trail", who="P", t=-1), dict(k="sparks", t=.20, at=(1.25, -.62, -.97), n=22, size=1.2), FALLBITS(.20, 16, (.3, -.6, -1.1), size=1.2), dict(k="dust", t=.28, at=(.15, -.30, 0), n=12), DRIFT], focus="G", fstop=5.),
]
