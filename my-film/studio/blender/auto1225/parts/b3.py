"""Part b3: the scenes slip, drop, shout. Everything in ../shots.py can be used here as it is. New names begin with b3_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
def b3_poses():
    PO.update(
        # ---- You: the standing shoe (L) goes over the edge behind you, the other one was already on its way up
        b3_slide=P(hip=(-.10, 0, .86), lean=-.26, nod=-.04, hands=[(.36, .56, 1.40), (-.12, -.68, 1.18)], feet=[(-.22, .15, 0), (.34, -.17, .22)]),
        b3_land=P(hip=(-.14, 0, .72), lean=.40, nod=.10, lz=-.7, hands=[(.26, .56, 1.06), (.10, -.66, 1.08)], feet=[(-.22, .14, 0), (.02, -.20, 0)]),
        b3_catch=P(hip=(-.14, 0, .80), lean=.22, nod=.06, lz=-.9, hands=[(.22, .58, 1.18), (.08, -.66, 1.0)], feet=[(-.22, .14, 0), (.02, -.20, 0)]),
        # ---- the brother: both hands really on the two thin bars (x -.20 and .20), also when he turns to the wall
        b3_bars=P(hip=(0, 0, .94), lean=.05, nod=-.10, hands=[(.37, .18, 1.22), (.30, -.10, 1.18)]),
        b3_jolt=P(hip=(-.05, 0, .91), lean=-.05, nod=.24, hands=[(.42, .18, 1.22), (.35, -.10, 1.18)]),
        b3_see=P(hip=(-.03, 0, .95), lean=.03, nod=.10, hands=[(.42, .16, 1.22), (.24, -.10, 1.18)]),
        b3_wind=P(hip=(-.05, 0, .89), lean=-.04, nod=-.06, hands=[(.30, .40, 1.14), (.38, -.08, 1.16)]),
        b3_shout=P(hip=(.0, 0, .96), lean=.08, nod=-.24, open=1., hands=[(.40, .72, 1.50), (.34, -.08, 1.16)]),
        b3_down=P(hip=(.0, 0, .93), lean=.12, nod=-.16, open=1., hands=[(.42, .72, 1.26), (.34, -.08, 1.16)]))
b3_ready = b3_poses()
b3_line = (1.25, -.42, .80)      # toward the wet line beside the gate, a little nearer to us, so that no bar covers his eye
b3_you = (2.3, -.6, 2.7)         # your face
b3_x1 = X(1) - .05               # where you catch yourself: both shoes on step 1, the knees free of step 2
SHOTS = [
    sh(("s4", "But", -.05), "slip", push(frm((2.52, -.6, 2.10), 8, 4.7, .3), (2.52, -.6, 2.10), 48, "the picture drops with you, so we lose the step too", to=(frm((2.31, -.6, 1.84), 8, 4.75, .3), (2.31, -.6, 1.84)), t=(.50, .82), ease=(.35, .5)),
       dict(You=[(0, "lookup", X(2), YY, -10), (.10, "liftR", X(2), YY, -10, .26), (.48, "b3_slide", X(2), YY, -18, .18), (.72, "b3_land", b3_x1, YY, -30, .24), (1.10, "b3_catch", b3_x1, YY, -32, .28)]),
       W([(0, sea(2)), (.98, sea(2)), (1.45, .80)], dict(k="debris", t=.54, at=(2.52, -.98, 1.42), n=7, power=.28, size=.045, dur=.7, cols=["#c9b7a4", "#8f8078"])), wet=sea(2), hit=[.94], hitk=.6,
       face=dict(You=[(0, "determined"), (("s4", "slip", 0), "shocked")]), eyes=dict(You=[(0, (3.7, -2.7, 2.9)), (.90, (2.48, -1.5, 1.2))]), focus="You"),
    sh(("s4", "one", .0), "drop", still_((.54, 0, .98), 18, 4.55, 50, "a still picture: only the water moves, and only he and we see it", up=.25),
       dict(Bro=[(0, "b3_bars", BX, BY, -76), (.34, "b3_jolt", BX, BY, -76, .16), (.68, "b3_see", BX, BY, -70, .30)]),
       W([(0, .80), (.14, .79), (.46, sea(1) - .03), (.72, sea(1))]), wet=sea(2),
       face=dict(Bro=[(0, "scared"), (.42, "shocked")]), eyes=dict(Bro=[(0, b3_you), (.28, (.1, -.6, .56)), (.66, b3_line)]), focus="Bro"),
    sh(("s5", "Come", -.10), "shout", look((.13, 0, 1.12), 23, 3.45, 54, "nearer: he has something to say to us", by=.14),
       dict(Bro=[(0, "b3_see", BX, BY, -70), (.07, "b3_wind", BX, BY, -76, .13), (.21, "b3_shout", BX, BY, -96, .20), (.56, "b3_down", BX, BY, -96, .16), (.80, "b3_shout", BX, BY, -96, .20)]),
       W(sea(1)), wet=sea(2), face=dict(Bro=[(0, "shocked"), (("s5", "Come", .02), "panic"), (("s5", "down", .06), "shocked")]), eyes=dict(Bro=[(0, b3_line), (.06, b3_you)]), focus="Bro"),
]
