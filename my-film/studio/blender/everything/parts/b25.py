"""Part b25: the scenes snow, flash, thumb. Everything in ../shots.py can be used here as it is. New names begin with b25_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# ---- the pair as two single shoes: the left one stays in the grip, the right one slips and is caught by its lace
b25_LEFT = GRIP @ TR((0, .115, .03)) @ RZ(.14)
b25_IN = GRIP @ TR((.05, -.105, 0)) @ RZ(-.10) @ (TR((0, 0, -.20)) @ RY(1.0) @ TR((-.05, 0, -.17))).inverted()
def b25_hang(a=0., z=0.): return ("Y", "hangR", TR((.05, -.06, -.05 + z)) @ RZ(1.1) @ RY(a))
b25_SLIP = 3.60
b25_TURN = lambda deg: (-1.85, .33, 1.10, deg)
# ---- the tape in front of his face: the end of the lace, the middle of the tape, the way it looks
b25_O = (-1.80, .45, 1.38); b25_T = Vector((-1.773, .481, 1.067)); b25_C = b25_T + Vector((-.656, -.755, 0)) * .31 + Vector((0, 0, -.02)); b25_D = Vector((-.656, -.755, 0))
def b25_print(*R):
    """the print of his thumb in the tape: thin dark rings, one in the other, each a little off the middle"""
    return [dict(k="ring", t=-1000., dur=1e4, at=tuple(b25_T + b25_D * .036 + Vector((.755 * o, -.656 * o, .013 - o))), size=r / .335, col="#120c0a") for r, o in R]
POSES = dict(
    b25_open=P_(hip=(-.02, 0, .875), lean=.12, curl=.9, nod=.44, hands=two((-.03, .20, .80), (.52, -.10, 1.07)), feet=_F, el=_EL),
    b25_catch=P_(hip=(-.06, 0, .82), lean=.30, curl=.8, nod=.40, brow=1.3, wide=1.4, hands=two((.16, .26, .92), (.53, -.10, 1.10)), feet=_F, el=_EL),
    b25_hold=P_(hip=(-.03, 0, .86), lean=.18, curl=.9, nod=.42, brow=1., wide=1.1, hands=two((.04, .22, .82), (.52, -.10, 1.12)), feet=_F, el=_EL),
    b25_look=P_(hip=(0, 0, .885), lean=.06, curl=.5, nod=.20, yaw=-.15, brow=.7, wide=1., hands=two((-.02, .20, .80), (.50, -.12, 1.30)), feet=_F),
    b25_look2=P_(hip=(.02, 0, .885), lean=.12, curl=.6, nod=.26, yaw=-.15, tilt=.10, brow=1.2, wide=1.25, hands=two((.02, .20, .82), (.50, -.12, 1.30)), feet=_F))
SHOTS = [
    sh(sec(385.2), "snow", "room", push((-2.65, -2.35, 1.22), (-1.56, .28, 1.08), 42, "gold falls like snow, and we wait for one hand", to=((-2.25, -1.25, 1.14), (-1.66, .30, 1.10), 42)), dict(Y=[(-1, "b5_loose", *BINAT), (1.9, "b25_open", *BINAT, 1.5), (b25_SLIP + .12, "b25_catch", *BINAT, .18), (4.35, "b25_hold", *BINAT, .9)]), look="roomcold", grey=dict(Y=.45), drain=.15, noant=1,
       fingers=dict(Y=("R", [(0, 1), (1.7, .95), (b25_SLIP, .25), (b25_SLIP + .15, .25), (b25_SLIP + .30, .75)])),
       hold=dict(wshoe=[(0, ("Y", "hangR", b25_LEFT))], dshoe=[(0, ("Y", "hangR", b25_IN)), (2.3, ("Y", "hangR", TR((.01, 0, -.03)) @ b25_IN), 1.2), (b25_SLIP, b25_hang(.20), .34), (b25_SLIP + .34, b25_hang(-.16, .02), .34), (b25_SLIP + .68, b25_hang(.09), .38), (b25_SLIP + 1.06, b25_hang(), .45)],
                 piece=[(0, (-2.36, -.05, 2.55, 20)), (0, (-2.30, -.05, .10, 200), 6.4, 1e-6)], piece2=[(0, (-.95, .95, 3.0, -30)), (0, (-.85, .95, 1.0, 120), 6.6, 1e-6)], piece3=[(0, (-2.55, .95, 1.9, 70)), (0, (-2.6, .95, .05, -60), 5.6, 1e-6)]),
       size=dict(piece=.30, piece2=.42, piece3=.34), eyes=dict(Y=[(0, (-1.85, .30, .85)), (.9, (-2.0, -.2, 1.95)), (1.7, (-2.0, -.2, 1.70)), (2.5, (-2.0, -.15, 1.40)), (3.2, (-1.95, .0, 1.05)), (b25_SLIP + .05, (-1.88, .20, .75))]),
       fx=[dict(k="goldfall", n=110, at=(-1.6, .1, 0), box=(2.4, 1.6, 3.4)), MOTES], focus="Y", fstop=4.),
    sh(word("s43", None, -.3), "flash", "room", push((-1.85, -.95, .88), (-1.85, .33, .80), 66, "the turning shoe again, now it shows its other side", to=((-1.86, -.74, .84), (-1.86, .33, .76), 70), t=(.35, 1.)), dict(), look="roomcold", soft=1.4, without=("bin",),
       hold=dict(dshoe=[(0, b25_TURN(5)), (.001, b25_TURN(-98), 1.75), (1.75, b25_TURN(-80), .7), (2.45, b25_TURN(-88), .65)], piece=[(0, (-1.60, .20, 1.45, -40)), (.55, (-1.63, .20, .30, 150), 2.1, 1e-6)]), size=dict(piece=.20),
       num=dict(t="1", at=(-2.75, -.55, 1.0), size=.35, lum=[(0, .1), (1.1, .4), (1.7, 3.2), (2.2, 2.2), (3.1, 1.6)], light=3.),
       fx=[dict(k="halo", t=1.45, at=(-1.85, .20, .755), dz=0., r=.24, a=.50, col="#ffe6b0", dur=.35), dict(k="star", t=1.70, at=(-1.83, .20, .765), size=.075, dur=.34), dict(k="sparks", t=1.72, at=(-1.88, .16, .77), n=14, size=.25, col="#ffe9b8"), dict(k="goldfall", n=60, at=(-1.85, .9, 0), box=(1.6, .5, 2.6))], focus=(-1.86, .24, .78), fstop=2.),
    sh(word("s44", None, -1.7), "thumb", "room", travel([(0, tuple(b25_C), tuple(b25_C + Vector((.80, .60, .36))), 27), (.40, tuple(b25_C + Vector((-.02, -.02, 0))), tuple(b25_C + Vector((.80, .57, .38))), 27), (1., (-2.32, -.46, 1.27), (-1.54, .38, 1.36), 42)], "from the tape to the face that remembers it", hand=.1),
       dict(Y=[(-1, "b25_look", *BINAT), (1.0, "b25_look2", *BINAT, .9)]), look="roomcold", soft=1.4, noant=1, grey=dict(Y=[(0, .40), (2.6, .05)]), fingers=dict(Y=("R", .85)), cling=dict(Y=[(-1, 9, "R", (b25_O[0], b25_O[1], b25_O[2] + .01))]), hold=dict(dshoe=[(0, (*b25_O, -131))]),
       eyes=dict(Y=[(0, (-1.95, .20, 1.10))]), fx=[*b25_print((.0185, 0), (.0135, .0007), (.0086, .0014), (.0038, .0018)),dict(k="goldfall", n=40, at=(-1.2, .9, 0), box=(1.6, .5, 2.6))], focus=[(0, tuple(b25_T)), (1.15, tuple(b25_T)), (1.8, "Y")], fstop=2.),
]
