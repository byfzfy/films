"""Part r1d: the scenes down, water, drain. Everything in ../shots.py can be used here as it is. New names begin with r1d_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# One step down = two keys: the front shoe goes to the lower step while the hip sinks, then the back shoe follows at once. The numbers were searched so that
# every shoe stays within reach of its leg at every moment (shin 0.33 to 0.44, a change of 1.21 at most): change a time, hip or foot only together with the others.
# The right hand stays in front of the body: behind it is the wall.
POSES = dict(
    r1d_dn=P(hip=(-.095, .05, .664), lean=.08, nod=.34, hands=[(.30, .48, 1.00), (.16, -.29, .96)], feet=[(-.151, .15, 0), (.379, -.15, 0)]),
    # water: the shoe slides out over the edge first, low, then goes down
    r1d_edge=P(hip=(.02, .04, .804), lean=.05, nod=.36, hands=[(-.02, .52, .98), (.28, -.29, 1.02)], feet=[(.224, .15, .03), (0, -.15, 0)]),
    r1d_dnL=P(hip=(.14, .05, .835), lean=.08, nod=.34, hands=[(-.06, .50, .96), (.32, -.29, 1.00)], feet=[(.226, .15, 0), (-.304, -.15, 0)]),
    # drain: two steps, knees soft in between, the right shoe already near the edge for the second one
    r1d_dr1=P(hip=(.17, .05, .899), lean=.08, nod=.34, hands=[(.30, .48, 1.00), (.16, -.29, .96)], feet=[(-.290, .15, 0), (.239, -.15, 0)]),
    r1d_mid=P(hip=(.05, .03, .79), lean=.10, nod=.30, hands=[(.06, .42, .90), (.22, -.30, .94)], feet=[(-.03, .15, 0), (.12, -.15, 0)]),
    r1d_dr2=P(hip=(.046, .05, .628), lean=.08, nod=.34, hands=[(-.06, .50, .96), (.32, -.29, 1.00)], feet=[(.412, .15, 0), (.002, -.15, 0)]))
SHOTS = [
    sh(("s12", "You", -.05), "down", pull((-.05, -3.5, 1.50), (2.42, -.6, 1.94), 38, "backwards in front of your feet, the water between us", by=.05), dict(You=[(0, "b8_low", X(2), YY, -168), (.04, "r1d_dn", X(2) - .285 * TREAD, YY, -166, .20), (.18, "b8_wow", X(1), YY, -165, .306)]), W(DOWN(1, .22)), wet=sea(3), lines=[sea(2)], face=dict(You=[(0, "scared"), (.46, "shocked")]), focus="You", fstop=9),
    sh(("s12", "straight", .20), "water", push(frm((1.98, -.7, 1.00), -16, 3.3, .16), (1.98, -.7, 1.00), 46, "low beside your shoes, nearly still: you go down through the picture and the water runs from you", to=(frm((1.94, -.7, .95), -16, 3.25, .17), (1.94, -.7, .95)), t=(.15, .95)), dict(You=[(0, "b8_wow", X(1), YY, -165), (.12, "r1d_edge", X(1), YY, -168, .30), (.42, "r1d_dnL", X(1) - .574 * TREAD, YY, -168, .236), (.613, "b8_sure", X(0), YY, -168, .285)]), W(DOWN(0, .62)), wet=sea(3), lines=[sea(2), sea(1)], face=dict(You="hopeful"), focus=(1.8, -.9, .9), fstop=9),
    sh(("s12", ">", .02), "drain", crane((.80, -5.0, 1.45), (.52, -.1, 1.12), ((.80, -5.0, 1.20), (.52, -.1, .90)), 48, "the look sinks with the water: knees, feet, stone, he comes free", t=(.10, .75)),
       dict(Bro=[(0, "b9_down", 0, BY, -84), (.24, "b9_light", 0, BY, -84, .24), (.56, "b9_other", 0, BY, -84, .24), (.92, "b9_up", 0, BY, -72, .28)],
            You=[(0, "b9_on", X(0), YY, -166), (.04, "r1d_dr1", X(0) - .548 * TREAD, YY, -166, .221), (.18, "r1d_mid", X(-1), YY, -164, .193), (.58, "r1d_dr2", X(-1) - .222 * TREAD, YY, -164, .206), (.723, "b9_on", X(-2), YY, -162, .286), (1.08, "b9_watch", X(-2), YY, -160, .24)]),
       W([(0, sea(0)), (.18, sea(0)), (.44, sea(-1) - .02), (.60, sea(-1)), (.72, sea(-1)), (1.02, sea(-2) - .02), (1.2, sea(-2))], b9_drops(.16, (-.25, -.5, .12)), b9_drops(.18, (.45, -.6, .12))),
       wet=sea(3), lines=b9_LINES, face=dict(Bro=[(0, "scared"), (.60, "hopeful")], You="hopeful"), eyes=dict(You=[(1.02, "Bro")], Bro=[(.90, "You")]), focus="Bro", fstop=9),
]
