"""Part r2c: the scenes out. Everything in ../shots.py can be used here as it is. New names begin with r2c_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
r2c_poses = PO.update(
    # his hand stops where it touches yours: the front of one block hand against the front of the other, not one inside the other
    r2c_lift=P(hip=(.0, 0, .92), lean=.02, nod=-.18, hands=[(.16, .32, 1.10), (.05, -.36, .84)]),
    r2c_hold=P(hip=(.0, 0, .94), lean=.02, nod=-.22, hands=[(.18, .29, 1.20), (.05, -.36, .84)]),
    r2c_offer=P(hip=(.0, 0, .92), lean=.02, nod=.24, hands=[(.04, .36, .82), (.07, -.24, .84)]))
SHOTS = [
    sh(("s13", "He", -.05), "out", push(frm((.02, -.2, 1.06), 4, 3.9, .16), (.02, -.2, 1.06), 46, "near him: we go along with his steps until his hand lies in yours", to=(frm((.0, -.8, 1.16), 14, 3.3, .20), (.0, -.8, 1.16)), t=(.05, .60), _n="travel"),
       dict(You=[(0, "r1e_wait", .58, YY, -164), (.30, "r1e_watch", .58, YY, -166, .34), (.98, "r2c_offer", .58, YY, -168, .30)],
            # he walks straight, sets both feet, and turns to you in two small steps: no foot has to swing far while it is low
            Bro=[(0, "b9_free", -.28, -.16, -62), (.10, "b9_free", -.46, YY, -100, .82), (.92, "b9_free", -.46, YY, -62, .30), (1.26, "r2c_lift", -.46, YY, -24, .20), (1.46, "r2c_hold", -.46, YY, -24, .24)]),
       W(sea(-3)), wet=sea(3), lines=b9_LINES, parts=G_(1),
       face=dict(You=[(0, "hopeful"), (1.36, "relieved")], Bro=[(0, "happy"), (1.42, "grin")]), eyes=dict(You=[(0, "Bro")], Bro=[(0, "You")]), gest=dict(You=[(1.50, "nod")]), focus="You", fstop=9),
]
