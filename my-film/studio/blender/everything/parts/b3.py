"""Part b3: the scenes box, guitar, book, salad. Everything in ../shots.py can be used here as it is. New names begin with b3_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b3_SH = (1.74, .62, 215)                                     # the shadow on the edge of the bed, heels on the box
b3_GU = (-1.50, 1.42, 165)                                   # in front of the guitar
b3_TOP = (-2.094, 1.575, 1.31)                               # where the towel hangs: upper end of the neck
b3_heel = lambda a, b, **k: Q("sit", **{**dict(hip=(0, 0, .604), feet=two((.46, .12, .17), (.52, -.06, .19)), toe=(a, b), lean=-.10, hands=sym(-.12, .26, .66), nod=.05), **k})
# at the table a pose counts from the chair (-.42, .55): a point of the room (X, Y) is (X + .42, Y - .55) in it
POSES = dict(
    b3_rest=b3_heel(-.50, -.50),
    b3_tapa=b3_heel(-.85, -.20, lean=-.14, side=.04, tilt=.08, nod=.0),
    b3_tapb=b3_heel(-.20, -.85, lean=-.08, side=-.04, tilt=-.08, nod=.08),
    b3_stretch=b3_heel(-.70, -.70, lean=-.26, curl=-.4, nod=-.22, hands=two((-.20, .30, .64), (.10, -.52, 1.42))),
    # the towel
    b3_carry=P_(lean=.04, curl=.3, nod=.12, hands=two((.08, .20, .82), (.36, -.14, 1.16)), feet=A.APART),
    b3_swing=P_(hip=(-.04, 0, .89), lean=-.04, curl=.0, nod=.02, tw=-.16, hands=two((.10, .22, .86), (.24, -.24, 1.38)), feet=A.STEP),
    b3_hang=P_(hip=(.03, 0, .89), lean=.20, curl=.2, nod=.02, hands=two((.12, .20, .86), (.60, -.01, 1.34)), feet=A.STEP),
    b3_done=P_(hip=(-.02, 0, .905), lean=.0, curl=.2, nod=.10, tilt=.08, brow=-.1, hands=two((.10, .20, .84), (.28, -.18, 1.12)), feet=A.APART),
    b3_hips=P_(hip=(-.02, .02, .90), lean=-.06, curl=.0, nod=.06, tilt=-.10, side=-.04, brow=-.2, hands=sym(.02, .17, .98), el=[(-.35, 1., 0)] * 2, feet=A.APART),
    # the cup
    b3_cup0=Q("sit", lean=.20, curl=.4, nod=.22, hands=two((.40, .24, .80), (.42, -.34, 1.02))),
    b3_cup1=Q("sit", lean=.46, curl=.4, nod=.22, hands=two((.40, .24, .80), (.64, -.05, 1.02))),
    b3_cup2=Q("sit", lean=.50, curl=.5, nod=.24, hands=two((.40, .24, .80), (.645, -.05, .872))),
    b3_cup3=Q("sit", lean=.42, curl=.6, nod=.26, tilt=.06, hands=two((.40, .24, .80), (.645, -.05, .872))),
    # salad or pizza
    b3_glum=Q("sit", lean=.30, curl=.9, nod=.20, tilt=.16, brow=1.1, wide=.6, hands=two((.36, .13, 1.12), (.46, -.26, .80))),
    b3_poke=Q("sit", lean=.34, curl=.9, nod=.26, tilt=.16, brow=1.2, wide=.5, hands=two((.36, .13, 1.10), (.46, -.17, .90))),
    b3_spot=Q("sit", lean=.14, curl=.1, nod=-.02, tilt=-.06, brow=.6, wide=1.4, hands=two((.34, .22, .80), (.44, -.24, .80))),
    b3_push0=Q("sit", lean=.26, curl=.4, nod=.10, brow=.2, hands=two((.34, .24, .80), (.54, -.25, .84))),
    b3_push1=Q("sit", lean=.34, curl=.4, nod=.06, tw=.16, brow=-.1, hands=two((.24, .30, .80), (.49, .04, .84))),
    b3_grab=Q("sit", lean=.62, curl=.3, nod=.0, brow=.1, wide=1.2, hands=two((.30, .30, .80), (.86, -.03, .80))),
    b3_pull=Q("sit", lean=.16, curl=.4, nod=.18, brow=-.3, wide=1.2, hands=two((.30, .30, .80), (.50, -.10, .80))),
    b3_happy=Q("sit", lean=.26, curl=.6, nod=.20, tilt=-.10, brow=-.4, wide=1.1, hands=two((.36, .24, .82), (.50, -.10, .80))))
SHOTS = [
    sh(word("s4", "They", -.1), "box", "room", hold((.50, -1.50, .44), (1.42, .55, .74), 34, "nothing happens for seven months, so the camera does nothing either"), dict(S=[(-1, "b3_rest", *b3_SH), (.35, "b3_tapa", *b3_SH, .35), (.95, "b3_tapb", *b3_SH, .35), (1.55, "b3_stretch", *b3_SH, .60), (2.55, "b3_rest", *b3_SH, .50), (3.30, "b3_tapa", *b3_SH, .40)]), look=("roommorn", "roomrain", 2.0, 3.3), drain=[(0, .60), (1.1, 0), (2.2, 0), (3.3, .35)], hold=dict(shoebox=[(0, (1.32, .30, 0, 35))]), patch=[(0, 0), (1.25, 1), (1.26, 0), (2.5, 1), (2.51, 0), (3.8, 1)], smile=dict(S=[(0, .25), (1.6, .3), (2.8, .7)]), eyes=dict(S=[(0, None), (2.7, "camera")]), fx=[dict(k="motes", n=110), dict(k="goldfall", n=110, at=(.35, 3.3, .8), box=(1.1, .35, 2.2), t=0, dur=2.6), dict(k="storm", n=120, at=(.35, 3.5, 0), box=(1.2, .4, 4), t=2.4), dict(k="dust", t=.62, at=(1.36, .34, .17), size=.25), dict(k="dust", t=1.22, at=(1.36, .34, .17), size=.25)]),
    sh(word("s5", None, -.1), "guitar", "kitchen", push((-2.10, -.95, 1.10), (-1.80, 1.5, .92), 37, "we come closer and see what the guitar is good for now", by=.12), dict(Y=[(-1, "b3_carry", *b3_GU), (.12, "b3_swing", *b3_GU, .30), (.50, "b3_hang", *b3_GU, .38), (1.45, "b3_done", *b3_GU, .40), (2.10, "b3_hips", *b3_GU, .50)]), hold=dict(towel=[(0, ("Y", "hangR")), (.90, (*b3_TOP, -26), .14, 1e-6)]), cling=dict(Y=[(.95, 1.45, "R", (-2.07, 1.565, 1.335))]), eyes=dict(Y=[(0, b3_TOP), (1.7, (-2.05, 1.5, .55))])),
    sh(word("s5", "Nine", -.1), "book", "kitchen", push((.46, -.06, 1.62), (.36, .50, .77), 36, "from above page nine is only a coaster", by=.05), dict(Y=[(-1, "b3_cup0", *CHAIR), (.04, "b3_cup1", *CHAIR, .46), (.54, "b3_cup2", *CHAIR, .20), (.95, "b3_cup3", *CHAIR, .40)]), hold=dict(spanish=[(0, (.40, .50, .762, 10)), (.74, (.41, .51, .762, 5), .12, 1e-6)], cup=[(0, ("Y", "hangR", TR((.115, 0, -.02)))), (.74, (.34, .50, .852), .06, 1e-6)]), fx=[dict(k="splash", t=.76, at=(.34, .50, .88), size=.07, n=10, col="#7a4a28", crown="#7a4a28")], cling=dict(Y=[(.74, 9, "R", (.225, .50, .872))])),
    sh(word("s5", "diet", -.3), "salad", "kitchen", push((.95, -1.75, 1.28), (.14, .55, .98), 52, "his eyes decide before his hand does", by=.10), dict(Y=[(-1, "b3_glum", *CHAIR), (.25, "b3_poke", *CHAIR, .40), (.95, "b3_spot", *CHAIR, .45), (1.80, "b3_push0", *CHAIR, .28), (2.12, "b3_push1", *CHAIR, .42), (2.58, "b3_grab", *CHAIR, .36), (3.00, "b3_pull", *CHAIR, .50), (3.60, "b3_happy", *CHAIR, .40)]), hold=dict(salad=[(0, (.12, .50, .762)), (2.12, (.07, .79, .762), .42, 1e-6)], pizza=[(0, (.66, .60, .762, -90)), (3.0, (.30, .52, .762, -90), .50, 1e-6)]), eyes=dict(Y=[(0, (.12, .50, .85)), (.95, (.66, .60, .85)), (1.55, (.12, .50, .85)), (2.1, (.62, .58, .85)), (3.2, (.30, .52, .80))]), focus="Y"),
]
