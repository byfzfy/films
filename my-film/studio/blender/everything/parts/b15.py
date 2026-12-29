"""Part b15: the scenes split, umbrella, stops, gives. Everything in ../shots.py can be used here as it is. New names begin with b15_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # the shoe gives up under him: the knee hits the road, one hand catches the weight
    b15_drop=P_(**{**_KNE, "hip": (-.03, 0, .43)}, lean=.70, curl=1.1, nod=.10, brow=1.4, wide=1.3, hands=two((.34, .24, .50), (.42, -.24, .16))),
    b15_touch=P_(**_KNE, lean=.66, curl=1.0, nod=.22, yaw=.12, brow=1.1, wide=1.1, hands=two((.27, .23, .36), (.50, .04, .17))),
    b15_lift=P_(**_KNE, lean=.56, curl=.9, nod=.30, yaw=.12, brow=1.2, wide=1.1, hands=two((.27, .22, .40), (.50, .04, .27))),
    b15_sag=P_(**{**_KNE, "hip": (-.07, 0, .47)}, lean=.40, curl=1.4, nod=.56, yaw=.05, brow=1.3, wide=.6, hands=two((.25, .20, .54), (.34, -.04, .36))),
    # the umbrella comes between his face and the shoe
    b15_back=P_(**_KNE, lean=-.17, curl=.3, nod=.16, yaw=.15, brow=1.1, wide=1.3, hands=two((.18, .25, .58), (.06, -.26, .62))),
    b15_ask=P_(**_KNE, lean=-.15, curl=.5, nod=-.24, yaw=.35, brow=1., wide=1.1, hands=two((.22, .22, .57), (.12, -.20, .55))),
    b15_wet=P_(**_KNE, lean=-.10, curl=1.4, nod=.42, yaw=.10, brow=1.3, wide=.6, hands=two((.24, .20, .56), (.20, -.17, .52))),
    # he hears her stop, and turns
    b15_up=P_(**_KNE, lean=.02, curl=.2, tw=.45, nod=-.32, yaw=1.00, brow=.9, wide=1.3, hands=two((.20, .24, .57), (.24, -.04, .60))),
    b15_reach=P_(**_KNE, lean=.02, curl=.1, tw=.80, nod=-.26, yaw=.95, brow=.8, wide=1.3, hands=two((.14, .28, .57), (.18, .32, .90)), el=[(-.7, .7, -.3), (.5, .5, -.8)]),
    b15_got=P_(**_KNE, lean=.04, curl=.3, tw=.62, nod=-.24, yaw=1.05, brow=.5, wide=1.2, hands=two((.24, .22, .59), (.25, .22, .98)), el=[(-.7, .7, -.3), (.4, .5, -.8)]),
    # the shadow: dry under its umbrella, then so very kind
    b15_dry=P_(hip=(-.02, 0, .89), lean=.10, curl=.4, nod=.16, tilt=.12, hands=two((.10, .22, .84), (.28, -.26, 1.50)), feet=A.APART),
    b15_kind=P_(hip=(-.10, 0, .82), lean=.50, curl=.5, nod=.06, tilt=.16, hands=two((.02, .24, .74), (.48, -.10, .76)), feet=A.STEP),
    b15_kind2=P_(hip=(-.13, 0, .79), lean=.58, curl=.6, nod=-.04, tilt=-.16, hands=two((.06, .26, .72), (.48, -.10, .74)), feet=A.STEP),
    # she
    b15_give=P_(hip=(.05, 0, .84), lean=.50, curl=.3, nod=.02, hands=two((.12, .22, .74), (.80, -.05, 1.20)), feet=A.STEP),
    b15_calm=P_(hip=(-.01, 0, .91), lean=.03, curl=.1, nod=.22, hands=two((.05, .20, .79), (.10, -.21, .80)), feet=A.APART))
b15_OPEN = 3.05          # second at which the shoe opens
b15_S = (-1.62, .88, -62)
b15_R = (-2.45, .55, -15)
b15_K = (-1.75, 0, 0)
def b15_low(c, t):
    """beside the running shoes, close to the water; when he falls the camera stays with him and comes nearer to the shoe"""
    x, y, z, k = c["where"]("Y", t); o = Vector((x, y, z)); e = ss((t - b15_OPEN - .25) / .9); g = ss((t - 4.15) / 1.15)
    p = o + Vector((.95, -1.05, 0)).lerp(Vector((.60, -1.50, 0)), e).lerp(Vector((1.12, -1.02, 0)), g)   # the road climbs: the height counts from the ground under the camera
    return Vector(up(p.x, p.y, mix(.17, .30, e))), o + Vector((.10, 0, .30)).lerp(Vector((.46, .02, .66)), e).lerp(Vector((.22, .06, .64)), g), mix(30, 23, e), 0.
def b15_steps(t0, t1, x0, v, y):
    return [dict(k="splash", t=round(t0 + i * .33, 2), at=up(x0 + v * i * .33, y + .10 * (-1) ** i), size=.5) for i in range(int((t1 - t0) / .33) + 1)]
SHOTS = [
    sh(word("s24", None, -.2), "split", "hill", dict(move="travel", why="we run beside the shoe through the water and see it give up", fn=b15_low, hand=.3),
       dict(Y=[(-.9, "b1_worn", -14.2, 0, 0), (-.85, "b1_worn", -2.15, 0, 0, 4.05), (3.2, "b1_stagger", -1.92, 0, 0, .35), (3.66, "b15_drop", *b15_K, .34), (4.35, "b15_touch", *b15_K, .40), (4.85, "b15_lift", *b15_K, .30), (5.25, "b15_sag", *b15_K, .60)]),
       look="hillrain", gait=dict(Y="run"), feet=dict(Y=[(0, ("used", "used")), (b15_OPEN, ("open", "used"))]), hit=[4.0], hitk=.5, noblob=1,
       fx=[hillrain(who="Y"), *b15_steps(.1, 2.8, -11.2, 2.95, 0), dict(k="splash", t=b15_OPEN, at=up(-2.5, .1), size=.8), dict(k="splash", t=4.0, at=up(-2.1, -.1), size=.9), breath(every=.6)]),
    sh(word("s25", None, -.2), "umbrella", "hill", push(up(-.75, -2.45, 1.75), up(-1.50, .25, .92), 40, "from above the umbrella protects the excuse and not him", to=(up(-.80, -2.0, 1.55), up(-1.50, .20, .86), 40)),
       dict(Y=[(-1, "b15_sag", *b15_K), (.95, "b15_back", *b15_K, .45), (2.1, "b15_ask", *b15_K, .45), (3.6, "b15_wet", *b15_K, .8)], S=[(-1, "b15_dry", *b15_S), (.45, "b15_kind", *b15_S, 1.0), (2.5, "b15_kind2", *b15_S, 1.0)]),
       look="hillrain", feet=dict(Y=("open", "used")), noant=1, noblob=1, size=dict(umbrella=.68), hold=dict(umbrella=[(0, ("S", "hangR", RY(.08))), (.55, ("S", "hangR", RY(.50)), .8)]), smile=dict(S=[(0, .3), (1.4, .8)]), eyes=dict(S=[(0, up(-1.4, .1, .1)), (2.2, "Y")]), vio=dict(S=1.3),
       fx=[hillrain(n=320), breath(every=1.1)]),
    sh(word("s26", None, -.6), "stops", "hill", push(up(-.72, .66, .34), up(-1.95, .32, .24), 34, "from his shoe we see the feet that never stop, stop", to=(up(-.98, .70, .30), up(-2.05, .38, .20), 34), t=(.30, 1.)),
       dict(Y=[(-1, "b15_touch", *b15_K), (.15, "b15_lift", *b15_K, .35), (.6, "b15_touch", *b15_K, .35), (1.35, "b15_up", *b15_K, .5)], R=[(-.7, "b8_proud", -8.3, .55, 0), (-.65, "b8_proud", -2.45, .55, 0, 1.65), (1.0, "b15_calm", *b15_R, .35)]),
       look="hillrain", gait=dict(R="run"), feet=dict(Y=("open", "used")), noant=1, focus=[(0, up(-1.42, .11, .08)), (.95, up(-1.42, .11, .08)), (1.5, up(-2.40, .55, .10))], fstop=2.4,
       fx=[hillrain(n=200), dict(k="splash", t=.35, at=up(-4.2, .55), size=.7), dict(k="splash", t=.68, at=up(-3.3, .55), size=.8), dict(k="splash", t=1.0, at=up(-2.35, .5), size=1.), *[dict(k="bead", t=1.2 + .42 * i, at=up(-2.28 - .05 * (i % 2), .80), high=.95, land=.35, fall=.35) for i in range(5)]]),
    sh(word("s26", "She", -.1), "gives", "hill", push(up(-.55, 1.42, 1.18), up(-1.98, .22, 1.02), 37, "a hand comes down to him, and we come closer to it", by=.12),
       dict(Y=[(-1, "b15_up", *b15_K), (.10, "b15_reach", *b15_K, .45), (.80, "b15_got", *b15_K, .5)], R=[(-1, "b15_calm", *b15_R), (-.35, "b15_give", *b15_R, .75), (.80, "b15_calm", *b15_R, .60)]),
       look="hillrain", feet=dict(Y=("open", "used")), noant=1, noblob=1, size=dict(tape=1.6), hold=dict(tape=[(0, ("R", "R", TR((0, 0, -.07)))), (.64, ("Y", "R", TR((0, 0, -.07))), .12)]), lit=dict(tape=.03), eyes=dict(R=[(0, "Y")], Y=[(0, "R")]), smile=dict(R=.2), focus=up(-1.75, .3, .95), fstop=4, fx=[hillrain()]),
]
