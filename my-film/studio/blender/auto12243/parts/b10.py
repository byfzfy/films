"""Part b10: the scenes both, gold, looks, answer. Everything in ../shots.py can be used here as it is. New names begin with b10_ . See studio/tools/parts.py.
Places: Gold b10_G kneels and looks to the gate, Purple b10_P is turned half to him and half to us, so his face stays visible when he looks at Gold (his right) and at the gate (over his left shoulder).
Purple's brow stays at 0 or lower here: higher brows come through the headband as black dashes."""
import motion
from storykit import P, PO, sym
from cinema import *
b10_G, b10_P = (1.05, .30, -10), (2.25, -.62, 190)
b10_GO, b10_PO = (b10_G[0], b10_G[1], 1.15), (b10_P[0], b10_P[1], 1.38)      # where their eyes are
b10_BACK = (.95, -5.4, 1.7)          # Purple looks over his left shoulder to the gate: as far as a neck can and his eye is still seen
b10_EL = [(-.95, .22, -.25)] * 2     # elbows hang behind the body, not out to the sides like somebody who shows off
b10_DUST = dict(k="drift", n=46, at=(5., 0, 1.3), box=(5, 3, 2))
def b10_four(**k): return P(**{**dict(hip=(-.14, 0, .41), lean=1.02, curl=.6, hands=two((.42, .20, .11), (.44, -.18, .11)), feet=sym(-.50, .11, .03), toe=(1.2, 1.2), nod=.10, brow=1.1, wide=.8, el=[(-.6, .7, .2)] * 2), **k})
def b10_kg(**k): return P(**{**dict(hip=(-.10, 0, .47), lean=.20, curl=.6, nod=.0, hands=sym(.24, .13, .55), feet=sym(-.46, .11, .03), toe=(1.2, 1.2), brow=.8, wide=1.05, el=b10_EL), **k})
def b10_kp(**k): return P(**{**dict(hip=(-.05, 0, .50), lean=.12, curl=.2, hands=two((.10, .15, .56), (.32, -.13, .62)), feet=two((-.42, .11, .02), (.27, -.12, 0)), toe=(.9, 0), nod=.02, brow=-.05, wide=1., el=b10_EL), **k})
POSES = dict(
    b10_four1=b10_four(), b10_four2=b10_four(hip=(-.16, 0, .43), lean=.93, curl=.0, nod=-.15),
    b10_kg1=b10_kg(lean=.30, curl=1.0), b10_kg2=b10_kg(lean=.12, curl=.1, nod=-.08, hip=(-.10, 0, .478)),
    b10_ask=b10_kg(lean=.16, curl=.2, tw=.22, tilt=.08, hands=two((.24, .13, .55), (.42, -.32, .88)), brow=1.2, wide=1.2, el=[(-.95, .22, -.25), (-.7, .4, -.6)]),
    b10_ask2=b10_kg(lean=.27, curl=.4, tw=.12, tilt=.12, nod=.14, hands=two((.24, .13, .55), (.40, -.34, .80)), brow=1.3, wide=1.2, el=[(-.95, .22, -.25), (-.7, .4, -.6)]),
    b10_lost=b10_kg(lean=.14, curl=.5, tilt=.20, nod=-.05, brow=1.35, wide=1.3),
    b10_sit1=P(hip=(-.06, 0, .14), lean=-.26, curl=.9, hands=two((.26, .24, .46), (-.34, -.30, .13)), feet=two((.38, .26, 0), (.34, -.24, 0)), nod=.16, brow=-.05, wide=.8),
    b10_sit2=P(hip=(-.06, 0, .145), lean=-.33, curl=.2, hands=two((.26, .24, .48), (-.34, -.30, .13)), feet=two((.38, .26, 0), (.34, -.24, 0)), nod=.0, brow=-.05, wide=.85),
    b10_rise=P(hip=(.02, 0, .34), lean=.58, curl=.4, hands=two((.24, .22, .42), (.34, -.16, .52)), feet=two((-.30, .15, .02), (.30, -.14, 0)), toe=(.9, 0), nod=-.2, brow=-.3, wide=.8),
    b10_kp1=b10_kp(lean=.17, curl=.6), b10_kp2=b10_kp(lean=.08, curl=.0, hip=(-.05, 0, .507)),
    b10_over=b10_kp(lean=.05, curl=.0, tw=.38, yaw=.4, hands=two((.0, .19, .58), (.32, -.12, .62)), wide=1.1),
    b10_let=b10_kp(lean=.16, curl=.7, nod=.12, wide=.85),
    b10_say=b10_kp(lean=.10, curl=.1, nod=.0, tilt=-.05, wide=1.),
    b10_say2=b10_kp(lean=.17, curl=.3, nod=.16, tilt=-.12, wide=.82),
    b10_push=b10_kp(hip=(.0, 0, .57), lean=.36, curl=.3, nod=-.12, hands=two((.14, .20, .64), (.32, -.13, .64)), feet=two((-.36, .11, .03), (.27, -.12, 0)), toe=(1., 0), brow=-.2),
    b10_up=P(lean=.02, curl=.0, hands=two((.05, .21, .80), (.04, -.20, .80)), feet=two((.02, .13, 0), (.10, -.13, 0)), nod=.10, brow=-.05))
b10_low = A.LOW.update({"b10_four1", "b10_four2", "b10_kg1", "b10_kg2", "b10_ask", "b10_ask2", "b10_lost", "b10_sit1", "b10_sit2", "b10_rise", "b10_kp1", "b10_kp2", "b10_over", "b10_let", "b10_say", "b10_say2", "b10_push"})
b10_WIN = (29.22, -.38, 0)           # Blue stops behind the line and before the sheet of light at x 29.4, which would make him pale; in the gap between the two heads
SHOTS = [
    # a long lens along the race: the two in front left and right, in the gap between them the gate and the small winner. He crosses the line on 25.88
    sh(25.2, "both", "canyon", hold((-5.0, -.15, 1.50), (1.0, -.15, 1.19), 70, "the winner is small and alone, the two here are not"),
       dict(G=[(-.3, "b10_four2", *b10_G), (0, "b10_four1", *b10_G, .36), (.36, "b10_four2", *b10_G, .34), (.70, "b10_kg1", *b10_G, .50), (1.22, "b10_kg2", *b10_G, .40)],
            P=[(-.2, "b10_sit2", *b10_P), (.05, "b10_sit1", *b10_P, .40), (.46, "b10_rise", *b10_P, .36), (.80, "b10_kp1", *b10_P, .36), (1.30, "b10_kp2", *b10_P, .42)],
            B=[(-1, "run", 21.2, -.38, 0), (-.95, "run", *b10_WIN, 1.86), (1.0, "cheerjump", *b10_WIN)], R=[(-1, "run", 17.6, 1.0, 0), (-.95, "tired", 25.4, 1.0, 0, 2.5)]),
       gait=dict(B="run", R="run"), eyes=dict(G=[(.75, "B")], P=[(.95, (*b10_GO[:2], 1.2)), (1.15, (1.2, -2., 1.4)), (1.28, (2.6, -3., 1.4)), (1.42, b10_BACK)]), strut=[(0, 14)], strutgone=-9, fx=[b10_DUST], focus="G", fstop=14.),
    sh(27.0, "gold", "canyon", push((2.35, -1.30, 1.16), (b10_G[0], b10_G[1], 1.02), 54, "he does not understand why anybody would do this", by=.14, t=(.15, 1.)),
       dict(G=[(-.3, "b10_kg2", *b10_G), (0, "b10_kg1", *b10_G, .34), (.34, "b10_ask", *b10_G, .34), (.82, "b10_ask2", *b10_G, .26), (1.22, "b10_lost", *b10_G, .42)]),
       eyes=dict(G=[(0, (28, 0, 1.6)), (.26, (4, -.8, 1.3)), (.36, b10_PO)]), strut=[(0, 14)], strutgone=-9, focus="G", fstop=3.2, fx=[DRIFT]),
    sh(28.8, "looks", "canyon", hold((.35, -.95, 1.18), (2.24, -.70, 1.20), 45, "the gold is still there behind him and he lets it be"),
       dict(P=[(-.3, "b10_kp1", *b10_P), (0, "b10_kp2", *b10_P, .30), (.28, "b10_over", *b10_P, .42), (1.12, "b10_let", *b10_P, .48)], B=[(-.5, "cheerjump", *b10_WIN)]),
       eyes=dict(P=[(0, b10_GO), (.30, (1.0, -.85, 1.25)), (.40, (1.4, -1.9, 1.3)), (.52, b10_BACK), (1.12, (1.4, -1.9, 1.3)), (1.22, (1.0, -.85, 1.2)), (1.32, b10_GO)]), strut=[(0, 14)], strutgone=-9, focus="P", fstop=5., fx=[DRIFT]),
    sh(30.6, "answer", "canyon", push((1.02, -.10, 1.14), (b10_P[0], b10_P[1] - .01, 1.20), 40, "he says it as if it was nothing", to=((.92, -.06, 1.06), (b10_P[0], b10_P[1] - .06, 1.58), 35), t=(.52, .98), ease=(.5, .4)),
       dict(P=[(-.3, "b10_let", *b10_P), (0, "b10_say", *b10_P, .32), (.45, "b10_say2", *b10_P, .32), (.95, "b10_push", *b10_P, .28), (1.22, "b10_up", *b10_P, .46)]),
       eyes=dict(P=[(0, b10_GO)]), strut=[(0, 14)], strutgone=-9, focus="P", fstop=3.5, fx=[DRIFT]),
]
