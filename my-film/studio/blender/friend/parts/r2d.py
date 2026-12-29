"""Part r2d: the scenes again. Everything in ../shots.py can be used here as it is. New names begin with r2d_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# Yellow holds against the gust: the body goes a little with it, the head stays away from the handle
r2d_far = A.P(hip=(.03, .0, .885), lean=.13, side=-.05, tilt=-.04, nod=-.10, hands=two((-.05, .36, .82), b8_G))
r2d_torn = A.P(hip=(.02, .02, .895), lean=.11, side=.0, tilt=-.04, nod=-.08, hands=two((-.03, .30, .78), b8_G))
def r2d_f_again(t): w = ss((t - .3) / .2); return b8_plus(b8_keys([(0, r1e_wind, "s"), (.17, r1e_brace, "s"), (.47, r2d_far, "s"), (.90, r2d_torn, "s")], t), L=(0, 0, .012 * math.sin(t * 19) * w), side=.010 * math.sin(t * 17) * w)
# Blue laughs with one hand on his belly, the other arm goes on swinging with the walk
r2d_ha = A.P(hip=(-.02, -.01, .905), lean=-.10, curl=-.1, nod=-.30, side=-.03, tilt=-.06, hands=two((.21, .05, .98), (.05, -.20, .78)))
def r2d_f_ha(t):
    a, w = b8_ap(t), ss((t - .16) / .46); h = abs(math.sin(math.pi * t / .24)) * w; return b8_plus(A.mixp(b8_off, r2d_ha, w), hz=-.012 * h, L=(-.10 * a * (1 - w), 0, .015 * h), R=(.10 * a, 0, .02 * abs(a)), curl=.24 * h, lean=.04 * h, nod=.06 * h)
r2d_ready = [b8_play(*r2d_q) for r2d_q in (("r2d_again", b8_QUICK, r2d_f_again, .9), ("r2d_ha_", b8_SLOW, r2d_f_ha, .9))]
SHOTS = [
    sh(beat(78), "again", "morning", along("the first picture of the film again with exchanged roles", *FRONT, hand=.4), dict(P=b8_way("r2d_ha_", PX + .02, 18.18, b8_SLOW), M=b8_way("r2d_again", MX + .02, 18.035, b8_QUICK)),
       um=umM(b4_path([(0, -.33, -.15, 1.26, -.30, .0), (.14, -.32, -.16, 1.25, -.25, .02), (.46, -.36, -.26, 1.37, -.35, .10), (.66, -.355, -.26, 1.36, -.33, .10), (.95, -.34, -.23, 1.33, -.31, .07)], .95), gust=[(0, .3), (.14, .35), (.46, .75)]), wash=dict(P=1.1, M=.05), run=dict(M=r1e_RUN), street=st(.12, .15, yel=.5), rain=dict(n=520, slant=[(0, -.3), (.3, -.55)]),
       eyes=dict(P=[(0, "M")], M=[(0, (.3, 10., 1.6)), (.12, (-.8, 16., 2.2))]), hit=[.45], hitk=.4),
]
