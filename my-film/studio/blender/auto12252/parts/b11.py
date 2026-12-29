"""Part b11: the scenes swish, crowd, walk, why. Everything in ../shots.py can be used here as it is. New names begin with b11_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b11_sit = [(.54, .20, 0), (.42, -.18, 0)]
b11_me = [(-.9, .3, -.3), (-.2, .9, -.3)]
POSES = dict(
    # Gold: the shooting hand stays up, comes down, he looks at it, then the back gets long
    b11_up=P(hip=(-.01, 0, .92), lean=.02, hands=[(.22, .22, 1.50), (.42, -.10, 1.74)], el=[(.20, .60, -.75), (.45, .25, -.85)], feet=[(-.05, .17, 0), (.08, -.16, 0)], nod=-.20, brow=.6),
    b11_hand=P(hip=(-.03, 0, .90), lean=.03, curl=.5, hands=[(.08, .20, .84), (.32, -.08, 1.16)], el=[(-.9, .3, -.3), (-.35, .5, -.8)], feet=[(-.05, .17, 0), (.08, -.16, 0)], nod=.34, brow=.9),
    b11_tall=P(lean=.0, curl=-.3, hands=sym(.05, .19, .80), feet=AP, nod=-.05, brow=.3),
    b11_ask=P(hip=(.02, 0, .905), lean=.10, hands=sym(.34, .33, 1.10), feet=A.STEP, brow=1., tilt=.05),
    b11_ask2=P(hip=(-.01, 0, .915), lean=.02, hands=sym(.27, .42, 1.17), feet=A.STEP, brow=1.15, tilt=.10),
    b11_whyme=P(hip=(-.02, 0, .91), lean=.03, curl=.3, hands=[(.08, .20, .84), (.17, .0, 1.20)], el=b11_me, feet=A.STEP, brow=1.3, tilt=.12, wide=1.15),
    # Purple: the right hand pulls the band straight, twice
    b11_tug=P(lean=.02, curl=.1, hands=[(.33, .0, 1.13), (.25, -.05, 1.17)], nod=.30),
    b11_away=P(lean=.0, curl=.1, hands=sym(.04, .20, .81), feet=AP, nod=.05, brow=.2),
    # Red sinks into himself, Blue shifts his weight and does not know where to go
    b11_sad=P(hip=(-.05, 0, .15), feet=b11_sit, hands=[(.24, .24, .42), (.16, -.24, .40)], lean=.12, curl=1.2, nod=.45, brow=1.),
    b11_lost=P(hip=(-.02, .04, .90), lean=.08, curl=.8, side=.05, nod=.30, hands=[(.06, .19, .80), (.10, -.16, .86)], brow=.9))
b11_lows = A.LOW.update({"b11_sad"})
b11_R = [(-1, "r_sit", *RSIT), (.40, "b11_sad", *RSIT, .60)]
SHOTS = [
    sh(bar(15), "swish", "final", travel([(0, (4.45, -2.30, 1.50), (5.15, 0, 4.55), 26), (.30, (4.60, -1.95, 1.65), (5.55, 0, 3.75), 29), (.54, (4.80, -1.55, 1.85), (5.93, 0, 2.90), 34), (1, (4.86, -1.46, 1.88), (5.95, 0, 2.82), 34)], "we come down with the ball: silence, then the net", hand=0),
       dict(), ball=[(-1, LET), (round(REL - bar(15), 3), (6., 0, 3.05), UP2, 4.6), (.716, (6.02, 0, 2.55), .10), (.816, (6.06, -.04, .125), .52)], ballspin=[(-.6, -1), (1.4, -4)], net=[(.745, 1.6)], cheer=[(.85, 0), (1.1, 1)],
       fx=[dict(k="drops", at=(6., 0, 2.72), t=.75, n=30, size=.5), MOTES], hit=[.76], hitk=.22, focus=(6, 0, 2.95), fstop=8.),
    sh(beat(62), "crowd", "final", push((-3.75, -6.0, .95), (.18, .40, 1.98), 40, "small in the middle of all the noise", by=.06),
       dict(G=[(-1, "b11_up", *SPOT[:2], 14), (.26, "b11_hand", *SPOT[:2], 14, .46), (.92, "b11_tall", *SPOT[:2], -28, .42)], R=b11_R, B=[(-1, "b_lost", *BST), (.5, "b11_lost", *BST, .5)]), eyes=dict(G=[(-1, RIM), (.30, None), (.95, "camera")]),
       fingers=F("G", "R", on=None, k=[(0, .45), (.5, .1)]), cheer=1., net=[(-.72, .8)],
       glow=[dict(at=(-1.6, 5.0, 2.6), k=[(.10, 2.5), (.13, 9.), (.26, 2.5), (.78, 2.5), (.81, 9.), (.94, 2.5)], col="#eef2ff"), dict(at=(4.2, 5.0, 2.6), k=[(.40, 2.5), (.43, 9.), (.56, 2.5), (1.10, 2.5), (1.13, 9.), (1.26, 2.5)], col="#eef2ff")],
       focus="G", fstop=11., fx=[dict(k="motes", n=60, col="#e6edff"), MIST]),
    sh(bar(16), "walk", "final", travel([(0, (2.55, -4.35, 1.45), (1.45, 0, 1.12), 31), (1, (4.15, -4.10, 1.45), (3.68, 0, 1.16), 31)], "against the celebration, only to one person"),
       dict(G=go("g_walk", -.65, -.55, 3.15, -.25, 4, -.95, 1.34), P=[(-1, "p_band", *DOWN_P), (.18, "b11_tug", *DOWN_P, .26), (.52, "p_band", *DOWN_P, .26), (.84, "b11_tug", *DOWN_P, .24), (1.12, "b11_away", *DOWN_P, .4)], R=[(-1, "b11_sad", *RSIT)], B=[(-1, "b11_lost", *BST), (.55, "b_lost", *BST, .5)]),
       cheer=.8, eyes=dict(G=[(-1, (4.4, -1.6, 1.6))], P=[(-1, None), (1.10, (3.0, -1.0, 1.5))], R=[(-1, None), (.25, "G"), (1.0, None)], B=[(-1, None), (.35, "G"), (.85, (1.5, .4, 0))]),
       mouth=dict(G=[(.76, (0., 0.)), (.86, (0., .45)), (.98, (0., .1)), (1.16, (0., .5)), (1.30, (0., .15)), (1.43, (0., .3))]), focus="G", fstop=7., fx=[MIST]),
    sh(beat(66), "why", "final", hold((4.42, -3.10, 1.42), (3.90, -.2, 1.30), 32, "two people and no hoop"),
       dict(G=[(-1, "g_walk", 3.15, -.25, 4), (-.08, "b11_ask", 3.40, -.25, 0, .36), (.40, "b11_ask2", 3.40, -.25, 0, .30), (.94, "b11_whyme", 3.40, -.25, 0, .34)], P=[(-1, "b11_away", *DOWN_P)]), cheer=.35,
       eyes=dict(G=[(-1, (4.35, -1.15, 1.7))], P=[(-1, (3.4, -1.3, 1.5)), (1.02, (3.6, -.7, 1.0))]), fingers=[dict(who="G", hand="L", on=None, k=.15), dict(who="G", hand="R", on=None, k=[(.9, .15), (1.2, .5)])],
       mouth=dict(G=[(0, (0., .35)), (.10, (0., .5)), (.22, (0., .1)), (.32, (0., .5)), (.44, (0., .15)), (.52, (0., .55)), (.66, (0., .25)), (.80, (-.2, 0.))]), focus="G", fstop=6., fx=[MIST]),
]
