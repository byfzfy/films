"""Part r1b: the scenes last, neck, back. Everything in ../shots.py can be used here as it is. New names begin with r1b_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
r1b_X3 = 3.05        # place on step 3: X(3) is so near to the landing (it begins at x 3.38) that the thick front leg stood in its stone
r1b_BRO = (-.085, .28)     # the brother a hand further back: his head is wholly behind the bars and stands in the gap, seen from the camera of neck
POSES = dict(
    # the hand sinks close to the body, so it never crosses the rope
    r1b_letgo=P(hip=(.0, 0, .95), lean=.0, nod=-.16, hands=[(.16, .34, 1.40), (.02, -.40, .88)], feet=[(-.06, .15, 0), (.06, -.15, 0)]),
    r1b_look=P(hip=(0, 0, .90), lean=.02, yaw=-1.30, nod=.12, lx=-.9, lz=-.7, hands=[(-.04, .38, .88), (.02, -.44, .94)]),
    # the step down: the knees give first, the right foot (near us) hangs over the lower step, then it stands. The left one stays planted on step 3
    # and the hips turn to us, so that the bent left knee points to us and not into the landing
    # the left foot stands a little in front of the hips: only then its sole lies flat on the stone while the knee is bent
    r1b_feel=P(hip=(-.10, .04, .77), lean=.15, yaw=-.65, nod=.18, lx=-.9, lz=-.7, hands=[(.12, .50, .98), (.06, -.56, 1.02)], feet=[(.17, .112, 0), (-.02, -.232, .20)]),
    r1b_sink=P(hip=(-.12, -.02, .79), lean=.16, yaw=-.65, nod=.20, lx=-.9, lz=-.7, hands=[(.14, .54, 1.00), (.08, -.58, 1.04)], feet=[(.19, .172, 0), (0, -.172, 0)]))
SHOTS = [
    sh(("s8", "One", -.05), "last", push((5.0, -3.1, 4.2), (3.2, -1.03, 2.98), 25, "from the bell down: rope, hand, you and far below him", by=.05), dict(You=[(0, "b5_step", X(2), YY, -6), (.06, "b5_stand", r1b_X3, YY, -8, .32), (.44, "b5_reach", r1b_X3, YY, -8, .34), (.84, "b5_strain", r1b_X3, YY, -8, .24)], Bro=bro((.98, "b5_chin", .30), pose="b5_arm")), W(UP(3, .22), *b5_foam(.30, 3, .7, .06, 50)), wet=sea(3), look="late", face=dict(You="determined", Bro="scared"), eyes=dict(You=[(0, (3.86, -.6, 3.1))], Bro=[(0, "You")]), focus="You", fstop=11),
    sh(("s8", "It's", -.05), "neck", still_((-.05, .10, 1.24), 14, 2.05, 54, "the picture holds its breath with him: only the water moves", up=.26), dict(Bro=[(0, "b5_neck", *r1b_BRO, -76), (.42, "b5_neckup", *r1b_BRO, -72, .30)]), W([(0, sea(3)), (.28, sea(3) - .015), (.58, sea(3) + .04), (.95, sea(3) + .005), (1.35, sea(3) + .025)]), wet=sea(3), look="late", shiver=dict(Bro=.006), face=dict(Bro=[(0, "scared"), (.50, "worried")]), eyes=dict(Bro=[(0, (.1, -1.2, .9)), (.38, None)]), focus="Bro", fstop=4.5),
    sh(("s9", "You", -.05), "back", push(frm((3.06, -.7, 2.52), 24, 5.0, .3), (3.06, -.7, 2.52), 48, "we sink with you: your foot goes back without you knowing what it does", to=(frm((2.84, -.7, 2.32), 24, 4.8, .3), (2.84, -.7, 2.32)), t=(.50, 1.)), dict(You=[(0, "r1b_letgo", r1b_X3, YY, -14), (.10, "r1b_look", r1b_X3, YY, -24, .34), (.58, "r1b_feel", 2.93, YY, -72, .32), (.92, "r1b_sink", 2.88, YY, -72, .28)]), W([(0, sea(3)), (1.06, sea(3)), (1.32, sea(2))]), wet=sea(3), look="late", face=dict(You=[(0, "determined"), (.34, "worried")]), cheat=False, focus="You"),
]
