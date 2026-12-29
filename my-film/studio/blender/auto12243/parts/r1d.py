"""Part r1d: the scenes both, offer. Everything in ../shots.py can be used here as it is. New names begin with r1d_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# ---- both: the two stay where "up" left them (Gold .42/.16, Purple 1.46/.16), only as far apart as the picture needs
r1d_G, r1d_P = (.65, .50, -10), (1.55, -.27, 190)
r1d_GO = (r1d_G[0], r1d_G[1], 1.2)
def r1d_by(q): return (q[0] + r1d_P[0] - b10_P[0], q[1] + r1d_P[1] - b10_P[1], q[2])      # the points Purple looks at move with him
# A knee points where hip, foot and "forward" allow: with a foot wider than the hip (.072) and a low hip it falls INWARD and the legs knot. So the feet stay close to y .11.
# The right foot stands on one spot from the first to the last picture, the left one goes straight back under him
r1d_R = (.27, -.115, 0)
r1d_EL = [(-.6, .7, -.4), (-.9, .5, -.1)]
# ---- offer
r1d_HB = (-.05, .29, .055)          # Gold's supporting hand: near enough that the elbow stays bent when his body goes up
r1d_EG = [(-.25, 1., .15), (-.35, .55, -.8)]
def r1d_sitting(right, **k): return b11_sitting(right, **{**dict(hands=two(r1d_HB, right), el=r1d_EG), **k})
r1d_WAIT = add(b11_W, (.27, -.02, .25))      # here Purple's open hand waits, above and in front of Gold's fingers
r1d_PW = [(.34, r1d_WAIT), (.66, add(r1d_WAIT, (-.01, 0, -.012))), (.84, add(b11_W, b11_O)), (.92, add(b11_W, b11_O, (0, 0, -.025))), (1.12, add(b11_W, b11_O, (0, 0, -.02))), (1.45, add(b11_W, b11_O, (.035, -.03, .045))), (1.8, add(b11_W, b11_O, (.045, -.038, .055)))]
r1d_GW = [(.77, b11_W), (.84, b11_W), (.92, add(b11_W, (0, 0, -.025))), *b11_WK[2:]]
r1d_low = A.LOW.update({"r1d_sit1", "r1d_sit2", "r1d_tuck", "r1d_rise", "r1d_kp1", "r1d_kp2", "r1d_gsit", "r1d_reach", "r1d_take", "r1d_up"})
POSES = dict(
    r1d_sit1=P(hip=(-.07, 0, .14), lean=-.24, curl=.9, hands=two((.20, .13, .55), (-.36, -.28, .13)), feet=two((.40, .11, 0), r1d_R), nod=.16, brow=-.05, wide=.8, el=r1d_EL),
    r1d_sit2=P(hip=(-.07, 0, .145), lean=-.31, curl=.2, hands=two((.20, .13, .56), (-.36, -.28, .13)), feet=two((.40, .11, 0), r1d_R), nod=.0, brow=-.05, wide=.85, el=r1d_EL),
    r1d_tuck=P(hip=(.0, 0, .29), lean=.38, curl=.6, hands=two((.28, .13, .58), (-.08, -.30, .20)), feet=two((.10, .10, 0), r1d_R), toe=(.4, 0), nod=.0, brow=-.2, wide=.8, el=r1d_EL),
    r1d_rise=P(hip=(.01, 0, .43), lean=.46, curl=.4, hands=two((.24, .17, .54), (.36, -.14, .60)), feet=two((-.28, .11, .02), r1d_R), toe=(.9, 0), nod=-.15, brow=-.3, wide=.8, el=b10_EL),
    r1d_kp1=b10_kp(lean=.17, curl=.6, feet=two((-.42, .11, .02), r1d_R)), r1d_kp2=b10_kp(lean=.08, curl=.0, hip=(-.05, 0, .507), feet=two((-.42, .11, .02), r1d_R)),
    r1d_gsit=r1d_sitting((.22, -.20, .38), lean=.10, curl=.4),
    r1d_reach=r1d_sitting((.30, -.20, .66), lean=.13, curl=.4, brow=1.),
    r1d_take=r1d_sitting((.46, -.16, .86), lean=.18, curl=.2, brow=.55),
    r1d_up=r1d_sitting((.50, -.16, .90), hip=(-.02, 0, .165), lean=.22, curl=.1, brow=.3))
SHOTS = [
    sh(25.2, "both", "canyon", hold((-5.0, .22, 1.62), (1.0, .10, 1.13), 70, "the winner is small and alone, the two here are not"),
       dict(G=[(-.3, "b10_four2", *r1d_G), (0, "b10_four1", *r1d_G, .36), (.36, "b10_four2", *r1d_G, .34), (.70, "b10_kg1", *r1d_G, .50), (1.22, "b10_kg2", *r1d_G, .40)],
            P=[(-.2, "r1d_sit2", *r1d_P), (.05, "r1d_sit1", *r1d_P, .28), (.32, "r1d_tuck", *r1d_P, .30), (.60, "r1d_rise", *r1d_P, .30), (.88, "r1d_kp1", *r1d_P, .34), (1.30, "r1d_kp2", *r1d_P, .42)],
            B=[(-1, "run", 21.2, -.38, 0), (-.95, "run", *b10_WIN, 1.86), (1.0, "cheerjump", *b10_WIN)], R=[(-1, "run", 17.6, 1.0, 0), (-.95, "tired", 25.4, 1.0, 0, 2.5)]),
       gait=dict(B="run", R="run"), eyes=dict(G=[(.75, "B")], P=[(.95, r1d_GO), (1.15, r1d_by((1.2, -2., 1.4))), (1.28, r1d_by((2.6, -3., 1.4))), (1.42, r1d_by(b10_BACK))]), strut=[(0, 14)], strutgone=-9, fx=[b10_DUST], focus="G", fstop=14.),
    sh(32.4, "offer", "canyon", push((-2.35, -.10, .80), (1.90, -.07, .98), 46, "the hand from the memory comes back, this time from above", by=.17, t=(.25, 1.)),
       dict(G=[(0, "r1d_gsit", *b11_G), (.34, "r1d_reach", *b11_G, .22), (.56, "r1d_take", *b11_G, .22), (1.10, "r1d_up", *b11_G, .40)],
            P=[(-.2, "calmP", *b11_P), (.02, "b11_give", *b11_P, .36), (1.02, "b11_haul", *b11_P, .45)]),
       cling=dict(P=held("L", r1d_PW, .34, 9), G=held("R", r1d_GW, .77)),
       fingers=[dict(WRAP("P", "L", "G", "R", [(0, .25), (.30, .08), (.72, .12), (.84, .75), (.92, 1)]), free=[(0, 1), (.74, 1), (.88, 0)]), dict(WRAP("G", "R", "P", "L", [(0, .35), (.45, .08), (.76, .12), (.88, .75), (.97, 1)]), free=[(0, 1), (.78, 1), (.92, 0)])],
       eyes=dict(G=[(0, "P"), (.20, r1d_WAIT), (1.0, "P")], P=[(0, (1.50, .30, .85))]), wind=(-.50, .42), strut=[(0, 14)], strutgone=-9, focus=b11_W, fstop=5., fx=[DRIFT]),
]
