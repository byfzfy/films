"""Part b31: the scenes orbit, glass, tunnel, lean. Everything in ../shots.py can be used here as it is. New names begin with b31_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# ---- slow motion with soft edges; the rain and the water use the same one
b31_SLOW = [(.55, .95, .55), (.95, 5.7, .17), (5.7, 6.1, .55)]
def b31_real(t, slow):
    """second of the movement -> second of the picture"""
    a, b = 0., 60.
    for _ in range(40):
        m = (a + b) / 2; o = m - sum(clamp(m - q, 0, r - q) * (1 - k) for q, r, k in slow); a, b = (m, b) if o < t else (a, m)
    return a
def b31_steps(dur, x0, v, y=0., slow=(), back=.8, gait="sprint"):
    """[(second of the picture, x, y), ...] of every landing of a run made with go(dur, x0, v, y), worked out like stick_motion.py does it"""
    f, lo, hi, g = dict(run=(.31, .78, 1.34, .24), sprint=(.20, 1.15, 1.90, .20))[gait]; T = dur + back + 1.; D = v * T; N = max(1, round(D / max(lo, min(hi, v * f * 1.08)))); L = D / N; w = D / (T - .32); O = []
    for j in range(1, N):
        t = (j * L - g * L) / w + .15 - back
        if 0 < t < dur: O.append((round(b31_real(t, slow), 3), round(x0 - v * back + j * L, 3), round(y + .055 * (1 if j % 2 == 0 else -1), 3)))
    return O
def b31_water(S, size=.6, n=44, **k): return [dict(dict(k="spray", t=t, at=(x, y, 0.), size=size, n=n, lean=(-.24, -.05), col="#cfe0ff", sheet="#a9c4f0", dur=.5, seed=i * 13), **k) for i, (t, x, y) in enumerate(S)]
def b31_crown(S, size=.58, dur=2.4):
    """the same water in slow motion: a crown that opens and drops that rise and hang"""
    return [q for i, (t, x, y) in enumerate(S) for q in (dict(k="splash", t=t, at=(x, y, .01), size=size, dur=dur, n=0, seed=i, crown="#a9c4f0", lean=(-.10, 0)), dict(k="lift", t=t, at=(x, y, 0.), size=size * .75, dur=dur, n=60, seed=i + 40))]
def b31_with(who, keys, why, hand=.3):
    """a path of the camera that counts from the ground under somebody: keys like travel()"""
    q = travel(keys, why)["fn"]
    def f(c, t): x, y, z, k = c["where"](who, t); o = Vector((x, y, z)); p, a, l, r = q(c, t); return o + p, o + a, l, r
    return dict(move="travel", why=why, fn=f, hand=hand)
def b31_round(who, keys, why, hand=.25):
    """a circle whose radius and height change: keys (part of the scene, degrees, radius, height of the camera, height it looks at, lens). 90 = from ahead of him, 0 = from the street side, -90 = from behind"""
    q = travel([(u, (d, r, z), (h, 0, 0), l) for u, d, r, z, h, l in keys], why)["fn"]
    def f(c, t): x, y, z, k = c["where"](who, t); p, a, l, r = q(c, t); w = math.radians(p[0]); return Vector((x + math.sin(w) * p[1], y - math.cos(w) * p[1], z + p[2])), Vector((x, y, z + a[0])), l, 0.
    return dict(move="orbit", why=why, fn=f, hand=hand)
def b31_loop(a, b, n, t0, t1, every): return [(round(t0 + every * i, 3), (a, b)[i % 2], *n, every * .9) for i in range(max(0, int((t1 - t0) / every + .01)))]
# ---- the shadow with its back against the wall, small and out of breath
b31_wall = dict(hip=(-.08, 0, .76), feet=two((.38, .13, 0), (.48, -.13, 0)))
b31_WALL = (10.55, 1.97, -90); b31_DOOR = (2.42, 2.05, 90)
b31_nap = dict(_SEAT, el=[(-.3, .8, -.5)] * 2)
b31_busy = SMO.BUSY.add("b31_high")                       # the lifted hand does not swing with the steps
POSES = dict(
    b31_high=A.P(lean=.08, nod=-.05, yaw=-.45, hands=two((.30, .26, 1.96), (.10, -.22, .95)), brow=.4, smile=.6),
    b31_puff=A.P(**b31_wall, lean=-.12, curl=.95, nod=.40, side=.05, hands=two((.22, .16, .68), (.05, -.16, .92)), el=[(-.4, .8, -.3), (-.5, 1., -.1)], brow=1., wide=.7),
    b31_puff2=A.P(**{**b31_wall, "hip": (-.08, 0, .72)}, lean=-.02, curl=1.45, nod=.58, side=.07, hands=two((.24, .16, .62), (.06, -.16, .88)), el=[(-.4, .8, -.3), (-.5, 1., -.1)], brow=1.1, wide=.55),
    b31_flat=A.P(**{**b31_wall, "hip": (-.10, 0, .80)}, lean=-.04, curl=-.05, nod=.02, hands=two((-.14, .42, .82), (-.14, -.40, .88)), brow=1.3, wide=1.35),
    b31_reach=A.P(**{**b31_wall, "hip": (.06, .07, .80)}, lean=.18, curl=.5, side=.20, nod=.10, tilt=.10, hands=two((.22, .66, 1.14), (.12, -.14, .94)), el=[(-.3, .5, -.8), (-.5, 1., -.1)], brow=1.3, wide=1.2),
    b31_droop=A.P(**b31_wall, lean=-.03, curl=.9, side=.12, nod=.30, hands=two((.16, .36, .70), (.05, -.15, .90)), el=[(-.3, .5, -.8), (-.5, 1., -.1)], brow=1.2, wide=.8),
    # the friends: two sleep on the sofa, one has fallen asleep standing at the glass
    b31_doze=A.P(**b31_nap, lean=-.10, curl=1.0, nod=.62, tilt=.28, hands=two((.28, .06, .72), (.26, -.10, .72)), wide=.12),
    b31_doze2=A.P(**b31_nap, lean=-.13, curl=.7, nod=.52, tilt=.32, hands=two((.28, .06, .74), (.26, -.10, .74)), wide=.12),
    b31_stir=A.P(**b31_nap, lean=.05, curl=.2, nod=-.05, yaw=.80, hands=two((.28, .13, .72), (.26, -.14, .72)), brow=.8, wide=1.1),
    b31_nod0=A.P(hip=(-.04, 0, .87), lean=.24, curl=.9, nod=.42, tilt=.12, hands=two((.08, .20, .80), (.12, -.20, .80)), feet=A.APART, wide=.2),
    b31_wake=A.P(hip=(-.02, 0, .90), lean=.04, curl=-.2, nod=-.10, yaw=.60, hands=two((.14, .22, .90), (.18, -.22, .96)), feet=A.APART, wide=1.35, brow=1.2),
    b31_fist=A.P(hip=(-.05, 0, .89), lean=.02, tw=-.18, yaw=.45, hands=two((.40, .17, 1.22), (.14, -.24, 1.52)), feet=A.APART, wide=1.3, brow=.9),
    b31_thump=A.P(hip=(.01, 0, .89), lean=.10, tw=.12, yaw=.40, hands=two((.42, .17, 1.22), (.43, -.10, 1.50)), feet=A.APART, wide=1.3, brow=.9),
    b31_press=A.P(hip=(.01, 0, .90), lean=.12, curl=-.1, yaw=-.10, nod=-.04, hands=two((.42, .17, 1.24), (.42, -.12, 1.52)), feet=A.APART, wide=1.3, brow=.3))
SHOTS = [
    sh(sec(471.6), "orbit", "road", b31_round("Y", [(0., 56, 1.75, 1.18, 1.38, 30), (.28, 26, 2.05, .62, 1.10, 29), (.60, -28, 2.25, .48, 1.02, 28), (1., -78, 2.90, 1.35, 1.25, 31)], "we go round him because nothing can stop him now"), dict(Y=go(9., -16., 4.9, -1.2, "b8_proud")), **dict(HOT, shine=dict(Y=[(.5, 1.1), (1.8, 2.4)])), gait=dict(Y="sprint"), slow=b31_SLOW, fx=[rain(n=620, who="Y", slow=b31_SLOW), *b31_water([q for q in b31_steps(4., -16., 4.9, -1.2, b31_SLOW) if q[0] < .7 or 6.1 < q[0] < 7.3], .8, 60), *b31_crown([q for q in b31_steps(4., -16., 4.9, -1.2, b31_SLOW) if .7 <= q[0] <= 6.1]), dict(k="embers", n=46, box=(2.6, 1.6, 2.4), col="#ffc45a"), dict(k="motes", n=60)], blur=.3, shadowres=.7),
    sh(sec(479), "glass", "den", travel([(0, (-.12, -.75, 1.38), (1.75, 2.5, 1.02), 32), (.16, (-.05, -.65, 1.38), (1.78, 2.5, 1.04), 32), (.55, (1.42, 1.42, 1.46), (2.76, 3.6, 1.24), 30), (1., (1.50, 1.56, 1.46), (2.94, 3.7, 1.24), 30)], "from the empty seat we go to the glass with the one who wakes", hand=.15), dict(F1=b31_loop("b31_doze", "b31_doze2", (-.95, 1.74, -90), -1, 4.6, 1.1), F3=[(-1, "b31_doze2", .95, 1.74, -90), (.3, "b31_doze", .95, 1.74, -90, 1.), (1.2, "b31_stir", .95, 1.74, -90, .45)], F2=[(-1, "b31_nod0", *b31_DOOR), (.55, "b31_wake", *b31_DOOR, .30), (1.15, "b31_fist", *b31_DOOR, .22), (1.40, "b31_thump", *b31_DOOR, .12), (1.58, "b31_fist", *b31_DOOR, .16), (1.78, "b31_thump", *b31_DOOR, .12), (1.96, "b31_fist", *b31_DOOR, .16), (2.16, "b31_thump", *b31_DOOR, .12), (2.60, "b31_press", *b31_DOOR, .40)], Y=[(-.6, "b31_high", -5.2, 3.8, 0), (-.55, "b31_high", 11.8, 3.8, 0, 6.7)]), show=("doorglass",), slow=[(2.2, 3.1, .42)], gait=dict(Y="run"), feet=WORN, belt=dict(Y=1), eyelight=dict(Y=.8), shine=dict(Y=3.), eyes=dict(F2=[(.75, "Y")], F3=[(1.3, "F2")], Y=[(1.9, (2.42, 2.05, 1.6))]), fx=[dict(k="storm", n=320, at=(3.0, 5.6, 0), box=(4.5, 2.4, 5)), dict(k="ring", t=1.50, at=(2.31, 2.60, 1.50), size=.10, dur=.3, col="#ffe9c8"), dict(k="ring", t=1.88, at=(2.31, 2.60, 1.50), size=.10, dur=.3, col="#ffe9c8"), dict(k="ring", t=2.26, at=(2.31, 2.60, 1.50), size=.10, dur=.3, col="#ffe9c8")]),
    sh(sec(483), "tunnel", "tunnel", b31_with("Y", [(0, (-2.5, .70, 1.30), (2.5, -.1, 1.45), 27), (.36, (-2.0, .15, .55), (2.5, .05, 1.10), 26), (.68, (-2.2, -.75, .36), (2.5, .15, 1.05), 26), (1., (-6.4, -.45, .60), (2.5, .05, 1.10), 30)], "through the curtain of rain into a place that is only steps, until he outruns us"), dict(Y=go(7., -7.5, 4.4, -.1, "b8_drive")), **dict(HOT, shine=dict(Y=[(1.3, 1.1), (2.2, 3.6)])), gait=dict(Y="sprint"), fx=[dict(k="storm", n=520, at=(-6.6, 0, 0), box=(6.2, 3.5, 5.2)), dict(k="storm", n=170, at=(-.55, 0, 0), box=(.22, 2.1, 3.5), slant=0), *b31_water([q for q in b31_steps(5., -7.5, 4.4, -.1) if q[1] < .2], .85, 60), *b31_water([q for q in b31_steps(5., -7.5, 4.4, -.1) if q[1] >= .2], .50, 34, col="#ffd27a", sheet="#c89a58")], blur=.4),
    sh(sec(488), "lean", "tunnel", travel([(0, (8.70, -1.45, .95), (10.42, 1.75, .78), 40), (.42, (8.72, -1.42, .95), (10.44, 1.75, .78), 41), (1., (9.10, -.75, .92), (10.52, 1.75, .76), 44)], "he only crosses the picture, then we go to the one who is left behind", hand=.15), dict(S=[(-1, "b31_puff", *b31_WALL), (-.30, "b31_puff2", *b31_WALL, .30), (.05, "b31_puff", *b31_WALL, .30), (.38, "b31_puff2", *b31_WALL, .26), (.68, "b31_flat", *b31_WALL, .26), (1.42, "b31_reach", *b31_WALL, .45), (2.10, "b31_droop", *b31_WALL, .50), (2.60, "b31_puff2", *b31_WALL, .35), (2.95, "b31_puff", *b31_WALL, .35)], Y=go(4., 4.6, 4.9, -.1, "b8_drive")), **HOT, scale=dict(S=.85), gait=dict(Y="sprint"), eyes=dict(S=[(.55, "Y"), (2.45, None)]), focus="S", fx=[*b31_water([q for q in b31_steps(4., 4.6, 4.9, -.1) if q[0] < 2.], .5, 34, col="#ffd27a", sheet="#c89a58")], blur=.4),
]
