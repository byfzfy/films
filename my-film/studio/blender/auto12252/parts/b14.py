"""Part b14: the scenes know, knock. Everything in ../shots.py can be used here as it is. New names begin with b14_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b14_el = [(-.5, .5, -.8), (-.9, .3, -.3)]
b14_PP = (.74, .24, 212)                                         # Purple where Red stood in picture 0
b14_PK = (1.20, -.12, 183)                                       # Purple a little farther right than P_O: only the arm with the band reaches into the picture, no cut face
POSES = dict(
    b14_arm=P(lean=-.02, hands=[(.53, .05, 1.00), (.04, -.20, .80)], tilt=.12, nod=.04, brow=.4),
    b14_arm2=P(lean=-.02, hands=[(.54, .05, 1.045), (.04, -.20, .80)], tilt=.10, nod=.02, brow=.4),
    # Gold: bent to the band, then the breath of the one who understands, then the open hands
    b14_band=P(hip=(-.01, 0, .905), lean=.12, curl=.35, hands=sym(.14, .19, .90), nod=.32, brow=.45),
    b14_lean=P(hip=(.01, 0, .90), lean=.15, curl=.30, hands=sym(.17, .19, .92), nod=.34, brow=.25),
    b14_spark=P(hip=(-.02, 0, .925), lean=-.03, curl=-.1, hands=sym(.20, .19, .96), nod=.02, brow=1.35, wide=1.32),
    b14_open=P(hip=(0, 0, .915), lean=.03, curl=-.2, hands=sym(.34, .21, 1.09), nod=-.05, brow=.85, wide=1.18),
    # Gold in the last picture: he sees Purple, gets ready, then exactly g_end
    b14_sees=P(hip=(-.02, 0, .905), lean=.03, curl=.1, hands=sym(.27, .18, 1.00), nod=.02, brow=.5, feet=AP),
    b14_ready=P(hip=(-.03, 0, .885), lean=.07, curl=.1, hands=sym(.29, .20, 1.02), nod=.0, brow=.8, wide=1.15, feet=AP),
    # Purple: a small playful toss, back with the arm, a soft push
    b14_hold=P(lean=.02, hands=[(.36, .06, .92), (.05, -.20, .80)], el=b14_el, nod=.12, brow=.2),
    b14_dip=P(hip=(-.02, 0, .895), lean=.05, hands=[(.36, .06, .88), (.05, -.20, .80)], el=b14_el, nod=.10, brow=.3),
    b14_wind=P(hip=(-.05, 0, .875), lean=-.02, hands=[(.28, .10, .90), (.07, -.21, .82)], el=b14_el, nod=.04, brow=.4),
    b14_push=P(hip=(.04, 0, .90), lean=.14, hands=[(.56, .06, 1.06), (.02, -.21, .81)], el=b14_el, nod=.04, brow=.35),
    b14_after=P(hip=(.03, 0, .905), lean=.10, hands=[(.53, .05, 1.10), (.03, -.21, .81)], el=b14_el, nod=.0, brow=.5))
SHOTS = [
    sh(bar(20), "know", "court", push((.58, -2.06, 1.40), (.285, -.04, 1.35), 38, "the band and the face that understands it in one picture", by=.09),
       dict(G=[(-1, "b14_band", *G_O, -14), (.02, "b14_lean", *G_O, -14, .30), (.38, "b14_spark", *G_O, -16, .18), (.72, "b14_open", *G_O, -22, .42)], P=[(-1, "b14_arm", *b14_PK), (.40, "b14_arm2", *b14_PK, .50)]),
       fingers=F("G", on=None, k=[(0, .4), (.7, .35), (1.1, .12)]) + F("P", "L", on=None, k=.35), mouth=dict(G=[(0, (-.1, 0.)), (.38, (.1, .0)), (.50, (.3, .45)), (.80, (.7, .25)), (1.15, (1., .1))], P=(1., 0.)),
       eyes=dict(G=[(-1, (.70, -.17, 1.06)),(.36, (.80, -.45, 1.72))], P=[(-1, (0., -.42, 1.5))]), glow=b13_warm, focus="G", fstop=5., fx=[MIST]),
    sh(beat(82), "knock", "court", hold(*CAM0, "the camera of the first picture, this time the ball comes back"),
       dict(G=[(-1, "b14_sees", *G_O, -90), (.50, "b14_ready", *G_O, -90, .26), (.92, "g_end", *G_O, -90, .30)],
            P=[(-1, "b14_hold", *b14_PP), (.0, "b14_dip", *b14_PP, .12), (.14, "b14_hold", *b14_PP, .14), (.34, "b14_dip", *b14_PP, .10), (.50, "b14_wind", *b14_PP, .24), (.78, "b14_push", *b14_PP, .22), (1.08, "b14_after", *b14_PP, .30)]),
       ball=[(-1, ("P", "onL")), (.12, ("P", "onL"), .28, .11), (1.03, BALL0, .399, .05)], ballspin=[(.73, -1.1), (2.13, 1.1)], fingers=F("G", on=None, k=.15) + F("P", "L"),
       eyes=dict(G=[(-1, (.75, -.65, 1.55)), (.93, (.1, -1.2, 1.2))], P=[(-1, "G")]), mouth=dict(G=(.8, 0.), P=(1., 0.)), focus="G", fstop=11., fx=[MIST]),
]
