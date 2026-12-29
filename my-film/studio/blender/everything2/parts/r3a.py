"""Part r3a: the scenes allnight, fourout. Everything in ../shots.py can be used here as it is. New names begin with r3a_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# ---- allnight: he cools the burnt hand on the window, takes it to his chest because it hurts, and puts it back. The near arm lies long on the blanket
r3a_L = (.06, .34, .10)
def r3a_lie(knee, **k): return b3_P(**b3_LIE, feet=[(.76, .13, .02), (.62 - knee, -.10, .02)], **k)
def r3a_sit(**k): return P(**{"hip": (0, 0, .56), "feet": [(.40, .11, 0), (.40, -.11, 0)], "hands": [(.31, .17, .71), (.43, -.28, .885)], **k})
# ---- fourout: one on his shoulders, one over his left shoulder, two on their own feet. The arm with the bowl is free, so everybody sees who holds it
r3a_ARM = dict(el=[(-.1, 1, -.5), (-.1, -.8, -.8)], feet=A.APART)
r3a_HOLD = (.31, .36, 1.06)
r3a_UP = dict(hip=(0, 0, .92), feet=two((.52, .19, .44), (.52, -.19, .44)), toe=(.6, .6))
r3a_B0, r3a_B1, r3a_D0, r3a_D1 = (-.20, 2.95), (-.72, -1.30), (.0, 4.12), (1.20, -1.30)
POSES = dict(
    r3a_win=r3a_lie(0, yaw=-.75, nod=.10, hands=[r3a_L, b3_win(.20, .90)]),
    r3a_hurt=r3a_lie(.16, yaw=-.30, nod=.42, hands=[(-.10, .20, .34), (-.26, -.06, .50)]),
    r3a_hurt1=r3a_lie(.20, yaw=-.20, nod=.50, hands=[(-.12, .18, .36), (-.24, -.02, .46)]),
    r3a_win1=r3a_lie(.05, yaw=-.85, nod=.14, hands=[r3a_L, b3_win(.205, .84)]),
    r3a_nod=r3a_sit(lean=.24, curl=1.3, nod=.86, tilt=.12),
    r3a_wake=r3a_sit(lean=-.02, curl=.3, nod=.16, yaw=-.35, tilt=-.04, hands=[(.27, .20, .74), (.43, -.28, .885)]),
    r3a_near=r3a_sit(lean=.30, curl=.6, nod=.30, yaw=-.40, tilt=.05, hands=[(.36, .14, .72), (.43, -.28, .885)]),
    r3a_load=P(**r3a_ARM, lean=.04, nod=.0, hands=two(r3a_HOLD, (.34, -.44, 1.50))),
    r3a_fish=P(**r3a_ARM, lean=.04, nod=.10, yaw=-.55, tilt=.06, hands=two(r3a_HOLD, (.35, -.43, 1.52))),
    r3a_fish1=P(**r3a_ARM, lean=.03, nod=-.06, yaw=-.35, tilt=-.14, hands=two(r3a_HOLD, (.35, -.43, 1.55))),
    r3a_up=P(**r3a_UP, lean=.06, nod=.10, hands=sym(.20, .26, 1.02)),
    r3a_wave=P(**r3a_UP, lean=-.04, nod=-.05, tilt=.10, hands=two((.10, .42, 1.86), (.20, -.26, 1.02))),
    r3a_wave1=P(**r3a_UP, lean=-.02, nod=-.02, tilt=-.06, hands=two((.10, .58, 1.74), (.20, -.26, 1.02))),
    r3a_knees=P(hip=(-.10, 0, .84), lean=.70, curl=.5, nod=-.10, hands=sym(.20, .15, .60), feet=A.APART),
    r3a_knees1=P(hip=(-.09, 0, .86), lean=.60, curl=.3, nod=-.22, hands=sym(.20, .15, .61), feet=A.APART))
BUSY = {"r3a_win", "r3a_hurt", "r3a_hurt1", "r3a_win1", "r3a_nod", "r3a_wake", "r3a_near", "r3a_load", "r3a_fish", "r3a_fish1", "r3a_up", "r3a_wave", "r3a_wave1", "r3a_knees", "r3a_knees1"}
r3a_reg = [A.AIRY.update({"r3a_up", "r3a_wave", "r3a_wave1"}), SMO.BUSY.update({"r3a_win", "r3a_hurt", "r3a_hurt1", "r3a_win1", "r3a_nod", "r3a_wake", "r3a_near", "r3a_load", "r3a_fish", "r3a_fish1", "r3a_up", "r3a_wave", "r3a_wave1", "r3a_knees", "r3a_knees1"})]
SHOTS = [
    sh(word("s6", "and", -.1), "allnight", "attic", hold((.05, -.45, 1.55), (.52, 1.80, .80), 43, "the whole night in one still picture: one is awake, one stays"),
       dict(YK=[st("r3a_win", *b3_BED), (.25, "r3a_hurt", *b3_BED, .55), (.90, "r3a_hurt1", *b3_BED, .35), (1.30, "r3a_hurt", *b3_BED, .30), (1.75, "r3a_win1", *b3_BED, .75), (2.60, "r3a_win", *b3_BED, .60)],
            G=[st("b3_doze", *b3_CHAIR), (.05, "r3a_nod", *b3_CHAIR, .75), (.95, "r3a_wake", *b3_CHAIR, .28), (1.50, "r3a_near", *b3_CHAIR, .60), (2.35, "b3_doze2", *b3_CHAIR, .80)]), z=dict(YK=.50, G=-.03)),
    sh(word("s21", "and", -.1), "fourout", "fire", travel([(0, *b9_DOORCAM), (.52, (1.05, -4.85, .92), (.62, -.5, 1.12), 40), (.68, (1.05, -4.85, .92), (.62, -.5, 1.12), 40), (1, (.42, -3.95, 1.12), (.20, -1.6, 1.20), 42)], "the camera backs away before him, waits for the roof, then comes near: he only looks after the fish", hand=.2),
       dict(Y=[st("r3a_load", *b9_P0, -90), (b9_T0, "r3a_load", *b9_P1, -90, b9_T), (3.90, "r3a_fish", *b9_P1, -90, .5), (4.85, "r3a_fish1", *b9_P1, -90, .5)], A=b9_ride((.31, .08), "b9_hang", (4.25, "b9_overup")),
            B=[st("stand", *r3a_B0, -97), (b9_T0, "stand", *r3a_B1, -97, b9_T), (3.70, "r3a_knees", *r3a_B1, -80, .45), (4.25, "r3a_knees1", *r3a_B1, -72, .40), (4.75, "r3a_knees", *r3a_B1, -72, .40)],
            b9_C=b9_ride((0, .27), "r3a_up", (4.0, "r3a_wave")) + [(4.55, "r3a_wave1", b9_P1[0], b9_P1[1] + .27, -90, .35), (4.95, "r3a_wave", b9_P1[0], b9_P1[1] + .27, -90, .35)],
            b9_D=[st("stand", *r3a_D0, -78), (b9_T0, "stand", *r3a_D1, -78, b9_T), (3.70, "r2a_cough1", *r3a_D1, -88, .35), (4.10, "r2a_cough", *r3a_D1, -92, .30), (4.55, "r2a_look", *r3a_D1, -100, .5)]),
       gait=dict(b9_D="walk", B="walk"), look=b9_HOT, focus="Y", scale=dict(Y=.84, A=.74, B=.78, b9_C=.76, b9_D=.82), z=dict(A=b9_bob(.62), b9_C=b9_bob(.62)), ride={n: dict(t=0) for n in ("A", "b9_C")}, noblob=1, eyes=dict(Y=[(0, "camera"), (3.75, (-.02, -1.8, 1.42))], b9_C=[(0, "camera"), (3.15, (2.5, 2.4, 2.0)), (4.7, "camera")]),
       # it sags, then it drops in six pictures behind smoke; once it lies inside it is taken away, or its edge would cut through the front wall and the windows
       roofdown=[(0, 0), (2.75, 0), (2.90, .10), (3.10, .12), (3.31, 1)], swap=[(3.30, "roof", "nothing")], hit=[3.32], hitk=.8,
       hold=dict(bowl=[(0, b9_BOWL(0)), (1.1, b9_BOWL(90), .4), (2.3, b9_BOWL(180), .4), (4.05, b9_BOWL(270), .35), (4.75, b9_BOWL(360), .35)]),
       size=dict(bowl=1.3), fx=b9_burn(dict(k="halo", at=("Y", "R"), t=.8, dur=1.2, dz=.17, r=.34, a=.55, col="#a8e4ff"), dict(k="embers", t=0, n=80), dict(k="sparks", t=3.3, at=(-1.5, 2.6, 3.0), n=40, size=1.6), dict(k="sparks", t=3.3, at=(1.8, 2.6, 3.0), n=40, size=1.6), *[dict(k="dust", t=t, at=(x, y, z), n=18, size=k, col="#4a3438") for t, x, y, z, k in ((3.12, -2.6, 1.9, 2.9, 1.7), (3.14, -.9, 1.9, 3.0, 1.6), (3.12, .9, 1.9, 2.9, 1.7), (3.14, 2.6, 1.9, 3.0, 1.6), (3.3, -2., 2.6, 3.1, 3.), (3.3, 2., 2.6, 3.1, 3.))], *[dict(k="flames", t=3.36 + .05 * i, at=(x, 3.0, 3.12), n=13, w=.55, size=1.25 + .35 * (i % 2)) for i, x in enumerate((-2.6, -1.3, .0, 1.3, 2.6))])),
]
