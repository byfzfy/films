"""Part b1: the scenes open, shock, back, away. Everything in ../shots.py can be used here as it is. New names begin with b1_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # Gold: picture 0 keeps the open hands of g_shock / g_end, so the last picture of the film fits
    b1_jolt=P(hip=(.0, 0, .905), lean=.10, curl=.5, hands=sym(.42, .17, .97), nod=.10, brow=1.4, wide=1.35, feet=AP),
    b1_rock=P(hip=(-.10, 0, .89), lean=-.17, curl=.2, hands=sym(.34, .22, 1.16), nod=-.04, brow=1.5, wide=1.35, feet=two((-.16, .19, 0), (-.02, -.19, 0))),
    b1_empty=P(hip=(-.06, 0, .895), lean=.07, curl=.8, hands=sym(.33, .19, 1.04), nod=.30, brow=1.4, wide=1.2, feet=two((-.16, .19, 0), (-.02, -.19, 0))),
    b1_sees=P(hip=(-.03, 0, .905), lean=.05, curl=.7, hands=sym(.33, .19, 1.04), nod=.12, brow=.55, wide=1.0, feet=AP),
    b1_wide=P(hip=(-.03, 0, .915), lean=-.05, curl=.1, hands=sym(.33, .19, 1.06), brow=1.6, wide=1.35, feet=AP),
    b1_dart=P(hip=(-.03, 0, .915), lean=-.04, curl=.2, hands=sym(.33, .19, 1.05), brow=1.6, wide=1.35, lx=1.5, feet=AP),
    b1_sink=P(hip=(-.03, 0, .895), lean=.04, curl=.9, hands=sym(.24, .19, .94), brow=1.25, wide=1.08, lx=.8, feet=AP),
    b1_hang=P(hip=(-.02, 0, .915), lean=.02, curl=.4, hands=sym(.27, .19, .98), brow=1., feet=AP),
    b1_drop=P(hip=(-.04, 0, .885), lean=.20, curl=1.2, hands=sym(.11, .17, .78), nod=.34, brow=.9, feet=AP),
    # Red: the near (left) arm goes across the picture above the ball, sweeps down on our side of Gold and lets the chest turn
    b1_swing0=P(hip=(-.04, 0, .88), lean=.02, tw=.45, hands=two((.16, .46, 1.62), (.16, -.28, .96)), feet=two((.28, .13, 0), (-.34, -.13, 0)), brow=-.9),
    b1_swat=P(hip=(.04, 0, .87), lean=.20, tw=-.35, hands=two((.77, .24, 1.213), (-.10, -.32, .98)), feet=two((.28, .13, 0), (-.34, -.13, 0)), brow=-.9),
    b1_thru=P(hip=(.05, 0, .85), lean=.26, tw=-.50, hands=two((.44, .50, .90), (-.16, -.30, 1.04)), feet=two((.28, .13, 0), (-.34, -.13, 0)), brow=-.7),
    b1_smug=P(lean=-.10, curl=-.6, hands=sym(.0, .30, .88), feet=WIDE_, nod=-.08, brow=-.35),
    b1_talk=P(lean=-.08, curl=-.5, tw=-.20, hands=two((.0, .30, .88), (.14, -.42, 1.12)), el=[(-.9, .3, -.3), (-.4, .6, -.8)], feet=WIDE_, nod=-.06, brow=-.45),
    b1_wind=P(lean=-.05, curl=-.4, tw=.05, hands=two((.0, .30, .88), (.34, -.14, 1.16)), el=[(-.9, .3, -.3), (-.4, .7, -.7)], feet=WIDE_, nod=-.04, brow=-.45),
    b1_shoo=P(lean=-.10, curl=-.6, tw=-.35, hands=two((.0, .30, .88), (.22, -.62, 1.16)), el=[(-.9, .3, -.3), (-.4, .6, -.8)], feet=WIDE_, nod=-.10, brow=-.5),
    # Blue
    b1_near=P(lean=.02, curl=.2, hands=sym(.04, .21, .82), feet=AP, brow=.5),
    b1_over=P(lean=.02, curl=.35, hands=sym(.03, .22, .82), feet=AP, nod=.06, brow=1.1),
)
b1_fast = A.FAST.update({"b1_swat", "b1_thru", "b1_jolt", "b1_shoo", "b1_dart"})
SHOTS = [
    sh(0.0, "open", "court", hold(*CAM0, "low and still: the ball does the moving, straight at us"),
       dict(G=[(-1, "g_shock", *G_O, -90), (.0, "b1_jolt", *G_O, -90, .08), (.12, "b1_rock", *G_O, -90, .18), (.38, "b1_empty", *G_O, -90, .26)],
            R=[(-1, "b1_swing0", .72, .22, 200), (-.24, "b1_swat", .72, .22, 200, .12), (.02, "b1_thru", .72, .22, 203, .14), (.22, "b1_smug", .59, .50, 262, .40)],
            B=[(-1, "b1_near", .44, 1.05, 215), (.08, "b1_near", .40, 1.22, 30, .46)], P=[(-1, "p_still", -1.10, 3.3, 100)]),
       ball=[(-1, BALL0), (0, (-.42, -2.0, .86), .55, .03)], ballspin=[(-.7, -1.1), (.7, 1.1)], fingers=F("G", on=None, k=.15) + F("R", "L", on=None, k=.08),
       eyes=dict(G=[(-1, (.1, -1.2, 1.2)), (.36, (0, -.75, 1.05))], B=[(-1, "G"), (.10, (4., 2., 1.5))], R=[(-1, (.05, -.5, 1.2)), (.24, (.45, -1.5, 1.45))]),
       hit=[.03], hitk=.4, fx=[MIST, dict(k="drops", t=0, at=(.05, -.45, 1.02), n=12, size=.32, dur=.45)], focus="G", fstop=11.),
    sh(beat(1), "shock", "court", push((.10, -1.02, 1.55), (.01, -.10, 1.575), 58, "the hurt is the subject, nothing else", to=((.12, -.90, 1.58), (.05, -.10, 1.59), 60), t=(.0, .75)),
       dict(G=[(-1, "b1_sees", *G_O, -90), (.05, "b1_wide", *G_O, -90, .16), (.70, "b1_dart", *G_O, -90, .08), (.98, "b1_sink", *G_O, -90, .40)]),
       eyes=dict(G=[(0, (.03, -1., 1.35)), (.05, "camera"), (.80, (.50, -1.25, 1.52))]), focus="G", fstop=3.2, fx=[MIST]),
    sh(beat(3), "back", "court", push((.35, -1.55, 1.35), (1.42, 1.25, 1.20), 38, "one look back is all Gold gets, and we go on with them", to=((.72, -1.55, 1.35), (1.92, 1.25, 1.20), 38), ease=(.1, .1), hand=.1),
       dict(B=go("b1_over", .35, 1.14, 1.85, 1.32, 8, -.6, .85), R=go("r_proud", .98, .92, 2.62, 1.12, 8, -.66, .85)), eyes=dict(B=[(-1, (0, 0, 1.5)), (.38, (5, 1.7, 1.5))]), focus="B", fstop=4., fx=[MIST]),
    sh(bar(1), "away", "court", hold((-.95, -1.35, 1.45), (1.65, .75, 1.12), 28, "we are left behind together with Gold"),
       dict(G=[(-1, "b1_hang", *G_O, 25), (.76, "b1_drop", *G_O, 25, .60)],
            R=[(-1, "b1_talk", 1.80, .72, -102), (.22, "b1_wind", 1.80, .72, -102, .22), (.46, "b1_shoo", 1.80, .72, -102, .13), (.72, "b1_smug", 1.86, .76, -28, .22), (.92, "b1_smug", 3.30, 1.75, 34, 1.0)],
            B=go("b_join", 1.80, .40, 4.15, 1.35, 22, -1, 1.5)),
       eyes=dict(R=[(-1, "G"), (1.12, (8, 3, 1.5))]), fingers=F("R", "R", on=None, k=[(0, .45), (.44, .5), (.56, .05), (.85, .1), (1.05, .5)]) + F("R", "L", on=None, k=.5),
       mouth=dict(R=[(0, (.3, .1)), (.07, (.3, .7)), (.16, (.3, .25)), (.24, (.3, .8)), (.33, (.3, .2)), (.47, (.4, 1.)), (.64, (.4, .2)), (.78, (.2, .7)), (.90, (.2, .2)), (1.0, (.2, .7)), (1.10, (.3, .1)), (1.20, (.3, .8)), (1.36, (.4, 0.))]),
       focus="R", fstop=5.6, fx=[MIST]),
]
