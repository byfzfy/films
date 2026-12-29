"""Part r1a: the scenes open, zero, tall, smile, turn, newshoe. Everything in ../shots.py can be used here as it is. New names begin with r1a_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # the shadow straightens and lifts its head to the number; it ducks when the number lands
    r1a_up=P_(hip=(.0, 0, .90), lean=.02, curl=.1, nod=-.30, yaw=.10, hands=sym(.02, .30, .86), feet=A.APART), r1a_duck=P_(hip=(-.07, 0, .80), lean=.30, curl=1.1, nod=.36, hands=sym(.18, .33, .98), feet=A.APART),
    # he shudders: shoulders up, the free arm comes to the body
    r1a_shud=P_(**{**_OV, "hip": (-.09, .02, .755), "lean": .33, "curl": 1.4, "nod": .52, "yaw": -.16, "side": .05, "brow": 1.4, "hands": two((.20, .13, .98), (.52, -.05, 1.02))}),
    # he breathes in and lets it out
    r1a_in=P_(**{**_OV, "hip": (-.02, 0, .87), "nod": .46, "lean": .14, "curl": .8, "brow": 1.2, "hands": two((-.05, .22, .82), (.55, -.05, 1.10))}),
    # the shadow laughs without a sound
    r1a_laugh=P_(hip=(.0, 0, .885), lean=.14, curl=.4, nod=.04, tilt=.16, side=.02, hands=sym(.24, .035, 1.15), feet=A.APART))
r1a_T = round(word("s4", None, -1.) - sec(26.6), 3); r1a_V = 26.     # length of "turn"; the shoe turns with one speed through both scenes (degrees a second)
SHOTS = [
    sh(0, "open", "room", push((-.50, -4.30, 1.55), (-.50, 1.35, 2.52), 28, "we sink from the huge breaking number down to the small person under it", to=((-.95, -3.15, 1.35), (-.62, .50, 1.62), 30)),
       dict(Y=[(-1, "b5_over", *BINAT), (.40, "b1_shield", *BINAT, .18), (1.15, "b1_peek", *BINAT, .40), (1.62, "b5_sag", *BINAT, .60)], S=[(-1, "b4_loom", *b1_SH), (.44, "r1a_up", *b1_SH, .32), (1.10, "b1_over", *b1_SH, 1.1)]),
       look=("roomgold", "roomcold", .5, 1.8), scale=dict(S=1.45), vio=dict(S=[(0, 2.6), (.6, 2.6), (1.8, 1.4)]), count=dict(**b1_BIG, burst=.40, dim=.68), gold=[(0, 1.), (.4, 1.), (1.3, 0)], shine=dict(Y=[(0, .12), (.4, .12), (1.5, 0)]), hold=SHOES, hit=[.40], hitk=.8, focus="Y", fstop=5.6, smile=dict(S=.2), eyes=dict(S=[(0, "Y")]),
       fx=[dict(k="sparks", t=.40, at=(-.6, 1.1, 4.0), n=40, size=1.8), dict(k="goldfall", t=.55, n=80, at=(-.6, .5, 0), box=(3.2, 1.3, 5.)), b1_RAIN, MOTES], shadowres=.7),
    sh(sec(9.6), "zero", "room", hold((-.10, -4.60, .40), (-.20, .60, 1.95), 33, "the camera lies on the floor and stays there: only the zero falls and only the shadow grows"),
       dict(Y=[(-1, "b5_sag", *BINAT), (.05, "b1_glance", *BINAT, .55), (b1_SLAM, "b1_crush", *BINAT, .16), (2.0, "b1_small", *BINAT, 1.1), (3.5, "b5_sag", *BINAT, 1.)], S=[(-1, "b4_loom", *b1_SH), (.12, "r1a_up", *b1_SH, .60), (b1_SLAM + .03, "r1a_duck", *b1_SH, .22), (1.55, "b4_loom", *b1_SH, .60), (2.2, "b1_over", *b1_SH, 1.9)]),
       look="roomcold", scale=dict(S=[(0, 1.45), (1.4, 1.45), (4.2, 1.75)]), vio=dict(S=[(0, 1.4), (1.4, 1.4), (4.2, 2.2)]),
       num=dict(t="0", at=[(0, (-.60, 1.35, 3.14)), (.22, (-.57, 1.35, 3.09)), (.42, (-.62, 1.35, 3.13)), (.60, (-.60, 1.35, 3.14)), (.90, (-.60, 1.35, 3.50))], size=2.35, lum=1.45, crack=[(0, .3), (.85, 1.)], light=.8, out=b1_SLAM - .08),
       count=dict(**b1_RED, burst=-9, zero=b1_SLAM), gold=[(0, .7), (.85, .7), (1.0, 0)], without=("alarm",),
       hold=dict(**SHOES, piecelow=[(0, b1_PIECE), (b1_SLAM + .02, b1_PIECE, .32, .09)], aclock=[(0, (1.28, 1.36, .51)), (b1_SLAM + .05, ("piecelow", b1_LIE), .50, .16, 1)], sphone=[(0, b1_PHONE)]), phone=[(0, "0")],
       hit=[b1_SLAM], hitk=1.2, smile=dict(S=[(0, .1), (2.2, .1), (3.6, .5)]), eyes=dict(S=[(0, "Y")]), focus="Y", fstop=5.6,
       fx=[dict(k="sparks", t=b1_SLAM, at=(-.6, 1.1, 3.6), n=44, size=1.8, col="#ff5a3c"), dict(k="goldfall", n=45, at=(-.6, .6, 0), box=(3., 1.2, 4.5)), b1_RAIN, MOTES], shadowres=.7),
    sh(sec(16.9), "tall", "room", hold((-1.98, -1.62, .28), (-.72, .40, 1.68), 24, "from below the shadow has no more room above its head; only the shadow comes nearer"), dict(Y=[(-1, "b2_hunch", *BINAT), (.25, "r1a_shud", *BINAT, .34), (.72, "b2_shiver", *BINAT, .30), (1.12, "r1a_shud", *BINAT, .26), (1.45, "b2_shiver", *BINAT, .40)], S=[(-1, "b2_ceil", .16, .50, 180), (.10, "b2_down", .16, .50, 180, 1.5)]), look="roomcold", soft=1.7, show=("ceiling",), scale=dict(S=1.75), hold=SHOES, vio=dict(S=2.6), smile=dict(S=.35), eyes=dict(S=[(0, "Y")]), num=dict(t="0", at=(-3.4, -2.6, .3), size=.8, red=1, lum=1.2, light=5.5), fstop=5.6, fx=[GREYM]),
    sh(word("s3", "And", -.1), "smile", "room", push((-3.05, -.45, 1.50), (-.70, .40, 1.72), 37, "past his bowed head we go to the one who enjoys it", to=((-2.25, -.42, 1.95), (-.25, .47, 2.14), 44), t=(.08, .80)), dict(Y=[(-1, "b5_sag", *BINAT), (.8, "b2_bow", *BINAT, 1.2), (2.05, "r1a_in", *BINAT, .75), (2.85, "b2_bow", *BINAT, .80), (3.7, "b5_sag", *BINAT, 1.)], S=[(-1, "b2_watch", -.10, .50, 180), (.55, "b2_fold", -.10, .50, 180, 1.1), (2.3, "b2_enjoy", -.10, .50, 180, .90), (3.25, "r1a_laugh", -.10, .50, 180, .20), (3.47, "b2_enjoy", -.10, .50, 180, .20), (3.69, "r1a_laugh", -.10, .50, 180, .20), (3.91, "b2_enjoy", -.10, .50, 180, .45)]), look="roomcold", soft=1.3, vio=dict(S=1.6), scale=dict(S=1.45), smile=dict(S=[(0, 0), (.9, 0), (2.1, .6), (3.0, .6), (4.0, 1)]), hold=SHOES, focus=[(0, "Y"), (.5, "Y"), (1.3, "S")], fstop=2.8, eyes=dict(S=[(0, "Y"), (2.5, "camera")]), fx=[GREYM]),
    sh(sec(26.6), "turn", "room", hold((-1.85, -.95, .88), (-1.85, .33, .80), 66, "the worn shoe turns, and time turns with it"), dict(), look="roomcold", soft=1.6, without=("bin",), hold=dict(dshoe=[(0, b2_SHOE(-70 + r1a_V * r1a_T)), (.001, b2_SHOE(-70), r1a_T, 1e-6)]), count=dict(**b2_RED, dim=.5), focus=(-1.85, .33, .9), fstop=2., fx=[GREYM]),
    sh(word("s4", None, -1.), "newshoe", "room", hold((-1.85, -.95, .88), (-1.85, .33, .80), 66, "exactly the same picture, but the shoe is new"), dict(), look="roomgrey", later="a hundred days earlier: grey morning light, the shoe has never been worn", soft=2.0, drain=.4, without=("bin",), hold=dict(dnew=[(0, b2_SHOE(-70)), (.001, b2_SHOE(-70 - r1a_V * 1.6), 1.6, 1e-6), (1.61, b2_SHOE(-150, .30), 1.05)]), focus=(-1.85, .33, .9), fstop=2., fx=[MOTES]),
]
