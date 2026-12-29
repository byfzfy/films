"""Part b1: the scenes open, rim, farhill, zero. Everything in ../shots.py can be used here as it is. New names begin with b1_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # the number bursts: knees give, the free arm goes over the head, the shoes stay in the right hand over the bin
    b1_shield=P_(**{**_OV, "hip": (-.07, 0, .775), "lean": .30, "nod": .62, "brow": 1.3, "wide": 1.2, "hands": two((.15, .19, 1.72), (.51, -.05, 1.07))}),
    b1_peek=P_(**{**_OV, "hip": (-.05, 0, .80), "lean": .24, "nod": .40, "yaw": -.25, "brow": 1.2, "wide": 1.1, "hands": two((.17, .22, 1.52), (.53, -.05, 1.075))}),
    # he turns his head up to the last gold behind him
    b1_glance=P_(**{**_OV, "hip": (-.02, 0, .865), "lean": .06, "curl": .4, "nod": -.34, "yaw": -.95, "brow": 1.1, "wide": 1.2, "hands": two((-.02, .21, .80), (.54, -.05, 1.10))}),
    # the red 0 lands: head between the shoulders, fist at the chest
    b1_crush=P_(**{**_OV, "hip": (-.08, 0, .745), "lean": .34, "curl": 1.4, "nod": .72, "yaw": 0., "brow": 1.4, "wide": .7, "hands": two((.17, .15, 1.08), (.50, -.05, 1.02))}),
    b1_small=P_(**{**_OV, "hip": (-.06, 0, .79), "lean": .28, "curl": 1.3, "nod": .60, "brow": 1.2, "hands": two((.03, .19, .78), (.53, -.05, 1.045))}),
    # the shadow bends over him
    b1_over=P_(hip=(-.05, 0, .85), lean=.38, curl=1.1, nod=.36, hands=sym(.20, .27, .84), feet=A.APART))
b1_BIG = dict(at=(-.50, 1.35, 4.66), size=2.40)          # the 100 over the whole room, free between him and the shadow
b1_RED = dict(at=(-.60, 1.35, 4.32), size=2.12)          # the red 0
b1_SH = (1.85, -.25, 180)                                # the shadow, in front of the bed
b1_PHONE = (-.02, 2.46, 1.005, 72)                       # his phone leans on the window
b1_PIECE = (.55, .35, 0, 40)
b1_LIE = (TR((.55, .35, 0)) @ RZ(math.radians(40))).inverted() @ TR((.90, .02, .115)) @ RY(1.45)      # the clock on its side, counted from the golden piece
b1_w = lambda w: round(word("s1", w) - word("s1", "This") + .1, 2)      # second of the scene farhill at which a word begins
b1_RAIN = dict(k="storm", n=130, at=(.35, 4.6, 0), box=(2.4, 1.2, 5), slant=.10)
b1_SLAM = .95
SHOTS = [
    sh(0, "open", "room", push((-.50, -4.30, 1.55), (-.50, 1.35, 2.52), 28, "we sink from the huge breaking number down to the small person under it", to=((-.95, -3.15, 1.35), (-.62, .50, 1.62), 30)),
       dict(Y=[(-1, "b5_over", *BINAT), (.40, "b1_shield", *BINAT, .18), (1.15, "b1_peek", *BINAT, .40), (1.62, "b5_sag", *BINAT, .60)], S=[(-1, "b4_loom", *b1_SH), (.9, "b1_over", *b1_SH, 1.3)]),
       look=("roomgold", "roomcold", .5, 1.8), scale=dict(S=1.45), count=dict(**b1_BIG, burst=.40, dim=.68), gold=[(0, 1.), (.4, 1.), (1.3, 0)], shine=dict(Y=[(0, .12), (.4, .12), (1.5, 0)]), hold=SHOES, hit=[.40], hitk=.8, focus="Y", fstop=5.6, smile=dict(S=.2), eyes=dict(S=[(0, "Y")]),
       fx=[dict(k="sparks", t=.40, at=(-.6, 1.1, 4.0), n=40, size=1.8), dict(k="goldfall", t=.55, n=80, at=(-.6, .5, 0), box=(3.2, 1.3, 5.)), b1_RAIN, MOTES], shadowres=.7),
    sh(sec(2.8), "rim", "room", hold((-2.45, -1.12, .86), (-1.68, .28, 1.06), 46, "we stand at the bin and see how little holds the shoes"), dict(Y=[(-1, "b5_sag", *BINAT), (.15, "b5_over", *BINAT, .7)]), look="roomcold", hold=SHOES, fingers=dict(Y=("R", 1)), lit=dict(wpair=.02), focus=(-1.85, .28, .98), fstop=2.8, count=dict(**b1_BIG, burst=-1.8), fx=[dict(k="goldfall", n=50, at=(-1.6, .5, 0), box=(1.6, .7, 3.)), GREYM]),
    sh(word("s1", "This", -.1), "farhill", "room", push((-1.72, -1.15, 1.34), (.05, 2.6, 1.72), 45, "past the shoe we come to the phone, and behind the phone stands the hill", to=((-.50, .88, 1.36), (.24, 2.6, 1.53), 42), t=(.06, .95), ease=(.35, .55), hand=.15), dict(), look="roomcold", without=("curtain", "outside"), show=("hillwin",),
       hold=dict(dshoe=[(0, (-1.62, -.42, 1.71, 200)), (.01, (-1.62, -.42, 1.71, 250), 4.5)], sphone=[(0, b1_PHONE)]), phone=[(0, "dark"), (b1_w("number"), "0")], lit=dict(dshoe=.03),
       focus=[(0, (-1.62, -.42, 1.40)), (.40, (-1.62, -.42, 1.40)), (.90, b1_PHONE[:3]), (b1_w("couldn't"), b1_PHONE[:3]), (b1_w("couldn't") + .7, (1.8, 6.7, 1.9))], fstop=1.8, fx=[dict(b1_RAIN, n=170)]),
    sh(sec(9.6), "zero", "room", hold((-.10, -4.60, .40), (-.20, .60, 1.95), 33, "the camera lies on the floor and stays there: only the zero falls and only the shadow grows"),
       dict(Y=[(-1, "b5_sag", *BINAT), (.05, "b1_glance", *BINAT, .55), (b1_SLAM, "b1_crush", *BINAT, .16), (2.0, "b1_small", *BINAT, 1.1), (3.5, "b5_sag", *BINAT, 1.)], S=[(-1, "b4_loom", *b1_SH), (1.7, "b1_over", *b1_SH, 2.2)]),
       look="roomcold", scale=dict(S=[(0, 1.45), (1.4, 1.45), (4.2, 1.75)]), vio=dict(S=[(0, 1.), (1.4, 1.), (4.2, 1.7)]),
       num=dict(t="0", at=[(0, (-.60, 1.35, 3.14)), (.22, (-.57, 1.35, 3.09)), (.42, (-.62, 1.35, 3.13)), (.60, (-.60, 1.35, 3.14)), (.90, (-.60, 1.35, 3.50))], size=2.35, lum=1.45, crack=[(0, .3), (.85, 1.)], light=.8, out=b1_SLAM - .08),
       count=dict(**b1_RED, burst=-9, zero=b1_SLAM), gold=[(0, .7), (.85, .7), (1.0, 0)], without=("alarm",),
       hold=dict(**SHOES, piecelow=[(0, b1_PIECE), (b1_SLAM + .02, b1_PIECE, .32, .09)], aclock=[(0, (1.28, 1.36, .51)), (b1_SLAM + .05, ("piecelow", b1_LIE), .50, .16, 1)], sphone=[(0, b1_PHONE)]), phone=[(0, "0")],
       hit=[b1_SLAM], hitk=1.2, smile=dict(S=[(0, .1), (2.2, .1), (3.6, .5)]), eyes=dict(S=[(0, "Y")]), focus="Y", fstop=5.6,
       fx=[dict(k="sparks", t=b1_SLAM, at=(-.6, 1.1, 3.6), n=44, size=1.8, col="#ff5a3c"), dict(k="goldfall", n=45, at=(-.6, .6, 0), box=(3., 1.2, 4.5)), b1_RAIN, MOTES], shadowres=.7),
]
