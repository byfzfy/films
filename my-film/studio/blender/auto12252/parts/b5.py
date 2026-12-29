"""Part b5: the scenes final, dish, shot, rim. Everything in ../shots.py can be used here as it is. New names begin with b5_ . See studio/tools/parts.py.
Places in these scenes: Purple 2.9/.1 with his back to the hoop, Red on his near side, Blue behind him. The pass lane (y .1 to -.2) stays free.
The miss flies from b5_LET to b5_HITS: 1.436 s, true gravity. "shot" and "rim" show the same flight, so both use these two points."""
from storykit import P, PO, sym
from cinema import *
b5_LET = (.95, -.20, 1.75)       # where the ball leaves Gold's hands (20.05 s)
b5_HITS = (5.775, 0, 3.19)        # middle of the ball when it touches the front of the rim (21.48 s)
b5_PP, b5_RP, b5_BP = (2.90, .10, 180), (3.50, -.45, 137), (2.08, 1.00, -48)
b5_hop = [(.50, 0.), *[(round(.52 + .40 * i / 8, 3), round(.16 * 4 * i / 8 * (1 - i / 8), 4)) for i in range(9)], (.94, 0.)]   # height of Gold's jump: jump= would pull his hands off the ball
b5_WING = [(.2, .9, -.3), (.0, 1., -.1)]   # both elbows stick out: why it goes wrong
POSES = dict(
    b5_tight=P(hip=(0, 0, .915), lean=.03, curl=.35, hands=sym(.08, .22, .84), feet=WIDE_, brow=.9, wide=1.1),
    b5_low=P(hip=(-.06, 0, .80), lean=.20, hands=sym(.24, .27, .92), feet=WIDE_, nod=-.12, brow=.6),
    b5_ask=P(hip=(-.04, 0, .84), lean=.14, hands=sym(.37, .20, 1.20), feet=WIDE_, nod=-.08, brow=.3),
    b5_wind=P(hip=(-.07, 0, .85), lean=-.02, hands=sym(.20, .165, 1.24), feet=A.STEP),
    b5_press=P(hip=(-.06, 0, .74), lean=.32, hands=two((.32, .34, .98), (.42, -.34, 1.24)), feet=WIDE_, nod=-.22, brow=-.8),
    b5_press2=P(hip=(-.06, 0, .76), lean=.28, hands=two((.30, .40, 1.46), (.32, -.32, 1.02)), feet=WIDE_, nod=-.18, brow=-.5),
    b5_late=P(hip=(.03, 0, .80), lean=.28, hands=two((.24, .38, 1.00), (.60, -.10, 1.38)), feet=A.STEP, nod=-.15, brow=-.2),
    b5_dip=P(hip=(-.11, 0, .71), lean=.30, hands=sym(.32, .165, .96), feet=AP, nod=-.20),
    b5_set=P(hip=(-.01, 0, .88), lean=.02, hands=two((.36, .165, 1.48), (.36, -.165, 1.46)), el=b5_WING, feet=AP, nod=-.10),   # pushed from the chin, so his near arm stays under his eyes
    b5_bad=P(hip=(0, 0, .925), lean=-.09, side=.05, hands=two((.42, .175, 1.67), (.43, -.175, 1.64)), el=b5_WING, feet=AP, toe=(.6, .6), brow=.9),
    b5_end=P(hip=(0, 0, .92), lean=-.13, side=.08, hands=two((.14, .34, 1.50), (.46, -.26, 1.62)), el=b5_WING, feet=AP, toe=(.4, .4), brow=1.),
    b5_land=P(hip=(-.08, 0, .79), lean=.02, side=.06, hands=two((.14, .36, 1.36), (.42, -.30, 1.50)), el=b5_WING, feet=AP, brow=1.),
    b5_end2=P(hip=(-.04, 0, .885), lean=-.09, side=.05, hands=two((.12, .33, 1.24), (.38, -.32, 1.48)), el=b5_WING, feet=AP, brow=1.1),
    b5_yell=P(hip=(-.02, 0, .90), lean=-.05, curl=-.5, hands=sym(.30, .30, 1.80), feet=WIDE_, brow=-.5), b5_yell2=P(hip=(-.05, 0, .84), lean=.12, curl=-.3, hands=two((.46, .34, 1.52), (.38, -.30, 1.76)), feet=WIDE_, brow=-.5),
    b5_watch=P(hip=(-.03, 0, .88), lean=-.05, hands=sym(.22, .28, 1.08), feet=A.STEP, nod=-.30), b5_box=P(hip=(-.09, 0, .74), lean=.18, hands=sym(.24, .30, 1.36), feet=A.STEP, nod=-.35))
SHOTS = [
    sh(bar(6), "final", "final", travel([(0, (.93, -.20, .975), (.55, -.20, .955), 52), (.10, (.98, -.22, .99), (.55, -.20, .965), 50), (.45, (2.35, -2.5, 1.30), (.90, -.05, 1.25), 34), (.82, (1.95, -6.7, 1.65), (1.85, .5, 2.22), 30), (1, (1.9, -7.2, 1.70), (1.9, .5, 2.30), 30)], "the same cloth, and then how big it has become"),
       dict(G=[(-1, "b5_tight", *MISS), (.40, "b5_low", *MISS, .45)], P=[(-1, "b_dribL", 3.15, .15, 180), (.35, "b_dribL", *b5_PP, .40), (.98, "b_pass0", *b5_PP, .28)], R=[(-1, "b5_press", 3.85, -.62, 145), (.40, "b5_press", *b5_RP, .45)], B=[(-1, "b5_press2", 1.85, 1.32, -45), (.55, "b5_press2", *b5_BP, .45)]),
       dribble=[(-1, .96, "P", "L", .32667)], ball=[(-1, ("P", "underL")), (.96, ("P", "both"), .16)], fingers=F("P"),eyes=dict(G=[(-1, (5, -.2, 1.5)), (.5, "P")], R=[(-1, "P")], B=[(-1, "P")], P=[(-1, (.5, .6, 1.5)), (.9, "G")]), cheer=.35, focus=[(0, (.68, -.2, 1.0)), (.45, "G")], fstop=8., fx=[MIST]),
    sh(beat(26), "dish", "final", hold((-.60, -4.60, 1.45), (2.02, -.10, 1.35), 27, "beside Gold: the ball comes to him, the two others are left behind"),
       dict(G=[(-1, "b5_low", *MISS), (.10, "b5_ask", *MISS, .24), (.52, "b_chest", *MISS, .22)], P=[(-1, "b_pass0", *b5_PP), (.0, "b5_wind", *b5_PP, .16), (.18, "b_pass", *b5_PP, .15)], R=[(-1, "b5_press", *b5_RP), (.36, "b5_late", 3.42, -.50, 178, .32)], B=[(-1, "b5_press2", *b5_BP), (.42, "b5_late", 2.02, .98, -140, .32)]),
       ball=[(-1, ("P", "both")), (.32, ("G", "both"), .396, .17)], ballspin=[(.32, 0), (.72, -.6)], fingers=F("G") + F("P"), eyes=dict(G=[(-1, "P")], P=[(-1, "G")], R=[(-1, "P"), (.38, "G")], B=[(-1, "P"), (.44, "G")]), cheer=.35, focus="G", fstop=9., fx=[MIST]),
    sh(beat(27), "shot", "final", hold((1.30, -4.5, 1.15), (1.30, 0, 1.55), 31, "side view, whole body: one can read why it goes wrong"),
       dict(G=[(-1, "b_chest", *MISS), (.02, "b5_dip", *MISS, .28), (.34, "b5_set", *MISS, .20), (.55, "b5_bad", *MISS, .16), (.73, "b5_end", *MISS, .16), (.90, "b5_land", *MISS, .14), (1.06, "b5_end2", *MISS, .32)],
            R=[(-1, "b5_late", 3.42, -.50, 178), (-.20, "b5_yell", 2.0, -.95, 153, .70), (.62, "b5_yell2", 2.0, -.95, 153, .22), (.90, "b5_yell", 2.0, -.95, 153, .22), (1.18, "b5_yell2", 2.0, -.95, 153, .22)]), gait=dict(R="run"), z=dict(G=b5_hop),
       ball=[(-1, ("G", "both")), (.69, b5_LET, .03), (.72, b5_HITS, 1.436, 2.5)], ballspin=[(0, 0), (.72, 0), (2.1, -2.)], fingers=F("G"), eyes=dict(G=[(-1, RIM), (.36, "R")], R=[(-1, "G")]), mouth=dict(R=(.6, 1.)), cheer=[(.2, .35), (.7, 0.)], focus="G", fstop=9., fx=[MIST]),
    sh(beat(29), "rim", "final", push((4.40, -3.60, 1.20), (4.65, 0, 3.75), 25, "from below the hoop is far away, and we come closer until the blow", to=((4.90, -1.90, 1.70), (5.85, 0, 3.35), 30), t=(0., .5), hand=0),
       dict(B=[(-1, "b5_watch", 4.75, .55, 0), (.10, "b5_watch", 5.10, .45, 0, .45), (.80, "b5_box", 5.10, .45, 0, .30)], P=[(-1, "b5_watch", 4.05, .90, 0)]), eyes=dict(B=[(-1, (3.8, 0, 5.)), (.4, (5.3, 0, 4.)), (.74, (5.9, 0, 4.2))], P=[(-1, (3.8, 0, 5.)), (.45, (5.3, 0, 4.)), (.78, (5.9, 0, 4.2))]),
       ball=[(-1, b5_LET), (-.72, b5_HITS, 1.436, 2.5), (.716, (5.90, 0, 4.35), .70, .28)], ballspin=[(-.7, 0), (.7, -2), (1.4, -2.6)], net=[(.72, .35)], hit=[.716], hitk=.7, fx=[dict(k="drops", t=.716, at=(5.77, 0, 3.06), n=18, size=.45)], focus=(5.9, 0, 3.1), fstop=7.),
]
