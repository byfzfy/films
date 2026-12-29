"""Part b4: the scenes bus1, eleven, child, pat. Everything in ../shots.py can be used here as it is. New names begin with b4_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # the last long arm toward the door, then the air is gone
    b4_reach=P_(hip=(.02, 0, .86), lean=.46, curl=.2, nod=-.28, brow=1.2, wide=1.35, hands=two((-.10, .28, .88), (.68, -.10, 1.38)), feet=A.STEP),
    b4_fold=P_(hip=(-.12, 0, .78), lean=.84, curl=1.0, nod=.20, brow=1.2, wide=.7, hands=sym(.22, .16, .53), feet=A.APART),
    b4_after=P_(hip=(-.12, 0, .83), lean=.58, curl=.6, nod=-.42, brow=1.1, wide=1.2, hands=sym(.18, .16, .57), feet=A.APART),
    b4_wait=P_(hip=(-.05, 0, .88), lean=.20, curl=.4, nod=-.10, brow=1.1, wide=1.2, hands=two((.18, .18, .66), (.30, -.28, 1.72)), feet=A.APART),
    b4_wait2=P_(hip=(-.05, 0, .88), lean=.16, curl=.4, nod=-.06, tilt=-.10, brow=1.1, wide=1.2, hands=two((.18, .18, .66), (.10, -.46, 1.66)), feet=A.APART),
    b4_give=P_(hip=(-.06, 0, .86), lean=.30, curl=1.4, nod=.42, brow=1.2, wide=.6, hands=sym(.14, .16, .70), feet=A.APART),
    # in front of the bench: he looks at the patting hand
    b4_offer=P_(hip=(-.02, 0, .89), lean=.20, curl=1.0, nod=.30, yaw=-.12, brow=.9, wide=.9, hands=sym(.14, .17, .74), feet=A.APART),
    b4_tempt=P_(hip=(-.05, 0, .86), lean=.26, curl=1.1, nod=.40, yaw=.05, brow=.6, wide=1., hands=sym(.16, .18, .70), feet=A.APART))
b4_V = 3.0               # his speed on the pavement, metres a second
b4_X = 3.2              # where he is when the evening opens
b4_AT = (9.85, -.2, 0)   # where the eleven steps end
SHOTS = [
    sh(word("s6", None, -.1), "bus1", "busstop", ride("Y", (1.9, -4.1, 1.25), (1.1, 0, 1.15), 32, "we run beside him, and the open door comes nearer", to=((1.5, -3.7, 1.15), (.95, 0, 1.12))),
       dict(Y=go(2.07, b4_X, b4_V, -.2, "wave")), gait=dict(Y="run"), go=dict(bus=[(0, 8.2, 2.1, 0)]), busdoor=[(0, 1), (1.6, 1), (2.1, .7)],
       fx=[rain(), dict(k="splash", t=.95, at=(5.7, -.2, 0), size=.7), dict(k="splash", t=1.6, at=(7.8, -.2, 0), size=.6), breath(every=.5)], blur=.3),
    sh(word("s6", "Eleven", -.1), "eleven", "busstop", push((9.0, -4.2, 1.0), (10.4, .3, 1.12), 34, "he stops, the bus does not: distance grows in one still place", to=((9.2, -3.3, .90), (10.30, .1, 1.00), 36)),
       dict(Y=[(-.6, "e_arm", 7.0, -.2, 0), (-.55, "e_arm", 9.2, -.2, 0, .75), (.20, "b4_reach", 9.62, -.2, 0, .32), (.70, "b4_fold", *b4_AT, .40), (1.15, "pant", *b4_AT, .30), (2.05, "b4_after", *b4_AT, .35), (2.75, "pant", *b4_AT, .35)]),
       go=dict(bus=[(0, 8.2, 2.1, 0), (.75, 8.2, 2.1, 0), (3.35, 23., 2.1, 0, (.75, 0.))]), busdoor=[(0, .7), (.42, 0)], eyes=dict(Y=[(0, (11.05, .9, 1.4)), (.8, None), (2.05, (18, 1.5, 1.6)), (2.8, None)]), hit=[.42], hitk=.25,
       fx=[rain(), dict(k="sweat", who="Y", t=.5, dur=2.5), breath(every=.62, size=.9), dict(k="splash", t=.45, at=(9.8, -.15, 0), size=.6), dict(k="spray", t=1.3, at=(7.6, 1.0, 0), size=.7, dur=1.2)]),
    sh(sec(53.2), "child", "busstop", ride("bus", (-2.50, .10, 1.84), (-6.5, -.90, 1.42), 25, "from the child's seat we see how small he gets", to=((-2.62, .02, 1.84), (-6.5, -.30, 1.50)), hand=.5),
       dict(Y=[(-1, "b4_after", *b4_AT), (.35, "b4_wait", *b4_AT, .40), (.80, "b4_wait2", *b4_AT, .28), (1.10, "b4_wait", *b4_AT, .28), (1.40, "b4_wait2", *b4_AT, .28), (1.85, "b4_give", *b4_AT, .60), (2.7, "tired", *b4_AT, .60)]),
       go=dict(bus=[(-.3, 16.4, 2.1, 0), (3.8, 27., 2.1, 0, (.5, 0))]), eyes=dict(Y=[(0, "camera")]), fx=[rain(at=(10, 1, 0)), rain(n=120, at=(15, 1.5, 0))], focus=(9.85, -.2, 1.3), fstop=8.),
    sh(word("s7", None, -.1), "pat", "busstop", push((.25, 3.7, 1.18), (.14, -1.1, .90), 46, "the shadow offers the easiest thing in the world", by=.17),
       dict(S=[(-1, "e_pat0", *SEATS["shadow"]), (.30, "e_pat1", *SEATS["shadow"], .16), (.55, "e_pat0", *SEATS["shadow"], .2), (.95, "e_pat1", *SEATS["shadow"], .16), (1.2, "e_pat0", *SEATS["shadow"], .2), (1.55, "e_pat1", *SEATS["shadow"], .16)], Y=[(-.6, "b4_offer", 2.75, -.42, 180), (-.55, "b4_offer", .72, -.48, 180, 1.55), (1.05, "b4_offer", .66, -.48, 165, .3), (1.40, "b4_tempt", .66, -.48, 150, .45)]),
       vio=dict(S=1.3), smile=dict(S=[(0, .3), (1.0, .6)]), eyes=dict(S=[(0, "Y"), (1.45, "camera")]), focus="S", fstop=5.6, fx=[rain(at=(0, 1.4, 0)), breath(every=.7, size=.7)]),
]
