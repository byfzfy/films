"""Part b6: the scenes flood, middle, drops. Everything in ../shots.py can be used here as it is. New names begin with b6_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
def b6_keys(K, t):
    """K = [(second, pose, ease), ...]"""
    if t <= K[0][0]: return dict(K[0][1])
    for a, b in zip(K, K[1:]):
        if t < b[0]: return A.mixp(a[1], b[1], A.EASE[b[2]]((t - a[0]) / (b[0] - a[0])))
    return dict(K[-1][1])
def b6_still(nm, K, dur):
    """a movement of somebody who stands, seconds counted from its key"""
    MINE[nm] = ("loop", 12., [(i / 30, b6_keys(K, i / 30), "l") for i in range(int(dur * 30) + 8)] + [(11.4, b6_keys(K, 0.), "l"), (12., b6_keys(K, 0.), "l")])

# ---- flood. He stands as he stopped in `around`; the head goes along the water, the shoulders follow, then he straightens and goes down to him
b6_heavy = A.P(hip=(-.01, 0, .908), lean=.05, curl=.55, nod=.18, hands=two((.07, .19, .77), (.07, -.19, .77)))
b6_follow = A.P(hip=(.0, -.02, .915), lean=.07, tw=-.38, curl=.25, side=-.04, hands=two((.12, .19, .80), (.03, -.22, .80)))
b6_go = A.P(hip=(.01, 0, .905), lean=.12, curl=.2, hands=two((.08, .20, .79), (.08, -.20, .79)))
b6_G = (.52, .14, 1.44)
b6_FT = dict(feet=two((.16, .10, 0), (-.18, -.10, 0)), toe=(0, .25))
b6_give = A.P(hip=(.03, 0, .915), lean=.15, curl=.05, hands=two(b6_G, (.06, -.20, .79)), **b6_FT)
b6_low = A.P(hip=(.02, 0, .903), lean=.17, curl=.60, nod=.05, hands=two(b6_G, (.08, -.19, .77)), **b6_FT)
b6_lift = A.P(hip=(.04, 0, .922), lean=.10, curl=-.1, hands=two(b6_G, (.04, -.21, .80)), **b6_FT)

# ---- middle. His hand comes up in front of his chest, closes on the stick on the second beat, and he sets the umbrella straight. Then the rain finds his shoulder too
b6_HANG, b6_UPG = (.05, -.20, .77), (.24, .20, 1.22)
b6_E = [(-.95, .25, -.3), (0., -4., -3.)]
b6_free = A.P(lean=.05, hands=two((.05, .19, .79), (.12, -.22, .92)))
b6_rise = A.P(hip=(.01, -.02, .915), lean=.10, side=-.05, curl=.2, hands=two((.05, .20, .79), (.33, -.27, 1.26)), el=b6_E)
b6_grab = A.P(hip=(.01, -.03, .910), lean=.12, side=-.07, tilt=-.05, curl=.2, hands=two((.04, .21, .79), (.27, -.33, 1.44)), el=b6_E)
b6_pull = A.P(hip=(-.01, .03, .905), lean=.04, side=.05, curl=.0, hands=two((.05, .22, .80), (.27, -.33, 1.44)), el=b6_E)
b6_wet = A.P(hip=(0, .0, .900), lean=.09, curl=.65, tilt=.06, hands=two((.10, .18, .80), (.27, -.33, 1.44)), el=b6_E)
b6_m = A.P(lean=.08, curl=.2, hands=two((.05, .19, .78), (.27, -.33, 1.44)), el=b6_E)      # as he stands at the beginning of `knew`
b6_p_over = A.P(hip=(0, .04, .912), lean=.06, side=.09, curl=.35, hands=two(b6_UPG, b6_HANG))
b6_p_give = A.P(hip=(0, -.01, .905), lean=.02, side=-.02, curl=.25, hands=two(b6_UPG, b6_HANG))
b6_p_up = A.P(lean=.03, curl=.1, hands=two(b6_UPG, b6_HANG))
b6_ready = [b6_still(*b6_q) for b6_q in (
    ("b6_see", [(0, b6_heavy, "s"), (.55, b6_follow, "s"), (.80, b6_go, "s")], 1.8),
    ("b6_wait", [(0, b6_give, "s"), (.50, b6_low, "s"), (1.25, b6_lift, "s"), (1.9, b6_give, "s")], 1.9),
    ("b6_hold", [(0, b6_free, "s"), (.17, b6_rise, "s"), (.32, b6_grab, "s"), (.42, b6_grab, "l"), (.77, b6_pull, "s"), (.98, b6_wet, "s"), (1.22, b6_m, "s")], 1.4),
    ("b6_let", [(0, b6_p_over, "s"), (.92, b6_p_over, "l"), (1.33, b6_p_give, "s"), (1.7, b6_p_up, "s")], 1.9))]

SHOTS = [
    sh(bar(13), "flood", "porch", crane((1.44, -2.98, 2.48), (.95, 3., .95), ((.75, -3.3, 4.9), (.15, 5.5, 0.)), 24, "up over the street: this is how long it has been going on"), dict(P=[(0, "b6_wait", *DP, 0)], M=[(0, "b6_see", *DM, 180), (.85, "stand", .95, 0., 180, 1.35)]),
       um=umP([(0, .56, .14, 1.44, .34, 0.), (.85, .56, .13, 1.43, .35, 0.), (1.50, .48, .10, 1.55, .20, 0.)]), wash=dict(P=1.1), run=dict(P=.4), street=dict(blue=1., gut=1., pool=1., pud=1., wide=1.5, front=0.), rain=dict(n=460, slant=.10),
       eyes=dict(M=[(0, (.05, 0., 1.5)), (.12, (.1, .6, .0)), (.30, (-.7, 5., .0)), (.80, "P")], P=[(0, (2.33, 0., 1.9)), (.95, "M")])),   # he looks at him, at the water, along the water, and back
    sh(bar(14), "middle", "porch", hold((0., -3.1, 1.28), (0., 0., 1.22), 38, "still like a scale: in the middle it covers neither of them"), dict(P=[(0, "b6_let", *MIDP, -72)], M=[(-.7, "stand", 1.35, .05, 180), (-.7, "stand", *MIDM, -108, 1.25), (.58, "b6_hold", *MIDM, -108, .22)]),
       um=dict(by=None, hands={"P": ("L", -.02), "M": ("R", .13, [(.80, 0.), (.95, .51)])}, k=[(0, MIDG[0] - .05, *MIDG[1:], .34, 0.), (.90, MIDG[0] - .05, *MIDG[1:], .27, 0.), (1.33, *MIDG, -.035, 0.), (1.58, *MIDG, 0., 0.)]), cling=dict(M=[(.90, 9., "R", (.012, -.192, 1.375))]),
       wash=dict(P=1.1, M=.03), run=dict(P=.5, M=[(1.2, 0.), (1.7, .5)]), street=dict(blue=1., gut=1., pud=1., front=.4), rain=dict(n=620, slant=.0), eyes=dict(P=[(0, "M"), (.95, (0., -.4, 2.1)), (1.40, "M")], M=[(0, "P"), (.62, (0., -.3, 1.5)), (1.0, (.0, -.4, 2.2)), (1.42, "P")])),
    sh(bar(15), "drops", "porch", hold((0., -1.52, .58), (0., -.24, .10), 35, "two drops side by side say it without a word"), dict(P=[(0, "b6_let", *MIDP, -72)], M=[(0, "m_take", *MIDM, -108)]), wash=dict(P=1.1, M=.03), street=dict(blue=.5, gut=1., front=.4), rain=dict(n=260, slant=.0), bead=[(.20, (-.18, -.43), "blue"), (.45, (.155, -.40), "yel")]),   # the umbrella is above the picture and left out, its pale drops would hide the two that count
]
