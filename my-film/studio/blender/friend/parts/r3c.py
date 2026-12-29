"""Part r3c: the scenes take, myshoulder, again. Everything in ../shots.py can be used here as it is. New names begin with r3c_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# ---- myshoulder: no run= here, its outlined tubes looked like tears, yellow on yellow. The cold wet arm is held away from the body with a bent elbow, so there is air between them and one clear shape
def r3c_f_cold(t): return b8_plus(r1e_f_cold(t), L=(.02, .075, .085))
# ---- again: he laughs with head and shoulders, both arms go on swinging beside him. An arm before the belly ran into the elbow of the other one
r3c_joy = A.P(hip=(-.02, -.01, .910), lean=-.10, curl=-.1, nod=-.30, side=-.03, tilt=-.06, hands=two((.04, .20, .735), (.05, -.20, .75)))
def r3c_f_joy(t): a, w = b8_ap(t), ss((t - .16) / .46); h = abs(math.sin(math.pi * t / .24)) * w; return b8_plus(A.mixp(b8_off, r3c_joy, .5 + .5 * w), hz=-.014 * h, L=(-.10 * a, 0, .01 * abs(a)), R=(.10 * a, 0, .02 * abs(a) + .015 * h), curl=.24 * h, lean=.05 * h, nod=.07 * h)
r3c_ready = [b8_play(*r3c_q) for r3c_q in (("r3c_joy_", b8_SLOW, r3c_f_joy, .9), ("r3c_cold_", b8_QUICK, r3c_f_cold, 1.35))]
# ---- take: the blue fist lies in front round the wooden grip, the yellow one higher on the shaft. When the blue one leaves, the umbrella sinks into the yellow hand and is lifted again
def r3c_sag(t): return -.085 * ss((t - .86) / .17) * (1 - ss((t - 1.10) / .42))
r3c_GRIPP = (-.045, -.235, 1.150)
r3c_CL = [(-1., 3., "R", r2c_grip(-.030, -.030, .060)), (.36, 3., "R", r2c_grip(-.030, -.030, .025))] + [(round(.84 + i / 30, 4), 3., "R", r2c_grip(-.030 - .015 * ss((i - 9) / 23), -.030, .025 + r3c_sag(.84 + i / 30))) for i in range(33)]
r3c_UM = b4_path([(0, *MIDG, 0., 0.), (.34, *MIDG, 0., 0.), (.46, *MIDG, .035, 0.), (.66, *MIDG, 0., 0.), (.86, *MIDG, 0., 0.), (1.04, *MIDG[:2], MIDG[2] - .085, .13, 0.), (1.50, *MIDG, -.03, 0.), (1.85, MIDG[0] - .03, *MIDG[1:], -.17, 0.)], 1.85)
SHOTS = [
    sh(bar(16), "take", "porch", push((-.03, -1.42, 1.16), (-.03, -.10, 1.25), 44, "close on two hands: one closes, one may let go at last", by=.06), dict(P=[(0, "r2c_letgo", *MIDP, -72)], M=[(0, "b7_take", *MIDM, -108)]),
       um=dict(by=None, hands={"M": ("R", .155, .51)}, k=r3c_UM), cling=dict(P=[(-1., .80, "L", r3c_GRIPP)], M=r3c_CL), wash=dict(P=1.1, M=.03), run=dict(P=.4, M=.5), street=dict(blue=1., gut=1., front=.4), rain=dict(n=460, slant=.0),
       eyes=dict(P=[(0, (-.05, -.30, 1.05)), (1.20, "M")], M=[(0, (0., -.17, 1.30)), (.50, "P")])),
    sh(beat(75), "myshoulder", "morning", SIDE("the mirror of his picture: now the other shoulder pays", 1), dict(P=b8_way("b8_off_", PX, 9.24, b8_SLOW), M=b8_way("r3c_cold_", MX, 9.20, b8_QUICK)),
       um=umM([(.50, -.31, -.15, 1.20, -.24, .0), (.90, -.37, -.15, 1.22, -.40, .0), (1.35, -.35, -.16, 1.26, -.33, .0)], gust=[(.9, 0.), (1.35, .35)]), wash=dict(P=1.1, M=.05), street=st(.12, .15, yel=.6), rain=dict(n=400, slant=[(.9, -.12), (1.35, -.3)]), eyes=dict(P=[(0, "M")])),
    sh(beat(78), "again", "morning", along("the first picture of the film again with exchanged roles", *FRONT, hand=.4), dict(P=b8_way("r3c_joy_", PX - .03, 18.18, b8_SLOW), M=b8_way("r2d_again", MX + .02, 18.035, b8_QUICK)),
       um=umM(b4_path([(0, -.33, -.15, 1.26, -.30, .0), (.14, -.33, -.16, 1.26, -.28, .02), (.50, -.35, -.22, 1.32, -.34, .06), (.95, -.34, -.21, 1.31, -.32, .05)], .95), gust=[(0, .3), (.14, .3), (.50, .55)]), wash=dict(P=1.1, M=.05), street=st(.12, .15, yel=.5), rain=dict(n=520, slant=[(0, -.3), (.3, -.55)]),
       eyes=dict(P=[(0, "M")], M=[(0, (.3, 10., 1.6)), (.12, (-.8, 16., 2.2))]), hit=[.45], hitk=.4),
]
