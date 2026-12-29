"""Part b30: the scenes burst, lamps, chase. Everything in ../shots.py can be used here as it is. New names begin with b30_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# ---- burst: the foot comes down at .25 s in the puddle at x 0, then the time nearly stands still
b30_SLOW = [(.27, 1.37, .25)]
# ---- lamps: he passes the place x at second (x + 17) / 4.9
def b30_at(x): return round((x + 17.) / 4.9, 3)
def b30_fires(X, y=-.95):
    """one light after the other wakes up on the wet road when he runs through it, and stays"""
    return [q for i, x in enumerate(X) for q in (
        dict(k="halo", t=b30_at(x), at=(x, y, -.62), dz=0., r=1.9, a=1., col="#ffae3a", dur=.35),
        dict(k="embers", t=b30_at(x), at=(x, y, 0), box=(1.1, .5, 1.5), n=16, col="#ffc45a"),
        dict(k="halo", t=b30_at(x) + .10, at=(x, .7, .5), dz=0., r=2.2, a=.42, col="#ff9e36", dur=.6),
        dict(k="wave", t=b30_at(x), at=(x, y, 0), size=.9, dur=.7),
        dict(k="spray", t=b30_at(x), at=(x, -1.2, 0), size=.65, n=46, lean=(-.24, -.05), dur=.6, seed=i * 11, sheet="#c89a58"),
        dict(k="sparks", t=b30_at(x) + .04, at=(x, y, .1), n=18, size=.8, col="#ffd27a"))]
def b30_heads(L):
    """the lamps themselves flare up: (x, y, second)"""
    return [q for x, y, t in L for q in (dict(k="halo", t=t, at=(x, y, 3.63), dz=0., r=2.3, a=.95, col="#ffbe55", dur=.4), dict(k="star", t=t, at=(x, y, 3.6), size=1.1, dur=.25, col="#ffe2a0"), dict(k="sparks", t=t, at=(x, y, 3.6), n=26, size=1.1, col="#ffd27a"))]
# ---- chase: his feet shoot away under him, the arms go round like wheels
b30_FEET = two((.62, .13, .34), (.24, -.15, .02))
b30_FEET2 = two((.18, .15, .02), (.66, -.13, .44))
b30_busy = SMO.BUSY.add("b30_grab")                       # the reaching arms do not swing with the steps
POSES = dict(
    b30_grab=P_(hip=(.04, 0, .87), lean=.30, curl=.20, nod=-.16, hands=two((.80, .16, 1.10), (.74, -.26, .94)), brow=-.5, wide=1.2),
    b30_slip=P_(hip=(-.12, .02, .74), lean=-.58, curl=.35, nod=.18, side=.14, hands=two((.10, .52, 1.72), (-.34, -.44, 1.02)), feet=b30_FEET, brow=1.2, wide=1.4),
    b30_slip2=P_(hip=(-.16, -.03, .70), lean=-.42, curl=.45, nod=.20, side=-.18, hands=two((-.30, .48, 1.00), (.16, -.50, 1.70)), feet=b30_FEET2, brow=1.3, wide=1.4),
    b30_save=P_(hip=(.02, 0, .74), lean=.72, curl=.35, nod=-.20, side=.10, hands=two((.44, .44, .66), (.10, -.54, .98)), feet=A.STEP, brow=1.1, wide=1.3))
SHOTS = [
    sh(sec(458.7), "burst", "road", travel([(0, (.42, -2.75, .15), (.02, -1.2, .30), 32), (.22, (.46, -2.85, .15), (.10, -1.2, .36), 31), (.62, (.85, -3.55, .20), (.55, -1.2, .72), 29), (1., (1.75, -3.75, .22), (2.25, -1.2, .82), 28)], "at the ground we feel the blow of the first step, then we let him go", hand=.15), dict(Y=go(3., -.97, 4.6, -1.2, "b8_drive")), **HOT, gait=dict(Y="sprint"), hit=[.26], hitk=1., slow=b30_SLOW, fx=[rain(who="Y", slow=b30_SLOW),
        dict(k="splash", t=.25, at=(0, -1.2, .01), size=1.05, dur=1.7, n=0, crown="#a9c4f0"), dict(k="wave", t=.25, at=(0, -1.2, 0), size=1.7, dur=1.5), dict(k="lift", t=.25, at=(0, -1.2, 0), size=1.0, dur=1.9, n=130), dict(k="spray", t=.25, at=(0, -1.2, 0), size=1.1, n=90, dur=.9), dict(k="halo", t=.22, at=(0, -1.1, -.62), dz=0., r=1.9, a=.9, col="#ffae3a", dur=.2),
        dict(k="spray", t=1.54, at=(2.32, -1.2, 0), size=.8, n=60, dur=.6, lean=(-.24, 0)), dict(k="spray", t=1.78, at=(3.48, -1.2, 0), size=.8, n=60, dur=.6, lean=(-.24, 0))], blur=.4),
    sh(sec(461), "lamps", "road", ride("Y", (.75, -3.2, .40), (.05, 0, .98), 31, "low beside him every light on the street wakes up as he passes", to=((2.0, -2.8, .48), (-.70, .1, 1.02))), dict(Y=go(7., -17., 4.9, -1.2, "b8_proud")), **dict(HOT, shine=dict(Y=[(.5, 1.1), (4.5, 2.2)])), gait=dict(Y="sprint"), fx=[rain(who="Y"), *b30_fires((-14.9, -12.7, -10.5, -8.3, -6.1, -3.9, -1.7, .5, 2.7, 4.9, 7.1, 9.3, 11.5)), *b30_heads(((-11.2, 1.0, 1.15), (1.08, 1.2, 3.65), (12.2, 1.0, 5.6)))], blur=.4),
    sh(sec(467), "chase", "road", ride("Y", (2.7, -3.0, 1.0), (-.75, 0, 1.10), 37, "in front of both of them we see who slips", to=((3.2, -2.5, 1.0), (-1.3, .1, 1.05))), dict(Y=go(6., -13., 4.9, -1.2, "b8_drive"), S=[(-.85, "b30_grab", -19.8, -1.7, 0), (-.8, "b30_grab", -9.7, -1.7, 0, 2.0),
        (1.22, "b30_slip", -9.28, -1.7, 0, .18), (1.42, "b30_slip2", -8.86, -1.7, 0, .20), (1.64, "b30_save", -8.50, -1.7, 0, .20), (1.86, "b30_grab", .1, -1.7, 0, 1.44),
        (3.32, "b30_slip2", .52, -1.7, 0, .18), (3.52, "b30_slip", .92, -1.7, 0, .20), (3.74, "b30_slip2", 1.27, -1.7, 0, .22), (3.98, "b30_slip", 1.55, -1.7, 0, .24), (4.24, "b30_slip2", 1.75, -1.7, 0, .24)]),
        **HOT, scale=dict(S=1.45), vio=dict(S=7.), gait=dict(Y="sprint", S="sprint"), eyes=dict(S=[(0, "Y")]), fx=[rain(who="Y"), dict(k="spray", t=1.24, at=(-9.0, -1.7, 0), size=1.1, n=70, lean=(.25, 0), col="#cfe0ff"), dict(k="spray", t=1.52, at=(-8.5, -1.7, 0), size=.9, n=50, lean=(.25, 0), col="#cfe0ff"), dict(k="spray", t=3.70, at=(1.5, -1.7, 0), size=1., n=60, lean=(.25, 0), col="#cfe0ff"), dict(k="spray", t=3.34, at=(.8, -1.7, 0), size=1.2, n=70, lean=(.25, 0), col="#cfe0ff")], blur=.4),
]
