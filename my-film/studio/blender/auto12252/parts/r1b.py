"""Part r1b: the scenes him, sides, jersey. Everything in ../shots.py can be used here as it is. New names begin with r1b_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
r1b_P = (.95, .78)   # him: Purple is still walking when "pass" ends (x 1.5). The last steps are taken here, then the arm goes up. The camera stands to Purple and Gold as before
SHOTS = [
    sh(beat(17), "him", "court", hold((1.89, -1.50, 1.50), (.006, .834, 1.28), 24.5, "the arm and the one it points at must be in one picture"),
       dict(P=[(-1.2, "p_still", 3.40, .85, 180), (-1, "p_still", *r1b_P, 168, 1.26), (.26, "b3_load", *r1b_P, 168, .18), (.44, "b3_point", *r1b_P, 158, .28), (.98, "b3_point2", *r1b_P, 158, .3)], G=[(-1, "b3_froze", *GATE, 92), (.95, "g_turn", *GATE, 55, .4)]),
       hold=dict(pack=[(-1, ("G", "back"))]), eyes=dict(P=[(.02, "G")]), fingers=[dict(who="P", hand="L", on=None, k=[0., 1., 1., 1.])], focus="G", fstop=9., fx=[MIST]),
    sh(beat(21), "sides", "court", hold((1.68, -1.95, 1.35), (2.38, 1.5, 1.17), 41, "two against one glance"),
       dict(R=[(-1, "r_proud", .95, 1.40, 12), (-.83, "r_proud", 1.98, 1.66, 12, .66), (-.19, "b4_rbump", 2.13, 1.62, 240, .24), (.18, "b4_rcool", 2.10, 1.62, 240, .26)],
            B=[(-1, "b_join", 2.66, 1.50, 188), (-.23, "b4_bready", 2.65, 1.50, 240, .24), (.03, "b4_bbump", 2.69, 1.49, 240, .10), (.22, "b4_bcool", 2.66, 1.50, 240, .24)]),
       hit=[.03], hitk=.28, eyes=dict(B=[(-1, "R"), (.30, (-2.4, -.2, 1.45))], R=[(-1, "B"), (.18, (-2.4, -.2, 1.45))]), focus="R", fstop=5.6, fx=[MIST]),
    # the cloth stops a little farther from us and gets light from the side: the folds stay visible when it fills the picture. A second lamp for the face
    sh(beat(23), "jersey", "court", hold((-3.65, 1.55, 1.45), (0, .60, 1.35), 34, "the cloth comes to us until there is nothing else"),
       dict(P=[(-1, "b4_after", 0, .60, 163), (.12, "p_still", 0, .60, 163, .4)]), eyes=dict(P=[(-1, "camera")]),
       hold=dict(shirt=[(-1, ("P", "back", b4_m(.62, -.24, .08, -45, .55, .60))), (0, (-3.25, 1.445, 1.46, 75.4), .58, .10)]), focus=[(0, "P"), (.25, (-2.2, 1.2, 1.5)), (.55, (-3.25, 1.445, 1.44))], fstop=8., fx=[MIST],
       glow=[dict(at=(-1.05, .55, 1.95), k=.35, col="#ffe2c8"), dict(at=(-3.52, 2.02, 1.72), k=[(0, 0.), (.25, 0.), (.50, .45)], col="#d8c8ff")]),
]
