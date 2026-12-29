"""Part b3: the scenes gate, pick, pass, him. Everything in ../shots.py can be used here as it is. New names begin with b3_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # Gold: both hands hold the straps, then the right one goes to the post of the gate, beside the body so that the back does not hide it
    b3_straps=P(hip=(-.02, 0, .905), lean=.13, curl=.9, nod=.26, hands=sym(.17, .12, 1.18), brow=.8),
    b3_reach=P(hip=(.02, 0, .90), lean=.15, curl=.5, nod=.10, hands=[(.16, .12, 1.18), (.52, -.30, 1.20)], feet=[(-.16, .10, 0), (.17, -.10, 0)], brow=.6),
    b3_froze=P(hip=(-.02, 0, .905), lean=.01, curl=.2, nod=-.04, yaw=-.45, hands=[(.15, .12, 1.18), (.41, -.34, 1.17)], feet=[(-.16, .10, 0), (.17, -.10, 0)], brow=1., wide=1.25),
    # Red: the whole chest is an invitation, then one hand waits for the handshake
    b3_open=P(hip=(.01, 0, .915), lean=-.15, curl=-.7, nod=-.12, hands=sym(.10, .70, 1.27), feet=WIDE_, brow=-.2),
    b3_offer=P(hip=(.02, 0, .90), lean=.08, curl=-.4, nod=-.04, hands=[(-.04, .32, .90), (.57, -.12, 1.14)], feet=WIDE_, brow=-.1),
    b3_air=P(hip=(-.02, 0, .905), lean=-.03, curl=.1, tw=-.12, hands=[(.02, .26, .84), (.50, -.17, 1.08)], feet=WIDE_, brow=1.1, wide=1.25),
    # Purple: a small swing back, then the straight left arm
    b3_load=P(hip=(-.03, 0, .90), lean=-.04, curl=-.2, tw=.22, hands=[(-.06, .25, .86), (.04, -.20, .80)], feet=AP),
    b3_point=P(hip=(.03, 0, .915), lean=.08, curl=-.3, tw=-.35, hands=[(.62, .33, 1.35), (.00, -.21, .80)], feet=AP, brow=-.2),
    b3_point2=P(hip=(.05, 0, .91), lean=.11, curl=-.3, tw=-.38, nod=.05, hands=[(.66, .35, 1.34), (-.02, -.22, .81)], feet=AP, brow=-.3))
b3_busy = SMO.BUSY.update({"b3_straps"})    # his hands stay on the straps while he walks
b3_RP = (2.20, 1.55)                        # where Red waits, in pick and in pass
b3_T, b3_PX = 2.80, (5.70, -.10)            # Purple walks one line through both scenes: seconds, from x, to x
def b3_walk(t0): return [(-1.9, "p_still", b3_PX[0], .85, 180), (t0, "p_still", b3_PX[1], .85, 180, b3_T)]
SHOTS = [
    sh(bar(3), "gate", "court", travel([(0, (-3.35, -.75, 1.40), (-4.60, 2.85, 1.12), 36), (.55, (-4.35, -.30, 1.40), (-5.62, 3.40, 1.14), 36), (1, (-4.42, .05, 1.42), (-5.66, 3.48, 1.18), 36)], "we go with him and stop when he stops"),
       dict(G=[(-1, "b3_straps", -3.20, 2.60, 162), (-.90, "b3_straps", *GATE, 96, 1.60), (.70, "b3_reach", *GATE, 92, .26), (1.00, "b3_froze", *GATE, 92, .16)]),
       gait=dict(G="walk"), hold=dict(pack=[(-1, ("G", "back"))]), fingers=F("G", "R", on=None, k=[(0, .8), (.68, .8), (.90, .15), (1.02, .15), (1.25, .5)]), focus="G", fstop=5.6, fx=[MIST]),
    sh(beat(14), "pick", "court", hold((2.05, -3.7, 1.55), (2.05, 2.2, 1.36), 34, "wide: everybody waits for one name"),
       dict(R=[(-1, "r_proud", 2.30, 2.60, -90), (-.32, "r_proud", *b3_RP, -62, .90), (.56, "b3_open", *b3_RP, -52, .22), (1.02, "b3_offer", *b3_RP, -18, .28)], P=b3_walk(.14), B=[(-1, "b_join", .85, 1.95, -72), (.95, "r_proud", .85, 1.95, -50, .3)]),
       row=1, eyes=dict(R=[(0, (2.6, -3., 1.6)), (.85, "P")], B=[(0, (2.6, -3., 1.6)), (.35, "R"), (1.05, "P")]), fingers=F("R", "R", on=None, k=.12), focus="R", fstop=8., fx=[MIST]),
    sh(bar(4), "pass", "court", travel([(0, (2.52, -2.25, 1.45), (2.50, 1.1, 1.30), 36), (1, (1.98, -2.25, 1.45), (1.96, 1.1, 1.30), 36)], "we go with Purple and leave Red's hand behind"),
       dict(R=[(-1, "b3_offer", *b3_RP, -18), (.30, "b3_air", *b3_RP, -18, .3)], P=b3_walk(.14 - (bar(4) - beat(14)))), row=1, eyes=dict(R=[(-1, "P")]), fingers=F("R", "R", on=None, k=.12), focus="R", fstop=7., fx=[MIST]),
    sh(beat(17), "him", "court", hold((.75, -1.75, 1.50), (-.936, .731, 1.28), 24.5, "the arm and the one it points at must be in one picture"),
       dict(P=[(-1, "p_still", 0, .60, 170), (.12, "b3_load", 0, .60, 163, .26), (.44, "b3_point", 0, .60, 153, .28), (.98, "b3_point2", 0, .60, 153, .3)], G=[(-1, "b3_froze", *GATE, 92), (.95, "g_turn", *GATE, 55, .4)]),
       hold=dict(pack=[(-1, ("G", "back"))]), eyes=dict(P=[(.02, "G")]), fingers=[dict(who="P", hand="L", on=None, k=[0., 1., 1., 1.])], focus="G", fstop=9., fx=[MIST]),
]
