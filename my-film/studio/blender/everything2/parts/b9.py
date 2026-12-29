"""Part b9: the scenes fire, fourout, roof, putback. Everything in ../shots.py can be used here as it is. New names begin with b9_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# ---- movements. Every pose has its own name, b9_reg puts them into the library
b9_load = P(lean=.04, nod=.0, hands=two((.12, .50, .92), (.20, -.44, 1.46)), el=[(-.6, .8, -.3), (-.1, .5, -1.)], wr=(None, (.2, -.3, -1.1)), feet=A.APART)      # left arm round somebody, right palm flat like a waiter
b9_over = P(**_SW, lean=1.90, curl=1.0, nod=.25, hands=two((.60, .02, .30), (.50, -.16, .26)), feet=two((-.36, .09, .34), (-.30, -.09, .28)), toe=(1., 1.))      # hangs over a shoulder, head in front
b9_over1 = P(**_SW, lean=1.90, curl=.9, nod=.18, hands=two((.64, .03, .32), (.46, -.15, .25)), feet=two((-.38, .09, .38), (-.28, -.09, .25)), toe=(1., 1.))
b9_overup = P(**_SW, lean=1.84, curl=.5, nod=-.30, hands=two((.62, .05, .46), (.54, -.15, .44)), feet=two((-.38, .09, .36), (-.32, -.09, .30)), toe=(1., 1.))       # lifts the head: are we out?
b9_back = P(**_SW, lean=.22, nod=.08, hands=sym(.53, .10, 1.00), feet=two((.24, .31, .50), (.24, -.31, .50)), toe=(.4, .4))                                      # on his back, arms round his neck
b9_under = P(**_SW, lean=1.50, curl=.5, nod=-.55, hands=two((.54, .15, .44), (.50, -.13, .42)), feet=two((-.72, .09, .74), (-.62, -.09, .52)), toe=(1., 1.))
b9_under1 = P(**_SW, lean=1.50, curl=.6, nod=-.48, hands=two((.48, .15, .43), (.56, -.13, .44)), feet=two((-.62, .09, .52), (-.72, -.09, .74)), toe=(1., 1.))
b9_shield = P(hip=(-.02, 0, .90), lean=.04, nod=-.32, hands=two((.27, .10, 1.62), (.08, -.22, .82)), feet=A.APART)                                               # hand over the forehead, looks up into the storm
b9_lid0 = P(hip=(0, 0, .945), lean=-.02, nod=-.35, hands=sym(.20, .24, 1.89), feet=A.APART, toe=(.25, .25))                                                       # on his toes under the edge
b9_lid1 = P(lean=.04, nod=-.12, hands=sym(.38, .24, 1.71), feet=A.APART)
b9_dust0 = P(lean=.04, nod=.24, hands=two((.33, .05, 1.10), (.33, -.05, 1.22)), feet=A.APART)
b9_dust1 = P(lean=.04, nod=.24, hands=two((.33, .05, 1.21), (.33, -.05, 1.10)), feet=A.APART)
b9_seetile = P(lean=.08, curl=.4, nod=.50, hands=two((.24, .16, .96), (.24, -.16, .96)), feet=A.APART)
b9_CLIPS = dict(b9_hang=_shk(b9_over, b9_over1, 1.05), b9_kick=_shk(b9_under, b9_under1, .84), b9_dust=_shk(b9_dust0, b9_dust1, .42))
b9_POSES = dict(b9_load=b9_load, b9_overup=b9_overup, b9_back=b9_back, b9_shield=b9_shield, b9_lid0=b9_lid0, b9_lid1=b9_lid1, b9_seetile=b9_seetile)
b9_PEOPLE = dict(b9_C=dict(trait="Crowd", name="C", col="#3f6470", face=False, size=.93), b9_D=dict(trait="Crowd", name="D", col="#96609c", face=False, size=.9))      # only in fourout: C and D of the plan look too much like A and B there
b9_reg = [CAST.update(b9_PEOPLE), A.POSES.update(b9_POSES), A.POSES.update({k: dict(A.BASE, sig=str(v)) for k, v in b9_CLIPS.items()}), A.CLIPS.update(b9_CLIPS), A.AIRY.update({"b9_overup", "b9_back", "b9_hang", "b9_kick"}), SMO.BUSY.update({*b9_POSES, *b9_CLIPS})]
# ---- fire
b9_HOT = ("burning", "shopnight", -100, 100)                            # half way between the two moods: the fire stays warm, the night around it turns blue
b9_DOORCAM = ((.62, -2.35, .70), (.02, 2.2, 1.22), 37)                  # last picture of fire = first picture of fourout: he goes in, he comes out
def b9_burn(*more): return [dict(k="flames", t=0, at=(-2.2, 2.3, 1.1), n=9, w=.45, size=1.), dict(k="flames", t=0, at=(2.2, 2.3, 1.1), n=9, w=.45, size=1.), *more]
b9_T0, b9_T, b9_P0, b9_P1 = -.5, 4.1, (-.04, 3.42), (.35, -1.60)        # his way out of the door
def b9_ride(off, pose, then=None):
    """goes with him, and does something of his own when they stand"""
    return rider(b9_T0, b9_T, b9_P0, b9_P1, off, -90, pose) + ([(then[0], then[1], b9_P1[0] + off[0], b9_P1[1] + off[1], -90, .5)] if then else [])
def b9_bob(z, k=.84, h=.016):
    """whoever is carried goes up and down with every step of the one who carries"""
    D = math.dist(b9_P0, b9_P1); L = D / max(1, round(D / (min(.84, max(.46, D / b9_T / k * .497)) * k))); v = D / (b9_T - .22); return [(round(b9_T0 + .11 + (.13 + j / 2) * L / v, 3), z + h * (1 - 2 * (j % 2))) for j in range(int(2 * D / L))] + [(b9_T0 + b9_T + .15, z)]
b9_BOWL = lambda a: ("Y", "hangR", TR((.01, -.04, .065)) @ RZ(math.radians(a)))      # the fish looks another way
# ---- roof
b9_lift = lambda a, dy=0, dz=0: (4.4 * (1 - math.cos(math.radians(a))), 1.62 + dy, 2.58 + 4.4 * math.sin(math.radians(a)) + dz, 0, a, 0)      # the left side goes up, the right end stays on the wall
b9_X = 1.75                                                             # where he stands on the low wall
b9_EDGE = lambda y, z: ((b9_X - .22, y, z), (b9_X + .22, y, z))         # both wrists under the edge
SHOTS = [
    sh(word("s21", None, -.1), "fire", "fire", push((1.10, -2.45, .48), (.10, 2.0, 1.08), 37, "low behind a child who walks into the fire as if it were a shop", to=b9_DOORCAM), dict(Y=[st("stand", 0.12, .0, 90), (-.45, "stand", 0, 3.42, 90, 2.14)]), look=b9_HOT, focus="Y", scale=dict(Y=.84),
       fx=b9_burn(dict(k="embers", t=0, n=70), dict(k="sparks", t=.75, at=(.1, 2.2, 2.35), n=26, size=.8), dict(k="sparks", t=.95, at=(-.3, 2.2, 2.3), n=14, size=.6))),
    sh(word("s21", "and", -.1), "fourout", "fire", travel([(0, *b9_DOORCAM), (.52, (1.05, -4.85, .92), (.62, -.5, 1.12), 40), (.68, (1.05, -4.85, .92), (.62, -.5, 1.12), 40), (1, (.42, -3.95, 1.12), (.20, -1.6, 1.20), 42)], "the camera backs away before him, waits for the roof, then comes near: he only looks after the fish", hand=.2),
       dict(Y=[st("b9_load", *b9_P0, -90), (b9_T0, "b9_load", *b9_P1, -90, b9_T)], A=b9_ride((.22, .08), "b9_hang", (4.25, "b9_overup")), B=b9_ride((-.22, .08), "b9_hang@.85+.4"), b9_C=b9_ride((0, .30), "b9_back"), b9_D=b9_ride((.40, .36), "b9_kick")),
       look=b9_HOT, focus="Y", scale=dict(Y=.84, A=.74, B=.74, b9_C=.76, b9_D=.76), z=dict(A=b9_bob(.62), B=b9_bob(.63), b9_C=b9_bob(.50), b9_D=b9_bob(.22)), noblob=1, eyes=dict(Y=[(0, "camera"), (3.75, (-.02, -1.8, 1.42))], b9_C=[(0, "camera"), (3.15, (2.5, 2.4, 2.0)), (4.7, "camera")]),
       roofdown=[(0, 0), (2.75, 0), (2.90, .10), (3.0, .08), (3.35, 1)], hit=[3.32], hitk=.8,
       hold=dict(bowl=[(0, b9_BOWL(0)), (1.1, b9_BOWL(90), .4), (2.3, b9_BOWL(180), .4), (4.05, b9_BOWL(270), .35), (4.75, b9_BOWL(360), .35)]),
       size=dict(bowl=1.3), fx=b9_burn(dict(k="halo", at=("Y", "R"), t=.8, dur=1.2, dz=.17, r=.34, a=.55, col="#a8e4ff"), dict(k="embers", t=0, n=80), dict(k="sparks", t=3.3, at=(-1.5, 2.6, 3.0), n=40, size=1.6), dict(k="sparks", t=3.3, at=(1.8, 2.6, 3.0), n=40, size=1.6), dict(k="dust", t=3.3, at=(-2., 2.6, 3.1), n=14, size=3., col="#4a3438"), dict(k="dust", t=3.3, at=(2., 2.6, 3.1), n=14, size=3., col="#4a3438"), *[dict(k="flames", t=3.36 + .05 * i, at=(x, 3.0, 3.12), n=13, w=.55, size=1.25 + .35 * (i % 2)) for i, x in enumerate((-2.6, -1.3, .0, 1.3, 2.6))])),
    sh(word("s22", None, -.1), "roof", "school", push((-3.4, -5.7, .60), (-.5, 1.6, 2.25), 30, "low behind him: the storm is stronger than a school", to=((-2.5, -5.7, .60), (2.0, 1.8, 3.0), 30)),
       dict(Y=[st("b9_shield", -2.3, -1.2, 50), (1.15, "ready", -2.3, -1.2, 5, .25), (1.45, "stand", 1.9, -1.0, 0, 1.5)]), scale=dict(Y=.92), eyes=dict(Y=[(0, (0, 2.2, 3.8)), (1.4, (6, 3.4, 4.2))]),
       lay=dict(roof=[(0, b9_lift(2)), (.16, b9_lift(5)), (.32, b9_lift(2)), (.56, b9_lift(9)), (.70, b9_lift(6)), (1.0, b9_lift(15)), (3.3, (10.5, 5.5, 7.8, 24, 52, 28))]),
       fx=[dict(k="storm", n=260, box=(9, 5, 7)), dict(k="rain", n=170, slant=.8), dict(k="shards", t=.45, at=(-3.6, 1.7, 2.7), n=8, col="#a8503a", v=(4.5, -.4, 2.6), size=1.5), dict(k="shards", t=.95, at=(-1.5, 1.7, 2.9), n=14, col="#a8503a", v=(5.5, -.4, 3.0), size=1.7)]),
    sh(word("s22", "You", -.1), "putback", "school", hold((4.5, -3.1, 1.70), (1.50, 1.5, 2.08), 45, "the camera stands still, because for him this is as easy as closing a lunch box"),
       dict(Y=[st("b9_lid0", b9_X, 1.24, 90), (.86, "b9_lid1", b9_X, 1.24, 90, .24), (1.42, "b9_dust", b9_X, 1.18, -40, .5), (2.85, "b9_seetile", b9_X, 1.18, -40, .3)]), scale=dict(Y=.92), z=dict(Y=.80), cling=dict(Y=[(-1, .84, "both", b9_EDGE(1.42, 2.54)), (1.10, 1.30, "both", b9_EDGE(1.58, 2.36))]), eyes=dict(Y=[(0, (b9_X, 2.2, 3.4)), (1.45, (b9_X + .3, .4, 1.9)), (2.72, (b9_X + .55, 1.1, .8)), (3.35, (b9_X + .5, 2.0, 3.2))]),
       lay=dict(roof=[(0, (0, 1.46, 2.76, 12, 0, 0)), (.40, (0, 1.46, 2.76, 15, 0, 0)), (.84, (0, 1.46, 2.76, -2.3, 0, 0)), (1.06, (0, 1.62, 2.58, 0, 0, 0))]),
       hold=dict(tile_=[(0, (b9_X + .55, 2.6, 1.2)), (1.90, (b9_X + .55, 1.90, 2.92)), (1.92, (b9_X + .55, 1.50, 2.70), .26), (2.18, (b9_X + .55, 1.14, .825), .60, .47, 1), (2.78, (b9_X + .60, 1.10, .825, 25), .20, .07)]), hit=[.84, 1.04], hitk=.5,
       fx=[dict(k="storm", n=150, box=(9, 5, 7)), dict(k="rain", n=120, slant=.6), dict(k="dust", t=.84, at=(3.9, 3.6, 2.6), n=10, size=1.6), dict(k="dust", t=1.04, at=(1.0, 1.6, 2.5), n=8), dict(k="dust", t=1.04, at=(2.6, 1.6, 2.5), n=8), dict(k="dust", t=2.78, at=(b9_X + .55, 1.1, .82), n=6, size=.6)]),
]
