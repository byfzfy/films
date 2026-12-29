"""Part b13: the scenes laugh, leave, seat, mwork. Everything in ../shots.py can be used here as it is. New names begin with b13_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b13_F1, b13_F2, b13_F3 = (-.95, 1.74, -90), (-1.62, 1.72, -80), (.95, 1.74, -90)
b13_TV = (-2.3, .30, 1.0)
b13_PAD = (.30, 1.62, .53, -65)        # where the controller lands in "laugh"; it lies there until the end of "seat"
b13_low = A.LOW.update({"b13_slide", "b13_floor1", "b13_floor2", "b13_floor3", "b13_floor4"})
b13_busy = SMO.BUSY.update({"b13_bye", "b13_bye2", "b13_byewalk"})
def b13_loop(a, b, n, t0, t1, every): return [(round(t0 + every * i, 3), (a, b)[i % 2], *n, every * .92) for i in range(max(0, int((t1 - t0) / every + .01)))]
b13_belly = lambda x, z: two((x, .07, z), (x + .03, -.06, z - .07))
POSES = dict(
    b13_r=P_(**_SEAT, lean=.16, curl=.5, side=-.24, tilt=-.20, nod=.02, hands=two((.36, -.02, .78), (.36, -.20, .90))),      # the last moment of "play"
    # laughing friends, the controllers stay in their hands
    b13_ha1=P_(**_SEAT, lean=-.10, curl=-.2, nod=-.26, wide=.30, brow=.8,hands=two((.30, .07, .80), (.30, -.07, .80))),
    b13_ha2=P_(**_SEAT, lean=.16, curl=.5, nod=.02, wide=.30, brow=.8,hands=two((.36, .07, .76), (.36, -.07, .76))),
    # he: still leaning with the game, then it bursts out of him
    b13_burst=P_(**_SEAT, lean=.42, curl=.9, side=-.10, nod=.20, wide=.25, brow=.9,hands=two((.40, .06, .74), (.40, -.08, .78))),
    b13_back=P_(hip=(.14, 0, .60), feet=two((.62, .16, .30), (.58, -.14, .16)), lean=-.42, curl=-.4, nod=-.40, wide=.20, brow=1.,hands=two((.16, .42, 1.30), (.20, -.40, 1.36))),
    b13_slide=P_(hip=(.24, 0, .36), feet=two((.62, .20, .92), (.66, -.18, .74)), lean=-.50, curl=.1, nod=-.30, wide=.25, brow=.9,hands=two((.10, .50, .98), (.14, -.48, 1.06))),
    b13_floor1=P_(hip=(.15, 0, .17), feet=two((.44, .50, .74), (.42, -.48, .58)), lean=-.16, curl=.3, nod=-.30, wide=.18, brow=1.,hands=b13_belly(.37, .50)),
    b13_floor2=P_(hip=(.15, .02, .19), feet=two((.42, .48, .56), (.44, -.50, .76)), lean=.14, curl=.8, side=.12, tilt=.12, nod=.02, wide=.18, brow=1.,hands=b13_belly(.42, .47)),
    b13_floor3=P_(hip=(.15, 0, .17), feet=two((.44, .50, .72), (.42, -.48, .54)), lean=-.12, curl=.3, side=-.18, tilt=-.18, nod=-.28, wide=.18, brow=1.,hands=b13_belly(.37, .49)),
    b13_floor4=P_(hip=(.15, -.02, .19), feet=two((.42, .48, .54), (.44, -.50, .68)), lean=.12, curl=.7, side=-.08, nod=-.02, wide=.22, brow=1.,hands=b13_belly(.41, .47)),
    # ten o'clock: hands on the knees, over the feet, up
    b13_ready=Q("sit", brow=.5, hip=(.02, 0, .575), lean=.22, nod=.0, hands=sym(.34, .14, .62)),
    b13_lean=Q("sit", hip=(.12, 0, .575), lean=.74, curl=.3, nod=-.35, hands=sym(.44, .14, .60)),
    b13_push=P_(hip=(-.02, 0, .72), lean=.58, curl=.3, nod=-.30, hands=sym(.20, .15, .58), feet=sym(.08, .11, 0)),
    b13_up=P_(brow=.5, hip=(.04, 0, .925), lean=-.05, curl=-.3, nod=-.06, hands=sym(.06, .22, .81), feet=sym(.08, .11, 0)),
    b13_bye=P_(brow=.6, lean=.0, nod=-.04, side=.06, hands=two((.05, .20, .80), (.14, -.44, 1.66)), feet=A.APART),
    b13_bye2=P_(brow=.6, lean=.03, nod=-.02, side=-.04, hands=two((.05, .20, .80), (.20, -.16, 1.76)), feet=A.APART),
    b13_byewalk=P_(lean=.03, nod=.0, hands=two((.02, .21, .80), (.10, -.34, 1.80))),
    b13_w1=P_(**_SEAT, brow=.6, lean=.0, side=-.06, nod=-.10, hands=two((.28, .14, .74), (.18, -.46, 1.48))),
    b13_w2=P_(**_SEAT, brow=.6, lean=.03, side=.05, nod=-.06, hands=two((.28, .14, .74), (.26, -.16, 1.58))),
    b13_v1=P_(**_SEAT, brow=.6, lean=.0, side=.06, nod=-.10, hands=two((.18, .46, 1.48), (.28, -.14, .74))),
    b13_v2=P_(**_SEAT, brow=.6, lean=.03, side=-.05, nod=-.06, hands=two((.26, .16, 1.58), (.28, -.14, .74))),
    # the shadow
    b13_s0=P_(lean=.03, curl=.3, yaw=.5, hands=sym(.05, .21, .80), feet=sym(-.02, .11, 0)),
    b13_s1=P_(hip=(-.18, 0, .74), lean=.55, curl=.5, nod=.0, hands=sym(.26, .20, .66), feet=sym(-.02, .11, 0)),
    b13_s2=Q("sit", hip=(-.02, 0, .53), lean=.34, curl=1.1, nod=.30, hands=sym(.32, .12, .70)),
    b13_s3=Q("sit", hip=(0, 0, .56), lean=.14, curl=.6, nod=.10, hands=sym(.30, .13, .70)),
    b13_s4=Q("sit", hip=(0, 0, .55), lean=.16, curl=.9, side=.16, yaw=.12, nod=.10, hands=two((.24, .44, .56), (.30, -.13, .70))),
    b13_s5=Q("sit", hip=(0, 0, .54), lean=.22, curl=1.2, side=.20, yaw=.14, tilt=.14, nod=.16, hands=two((.24, .46, .555), (.30, -.13, .70))),
    # the depot: the legs give, then the back does the rest
    b13_grip=P_(hip=(-.14, 0, .74), lean=.72, curl=.3, nod=-.10, hands=sym(.68, .21, .91), feet=two((.10, .13, 0), (-.16, -.13, 0))),
    b13_lift=P_(hip=(.0, 0, .915), lean=-.12, curl=-.1, nod=-.04, hands=sym(.46, .21, 1.30), feet=two((.10, .13, 0), (-.16, -.13, 0))))
b13_S = (-.30, 1.74, -90)
b13_FL = (0, 1.30, -90)
SHOTS = [
    sh(word("s21", "laugh", -.3), "laugh", "den", hold((.34, -1.45, 2.42), (-.04, 1.40, .77), 47, "from above the table we see him land; the camera stays, he is the one who falls out of it"),
       dict(Y=[(-1, "b13_r", *SOFA), (-.10, "b13_burst", *SOFA, .22), (.14, "b13_back", *SOFA, .18), (.34, "b13_slide", *b13_FL, .16), (.51, "b13_floor1", *b13_FL, .15), (.74, "b13_floor2", *b13_FL, .17), (.93, "b13_floor3", *b13_FL, .17), (1.12, "b13_floor4", *b13_FL, .17), (1.31, "b13_floor1", *b13_FL, .18), (1.50, "b13_floor2", *b13_FL, .18)],
            F1=[(-1, "b13_r", *b13_F1), *b13_loop("b13_ha2", "b13_ha1", b13_F1, .30, 2., .24)], F2=[(-1, "b13_r", *b13_F2), *b13_loop("b13_ha1", "b13_ha2", b13_F2, .46, 2., .26)], F3=[(-1, "b13_r", *b13_F3), *b13_loop("b13_ha1", "b13_ha2", b13_F3, .36, 2., .25)]),
       z=FZ, eyes={n: [(0, b13_TV), (.22, "Y")] for n in ("F1", "F2", "F3")}, size=dict(pad=1.2), hold=dict(pad=[(0, ("Y", "both")), (.24, b13_PAD, .55, .75, 1)], **PADS), hit=[.62], hitk=.5,
       fx=[dict(k="shards", t=.38, at=(-.02, .72, .56), n=38, size=.80, v=(0, .1, 3.4), col="#fff0c0"), dict(k="shards", t=.42, at=(-.02, .72, .56), n=16, size=.5, v=(.2, -.2, 4.2), col="#ffd98a"), dict(k="dust", t=.64, at=(0, 1.12, .02), size=.6)]),
    sh(word("s21", "And", -.1), "leave", "den", hold((-.34, -3.05, 1.50), (.40, 1.6, .98), 51, "one quiet picture holds the friends and the door, he walks from the one to the other"),
       dict(Y=[(-1, "b13_ready", 0, 1.62, -90), (-.05, "b13_lean", 0, 1.62, -90, .30), (.25, "b13_push", 0, 1.30, -80, .22), (.47, "b13_up", 0, 1.30, -60, .30), (.80, "stand", 1.50, .72, -15, 1.10), (1.95, "b13_bye", 1.50, .72, 150, .30), (2.24, "b13_bye2", 1.50, .72, 150, .17), (2.42, "b13_byewalk", 2.20, 2.55, 80, 1.50)],
            F1=[(-1, "gamepad", *b13_F1), (.80, "b13_v1", *b13_F1, .35), *b13_loop("b13_v2", "b13_v1", b13_F1, 1.25, 3.9, .27)], F2=[(-1, "gamepad", *b13_F2), (1.55, "b13_w1", *b13_F2, .35), *b13_loop("b13_w2", "b13_w1", b13_F2, 1.95, 3.9, .30)], F3=[(-1, "gamepad", *b13_F3), (1.05, "b13_v1", *b13_F3, .35), *b13_loop("b13_v2", "b13_v1", b13_F3, 1.5, 3.9, .25)]),
       z=FZ, eyes=dict(F1=[(0, "Y")], F2=[(.2, "Y")], F3=[(.3, "Y")], Y=[(0, None), (.55, "F1"), (.85, None), (1.95, "F1"), (2.6, None)]), size=dict(pad=1.2), fstop=5.,
       hold=dict(pad=[(0, b13_PAD)], pad1=[(0, ("F1", "both")), (.80, ("F1", "hangR"), .2)], pad2=[(0, ("F2", "both")), (1.55, ("F2", "hangL"), .2)], pad3=[(0, ("F3", "both")), (1.05, ("F3", "hangR"), .2)])),
    sh(sec(202.5), "seat", "den", push((.42, -1.15, 1.42), (.02, 1.6, 1.00), 38, "the room is empty, we come down to the one thing it looks at", to=((.30, -.55, 1.16), (.0, 1.66, .80), 46), t=(.15, 1.)),
       dict(S=[(-1, "b13_s0", -.30, 1.30, -90), (.45, "b13_s1", -.30, 1.38, -90, .32), (.76, "b13_s2", *b13_S, .22), (1.0, "b13_s3", *b13_S, .35), (1.55, "b13_s4", *b13_S, .55), (2.3, "b13_s5", *b13_S, .7)]),
       size=dict(pad=1.2), hold=dict(pad=[(0, b13_PAD)]), eyes=dict(S=[(0, (2.2, 2.4, 1.4)), (.45, None), (1.5, (.42, 1.05, .5))]), smile=dict(S=[(0, .4), (1.2, .3), (2.2, 0)]), vio=dict(S=1.8), focus="S", fstop=6., fx=[dict(k="motes", n=40)]),
    sh(word("s22", None, -.1), "mwork", "depot", hold((.45, -3.2, 1.15), (.45, .2, 1.08), 40, "four days in four hands: the same movement goes on"),
       dict(Y=[(-1, "b13_grip", .05, .1, 0), (.14, "b13_lift", .05, .1, 0, 1.10)]), size=dict(parcel=1.36), hold=dict(parcel=[(0, ("Y", "both"))])),
]
