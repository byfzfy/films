"""Part b10: the scenes step, focus, release, flight. Everything in ../shots.py can be used here as it is. New names begin with b10_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b10_feet = [(-.05, .17, 0), (.08, -.16, 0)]                      # shooting stance, right foot a little in front
b10_up = [(.20, .60, -.75), (.45, .25, -.85)]                    # elbows of the throw: they point forward and down the whole time, so they never flip
POSES = dict(
    b10_land=P(hip=(-.13, 0, .68), lean=.40, hands=sym(.33, .165, .90), feet=b10_feet, nod=-.30, brow=-.6),
    b10_ready=P(hip=(-.02, 0, .87), lean=.10, curl=-.1, hands=sym(.31, .165, 1.16), feet=b10_feet, nod=-.12, brow=-.35, wide=1.05),
    b10_hard=P(hip=(-.02, 0, .865), lean=.10, curl=-.2, hands=sym(.31, .165, 1.15), feet=b10_feet, nod=-.14, brow=-.95, wide=.80),
    b10_lift=P(hip=(-.05, 0, .84), lean=.10, hands=sym(.36, .165, 1.36), el=[(-.10, .65, -.75), (.10, .40, -.85)], feet=b10_feet, nod=-.14, brow=-.95, wide=.80),
    b10_set=P(hip=(-.04, 0, .82), lean=.04, hands=[(.33, .07, 1.70), (.32, -.11, 1.54)], el=b10_up, feet=b10_feet, nod=-.20, brow=-.8, wide=.85),
    b10_rel=P(hip=(0, 0, .93), lean=.04, hands=[(.28, .15, 1.70), (.34, -.10, 1.85)], el=b10_up, feet=b10_feet, nod=-.25, toe=(.5, .5), brow=-.6, wide=.9),
    b10_follow=P(hip=(0, 0, .925), lean=.05, hands=[(.24, .22, 1.58), (.45, -.10, 1.77)], el=b10_up, feet=b10_feet, nod=-.25, toe=(.4, .4), brow=-.3, wide=1.))
# the throw: slow while we look at the fingers (release), then one true arc that ends where "swish" takes the ball over
b10_D = bar(15) - beat(58)
b10_U = (bar(15) - REL) / UP2
b10_P0 = (.02, -.46, 2.50)                                       # ball at the cut release / flight
b10_P1 = arc(LET, RIM, 4.6, b10_U)                               # ball at the cut flight / swish
b10_H = 4.6 * b10_U ** 2
def b10_b(u): return arc(b10_P0, b10_P1, b10_H, u)
def b10_m(a, b, e): return tuple(mix(x, y, e) for x, y in zip(a, b))
def b10_fly(u):
    """one key of the camera: under the ball, beside it (the clock runs out below), over it (the hoop far down)"""
    b = b10_b(u); e = ss((u + .05) / .42); f = ss((u - .40) / .60)
    off = b10_m(b10_m((-.50, -.90, -1.00), (-.55, -1.55, -.22), e), (-1.30, -1.30, 1.05), f)
    aim = b10_m(b10_m((.10, .10, -.10), (.15, .40, -.50), e), (-.07, -.50, -.585), f)
    return (u, add(b, off), add(b, aim), mix(mix(30, 28, e), 26, f))
b10_spin = [(-1., .671), (2.4, -4.709)]                          # backspin, more than two turns a second, ends in the turn with which "swish" begins
SHOTS = [
    sh(beat(55), "step", "final", push((.72, -4.6, .92), (.72, -.1, 1.10), 31, "low and from the side: feet and line must be seen, he is farther away than at the miss", to=((.34, -4.5, .92), (.34, -.1, 1.10), 31), t=(0., .75), hand=0),
       dict(G=[(-1, "b_plant", .78, -.68, 0), (.02, "tuck", *SPOT, .30), (.32, "b10_land", *SPOT, .11), (.46, "b10_ready", *SPOT, .24)], R=[(-1, "r_sit", *RSIT)]),
       z=dict(G=[(.02, 0), (.32, -.20), (.43, 0)]), cling=dict(R=[(.14, .52, "L", (.92, .55, .62))]), ball=[(-1, ("G", "both"))], fingers=F("G"), eyes=dict(G=[(-1, (4., -1.6, 1.3)), (.30, RIM)], R=[(-1, "G")]), eyelight=dict(G=.8), hit=[.42], hitk=.35,
       glow=[dict(at=("G", "chest"), k=.25), dict(at=(-.05, -.95, .30), k=[(.38, 0), (.44, .55), (.72, .25)])],
       fx=[dict(k="wave", at=(1.12, -.82, 0), t=0, r=2.4, dur=.5, a=.6), dict(k="trail2", who="G", t=0, a=.7), dict(k="drops", at=(-.45, -.45, 0), t=.42, n=20, size=.8), dict(k="wave", at=(-.45, -.42, 0), t=.42, r=1.5, dur=.45, a=.5), dict(k="mist", n=16, push=(.42, -.45, -.4))], focus="G", fstop=9.),
    sh(beat(56), "focus", "final", push((.84, -1.04, 1.50), (-.235, -.42, 1.55), 98,"no look at Red and no look at the gate, only the hoop", by=.10),
       dict(G=[(-1, "b10_ready", *SPOT), (.08, "b10_hard", *SPOT, .22), (.36, "b10_lift", *SPOT, .34)]), eyes=dict(G=[(-1, RIM)]), ball=[(-1, ("G", "both"))], fingers=F("G"), eyelight=dict(G=[(0, .40), (.30, .62)]), soft=.10,
       fx=[dict(k="embers2", at=(-1.0, .5, 1.1), t=-.3, n=40, v=1.6, dur=1.6, spread=.8)], focus=(-.22, -.42, 1.56), fstop=8.),
    sh(beat(57), "release", "final", push((-.42, -1.95, 1.40), (-.11, -.42, 1.72), 26.5, "face, fingertips and clock in one picture: he is in time", to=((-.36, -1.80, 1.44), (-.06, -.44, 1.93), 26.5), t=(.15, 1.), hand=0),
       dict(G=[(-1, "b10_lift", *SPOT), (-.12, "b10_set", *SPOT, .34), (.28, "b10_rel", *SPOT, .32), (.60, "b10_follow", *SPOT, .16)]), z=dict(G=[(.28, 0), (.60, .13), (.95, .15)]), eyes=dict(G=[(-1, (6., -4.2, 3.05))]),   # a little on our side of the hoop, so that his eye is seen
       ball=[(-1, ("G", "both")), (-.02, ("G", "onR"), .22), (.46, ("G", "byR"), .12), (round(REL - beat(57), 3), b10_P0, round(beat(58) - REL, 3), .0)], ballspin=[(.50, 0), (.90, -.62)], fingers=F("G", "L", k=.15) + F("G", "R", k=[(0, .1), (.60, .05), (.70, .55)]), eyelight=dict(G=.6), glow=[dict(at=("G", "chest"), k=.15)],
       fx=[dict(k="embers2", at=(-.6, .9, .9), t=-.2, n=30, v=1.3, dur=1.6, spread=.8), dict(k="embers2", at=(-.05, -.42, 2.12), t=.60, n=14, v=.9, dur=.6)], focus="G", fstop=9.),
    sh(beat(58), "flight", "final", travel([b10_fly(j / 10) for j in range(-1, 12)], "we fly with the ball: the clock runs out below it, then the hoop lies deep under us and nothing can be changed any more", hand=0),
       dict(G=[(-1, "b10_follow", *SPOT)], R=[(-1, "r_sit", *RSIT)], B=[(-1, "b_lost", *BST)], P=[(-1, "p_still", *PS, 175)]), z=dict(G=[(0, .14), (.30, 0)]), eyes=dict(R=[(-1, (3., 0, 6.))], B=[(-1, (3., 0, 6.))], P=[(-1, (2., 0, 6.))], G=[(-1, RIM)]),
       ball=[(-1, b10_P0), (0, b10_P1, b10_D, b10_H)], ballspin=b10_spin, focus=[(0, 1.45), (.6, 1.65), (1.43, 2.1)], fstop=9., blur=.5, soft=.15,
       glow=[dict(at=(.6, -1.7, 5.6), k=.8, col="#e6edff"), dict(at=(3.2, -1.8, 7.8), k=.8, col="#e6edff")], fx=[dict(k="drift", at=(2., 0, 5.), box=(4.5, 3, 3.5), n=90)]),
]
