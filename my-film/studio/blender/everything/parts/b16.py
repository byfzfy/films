"""Part b16: the scenes hertape, wind, after, alone1, alone2, alone3. Everything in ../shots.py can be used here as it is. New names begin with b16_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b16_A = math.atan(HILLSLOPE)
def b16_foot(x, y, deg): return [(0, (x, y, -3., deg))]      # a thing under the road at a foot: the bands of tape are counted from there
def b16_band(dx, tilt=0., lift=0., deg=0., z=.040): return TR((0, 0, 3.)) @ RY(-b16_A * math.cos(math.radians(deg))) @ TR((.13, 0, 0)) @ RY(lift) @ TR((dx - .13, 0, z)) @ RZ(PI / 2 + tilt)      # a ring of tape round a shoe; lift: the heel goes up, the toe stays
b16_AWAY = (0, (-30., -30., 0.))
b16_K = (-1.75, 0, 0); b16_KNE = dict(hip=(-.05, 0, .488), feet=two((.27, .11, 0), (-.42, -.11, .02)), toe=(0, .9), lean=.66, curl=.8, brow=.7)
b16_BACK = (-34., -6., -9.)      # far down the road behind him
POSES = dict(
    b16_heel=P_(hip=(.03, .02, .905), lean=.07, curl=0., nod=.0, hands=two((.02, .20, .80), (.12, -.21, .82)), feet=[(.02, .19, 0), (-.02, -.19, .07)], toe=(0, .55)),
    b16_right=P_(**b16_KNE, nod=.12, hands=two((.25, .23, .31), (.38, -.05, .24))),
    b16_over=P_(**b16_KNE, nod=.10, side=.03, hands=two((.25, .23, .31), (.38, .11, .37))),
    b16_left=P_(**b16_KNE, nod=.12, side=.05, hands=two((.24, .22, .33), (.40, .25, .24))),
    b16_front=P_(**b16_KNE, nod=.14, hands=two((.25, .23, .31), (.52, .11, .25))),
    b16_tear=P_(**{**b16_KNE, "lean": .50, "curl": .5}, nod=.16, hands=two((.31, .19, .32), (.46, -.12, .56))),
    b16_thumb=P_(**{**b16_KNE, "lean": .70}, nod=.14, hands=two((.24, .23, .32), (.37, .10, .315))),
    b16_thumb2=P_(**{**b16_KNE, "lean": .76, "hip": (-.03, 0, .49)}, nod=.18, hands=two((.24, .23, .31), (.39, .10, .285))),
    b16_see=P_(**{**b16_KNE, "lean": .16, "curl": .1, "brow": 1.}, nod=-.22, wide=1.3, hands=two((.27, .19, .60), (.20, -.20, .52))),
    b16_push=P_(hip=(.10, 0, .74), lean=.48, curl=.2, nod=-.30, hands=two((.30, .20, .74), (-.16, -.26, .72)), feet=two((.27, .11, 0), (-.42, -.11, .03)), toe=(0, .7)),
    b16_wind=P_(lean=.30, curl=.6, nod=.02, brow=.7, wide=.7),
    b16_sunk=P_(hip=(-.02, 0, .88), lean=.22, curl=1.4, nod=.34, brow=1.2, wide=.8))
SHOTS = [
    sh(word("s26", "see", -.1), "hertape", "hill", push(up(-1.62, -.12, .46), up(-2.40, .52, .11), 52, "we look with his eyes: her shoes tell more than she does", by=.22),
       dict(R=[(-1, "b15_calm", *b15_R), (2.0, "b16_heel", *b15_R, .45)]), look="hillrain", noblob=1,
       size=dict(tape3=1.36, tape4=1.42, tape5=1.30, tape6=1.40, tape7=1.30),
       hold=dict(rag7=b16_foot(-2.515, .381, -15), rag8=b16_foot(-2.385, .719, -15), **{f"tape{n}": [(0, ("rag7", b16_band(d, q, 0, -15))), (2.0, ("rag7", b16_band(d, q, .55, -15)), .45)] for n, d, q in ((3, .035, .12), (4, .070, -.14), (5, .108, .05))}, **{f"tape{n}": [(0, ("rag8", b16_band(d, q, 0, -15)))] for n, d, q in ((6, .050, -.10), (7, .100, .12))}),
       fx=[hillrain(n=120), *[dict(k="bead", t=.1 + .45 * i, at=up(-2.30 + .16 * (i % 3), .30 + .17 * (i % 2)), high=.7, land=.3 + .45 * i, fall=.25, size=.11) for i in range(6)]], focus=up(-2.45, .42, .08), fstop=3.4),
    sh(sec(238.8), "wind", "hill", push(up(-.30, .56, .42), up(-1.46, .04, .44), 31, "from his worried face down to the small thing that will hold", to=(up(-.62, .56, .40), up(-1.44, .07, .19), 38), t=(.12, .80)),
       dict(Y=[(-1, "b16_right", *b16_K), (.10, "b16_over", *b16_K, .22), (.32, "b16_left", *b16_K, .20), (.52, "b16_front", *b16_K, .20), (.72, "b16_right", *b16_K, .18), (.90, "b16_over", *b16_K, .20), (1.10, "b16_left", *b16_K, .18), (1.32, "b16_tear", *b16_K, .16), (1.62, "b16_thumb", *b16_K, .24), (1.95, "b16_thumb2", *b16_K, .22)]),
       look="hillrain", feet=dict(Y=[(0, ("open", "used")), (.36, ("worn", "used"))]), noant=1, noblob=1, eyes=dict(Y=[(0, up(-1.40, .11, .05))]), size=dict(tape=1.3, tape3=1.40, tape4=1.32),
       hold=dict(rag7=b16_foot(-1.48, .11, 0), tape3=[b16_AWAY, (.40, ("rag7", b16_band(.060, .10)))], tape4=[b16_AWAY, (1.02, ("rag7", b16_band(.098, -.10)))], tape=[(0, ("Y", "R", TR((0, 0, -.07)))), (1.60, ("Y", "L", TR((0, 0, -.07))), .16)]),
       fx=[hillrain(n=130)], focus=up(-1.42, .11, .12), fstop=4.),
    sh(sec(241.3), "after", "hill", push(up(-3.5, -2.5, 1.10), up(-.9, .1, 1.00), 34, "he has to be quick if he wants to say thank you", to=(up(-3.0, -2.0, 1.10), up(.4, .1, 1.05), 36)),
       dict(Y=[(-1, "b16_thumb", *b16_K), (.0, "b16_see", *b16_K, .24), (.30, "b16_push", *b16_K, .18), (.46, "b8_drive", *b16_K, .14), (.56, "b8_drive", 7., 0, 0, 2.6)], R=go(4., 3.2, 3.8, .3, "b8_proud")), look="hillrain", feet=WORN, noant=1, eyes=dict(Y=[(0, "R")]), fx=[hillrain(), dict(k="splash", t=.62, at=up(-1.4, -.1), size=.22), dict(k="splash", t=.95, at=up(-.6, .1), size=.22)]),
    sh(word("s27", None, -.1), "alone1", "hill", ride("Y", (.45, -4.3, 1.05), (-.20, 0, 1.02), 43, "the same picture on every morning, only the empty road stays"), dict(Y=go(3., -14., 2.9, 0, "b8_drive")), look="hillrain", gait=dict(Y="run"), feet=WORN, eyes=dict(Y=[(0, b16_BACK), (1.35, None)]), fx=[hillrain(), breath(every=.7)]),
    sh(word("s27", "nobody", -1.2), "alone2", "hill", ride("Y", (.45, -4.3, 1.05), (-.20, 0, 1.02), 43, "the same picture, another weather, nobody behind him"), dict(Y=go(3., -14., 2.7, 0, "b16_wind")), look=("hillwind", "hillfog", -300., 260.), gait=dict(Y="run"), feet=WORN, wind=(-1.3, .2), eyes=dict(Y=[(0, None), (.40, b16_BACK)]), fx=[dict(k="leaves", n=170, at=(-12.5, -.6, 0), box=(6, 2, -6.5))]),
    sh(word("s27", "nobody", -.1), "alone3", "hill", ride("Y", (.45, -4.3, 1.05), (-.20, 0, 1.02), 43, "the same picture for the third time, he stops looking round"), dict(Y=go(3., -14., 2.4, 0, "b16_sunk")), look="hillclear", gait=dict(Y="run"), feet=WORN, eyes=dict(Y=[(0, (-20., -5., 4.)), (.55, (-6., 0., -6.))]), fx=[breath(every=.7)]),
]
