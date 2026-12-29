"""Part r1c: the scenes final, open2, steal. Everything in ../shots.py can be used here as it is. New names begin with r1c_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
SHOTS = [
    sh(bar(6), "final", "final", travel([(0, (.93, -.205, .975), (.55, -.205, .955), 66), (.10, (.98, -.22, .99), (.55, -.20, .965), 52), (.45, (2.35, -2.5, 1.30), (.90, -.05, 1.25), 34), (.82, (1.95, -6.7, 1.65), (1.85, .5, 2.22), 30), (1, (1.9, -7.2, 1.70), (1.9, .5, 2.30), 30)], "the same cloth, and then how big it has become"),
       dict(G=[(-1, "b5_tight", *MISS), (.40, "b5_low", *MISS, .45)], P=[(-1, "b_dribL", 3.15, .15, 180), (.35, "b_dribL", *b5_PP, .40), (.98, "b_pass0", *b5_PP, .28)], R=[(-1, "b5_press", 3.85, -.62, 145), (.40, "b5_press", *b5_RP, .45)], B=[(-1, "b5_press2", 1.85, 1.32, -45), (.55, "b5_press2", *b5_BP, .45)]),
       dribble=[(-1, .96, "P", "L", .32667)], ball=[(-1, ("P", "underL")), (.96, ("P", "both"), .16)], fingers=F("P"),eyes=dict(G=[(-1, (5, -.2, 1.5)), (.5, "P")], R=[(-1, "P")], B=[(-1, "P")], P=[(-1, (.5, .6, 1.5)), (.9, "G")]), cheer=.35, focus=[(0, (.68, -.2, 1.0)), (.45, "G")], fstop=8., fx=[MIST], blur=.5, glow=[dict(at=(.86, .02, .78), k=[(0, .10), (.10, .08), (.32, 0)], col="#d8b8ff")]),
    sh(beat(34), "open2", "final", push((-2.55, -1.53, 1.55), (-6.45, 3.92, 1.45), 38, "over his shoulder: the way out is open, and it comes nearer", by=.05),
       dict(G=[(-1, "b6_away", -3.60, -.60, 187), (.0, "b6_away", -3.60, -.60, 117, .40), (.40, "b6_want", -3.67, -.47, 117, .40)]), eyes=dict(G=[(-1, (-6, 4.2, 1.3))]), focus=(-6, 4.2, 1.2), fstop=5., fx=[MIST], without=("crowd_down", "crowd_up", "stands")),
    sh(beat(36), "steal", "final", hold((5.20, -4.65, .70), (3.73, .1, 1.17), 29.5, "low in the line of the pass, all three can be read"),
       dict(B=[(-1, "b_pass0", 4.91, .05, 212), (.30, "b_pass", 4.91, .05, 182, .22), (.80, "b7_oops", 4.91, .05, 180, .26)],
            R=[(-1, "b_wait", 2.47, .05, 0), (.50, "b7_rgrab", 2.47, .05, 0, .20), (.84, "b7_rempty", 2.47, .05, 0, .28)],
            P=[(-1, "b7_low", 3.63, .78, -48), (.12, "b_steal", 3.59, .25, -10, .48), (.78, "b7_tuck", 3.59, .25, -30, .24), (1.06, "b7_go", 3.81, .10, -14, .34)]),
       gait=dict(P="walk"), ball=[(-1, ("B", "both")), (.50, ("P", "both"), .216, .03)], ballspin=[(.5, 0), (.72, .4)], fingers=F("B") + F("P"),
       eyes=dict(P=[(-1, "B"), (.95, (8, 0, 1.5))], R=[(-1, "B"), (.80, "P")], B=[(-1, "R"), (.76, "P")]), hit=[.716], hitk=.6, focus="P", fstop=8., fx=[MIST]),
]
