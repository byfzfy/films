"""Part b9: the scenes drain, open, out. Everything in ../shots.py can be used here as it is. New names begin with b9_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # ---- You go down: one foot feels for the next step, the other arm comes forward
    b9_dnR=P(hip=(.14, 0, .86), lean=.10, nod=.30, hands=[(.24, .38, .96), (-.10, -.40, .90)], feet=[(-.04, .15, 0), (.48, -.15, 0)]),
    b9_dnL=P(hip=(.14, 0, .86), lean=.10, nod=.26, hands=[(-.10, .40, .90), (.24, -.38, .96)], feet=[(.48, .15, 0), (-.04, -.15, 0)]),
    b9_on=P(hip=(.02, 0, .90), lean=.08, nod=.28, hands=[(.10, .38, .88), (.06, -.38, .88)]),
    b9_onA=P(hip=(.02, 0, .90), lean=.08, nod=.28, hands=[(-.10, .38, .86), (.18, -.38, .92)]),
    b9_watch=P(hip=(.03, 0, .91), lean=.07, nod=.12, hands=[(.16, .38, .94), (.08, -.38, .86)]),
    b9_awe=P(hip=(-.04, 0, .91), lean=-.05, nod=.08, hands=[(.20, .42, 1.04), (.16, -.42, 1.0)]),
    b9_wait=P(hip=(.02, 0, .90), lean=.08, nod=.20, hands=[(.14, .36, .86), (.22, -.36, .94)]),
    b9_arm=P(hip=(.0, 0, .90), lean=.04, nod=.26, hands=[(.04, .34, .80), (.38, -.34, 1.04)]),
    # ---- the brother, now in the middle of the gap: a hand on each bar
    b9_down=P(hip=(0, 0, .92), lean=.10, hands=[(.36, .28, 1.18), (.36, -.28, 1.18)], nod=.36),
    b9_light=P(hip=(-.02, 0, 1.0), lean=.0, side=.07, hands=[(.36, .28, 1.22), (.36, -.28, 1.22)], nod=.30),
    b9_other=P(hip=(-.02, 0, .95), lean=.08, side=-.08, hands=[(.36, .28, 1.18), (.36, -.28, 1.18)], nod=.34),
    b9_up=P(hip=(-.02, 0, .97), lean=-.02, hands=[(.34, .28, 1.18), (.30, -.29, 1.08)], nod=-.14),
    b9_back=P(hip=(-.05, 0, .92), lean=-.06, hands=[(.22, .36, 1.08), (.20, -.36, 1.04)], nod=.02),
    b9_start=P(hip=(-.12, 0, .90), lean=-.16, hands=[(.28, .42, 1.18), (.26, -.42, 1.16)], nod=.0),
    b9_free=P(hip=(.02, 0, .94), lean=.02, hands=[(.08, .36, .84), (.08, -.36, .84)], nod=-.10),
    b9_lift=P(hip=(.0, 0, .92), lean=.02, hands=[(.34, .32, 1.16), (.05, -.36, .86)], nod=-.18),
    b9_touch=P(hip=(.05, 0, .94), lean=.04, hands=[(.62, .30, 1.34), (.04, -.36, .84)], nod=-.24))
def b9_drops(t, at): """a few drops where the foot lands and the water gives way"""; return dict(k="debris", t=t, at=at, n=14, power=.42, size=.04, dur=.6, cols=["#ffffff", "#bfeef6", "#7fd3e4"])
b9_LINES = [sea(2), sea(1), sea(0)]
SHOTS = [
    # every landing foot takes one step of water away
    sh(("s12", ">", .02), "drain", look((.45, -.1, 1.10), 8, 5.9, 48, "on him: knees, feet, stone, he comes free", by=.06),
       dict(Bro=[(0, "b9_down", 0, BY, -84), (.24, "b9_light", 0, BY, -84, .24), (.56, "b9_other", 0, BY, -84, .24), (.92, "b9_up", 0, BY, -72, .28)],
            You=[(0, "b9_on", X(0), YY, -166), (.04, "b9_dnR", X(0), YY, -166, .16), (.20, "b9_onA", X(-1), YY, -164, .30), (.56, "b9_dnL", X(-1), YY, -164, .18), (.78, "b9_on", X(-2), YY, -162, .28), (1.08, "b9_watch", X(-2), YY, -160, .24)]),
       W([(0, sea(0)), (.18, sea(0)), (.44, sea(-1) - .02), (.60, sea(-1)), (.72, sea(-1)), (1.02, sea(-2) - .02), (1.2, sea(-2))], b9_drops(.16, (-.25, -.5, .12)), b9_drops(.18, (.45, -.6, .12))),
       wet=sea(3), lines=b9_LINES, face=dict(Bro=[(0, "scared"), (.60, "hopeful")], You="hopeful"), eyes=dict(You=[(1.02, "Bro")], Bro=[(.90, "You")]), focus="Bro", fstop=9),
    # a click, then it swings. Only when it is out of the way your last step comes
    sh(("s12", ">", 1.42), "open", still_((.10, -.45, 1.12), 2, 6.1, 46, "nothing moves but the gate: it opens by itself", up=.45),
       dict(You=[(0, "b9_watch", X(-2), YY, -160), (.30, "b9_awe", X(-2), YY, -150, .24), (.78, "b9_dnR", X(-2), YY, -164, .18), (.98, "b9_wait", .58, YY, -164, .28)],
            Bro=[(0, "b9_back", 0, BY + .06, -80), (.26, "b9_start", 0, BY + .06, -84, .20), (.90, "b9_free", -.24, .06, -62, .34)]),
       W(DOWN(-3, .94)), wet=sea(3), lines=b9_LINES, parts=G_((0, 0), (.18, 0), (.26, .025), (.34, .015), (.90, .97), (1.02, 1.03), (1.18, .99), (1.35, 1)),
       face=dict(You=[(0, "hopeful"), (.34, "shocked"), (.96, "hopeful")], Bro=[(0, "hopeful"), (.30, "shocked"), (1.06, "happy")]), eyes=dict(You=[(0, "Bro")], Bro=[(0, (.5, -.3, .9)), (.36, (-1.2, -1.2, .8)), (.92, "You")]), focus="Bro", fstop=9),
    # he comes over the ledge, the hand arrives on "help"
    sh(("s13", "He", -.05), "out", look((.02, -.70, 1.16), 4, 5.0, 46, "we stay with both while he comes to you", up=.30, by=.10),
       dict(You=[(0, "b9_wait", .58, YY, -164), (.30, "b9_watch", .50, YY, -162, .30), (1.02, "b9_arm", .50, YY, -164, .30)],
            Bro=[(0, "b9_free", -.24, .06, -62), (.10, "b9_free", -.50, YY, -28, .86), (1.02, "b9_lift", -.50, YY, -28, .16), (1.20, "b9_touch", -.50, YY, -28, .26)]),
       W(sea(-3)), wet=sea(3), lines=b9_LINES, parts=G_(1),
       face=dict(You=[(0, "hopeful"), (1.36, "relieved")], Bro=[(0, "happy")]), eyes=dict(You=[(0, "Bro")], Bro=[(0, "You")]), gest=dict(You=[(1.50, "nod")]), focus="You", fstop=9),
]
