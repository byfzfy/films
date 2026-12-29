"""Part r2a: the scenes shout, neck, hang. Everything in ../shots.py can be used here as it is. New names begin with r2a_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # ---- shout: the body stays behind the bars, the left arm goes out slanting through the wide gap, so no bar touches the sleeve
    r2a_see=P(hip=(-.02, 0, .95), lean=.02, nod=.10, hands=[(.40, .58, 1.18), (.34, -.21, 1.18)]),
    r2a_wind=P(hip=(-.06, 0, .89), lean=-.04, nod=-.04, hands=[(.36, .60, 1.08), (.34, -.21, 1.14)]),
    r2a_shout=P(hip=(.0, 0, .97), lean=.03, nod=-.24, open=1., hands=[(.38, .62, 1.64), (.34, -.21, 1.18)]),
    r2a_down=P(hip=(.0, 0, .92), lean=.04, nod=-.14, open=1., hands=[(.40, .64, 1.22), (.34, -.21, 1.14)]),
    # ---- neck: both arms lie on the water left and right of the bars, so the head has a body
    r2a_float=P(hip=(0, 0, .97), lean=.0, nod=-.16, hands=[(.44, .56, 1.54), (.46, -.44, 1.54)]),
    r2a_floatup=P(hip=(.0, 0, .995), lean=-.02, yaw=.10, nod=-.26, tilt=.07, lx=.9, lz=.8, hands=[(.44, .58, 1.64), (.46, -.46, 1.62)], toe=(.4, .4)),
    # ---- hang: the shoe lands on the edge and stays there. The knees sink, then it goes over the edge once and down into the cut
    r2a_edge=P(hip=(.03, .03, .90), lean=.04, nod=.36, hands=[(.18, .52, 1.00), (.10, -.36, .94)], feet=[(0, .15, 0), (.20, -.15, 0)]),
    r2a_peer=P(hip=(.05, .05, .82), lean=.12, nod=.46, hands=[(.30, .60, 1.10), (.10, -.42, 1.02)], feet=[(0, .15, 0), (.20, -.15, 0)]))
r2a_Y = .23
SHOTS = [
    sh(("s5", "Come", -.10), "shout", look((.13, 0, 1.12), 23, 3.45, 54, "nearer: he has something to say to us", by=.14),
       dict(Bro=[(0, "r2a_see", BX, r2a_Y, -88), (.07, "r2a_wind", BX, r2a_Y, -90, .13), (.21, "r2a_shout", BX, r2a_Y, -90, .20), (.56, "r2a_down", BX, r2a_Y, -90, .16), (.80, "r2a_shout", BX, r2a_Y, -90, .20)]),
       W(sea(1)), wet=sea(2), face=dict(Bro=[(0, "shocked"), (("s5", "Come", .02), "cry")]), eyes=dict(Bro=[(0, b3_line), (.06, b3_you)]), focus="Bro"),
    sh(("s8", "It's", -.05), "neck", still_((-.05, .10, 1.27), 14, 2.95, 54, "the picture holds its breath with him: only the water moves", up=.15), dict(Bro=[(0, "r2a_float", *r1b_BRO, -80), (.42, "r2a_floatup", *r1b_BRO, -78, .30)]), W([(0, sea(3)), (.28, sea(3) - .015), (.58, sea(3) + .04), (.95, sea(3) + .005), (1.35, sea(3) + .025)]), z=dict(Bro=.045), wet=sea(3), look="late", shiver=dict(Bro=.006), face=dict(Bro=[(0, "scared"), (.50, "worried")]), eyes=dict(Bro=[(0, (.1, -1.2, .9)), (.38, None)]), focus="Bro", fstop=4.5),
    sh(("s11", ">", .12), "hang", look((2.47, -.7, 1.52), -34, 3.15, 46, "only the shoe, the edge and the water: will it work?", up=.12, by=.08), dict(You=[(0, "b8_set", X(2), YY, -165), (.08, "r2a_edge", X(2), YY, -168, .28), (.44, "r2a_peer", X(2), YY, -168, .34), (.84, "b8_low", X(2), YY, -168, .34)]), W(sea(2)), wet=sea(3), face=dict(You=[(0, "determined"), (.35, "scared")]), focus="You"),
]
