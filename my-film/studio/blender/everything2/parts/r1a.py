"""Part r1a: the scenes hand, wrong, mirror, where. Everything in ../shots.py can be used here as it is. New names begin with r1a_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    r1a_reach=P(hip=(-.03, 0, .88), lean=.48, curl=.6, nod=.40, hands=two((.34, .36, .74), (.70, -.20, .80)), feet=A.APART),       # his hand goes out to the burning house in the water
    r1a_back=P(hip=(-.06, 0, .90), lean=.20, curl=.5, nod=.40, hands=two((.28, .36, .80), (.36, -.32, .92)), feet=A.APART))        # and comes back: nothing to hold there
SHOTS = [
    sh(0, "hand", "lake", push((.0, -4.25, .95), (.0, -2.25, -.13), 26, "her hand is so near that we could touch it, and he, far behind, has his back to it: only we see it. The camera goes along with her because the water does", to=((.92, -4.25, .95), (.84, -2.25, -.13), 26), ease=(.12, .15), hand=.12),
       dict(Y=[st("h_up", 0, .30, 90), (.04, "b1_high", 0, .30, 90, .30), (.38, "h_down", 0, .30, 90, .15), (.98, "h_up", 0, .30, 90, .50), (1.55, "b1_high", 0, .30, 90, .32), (1.90, "h_down", 0, .30, 90, .15)],
            J=[(-1, "b1_hand", -2.177, -3.40, 12), (-.5, "u_hand", 26.323, -3.40, 12, 30.)]),        # the current carries her evenly (.95 m/s), without steps; twice her palm holds on to the ice and is torn off
       z=dict(Y=INW, J=-1.072), scale=dict(J=1.90), jump=dict(J=[(-1., 1000., 0.)]), cling=dict(J=[(.56, .64, "R", (.11, -3.38, -.145)), (1.34, 1.42, "R", (.85, -3.37, -.145))]), fingers=dict(J="open"), hatoff=dict(J=1), hit=[.52, 2.04], hitk=.22,
       fx=[snow(60), dict(k="splash", t=.52, at=(0, 1.0, 0), size=.7), dict(k="shards", t=.52, at=(0, 1.05, .05), n=12, size=1.3, col="#d4ecf8", v=(0, .3, 3.0)), dict(k="splash", t=2.04, at=(0, 1.0, 0), size=.8), dict(k="shards", t=2.04, at=(0, 1.05, .05), n=14, size=1.4, col="#d4ecf8", v=(0, .3, 3.2))], focus=1.25, fstop=9),
    sh(word("s1", "And", -.1), "wrong", "lake", push((1.9, -3.2, .72), (.48, 0, .30), 52, "he feels the ice and looks everywhere, and we already know that she is behind his back", by=.12),
       dict(Y=[st("h_down", .30, 0, 14), (.22, "b1_feel", .30, 0, 0, .38), (.95, "b1_feel2", .30, 0, 0, .55), (1.75, "b1_seek", .28, 0, -30, .42), (2.95, "b1_seek", .28, 0, 54, .50), (3.75, "b1_lost", .28, 0, 70, .60)]),
       z=dict(Y=INW), fx=[snow(80), dict(k="splash", t=0, at=(1.0, -.05, -.10), size=.34, n=16), breath("Y")]),
    sh(word("s2", None, -.1), "mirror", "lake", hold((-1.25, -.95, 1.60), (.50, -.46, -.16), 65, "in the black water he sees everything he can do, and none of it helps"),
       dict(Y=[st("b1_look", -.55, .05, 0), (.08, "b1_touch", -.55, .05, 0, .30), (.55, "b1_look", -.55, .05, 0, .45), (1.15, "r1a_reach", -.55, .05, 0, .50), (1.90, "r1a_back", -.55, .05, 0, .45), (2.75, "b1_sunk", -.55, .05, 0, .50)]), z=dict(Y=INW), fstop=9,
       lay=dict(crate=b1_seen(b1_on((0, 0, 0)), b1_fire - .45, b1_catch - .35, 0), roof=b1_seen(b1_on((-.32, -.286, .44)), b1_fire - .45, b1_catch - .35, 0),
                crane=b1_seen((.28, .28, -.12, -90, 0, 110), b1_catch - .10, 2.88, 0, 1.), glove=b1_seen((.54, -.20, -.11, 0, -90, 14), b1_catch - .16, 2.88, 0, 2.), pencil=b1_seen((.92, -.105, -.12, 0, -90, 14), b1_catch - .16, 2.88, 0, 2.)),
       size=dict(crate=.55, roof=.13, crane=.075, glove=.85, pencil=4.0),
       fx=[dict(k="ring", flat=1, t=.30, at=(.01, -.19, -.17), size=.40, dur=1.5, col="#35587a"), dict(k="flames", t=b1_fire - .25, at=(.44, -.23, .13), n=11, w=.24, size=-.34, dur=b1_catch - .30 - b1_fire + .25), dict(k="ring", flat=1, t=b1_catch - .25, at=(.45, -.25, -.17), size=.42, dur=1.2, col="#35587a"), dict(k="ring", flat=1, t=2.86, at=(.45, -.25, -.17), size=.5, dur=1.4, col="#35587a")]),
    sh(word("s2", "None"), "where", "lake", push((0, -4.2, 7.6), (0, .75, 0), 48, "from above there is only white and one small person", to=((0, -3.8, 10.6), (0, 1.9, 0), 46)),
       dict(Y=[st("b1_seek", -.12, 0, 0), (.10, "b1_seek", -.12, 0, 100, .85), (1.05, "b1_lost", -.12, 0, 190, .80), (1.95, "b1_seek", -.12, 0, 290, .70), (2.75, "b1_fist", -.12, 0, 0, .60)]), z=dict(Y=INW), fx=[snow(90)]),
]
