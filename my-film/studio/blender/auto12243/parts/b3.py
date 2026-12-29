"""Part b3: the scenes over, lead, mem1. Everything in ../shots.py can be used here as it is. New names begin with b3_ . See studio/tools/parts.py."""
import motion
from storykit import P, PO, sym
from cinema import *
b3_free = A.FREE.update({"b3_after", "b3_please", "b3_alone", "b3_alone2"})   # carried by his left hand
b3_L = (.08, .22, 2.03)                     # Gold's left wrist from his root: the arm stands beside his head, so the face is free
b3_W = add(S0, (0, 0, -.035))               # his wrist, just low enough that the palm stays under the strut
b3_o = turn(b3_L, GA)
b3_R = (round(b3_W[0] - b3_o[0], 4), round(b3_W[1] - b3_o[1], 4))
def b3_hang(right, fl, fr, **k): return Q(A.mirror(_OH), **{**dict(hands=two(b3_L, right), feet=two(fl, fr), toe=(.6, .6), side=-.04, tilt=.28, brow=1.4, wide=1.3), **k})
b3_air = A.AIRY.update({"b3_leap1", "b3_leap2"})      # Red in the air. Not jump=: that lifts the hands while the running arms still hold them, and the forearm breaks
b3_arc = [(round(-.105 + .06 * i, 3), round(4 * .60 * (i / 13) * (1 - i / 13), 4)) for i in range(14)]
POSES = dict(
    b3_leap1=P(hip=(.02, 0, .93), lean=.20, tw=-.20, nod=-.12, hands=two((.34, .27, 1.30), (-.26, -.34, 1.00)), feet=two((-.50, .10, .36), (.46, -.10, .34)), toe=(1.1, -.1), brow=-.7, wide=.8),
    b3_leap2=P(hip=(0, 0, .92), lean=.12, nod=-.05, hands=two((.16, .40, 1.12), (.10, -.42, 1.16)), feet=two((-.16, .10, .30), (.36, -.10, .08)), toe=(.6, -.1), brow=-.7, wide=.8),
    b3_after=b3_hang((.12, -.40, 1.02), (.26, .10, .16), (.12, -.10, .08), lean=.06, nod=-.22, yaw=.22),                              # still swinging, looks after Blue
    b3_please=b3_hang((.20, -.26, 1.90), (-.12, .11, .26), (.22, -.11, .10), lean=-.06, nod=-.36, yaw=-.10, brow=1.7, wide=1.35),     # the free hand goes up to Red
    b3_alone=b3_hang((.16, -.34, 1.18), (.06, .09, .06), (-.10, -.10, .12), lean=.03, nod=-.26, yaw=.16, brow=1.6, wide=1.15),        # nobody took it
    b3_alone2=b3_hang((.08, -.32, .92), (-.04, .09, .05), (.03, -.10, .02), lean=.0, nod=-.16, yaw=.26, brow=1.6, wide=1.))
SHOTS = [
    sh(7.65, "over", "canyon", hold((-2.32, -2.60, -2.38), (-.65, .06, -.52), 25, "from down here even the last helper is only a shadow that jumps away"),
       dict(G=[(-.4, "b3_after", *b3_R, GA), (.05, "b3_please", *b3_R, GA, .34), (.60, "b3_alone", *b3_R, GA, .34), (.92, "b3_alone2", *b3_R, GA, .45)], B=[(-.2, "run", .95, .17, 0), (-.15, "run", 9, .17, 0, 2.2)], R=[(-1.25, "run", -8.6, .75, 0), (-1.175, "run", -3.95, .75, 0, 1.07), (-.105, "b3_leap1", -1.80, .75, 0, .39), (.285, "b3_leap2", .35, .75, 0, .39), (.675, "run", 9.5, .75, 0, 1.8)]), gait=dict(R="run", B="run"),
       z=dict(G=[(0, round(b3_W[2] - b3_L[2], 4))], R=b3_arc), cling=dict(G=held("L", b3_W)), strut=[(0, 4)], fingers=ONSTRUT, focus="G", fstop=5., hit=[.675], hitk=.15, fx=[FALLBITS(.675, 10, (.1, .5, -.3)), DRIFT]),
    sh(9.0, "lead", "canyon", track("P", "calm and alone at the front, the finish is already his", off=(-2.15, -2.2, -.30), h=1.12, lens=27, lead=1.2, lag=.10), dict(P=[(-1, "run", 16.5, 0, 0), (-.95, "run", 33, 0, 0, 3.3)]), gait=dict(P="run"), fx=[DRIFT], focus="P", fstop=5.),
    sh(9.9, "mem1", "track", track("P", "once they ran side by side", off=(3.6, -2.1, -.05), h=1.10, lens=38, lead=.40, lag=.08), dict(P=[(-1, "run", -7.6, -.25, 0), (-.95, "run", 9, -.25, 0, 2.6)], G=[(-1.1, "run", -8.71, .65, 0), (-1.04, "run", 8.49, .65, 0, 2.68)]), gait=dict(P="sprint", G="sprint"), eyes=dict(G=[(0, "P")]), fx=[dict(k="motes", n=60, col="#fff0d0")], focus="P", fstop=5., blur=.6),
]
