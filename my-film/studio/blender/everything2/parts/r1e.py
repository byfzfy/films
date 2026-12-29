"""Part r1e: the scenes turnbook, page2, throw, swing, fourout. Everything in ../shots.py can be used here as it is. New names begin with r1e_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# the fourth one is held under the arm: the arm goes over the back and the hand grips the outer side, it no longer comes out through the belly
r1e_ARM = dict(hands=two((-.17, .57, 1.02), (.20, -.44, 1.46)), el=[(-.2, .6, .9), (-.1, .5, -1.)], wr=(None, (.2, -.3, -1.1)), feet=A.APART)
r1e_load = P(**r1e_ARM, lean=.04, nod=.0)
r1e_fish = P(**{**r1e_ARM, "hands": two((-.17, .57, 1.02), (.25, -.42, 1.49))}, lean=.04, nod=.10, yaw=-.55, tilt=.06)       # turns to the bowl: is the fish all right?
r1e_fish1 = P(**{**r1e_ARM, "hands": two((-.17, .57, 1.02), (.27, -.41, 1.53))}, lean=.03, nod=-.06, yaw=-.35, tilt=-.14)
# legs that kick a little lower: straight behind her the knee did not know to which side it bends
r1e_un0 = P(**_SW, lean=1.50, curl=.5, nod=-.55, hands=two((.54, .15, .44), (.50, -.13, .42)), feet=two((-.60, .09, .56), (-.46, -.09, .36)), toe=(1., 1.))
r1e_un1 = P(**_SW, lean=1.50, curl=.6, nod=-.48, hands=two((.48, .15, .43), (.56, -.13, .44)), feet=two((-.46, .09, .36), (-.60, -.09, .56)), toe=(1., 1.))
r1e_CLIPS = dict(r1e_kick=_shk(r1e_un0, r1e_un1, .84))
r1e_cower = P(hip=(-.08, 0, .60), lean=.42, curl=1.2, nod=.40, hands=sym(.16, .15, 1.42), feet=sym(0, .10, 0), el=[(.45, .6, -.6)] * 2)      # arms over the head, elbows in front
r1e_POSES = dict(r1e_cower=r1e_cower,r1e_load=r1e_load, r1e_fish=r1e_fish, r1e_fish1=r1e_fish1)
r1e_reg = [A.POSES.update(r1e_POSES), A.POSES.update({k: dict(A.BASE, sig=str(v)) for k, v in r1e_CLIPS.items()}), A.CLIPS.update(r1e_CLIPS), A.AIRY.update({"r1e_kick"}), SMO.BUSY.update({*r1e_POSES, *r1e_CLIPS})]
SHOTS = [
    sh(sec(112), "turnbook", "kitchen", rack((-3.90, -.10, 1.20), (-.60, .72, .92), 82, "somebody did notice, and starts a second list", 1.40, 3.75, .10, .4),
       dict(YK=[st("b7_sip1", *SEATL), (.9, "b7_cup0", *SEATL, .6)], JK=[st("b7_turn0", *STOOL, 215), (.05, "b7_turn1", *STOOL, 215, .3), (.4, "b7_turn0", *STOOL, 215, .2), (.66, "b7_write", *STOOL, 215, .18), (1.38, "b7_up", *STOOL, 215, .25)], G=[st("b7_wash", 1.9, 1.40, 90)]),
       look="kitthin", show=("stool",), z=dict(YK=ZKL, JK=ZST), fire=.8, fingers=b7_GRIP, eyes=dict(JK=[(0, (-.6, .0, .4)), (1.38, (-2.62, .55, 1.0))]),
       hold=dict(cup=[(0, ("YK", "both", b7_CUP))], nbclosed=[(0, ("JK", "both", NBC)), (.08, ("JK", "both", NBC @ RX(PI)), .42), (.62, AWAY)], nbblank=[(0, AWAY), (.62, ("JK", "both", NB))], pencil=[(0, ("JK", "R", PENCIL))]), size=dict(nbclosed=KID, nbblank=KID), fx=[dict(k="steam", t=0, at=("YK", "R"), size=.7)], fstop=2.0),
    sh(sec(113.8), "page2", "kitchen", push((.02, .34, 1.32), (.17, .35, .63), 36, "the same page as before, with the opposite title", by=.12), dict(JK=[st("b8_page", -.30, .35, 0)]), look="kitthin", show=("stool",), z=dict(JK=.02), lay=dict(nbback=[(0, (.17, .35, .62, 0, -7, 0))], pencil=b8_PENCIL), size=dict(pencil=KID), fstop=5.6),
    sh(word("s20", None, -.1), "throw", "garden", hold((-.90, -2.75, 1.0), (-.30, 1.66, 1.33), 37, "he wins, and she is the one who gets the snow"),
       dict(YK=[st("b8_calm", *b8_YK), (.11, "b8_jolt", *b8_YK, .09), (.21, "b8_calm", *b8_YK, .14), (.36, "k_throw0", *b8_YK, .30), (.71, "k_throw1", *b8_YK, .12), (1.02, "b8_after", *b8_YK, .45)],
            JK=[st("k_throw1", *b8_JT), (.08, "k_throw0", *b8_JT, .20), (.30, "k_throw1", *b8_JT, .10), (.58, "b8_glad", *b8_JT, .22), (.98, "b8_above", *b8_JT, .14), (1.20, "r1e_cower", *b8_JT, .18)]), look="white", show=("treesnow",),
       hold=dict(snowball1=[(-.2, (1.2, 2.1, 1.0)), (-.16, (-1.40, .24, .80), .27, .1), (.11, AWAY)], snowball2=[(0, AWAY), (.12, ("JK", "hangR", TR((0, 0, .08)))), (.37, (-1.48, .24, 1.14), .19, .10), (.56, AWAY)],
                 snowball=[(0, ("YK", "hangR", TR((.02, 0, -.08)))), (.40, ("YK", "hangR", TR((-.02, 0, .09))), .2), (.78, (1.35, 2.65, 2.85), .20, .12), (.98, AWAY)], snowball3=[(0, AWAY), (1.62, ("JK", "head", TR((0, 0, .24))))]),
       size=dict(snowball=.8, snowball1=.75, snowball2=.75, snowball3=1.5), swap=[(.98, "treesnow", "nothing")], hit=[1.45], hitk=.8,
       fx=[*b8_burst(.10, (-1.38, .22, .80), .45), *b8_burst(.56, (-1.48, .20, 1.14), .5), dict(k="dust", t=.97, at=(1.35, 2.65, 2.9), size=1.3, col="#f6f9ff", n=16), dict(k="heap", t=.98, at=(1.5, 2.55, 2.2)), dict(k="heap", t=1.04, at=(1.4, 2.35, 2.0), size=.8), dict(k="dust", t=1.55, at=(1.5, 2.1, .7), size=1.4, col="#f6f9ff", n=16), snow(50)]),
    sh(word("s20", "You", -.1, 1), "swing", "garden", push((4.50, -2.10, 1.05), (6.62, .85, .92), 40, "nobody asks him any more, and the picture gets empty", to=((4.40, -4.70, 1.60), (6.45, .80, .85), 41), t=(.12, 1.), _n="pull"),
       dict(YK=[st("b8_offer", *b8_SW), (.35, "b8_offer1", *b8_SW, .7), (1.45, "b8_behind", *b8_SW, .55), (2.35, "b8_offer", *b8_SW, .5), (3.0, "b8_lower", *b8_SW, .7), (3.75, "b8_sunk", *b8_SW, .8)]), look="white", show=("prints",), swing=[(0, 1), (4.6, .03)],
       hold=dict(snowball=[(0, ("YK", "hangL", TR((.05, 0, .09)))), (3.05, ("YK", "hangL", TR((.03, 0, -.09))), .5), (3.72, (6.02, .79, .05), .26)]), size=dict(snowball=.8), fx=[snow(60), breath("YK", 1.5), dict(k="dust", t=3.97, at=(6.02, .79, .02), size=.3, col="#f6f9ff", n=8)]),
    sh(word("s21", "and", -.1), "fourout", "fire", travel([(0, *b9_DOORCAM), (.52, (1.05, -4.85, .92), (.62, -.5, 1.12), 40), (.68, (1.05, -4.85, .92), (.62, -.5, 1.12), 40), (1, (.42, -3.95, 1.12), (.20, -1.6, 1.20), 42)], "the camera backs away before him, waits for the roof, then comes near: he only looks after the fish", hand=.2),
       dict(Y=[st("r1e_load", *b9_P0, -90), (b9_T0, "r1e_load", *b9_P1, -90, b9_T), (3.90, "r1e_fish", *b9_P1, -90, .5), (4.85, "r1e_fish1", *b9_P1, -90, .5)], A=b9_ride((.22, .08), "b9_hang", (4.25, "b9_overup")), B=b9_ride((-.22, .08), "b9_hang@.85+.4"), b9_C=b9_ride((0, .30), "b9_back"), b9_D=b9_ride((.36, .34), "r1e_kick")),
       look=b9_HOT, focus="Y", scale=dict(Y=.84, A=.74, B=.74, b9_C=.76, b9_D=.76), z=dict(A=b9_bob(.62), B=b9_bob(.63), b9_C=b9_bob(.50), b9_D=b9_bob(.14)), ride={n: dict(t=0) for n in ("A", "B", "b9_C", "b9_D")}, noblob=1, eyes=dict(Y=[(0, "camera"), (3.75, (-.02, -1.8, 1.42))], b9_C=[(0, "camera"), (3.15, (2.5, 2.4, 2.0)), (4.7, "camera")]),
       # it sags, then it drops in six pictures behind smoke; once it lies inside it is taken away, or its edge would cut through the front wall and the windows
       roofdown=[(0, 0), (2.75, 0), (2.90, .10), (3.10, .12), (3.31, 1)], swap=[(3.30, "roof", "nothing")], hit=[3.32], hitk=.8,
       hold=dict(bowl=[(0, b9_BOWL(0)), (1.1, b9_BOWL(90), .4), (2.3, b9_BOWL(180), .4), (4.05, b9_BOWL(270), .35), (4.75, b9_BOWL(360), .35)]),
       size=dict(bowl=1.3), fx=b9_burn(dict(k="halo", at=("Y", "R"), t=.8, dur=1.2, dz=.17, r=.34, a=.55, col="#a8e4ff"), dict(k="embers", t=0, n=80), dict(k="sparks", t=3.3, at=(-1.5, 2.6, 3.0), n=40, size=1.6), dict(k="sparks", t=3.3, at=(1.8, 2.6, 3.0), n=40, size=1.6), *[dict(k="dust", t=t, at=(x, y, z), n=18, size=k, col="#4a3438") for t, x, y, z, k in ((3.12, -2.6, 1.9, 2.9, 1.7), (3.14, -.9, 1.9, 3.0, 1.6), (3.12, .9, 1.9, 2.9, 1.7), (3.14, 2.6, 1.9, 3.0, 1.6), (3.3, -2., 2.6, 3.1, 3.), (3.3, 2., 2.6, 3.1, 3.))], *[dict(k="flames", t=3.36 + .05 * i, at=(x, 3.0, 3.12), n=13, w=.55, size=1.25 + .35 * (i % 2)) for i, x in enumerate((-2.6, -1.3, .0, 1.3, 2.6))])),
]
