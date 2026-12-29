"""Part b8: the scenes foot, puddle, stairs, door. Everything in ../shots.py can be used here as it is. New names begin with b8_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b8_BED = (2.14, 1.25, -90)      # a little nearer to the edge of the bed, so that one leg gets out under the hem (inside he lies on LIE, in the middle of the blanket)
b8_L = {**_LIE, "hands": sym(.02, .17, .12), "feet": two((.80, .09, .02), (.80, -.20, .0))}      # the right leg lies stretched out a little to the side, so that neither knee nor shoe comes up through the blanket
b8_RAIL = dict(hands=two((.24, -.32, 1.12), (.02, -.32, .99)), yaw=.40, brow=1.1)      # the rail is on his right hand side: the left hand reaches over, both lie on it
POSES = dict(
    # one foot against the whole bed
    b8_under=P_(**{**b8_L, "wide": .08}, yaw=.55, nod=.12),
    b8_heard=P_(**{**b8_L, "wide": .35, "brow": .3}, yaw=-.55, nod=.18),
    b8_out=P_(**{**b8_L, "wide": .7, "brow": .7, "hip": (0, -.10, .13), "feet": two((.78, .06, .02), (.34, -.78, -.36))}, yaw=-.55, nod=.22),
    b8_toes=P_(**{**b8_L, "wide": 1.1, "brow": 1.2, "hip": (0, -.10, .13), "feet": two((.78, .06, .02), (.32, -.71, -.42)), "toe": (0, -.30)}, yaw=-.55, nod=.24),
    b8_in=P_(**{**b8_L, "wide": .06, "brow": 1.2, "curl": .3}, yaw=.20, nod=.30),
    b8_floor=P_(**{**b8_L, "wide": .8, "brow": .8, "hip": (0, -.10, .13), "feet": two((.78, .06, .02), (.32, -.70, -.44))}, yaw=-.55, nod=.26),
    # backwards down the stairs: one foot feels for the step below, the weight follows, the other foot comes after
    b8_hold=P_(hip=(-.03, 0, .875), lean=.14, curl=.5, nod=.26, feet=two((.02, .10, 0), (.0, -.10, 0)), **b8_RAIL),
    b8_feel=P_(hip=(-.05, 0, .76), lean=.26, curl=.6, nod=.40, side=.04, feet=two((.02, .10, 0), (-.28, -.10, 0)), **b8_RAIL),
    b8_down=P_(hip=(.02, 0, .80), lean=.24, curl=.7, nod=.30, side=-.04, feet=two((.30, .10, 0), (.0, -.10, 0)), **b8_RAIL),
    b8_legs=P_(hip=(-.04, .02, .83), lean=.24, curl=.9, nod=.34, feet=two((.02, .10, 0), (.0, -.10, 0)), **b8_RAIL),
    b8_legs2=P_(hip=(-.02, -.02, .805), lean=.25, curl=.9, nod=.35, feet=two((.02, .10, 0), (.0, -.10, 0)), **b8_RAIL),
    b8_give=P_(hip=(-.10, .02, .69), lean=.40, curl=1.0, nod=.10, side=.03, feet=two((.02, .10, 0), (.0, -.10, 0)), **b8_RAIL),      # the knees give way, the rail holds him
    # between warm and cold
    b8_cold=P_(hip=(-.01, 0, .905), lean=.03, curl=.7, nod=.04, brow=.9, hands=two((.24, -.06, 1.12), (.24, .06, 1.06)), el=[(.15, .9, -.5)] * 2, feet=A.APART),
    b8_cold2=P_(hip=(-.01, 0, .895), lean=.05, curl=.95, nod=.08, brow=1.1, hands=two((.24, -.09, 1.15), (.24, .09, 1.09)), el=[(.15, .9, -.5)] * 2, feet=A.APART),
    b8_back=P_(hip=(-.02, 0, .905), lean=.0, curl=.5, tw=-.60, yaw=-1.15, nod=.10, brow=1.1, wide=1.15, hands=two((.24, -.04, 1.08), (.20, .02, 1.02)), el=[(.15, .9, -.5)] * 2, feet=A.APART),
    b8_want=P_(hip=(-.05, -.02, .895), lean=-.05, curl=.7, tw=-.72, yaw=-1.20, nod=.20, tilt=.08, brow=1.3, wide=1.2, hands=two((.20, .04, 1.02), (.12, -.38, 1.02)), feet=A.APART),
    b8_offer=P_(hip=(.03, 0, .885), lean=.16, curl=.3, nod=.10, tilt=.18, hands=two((.10, .20, .84), (.52, -.12, 1.14)), feet=A.APART),
    b8_offer2=P_(hip=(.03, 0, .885), lean=.18, curl=.3, nod=.06, tilt=-.12, hands=two((.10, .20, .84), (.54, -.12, 1.22)), feet=A.APART))
SHOTS = [
    sh(sec(113), "foot", "room", push((.42, -.40, .78), (1.62, 1.08, .46), 40, "the whole fight is one foot, so we watch only that", to=((.55, -.20, .56), (1.52, 1.00, .30), 42), t=(.45, 1.)),
       dict(Y=[(-1, "b8_under", *LIE), (.12, "b8_heard", *LIE, .14), (.30, "b8_out", *b8_BED, .28), (.60, "b8_toes", *b8_BED, .12), (.80, "b8_in", *LIE, .20), (1.28, "b8_out", *b8_BED, .26), (1.58, "b8_floor", *b8_BED, .32)]),
       look="roomrain", z=dict(Y=.44), quilt=1, ring=[(0, 1.2)], noblob=1, noant=1, num=dict(t="1", at=(1.48, 1.20, .505), size=.14, turn=-15), fx=[dict(k="storm", n=170, at=(.35, 4.6, 0), box=(2.4, 1.2, 5))]),
    sh(word("s13", "rains", -.2), "puddle", "road", push((-7.6, -3.6, .40), (-8.0, -1.2, .70), 34, "the foot from the bed lands in the cold water", by=-.10), dict(Y=go(3.4, -8.35, 2.6, -1.2, "hunch")), feet=NEW, hit=[.14], hitk=.4,
       fx=[rain(who="Y"), dict(k="spray", t=.14, at=(-7.95, -1.28, 0), size=1., n=110, col="#bcd6ff", sheet="#b4ccec"), dict(k="splash", t=.14, at=(-7.95, -1.28, 0), size=.8)], blur=.3),
    sh(word("s13", "four", -.4), "stairs", "stairs", push((1.05, -3.3, 1.70), (-.95, .2, 1.66), 37, "step by step backwards, the stairs are bigger than he is", to=((-.35, -2.15, 1.80), (-1.32, .25, 1.72), 41), t=(.08, .75)),
       dict(Y=[(-1, "b8_hold", -1.90, .30, 180), (.35, "b8_feel", -1.90, .30, 180, .50), (.95, "b8_down", -1.62, .30, 180, .42), (1.50, "b8_hold", -1.62, .30, 180, .38), (2.30, "b8_feel", -1.62, .30, 180, .60), (3.00, "b8_down", -1.34, .30, 180, .42), (3.60, "b8_legs", -1.34, .30, 180, .40), (4.40, "b8_legs2", -1.34, .30, 180, .35), (5.30, "b8_give", -1.34, .30, 180, .55)]), feet=NEW, focus="Y"),
    sh(word("s14", None, -.2), "door", "stairs", push((.70, -2.45, 1.40), (1.90, -.20, 1.20), 36, "warm on one side, cold on the other, he stands exactly between", by=.12),
       dict(Y=[(-1, "b8_cold", 2.38, -.25, 0), (.10, "b8_cold2", 2.38, -.25, 0, .16), (.30, "b8_cold", 2.38, -.25, 0, .16), (.50, "b8_cold2", 2.38, -.25, 0, .16), (.90, "b8_back", 2.38, -.25, -55, .50), (1.75, "b8_want", 2.36, -.25, -75, .60)], S=[(-1, "e_blanketarm", 1.28, -.15, 0), (.55, "b8_offer", 1.28, -.15, 0, .55), (1.60, "b8_offer2", 1.28, -.15, 0, .60)]),
       leaf=1, feet=NEW, hold=dict(blanket=[(0, ("S", "hangR", TR((-.10, 0, .02))))]), smile=dict(S=[(0, .3), (1.2, .7)]), eyes=dict(Y=[(0, (8, -.3, 1.4)), (.90, (1.7, -.50, 1.15))], S=[(0, "Y")]), fx=[breath(every=1.)]),
]
