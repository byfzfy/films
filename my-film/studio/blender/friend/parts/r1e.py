"""Part r1e: the scenes nextday, myshoulder, again. Everything in ../shots.py can be used here as it is. New names begin with r1e_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# the wet arm hangs long: at a bent elbow the running colour tears into lumps. run stays under .35, that is two thin streams instead of four thick ones
r1e_RUN = .34
r1e_down = A.P(lean=.06, curl=.3, hands=two((.03, .24, .73), b8_G))
r1e_cold = A.P(hip=(0, -.02, .905), lean=.10, curl=1.0, side=-.07, tilt=-.10, nod=.14, hands=two((.06, .25, .74), b8_G))
r1e_more = A.P(hip=(0, -.02, .920), lean=.04, curl=.05, side=-.09, tilt=-.12, nod=-.08, hands=two((.02, .25, .73), b8_G))
r1e_wind = A.P(hip=(-.02, -.03, .900), lean=.08, curl=.3, side=-.04, tilt=-.12, nod=-.12, hands=two((.02, .27, .74), b8_G))
def r1e_f_cold(t): a = b8_am(t); return b8_plus(b8_keys([(.12, r1e_down, "s"), (.34, r1e_cold, "o"), (.52, r1e_cold, "l"), (.90, r1e_more, "s"), (1.30, r1e_wind, "s")], t), L=(.07 * a, 0, .01 * abs(a)), side=.012 * math.sin(t * 40) * ss((t - .28) / .1) * (1 - ss((t - .52) / .15)))
# the gust pulls him to the side, but the wet arm only swings out low and long
r1e_brace = A.P(hip=(-.02, .01, .880), lean=.10, curl=.4, side=.03, hands=two((.04, .26, .74), b8_G))
r1e_far = A.P(hip=(.04, -.02, .885), lean=.16, side=-.17, tilt=-.20, nod=-.14, hands=two((-.08, .42, .86), b8_G))
r1e_torn = A.P(hip=(.02, .02, .895), lean=.12, side=-.05, tilt=-.14, nod=-.10, hands=two((-.05, .33, .80), b8_G))
def r1e_f_again(t): w = ss((t - .3) / .15); return b8_plus(b8_keys([(0, r1e_wind, "s"), (.17, r1e_brace, "s"), (.45, r1e_far, "i"), (.56, r1e_far, "l"), (.90, r1e_torn, "s")], t), L=(0, 0, .015 * math.sin(t * 19) * w), side=.02 * math.sin(t * 17) * w)
r1e_ready = [b8_play(*r1e_q) for r1e_q in (("r1e_cold_", b8_QUICK, r1e_f_cold, 1.35), ("r1e_again", b8_QUICK, r1e_f_again, .9))]
SHOTS = [
    sh(bar(17), "nextday", "morning", WIDE_("the same still picture as before, only the lean is different"), dict(P=b7_way("b7_dry", PX, 12.86, b7_SLOW), M=b7_way("b7_carry", MX, 12.80, b7_QUICK)),
       um=umM([(-.70, -.31, -.13, 1.25, 0., .03), (.70, -.33, -.13, 1.26, -.37, .03), (1.15, *UM)]), wash=dict(P=1.1, M=.05), run=dict(M=r1e_RUN), street=st(.12, .15, yel=.5), rain=dict(n=360, slant=-.10), eyes=dict(M=[(0, "P"), (.9, (.36, 0., 1.6))])),
    sh(beat(75), "myshoulder", "morning", SIDE("the mirror of his picture: now the other shoulder pays", 1), dict(P=b8_way("b8_off_", PX, 9.24, b8_SLOW), M=b8_way("r1e_cold_", MX, 9.20, b8_QUICK)),
       um=umM([(.50, -.31, -.15, 1.20, -.24, .0), (.90, -.37, -.15, 1.22, -.40, .0), (1.35, -.35, -.16, 1.26, -.33, .0)], gust=[(.9, 0.), (1.35, .35)]), wash=dict(P=1.1, M=.05), run=dict(M=r1e_RUN), street=st(.12, .15, yel=.6), rain=dict(n=400, slant=[(.9, -.12), (1.35, -.3)]), eyes=dict(P=[(0, "M")])),
    sh(beat(78), "again", "morning", along("the first picture of the film again with exchanged roles", *FRONT, hand=.4), dict(P=b8_way("b8_ha_", PX + .02, 18.18, b8_SLOW), M=b8_way("r1e_again", MX + .02, 18.035, b8_QUICK)),
       um=umM([(0, -.33, -.15, 1.26, -.30, .0), (.16, -.31, -.16, 1.25, -.22, .02), (.45, -.36, -.30, 1.56, -.50, .15), (.56, -.35, -.30, 1.55, -.48, .15), (.90, -.32, -.27, 1.50, -.40, .12)], gust=[(0, .3), (.16, .4), (.42, 1.)]), wash=dict(P=1.1, M=.05), run=dict(M=r1e_RUN), street=st(.12, .15, yel=.5), rain=dict(n=520, slant=[(0, -.3), (.3, -.55)]),
       eyes=dict(P=[(0, "M")], M=[(0, (.3, 10., 1.6)), (.12, (-.8, 16., 2.2))]), hit=[.45], hitk=.4),
]
