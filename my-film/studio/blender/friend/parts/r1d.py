"""Part r1d: the scenes grey, flood, middle. Everything in ../shots.py can be used here as it is. New names begin with r1d_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# grey: he lifts the grey hand a little and looks at it while the camera comes round to it, then back to his friend. Starts and ends in b5_give
r1d_palm = A.Q(b5_give, hip=(-.01, 0, .900), lean=.09, curl=.65, side=-.05, hands=two(b5_G, (.33, -.25, 1.10)))
r1d_sink = A.Q(b5_give, hip=(.01, .01, .893), lean=.17, curl=.95, side=.02, hands=two(b5_G, (.12, -.22, .82)))
def r1d_f_give(t):
    p = b5_keys([(.10, b5_give, "s"), (.62, r1d_palm, "s"), (.92, r1d_palm, "l"), (1.38, r1d_sink, "s"), (1.80, b5_give, "s")], t); w = ss((t - .55) / .15) * (1 - ss((t - 1.0) / .2)); h = p["hands"]
    return dict(p, hands=[h[0], (h[1][0], h[1][1], h[1][2] + .012 * math.sin(t * 38) * w)])   # the cold hand trembles
# flood: he breathes out, and when his friend sets off he steps back and makes room under the umbrella. That is where the scene middle finds him
r1d_room = A.Q(b6_give, hip=(-.02, 0, .905), lean=.04, side=.05, curl=.25, hands=two(b6_G, (.14, -.24, .84)))
r1d_ready = [b5_still("r1d_give", r1d_f_give, 1.8), b6_still("r1d_wait", [(0, b6_give, "s"), (.36, b6_low, "s"), (.80, b6_lift, "s"), (1.9, b6_give, "s")], 1.9), b6_still("r1d_back", [(0, b6_lift, "s"), (.40, r1d_room, "s"), (.95, b6_give, "s")], 1.)]
SHOTS = [
    sh(bestdrop(), "grey", "porch", without=("rail",), cam=b5_round("round him, from the friend he knew to the half he never looked at", 150, 36, (2.05, 1.80), (1.08, 1.02), (.22, .10), 26, t=(0., .94)), act=dict(P=[(0, "r1d_give", *DP, 0)]),
       um=umP([(0, .56, .14, 1.44, .34, 0.), (.65, .56, .14, 1.45, .33, 0.), (1.35, .56, .14, 1.415, .37, 0.), (1.8, .56, .14, 1.44, .34, 0.)]), wash=dict(P=1.1), run=dict(P=[(0, .7), (1.6, .4)]), street=dict(blue=1., gut=1., pool=1., front=0.), rain=dict(n=520, slant=.10), eyes=dict(P=[(0, (2.33, 0., 1.9)), (.34, (.38, -.27, 1.02)), (1.08, (2.33, 0., 1.9))])),
    sh(bar(13), "flood", "porch", crane((1.44, -2.98, 2.48), (.95, 3., .95), ((.75, -3.3, 4.9), (.15, 5.5, 0.)), 24, "up over the street: this is how long it has been going on"), dict(P=[(0, "r1d_wait", *DP, 0), (.86, "r1d_back", -.27, 0., -12, .55)], M=[(0, "b6_see", *DM, 180), (.85, "stand", .86, 0., 180, 1.35)]),
       um=umP([(0, .56, .14, 1.44, .34, 0.), (.85, .56, .13, 1.43, .35, 0.), (1.50, .48, .10, 1.55, .20, 0.)]), wash=dict(P=1.1), run=dict(P=.4), street=dict(blue=1., gut=1., pool=1., pud=1., wide=1.5, front=0.), rain=dict(n=460, slant=.10),
       eyes=dict(M=[(0, (.05, 0., 1.5)), (.12, (.1, .6, .0)), (.30, (-.7, 5., .0)), (.80, "P")], P=[(0, (2.33, 0., 1.9)), (.95, "M")])),
    sh(bar(14), "middle", "porch", hold((0., -3.1, 1.28), (0., 0., 1.22), 38, "still like a scale: in the middle it covers neither of them"), dict(P=[(0, "b6_let", *MIDP, -72)], M=[(-.7, "stand", 1.35, .05, 180), (-.7, "stand", *MIDM, -108, 1.25), (.58, "b6_hold", *MIDM, -108, .22)]),
       um=dict(by=None, hands={"P": ("L", -.02), "M": ("R", .13, [(.80, 0.), (.95, .51)])}, k=[(0, MIDG[0] - .05, *MIDG[1:], .34, 0.), (.90, MIDG[0] - .05, *MIDG[1:], .27, 0.), (1.33, *MIDG, -.035, 0.), (1.58, *MIDG, 0., 0.)]), cling=dict(M=[(.90, 9., "R", (.012, -.192, 1.375))]),
       wash=dict(P=1.1, M=.03), run=dict(P=.5, M=[(1.2, 0.), (1.7, .5)]), street=dict(blue=1., gut=1., pud=1., front=.4, pool=[(.15, 1.), (1.65, 0.)], wide=[(0, 1.5), (1.65, 1.)]), rain=dict(n=620, slant=.0), eyes=dict(P=[(0, "M"), (.95, (0., -.4, 2.1)), (1.40, "M")], M=[(0, "P"), (.62, (0., -.3, 1.5)), (1.0, (.0, -.4, 2.2)), (1.42, "P")])),
]
