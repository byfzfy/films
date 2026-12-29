"""Part b4: the scenes hide, door, handle. Everything in ../shots.py can be used here as it is. New names begin with b4_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
def b4_path(K, end, step=1 / 30):
    """umbrella keys [(second, five numbers)] as one flowing movement: no stop at the keys in the middle (the plain keys stop at every one)"""
    K = [(k[0], k[1:]) for k in K]; n = len(K) - 1; T = [tuple((K[min(i + 1, n)][1][c] - K[max(i - 1, 0)][1][c]) / (K[min(i + 1, n)][0] - K[max(i - 1, 0)][0]) if 0 < i < n else 0. for c in range(5)) for i in range(n + 1)]
    def at(t):
        t = clamp(t, K[0][0], K[-1][0]); i = max(j for j in range(n) if K[j][0] <= t + 1e-9); (a, p), (b, q) = K[i], K[i + 1]; h = b - a; u = (t - a) / h
        return tuple((2 * u ** 3 - 3 * u * u + 1) * p[c] + (u ** 3 - 2 * u * u + u) * h * T[i][c] + (3 * u * u - 2 * u ** 3) * q[c] + (u ** 3 - u * u) * h * T[i + 1][c] for c in range(5))
    return [(round(i * step, 4), *(round(x, 4) for x in at(i * step))) for i in range(int(end / step) + 2)]
def b4_still(p): return ("loop", 1., [(0, p, "s"), (1., p, "s")])
def b4_slide(a, b, t0, t1, n=9):
    """a hand on a point that slides softly from a to b"""
    return [(-1., 9., "R", a)] + [(round(mix(t0, t1, i / n), 3), 9., "R", tuple(round(mix(p, q, ss(i / n)), 4) for p, q in zip(a, b))) for i in range(1, n + 1)]
b4_moves = MINE.update(dict(
    # hide: head and shoulders still go round to his friend, then the cloth comes down before him and he goes back a little
    b4_peek=b4_still(P(lean=.03, side=-.10, tilt=-.14, tw=-.34, curl=.1, hands=two((.16, .20, .92), (.16, -.20, .92)))),
    b4_back=b4_still(P(lean=-.07, side=.09, tilt=.10, tw=-.10, nod=-.10, curl=-.2, hands=two((.24, .24, 1.06), (.26, -.12, 1.14)))),
    b4_on=("loop", .90, [(0, P(lean=.03, curl=-.1, hands=two((.30, .08, .94), (.34, -.08, 1.34))), "s"), (.45, P(lean=-.05, curl=-.3, nod=-.10, tilt=.06, hands=two((.32, .12, .98), (.40, -.06, 1.12))), "s"), (.90, P(lean=.03, curl=-.1, hands=two((.30, .08, .94), (.34, -.08, 1.34))), "s")]),   # tells on, with the inner hand
    # door: out of breath and still telling, both arms up, then down to the handle
    b4_tell=("once", .60, [(0, P(lean=.05, hands=two((.20, .24, 1.04), (.24, -.24, 1.04))), "s"), (.20, P(lean=-.10, curl=-.4, nod=-.16, hands=two((.20, .46, 1.62), (.30, -.34, 1.56))), "s"), (.34, P(lean=-.09, curl=-.4, nod=-.12, hands=two((.16, .50, 1.66), (.28, -.38, 1.60))), "s"), (.60, P(lean=.04, curl=.1, hands=two((.28, .28, 1.12), (.38, -.28, 1.22))), "s")])))
SHOTS = [
    sh(bar(9), "hide", "eve3", along("the cloth comes down between them and us: he hides it on purpose", (1.72, -1.20, 1.52), (.30, -.10, 1.36), 36), dict(P=walk(-.45, 3.95, 1.8, [(0, "p_walk"), (.12, "p_tip")]), M=walk(.57, 3.85, 1.8, [(0, "b4_peek"), (.55, "b4_back"), (.88, "m_in"), (1.15, "b4_on")])),   # they walk a little farther apart here: the cloth needs the room
       um=dict(by="P", hands={"P": ("L", .28)}, k=b4_path([(0, .34, -.14, 1.25, .20, .03), (.14, .29, -.17, 1.26, .15, .02), (.46, -.22, -.25, 1.26, .62, 0.), (.76, -.36, -.32, 1.25, 1.40, 0.), (.95, -.36, -.35, 1.30, 1.29, 0.), (1.8, -.36, -.36, 1.31, 1.32, 0.)], 1.9)),   # first up and over to himself, then the cloth falls like a wall and is closed on the second beat
       wash=dict(P=.47), run=dict(P=1.), street=st(1., 1.), rain=dict(n=720, slant=.22), eyes=dict(M=[(0, (-1.6, 2.6, 1.6)), (.25, (-1.6, 2.9, 1.6)), (.92, (.36, -9., 1.6))], P=[(0, (.0, -9., 1.6)), (.04, "M"), (.50, (.0, -9., 1.4))])),
    # ---- the door
    sh(bar(10), "door", "porch", hold((1.55, -4.3, 1.45), (1.62, 0., 1.46), 35, "we stay outside with the umbrella while he runs into the dry"), dict(M=[(-.6, "stand", -.50, -.20, 0), (-.6, "stand", *DM, 0, 1.22), (.76, "b4_tell", *DM, 0, .22), (1.30, "m_door", *DM, 0, .42)], P=[(0, "p_give", *DP, 0)]),
       um=umP(b4_path([(0, .47, .02, 1.45, .06, 0.), (.22, .50, .02, 1.46, .10, 0.), (.72, .61, .02, 1.48, .46, 0.), (1.02, .60, .02, 1.46, .39, 0.), (1.8, .60, .02, 1.47, .42, 0.)], 1.9)), wash=dict(P=1.1), street=dict(blue=1., gut=1., pool=.6, front=0.), rain=dict(n=720, slant=.15),
       eyes=dict(M=[(0, (3.6, 0., 2.0)), (1.22, (2.75, -.20, 1.45))]), cling=dict(M=[(1.70, 9., "R", (2.665, -.24, 1.475))])),
    sh(bar(11), "handle", "porch", hold((2.54, -1.72, 1.57), (2.655, -.30, 1.455), 76, "everything stands still, only his hand decides"), dict(M=[(0, "m_door", *DM, 0), (.36, "m_sink", *DM, 0, .55)]), wash=dict(P=1.1), cling=dict(M=b4_slide((2.665, -.24, 1.475), (2.640, -.25, 1.452), .36, .82)), street=dict(blue=1., gut=1., pool=.8, front=0.), rain=dict(n=1500, slant=.10), fstop=8.),
]
