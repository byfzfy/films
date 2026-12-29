"""Part b16: the scenes call, birch, far, looksup, crack. Everything in ../shots.py can be used here as it is. New names begin with b16_ . See studio/tools/parts.py."""
import motion
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    b16_wait=P(lean=.04, curl=.3, nod=.30, hands=two((.07, .19, .80), (.08, -.20, .80)), feet=A.APART),                                       # looks down at the phone
    b16_take=P(hip=(-.12, 0, .80), lean=.76, curl=.5, nod=.12, hands=two((.12, .24, .74), (.58, -.09, .69)), feet=A.APART),                   # bends to the low table
    b16_ear=P(lean=.02, curl=.2, nod=.10, tilt=.10, hands=two((.07, .19, .80), (.10, -.29, 1.41)), feet=A.APART, el=[(-.95, .25, -.3), (-.1, .7, -.8)]),
    b16_still=P(lean=.05, curl=.5, nod=.24, tilt=.12, hands=two((.06, .19, .80), (.11, -.29, 1.40)), feet=A.APART, el=[(-.95, .25, -.3), (-.1, .7, -.8)]),
    b16_see=P(lean=.13, curl=.2, nod=-.04, hands=two((.12, .19, .82), (.14, -.20, .84)), feet=A.APART),                                      # leans forward: is that her?
    b16_w0=Q("sitfloor", lean=.18, nod=.42, hands=two((.36, .12, .50), (.35, -.09, .53))),
    b16_w1=Q("sitfloor", lean=.19, nod=.45, hands=two((.36, .12, .50), (.32, -.14, .51))),
    b16_up=Q("sitfloor", lean=.03, nod=-.20, hands=two((.36, .12, .50), (.34, -.12, .52))),                                                  # the head comes up: it is him
    b16_rise=P(hip=(-.05, 0, .62), lean=.48, nod=-.30, hands=sym(.36, .14, .56), feet=A.APART),                                              # half standing, the notebook in both hands
    b16_hear=P(hip=(-.06, 0, .60), lean=.52, curl=.4, nod=.38, hands=sym(.36, .14, .55), feet=A.APART),                                      # something under her feet: she looks down and does not dare to move
    b16_drop=P(hip=(-.04, 0, .56), lean=.30, nod=-.15, hands=sym(.34, .42, 1.18), feet=A.APART),                                             # nothing under her any more, both arms fly out
    b16_hello=P(lean=.0, nod=-.02, hands=two((.06, .20, .80), (.30, -.50, 1.58))),
    b16_held=P(lean=.02, nod=-.02, hands=two((.06, .20, .80), (.52, -.20, 1.44))),                                                          # the same lifted hand, seen from the side
    b16_reach=P(hip=(.04, 0, .90), lean=.26, nod=-.05, hands=two((.14, .24, .92), (.60, -.22, 1.34)), feet=A.STEP))
BUSY = {"b16_ear", "b16_still", "b16_hello", "b16_held", "b16_reach"}
FAST = {"b16_drop"}
b16_ring = [(round(.045 * i, 3), (.46 + (.004 if i % 2 else -.004), .36, .605, 3. * (-1) ** i)) for i in range(14)] + [(.63, (.46, .36, .605))]   # it hums on the table
b16_atear = TR((.02, .03, .13)) @ RX(-PI / 2) @ RZ(-PI / 2)                                                                                   # upright above the fist, the screen to the head
SHOTS = [
    sh(word("s38", None, -.1), "call", "medals", push((1.45, -1.75, 1.22), (.16, .42, 1.08), 43, "the light of the phone is the only thing that wants something from him, and he takes his time", by=.12),
       dict(Y=[st("b16_wait", -.12, .45, 0), (.42, "b16_take", -.12, .45, 0, .52), (1.04, "b16_ear", -.12, .45, 0, .55), (1.68, "b16_still", -.12, .45, 0, .45)]),
       cling=dict(Y=[(.90, 1.02, "R", (.44, .36, .665))]), hold=dict(phone2=[*b16_ring, (.96, ("Y", "hangR", b16_atear), .24)]), size=dict(phone2=1.35), screen=[(0, 1), (1.25, 1), (1.45, 0)]),
    sh(word("s38", "There's", -.1), "birch", "birch", travel([(0, (4.7, -4.5, 1.25), (4.35, 0, 1.08), 36), (.5, (6.35, -4.4, 1.25), (6.9, .3, 1.08), 35), (1, (7.6, -4.3, 1.30), (9.7, .8, 1.05), 34)], "somebody is in danger and he walks as if he had time; the camera sees the lake before he does"),
       dict(Y=[st("stand", 3.2, 0, 0), (-.7, "stand", 9.4, 0, 0, 5.2)]), fx=[snow(70), breath("Y", 1.6)]),
    sh(word("s39", None, -.1), "far", "lake", push((-14.9, -3.3, 1.75), (-8.3, .1, .75), 36, "one red dot in all this white, and we go toward it with him", by=.10),
       dict(Y=[st("stand", -14.4, -.5, 0), (-.25, "stand", -11.4, -.2, 0, 2.25), (2.05, "b16_see", -11.4, -.2, 0, .60)],
            J=[st("b16_w0", -5.6, .2, 180)] + [(.35 * i, f"b16_w{(i + 1) % 2}", -5.6, .2, 180, .32) for i in range(9)]), ice="whole", noblob=0, hold=dict(nbblank=[(0, ("J", "both", NB))], pencil=[(0, ("J", "R", PENCIL))]), size=dict(nbblank=.8), fx=[snow(80), breath("Y", 1.6)]),
    sh(word("s39", "She", -.1), "looksup", "lake", push((-4.05, -2.15, .85), (-6.05, -.29, .74), 45, "for one second everything could still be good", by=.08),
       dict(Y=[st("b16_see", -11.4, -.2, 0), (.55, "b16_hello", -11.4, -.2, 0, .50)], J=[st("b16_w0", -5.6, .2, 180), (-.1, "b16_w1", -5.6, .2, 180, .28), (.24, "b16_up", -5.6, .2, 180, .34), (1.20, "b16_rise", -5.6, .2, 180, .72)]),
       ice="whole", noblob=0, hold=dict(nbblank=[(0, ("J", "both", NB))], pencil=[(0, ("J", "R", PENCIL))]), size=dict(nbblank=.8), fx=[snow(70), breath("J")], focus="J", fstop=3.2),
    sh(word("s40", None, -.4), "crack", "lake", hold((-8.45, -5.7, 1.55), (-8.45, .1, .62), 43, "the line on the ice is faster than he is"),
       dict(Y=[st("b16_held", -11.4, -.2, 0), (.62, "b16_reach", -11.4, -.2, 0, .40), (1.55, "i_handhalf", -11.4, -.2, 0, .45)], J=[st("b16_rise", -5.6, .2, 180), (.22, "b16_hear", -5.6, .2, 180, .22), (1.14, "b16_drop", -5.6, .2, 180, .16)]),
       ice=[(0, "whole"), (1.18, "O")], crack=[(0, 0), (.20, 0), (.95, 1), (2., 1)], fall=dict(J=[(1.18, -2.8)]), noblob=0,
       hold=dict(nbblank=[(0, ("J", "both", NB)), (1.18, (-6.65, .75, .02, 150), .42, .40, 1)]), size=dict(nbblank=.8), hit=[1.18],
       fx=[snow(48), dict(k="shards", t=1.18, at=(-5.6, .2, .05), n=16, size=1.3, col="#d4ecf8", v=(0, 0, 2.6)), dict(k="splash", t=1.36, at=(-5.6, .2, -.1), size=1.1)]),
]
