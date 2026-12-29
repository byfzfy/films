"""Part b2: the scenes d20bed, d20foot, d50offer, d50out. Everything in ../shots.py can be used here as it is. New names begin with b2_ . See studio/tools/parts.py."""
import motion
from storykit import P, PO, sym
from cinema import *
b2_BED = dict(hip=(0, 0, .604), feet=sym(.28, .11, 0))      # on the edge of the bed, feet a little back so that the shoes have room
b2_SOFA = dict(hip=(0, 0, .604), feet=A.SEAT)
b2_NO = dict(hip=(-.02, 0, .885), feet=A.APART)
b2_AT = (1.80, .72, 180)
b2_SIDE = TR((.0, -.035, -.225)) @ RZ(-PI / 2)              # shoes hang outside of the leg while he walks
b2_PH = RZ(-2.36)                                           # the phone shows its screen to us
POSES = dict(
    # d20bed
    b2_hover=P_(**b2_BED, lean=.22, curl=.5, tw=-.35, yaw=-.10, nod=.16, brow=.5, wide=.7, hands=two((.24, .15, .72), (.42, -.52, .99))),
    b2_hover2=P_(**b2_BED, lean=.17, curl=.6, tw=-.30, yaw=.05, nod=.20, brow=.7, wide=.7, hands=two((.24, .15, .72), (.38, -.48, 1.04))),
    b2_press=P_(**b2_BED, lean=.30, curl=.5, tw=-.38, yaw=-.12, nod=.22, brow=.2, wide=.8, hands=two((.24, .15, .72), (.47, -.58, .87))),
    b2_bedlook=P_(**b2_BED, lean=.12, curl=.6, tw=-.35, yaw=-1.15, nod=.10, brow=.9, hands=two((.24, .15, .72), (.38, -.50, .94))),
    b2_take=P_(**b2_BED, lean=1.0, curl=.6, nod=.05, yaw=-.10, hands=two((.32, .17, .62), (.53, -.10, .26))),
    b2_lift=P_(**b2_BED, lean=.50, curl=.3, nod=.30, yaw=-.12, hands=two((.28, .16, .72), (.50, -.12, .74))),
    # d50offer
    b2_phoneup=P_(**b2_NO, lean=.04, curl=.5, yaw=.25, nod=.34, brow=.3, hands=two((.32, .14, 1.12), (.06, -.19, .79))),
    b2_friends=P_(**b2_NO, lean=.02, curl=.2, yaw=-1.15, nod=.02, brow=.8, hands=two((.30, .15, 1.08), (.06, -.19, .79))),
    b2_padlook=P_(**b2_NO, lean=.12, curl=.5, yaw=-.50, nod=.34, brow=.7, hands=two((.28, .16, 1.04), (.18, -.18, .86))),
    b2_noA=P_(**b2_NO, lean=-.07, curl=-.2, yaw=.12, nod=.02, tilt=.05, hands=two((.22, .18, .96), (.0, -.22, .79))),
    b2_noB=P_(**b2_NO, lean=-.09, curl=-.3, yaw=-.75, nod=.02, tilt=-.05, hands=two((.24, .17, 1.00), (-.02, -.22, .79))),
    b2_offer0=P_(lean=.14, curl=.5, nod=.10, hands=two((.06, .22, .82), (.30, -.14, .84)), feet=A.STEP),
    b2_offer1=P_(hip=(.05, 0, .84), lean=.34, curl=.6, nod=.02, hands=two((.02, .24, .84), (.52, -.10, .82)), feet=A.STEP),
    b2_offer2=P_(hip=(.02, 0, .86), lean=.24, curl=.5, nod=.14, hands=two((.02, .24, .84), (.44, -.10, .78)), feet=A.STEP),
    # the friends lean with their game
    b2_playl=P_(**b2_SOFA, lean=.18, curl=.6, side=.09, tilt=.10, nod=.06, hands=two((.36, .12, .86), (.34, -.02, .78))),
    b2_playr=P_(**b2_SOFA, lean=.10, curl=.4, side=-.09, tilt=-.10, nod=.0, hands=two((.34, .02, .78), (.36, -.12, .86))),
    # d50out
    b2_go=P_(lean=.05, curl=.0, nod=.02, hands=two((.05, .18, .80), (.06, -.22, .80))))
b2_play = lambda x, y, o=0, T=.5: [(-1 + o * T + T * i, ("b2_playl", "b2_playr")[(i + int(2 * o)) % 2], x, y, -90, .36) for i in range(6)]
b2_F = dict(F1=b2_play(-.95, 1.72), F2=b2_play(0, 1.76, .5), F3=b2_play(.95, 1.72, .25))
SHOTS = [
    sh(AT, "d20bed", "room", push((.38, -2.45, 1.12), (1.14, .95, .98), 31, "the bed is warm, and his hand has to choose", by=.12),
       Y((-1, "b2_hover2", *b2_AT), (-.10, "b2_hover", *b2_AT, .22), (.14, "b2_hover2", *b2_AT, .20), (round(B - .14, 3), "b2_press", *b2_AT, .15), (round(B + .07, 3), "b2_bedlook", *b2_AT, .20), (round(2 * B - .24, 3), "b2_take", *b2_AT, .28), (round(2 * B + .10, 3), "b2_lift", *b2_AT, .36)),
       look="roomrain", cal=19, ring=[(0, round(B, 3))], shine=dict(Y=.6), hold={"pair": [(0, (1.24, .82, 0, 180)), (round(2 * B + .05, 3), ("Y", "hangR", GRIP), .10)]}, day=dict(n=20, at=(1.30, 2.25, 2.42), size=.55, t=0., turn=-10),
       fx=[dict(k="storm", n=170, at=(.35, 4.6, 0), box=(2.2, 1.2, 5), slant=.12)]),
    sh(AT, "d20foot", "road", push((-7.45, -2.75, .26), (-8.15, -1.2, .30), 34, "the shoe from the bedroom lands in the rain, and we go after it", to=((-7.25, -3.15, .34), (-6.95, -1.2, .74), 30), t=(.54, 1.12), ease=(.25, .4)),
       Y(*run(round(B, 3), -8.1, gait="run", v=2.7)), gait=dict(Y="run"), wear=NEW, shine=dict(Y=.7), hit=[round(B, 3)], hitk=.5, blur=.6,
       fx=[rain(n=200), dict(k="splash", t=round(B, 3), at=(-8.0, -1.2, 0), size=.62, n=60, lean=(.15, -.7), col="#d6e8ff", crown="#8fb2dc"), dict(k="ring", t=round(B, 3), at=(-8.0, -1.2, 0), size=.7, flat=1, dur=.5, col="#bcd8ff")]),
    sh(AT, "d50offer", "den", push((.35, -3.75, 1.35), (.01, .4, 1.22), 30, "the warm side of the room comes closer, that is the danger", by=.07),
       dict(Y=[(-1, "b2_phoneup", .70, -.10, 215), (.10, "b2_friends", .70, -.10, 215, .24), (round(B, 3), "b2_padlook", .70, -.10, 215, .22), (round(2 * B - .10, 3), "b2_noB", .70, -.10, 215, .14), (round(2 * B + .08, 3), "b2_noA", .70, -.10, 215, .16), (round(2 * B + .24, 3), "b2_noA", .70, -.10, 250, .24)],
            S=[(-1, "b2_offer0", -.86, .0, -14), (round(B - .22, 3), "b2_offer1", -.86, .0, -14, .24), (round(2 * B + .10, 3), "b2_offer2", -.86, .0, -14, .30)], **b2_F),
       smile=dict(S=[(0, .5), (.5, .9), (1.05, .9), (1.4, .25)]), phone=[(0, "call")], size={"pad": 1.7, "sphone": 1.35},
       hold={"pad": [(0, ("S", "hangR", TR((.10, -.02, .07)) @ Matrix.Rotation(1.0, 4, "X") @ RZ(PI / 2)))], "pad1": [(0, ("F1", "both"))], "pad2": [(0, ("F2", "both"))], "pad3": [(0, ("F3", "both"))], "sphone": [(0, ("Y", "hangL", b2_PH))]}, day=dict(n=50, at=(.35, 2.35, 3.10), size=.55, t=0.)),
    sh(AT, "d50out", "den", push((-.25, -2.7, 1.45), (1.52, 1.2, 1.12), 34, "we stay in the warm room and see him choose the cold", by=.10),
       dict(Y=[(-.40, "b2_go", 1.66, .10, 77), (-.30, "b2_go", 2.17, 2.35, 80, 1.50)], **b2_F),
       size={"pad": 1.2}, hold={"pad": [(0, (.54, .45, .505, -65))], "pad1": [(0, ("F1", "both"))], "pad2": [(0, ("F2", "both"))], "pad3": [(0, ("F3", "both"))], "pair": [(0, ("Y", "hangR", b2_SIDE))]},
       eyes=dict(Y=[(0, "F3"), (.32, (2.2, 7., 1.7))], F2=[(0, "Y")], F3=[(.35, "Y")]), fx=[dict(k="breath", who="Y", t=.60, dur=1.)]),
]
