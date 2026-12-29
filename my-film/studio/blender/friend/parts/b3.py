"""Part b3: the scenes stream, step, splash, heavy. Everything in ../shots.py can be used here as it is. New names begin with b3_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# ---- ways: (second he sets off, how long it takes). Patience slow and even, Motivation quick
b3_SLOW, b3_QUICK = (-.75, 3.20), (-.50, 2.75)
def b3_way(nm, x, y, w, v=V): return [(w[0] - .1, nm, x, round(y - v * w[0], 4), -90), (w[0], nm, x, round(y - v * (w[0] + w[1]), 4), -90, w[1])]
def b3_path(nm, x, ys, D, w): return [(w[0] - .1, nm, x, ys, -90), (w[0], nm, x, round(ys - D, 4), -90, w[1])]      # from ys, D metres: so a foot can be put on one exact spot
def b3_play(nm, w, f, dur=1.8):
    """f(second of the scene) -> pose, laid under the walk w so that second 0 is the first picture"""
    o = 12 - w[0] - w[1] + .1
    MINE[nm] = ("loop", 12., [(0, f(-.6), "l")] + [(round(o + i / 30, 4), f(i / 30), "l") for i in range(-18, int(dur * 30) + 8)] + [(12., f(-.6), "l")])
def b3_keys(K, t):
    if t <= K[0][0]: return dict(K[0][1])
    for a, b in zip(K, K[1:]):
        if t < b[0]: return A.mixp(a[1], b[1], A.EASE[b[2]]((t - a[0]) / (b[0] - a[0])))
    return dict(K[-1][1])
def b3_plus(p, hz=0., L=(0, 0, 0), R=(0, 0, 0), **k):
    q = dict(p, **{n: p[n] + v for n, v in k.items()}); q["hip"] = (p["hip"][0], p["hip"][1], p["hip"][2] + hz); q["hands"] = [tuple(a + b for a, b in zip(h, d)) for h, d in zip(p["hands"], (L, R))]; return q
def b3_arm(t): return math.cos(2 * math.pi * (t - .115) / .993)      # his free right arm goes forward with the left leg
b3_G, b3_H = (.24, .20, 1.22), (.05, -.20, .79)      # the hand on the umbrella (um= places it), a hanging inner hand

# ---- stream. The wet arm hangs heavy and drips, he bends a little toward the other one, who tells with both arms
b3_tired = A.P(lean=.08, curl=.45, side=.03, hands=two(b3_G, (.04, -.21, .76)))
b3_listen = A.P(lean=.07, curl=.25, side=.07, tilt=.10, nod=-.06, hands=two(b3_G, (.04, -.21, .77)))
def b3_f_drip(t): return b3_plus(b3_keys([(.3, b3_tired, "s"), (.9, b3_listen, "s"), (1.7, b3_tired, "s")], t), R=(.10 * b3_arm(t), 0, .03 * abs(b3_arm(t))))
b3_up = A.P(hip=(0, 0, .930), lean=-.10, curl=-.4, nod=-.18, hands=two((.22, .36, 1.62), (.36, -.14, 1.32)))
b3_big = A.P(lean=-.04, curl=-.3, tilt=.08, side=.04, hands=two((.26, .46, 1.24), (.36, -.16, 1.10)))
b3_and = A.P(hip=(-.02, 0, .895), lean=.15, curl=.35, hands=two((.48, .22, 1.10), (.40, -.14, 1.04)))
def b3_f_tell(t):
    b = abs(math.sin(math.pi * (t - .25) / .45)); return b3_plus(b3_keys([(0, b3_and, "s"), (.40, b3_up, "b"), (.62, b3_up, "l"), (.95, b3_big, "s"), (1.08, b3_big, "l"), (1.38, b3_and, "i"), (1.50, b3_and, "l"), (1.85, b3_up, "s")], t), L=(0, 0, .03 * b), R=(0, 0, .025 * b), curl=-.15 * b)

# ---- step, splash. Feet on exact spots: his last foot before the puddle at y 6.50, the next one behind it at 5.70 (lands at .66). The friend's left foot in the middle of it (lands at .23)
b3_OVER, b3_IN = (-.33, 1.934), (-.55, 1.967)

# ---- heavy. The hand stops in the middle of the story, sinks, and the chest and the head go to the side of the friend
b3_tale = A.P(lean=-.04, curl=-.25, nod=-.08, hands=two((.04, .40, 1.68), b3_H))      # beside his head, never at the lens
b3_tale2 = A.P(lean=.06, curl=.1, nod=.04, hands=two((.06, .44, 1.40), b3_H))
b3_stop = A.P(hip=(-.02, 0, .905), lean=.03, curl=.15, nod=.12, hands=two((.03, .42, 1.50), b3_H))
b3_ask = A.P(hip=(-.02, -.04, .905), lean=.12, side=-.14, tilt=-.18, tw=-.50, curl=.25, nod=.02, hands=two((.12, .21, .82), (.0, -.22, .80)))
def b3_f_ask(t): return b3_keys([(0, b3_tale, "s"), (.30, b3_tale2, "i"), (.52, b3_stop, "o"), (.72, b3_stop, "l"), (1.60, b3_ask, "s")], t)
def b3_f_guard(t): return b3_plus(b3_keys([(.45, b3_listen, "s"), (.80, b3_listen, "l"), (1.10, b3_tired, "o")], t), R=(.10 * b3_arm(t), 0, .03 * abs(b3_arm(t))))
def b3_look(x, y, K, dur=1.8):
    """where the eyes go while he walks. K = [(second, degrees away from straight ahead, + = to the picture left), ...]"""
    O = []
    for i in range(int(dur * 15) + 1): t = i / 15; a = math.radians(b3_num(K, t)); O.append((t, (round(x - 3 * math.sin(a), 3), round(y - V * t - 3 * math.cos(a), 3), 1.5)))
    return O
def b3_num(K, t):
    if t <= K[0][0]: return K[0][1]
    for a, b in zip(K, K[1:]):
        if t < b[0]: return mix(a[1], b[1], ss((t - a[0]) / (b[0] - a[0])))
    return K[-1][1]
b3_ready = [b3_play(*b3_q) for b3_q in (("b3_drip", b3_SLOW, b3_f_drip), ("b3_tell", b3_QUICK, b3_f_tell), ("b3_over", b3_OVER, b3_f_tell), ("b3_ask", b3_QUICK, b3_f_ask), ("b3_guard", b3_SLOW, b3_f_guard))]

SHOTS = [
    sh(bar(6), "stream", "eve2", push((-1.42, 2.95, .34), (-.52, 7.95, .08), 30, "low over the kerb: the water takes his colour and carries it away behind them", by=.06), dict(P=b3_way("b3_drip", PX, 9.7, b3_SLOW), M=b3_way("b3_tell", .34, 9.65, b3_QUICK)),
       um=umP(UP), wash=dict(P=.47), run=dict(P=1.2), street=dict(blue=.9, gut=[(0, .08), (1.5, .60)], pud=.6, front="P"), eyes=dict(P=[(0, "M")])),
    sh(bar(7), "step", "eve2", hold((.04, 4.75, .32), (.04, 6.05, .16), 34, "a still look from the ground: he steps over it and does not even slow down"), dict(P=b3_way("b3_drip", PX, 7.70, b3_SLOW), M=b3_path("b3_over", .09, 7.356, 2.4, b3_OVER)), gait=dict(M="march"),
       um=umP(UP), wash=dict(P=.47), run=dict(P=.6), street=dict(blue=.9, gut=.7, pud=.62, front="P"), noblob=True),
    sh(beat(30), "splash", "eve2", push((.12, 4.72, .36), (.0, 6.02, .22), 34, "nearer: his own colour jumps up under his foot", by=.08), dict(P=b3_path("b3_drip", -.20, 7.252, 2.184, b3_IN), M=b3_way("b3_tell", .62, 5.72, b3_QUICK)),
       um=umP(UP), wash=dict(P=.47), run=dict(P=.6), street=dict(blue=.9, gut=.7, pud=.62, front="P"), splash=[(.225, (-.11, 6.00), "blue", 1.1), (.26, (-.05, 5.94), "blue", .6), (.67, (-.28, 5.46), "water", .35)], noblob=True),
    sh(bar(8), "heavy", "eve3", along("his head comes round and for a moment we hope", (1.40, -1.32, 1.50), (.10, 0., 1.42), 38, to=((1.42, -1.12, 1.50), (.11, 0., 1.45))), dict(P=b3_way("b3_guard", PX, 6.05, b3_SLOW), M=b3_way("b3_ask", MX, 5.95, b3_QUICK)),
       um=umP(UP), wash=dict(P=.47), run=dict(P=.6), street=st(1., 1.), rain=dict(n=720, slant=.22),
       eyes=dict(M=b3_look(MX, 5.95, [(0, -8), (.40, -8), (.60, 6), (.76, 12), (1.45, 54), (1.80, 66)]), P=[(0, "M"), (.85, (0., -9., 1.6))])),
]
