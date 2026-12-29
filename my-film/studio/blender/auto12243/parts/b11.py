"""Part b11: the scenes offer, lock. Everything in ../shots.py can be used here as it is. New names begin with b11_ . See studio/tools/parts.py."""
import motion
from storykit import P, PO, sym
from cinema import *
b11_low = A.LOW.update({"b11_sit", "b11_reach", "b11_take", "b11_up", "b11_lockA", "b11_lockB", "b11_lockC"})      # sit on the plate
b11_SF = two((.54, .16, 0), (.38, -.14, 0))
def b11_sitting(right, **k): return P(**{**dict(hip=(-.05, 0, .15), feet=b11_SF, hands=two((-.16, .30, .05), right), lean=-.10, curl=.6, nod=0., brow=.7), **k})
def b11_locking(**k): return P(**{**dict(hip=(-.02, 0, .15), feet=two((.74, .22, 0), (.68, -.20, 0)), hands=two((-.14, .30, .05), (.03, -.16, 1.175)), lean=.02, side=-.08, tilt=.14, nod=-.42, yaw=-.25, brow=.5, wide=1.05), **k})
def b11_giving(**k): return P(**{**dict(hip=(-.02, 0, .86), lean=.40, hands=two((.55, .15, .90), (.0, -.22, .80)), feet=two((.16, .13, 0), (-.20, -.13, 0)), nod=.05, brow=.2), **k})
POSES = dict(
    b11_sit=b11_sitting((.22, -.20, .38)),
    b11_reach=b11_sitting((.30, -.20, .66), lean=.0, curl=.4, brow=1.),              # half way: he is not sure
    b11_take=b11_sitting((.46, -.16, .86), lean=.14, curl=.2, brow=.55),
    b11_up=b11_sitting((.50, -.16, .90), hip=(.0, 0, .17), lean=.30, curl=.1, brow=.3),
    b11_give=b11_giving(),
    b11_haul=b11_giving(hip=(-.12, 0, .83), lean=.26, hands=two((.55, .15, .95), (-.12, -.26, .84)), brow=.1),        # his weight goes back, he begins to pull
    b11_lockA=b11_locking(nod=-.34, brow=.75, wide=1.1),
    b11_lockB=b11_locking(nod=-.38, lean=.05, tilt=.20, yaw=-.30, brow=.35, wide=.95),
    b11_lockC=b11_locking(),
    b11_hold=P(hip=(-.02, 0, .86), lean=.24, hands=two((.62, .14, 1.20), (.05, -.24, .80)), feet=two((.18, .12, 0), (-.24, -.13, 0)), nod=.20, brow=.15),
    b11_hold2=P(hip=(-.07, 0, .85), lean=.18, hands=two((.62, .14, 1.20), (.02, -.25, .82)), feet=two((.18, .12, 0), (-.24, -.13, 0)), nod=.16, brow=.1))
# offer: the two stand across the picture, so that both arms are on our side and the hands meet in front of the golden gate far away
b11_G, b11_P = (1.50, .30, -40), (2.367, -.429, 140)
b11_W = (1.749, -.118, .86)                                   # Gold's wrist when he takes the hand
b11_O = (.069, -.058, .05)                                    # Purple's wrist lies here from it
b11_WK = [(.77, b11_W), (.86, add(b11_W, (0, 0, -.025))), (1.12, add(b11_W, (0, 0, -.02))), (1.45, add(b11_W, (.035, -.03, .045))), (1.8, add(b11_W, (.045, -.038, .055)))]
# lock: the wrist gives a little, is pulled up, and rests exactly where the first picture has it
b11_L = [(0, add(LW, (0, 0, -.012))), (.35, add(LW, (0, 0, -.018))), (.85, add(LW, (0, 0, .008))), (1.30, LW)]
SHOTS = [
    sh(32.4, "offer", "canyon", push((-2.35, -.10, .80), (1.90, -.07, .98), 46, "the hand from the memory comes back, this time from above", by=.17, t=(.25, 1.)),
       dict(G=[(0, "b11_sit", *b11_G), (.34, "b11_reach", *b11_G, .22), (.58, "b11_take", *b11_G, .20), (1.10, "b11_up", *b11_G, .40)],
            P=[(-.2, "calmP", *b11_P), (.02, "b11_give", *b11_P, .36), (1.02, "b11_haul", *b11_P, .45)]),
       cling=dict(P=held("L", b11_WK, .34, 9, b11_O), G=held("R", b11_WK, .77)), fingers=LOCK("P", [(0, .25), (.30, .05), (.74, .12), (.86, 1)], [(0, .35), (.45, .05), (.76, .1), (.90, 1)]),
       eyes=dict(G=[(0, "P"), (.20, add(b11_W, b11_O)), (1.0, "P")], P=[(0, (1.50, .30, .85))]), strut=[(0, 14)], strutgone=-9, focus=b11_W, fstop=5., fx=[DRIFT]),
    sh(34.2, "lock", "canyon", push(near(LW, 1.5, .10)[0], near(LW)[1], 35, "the same grip as in the first picture, but this one holds", to=near(LW), t=(0., 1.)),
       dict(G=[(0, "b11_lockA", *LG, GA), (.40, "b11_lockB", *LG, GA, .50), (1.15, "b11_lockC", *LG, GA, .45)], P=[(0, "b11_hold", 1.93, -.30, 139), (.35, "b11_hold2", 1.93, -.30, 139, .55), (1.05, "b11_hold", 1.93, -.30, 139, .5)]),
       cling=grip("P", b11_L), fingers=LOCK("P", [(0, .95), (.35, .95), (.60, 1)], [(0, .95), (.45, .95), (.70, 1)]), eyes=dict(P=[(0, (LG[0], LG[1], .85))]), strut=[(0, 14)], strutgone=-9, focus="G", fstop=4., fx=[DRIFT]),
]
