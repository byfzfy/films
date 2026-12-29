"""Part r1c: the scenes phone0, cold, whisper. Everything in ../shots.py can be used here as it is. New names begin with r1c_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
SHOTS = [
    sh(AT, "phone0", "room", push((1.46, -.66, 1.32), (1.42, .70, 1.12), 44, "close beside his cheek we read it with him", to=((1.38, -.36, 1.22), (1.36, .70, 1.05), 44)),
       Y((-1, "b4_phone", 1.80, .72, 180), (round(B, 3), "b4_phonehit", 1.80, .72, 180, .14), (round(B + .20, 3), "b4_phonesink", 1.80, .72, 180, .32)),
       look="roomcold", phone=[(0, "100"), (round(B, 3), "0")], size={"sphone": 1.25}, hold={"sphone": [(0, ("Y", "both", PHONE))]}, fstop=3.2, focus=(1.33, .70, 1.05), hit=[round(B, 3)], hitk=.3),
    sh(AT, "cold", "room", pull((.25, -3.6, 1.00), (0, .3, 1.42), 34, "the colder it gets, the smaller he is", by=.24),
       dict(Y=[(-1, "b4_kneel", *RUG), (H("cold", beat(41)) - .16, "b4_sag", *RUG, .24), (H("cold", beat(42)) - .20, "b4_fold", *RUG, .28), (H("cold", beat(43)) - .20, "b4_small", *RUG, .28)],
            S=[(-1, "stare", -1.02, 1.55, -65), (H("cold", beat(42)) - .10, "b4_loom", -.98, 1.04, -58, .75)]),   # it steps towards him, so the next picture finds it at his ear
       look=("night", "roomcold", 0, .8), grey=dict(Y=[(0, 0), (1.2, .55)]),
       scale=dict(S=[(0, 1), (.42, 1), (.54, 1.13), (.92, 1.13), (1.04, 1.27), (1.42, 1.27), (1.54, 1.40), (2., 1.44)]), eyes=dict(S=[(0, (0, 0, .9))]), vio=dict(S=[(0, 1), (1.9, 2.)]),
       smile=dict(S=1.), count=dict(at=NUM, size=.80, zero=-9, dim=.7), hold={"wpair": [(0, SHOES)]}, hit=[H("cold", beat(n)) for n in (41, 42, 43)], hitk=.35, fx=[dict(k="motes", n=40, col="#c8d4ff")]),
    sh(AT, "whisper", "room", push((-.42, -2.60, .84), (-.17, .1, 1.00), 32, "it comes close to his ear, so do we", to=((-.32, -2.45, .82), (.03, .1, .92), 32)),
       dict(Y=[(-1, "b4_fold", *RUG), (.02, "b4_sag", *RUG, .40), (.50, "b4_toshoe", *RUG, .46)], S=[(-1, "b4_bend0", *b4_SW), (-.04, "b4_ear", *b4_SW, .36), (.56, "b4_ear2", *b4_SW, .44)]),
       look="roomcold", grey=dict(Y=.55), smile=dict(S=.9), vio=dict(S=1.4), hold={"wpair": [(0, b4_SHOES)]}, focus="Y", fstop=4.,
       fx=[dict(k="motes", n=30, col="#c8d4ff"), dict(k="breath", who="S", t=.24, every=.42, size=.5)]),
]
