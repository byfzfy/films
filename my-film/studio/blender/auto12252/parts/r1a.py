"""Part r1a: the scenes fetch, band, gate. Everything in ../shots.py can be used here as it is. New names begin with r1a_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # band: he has turned to Gold, the left hand comes a little forward, so the wrist stands free in front of the court
    r1a_hang=P(hands=[(.43, .25, .89),(-.12, -.22, .82)], feet=[(.03, .10, 0), (-.03, -.10, 0)]),
    r1a_fist=P(hands=[(.42, .25, .93),(-.12, -.22, .82)], feet=[(.03, .10, 0), (-.03, -.10, 0)]),
    # gate: the right hand goes out to the gate in front of him, then everything stops
    r1a_reach=P(hip=(.02, 0, .90), lean=.15, curl=.5, nod=.10, hands=[(.16, .12, 1.18), (.62, .04, 1.33)], feet=[(-.16, .10, 0), (.17, -.10, 0)], brow=.6),
    r1a_froze=P(hip=(-.02, 0, .905), lean=.01, curl=.2, nod=-.04, yaw=.20, hands=[(.15, .12, 1.18), (.54, .02, 1.30)], feet=[(-.16, .10, 0), (.17, -.10, 0)], brow=1., wide=1.25))
r1a_P = (-2.10, 2.2, -68)     # Purple on his spot from taps, now turned to Gold
r1a_W = (-1.71, 1.87, .99)   # his wrist
r1a_S = (-4.93, 3.15)         # where Gold stops, the gate one step in front of him
SHOTS = [
    sh(beat(6), "fetch", "court", travel([(0, (-1.62, -3.25, .46), (-.96, -.62, .90), 28), (.50, (-1.95, -3.10, .42), (-1.25, -.7, .88), 31), (1, (-1.95, -3.10, .42), (-1.25, -.7, .88), 32)], "low beside him: we go with him to the ball, he does not fight back"),
       dict(G=[(-1, "g_left2", -.33, -.20, 25), (-.06, "g_left2", b2_G[0], b2_G[1], -170, .56), (.46, "b2_pick", b2_G[0], b2_G[1], -170, .28), (.80, "b2_rise", b2_G[0], b2_G[1], -170, .20), (.98, "b2_hug", b2_G[0], b2_G[1], -170, .38)]),
       gait=dict(G="trudge"), ball=[(-1, (-1.48, -.775, .125)), (.716, ("G", "both"), .08)], fingers=F("G"), eyes=dict(G=[(-1, (-1.9, -.85, .1)), (1.08, (-1.75, -.85, .75))]),
       fx=[dict(k="ripple", t=-.3, at=(-1.48, -.775, 0), n=2, size=.6), dict(k="ripple", t=.73, at=(-1.48, -.775, 0), n=2, size=.8), dict(k="drops", t=.75, at=(-1.48, -.775, .08), n=18, size=.75), dict(k="drops", t=1.0, at=(-1.42, -.76, .62), n=5, size=.3), dict(k="drops", t=1.18, at=(-1.36, -.76, .82), n=4, size=.25), dict(k="ripple", t=1.27, at=(-1.38, -.78, 0), n=1, size=.35), MIST], focus="G", fstop=5.6),
    sh(beat(10), "band", "court", push((2.70, -.12, 1.10), r1a_W, 220, "he wears something that does not fit him", by=.08),
       dict(P=[(-1, "r1a_hang", *r1a_P), (.24, "r1a_fist", *r1a_P, .22)]), fingers=[dict(who="P", hand="L", on=None, k=[(0, .10), (.10, .18), (.22, .10), (.44, .80)])], glow=[dict(at=(-1.15, 1.45, 1.35), k=.30, col="#ffc890")], focus=r1a_W, fstop=9.),
    sh(bar(3), "gate", "court", travel([(0, (-2.15, -1.10, 1.40), (-3.50, 2.50, 1.12), 36), (.60, (-3.55, -.40, 1.40), (-5.10, 3.20, 1.14), 40), (1, (-3.62, -.10, 1.42), (-5.16, 3.28, 1.18), 41)], "we go with him and stop when he stops"),
       dict(G=[(-1, "b3_straps", -2.98, 2.52, 168), (-.20, "b3_straps", *r1a_S, 158, 1.02), (.74, "r1a_reach", *r1a_S, 152, .24), (1.00, "r1a_froze", *r1a_S, 152, .16)]),
       gait=dict(G="walk"), hold=dict(pack=[(-1, ("G", "back"))]), fingers=F("G", "R", on=None, k=[(0, .8), (.68, .8), (.90, .15), (1.02, .15), (1.25, .5)]), focus="G", fstop=5.6, fx=[MIST]),
]
