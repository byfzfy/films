"""Part b8: the scenes hang, down, water. Everything in ../shots.py can be used here as it is. New names begin with b8_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# Downhill he faces 180: R = the foot at the wall, L = the foot near the camera. These legs are short: the standing knee must bend before the other foot gets over the edge.
# Out and low: the root is on the upper step. down: the root is half way (H lower), the front foot stands on the lower step, the back foot still on the upper one.
POSES = dict(
    b8_set=P(hip=(.02, 0, .94), lean=.05, nod=.14, feet=[(0, .15, 0), (0, -.15, 0)]),
    b8_out=P(hip=(-.02, .05, .80), lean=-.05, nod=.40, hands=[(.26, .60, 1.12), (.08, -.31, 1.04)], feet=[(0, .15, 0), (.52, -.15, .50)]),
    b8_low=P(hip=(.03, .05, .77), lean=.06, nod=.46, hands=[(.34, .60, 1.14), (.06, -.31, 1.02)], feet=[(0, .15, 0), (.52, -.15, .31)]),
    b8_down=P(hip=(.10, -.02, .74), lean=.12, nod=.36, hands=[(.30, .50, 1.00), (.02, -.31, .90)], feet=[(-.265, .15, 0), (.265, -.15, 0)]),
    b8_wow=P(hip=(-.02, 0, .93), lean=-.03, nod=.26, hands=[(.22, .56, 1.04), (.22, -.31, 1.00)], feet=[(0, .15, 0), (0, -.15, 0)]),
    b8_outL=P(hip=(0, -.05, .80), lean=.0, nod=.38, hands=[(-.02, .52, .98), (.28, -.31, 1.02)], feet=[(.50, .15, .48), (0, -.15, 0)]),
    b8_downL=P(hip=(.10, .02, .74), lean=.12, nod=.36, hands=[(-.06, .50, .96), (.32, -.31, 1.00)], feet=[(.265, .15, 0), (-.265, -.15, 0)]),
    b8_sure=P(hip=(.02, 0, .95), lean=.05, nod=.30, hands=[(.12, .44, .94), (.17, -.31, .92)], feet=[(0, .15, 0), (0, -.15, 0)]))
b8_H = TREAD / 2
SHOTS = [
    sh(("s11", ">", .12), "hang", look((2.47, -.7, 1.52), -34, 3.15, 46, "only the shoe, the edge and the water: will it work?", up=.12, by=.08), dict(You=[(0, "b8_set", X(2), YY, -165), (.10, "b8_out", X(2), YY, -168, .40), (.60, "b8_low", X(2), YY, -168, .40)]), W(sea(2)), wet=sea(3), face=dict(You=[(0, "determined"), (.35, "scared")]), focus="You"),
    sh(("s12", "You", -.05), "down", pull((-.05, -3.5, 1.50), (2.42, -.6, 1.94), 38, "backwards in front of your feet, the water between us", by=.05), dict(You=[(0, "b8_low", X(2), YY, -168), (.04, "b8_down", X(2) - b8_H, YY, -166, .22), (.30, "b8_wow", X(1), YY, -165, .34)]), W(DOWN(1, .22)), wet=sea(3), lines=[sea(2)], face=dict(You=[(0, "scared"), (.46, "shocked")]), focus="You", fstop=9),
    sh(("s12", "straight", -.05), "water", push(frm((1.98, -.7, 1.00), -16, 3.3, .16), (1.98, -.7, 1.00), 46, "low beside your shoes, down with them: the water runs from them", to=(frm((1.76, -.7, .76), -16, 3.2, .20), (1.76, -.7, .76)), t=(.15, .85)), dict(You=[(0, "b8_wow", X(1), YY, -165), (.12, "b8_outL", X(1), YY, -168, .32), (.44, "b8_downL", X(1) - b8_H, YY, -168, .26), (.76, "b8_sure", X(0), YY, -168, .38)]), W(DOWN(0, .62)), wet=sea(3), lines=[sea(2), sea(1)], face=dict(You="hopeful"), focus=(1.8, -.9, .9), fstop=9),
]
