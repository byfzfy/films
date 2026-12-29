"""Part r1e: the scenes open, out, end. Everything in ../shots.py can be used here as it is. New names begin with r1e_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
r1e_poses = PO.update(
    # open: You lean away from the gate, both arms behind the front of the body, so that the bars swing past
    r1e_awe=P(hip=(-.03, 0, .86), lean=-.14, nod=.08, hands=[(-.12, .52, .96), (-.12, -.52, .96)]),
    # You wait with the far arm behind the body, so that his arm has free room when he walks past it
    r1e_wait=P(hip=(.02, 0, .90), lean=.06, nod=.20, hands=[(.14, .36, .86), (-.14, -.42, .84)]),
    r1e_watch=P(hip=(-.02, 0, .92), lean=.01, nod=.16, hands=[(.08, .38, .84), (-.16, -.42, .85)]),
    # out and end: the two hands meet in the gap between the bodies. You: right hand open and low. He: left hand on top of it
    r1e_offer=P(hip=(.0, 0, .92), lean=.02, nod=.24, hands=[(.04, .36, .82), (.14, -.23, .83)]),
    r1e_lift=P(hip=(.0, 0, .92), lean=.02, nod=-.18, hands=[(.26, .32, 1.24), (.05, -.36, .84)]),
    r1e_hold=P(hip=(.02, 0, .94), lean=.04, nod=-.22, hands=[(.40, .27, 1.30), (.05, -.36, .84)]),
    r1e_laugh=P(hip=(-.02, 0, .94), lean=-.05, nod=.06, hands=[(.06, .46, .90), (.19, -.23, .90)]),
    r1e_bow=P(hip=(.0, 0, .90), lean=.06, nod=.30, tilt=.08, hands=[(.04, .36, .82), (.14, -.23, .83)]),
    r1e_cheer=P(hip=(.0, 0, 1.0), lean=-.02, nod=-.28, hands=[(.40, .27, 1.39), (.10, -.72, 1.34)], toe=(.40, .40)),
    r1e_down=P(hip=(.02, 0, .90), lean=.07, side=.04, nod=-.24, hands=[(.40, .27, 1.30), (.06, -.50, .96)]))
SHOTS = [
    sh(("s12", ">", 1.42), "open", still_((.55, -.45, 1.50), -3, 7.8, 44, "a wide breath, nothing moves but the gate: it opens by itself", up=.45),
       dict(You=[(0, "b9_watch", X(-2), YY, -160), (.14, "r1e_awe", 1.14, YY, -176, .24), (.80, "b8_down", X(-2) - b8_H, YY, -168, .24), (1.08, "r1e_wait", .58, YY, -164, .28)],
            Bro=[(0, "b9_back", 0, BY + .06, -80), (.26, "b9_start", 0, BY + .06, -84, .20), (.84, "b9_free", -.28, -.16, -62, .48)]),
       W(DOWN(-3, .94)), wet=sea(3), lines=b9_LINES, parts=G_((0, 0), (.18, 0), (.26, .025), (.34, .015), (.90, .97), (1.02, 1.03), (1.18, .99), (1.35, 1)),
       face=dict(You=[(0, "hopeful"), (.34, "shocked"), (.96, "hopeful")], Bro=[(0, "hopeful"), (.30, "shocked"), (1.06, "happy")]), eyes=dict(You=[(0, "Bro")], Bro=[(0, (.5, -.3, .9)), (.36, (-1.2, -1.2, .8)), (.92, "You")]), focus="Bro", fstop=9),
    sh(("s13", "He", -.05), "out", push(frm((.02, -.2, 1.06), 4, 3.9, .16), (.02, -.2, 1.06), 46, "near him: we go along with his steps until his hand lies in yours", to=(frm((.0, -.8, 1.16), 14, 3.3, .20), (.0, -.8, 1.16)), t=(.05, .60), _n="travel"),
       dict(You=[(0, "r1e_wait", .58, YY, -164), (.30, "r1e_watch", .58, YY, -166, .34), (.98, "r1e_offer", .58, YY, -168, .30)],
            Bro=[(0, "b9_free", -.28, -.16, -62), (.10, "b9_free", -.46, YY, -24, .94), (1.08, "r1e_lift", -.46, YY, -24, .16), (1.26, "r1e_hold", -.46, YY, -24, .26)]),
       W(sea(-3)), wet=sea(3), lines=b9_LINES, parts=G_(1),
       face=dict(You=[(0, "hopeful"), (1.36, "relieved")], Bro=[(0, "happy"), (1.42, "grin")]), eyes=dict(You=[(0, "Bro")], Bro=[(0, "You")]), gest=dict(You=[(1.50, "nod")]), focus="You", fstop=9),
    sh(("s13", "telling", -.35), "end", pull(frm((.32, -.7, 1.42), 6, 6.0, .25), (.32, -.7, 1.42), 44, "first the two of them, then the whole way: the water marks and the bell nobody rang", to=(frm((1.70, -.5, 2.45), 6, 9.1, .30), (1.70, -.5, 2.45), 32), t=(.24, 1.), ease=(.45, .5)),
       dict(You=[(0, "r1e_offer", .58, YY, -168), (.34, "r1e_laugh", .58, YY, -168, .30), (.86, "r1e_bow", .58, YY, -168, .32), (1.42, "r1e_laugh", .58, YY, -168, .34), (1.90, "r1e_offer", .58, YY, -168, .34)],
            Bro=[(0, "r1e_hold", -.46, YY, -24), (.34, "r1e_cheer", -.46, YY, -24, .30), (.86, "r1e_down", -.46, YY, -24, .32), (1.42, "r1e_cheer", -.46, YY, -24, .34), (1.90, "r1e_hold", -.46, YY, -24, .34)]),
       W(sea(-3)), wet=sea(3), lines=[sea(2), sea(1), sea(0)], parts=G_(1), face=dict(You=[(0, "relieved"), (.40, "happy")], Bro=[(0, "grin"), (.44, "laugh"), (1.05, "happy")]), eyes=dict(You=[(0, "Bro")], Bro=[(0, "You")]), focus="You", fstop=11),
]
