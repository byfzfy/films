"""Part r1c: the scenes line, choose, hang. Everything in ../shots.py can be used here as it is. New names begin with r1c_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
r1c_poses = PO.update(
    # choose: the eyes go to the bell, to him, and down. No hand goes for the rope: it really is two steps away
    r1c_bell=P(hip=(.03, 0, .95), lean=.03, nod=-.36, hands=[(.16, .37, .94), (.06, -.38, .88)]),
    r1c_him=P(hip=(-.03, 0, .94), lean=-.02, yaw=-1.15, nod=.14, lx=-.9, lz=-.7, hands=[(.08, .38, .88), (.04, -.44, .92)]),
    # hang: the shoe feels for the step, shies back, and goes down again. It never stands still in the air
    r1c_out=P(hip=(-.02, .05, .80), lean=-.05, nod=.40, hands=[(.26, .60, 1.12), (.08, -.31, 1.04)], feet=[(0, .15, 0), (.50, -.15, .44)]),
    r1c_dip=P(hip=(.04, .05, .76), lean=.08, nod=.46, hands=[(.32, .60, 1.12), (.04, -.31, 1.00)], feet=[(0, .15, 0), (.54, -.15, .16)]),
    r1c_shy=P(hip=(-.04, .05, .81), lean=-.06, nod=.42, hands=[(.28, .62, 1.22), (.10, -.33, 1.10)], feet=[(0, .15, 0), (.46, -.15, .46)]))
SHOTS = [
    sh(("s10", "The", -.05), "line", crane(frm((2.46, -.9, 1.36), 16, 3.3, .24), (2.46, -.9, 1.36), (frm((2.46, -.9, 1.24), 16, 3.05, .24), (2.46, -.9, 1.24)), 48, "your shoes, the wet line and the water that sinks away under them, in one picture", late=.05), dict(You=[(0, "b7_foot", X(2) - .06, YY, -66)]), W([(0, sea(2) + .23), (.10, sea(2) + .23), (.68, sea(2) - .02), (.88, sea(2))]), wet=sea(3), look="late", face=dict(You="confused"), cheat=False, focus=(2.4, -1.1, 1.15), fstop=9),
    sh(("s11", "The", -.05), "choose", still_((1.98, -.4, 3.0), 14, 9.6, 41, "a choice needs no movement: both ends of the stairs in one picture", up=-.3), dict(You=[(0, "r1c_bell", X(2), YY, -22), (.50, "r1c_him", X(2), YY, -30, .34), (1.20, "lookup", X(2), YY, -20, .42)], Bro=bro((.55, "b7_point", .3), pose="bars")), W(sea(2)), wet=sea(3), look=("late", "gold", .20, 1.50), face=dict(You=[(0, "worried"), (("s11", "away", 0), "sad")], Bro="hopeful"), eyes=dict(Bro=[(0, "You")]), focus="You", fstop=16),
    sh(("s11", ">", .12), "hang", look((2.47, -.7, 1.52), -34, 3.15, 46, "only the shoe, the edge and the water: will it work?", up=.12, by=.08), dict(You=[(0, "b8_set", X(2), YY, -165), (.08, "r1c_out", X(2), YY, -168, .30), (.38, "r1c_dip", X(2), YY, -168, .26), (.64, "r1c_shy", X(2), YY, -168, .20), (.84, "b8_low", X(2), YY, -168, .34)]), W(sea(2)), wet=sea(3), face=dict(You=[(0, "determined"), (.35, "scared")]), focus="You"),
]
