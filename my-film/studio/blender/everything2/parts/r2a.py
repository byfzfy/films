"""Part r2a: the scenes fourout, onecup, pocket. Everything in ../shots.py can be used here as it is. New names begin with r2a_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# ---- fourout: one on his shoulders, one over each shoulder, and the fourth walks out beside him. Nobody shares a place with anybody
r2a_ARM = dict(el=[(-.1, 1, -.5), (-.1, .5, -1.)], wr=(None, (.2, -.3, -1.1)), feet=A.APART)
r2a_HOLD = (.31, .33, 1.06)
r2a_SIT = dict(hip=(0, 0, .92), feet=two((.42, .15, .44), (.42, -.15, .44)), toe=(.6, .6))
r2a_D0, r2a_D1 = (.0, 4.12), (1.22, -1.36)
# ---- pocket: the glove goes round his side and behind his back, the bare hand lets go first
r2a_EL = [(-.9, .3, -.3), (-.35, -1, .05)]
r2a_BACK = (-.17, -.09, .93)
POSES = dict(
    r2a_load=P(**r2a_ARM, lean=.04, nod=.0, hands=two(r2a_HOLD, (.20, -.50, 1.46))),
    r2a_fish=P(**r2a_ARM, lean=.04, nod=.10, yaw=-.55, tilt=.06, hands=two(r2a_HOLD, (.25, -.48, 1.49))),
    r2a_fish1=P(**r2a_ARM, lean=.03, nod=-.06, yaw=-.35, tilt=-.14, hands=two(r2a_HOLD, (.27, -.47, 1.53))),
    r2a_sit=P(**r2a_SIT, lean=.06, nod=.10, hands=sym(.17, .22, 1.10)),
    r2a_wave=P(**r2a_SIT, lean=-.04, nod=-.05, tilt=.10, hands=two((.10, .42, 1.86), (.17, -.22, 1.10))),
    r2a_wave1=P(**r2a_SIT, lean=-.02, nod=-.02, tilt=-.06, hands=two((.10, .58, 1.74), (.17, -.22, 1.10))),
    r2a_cough=P(lean=.16, curl=.7, nod=.34, hands=two((.22, .02, 1.40), (.12, -.17, 1.02))),
    r2a_cough1=P(hip=(-.02, 0, .89), lean=.30, curl=1.0, nod=.46, hands=two((.32, .02, 1.30), (.16, -.14, .98))),
    r2a_look=P(lean=.02, nod=-.08, yaw=-.60, hands=two((.10, .20, .84), (.12, -.15, 1.06))),
    r2a_push=P(lean=.10, curl=.7, nod=.46, tw=-.10, hands=[(.31, .11, 1.02), (.09, -.27, .92)], el=r2a_EL),
    r2a_hide=P(lean=.03, curl=.5, nod=.22, side=-.04, hands=[(.09, .20, .81), r2a_BACK], el=r2a_EL),
    r2a_peer=P(lean=-.03, curl=.3, nod=.04, yaw=-1.05, tw=-.20, hands=[(.08, .20, .81), r2a_BACK], el=r2a_EL),
    r2a_calm=P(lean=.04, curl=.5, nod=.18, yaw=-.55, tw=-.08, side=-.03, hands=[(.10, .19, .82), r2a_BACK], el=r2a_EL))
BUSY = {"r2a_load", "r2a_fish", "r2a_fish1", "r2a_sit", "r2a_wave", "r2a_wave1", "r2a_cough", "r2a_cough1", "r2a_look", "r2a_push", "r2a_hide", "r2a_peer", "r2a_calm"}
r2a_reg = [A.AIRY.update({"r2a_sit", "r2a_wave", "r2a_wave1"}), SMO.BUSY.update({"r2a_load", "r2a_fish", "r2a_fish1", "r2a_sit", "r2a_wave", "r2a_wave1", "r2a_cough", "r2a_cough1", "r2a_look", "r2a_push", "r2a_hide", "r2a_peer", "r2a_calm"})]      # busy hands do not swing while he walks
SHOTS = [
    sh(word("s21", "and", -.1), "fourout", "fire", travel([(0, *b9_DOORCAM), (.52, (1.05, -4.85, .92), (.62, -.5, 1.12), 40), (.68, (1.05, -4.85, .92), (.62, -.5, 1.12), 40), (1, (.42, -3.95, 1.12), (.20, -1.6, 1.20), 42)], "the camera backs away before him, waits for the roof, then comes near: he only looks after the fish", hand=.2),
       dict(Y=[st("r2a_load", *b9_P0, -90), (b9_T0, "r2a_load", *b9_P1, -90, b9_T), (3.90, "r2a_fish", *b9_P1, -90, .5), (4.85, "r2a_fish1", *b9_P1, -90, .5)], A=b9_ride((.27, .08), "b9_hang", (4.25, "b9_overup")), B=b9_ride((-.27, .08), "b9_hang@.85+.4"),
            b9_C=b9_ride((0, .13), "r2a_sit", (4.0, "r2a_wave")) + [(4.55, "r2a_wave1", b9_P1[0], b9_P1[1] + .13, -90, .35), (4.95, "r2a_wave", b9_P1[0], b9_P1[1] + .13, -90, .35)],
            b9_D=[st("r2a_cough", *r2a_D0, -79), (b9_T0, "r2a_cough", *r2a_D1, -79, b9_T), (3.65, "r2a_cough1", *r2a_D1, -88, .30), (4.0, "r2a_cough", *r2a_D1, -92, .30), (4.45, "r2a_look", *r2a_D1, -100, .5)]),
       look=b9_HOT, focus="Y", scale=dict(Y=.84, A=.74, B=.74, b9_C=.76, b9_D=.76), z=dict(A=b9_bob(.62), B=b9_bob(.63), b9_C=b9_bob(.62)), ride={n: dict(t=0) for n in ("A", "B", "b9_C")}, noblob=1, eyes=dict(Y=[(0, "camera"), (3.75, (-.02, -1.8, 1.42))], b9_C=[(0, "camera"), (3.15, (2.5, 2.4, 2.0)), (4.7, "camera")]),
       # it sags, then it drops in six pictures behind smoke; once it lies inside it is taken away, or its edge would cut through the front wall and the windows
       roofdown=[(0, 0), (2.75, 0), (2.90, .10), (3.10, .12), (3.31, 1)], swap=[(3.30, "roof", "nothing")], hit=[3.32], hitk=.8,
       hold=dict(bowl=[(0, b9_BOWL(0)), (1.1, b9_BOWL(90), .4), (2.3, b9_BOWL(180), .4), (4.05, b9_BOWL(270), .35), (4.75, b9_BOWL(360), .35)]),
       size=dict(bowl=1.3), fx=b9_burn(dict(k="halo", at=("Y", "R"), t=.8, dur=1.2, dz=.17, r=.34, a=.55, col="#a8e4ff"), dict(k="embers", t=0, n=80), dict(k="sparks", t=3.3, at=(-1.5, 2.6, 3.0), n=40, size=1.6), dict(k="sparks", t=3.3, at=(1.8, 2.6, 3.0), n=40, size=1.6), *[dict(k="dust", t=t, at=(x, y, z), n=18, size=k, col="#4a3438") for t, x, y, z, k in ((3.12, -2.6, 1.9, 2.9, 1.7), (3.14, -.9, 1.9, 3.0, 1.6), (3.12, .9, 1.9, 2.9, 1.7), (3.14, 2.6, 1.9, 3.0, 1.6), (3.3, -2., 2.6, 3.1, 3.), (3.3, 2., 2.6, 3.1, 3.))], *[dict(k="flames", t=3.36 + .05 * i, at=(x, 3.0, 3.12), n=13, w=.55, size=1.25 + .35 * (i % 2)) for i, x in enumerate((-2.6, -1.3, .0, 1.3, 2.6))])),
    sh(word("s27", None, -.1), "onecup", "kitchen", push(*b11_TABLE, "first the same picture without him, then we go to the chair where he always sat", to=((-1.36, -.95, 1.10), (-1.24, .55, .92), 36), t=(.02, 1.06), hand=0), dict(), look="kitcold", later="another winter: Grandpa is gone", show=("caphook",), pane="winter", clock=[(0, 8.62), (4.0, 8.92)], lay=dict(cup1=[(0, (*b11_OWN[:5], -14))]), size=dict(cup1=1.3), fx=[dict(k="motes", n=90, col="#ffffff"), dict(k="panefall", kind="snow", t=0, n=60)]),
    sh(word("s31", "You", -.1), "pocket", "yard", hold((1.90, -2.55, 1.39), (1.58, .12, 1.22), 43, "he hides the only thing that is still alive, and looks the wrong way"),
       dict(Y=[st("b13_hold1", b13_X, 0, 0), (.35, "r2a_push", b13_X, 0, 0, .40), (.85, "r2a_hide", b13_X, 0, 0, .36), (1.40, "r2a_peer", b13_X, 0, -78, .50), (3.05, "r2a_calm", b13_X, 0, -88, .60)],
            J=[st("b13_bow", 2.0, .35, 0), (-.05, "r1h_bow1", 2.0, .35, 0, .50), (.55, "b13_bow", 2.0, .35, 0, .50), (1.15, "b13_turn", 2.0, .35, -100, .55), (2.35, "b13_turn1", 2.0, .35, -135, .60), (3.25, "r1i_jsee", 2.0, .35, -135, .70)],
            **r1h_row([(.20, "r1h_tear", .60), (1.05, "r1h_sigh", .70), (2.00, "r1h_sob", .70), (2.95, "r1h_sigh", .70), (3.80, "y_bowu", .50)], [(.45, "r1h_sigh", .70), (1.40, "r1h_sob", .65), (2.25, "r1h_tear", .60), (3.10, "r1h_sigh", .70), (3.90, "y_bowu", .50)])),
       hold=b13_umb(), fx=[snow(70), breath("Y")]),
]
