"""Part r1i: the scenes pocket, column, list, longer, name. Everything in ../shots.py can be used here as it is. New names begin with r1i_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# ---- pocket: the hand goes down to the hip, elbow out, like into a trouser pocket (before: to the chest, that was no pocket)
r1i_EL = [(-.9, .3, -.3), (-.55, .9, -.05)]
r1i_HIP = (.07, -.150, .90)
r1i_POSES = dict(
    r1i_push=P(lean=.10, curl=.7, nod=.46, tw=-.10, hands=[(.13, .19, .84), (.19, -.19, 1.04)], el=r1i_EL),
    r1i_hide=P(lean=.03, curl=.5, nod=.22, side=-.04, hands=[(.09, .20, .81), r1i_HIP], el=r1i_EL),
    r1i_peer=P(lean=-.03, curl=.3, nod=.04, yaw=-1.05, tw=-.20, hands=[(.08, .20, .81), r1i_HIP], el=r1i_EL),
    r1i_calm=P(lean=.04, curl=.5, nod=.18, yaw=-.55, tw=-.08, side=-.03, hands=[(.10, .19, .82), (.07, -.150, .88)], el=r1i_EL),
    r1i_jsee=P(lean=.10, curl=.2, nod=.12, yaw=-.35, tw=-.10, tilt=.12, hands=[(.21, .06, 1.03), (.19, -.05, 1.06)]),
    # ---- column, longer: Juno waits in the cold, rubs her hands and shifts her weight. He bends over the lines
    r1i_w1=b14_P(hip=(0, .025, .88), lean=.05, curl=.6, nod=.04, tilt=.10, side=.03, hands=[(.24, .045, 1.07), (.20, -.045, .97)]),
    r1i_w2=b14_P(hip=(0, -.02, .885), lean=.06, curl=.4, nod=.12, tilt=-.06, side=-.02, hands=[(.20, .045, .98), (.24, -.045, 1.06)]),
    r1i_w3=b14_P(hip=(0, .015, .885), lean=.11, curl=.7, nod=.36, tilt=.08, hands=[(.23, .045, 1.07), (.20, -.045, .99)]),
    r1i_bend=b14_P(lean=.13, curl=.7, nod=.52, tw=.10, hands=b14_move(b14_HL, .015, 0, .025)),
    r1i_near=b14_P(lean=.19, curl=.9, nod=.56, tw=.10, hands=b14_move(b14_HL, -.03, 0, .035)))
# ---- list, name: the same picture of the page, but he stands on the ground: .10 lower in the knees instead of .10 in the floor
def r1i_low(H): return b14_P(hip=(0, 0, .885 + b14_ZP), lean=.20, curl=.4, nod=.34, hands=b14_move(H, 0, 0, b14_ZP), el=b14_ELP)
r1i_reg = [r1i_POSES.update(r1i_page=r1i_low(b14_HP), r1i_pageoff=r1i_low(b14_HO)),A.POSES.update(r1i_POSES), SMO.BUSY.update(r1i_POSES)]
SHOTS = [
    sh(word("s31", "You", -.1), "pocket", "yard", hold((1.90, -2.55, 1.39), (1.58, .12, 1.22), 43, "he hides the only thing that is still alive, and looks the wrong way"),
       dict(Y=[st("b13_hold1", b13_X, 0, 0), (.35, "r1i_push", b13_X, 0, 0, .40), (.85, "r1i_hide", b13_X, 0, 0, .36), (1.40, "r1i_peer", b13_X, 0, -78, .50), (3.05, "r1i_calm", b13_X, 0, -88, .60)],
            J=[st("b13_bow", 2.0, .35, 0), (1.15, "b13_turn", 2.0, .35, -100, .55), (2.35, "b13_turn1", 2.0, .35, -135, .60), (3.25, "r1i_jsee", 2.0, .35, -135, .70)],
            **r1h_row([(.20, "r1h_tear", .60), (1.05, "r1h_sigh", .70), (2.00, "r1h_sob", .70), (2.95, "r1h_sigh", .70), (3.80, "y_bowu", .50)], [(.45, "r1h_sigh", .70), (1.40, "r1h_sob", .65), (2.25, "r1h_tear", .60), (3.10, "r1h_sigh", .70), (3.90, "y_bowu", .50)])),
       hold=b13_umb(), fx=[snow(70), breath("Y")]),
    sh(word("s32", "There's", -.1), "column", "porch", push((-1.22, -.80, 2.02), (-.28, -.06, 1.30), 42, "we read over his shoulder: there is a second list", to=((-.62, -.46, 1.88), (-.25, -.12, 1.35), 40), t=(0., .8)),
       dict(Y=[st("b14_read", *STEPY), (.55, "b14_light", *STEPY, .6), (1.25, "r1i_bend", *STEPY, .55), (2.3, "b14_close", *STEPY, .8), (3.15, "r1i_near", *STEPY, .6)],
            J=[st("b14_wait", *STEPJ), (.10, "r1i_w1", *STEPJ, .60), (.80, "r1i_w2", *STEPJ, .60), (1.45, "b14_wait", *STEPJ, .50), (2.0, "b14_waitdown", *STEPJ, .7), (2.80, "r1i_w3", *STEPJ, .60)]), z=dict(Y=.18),
       hold=dict(nbfull=[(0, ("Y", "both", b14_M(b14_HR, b14_CR, b14_RR))), (.55, ("Y", "both", b14_M(b14_HL, b14_CL, b14_RL)), .5)]), fx=[snow(40)], fstop=5.0),
    sh(word("s33", None, -.1), "list", "porch", travel([(t / 4.92, (c, y, 1.72), (x, y, 1.22), l) for t, x, y, l, c in b14_ROWS], "word by word, and the last one is a person", hand=.05),
       dict(Y=[st("r1i_page", *b14_ATP)]), lay=dict(nbfull=[(0, b14_PAGE)], snowball4=b14_flake(-.115, -.235, 1.242, .5), **{k: b14_flake(x, y, z, t) for (k, x, y, z), t in zip(b14_FL, (.2, 1.6, 2.5, 3.5))}), size=b14_SIZE, soft=.6, fstop=11.),
    sh(word("s33", "It's", -.1), "longer", "porch", hold((-.78, -1.90, 2.02), (-.17, 0, 1.44), 57, "the camera waits while he compares: one line, then six"),
       dict(Y=[st("b14_up", *STEPY), (0, "b14_right", *STEPY, .32), (1.05, "b14_up", *STEPY, .28), (1.33, "b14_left", *STEPY, .26), (1.62, "b14_deep", *STEPY, .32), (2.10, "b14_lookher", *STEPY, .45)],
            J=[st("b14_wait", *STEPJ), (.10, "r1i_w1", *STEPJ, .55), (.75, "r1i_w2", *STEPJ, .55), (1.35, "b14_waitdown", *STEPJ, .5), (2.0, "r1i_w3", *STEPJ, .55)]), z=dict(Y=.18),
       lay=dict(nbfront=b14_seen(b14_BOOK, 0, 1.31), nbfull=b14_seen(b14_BOOK, 1.312), paper=[(-.28, b14_LEAF(-270)), (.28, b14_LEAF(-90)), (.282, (*b14_SP[:2], -50, -70, -43, 0)), (1.07, (*b14_SP[:2], -50, -70, -43, 0)), (1.072, b14_LEAF(-90)), (1.56, b14_LEAF(-270)), (1.562, (*b14_SP[:2], -50, -250, -43, 0))]), size=dict(paper=.6), fx=[snow(60), breath("J")], soft=1.35, fstop=5.0),
    sh(word("s34", None, -.1), "name", "porch", push((-.285, -.10, 1.66), (-.254, -.10, 1.215), 84, "his thumb goes away, and we come close to the one name he did not want to see", to=((-.292, -.066, 1.45), (-.274, -.066, 1.212), 150), t=(.12, 1.), hand=0),
       dict(Y=[st("r1i_page", *b14_ATP), (.38, "r1i_pageoff", *b14_ATP, .6)]),
       lay=dict(nbfull=[(0, b14_PAGE)], **{k: [(.38, (x, y, z)), (.89, (x + .009, y - .275, z))] for k, x, y, z in b14_FL}, snowball4=b14_flake(-.285, -.104, 1.231, 2.3, 1.1)), size=b14_SIZE, soft=.6, fstop=11.),
]
