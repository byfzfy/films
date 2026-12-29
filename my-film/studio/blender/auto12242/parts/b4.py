"""Part b4: the scenes asleep, phone0, cold, whisper, tobin. Everything in ../shots.py can be used here as it is. New names begin with b4_ . See studio/tools/parts.py."""
import motion
from storykit import P, PO, sym
from cinema import *
b4_FEET = sym(-.46, .11, .03)                               # he kneels: the feet never move
b4_LIE = dict(hip=(0, 0, .14), lean=-1.48, curl=.1, feet=sym(.80, .09, .02), el=[(0, 1, .1), (.6, .8, -.3)], wide=.3, brow=.3)
b4_KN = dict(feet=b4_FEET, toe=(1.2, 1.2), brow=1.)
b4_SEAT = dict(hip=(0, 0, .604), feet=A.SEAT)
b4_SHOES = (.38, -.46, 0, -35)                              # in reach of his hand while the shadow whispers
b4_SW = (-1.01, .65, -35)                                   # from here the shadow's mouth points at his ear
POSES = dict(
    # asleep: right arm lies on the edge of the bed, comes up for the clock, falls down limp, and he turns away
    b4_sleep=P_(**b4_LIE, yaw=-.95, nod=.25, hands=two((.02, .17, .12), (-.46, -.64, .12))),
    b4_sleepup=P_(**b4_LIE, yaw=-1.05, nod=.30, hands=two((.02, .17, .12), (-.40, -.54, .46))),
    b4_sleepoff=P_(**b4_LIE, yaw=.55, nod=.10, hands=two((.02, .17, .12), (-.46, -.65, .09))),
    # phone0
    b4_phone=P_(**b4_SEAT, lean=.14, curl=.7, nod=.28, brow=.2, hands=sym(.46, .045, .91)),
    b4_phonehit=P_(**b4_SEAT, lean=.10, curl=.5, nod=.22, brow=1., wide=1.3, hands=sym(.47, .045, .89)),
    b4_phonesink=P_(**b4_SEAT, lean=.27, curl=1.2, nod=.44, brow=1., hands=sym(.45, .045, .80)),
    # cold: three bass hits press him to the floor
    b4_kneel=P_(**b4_KN, hip=(-.10, 0, .47), lean=.10, curl=.6, nod=.32, hands=sym(.12, .20, .46)),
    b4_sag=P_(**b4_KN, hip=(-.12, 0, .44), lean=.40, curl=1.2, nod=.50, hands=sym(.24, .19, .32)),
    b4_fold=P_(**b4_KN, hip=(-.18, 0, .39), lean=.90, curl=1.2, nod=.48, hands=sym(.34, .17, .09)),
    b4_small=P_(**b4_KN, hip=(-.24, 0, .34), lean=1.10, curl=1.4, nod=.60, hands=sym(.42, .14, .06)),
    b4_loom=P_(hip=(-.02, 0, .86), lean=.24, curl=.9, nod=.30, hands=sym(.12, .26, .90), feet=A.APART),
    # whisper
    b4_bowed=P_(**b4_KN, hip=(-.11, 0, .45), lean=.26, curl=1., nod=.30, hands=sym(.18, .20, .40)),
    b4_toshoe=P_(**b4_KN, hip=(-.05, 0, .45), lean=.72, curl=1.2, nod=.26, yaw=.06, hands=two((.24, .20, .22), (.56, .0, .19))),
    b4_bend0=P_(hip=(-.18, 0, .74), lean=.66, curl=.5, nod=-.05, hands=two((.34, .30, .66), (.22, -.24, .60)), feet=A.STEP),
    b4_ear=P_(hip=(-.10, 0, .66), lean=.92, curl=.6, nod=-.12, hands=two((.38, .32, .56), (.30, -.24, .52)), feet=A.STEP),
    b4_ear2=P_(hip=(-.06, 0, .60), lean=1.04, curl=.7, nod=-.16, hands=two((.38, .32, .50), (.30, -.24, .48)), feet=A.STEP),
    # tobin: the shoes are held away from the body, so they never touch the legs
    b4_slump=P_(hip=(-.03, 0, .845), lean=.26, curl=1.3, nod=.34, brow=1., hands=two((.04, .19, .76), (.38, -.20, .86))))
b4_busy = SMO.BUSY.add("b4_slump")                          # this hand carries something and does not swing with the steps
SHOTS = [
    sh(AT, "asleep", "room", push((.05, -1.0, 1.30), (1.76, 1.45, .68), 28, "the clock shouts and only the light moves", by=.15),
       Y((-3, "b4_sleep", 2.28, 1.25, -90), (.10, "b4_sleepup", 2.28, 1.25, -90, .40), (round(2 * B - .22, 3), "b4_sleep", 2.28, 1.25, -90, .20), (round(2 * B + .06, 3), "b4_sleepoff", 2.28, 1.25, -90, .40)),
       z=dict(Y=.44), look="roommorn", quilt=1, noblob=1, ring=[(0, 1.52)], patch=[(0, 0), (1.5, 1)], hold={"wpair": [(0, (1.10, .55, 0, 200))]},
       fx=[dict(k="ring", t=round(B * i, 3), at=(1.28, 1.34, .70), size=.26, dur=.42, col="#ffe2a0") for i in range(3)]),
    sh(AT, "phone0", "room", push((1.46, -.66, 1.32), (1.42, .70, 1.12), 44, "close beside his cheek we read it with him", to=((1.38, -.36, 1.22), (1.36, .70, 1.05), 44)),
       Y((-1, "b4_phone", 1.80, .72, 180), (round(B, 3), "b4_phonehit", 1.80, .72, 180, .14), (round(B + .20, 3), "b4_phonesink", 1.80, .72, 180, .32)),
       look="roomcold", phone=[(0, "100"), (round(B, 3), "0")], size={"sphone": 1.25}, hold={"sphone": [(0, ("Y", "both", PHONE))]}, fstop=3.2, focus=(1.33, .70, 1.05), hit=[round(B, 3)], hitk=.3),
    sh(AT, "cold", "room", pull((.25, -3.6, 1.00), (0, .3, 1.42), 34, "the colder it gets, the smaller he is", by=.24),
       dict(Y=[(-1, "b4_kneel", *RUG), (H("cold", 20.59) - .16, "b4_sag", *RUG, .24), (H("cold", 21.26) - .20, "b4_fold", *RUG, .28), (H("cold", 21.91) - .22, "b4_small", *RUG, .28)],
            S=[(-1, "stare", -1.02, 1.55, -65), (H("cold", 21.26) - .10, "b4_loom", -1.02, 1.55, -65, .60)]),
       look=("roomdark", "roomcold", 0, .8), grey=dict(Y=[(0, 0), (1.2, .55)]),
       scale=dict(S=[(0, 1), (.48, 1), (.60, 1.10), (1.15, 1.10), (1.27, 1.22), (1.48, 1.22), (1.60, 1.34), (1.80, 1.34), (1.92, 1.44)]), eyes=dict(S=[(0, (0, 0, .9))]), vio=dict(S=[(0, 1), (1.9, 2.)]),
       smile=dict(S=1.), count=dict(at=NUM, size=.80, zero=-9, dim=.7), hold={"wpair": [(0, SHOES)]}, hit=[H("cold", t) for t in (20.59, 21.26, 21.59, 21.91)], hitk=.35, fx=[dict(k="motes", n=40, col="#c8d4ff")]),
    sh(AT, "whisper", "room", push((-.42, -2.60, .84), (-.17, .1, 1.00), 32, "it comes close to his ear, so do we", to=((-.32, -2.45, .82), (.03, .1, .92), 32)),
       dict(Y=[(-1, "b4_bowed", *RUG), (.50, "b4_toshoe", *RUG, .46)], S=[(-1, "b4_bend0", *b4_SW), (-.04, "b4_ear", *b4_SW, .36), (.56, "b4_ear2", *b4_SW, .44)]),
       look="roomcold", grey=dict(Y=.55), smile=dict(S=[(0, .6), (.4, .9)]), vio=dict(S=1.4), hold={"wpair": [(0, b4_SHOES)]}, focus="Y", fstop=4.,
       fx=[dict(k="motes", n=30, col="#c8d4ff"), dict(k="breath", who="S", t=.24, every=.42, size=.8)]),
    sh(AT, "tobin", "room", push((-2.75, -1.90, .56), (-1.22, .28, .98), 28, "the bin waits in front, and he comes to it by himself", by=.04),
       Y((-.40, "b4_slump", .15, .14, 180), (-.30, "b4_slump", -1.30, .28, 180, 1.20)), gait=dict(Y="heavy"),
       look="roomcold", grey=dict(Y=.5), hold={"wpair": [(0, ("Y", "hangR", GRIP))]}, focus="Y", fstop=4., fx=[dict(k="motes", n=26, col="#c8d4ff")]),
]
