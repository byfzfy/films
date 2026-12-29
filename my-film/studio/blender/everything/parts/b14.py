"""Part b14: the scenes mfriends, msleep, mrun, oneday, walk, rail. Everything in ../shots.py can be used here as it is. New names begin with b14_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b14_busy = SMO.BUSY.add("b14_look")
# ---- the toast: both cups meet in the middle
b14_Y = (.45, -.1, 0); b14_F = (1.52, -.06, 180)
# ---- the number that comes along: one key for every picture, so its speed is even
b14_X, b14_V = -12.6, 2.9
def b14_float(dur, back, y, h):
    return [(round(i / 30, 4), up(b14_X + b14_V * i / 30 - back, y, h + .05 * math.sin(i / 30 * 2.1))) for i in range(int(dur * 30) + 2)]
b14_rail = dict(feet=two((.60, .10, .93), (-.14, -.10, 0)), toe=(-.5, 0))
b14_L = dict(hip=(-.03, 0, .87), lean=.12, curl=.3, nod=.08, hands=two((.05, .20, .80), (.36, -.06, .98)), feet=A.APART)
b14_H = dict(hip=(.03, 0, .90), lean=.04, curl=-.2, nod=-.16, hands=two((.02, .24, .84), (.47, .01, 1.46)), feet=A.APART, brow=.4, wide=1.1)
POSES = dict(
    b14_low=P_(**b14_L, yaw=-.45), b14_lowf=P_(**b14_L, yaw=.45), b14_high=P_(**b14_H, yaw=-.45), b14_highf=P_(**b14_H, yaw=.45),
    b14_seatlow=P_(**_SEAT, lean=.10, curl=.3, nod=.02, hands=two((.28, .14, .72), (.34, -.16, .84))),
    b14_seathigh=P_(**_SEAT, lean=-.04, nod=-.14, hands=two((.28, .14, .72), (.26, -.24, 1.42))),
    b14_sit=P_(**{**_LIE, "lean": -.30, "curl": .5, "wide": .6, "brow": 1.}, yaw=.25, nod=.10, hands=sym(-.28, .24, .10)),
    b14_look=P_(lean=.02, curl=-.2, nod=.06, yaw=-.55, hands=two((.06, .20, .80), (-.02, -.21, .81))),
    b14_tall=P_(**b14_rail, hip=(-.07, 0, .89), lean=-.02, curl=-.2, nod=-.04, yaw=-.30, hands=sym(.10, .17, 1.00)),
    b14_bow=P_(**b14_rail, hip=(-.09, 0, .875), lean=.42, curl=.5, nod=.02, yaw=-.35, hands=sym(.38, .11, 1.06)),
    b14_deep=P_(**b14_rail, hip=(-.12, 0, .86), lean=.72, curl=.7, nod=.06, yaw=-.35, hands=sym(.55, .08, 1.02), wide=.8),
    b14_deep2=P_(**b14_rail, hip=(-.12, 0, .855), lean=.80, curl=.8, nod=.10, yaw=-.35, hands=sym(.58, .08, 1.01), wide=.7))
SHOTS = [
    sh(word("s22", "Friends", -.05), "mfriends", "den", hold((.85, -3.3, 1.15), (.85, -.10, 1.18), 40, "the lift goes on, now it is a cup"), dict(Y=[(-1, "b14_low", *b14_Y), (-.10, "b14_high", *b14_Y, .42)], F3=[(-1, "b14_lowf", *b14_F), (-.10, "b14_highf", *b14_F, .42)], F1=[(-1, "b14_seatlow", -.95, 1.74, -90), (-.05, "b14_seathigh", -.95, 1.74, -90, .45)]), noant=1, size=dict(cup=1.7, cup2=1.7, cup3=1.7), smile=dict(Y=.8, F3=.8, F1=.8), hold=dict(cup=[(0, ("Y", "hangR", TR((.02, -.04, .03))))], cup2=[(0, ("F3", "hangR", TR((.02, .04, .03))))], cup3=[(0, ("F1", "hangR"))]), fx=[dict(k="sparks", t=.30, at=(.93, -.10, 1.52), n=12, size=.5, col="#ffe2a0")]),
    sh(word("s22", "Sleep", -.05), "msleep", "room", hold((.10, -1.75, 1.35), (2.30, 1.38, .76), 50, "the movement goes down and becomes sleep"), dict(Y=[(-1, "b14_sit", *LIE), (-.04, "sleeping", *LIE, .46)]), look="roomblue", soft=1.7, z=dict(Y=[(0, .64), (.24, .44)]), noant=1, noblob=1, num=dict(t="35", at=(1.40, 1.36, .505), size=.24, turn=-15), without=("alarm",), fx=[MOTES]),
    sh(word("s22", "Run", -.05), "mrun", "road", travel([(0, (-3.35, -2.85, .24), (-3.80, -1.2, .52), 32), (.35, (-3.30, -3.0, .24), (-3.66, -1.2, .56), 32), (1., (-2.75, -3.7, .40), (-2.75, -1.2, .86), 32)], "the movement lands on the road and carries on", hand=.15), dict(Y=go(2., -4.6, 3.1, -1.2, "b8_proud")), look="roadwind", feet=USED, hit=[.23], hitk=.4, fx=[dict(k="spray", t=.22, at=(-3.86, -1.2, 0), size=.7, n=46, dur=.5, col="#ffd9a8", sheet="#b98a78"), dict(k="leaves", n=26)], blur=.3),
    sh(word("s22", "For", 0), "oneday", "hill", ride("Y", (.9, -3.9, .85), (-.15, 0, 1.15), 36, "for once everything goes at the same easy speed"), dict(Y=go(6., b14_X, b14_V, 0, "b8_proud")), look="hillclear", gait=dict(Y="run"), feet=USED, smile=dict(Y=[(0, .3), (1.4, .8)]), num=dict(t="44", at=b14_float(5.6, 1.75, .35, 1.15), size=.55, turn=0, lum=1.5, light=1.2), fx=[breath(every=.9), dict(k="motes", n=40)]),
    sh(word("s23", None, -.2), "walk", "canal", ride("Y", (1.0, -3.6, 2.55), (.45, .6, .52), 32, "a slow camera for a slow morning"), dict(Y=go(4., 10.75, 1.2, .1, "loose")), look="canalfog", feet=USED, size=dict(duck=1.9, duck2=1.7), eyes=dict(Y=[(.5, (16.0, 1.6, .3))]), hold=dict(duck=[(0, (11.75, 2.68, -.60, 0)), (0, (12.9, 2.68, -.60, 0), 4., 1e-6)], duck2=[(0, (10.95, 2.62, -.60, 0)), (0, (12.1, 2.62, -.60, 0), 4., 1e-6)]), fx=[breath(every=1.3)]),
    sh(word("s23", "That", -.1), "rail", "canal", push((11.0, .30, 2.40), (8.2, 1.40, .84), 34, "we stay with him because resting belongs to it", by=.10), dict(Y=[(-1, "b14_tall", 8.0, .70, 90), (.25, "b14_bow", 8.0, .70, 90, .9), (1.45, "b14_deep", 8.0, .70, 90, .9), (2.65, "b14_deep2", 8.0, .70, 90, .7), (3.35, "b14_deep", 8.0, .70, 90, .6)]), look="canalfog", feet=USED, smile=dict(Y=[(0, .1), (2.2, .6)]), size=dict(duck=1.5), eyes=dict(Y=[(.5, (9.6, 2.3, .2))]), hold=dict(duck=[(0, (6.9, 2.72, -.66, 0)), (0, (8.7, 2.72, -.66, 0), 4.2, 1e-6)]), fx=[breath(every=1.5)]),
]
