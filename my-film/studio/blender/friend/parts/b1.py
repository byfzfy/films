"""Part b1: the scenes gust, shoulder, lean. Everything in ../shots.py can be used here as it is. New names begin with b1_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# ---- two rhythms: Patience takes slow even steps, Motivation quick ones. (second he sets off, how long the way takes)
b1_SLOW, b1_QUICK = (-.75, 3.20), (-.50, 2.75)
def b1_way(nm, x, y, w): return [(w[0] - .1, nm, x, round(y - V * w[0], 4), -90), (w[0], nm, x, round(y - V * (w[0] + w[1]), 4), -90, w[1])]
def b1_play(nm, w, f, dur=1.8):
    """f(second of the scene) -> pose, laid under the walk w so that second 0 is the first picture"""
    o = 12 - w[0] - w[1] + .1
    MINE[nm] = ("loop", 12., [(0, f(-.6), "l")] + [(round(o + i / 30, 4), f(i / 30), "l") for i in range(-18, int(dur * 30) + 8)] + [(12., f(-.6), "l")])
def b1_keys(K, t):
    """K = [(second, pose, ease), ...]"""
    if t <= K[0][0]: return dict(K[0][1])
    for a, b in zip(K, K[1:]):
        if t < b[0]: return A.mixp(a[1], b[1], A.EASE[b[2]]((t - a[0]) / (b[0] - a[0])))
    return dict(K[-1][1])
def b1_plus(p, hz=0., L=(0, 0, 0), R=(0, 0, 0), **k):
    """small movement on top of a pose"""
    q = dict(p, **{n: p[n] + v for n, v in k.items()}); q["hip"] = (p["hip"][0], p["hip"][1], p["hip"][2] + hz); q["hands"] = [tuple(a + b for a, b in zip(h, d)) for h, d in zip(p["hands"], (L, R))]; return q
def b1_arm(t): return math.cos(2 * math.pi * (t - .115) / .993)      # his free right arm goes forward with the left leg
b1_G = (.24, .20, 1.22)      # the hand on the umbrella (um= places it)

# ---- gust. The wind has it already, it drags him along (.42), he sinks into the knees (.62), hauls with his whole weight (1.12) and it sits over the friend on the beat (1.35)
b1_torn = A.P(hip=(.02, -.02, .895), lean=.12, side=.05, tilt=.14, nod=-.10, hands=two(b1_G, (-.06, -.25, .94)))
b1_far = A.P(hip=(.04, .02, .885), lean=.16, side=.19, tilt=.20, nod=-.14, hands=two(b1_G, (-.10, -.36, 1.14)))
b1_sink = A.P(hip=(-.03, -.03, .850), lean=.12, side=.02, curl=.4, hands=two(b1_G, (.06, -.27, .94)))
b1_haul = A.P(hip=(-.06, -.04, .865), lean=.02, side=-.13, tilt=-.10, curl=.2, hands=two(b1_G, (.28, -.23, 1.00)))
b1_there = A.P(hip=(.0, -.01, .880), lean=.14, side=-.03, curl=.6, hands=two(b1_G, (.16, -.22, .84)))
b1_going = A.P(lean=.07, curl=.3, hands=two(b1_G, (.04, -.20, .77)))
def b1_f_gust(t):
    p = b1_keys([(0, b1_torn, "s"), (.42, b1_far, "o"), (.62, b1_sink, "s"), (1.08, b1_haul, "s"), (1.36, b1_there, "i"), (1.75, b1_going, "s")], t); w = ss((t - 1.36) / .4); q = 1 - ss((t - .55) / .3)
    return b1_plus(p, R=(.10 * b1_arm(t) * w, 0, .03 * math.sin(t * 19) * q), side=.02 * math.sin(t * 17) * q)
# the one beside him has the time of his life: thrown back, then bent double, back up again
b1_ho = A.P(hip=(-.04, .01, .905), lean=-.20, curl=-.35, nod=-.46, tilt=.10, side=.05, hands=two((.14, .40, 1.16), (.25, -.05, 1.03)))
b1_hee = A.P(hip=(-.06, 0, .875), lean=.26, curl=.9, nod=.12, hands=two((.24, .22, .92), (.26, -.04, .99)))
def b1_f_laugh(t):
    h = abs(math.sin(math.pi * t / .225)); return b1_plus(b1_keys([(0, b1_ho, "s"), (.62, b1_ho, "l"), (.98, b1_hee, "s"), (1.28, b1_hee, "l"), (1.70, b1_ho, "s")], t), hz=-.018 * h, L=(0, .02 * h, .06 * h), R=(0, 0, .04 * h), curl=.34 * h, lean=.05 * h, nod=.08 * h)

# ---- shoulder. A cold gush: the shoulder pulls up and in. Then he straightens and pushes the umbrella still farther away from himself
b1_down = A.P(lean=.06, curl=.3, side=.0, hands=two(b1_G, (.04, -.21, .75)))
b1_cold = A.P(hip=(0, .02, .900), lean=.12, curl=1.0, side=.07, tilt=.10, nod=.14, hands=two(b1_G, (.10, -.23, .82)))
b1_more = A.P(hip=(0, .02, .920), lean=.05, curl=.05, side=.09, tilt=.12, nod=-.08, hands=two(b1_G, (.03, -.22, .75)))
def b1_f_cold(t): return b1_plus(b1_keys([(.20, b1_down, "s"), (.45, b1_cold, "o"), (.72, b1_cold, "l"), (1.25, b1_more, "s")], t), R=(.07 * b1_arm(t), 0, .02 * abs(b1_arm(t))), side=.012 * math.sin(t * 40) * ss((t - .40) / .1) * (1 - ss((t - .70) / .15)))

# ---- lean. He looks after the umbrella, the other one tells with both arms and his whole back, one gesture on every beat
b1_after = A.P(lean=.06, curl=.25, side=.07, tilt=.10, nod=-.10, hands=two(b1_G, (.03, -.20, .77)))
def b1_f_after(t): return b1_plus(b1_keys([(.35, b1_going, "s"), (.90, b1_after, "s"), (1.30, b1_after, "l"), (1.75, b1_going, "s")], t), R=(.11 * b1_arm(t), 0, .03 * abs(b1_arm(t))))
def b1_two(l, r): return dict(hands=two(l, r), el=[A.elbow(l), (-.30, .05, -.95)])      # his inner elbow stays close to him: beside it is the handle
b1_wide = A.P(lean=-.05, curl=-.3, side=.05, tilt=.06, **b1_two((.24, .42, 1.34), (.36, -.12, 1.14)))
b1_huge = A.P(hip=(0, 0, .930), lean=-.13, curl=-.5, nod=-.22, side=.02, **b1_two((.30, .40, 1.60), (.36, -.06, 1.44)))
b1_then = A.P(hip=(-.02, 0, .890), lean=.17, curl=.4, nod=.05, tw=.15, **b1_two((.50, .22, 1.16), (.40, -.12, 1.02)))
b1_this = A.P(lean=.02, side=-.05, tilt=-.10, **b1_two((.32, .38, 1.06), (.40, -.10, 1.26)))
def b1_f_tell(t):
    b = abs(math.sin(math.pi * (t - .25) / .4216)); return b1_plus(b1_keys([(0, b1_wide, "s"), (.36, b1_huge, "b"), (.56, b1_huge, "l"), (.88, b1_then, "i"), (1.02, b1_then, "l"), (1.34, b1_this, "s"), (1.44, b1_this, "l"), (1.80, b1_wide, "s")], t), L=(0, 0, .03 * b), R=(0, 0, .025 * b), curl=-.15 * b)
b1_ready = [b1_play(*b1_q) for b1_q in (("b1_gust", b1_SLOW, b1_f_gust), ("b1_laugh", b1_QUICK, b1_f_laugh), ("b1_cold", b1_SLOW, b1_f_cold), ("b1_after", b1_SLOW, b1_f_after), ("b1_tell", b1_QUICK, b1_f_tell))]

SHOTS = [
    sh(0., "gust", "eve1", along("the first look is the fight for the umbrella, we walk with them", *FRONT, hand=.4), dict(P=b1_way("b1_gust", PX - .02, 17., b1_SLOW), M=b1_way("b1_laugh", MX - .02, 17.15, b1_QUICK)),
       um=umP([(0, .38, -.27, 1.54, .64, .12), (.36, .52, -.30, 1.62, .88, .15), (.62, .45, -.27, 1.52, .82, .13), (1.12, .26, -.16, 1.28, .14, .03), (1.35, .33, -.13, 1.23, .37, .03), (1.70, *UP)], gust=[(0, 1.), (.62, 1.), (1.12, .20), (1.38, 0.)]),
       wash=dict(P=.05), run=dict(P=1.6), street=st(.5), rain=dict(n=560, slant=[(0, .55), (.62, .55), (1.4, .16)]), eyes=dict(P=[(0, (.8, 15.6, 2.2)), (1.15, "M")]), hit=[1.35], hitk=.4),
    sh(bar(1), "shoulder", "eve1", SIDE("down his bare arm, there runs the price of this umbrella", -1), dict(P=b1_way("b1_cold", PX, 14.93, b1_SLOW), M=b1_way("b1_tell", MX, 14.95, b1_QUICK)),
       um=umP([(.75, .31, -.15, 1.20, .24, .0), (1.30, .37, -.15, 1.22, .40, .0)]), wash=dict(P=.05), run=dict(P=1.5), street=st(.5), eyes=dict(P=[(0, "M")])),
    sh(bar(2), "lean", "eve1", WIDE_("a still picture lets the viewer find the lean alone"), dict(P=b1_way("b1_after", PX, 12.86, b1_SLOW), M=b1_way("b1_tell", MX, 12.80, b1_QUICK)),
       um=umP([(.35, *UP), (1.0, .37, -.13, 1.26, .40, .03)]), wash=dict(P=.05), run=dict(P=1.), street=st(.6), eyes=dict(P=[(0, "M"), (.35, (.3, 9., 2.3)), (1.1, "M")])),
]
