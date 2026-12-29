"""Part r1h: the scenes seat, oneday, rail, split, umbrella. Everything in ../shots.py can be used here as it is. New names begin with r1h_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # the shadow straightens up behind the umbrella, pleased with itself, and bends down to him again; the hand with the umbrella stays where it is
    r1h_proud=P_(hip=(-.05, 0, .89), lean=.26, curl=.3, nod=.10, tilt=.26, hands=two((.10, .24, .84), (.48, -.10, .76)), feet=A.STEP))
SHOTS = [
    sh(sec(202.5), "seat", "den", push((.42, -1.15, 1.42), (.02, 1.6, 1.00), 38, "the room is empty, we come down to the one thing it looks at", to=((.30, -.55, 1.16), (.0, 1.66, .80), 46), t=(.15, 1.)),
       dict(S=[(-1, "b13_s0", -.30, 1.30, -90), (.45, "b13_s1", -.30, 1.38, -90, .32), (.76, "b13_s2", *b13_S, .22), (1.0, "b13_s3", *b13_S, .35), (1.55, "b13_s4", *b13_S, .55), (2.3, "b13_s5", *b13_S, .7)]),
       size=dict(pad=1.2), hold=dict(pad=[(0, b13_PAD)]), eyes=dict(S=[(0, (2.2, 2.4, 1.4)), (.45, None), (1.5, (.42, 1.05, .5))]), smile=dict(S=[(0, .4), (1.2, .3), (2.2, 0)]), vio=dict(S=1.8), focus="S", fstop=6., fx=[dict(k="motes", n=40)]),
    sh(word("s22", "For", 0), "oneday", "hill", ride("Y", (.9, -3.9, .85), (-.15, 0, 1.15), 36, "for once everything goes at the same easy speed"), dict(Y=go(6., b14_X, b14_V, 0, "b8_proud")), look="hillclear", gait=dict(Y="run"), feet=USED, smile=dict(Y=[(0, .3), (1.4, .8)]), num=dict(t="44", at=b14_float(5.6, 1.75, .35, 1.15), size=.55, turn=0, lum=1.5, light=1.2), fx=[breath(every=.9), dict(k="motes", n=40)]),
    sh(word("s23", "That", -.1), "rail", "canal", push((11.0, .30, 2.40), (8.2, 1.40, .84), 34, "we stay with him because resting belongs to it", by=.10), dict(Y=[(-1, "b14_tall", 8.0, .70, 90), (.25, "b14_bow", 8.0, .70, 90, .9), (1.45, "b14_deep", 8.0, .70, 90, .9), (2.65, "b14_deep2", 8.0, .70, 90, .7), (3.35, "b14_deep", 8.0, .70, 90, .6)]), later="the same slow morning, a little later: he has stopped at the rail", look="canalfog", feet=USED, smile=dict(Y=[(0, .1), (2.2, .6)]), size=dict(duck=1.5), eyes=dict(Y=[(.5, (9.6, 2.3, .2))]), hold=dict(duck=[(0, (6.9, 2.72, -.66, 0)), (0, (8.7, 2.72, -.66, 0), 4.2, 1e-6)]), fx=[breath(every=1.5)]),
    sh(word("s24", None, -.2), "split", "hill", dict(move="travel", why="we run beside the shoe through the water and see it give up", fn=b15_low, hand=.3),
       dict(Y=[(-.9, "b1_worn", -14.2, 0, 0), (-.85, "b1_worn", -2.15, 0, 0, 4.05), (3.2, "b1_stagger", -1.92, 0, 0, .35), (3.66, "b15_drop", *b15_K, .34), (4.35, "b15_touch", *b15_K, .40), (4.85, "b15_lift", *b15_K, .30), (5.25, "b15_sag", *b15_K, .60)]),
       look="hillrain", gait=dict(Y="run"), feet=dict(Y=[(0, ("used", "used")), (b15_OPEN, ("open", "used"))]), hit=[4.0], hitk=.5, noblob=1, blur=.35,
       fx=[hillrain(who="Y"), *b15_steps(.1, 2.8, -11.2, 2.95, 0), dict(k="splash", t=b15_OPEN, at=up(-2.5, .1), size=.8), dict(k="splash", t=4.0, at=up(-2.1, -.1), size=.9), breath(every=.6)]),
    sh(word("s25", None, -.4), "umbrella", "hill", hold(up(-.77, -2.25, 1.66), up(-1.50, .23, .89), 40, "from above the umbrella protects the excuse and not him; we see it before we hear it"),
       dict(Y=[(-1, "b15_sag", *b15_K), (.95, "b15_back", *b15_K, .45), (2.1, "b15_ask", *b15_K, .45), (3.6, "b15_wet", *b15_K, .8)], S=[(-1, "b15_dry", *b15_S), (.45, "b15_kind", *b15_S, 1.0), (2.5, "b15_kind2", *b15_S, .85), (3.35, "r1h_proud", *b15_S, .55), (4.35, "b15_kind2", *b15_S, .70)]),
       look="hillrain", feet=dict(Y=("open", "used")), noant=1, noblob=1, size=dict(umbrella=.68), hold=dict(umbrella=[(0, ("S", "hangR", RY(.08))), (.55, ("S", "hangR", RY(.50)), .8)]), smile=dict(S=[(0, .3), (1.4, .8)]), eyes=dict(S=[(0, up(-1.4, .1, .1)), (2.2, "Y")]), vio=dict(S=1.3),
       fx=[hillrain(n=320), breath(every=1.1)]),
]
