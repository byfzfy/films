"""Part b22: the scenes w96, w97, w98, w99, guard, seven. Everything in ../shots.py can be used here as it is. New names begin with b22_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b22_L = {**_LIE, "wide": 1.2, "brow": .9}
b22_FLAT = {**_LIE, "feet": sym(.92, .08, .02)}      # legs straight, so no knee comes through the quilt
b22_ARMS =[(.4, 1., .35), (.4, -1., .35)]
POSES = dict(
    # the pillow: he feels for it, presses it on his face, turns away with it, throws it out of the bed
    b22_reach=P_(**b22_L, yaw=-.70, nod=.25, hands=two((-.02, .18, .14), (-.70, -.44, .30))),
    b22_press=P_(**{**b22_L, "el": b22_ARMS}, yaw=.0, nod=.12, hands=two((-.70, .30, .40), (-.70, -.30, .40))),
    b22_away=P_(**{**b22_L, "el": b22_ARMS}, yaw=.80, nod=.12, side=.10, hands=two((-.60, .34, .30), (-.74, -.12, .50))),
    b22_fling=P_(**{**b22_L, "brow": 1.4}, yaw=.45, nod=.28, hands=two((-.36, .58, .44), (-.10, -.24, .20))),
    b22_huff=P_(**{**b22_L, "wide": .8, "lean": -1.43, "curl": .5}, yaw=.05, nod=.32, hands=sym(-.04, .22, .17)),
    # ninety nine: stiff, the fingers hold the edge of the quilt
    b22_stiff=P_(**{**b22_L, "wide": 1.45, "brow": 1.3}, yaw=.05, nod=.30, hands=sym(-.36, .17, .28)),
    b22_peek=P_(**{**b22_L, "wide": 1.2, "brow": 1.5}, yaw=-.75, nod=.34, hands=sym(-.42, .15, .30)),
    b22_wide=P_(**{**b22_L, "wide": 1.6, "brow": 1.5}, yaw=.0, nod=.38, hands=sym(-.45, .14, .31)),
    # the guard: straight, hands on the knees, then it bends down to him and tilts its head
    b22_post=Q("sit", hip=(0, 0, .604), lean=-.05, curl=-.3, nod=.02, hands=two((.30, .17, .70), (.30, -.17, .70))),
    b22_scan=Q("sit", hip=(0, 0, .604), lean=.0, curl=-.2, nod=.10, tw=.12, hands=two((.30, .17, .70), (.30, -.17, .70)), feet=two((.44, .11, .06), (.40, -.11, 0))),
    b22_stoop=Q("sit", hip=(0, 0, .604), lean=.38, curl=.6, nod=.18, hands=two((.33, .19, .70), (.33, -.19, .70))),
    b22_tilt=Q("sit", hip=(0, 0, .604), lean=.42, curl=.6, nod=.14, tilt=.42, side=.05, hands=two((.33, .19, .70), (.33, -.19, .70)), feet=two((.40, .11, 0), (.45, -.11, .06))),
    # seven o'clock: the arm lies limp on the night table, feels for the clock once, misses it and gives up
    b22_limp=P_(**{**b22_FLAT, "wide": .1}, yaw=-.45, nod=.15, hands=two((.02, .17, .12), (-.30, -.69, .165))),
    b22_feel=P_(**{**b22_FLAT, "wide": .1, "brow": .9}, yaw=-.55, nod=.24, hands=two((.02, .17, .12), (-.36, -.62, .44))),
    b22_miss=P_(**{**b22_FLAT, "wide": .1, "brow": .9}, yaw=-.55, nod=.20, hands=two((.02, .17, .12), (-.28, -.70, .155))),
    b22_gone=P_(**{**b22_FLAT, "wide": .1, "brow": .1}, yaw=.35, nod=.08, hands=two((.02, .17, .12), (-.31, -.68, .16))))
b22_FAR = dict(tape2=[(0, -30., -30., 0)])      # a roll of tape far outside the house: things that hang on it can lie in any direction (as in b28)
def b22_at(x, y, z, M): return ("tape2", TR((x + 30., y + 30., z)) @ M)
b22_N = Vector((-.06, -.24, .97)).normalized(); b22_T = (Vector((0, 1, 0)) - b22_N * b22_N.y).normalized(); b22_LAY = Matrix((-b22_N, b22_T.cross(-b22_N), b22_T)).transposed().to_4x4()
b22_PH = b22_at(2.86, 1.72, .55, b22_LAY)       # his phone beside the pillow, the number looks up to us
b22_FACE = ("Y", "head", TR((.26, 0, .02)) @ RY(PI / 2)); b22_PILLOW = b22_at(1.70, 2.12, .62, RY(-.30) @ RZ(.3))
def b22_bed(at, key, why, act, t, big, lum, look, **k):
    """the same picture every night: only he, the number and the light change"""
    H = dict(sphone=[(0, b22_PH)], **k.pop("hold", {}))
    return sh(at, key, "room", hold((2.05, .35, 3.15), (2.25, 1.62, .50), 38, why), dict(Y=act), look=look, z=dict(Y=.44), quilt=1, noblob=1, noant=1, go=b22_FAR, hold=H, size=dict(sphone=3.3, rag=2.9), phone=[(0, t)], num=dict(t=t, at=(.55, .6, 0), size=big, turn=60, lum=lum, light=k.pop("light", 1.)), **k)
def b22_ring(t0, t1, a, b, amp=1.):
    """the clock hops over the table in bursts from a to b (x, y)"""
    K, i, t = [], 0, t0
    while t < t1:
        u = (t - t0) / (t1 - t0); on = 1. if (t - t0) % .62 < .46 else .15; s = (-1) ** i * amp * on; K.append((round(t, 3), b22_at(mix(a[0], b[0], u) + .006 * s, mix(a[1], b[1], u), .505 + (.026 * amp * on if i % 2 else 0), RZ(.10 * s) @ RY(.09 * s)), .045)); i += 1; t += .05
    return K
def b22_buzz(t0, t1):
    """on the floor it goes on for a moment, weaker and weaker"""
    K, i, t = [], 0, t0
    while t < t1: s = (-1) ** i * (1 - (t - t0) / (t1 - t0)); K.append((round(t, 3), b22_at(1.13 + .008 * s, .72, .112 + .010 * max(0, s), RZ(.18 + .05 * s) @ RY(-PI / 2 + .06 * s)), .045)); i += 1; t += .05
    return K + [(t1, b22_at(1.13, .72, .112, RZ(.18) @ RY(-PI / 2)), .05)]
SHOTS = [
    b22_bed(sec(341.7), "w96", "from above the light has become stronger", [(-1, "e_sider", *LIE), (.30, "b22_huff", *LIE, .45), (.85, "e_awake", *LIE, .3)], "96", 1.4, 1.1, ("roomblue", "roomgold", -300., 900.), hold=dict(rag=[(0, b22_PILLOW)])),
    b22_bed(sec(343.2), "w97", "from above he hides from the light", [(-1, "e_awake", *LIE), (.08, "b22_reach", *LIE, .28), (.42, "b22_press", *LIE, .28), (.92, "b22_away", *LIE, .35)], "97", 1.6, 1.3, ("roomblue", "roomgold", -600., 600.), hold=dict(rag=[(0, b22_PILLOW), (.42, b22_FACE, .28, .12)])),
    b22_bed(sec(344.7), "w98", "from above he turns once more", [(-1, "b22_away", *LIE), (.25, "b22_fling", *LIE, .22), (.75, "b22_huff", *LIE, .45), (1.25, "e_awake", *LIE, .3)], "98", 1.8, 1.4, "roomgold", hold=dict(rag=[(0, b22_FACE), (.33, b22_at(3.24, 1.15, .10, RZ(.5)), .42, .22)])),
    b22_bed(sec(346.2), "w99", "from above there is no night any more", [(-1, "b22_stiff", *LIE), (.60, "b22_peek", *LIE, .35), (1.35, "b22_stiff", *LIE, .30), (1.90, "b22_wide", *LIE, .16)], "99", 2.0, 1.7, "roomgold", soft=6., shine=dict(Y=[(0, 1.2), (2.2, 2.2)]), light=6.),
    sh(sec(348.4), "guard", "room", push((2.45, 1.42, 1.02), (-.66, .20, 1.90), 26, "from his pillow the number is a wall, and somebody sits on it", to=((1.75, 1.12, 1.12), (-.78, .10, 2.16), 28)),
       dict(S=[(-1, "b22_post", -.80, .08, 20), (.55, "b22_scan", -.80, .08, 20, .6), (1.75, "b22_stoop", -.80, .08, 20, .6), (2.65, "b22_tilt", -.80, .08, 20, .45)]),
       look="roomgold", without=("alarm",), scale=dict(S=1.2), z=dict(S=1.33), noblob=1, noant=1, eyes=dict(S=[(0, (3., -2.5, 1.6)), (.75, (1.5, 3.5, 1.6)), (1.55, (2.3, 1.7, .7))]), vio=dict(S=[(0, 1.6), (2.6, 2.6)]), smile=dict(S=[(0, 0), (2.7, 0), (3.3, .5)]), num=dict(t="100", at=(-.90, .16, 0), size=1.95, turn=110, lum=1.4, light=.8), gold=.6, fx=[MOTES], focus="S", fstop=5.6),
    sh(sec(352), "seven", "room", travel([(0, (.80, .02, .88), (1.34, 1.42, .64), 42), (.33, (.80, .02, .86), (1.32, 1.36, .62), 42), (.47, (.66, -.26, .60), (1.18, 1.05, .36), 36), (1., (.70, -.16, .54), (1.20, 1.05, .34), 36)], "the clock does everything it can, and nobody comes", hand=.15),
       dict(Y=[(-1, "b22_limp", 2.18, 1.25, -90), (.55, "b22_feel", 2.18, 1.25, -90, .32), (.98, "b22_miss", 2.18, 1.25, -90, .10), (1.35, "b22_limp", 2.18, 1.25, -90, .5), (3.9, "b22_gone", 2.18, 1.25, -90, .8)]),
       look="roommorn", without=("alarm",), z=dict(Y=.44), quilt=1, noblob=1, noant=1, go=b22_FAR,
       hold=dict(aclock=[(0, b22_at(1.22, 1.38, .505, RZ(0))), *b22_ring(.10, 1.72, (1.22, 1.38), (1.17, 1.21)), (1.74, b22_at(1.17, 1.17, .505, RX(.32)), .16), (1.95, b22_at(1.13, .72, .112, RZ(.10) @ RY(-PI / 2)), .40, .06), (2.38, b22_at(1.13, .72, .112, RZ(.18) @ RY(-PI / 2)), .14, .05), *b22_buzz(2.55, 3.45), (3.85, b22_at(1.13, .72, .124, RZ(.22) @ RY(-PI / 2 + .10)), .05), (3.92, b22_at(1.13, .72, .112, RZ(.18) @ RY(-PI / 2)), .06)]),
       hit=[2.35], hitk=.3, patch=[(0, .2), (5.4, .6)], fx=[MOTES, dict(k="dust", t=2.35, at=(1.05, .70, 0), size=.4)], focus=[(0, (1.2, 1.3, .65)), (1.9, (1.2, 1.3, .65)), (2.4, (1.1, .9, .3))], fstop=6.),
]
