"""Part r3b: the scenes water, open, end. Everything in ../shots.py can be used here as it is. New names begin with r3b_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# A step down: first BOTH shoes come to the edge while the body is still tall, then the front one goes down, then the back one follows while the hips are already high again.
# (Before, the back shoe was lifted to the edge while the hips were at their lowest: there was no room for the shin, it became half as long.)
POSES = dict(
    r3b_wa=r2b_p(2.20, -168, 2.125, 2.145, top(0), 1.13, r2b_LB),
    r3b_wb=r2b_p(2.04, -168, 1.945, 2.145, top(0), .93, r2b_LF),
    r3b_wc=r2b_p(1.91, -168, 1.945, 1.865, top(0), .94, [(.12, .44, .94), (.17, -.31, .92)], lean=.05, nod=.30),
    r3b_oa=r2b_p(.96, -168, .865, .89, 0, 1.15, [(.02, .50, .94), (-.14, -.48, .92)], lean=.04, nod=.24),
    r3b_ob=r2b_p(.76, -166, .645, .89, 0, .94, [(.16, .46, .94), (-.14, -.46, .90)], lean=.04, nod=.24),
    # the brother: the weight goes on the gate, then his right arm sends it away to the side
    r3b_push=P(hip=(.05, 0, .90), lean=.26, hands=[(.52, .17, 1.20), (.54, -.20, 1.20)], nod=-.12),
    r3b_send=P(hip=(.02, -.02, .93), lean=.12, side=-.06, hands=[(.20, .34, .96), (.46, -.62, 1.26)], nod=-.06),
    # end: both let go and take half a step back. Every arm keeps to its own side
    r3b_yay=P(hip=(.0, 0, 1.0), lean=-.04, nod=-.24, hands=[(.02, .40, .84), (.10, -.72, 1.36)]),
    r3b_glad=P(hip=(.0, 0, .91), lean=.04, side=.03, nod=-.20, hands=[(.04, .38, .84), (.08, -.52, .98)]),
    r3b_laugh=P(hip=(-.02, 0, .94), lean=-.05, nod=.08, hands=[(.10, .50, .98), (-.08, -.40, .84)]),
    r3b_bow=P(hip=(.0, 0, .90), lean=.06, nod=.30, tilt=.08, hands=[(.05, .38, .84), (-.06, -.40, .84)]))
SHOTS = [
    sh(("s12", "straight", .20), "water", push(frm((1.98, -.7, 1.00), -16, 3.3, .16), (1.98, -.7, 1.00), 46, "low beside your shoes, nearly still: you go down through the picture and the water runs from you", to=(frm((1.94, -.7, .95), -16, 3.25, .17), (1.94, -.7, .95)), t=(.15, .95)), dict(You=[(0, "b8_wow", X(1), YY, -165), (.08, "r3b_wa", 2.20, YY, -168, .30), (.40, "r3b_wb", 2.04, YY, -168, .28), (.68, "r3b_wc", 1.91, YY, -168, .30)]), W(DOWN(0, .58)), wet=sea(3), lines=[sea(2), sea(1)], face=dict(You="hopeful"), focus=(1.8, -.9, .9), fstop=9),
    sh(("s12", ">", 1.42), "open", still_((.55, -.45, 1.50), -3, 7.8, 44, "a wide breath: he leans on the gate, it gives way, and the whole way out lies in the picture", up=.45),
       dict(You=[(0, "b9_watch", X(-2), YY, -160), (.14, "r1e_awe", 1.14, YY, -176, .28), (.54, "r3b_oa", .96, YY, -168, .30), (.84, "r3b_ob", .76, YY, -166, .28), (1.12, "r1e_wait", .58, YY, -164, .30)],
            Bro=[(0, "b9_back", 0, BY + .06, -80), (.08, "r3b_push", 0, BY + .06, -88, .27), (.36, "r3b_send", 0, BY + .06, -88, .27), (.80, "b9_free", -.28, -.16, -62, .34)]),   # one quick stride: two short ones slid, a slow one stretched the leg
       W(DOWN(-3, .94)), wet=sea(3), lines=b9_LINES, parts=G_((0, 0), (.22, 0), (.32, .03), (.40, .04), (.90, .97), (1.02, 1.03), (1.18, .99), (1.35, 1)),
       face=dict(You=[(0, "hopeful"), (.34, "shocked"), (.96, "hopeful")], Bro=[(0, "hopeful"), (.52, "happy")]), eyes=dict(You=[(0, "Bro")], Bro=[(0, (.5, -.3, .9)), (.42, (-1.2, -1.2, .8)), (.92, "You")]), focus="Bro", fstop=9),
    sh(("s13", "telling", -.35), "end", pull(frm((.32, -.7, 1.42), 6, 6.0, .25), (.32, -.7, 1.42), 44, "first the two of them, then the whole way: the water marks and the bell nobody rang", to=(frm((1.70, -.5, 2.45), 6, 9.1, .30), (1.70, -.5, 2.45), 32), t=(.24, 1.), ease=(.45, .5)),
       dict(You=[(0, "r2c_offer", .58, YY, -168), (.12, "r3b_laugh", .47, YY, -168, .32), (.86, "r3b_bow", .47, YY, -168, .32), (1.42, "r3b_laugh", .47, YY, -168, .34), (1.90, "r3b_bow", .47, YY, -168, .34)],
            Bro=[(0, "r2c_hold", -.46, YY, -24), (.10, "r3b_yay", -.56, YY, -28, .32), (.86, "r3b_glad", -.56, YY, -28, .32), (1.42, "r3b_yay", -.56, YY, -28, .34), (1.90, "r3b_glad", -.56, YY, -28, .34)]),
       W(sea(-3)), wet=sea(3), lines=[sea(2), sea(1), sea(0)], parts=G_(1), face=dict(You=[(0, "relieved"), (.40, "happy")], Bro=[(0, "grin"), (.44, "laugh"), (1.05, "happy")]), eyes=dict(You=[(0, "Bro")], Bro=[(0, "You")]), focus="You", fstop=11),
]
