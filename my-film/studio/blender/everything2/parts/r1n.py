"""Part r1n: the scenes dive, shaking, dark, closed, hatby. Everything in ../shots.py can be used here as it is. New names begin with r1n_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    r1n_plunge=P(hip=(.25, 0, .62), lean=1.75, nod=.2, hands=two((.62, .16, .10), (.70, -.10, .02)), feet=two((-.636, .10, 1.092), (-.755, -.10, .799)), toe=(2.6, 2.3)),       # head first, the legs stretched out behind him
    r1n_down=P(hip=(.25, 0, 1.02), lean=2.60, curl=.1, nod=.25, hands=[(.74, .10, .14), (.80, -.08, .08)], feet=[(-.248, .10, 1.82), (-.474, -.10, 1.673)], toe=(2.9, 2.7)))      # the legs follow one after the other
BUSY = {"r1n_plunge", "r1n_down"}
r1n_reg = [A.AIRY.update({"r1n_plunge", "r1n_down"})]                    # in the air and in the water: the feet do not look for the ground
SHOTS = [
    sh(sec(292), "dive", "lake", push((1.35, -2.25, .72), (.28, 0, .30), 44, "he goes where it hurts, and we stay behind", to=((1.15, -2.10, 1.25), (.10, .25, -.02), 44), t=(.55, 1.)),
       dict(Y=[(-1, "b20_yank1", 0, 0, -45)] + b20_on(0, 0, 0, "b20_air", (.05, "b20_air", .46), (.66, "b20_coil", .24))[1:] + [(.947, "r1n_plunge", -.24, 0, 0, .20), (1.18, "r1n_down", -.20, 0, 0, .24)]),
       look="lakelow", blur=.5, z=dict(Y=[(0, INW), (.933, INW), (1.14, -.38), (1.20, -.38), (1.42, -.95), (1.62, -2.0), (1.82, -3.0)]), glove=dict(Y=0), lay=dict(glove1=[(0, b20_LIES)]), ache=.8, fingers=dict(Y="open"),
       fx=[snow(60), dict(k="splash", t=1.20, at=(.50, 0, -.10), size=.8), dict(k="splash", t=1.50, at=(.10, 0, -.10), size=.6), dict(k="ring", t=1.85, at=(.12, 0, -.15), size=.7, flat=1, col="#d8ecfa", dur=1.5), breath("Y", .8, dur=.9)]),
    sh(sec(298.5), "shaking", "under", b21_nearer(track("Y", "brighter means nearer: the hand leads and he follows", off=(.55, -2.35, .05), h=1.10, lens=42, lead=.1), .30, (.42, 0, .06), 1.3, 3.2),
       dict(Y=b21_way("b21_shk", (-1, 2.97, .98, 10), (-.9, 4.68, 1.22, 10, 2.4), (1.5, 5.25, 1.10, -16, 1.), (2.5, 6.90, .60, -16, 3))), look="underlight", z=dict(Y=.42), glove=dict(Y=0), ache=[(0, .3), (1.35, .3), (1.7, 1.1), (2.2, .85), (3.4, 1.3)], fingers=dict(Y="open"),
       fx=[drift(), bub((3.6, .7, 1.7), 12), bub((5.2, .6, 1.7), 14, t=1.6)]),
    sh(sec(302), "dark", "under", b21_round("the last light stays behind him, then there is nothing round him any more", 48, 328, 2.5, 2.05, 1.12, 38, .55),
       dict(Y=b21_way("b21_drk", (-1, 4.85, 1.12, -14), (-.9, 9.25, .02, -14, 6.5))), look=("underlight", "underdark", .6, 3.9), z=dict(Y=[(0, .40), (4.5, .32)]), glove=dict(Y=0), ache=[(0, .8), (2.2, .55), (3.6, 1.0)], fingers=dict(Y="open"),
       fx=[drift(), bub((4.7, .9, 1.7), 12)]),
    sh(sec(306.5), "closed", "under", hold((7.0, -1.9, .55), (.98, -2.05, 1.88), 52, "the way back closes, and there is only forward"),
       dict(Y=b21_way("b21_cls", (-1, 3.95, -2.50, 176), (1.50, 4.05, -2.42, 52, .85))), look=("underlight", "underdark", -1.2, 1.3), lay=dict(slab1=[(0, (-3.5, 1.7, 2.86))]), size=dict(slab1=1.8), z=dict(Y=[(0, .10), (2.5, .16)]), glove=dict(Y=0), lid=[(0, .06), (.15, .06), (1.30, 1)], soft=.12, without=(None, "lightB", "lightE"), hit=[1.28], hitk=1., ache=[(0, .25), (1.3, .25), (2.1, 1.0)], fingers=dict(Y="open"),
       fx=[drift(), bub((3.8, -2.4, 1.75), 9)]),
    sh(sec(309), "hatby", "under", travel([(0, (9.10, -2.6, 1.62), (9.10, 0, 1.62), 60), (.45, (9.20, -2.6, 1.64), (9.20, 0, 1.64), 60), (1, (10.25, -2.6, 1.48), (10.25, 0, 1.48), 60)], "a piece of her comes by, and he does not stop"),
       dict(Y=[st("u_reach", 8.0, 0, 0), (0, "b22_a", 8.25, 0, 0, .55), (.55, "b22_b", 8.55, 0, 0, .50), (1.05, "b22_a", 8.85, 0, 0, .45), (1.50, "b22_b", 9.45, 0, 0, .40), (1.90, "b22_a", 9.93, 0, 0, .32), (2.22, "b22_b", 10.45, 0, 0, .34)]),
       look=("underlight", "underdark", -2.6, 3.4), later="he has swum a long way on in the dark",
       z=dict(Y=[(0, .45), (1.2, .40), (2.5, .28)]), glove=dict(Y=0), ache=[(0, .8), (.6, 1.5), (1.4, .9), (2.5, .9)], fingers=dict(Y="open"),
       lay=dict(hat=[(0, (10.15, .02, 1.78, 15, 25, 0)), (.75, (9.37, .02, 1.88, 25, 5, 25)), (1.05, (9.16, .02, 2.13, 30, -15, 40)), (1.5, (8.80, .0, 2.09, 40, -30, 60)), (2.6, (7.9, -.05, 1.90, 60, -50, 100))]), fx=[drift()]),
]
