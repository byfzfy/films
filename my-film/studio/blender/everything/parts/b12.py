"""Part b12: the scenes phonelit, sofa, padoffer, play. Everything in ../shots.py can be used here as it is. New names begin with b12_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b12_busy = SMO.BUSY.update({"b12_dark", "b12_read", "b12_s0", "b12_s1", "b12_s2", "b12_s3", "b12_take", "b12_almost", "b12_got"})      # these keep their hands
b12_PH = TR((.01, 0, .085)) @ RZ(-.60) @ RY(.35)      # the phone, held at its lower end and turned over his shoulder to us
b12_PADM = TR((.10, -.02, .07)) @ Matrix.Rotation(1.0, 4, "X") @ RZ(PI / 2)      # the controller at the end of the shadow's hand, its buttons to us
b12_PADY = TR((.09, .02, .05)) @ RZ(PI) @ Matrix.Rotation(1.0, 4, "X") @ RZ(PI / 2)      # the same controller in his hand: it does not turn when it changes hands
b12_TV = (-2.3, .30, 1.0); b12_SEAT = (0, 1.6, .65)
b12_AT = (.74, -.10, 180); b12_SH = (-.42, -.05, -8)
b12_F1, b12_F2, b12_F3 = (-.95, 1.74, -90), (-1.62, 1.72, -80), (.95, 1.74, -90)
POSES = dict(
    b12_dark=P_(**_SEAT, lean=.16, curl=.9, nod=.40, brow=.3, wide=.7, hands=sym(.44, .045, .90)),
    b12_read=P_(**_SEAT, lean=.06, curl=.4, nod=.16, brow=.9, wide=1.25, hands=sym(.50, .045, 1.00)),
    # friends
    b12_up=P_(**_SEAT, lean=.02, side=-.05, nod=-.08, hands=two((.28, .14, .74), (.18, -.44, 1.50))),
    b12_up2=P_(**_SEAT, lean=.05, side=.05, nod=-.04, hands=two((.28, .14, .74), (.14, -.28, 1.62))),
    b12_hey=P_(**_SEAT, lean=-.04, nod=-.12, hands=two((.14, .50, 1.44), (.32, -.10, .80))),
    b12_hey2=P_(**_SEAT, lean=.02, nod=-.06, hands=two((.14, .34, 1.58), (.32, -.10, .80))),
    b12_pat0=P_(**_SEAT, lean=.08, side=-.16, tilt=-.10, nod=.02, hands=two((.30, .14, .74), (.18, -.56, .92))),
    b12_pat1=P_(**_SEAT, lean=.10, side=-.20, tilt=-.10, nod=.06, hands=two((.30, .14, .74), (.18, -.58, .68))),
    # he in the door
    b12_shy=P_(lean=-.02, nod=.04, brow=.8, hands=two((.05, .20, .80), (.24, -.22, 1.28)), feet=A.APART),
    # the shadow: low, friendly, slow
    b12_s0=P_(hip=(.0, 0, .86), lean=.12, curl=.5, nod=.10, hands=two((.02, .22, .82), (.30, -.18, .84)), feet=A.STEP),
    b12_s1=P_(hip=(.04, 0, .84), lean=.26, curl=.6, nod=.02, hands=two((.02, .22, .82), (.50, -.12, .97)), feet=A.STEP),
    b12_s2=P_(hip=(.05, 0, .84), lean=.30, curl=.6, nod=-.04, tilt=.20, hands=two((.02, .22, .82), (.52, -.12, 1.03)), feet=A.STEP),
    b12_s3=P_(hip=(.0, 0, .86), lean=.10, curl=.4, nod=.06, tilt=.08, hands=two((.10, .16, .90), (.24, -.20, .88)), feet=A.STEP),
    # he takes it
    b12_almost=P_(lean=.05, curl=.3, nod=.22, brow=.9, hands=two((.05, .20, .80), (.26, -.16, .94)), feet=A.APART),
    b12_take=P_(lean=.10, curl=.3, nod=.24, brow=.5, hands=two((.05, .20, .80), (.44, -.08, 1.03)), feet=A.APART),
    b12_got=P_(lean=.02, curl=.3, nod=.26, brow=.3, hands=two((.08, .18, .84), (.34, -.08, 1.05)), feet=A.APART),
    # the game
    b12_l=P_(**_SEAT, lean=.20, curl=.6, side=.24, tilt=.20, nod=.04, hands=two((.36, .20, .90), (.36, .02, .78))),
    b12_r=P_(**_SEAT, lean=.16, curl=.5, side=-.24, tilt=-.20, nod=.02, hands=two((.36, -.02, .78), (.36, -.20, .90))))
def b12_lean(n, o): return [(-1, "b2_playr", *n), (-.10 + o, "b12_l", *n, .34), (.62 + o, "b12_r", *n, .36)]
SHOTS = [
    sh(word("s19", None, -.2), "phonelit", "room", push((2.55, -.42, 1.62), (1.42, .72, 1.12), 42, "we fall into the little light until it is a warm room", to=((1.285, .690, 1.158), (1.153, .780, 1.100), 110), t=(.36, .97), ease=(.6, .1)),
       dict(Y=[(-1, "b12_dark", *BESIDE), (.20, "b12_read", *BESIDE, .32)]), look=("roomblue", "roomgold", .8, 1.45), hold=dict(sphone=[(0, ("Y", "both", b12_PH))]), size=dict(sphone=1.35), phone=[(0, "dark"), (.18, "call")], num=dict(t="20", at=(1.40, 1.36, .505), size=.20, turn=-15), without=("alarm",)),
    sh(word("s19", "Three", -.2), "sofa", "den", push((.55, -3.9, 1.40), (.45, 1.6, 1.02), 60, "the warm room opens, and exactly one seat is free", by=.09),
       dict(F1=[(-1, "b12_up", *b12_F1), (.25, "b12_up2", *b12_F1, .28), (.65, "b12_up", *b12_F1, .28), (1.05, "b12_up2", *b12_F1, .28), (1.6, "sit", *b12_F1, .5), (4.6, "b12_up", *b12_F1, .4), (5.4, "sit", *b12_F1, .5)],
            F2=[(-1, "b2_playl", *b12_F2), (.95, "b12_hey", *b12_F2, .32), (1.35, "b12_hey2", *b12_F2, .24), (1.70, "b12_hey", *b12_F2, .24), (2.2, "b2_playr", *b12_F2, .45), (3.8, "b2_playl", *b12_F2, .5), (5.4, "b2_playr", *b12_F2, .5)],
            F3=[(-1, "sit", *b12_F3), (.55, "b12_up", *b12_F3, .36), (1.1, "b12_up2", *b12_F3, .3), (2.1, "b12_pat0", *b12_F3, .45), (2.6, "b12_pat1", *b12_F3, .14), (2.82, "b12_pat0", *b12_F3, .18), (3.08, "b12_pat1", *b12_F3, .14), (4.2, "sit", *b12_F3, .55)],
            Y=[(-1, "stand", 2.2, 2.50, -100), (.9, "b12_shy", 2.2, 2.50, -100, .45), (2.3, "stand", 2.2, 2.50, -100, .5), (3.1, "stand", 2.10, 1.15, -105, 1.25), (4.4, "stand", 1.42, -.05, 170, 1.45)]),
       z=FZ, hold=dict(pad2=[(0, ("F2", "both")), (.97, ("F2", "hangR"), .12), (2.45, ("F2", "both"), .15)]), eyes=dict(F1=[(0, "Y"), (1.9, b12_TV), (4.5, "Y")], F2=[(0, b12_TV), (.7, "Y"), (2.3, b12_TV)], F3=[(0, b12_TV), (.45, "Y"), (2.4, b12_SEAT), (2.9, "Y")], Y=[(0, "F1"), (1.1, "F3"), (2.7, b12_SEAT), (3.6, "F3"), (5.2, b12_SEAT)])),
    sh(word("s20", None, -.2), "padoffer", "den", push((-.02, -3.05, 1.30), (.16, 0, 1.24), 60, "it speaks quietly, so we have to come close", by=.12),
       dict(S=[(-1, "b12_s0", *b12_SH), (.15, "b12_s1", *b12_SH, .9), (1.7, "b12_s2", *b12_SH, .9), (4.55, "b12_s3", *b12_SH, .9)],
            Y=[(-1, "stand", *b12_AT), (2.3, "b12_almost", *b12_AT, .5), (3.75, "b12_take", *b12_AT, .5), (4.65, "b12_got", *b12_AT, .6)],
            F1=[(-1, "b2_playl", *b12_F1), (.6, "b2_playr", *b12_F1, .5), (2.1, "b2_playl", *b12_F1, .5), (3.9, "b2_playr", *b12_F1, .5)], F2=[(-1, "b2_playr", *b12_F2), (1.1, "b2_playl", *b12_F2, .5), (2.9, "b2_playr", *b12_F2, .5), (4.6, "b2_playl", *b12_F2, .5)], F3=[(-1, "b2_playl", *b12_F3), (.9, "b2_playr", *b12_F3, .5), (3.1, "b2_playl", *b12_F3, .5)]),      # few keys: every further key of a person doubles the work of the engine
       z=FZ, scale=dict(S=1.06), smile=dict(S=[(0, .3), (1.8, .8), (4.4, .8), (5., 1.)]), size=dict(pad=1.4), hold=dict(pad=[(0, ("S", "hangR", b12_PADM)), (4.35, ("Y", "hangR", b12_PADY), .25)], **PADS),
       eyes=dict(S=[(0, "Y")], Y=[(0, "S"), (.75, (.15, -.15, 1.0)), (2.9, "F3"), (3.6, (.15, -.15, 1.0))], F1=[(0, b12_TV)], F2=[(0, b12_TV)], F3=[(0, b12_TV)])),
    sh(word("s21", None, -.1), "play", "den", push((-1.05, -2.4, 1.42), (-.34, 1.7, .98), 55, "from the side of the television we see four friends and no clock", by=.08),
       dict(Y=b12_lean(SOFA, .06), F1=b12_lean(b12_F1, 0.), F2=b12_lean(b12_F2, .14), F3=b12_lean(b12_F3, .10)), z=FZ, size=dict(pad=1.2), hold=dict(pad=[(0, ("Y", "both"))], **PADS), eyes={n: [(0, b12_TV)] for n in ("Y", "F1", "F2", "F3")}),
]
