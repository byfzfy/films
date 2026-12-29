"""Part b7: the scenes knew, take, nextday. Everything in ../shots.py can be used here as it is. New names begin with b7_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
def b7_keys(K, t):
    """K = [(second, pose, ease), ...]"""
    if t <= K[0][0]: return dict(K[0][1])
    for a, b in zip(K, K[1:]):
        if t < b[0]: return A.mixp(a[1], b[1], A.EASE[b[2]]((t - a[0]) / (b[0] - a[0])))
    return dict(K[-1][1])
def b7_plus(p, hz=0., L=(0, 0, 0), R=(0, 0, 0), **k):
    q = dict(p, **{n: p[n] + v for n, v in k.items()}); q["hip"] = (p["hip"][0], p["hip"][1], p["hip"][2] + hz); q["hands"] = [tuple(a + b for a, b in zip(h, d)) for h, d in zip(p["hands"], (L, R))]; return q
def b7_still(nm, f, dur):
    """f(second) -> pose of somebody who stands: key (0, nm, x, y, degrees)"""
    MINE[nm] = ("loop", 12., [(i / 30, f(i / 30), "l") for i in range(int(dur * 30) + 8)] + [(11.4, f(-.6), "l"), (12., f(0.), "l")])
b7_SLOW, b7_QUICK = (-.75, 3.20), (-.50, 2.75)      # the same steps as in the scene lean: these two pictures are a pair
def b7_way(nm, x, y, w): return [(w[0] - .1, nm, x, round(y - V * w[0], 4), -90), (w[0], nm, x, round(y - V * (w[0] + w[1]), 4), -90, w[1])]
def b7_play(nm, w, f, dur=1.8):
    """f(second of the scene) -> pose, laid under the walk w"""
    o = 12 - w[0] - w[1] + .1
    MINE[nm] = ("loop", 12., [(0, f(-.6), "l")] + [(round(o + i / 30, 4), f(i / 30), "l") for i in range(-18, int(dur * 30) + 8)] + [(12., f(-.6), "l")])
def b7_arm(t): return math.cos(2 * math.pi * (t - .115) / .993)

# ---- both hands on the handle. His elbow hangs down in front of his own chest: the hand is put there by cling=, um= only keeps the stick in it (weight .51)
b7_G, b7_HANG = (.24, .20, 1.22), (.05, -.20, .77)
b7_E = [(-.95, .25, -.3), (0., -4., -3.)]
b7_AT = (.012, -.192, 1.325)
def b7_grip(dx=0., dz=0.): return (b7_AT[0] + dx, b7_AT[1], b7_AT[2] + dz)
b7_m = A.P(lean=.08, curl=.2, hands=two((.05, .19, .78), (.27, -.33, 1.44)), el=b7_E)
b7_m_sorry = A.P(hip=(0, -.02, .915), lean=.13, curl=.55, side=-.05, tilt=-.08, hands=two((.07, .18, .77), (.27, -.33, 1.44)), el=b7_E)
b7_m_firm = A.P(hip=(-.02, .0, .905), lean=.05, curl=.05, hands=two((.06, .20, .80), (.27, -.33, 1.44)), el=b7_E)
b7_m_push = A.P(hip=(.01, -.05, .905), lean=.10, side=-.10, tilt=-.08, curl=.15, hands=two((.02, .22, .80), (.27, -.33, 1.44)), el=b7_E)

# ---- knew. One breath in, then the head sinks and the shoulders with it
b7_p_up = A.P(lean=.03, curl=.1, hands=two(b7_G, b7_HANG))
b7_p_in = A.P(hip=(0, 0, .930), lean=.0, curl=-.2, nod=-.08, hands=two(b7_G, (.04, -.21, .78)))
b7_p_low = A.P(hip=(-.05, 0, .895), lean=.34, curl=1.15, nod=.55, hands=two(b7_G, (.12, -.18, .74)))
def b7_f_low(t): return b7_plus(b7_keys([(0, b7_p_up, "s"), (.16, b7_p_in, "s"), (.62, b7_p_low, "s"), (.95, b7_plus(b7_p_low, hz=-.008, curl=.12), "s")], t))
def b7_f_sorry(t): return b7_keys([(.25, b7_m, "s"), (.85, b7_m_sorry, "s")], t)

# ---- take. He slides down and closes his hand on the beat (.45); the friend holds on a moment longer, opens (.80 to 1.10), the hand waits beside the handle and sinks. Then the umbrella goes over
b7_p_hold = A.P(hip=(-.02, 0, .910), lean=.14, curl=.6, nod=.10, hands=two(b7_G, b7_HANG))
b7_p_bowed = A.P(hip=(-.04, 0, .900), lean=.27, curl=1., nod=.40, hands=two(b7_G, b7_HANG))      # as he stood at the end of knew
b7_p_open = A.P(hip=(-.01, 0, .915), lean=.10, curl=.35, hands=two((.27, .17, 1.17), b7_HANG), el=[(-.5, -.15, -1.), (-.95, .25, -.3)])
b7_p_sink = A.P(hip=(0, .01, .920), lean=.04, curl=.10, hands=two((.14, .22, .88), b7_HANG), el=[(-1., .1, -1.), (-.95, .25, -.3)])
def b7_f_letgo(t): return b7_plus(b7_keys([(0, b7_p_bowed, "s"), (.44, b7_p_hold, "s"), (.55, b7_plus(b7_p_hold, hz=-.006, curl=.15), "o"), (1.05, b7_p_open, "s"), (1.25, b7_p_open, "l"), (1.85, b7_p_sink, "s")], t), curl=-.06 * math.sin(t * 2.7))
def b7_f_take(t): return b7_keys([(.18, b7_m, "s"), (.46, b7_m_firm, "o"), (.95, b7_m_firm, "l"), (1.10, b7_plus(b7_m_firm, side=.03), "s"), (1.85, b7_m_push, "s")], t)
b7_CL = [(-1., 3., "R", b7_grip(0., .050)), (.36, 3., "R", b7_grip())] + [(1.15 + .07 * i, 3., "R", b7_grip(-.045 * ss((i + 1) / 11), -.005 * i / 11)) for i in range(11)]

# ---- nextday. Patience still walks bent, as in every rain; nothing hits him any more: he straightens and holds his grey hand out a moment. The other one brings the umbrella over with his whole side
b7_bent = A.P(hip=(-.01, 0, .915), lean=.13, curl=.75, nod=.12, hands=two((.05, .19, .78), (.06, -.19, .78)))
b7_dry = A.P(hip=(0, 0, .925), lean=.02, curl=.05, nod=-.06, tilt=.08, hands=two((.05, .20, .79), (.24, -.45, 1.08)), el=[(-.95, .25, -.3), (-.3, .2, -1.)])
b7_free = A.P(lean=.02, curl=.1, hands=two((.05, .20, .79), (.06, -.20, .79)))
def b7_f_dry(t): w = 1 - ss((t - .55) / .3) * (1 - ss((t - 1.35) / .35)); return b7_plus(b7_keys([(.45, b7_bent, "s"), (.95, b7_dry, "s"), (1.22, b7_dry, "l"), (1.70, b7_free, "s")], t), L=(-.09 * b7_arm(t), 0, .02 * abs(b7_arm(t))), R=(.09 * b7_arm(t) * w, 0, .02 * abs(b7_arm(t)) * w))
b7_c_give = A.P(hip=(0, -.03, .910), lean=.05, side=-.10, tilt=-.08, curl=.1, hands=two((.05, .22, .80), (.24, -.20, 1.25)))
b7_c_ok = A.P(hip=(0, 0, .925), lean=.0, side=.0, curl=-.1, hands=two((.04, .20, .79), (.24, -.20, 1.25)))
b7_c_nod = A.P(hip=(0, 0, .915), lean=.05, curl=.15, nod=.24, hands=two((.05, .20, .79), (.24, -.20, 1.25)))
def b7_f_carry(t): a = math.cos(2 * math.pi * t / .8432); return b7_plus(b7_keys([(0, b7_c_give, "s"), (.50, b7_c_give, "l"), (.95, b7_c_ok, "s"), (1.20, b7_c_nod, "s"), (1.50, b7_c_ok, "s")], t), L=(.11 * a, 0, .03 * abs(a)))
b7_ready = [b7_still(*b7_q) for b7_q in (("b7_low", b7_f_low, .9), ("b7_sorry", b7_f_sorry, .9), ("b7_letgo", b7_f_letgo, 1.8), ("b7_take", b7_f_take, 1.8))] + [b7_play(*b7_q) for b7_q in (("b7_dry", b7_SLOW, b7_f_dry), ("b7_carry", b7_QUICK, b7_f_carry))]

SHOTS = [
    sh(beat(62), "knew", "porch", push((-.02, -2.05, 1.54), (-.12, 0., 1.42), 40, "a little closer: he knew it on every single walk", by=.08), dict(P=[(0, "b7_low", *MIDP, -72)], M=[(0, "b7_sorry", *MIDM, -108)]),
       um=dict(by=None, hands={"P": ("L", -.02), "M": ("R", .13, .51)}, k=(*MIDG, 0., 0.)), cling=dict(M=[(-1., 3., "R", b7_grip(0., .050))]), wash=dict(P=1.1, M=.03), run=dict(P=.5, M=.5), street=dict(blue=1., gut=1., front=.4), rain=dict(n=460, slant=.0),
       eyes=dict(P=[(0, (.15, -.42, 1.62)), (.18, (-.22, -.75, .0))], M=[(0, "P")])),
    sh(bar(16), "take", "porch", push((0., -1.66, 1.36), (0., -.10, 1.31), 40, "close on two hands: one closes, one may let go at last", by=.10), dict(P=[(0, "b7_letgo", *MIDP, -72)], M=[(0, "b7_take", *MIDM, -108)]),
       um=dict(by=None, hands={"P": ("L", -.02, [(.80, 1.), (1.10, 0.)]), "M": ("R", .13, .51)}, k=[(.34, *MIDG, 0., 0.), (.46, *MIDG, .035, 0.), (.66, *MIDG, 0., 0.), (1.10, *MIDG, 0., 0.), (2.50, MIDG[0] - .06, *MIDG[1:], -.34, 0.)]), cling=dict(M=b7_CL), wash=dict(P=1.1, M=.03), run=dict(P=.4, M=.5), street=dict(blue=1., gut=1., front=.4), rain=dict(n=460, slant=.0),
       eyes=dict(P=[(0, (-.05, -.30, 1.05)), (1.20, "M")], M=[(0, (0., -.17, 1.30)), (.50, "P")])),
    sh(bar(17), "nextday", "morning", WIDE_("the same still picture as before, only the lean is different"), dict(P=b7_way("b7_dry", PX, 12.86, b7_SLOW), M=b7_way("b7_carry", MX, 12.80, b7_QUICK)),
       um=umM([(-.70, -.31, -.13, 1.25, 0., .03), (.70, -.33, -.13, 1.26, -.37, .03), (1.15, *UM)]), wash=dict(P=1.1, M=.05), run=dict(M=.7), street=st(.12, .15, yel=.5), rain=dict(n=360, slant=-.10), eyes=dict(M=[(0, "P"), (.9, (.36, 0., 1.6))])),
]
