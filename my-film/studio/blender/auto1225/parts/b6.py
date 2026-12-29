"""Part b6: the scenes back, notreach, point. Everything in ../shots.py can be used here as it is. New names begin with b6_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # You: the arm sinks from the rope (in front, so the face stays free), then the step nobody planned: knees give, arms spread for balance
    b6_letgo=P(hip=(.03, 0, .96), lean=.0, nod=-.20, hands=[(.04, .38, .88), (.50, -.36, 1.28)], feet=[(-.06, .15, 0), (.10, -.15, 0)]),
    b6_sink=P(hip=(-.03, 0, .90), lean=.06, yaw=-1.15, nod=.18, lx=-.9, lz=-.7, hands=[(.16, .56, 1.06), (.08, -.58, 1.08)]),
    # the brother: up toward you = it looks like "help". Level to the side = the wet line. The swing between them goes over the cut
    b6_reach=P(hip=(.04, .02, .95), lean=.08, hands=[(.44, .56, 1.76), (.34, -.20, 1.16)], nod=-.20, open=.6),
    b6_swing=P(hip=(.05, .06, .955), lean=.06, side=.05, hands=[(.33, .73, 1.55),(.34, -.20, 1.16)], nod=-.10),
    b6_point=P(hip=(.0, .08, .97), lean=-.05, side=.07, hands=[(.27, .89, 1.49), (.34, -.20, 1.16)], nod=-.08))
b6_LINE = (1.4, -.05, 1.10)
b6_YOU = (2.75, -.8, 2.95)      # what he shows and whom he shows it to
# One fall of the water over the cut: it starts in the last ticks of back, when the shoe lands, and goes on in notreach
SHOTS = [
    sh(("s9", "You", -.05), "back", push(frm((3.06, -.7, 2.52), 24, 5.0, .3), (3.06, -.7, 2.52), 48, "we sink with you: your foot goes back without you knowing what it does", to=(frm((2.84, -.7, 2.32), 24, 4.8, .3), (2.84, -.7, 2.32)), t=(.50, 1.)), dict(You=[(0, "b6_letgo", X(3), YY, -14), (.10, "lookback", X(3), YY, -48, .34), (.84, "b6_sink", X(2), YY, -56, .32)]), W([(0, sea(3)), (1.06, sea(3)), (1.32, sea(2))]), wet=sea(3), look="late", face=dict(You=[(0, "hopeful"), (.34, "worried")]), cheat=False, focus="You"),
    sh(("s9", "He", -.05), "notreach", push((1.62, -2.75, 2.00), (.30, 0, 1.14), 46, "from your eyes to him: we look again, longer, and the wet line comes into the picture", to=((1.46, -2.55, 1.86), (.38, 0, 1.12))), dict(Bro=bro((1.12, "b6_swing", .45, -88), pose="b6_reach")), W([(0, sea(3) - .07), (.20, sea(2) - .03), (.44, sea(2))]), wet=sea(3), look="late", face=dict(Bro=[(0, "scared"), (1.0, "worried")]), eyes=dict(Bro=[(0, b6_YOU), (1.0, b6_LINE)]), focus="Bro"),
    sh(("s9", "He's", -.05), "point", still_((.50, -.05, 1.10), 2, 4.2, 52, "the arm stands still, so the picture does too: face, arm, wet line in one row", up=.2), dict(Bro=bro((.06, "b6_point", .30, -88), pose="b6_swing", a=-88)), W(sea(2)), wet=sea(3), look="late", gest=dict(Bro=[(.62, "nod")]), face=dict(Bro=[(0, "worried"), (.45, "hopeful")]), eyes=dict(Bro=[(0, b6_LINE), (.42, b6_YOU)]), focus="Bro"),
]
