"""Part r3c: the scenes gold, looks, offer. Everything in ../shots.py can be used here as it is. New names begin with r3c_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# gold: the hands rest on his thighs below the picture, head and shoulders do the acting
r3c_H = two((.18, .14, .53), (.18, -.14, .53))
r3c_EL = [(-.8, .45, -.4)] * 2
def r3c_g(**k): return b10_kg(**{**dict(hands=r3c_H, el=r3c_EL), **k})
# looks: arms stay on the knee, only the head and a little of the chest turn (a big twist tears the outline at the armpit)
r3c_EP = [(-.75, .50, -.45)] * 2
def r3c_p(**k): return b10_kp(**{**dict(hands=two((.14, .19, .56), (.32, -.15, .62)), el=r3c_EP), **k})
# offer: Gold still kneels as in "gold". Purple leans back with a straight arm, Gold comes onto one foot
r3c_W = add(b11_W, (0, 0, .10))
r3c_WAIT = add(r3c_W, (.24, -.02, .22))
r3c_UP = [(1.08, (0, 0, -.02)), (1.30, (.05, -.04, .07)), (1.55, (.145, -.122, .19)), (1.8, (.19, -.158, .235))]
r3c_PW = [(.34, r3c_WAIT), (.66, add(r3c_WAIT, (-.01, 0, -.012))), (.84, add(r3c_W, b11_O)), (.92, add(r3c_W, b11_O, (0, 0, -.025)))] + [(t, add(r3c_W, b11_O, d)) for t, d in r3c_UP]
r3c_GW = [(.77, r3c_W), (.84, r3c_W), (.92, add(r3c_W, (0, 0, -.025)))] + [(t, add(r3c_W, d)) for t, d in r3c_UP]
r3c_EO = [(-.6, .6, -.4), (-.35, .55, -.8)]
def r3c_k(right, **k): return b10_kg(**{**dict(hands=two((.18, .15, .53), right), el=r3c_EO, nod=-.10), **k})
POSES = dict(
    r3c_g1=r3c_g(lean=.24, curl=.9), r3c_g0=r3c_g(lean=.12, curl=.1, nod=-.08, hip=(-.10, 0, .478)),
    r3c_ask=r3c_g(lean=.17, curl=-.1, tilt=.08, tw=.06, brow=1.2, wide=1.2),
    r3c_ask2=r3c_g(lean=.29, curl=.5, tilt=.15, nod=.06, brow=1.35, wide=1.2),
    r3c_lost=r3c_g(lean=.15, curl=.7, tilt=.20, nod=-.05, brow=1.35, wide=1.3),
    r3c_kp1=r3c_p(lean=.17, curl=.6),
    r3c_in=r3c_p(hip=(-.05, 0, .515), lean=.03, curl=-.4),
    r3c_over=r3c_p(hip=(-.04, -.01, .505), lean=.05, tw=.20, yaw=.45, wide=1.1),
    r3c_over2=r3c_p(hip=(-.04, -.01, .495), lean=.11, curl=.5, tw=.22, yaw=.45, tilt=.05, wide=.9),
    r3c_let=r3c_p(lean=.16, curl=.7, nod=.12, wide=.85),
    r3c_kneel=r3c_k((.20, -.16, .54), lean=.14, curl=.4, brow=1.),
    r3c_reach=r3c_k((.32, -.18, .78), lean=.18, curl=.3, brow=1.),
    r3c_take=r3c_k((.46, -.16, .96), lean=.27, curl=.1, brow=.5),
    r3c_step=r3c_k((.48, -.16, .98), hip=(-.04, 0, .47), lean=.36, curl=.2, feet=two((.24, .13, 0), (-.44, -.11, .03)), toe=(0, 1.2), hands=two((.26, .16, .52), (.48, -.16, .98)), brow=.3),
    r3c_rise=r3c_k((.57, -.15, 1.27), hip=(.02, 0, .50), lean=.24, curl=-.2, feet=two((.24, .13, 0), (-.40, -.11, .03)), toe=(0, 1.2), hands=two((.28, .16, .55), (.57, -.15, 1.27)), brow=.1),
    r3c_haul=b11_giving(hip=(-.19, 0, .77), lean=-.19, curl=.2, hands=two((.34, .16, 1.25), (-.30, -.30, .88)), nod=.22, brow=-.4, wide=.85))
r3c_low = A.LOW.update({"r3c_g0", "r3c_g1", "r3c_ask", "r3c_ask2", "r3c_lost", "r3c_kp1", "r3c_in", "r3c_over", "r3c_over2", "r3c_let", "r3c_kneel", "r3c_reach", "r3c_take", "r3c_step", "r3c_rise"})
SHOTS = [
    sh(27.0, "gold", "canyon", push((2.35, -1.30, 1.24), (b10_G[0] + .03, b10_G[1] + .02, 1.17), 58, "he does not understand why anybody would do this", by=.14, t=(.15, 1.)),
       dict(G=[(-.3, "r3c_g0", *b10_G), (0, "r3c_g1", *b10_G, .34), (.34, "r3c_ask", *b10_G, .34), (.82, "r3c_ask2", *b10_G, .30), (1.22, "r3c_lost", *b10_G, .42)]), wind=(-.35, .05),   # the ends of the scarf stay on his back, as in "both"
       eyes=dict(G=[(0, (28, 0, 1.6)), (.26, (4, -.8, 1.3)), (.36, b10_PO)]), strut=[(0, 14)], strutgone=-9, focus="G", fstop=3.2, fx=[DRIFT]),
    sh(28.8, "looks", "canyon", hold((.35, -1.08, 1.18), (2.24, -.725, 1.20), 45, "the gold is still there behind him and he lets it be"),
       dict(P=[(-.3, "r3c_kp1", *b10_P), (0, "r3c_in", *b10_P, .28), (.28, "r3c_over", *b10_P, .40), (.74, "r3c_over2", *b10_P, .36), (1.14, "r3c_let", *b10_P, .46)], B=r2c_BLUE, R=r2c_RED),
       eyes=dict(P=[(0, b10_GO), (.30, (1.0, -.85, 1.25)), (.40, (1.4, -1.9, 1.3)), (.52, b10_BACK), (1.12, (1.4, -1.9, 1.3)), (1.22, (1.0, -.85, 1.2)), (1.32, b10_GO)]), wind=(6.0, 1.2), strut=[(0, 14)], strutgone=-9, focus="P", fstop=5., fx=[DRIFT]),
    sh(32.4, "offer", "canyon", push((-2.35, -.10, .80), (1.90, -.07, .98), 46, "the hand from the memory comes back, this time from above", by=.17, t=(.25, 1.)),
       dict(G=[(0, "r3c_kneel", *b11_G), (.34, "r3c_reach", *b11_G, .22), (.56, "r3c_take", *b11_G, .22), (1.0, "r3c_step", *b11_G, .30), (1.30, "r3c_rise", 1.58, .22, -40, .44)],
            P=[(-.2, "calmP", *b11_P), (.02, "b11_give", *b11_P, .36), (1.04, "r3c_haul", *b11_P, .56)], B=r2c_BLUE, R=[(-1, "tired", *r2c_RED[1][2:5])]),
       cling=dict(P=held("L", r3c_PW, .34, 9), G=held("R", r3c_GW, .77)),
       fingers=[dict(WRAP("P", "L", "G", "R", [(0, .45), (.72, .40), (.84, .75), (.92, 1)]), free=[(0, 1), (.74, 1), (.88, 0)]), dict(WRAP("G", "R", "P", "L", [(0, .45), (.76, .40), (.88, .75), (.97, 1)]), free=[(0, 1), (.78, 1), (.92, 0)])],
       eyes=dict(G=[(0, "P"), (.20, r3c_WAIT), (1.0, "P")], P=[(0, (1.50, .30, 1.1))]), wind=(-.50, .42), strut=[(0, 14)], strutgone=-9, focus=r3c_W, fstop=5., fx=[DRIFT]),
]
