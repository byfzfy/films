"""Part b19: the scenes ninenine, blue, passlamp, edge. Everything in ../shots.py can be used here as it is. New names begin with b19_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b19_X0, b19_V = -4.4, 3.5          # passlamp: where he is at the cut, how fast he runs
b19_HAND = lambda t: (b19_X0 + b19_V * t + .62, .16, HILL(b19_X0 + b19_V * t, 0) + 1.02)      # the phone in front of him, second t of passlamp
def b19_bird(x, y, z, vx, size, ph):
    """a small dark bird far out over the city: it sinks and climbs with every beat of its wings"""
    n = 14; T = [i * .42 for i in range(n)]
    return dict(t="~", at=[(t, (x + vx * t, y, z + .22 * t + .16 * math.sin(i * 1.7 + ph))) for i, t in enumerate(T)], size=[(t, .30 * size * (1. if i % 2 else .75)) for i, t in enumerate(T)], grey=1, lum=.03, light=0.)
POSES = dict(
    # ninenine: the shadow leans into the number and pushes it over the floor
    b19_set=P_(hip=(-.04, 0, .84), lean=.26, curl=.5, nod=.02, hands=sym(.50, .12, 1.10), feet=two((.12, .10, 0), (-.26, -.10, 0))),
    b19_push=P_(hip=(.06, 0, .78), lean=.50, curl=.4, nod=-.14, hands=sym(.62, .12, 1.02), feet=two((.22, .10, 0), (-.34, -.10, 0))),
    b19_show=P_(hip=(-.02, 0, .88), lean=.12, curl=.4, nod=.10, tilt=.14, hands=two((.46, .14, 1.12), (.40, -.18, .98)), feet=A.STEP),
    # he on the bed: first the phone, then the light
    b19_low=P_(**_SEAT, lean=.18, curl=.9, nod=.30, brow=.5, hands=two((.42, .10, .90), (.28, -.13, .72))),
    b19_dazzle=P_(**_SEAT, lean=-.10, curl=.2, nod=.0, brow=1.1, wide=.35, hands=two((.32, .14, .76), (.36, -.12, 1.36))),
    b19_squint=P_(**_SEAT, lean=.04, curl=.5, nod=.02, brow=1., wide=.40, hands=two((.30, .14, .74), (.36, -.17, 1.18))),
    b19_bask=P_(**_SEAT, lean=.10, curl=.6, nod=-.02, brow=.9, wide=.45, hands=two((.30, .14, .74), (.27, -.13, .74))),
    # edge: he comes to a stop, breathes, opens
    b19_stop=P_(hip=(-.08, 0, .84), lean=-.06, curl=.2, nod=.06, hands=two((.22, .24, .98), (.14, -.28, .94)), feet=A.STEP),
    b19_blow=P_(hip=(-.04, 0, .87), lean=.28, curl=1.0, nod=.26, hands=two((.12, .22, .80), (.12, -.20, .76)), feet=A.APART))
SHOTS = [
    sh(word("s32", None, -.2), "ninenine", "room", push((.05, -3.75, .62), (-.15, .70, 1.12), 38, "from the floor the number comes over him, he is only what it shines on", to=((.45, -2.95, .60), (.22, .70, 1.06), 38), t=(.05, .85)),
       dict(Y=[(-1, "b19_low", *BESIDE), (.85, "b19_dazzle", *BESIDE, .30), (1.75, "b19_squint", *BESIDE, .40), (2.75, "b19_bask", *BESIDE, .80)], S=[(-1, "b19_set", -2.41, .62, 6), (.20, "b19_push", -2.20, .62, 6, .55), (.85, "b19_set", -2.10, .62, 6, .45), (1.42, "b19_push", -1.93, .62, 6, .60), (2.30, "b19_show", -1.84, .62, 6, .70)]),
       look="roomgold", soft=1.5, without=("bin",), scale=dict(S=1.33), hold=INL, phone=[(0, "99")], num=dict(t="99", at=[(0, (-1.15, .92, 0)), (.20, (-1.15, .92, 0)), (.75, (-.75, .92, 0)), (1.42, (-.75, .92, 0)), (2.02, (-.33, .92, 0))], size=[(0, 1.55), (.20, 1.55), (.75, 1.70), (1.42, 1.70), (2.02, 1.92)], turn=20, lum=[(0, 1.25), (2.1, 1.6)], light=1.3),
       gold=[(0, .6), (2.1, 1.)], vio=dict(S=2.4), smile=dict(S=[(0, .7), (2.4, .7), (3.1, 1.)]), eyes=dict(S=[(0, "Y")], Y=[(.75, (-.4, .5, 1.3))]), shine=dict(Y=[(0, .1), (.75, .25), (1.42, .25), (2.1, .55)]), fx=[MOTES], fstop=5.6),
    sh(sec(286.6), "blue", "hill", ride("Y", (.6, -3.9, .75), (.15, 0, 1.10), 34, "one long run without a cut in his strength", to=((1.9, -3.7, .95), (.65, 0, 1.18))), dict(Y=go(5., -20.4, 3.3, 0, "e_runphone")), gait=dict(Y="run"), soft=1.3, feet=WORN, hold=INL, phone=[(0, "99")], shine=dict(Y=.6), fx=[breath(every=.6)], blur=.3),
    sh(word("s33", "The", -.1), "passlamp", "hill", ride("Y", (3.1, -1.15, 1.95), (-.30, .12, 1.02), 34, "we run in front of him: the lamp goes past behind him and he does not look"), dict(Y=go(6., b19_X0, b19_V, 0, "e_runphone")), gait=dict(Y="run"), soft=1.3, feet=WORN, hold=INL, phone=[(0, "99")], shine=dict(Y=.6), eyes=dict(Y=[(2.1 + .2 * i, b19_HAND(2.2 + .2 * i)) for i in range(16)]), fx=[breath(every=.6)], blur=.3),
    sh(sec(295.6), "edge", "summit", crane((.70, -7.6, .85), (0, -1.5, 1.30), ((.85, -2.55, 2.70), (-.30, 6.0, .95)), 30, "we come over the edge with him, and the whole city opens", t=(0., .72)), dict(Y=[(-.6, "e_runphone", 0, -5.4, 90), (-.55, "e_runphone", *EDGE, 2.5), (1.95, "b19_stop", *EDGE, .30), (2.35, "b19_blow", *EDGE, .55), (3.15, "e_breathin", *EDGE, .80), (4.2, "b3_full", *EDGE, .70)]), look="summitblue", soft=1.4, sun=[(0, 0), (2.4, 0), (5.2, .42)], gait=dict(Y="run"), feet=WORN, hold=INL, phone=[(0, "99")], shine=dict(Y=.3),
       num=[b19_bird(-7., 16., 3.6, 1.35, .66, 0.), b19_bird(-8.6, 17., 4.6, 1.40, .56, 2.), b19_bird(-9.6, 18., 3.3, 1.42, .48, 4.)], fx=[breath(every=.8), dict(k="leaves", t=0, dur=99, n=9, at=(0, 1, 0), box=(4, 2, 3))]),
]
