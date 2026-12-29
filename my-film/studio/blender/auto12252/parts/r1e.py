"""Part r1e: the scenes flight, walk. Everything in ../shots.py can be used here as it is. New names begin with r1e_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # Purple under the ball: a small sink, then the whole body goes up after it, hands half open in front of the chest
    r1e_sink=P(hip=(-.05, 0, .83), lean=.14, curl=.2, hands=sym(.20, .27, .92), feet=A.STEP, nod=-.20, brow=.3),
    r1e_rise=P(hip=(.04, 0, .915), lean=-.06, curl=-.3, hands=sym(.36, .22, 1.24), el=[(-.35, .30, -.9), (-.35, .30, -.9)], feet=A.STEP, nod=-.35, brow=.6, wide=1.15),
    r1e_rise2=P(hip=(.05, 0, .92), lean=-.10, curl=-.4, hands=sym(.38, .20, 1.40), el=[(-.35, .30, -.9), (-.35, .30, -.9)], feet=A.STEP, nod=-.40, brow=.7, wide=1.2),
    # Blue: the head comes up, the back gives way, the open hands go out: he cannot do anything any more
    r1e_up=P(hip=(-.02, 0, .91), lean=-.05, curl=.1, hands=sym(.18, .28, .98), feet=AP, nod=-.25, brow=1.),
    r1e_help=P(hip=(-.07, 0, .87), lean=-.12, curl=.1, hands=sym(.28, .42, 1.22), feet=AP, nod=-.35, brow=1.2, wide=1.2))
SHOTS = [
    sh(beat(58), "flight", "final", travel([b10_fly(j / 10) for j in range(-1, 12)], "we fly with the ball: the clock runs out below it, then the hoop lies deep under us and nothing can be changed any more", hand=0),
       dict(G=[(-1, "b10_follow", *SPOT)], R=[(-1, "r_sit", *RSIT)], B=[(-1, "b_lost", *BST), (.05, "r1e_up", *BST, .45), (.62, "r1e_help", *BST, .50)],
            P=[(-1, "p_still", *PS, 175), (.10, "r1e_sink", *PS, 175, .40), (.60, "r1e_rise", *PS, 175, .42), (1.08, "r1e_rise2", *PS, 175, .30)]), z=dict(G=[(0, .14), (.30, 0)]), eyes=dict(R=[(-1, (3., 0, 6.))], B=[(-1, (3., 0, 6.))], P=[(-1, (2., 0, 6.))], G=[(-1, RIM)]),
       ball=[(-1, b10_P0), (0, b10_P1, b10_D, b10_H)], ballspin=b10_spin, focus=[(0, 1.45), (.6, 1.65), (1.43, 2.1)], fstop=9., blur=.5, soft=.15,
       glow=[dict(at=(.6, -1.7, 5.6), k=.8, col="#e6edff"), dict(at=(3.2, -1.8, 7.8), k=.8, col="#e6edff")], fx=[dict(k="drift", at=(2., 0, 5.), box=(4.5, 3, 3.5), n=90)]),
    sh(bar(16), "walk", "final", travel([(0, (2.05, -4.45, 1.45), (.95, 0, 1.12), 31), (1, (4.00, -4.45, 1.45), (3.55, 0, 1.16), 31)], "against the celebration, only to one person"),
       dict(G=go("g_walk", *SPOT[:2], 3.25, -.25, 4, -.37, 1.68), P=[(-1, "p_band", *DOWN_P), (.18, "b11_tug", *DOWN_P, .26), (.52, "p_band", *DOWN_P, .26), (.84, "b11_tug", *DOWN_P, .24), (1.12, "b11_away", *DOWN_P, .4)], R=[(-1, "b11_sad", *RSIT)], B=[(-1, "b11_lost", *BST), (.55, "b_lost", *BST, .5)]),
       cheer=.8, eyes=dict(G=[(-1, (4.4, -1.6, 1.6))], P=[(-1, None), (1.10, (3.0, -1.0, 1.5))], R=[(-1, None), (.25, "G"), (1.0, None)], B=[(-1, None), (.35, "G"), (.85, (1.5, .4, 0))]),
       mouth=dict(G=[(.76, (0., 0.)), (.86, (0., .45)), (.98, (0., .1)), (1.16, (0., .5)), (1.30, (0., .15)), (1.43, (0., .3))]), focus="G", fstop=7., fx=[MIST]),
]
