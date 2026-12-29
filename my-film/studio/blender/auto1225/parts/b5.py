"""Part b5: the scenes chest, last, neck. Everything in ../shots.py can be used here as it is. New names begin with b5_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b5_poses = PO.update(
    # the brother holds the two bars left and right of his face (bars at x -.20 and .20 when he stands at BX, BY and looks to -76)
    b5_low=P(hip=(0, 0, .93), lean=.05, nod=-.06, hands=[(.37, .214, 1.05), (.29, -.097, 1.05)]),
    b5_high=P(hip=(.01, 0, 1.0), lean=-.02, nod=.08, hands=[(.37, .214, 1.30), (.30, -.097, 1.30)], toe=(.45, .45)),
    b5_chin=P(hip=(.02, 0, 1.01), lean=-.05, yaw=.34, nod=-.48, lx=.9, lz=.8, hands=[(.38, .214, 1.30), (.31, -.097, 1.30)], toe=(.5, .5)),
    b5_neck=P(hip=(0, 0, .97), lean=.0, nod=-.16, hands=[(.37, .214, 1.10), (.29, -.097, 1.10)]),
    b5_neckup=P(hip=(.02, 0, 1.03), lean=-.07, yaw=.32, nod=-.58, tilt=.07, lx=.9, lz=.8, hands=[(.38, .214, 1.12), (.31, -.097, 1.12)], toe=(.55, .55)),
    b5_arm=P(hip=(.03, 0, .97), lean=.06, nod=-.20, hands=[(.62, .37, 1.66), (.29, -.097, 1.20)]),
    # you: one step, then the right arm goes for the rope, then once more on the toes. The hand stays a little short of the red end of the rope
    b5_step=P(hip=(.18, 0, .93), lean=.20, nod=-.16, hands=[(.20, .38, .98), (.00, -.40, .90)], feet=[(-.04, .15, 0), (.50, -.15, 0)]),
    b5_stand=P(hip=(.02, 0, .93), lean=.02, nod=-.18, hands=[(.08, .40, .90), (.06, -.42, .90)]),
    b5_reach=P(hip=(.06, 0, .97), lean=.05, tw=.36, nod=-.14, hands=[(-.06, .42, .90), (.44, -.02, 1.24)], feet=[(-.10, .15, 0), (.10, -.15, 0)]),
    b5_strain=P(hip=(.05, 0, 1.02), lean=.07, tw=.46, nod=-.20, hands=[(-.12, .46, .94), (.46, .00, 1.37)], feet=[(-.10, .15, 0), (.10, -.15, 0)], toe=(.55, .40)))
def b5_foam(t, n, p=.5, size=.045, m=56, k=16):
    """a fine foam ring round him and a few small drops beside him, never in front of his face"""
    return [dict(k="ring", t=t, at=(BX, BY, sea(n) + .02), power=p, size=size, n=m, dur=.7, cols=["#ffffff", "#e8fbff"]), dict(k="debris", t=t, at=(BX + .62, BY - .40, sea(n)), n=k, power=p * .8, size=size * .8, dur=.6, cols=["#ffffff", "#bfeef6"])]
SHOTS = [
    sh(("s7", "The", -.05), "chest", push(frm((.36, 0, 1.12), 22, 3.9, .16), (.36, 0, 1.12), 52, "first the wet line goes under, then we are with him", to=(frm((-.04, 0, 1.14), 20, 2.45, .16), (-.04, 0, 1.14))), dict(Bro=bro((.17, "b5_high", .20), (.80, "b5_chin", .34), pose="b5_low")), W(UP(2, .10), *b5_foam(.18, 2)), wet=sea(2), look="late", shiver=dict(Bro=.006), face=dict(Bro=[(0, "worried"), (.20, "shocked"), (.80, "scared")]), eyes=dict(Bro=[(0, (2.7, -.6, 3.0)), (.18, (.1, -.9, .6)), (.76, None)]), focus="Bro"),
    sh(("s8", "One", -.05), "last", push((5.0, -3.1, 4.2), (3.2, -1.03, 2.98), 25, "from the bell down: rope, hand, you and far below him", by=.05), dict(You=[(0, "b5_step", X(2), YY, -6), (.06, "b5_stand", X(3), YY, -8, .32), (.44, "b5_reach", X(3), YY, -8, .34), (.84, "b5_strain", X(3), YY, -8, .24)], Bro=bro((.98, "b5_chin", .30), pose="b5_arm")), W(UP(3, .22), *b5_foam(.30, 3, .7, .06, 50)), wet=sea(3), look="late", face=dict(You=[(0, "determined"), (.52, "hopeful")], Bro="scared"), eyes=dict(You=[(0, (3.86, -.6, 3.1))], Bro=[(0, "You")]), focus="You", fstop=11),
    sh(("s8", "It's", -.05), "neck", look((-.09, .05, 1.24), 26, 2.1, 54, "so near that we hold our breath with him", up=.26, by=.13), dict(Bro=bro((.42, "b5_neckup", .30, -72), pose="b5_neck")), W([(0, sea(3)), (.28, sea(3) - .015), (.58, sea(3) + .04), (.95, sea(3) + .005), (1.35, sea(3) + .025)]), wet=sea(3), look="late", shiver=dict(Bro=.006), face=dict(Bro=[(0, "scared"), (.50, "worried")]), eyes=dict(Bro=[(0, (.1, -1.2, .9)), (.38, None)]), focus="Bro", fstop=4.5),
]
