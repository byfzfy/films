"""Part b12: the scenes cry, beg, eggs. Everything in ../shots.py can be used here as it is. New names begin with b12_ . See studio/tools/parts.py."""
import math
from storykit import P, PO, sym
from cinema import *
b12_FL = dict(hip=(-.05, 0, .15), feet=two((.40, .14, 0), (.34, -.14, 0))); b12_EL = [(.6, .7, .1)] * 2      # on the floor; the elbows stand beside the ears
b12_beg0 = P(**b12_FL, lean=.60, curl=1.3, nod=.55, hands=sym(.40, .12, .89), el=b12_EL)                   # head on the knees, both hands on the back of the head
b12_beg1 = P(**b12_FL, lean=.70, curl=1.5, nod=.62, hands=sym(.455, .12, .83), el=b12_EL)
b12_SIT = dict(hip=(0, 0, .56), feet=A.SEAT)
b12_L = (.40, .20, .86)                                                                                       # the left hand with the bread waits on the table
b12_POSES = dict(b12_beg0=b12_beg0, b12_beg1=b12_beg1,
    b12_stop=P(**b12_FL, lean=.62, curl=1.3, nod=.54, hands=sym(.41, .12, .88), el=b12_EL),                 # it stops: the body only sinks a finger's width
    b12_lift=P(**b12_FL, lean=.36, curl=.8, nod=.16, hands=sym(.33, .19, .80), el=[(.3, .8, -.2)] * 2),      # the head comes up out of the hands
    b12_calm=P(**b12_FL, lean=.16, curl=.3, nod=-.04, hands=sym(.34, .16, .52)),
    b12_calm1=P(**b12_FL, lean=.13, curl=.2, nod=-.08, tilt=.14, hands=sym(.34, .16, .51)),
    b12_fork=P(**b12_SIT, lean=.20, curl=.3, nod=.32, hands=[b12_L, (.35, -.10, 1.01)]),                      # looks at the plate, the fork goes in
    b12_dig=P(**b12_SIT, lean=.24, curl=.3, nod=.36, hands=[b12_L, (.38, -.09, .985)]),
    b12_bite=P(**b12_SIT, lean=.24, curl=.2, nod=.10, hands=[b12_L, (.54, -.08, 1.06)]),                      # the head comes to meet the fork
    b12_chew=P(**b12_SIT, lean=.12, curl=.2, nod=.20, hands=[b12_L, (.50, -.14, 1.00)]),
    b12_wipe0=P(**b12_SIT, lean=.24, curl=.3, nod=.34, hands=[(.46, .07, .925), (.36, -.30, .90)]),
    b12_wipe1=P(**b12_SIT, lean=.27, curl=.3, nod=.36, hands=[(.54, -.01, .925), (.36, -.30, .90)]),
    b12_wipe2=P(**b12_SIT, lean=.22, curl=.3, nod=.42, hands=[(.46, -.02, .925), (.36, -.30, .90)]))
b12_CLIPS = dict(b12_shk=_shk(b12_beg0, b12_beg1, .42))
b12_reg = [A.POSES.update(b12_POSES), A.POSES.update({k: dict(A.BASE, sig=str(v)) for k, v in b12_CLIPS.items()}), A.CLIPS.update(b12_CLIPS), SMO.BUSY.update({*b12_POSES, *b12_CLIPS})]
# the fork sticks out of the glove in the direction a (0 = up, pi/2 = forward); an egg piece of white sits on its end
def b12_tool(a, far=.06): return ("Y", "hangR", TR((math.sin(a) * far, 0, math.cos(a) * far)) @ RY(a))
def b12_piece(t0, t1, d, t2): return [(0, AWAY), (t0, b12_tool(2.28, .235)), (t1, b12_tool(-.80, .235), d), (t2, AWAY)]
SHOTS = [
    # one short scene for the whole night (the curtain covers half of the clock, so only the words say that it is four)
    sh(word("s28", None, -.1), "cry", "kitchen", hold((.90, -3.30, .95), (.48, -.45, .74), 60, "the hours run over him and he does not move from the spot, nobody can help"),
       dict(Y=[st("w_sob", *FLOOR), (1.12, "b12_shk", *FLOOR, .45)]), look="kitnight", show=("caphook",), clock=[(0, 1.4), (1.05, 4.0)]),
    sh(word("s28", "You", -.1, 1), "beg", "kitchen", push((-1.30, -1.80, .92), (.12, -.45, .60), 48, "near on his back: in one moment it stops, and that is worse", by=.16, t=(0., .62)),
       dict(Y=[st("b12_shk", *FLOOR), (2.02, "b12_stop", *FLOOR, .14), (2.75, "b12_lift", *FLOOR, .70), (3.40, "b12_calm", *FLOOR, .65), (4.12, "b12_calm1", *FLOOR, .55)]), look="kitnight", show=("caphook",), clock=4),
    sh(word("s29", None, -.1), "eggs", "kitchen", hold((-1.55, -1.60, 1.62), (-2.20, .50, 1.11), 60, "good appetite is the most frightening thing in this kitchen"),
       dict(Y=[st("b12_fork", *SEATL), (.10, "b12_dig", *SEATL, .28), (.45, "b12_bite", *SEATL, .40), (.88, "b12_chew", *SEATL, .24), (1.15, "b12_dig", *SEATL, .36), (1.55, "b12_bite", *SEATL, .36), (1.94, "b12_chew", *SEATL, .22), (2.18, "b12_wipe0", *SEATL, .34), (2.54, "b12_wipe1", *SEATL, .22), (2.78, "b12_wipe2", *SEATL, .24), (3.04, "b12_wipe0", *SEATL, .2)]),
       look="kitmorn", fire=0, pane="day", show=("caphook", "plate2"), swap=[(1.48, "plate2", "plate0")], clock=7, z=dict(Y=-.03),
       hold=dict(fork=[(0, b12_tool(2.28)), (.45, b12_tool(-.80), .40), (1.15, b12_tool(2.28), .36), (1.55, b12_tool(-.80), .36), (2.18, b12_tool(1.75), .34)], bread=[(0, ("Y", "hangL", TR((.045, -.01, -.04)) @ RY(2.3)))],
                 snowball1=b12_piece(.38, .45, .40, .88), snowball2=b12_piece(1.48, 1.55, .36, 1.93)), size=dict(fork=1.5, snowball1=.45, snowball2=.62), fx=[dict(k="motes", n=24)]),
]
