"""Part b13: the scenes taps3, team, worn, first. Everything in ../shots.py can be used here as it is. New names begin with b13_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # small Gold: the hand comes clearly off the ball between the two taps (in front of him, never over the face), and he offers the word with his whole body
    b13_up=P(lean=.0, hands=[(.40, .03, .84), (.44, -.15, 1.49)], el=[(-.5, .5, -.8), (-.2, .8, -.8)], nod=.08, brow=.2),
    b13_tap=P(lean=.04, hands=[(.40, .03, .825), (.42, -.06, 1.31)], el=[(-.5, .5, -.8), (-.2, .9, -.5)], nod=.12),
    b13_offer=P(hip=(.03, 0, .90), lean=.13, hands=sym(.40, .22, 1.08), nod=-.08, brow=.5),
    # small Purple: head up first, shoulders still in; a small sink; then c_tall
    b13_peek=P(hip=(-.03, 0, .90), lean=.10, curl=.8, nod=.05, hands=[(.16, .06, .90), (.13, -.10, .84)], brow=1.),
    b13_sink=P(hip=(-.05, 0, .84), lean=.20, curl=1., nod=.10, hands=[(.18, .05, .92), (.12, -.12, .82)], brow=.8),
    # Purple today: the wrist with the band goes a little toward Gold
    b13_lift=P(lean=.05, hands=[(.37, -.02, 1.22), (.04, -.20, .80)], nod=.02, brow=.5))
FAST = {"b13_up", "b13_tap"}
b13_g = (-1.00, -.30, -12)                                       # Gold turned a little to us, so that his face is seen
b13_eyeg, b13_eyep = (-1.00, -.80, 1.0), (-.35, -.75, 1.0)       # looks at the other one, but on our side of him: both faces stay visible
b13_wp, b13_wP = wrist(p_, "c_tall", .62), wrist(P_O, "p_look", 1.08)
b13_warm = [dict(at=(.05, -1.00, 2.05), k=.40, col="#ffc890")]   # the lamp at the gate reaches his face
SHOTS = [
    sh(bar(18.5), "taps3", "memory", hold((-.50, -2.62, .86), (-.65, -.3, .78), 36, "child height and still: two taps and one head that comes up"),
       dict(p=[(-1, "c_shy", *p_), (.40, "b13_peek", *p_, .26)], g=[(-1, "b13_up", *b13_g), (-.08, "b13_tap", *b13_g, .07), (.08, "b13_up", *b13_g, .14), (.27, "b13_tap", *b13_g, .08), (.45, "b13_up", *b13_g, .24)]),
       ball=[(-1, ("g", "onL"))], fingers=F("g") + F("p", on=None, k=.45), newband=dict(p=1), mouth=dict(p=(-.6, 0.), g=(.5, 0.)),
       eyes=dict(p=[(-1, (-.60, -.60, .25)), (.10, (-.75, -.60, .62)), (.42, b13_eyeg)], g=[(-1, (-.68, -.50, .55)), (.42, b13_eyep)]), focus="p", fstop=2.8, fx=[MOTES]),
    sh(beat(75), "team", "memory", travel([(0, (-.90, -2.30, .94), (-.62, -.3, .82), 36), (.40, (-.88, -2.22, .94), (-.61, -.3, .83), 36), (.88, *bandcam(b13_wp, .62, .80), 45), (1, *bandcam(b13_wp, .62, .80), 45)], "from both of them to the band, and there it rests for the match cut", hand=0),
       dict(p=[(-1, "b13_peek", *p_), (.10, "b13_sink", *p_, .20), (.34, "c_tall", *p_, .32)], g=[(-1, "c_hold", *b13_g), (.18, "b13_offer", *b13_g, .24), (.66, "c_hold", *b13_g, .32)]), ball=[(-1, ("g", "both"))], fingers=F("g") + F("p", on=None, k=[(0, .45), (.4, .45), (.8, .7)]), newband=dict(p=1),
       mouth=dict(g=[(0, (.5, .1)), (.08, (.4, .6)), (.20, (.5, .2)), (.28, (.4, .5)), (.36, (.5, 0.)), (.44, (.4, .6)), (.56, (.6, .1)), (.68, (.8, .5)), (.92, (.9, 0.))], p=[(.30, (-.6, 0.)), (.70, (.9, 0.))]),
       eyes=dict(p=[(-1, b13_eyeg), (.74, add(b13_wp, (0, -.12, 0)))], g=[(-1, b13_eyep)]), focus=[(0, "p"), (.6, "p"), (1.1, b13_wp)], fstop=2.2, fx=[MOTES]),
    sh(beat(77), "worn", "court", travel([(0, *bandcam(b13_wP, 1.08, .80), 45), (.36, *bandcam(b13_wP, 1.08, .80), 45), (1, (.46, -1.82, 1.52), (.89, -.11, 1.55), 45)], "the same band today, then the face above it", hand=0),
       dict(P=[(-1, "p_look", *P_O), (.24, "p_show", *P_O, .34)]), fingers=F("P", "L", on=None, k=[(0, .7), (.18, 1.), (.40, .6)]), mouth=dict(P=[(.30, (-.35, 0.)), (.62, (1., 0.))]), eyes=dict(P=[(-1, add(b13_wP, (0, -.15, 0))), (.30, (0., -.55, 1.5))]),
       glow=b13_warm, focus=[(0, b13_wP), (.28, b13_wP), (.60, "P")], fstop=4., fx=[MIST]),
    sh(beat(78), "first", "court", push((-.10, -1.14, 1.56), (.84, -.11, 1.56), 39, "we stand beside Gold now: he says it to him and to us", by=.07),
       dict(P=[(-1, "p_show", *P_O), (.16, "b13_lift", *P_O, .30), (.74, "p_smile", *P_O, .50)]), fingers=F("P", "L", on=None, k=[(0, .6), (.7, .6), (1.2, .35)]),
       mouth=dict(P=[(0, (1., 0.)), (.10, (.7, .4)), (.24, (.8, .1)), (.34, (.8, .45)), (.50, (.9, 0.)), (.60, (1., .4)), (.76, (.9, .05)), (.88, (.8, .4)), (1.10, (1., .1)), (1.26, (1., 0.))]), eyes=dict(P=[(-1, (0., -.42, 1.5))]), glow=b13_warm, focus="P", fstop=4., fx=[MIST]),
]
