"""Part b32: the scenes old, stride, breath, memory, both, swing. Everything in ../shots.py can be used here as it is. New names begin with b32_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# ---- where and when his feet come down, worked out like stick_motion.py does it, so that the water flies exactly under the shoe
def b32_steps(dur, x0, v, y=0., back=.8, slow=None):
    """[(second of the picture, x, y), ...] of every landing of a run made with go(dur, x0, v, y)"""
    T = dur + back + 1.; D = v * T; st = max(.78, min(1.34, v * .31 * 1.08)); N = max(1, round(D / st)); L = D / N; w = D / (T - .32); O = []
    for j in range(1, N):
        t = (j * L - .24 * L) / w + .15 - back
        if slow and t > slow[0]: t = slow[0] + (t - slow[0]) / slow[2]
        if -.05 < t < dur: O.append((round(t, 3), round(x0 - v * back + j * L, 3), round(y + .055 * (1 if j % 2 == 0 else -1), 3)))
    return O
def b32_water(S, size=.5, n=36, hillside=True, **k):
    return [dict(k="spray", t=max(0., t), at=up(x, y) if hillside else (x, y, 0.), size=size, n=n, lean=(-.22, -.05), col="#cfe0ff", sheet="#a9c4f0", dur=.5, seed=i * 13, **k) for i, (t, x, y) in enumerate(S)]
def b32_ride(who, a, b, why, hand=.3, wait=0.):
    """camera tied to somebody; a, b = (position, target, lens) counted from the ground under them; drifts from a to b, begins after `wait` of the scene"""
    def f(c, t): x, y, z, k = c["where"](who, t); o = Vector((x, y, z)); e = ss((t / c["dur"] - wait) / (1 - wait)); return o + Vector(a[0]).lerp(Vector(b[0]), e), o + Vector(a[1]).lerp(Vector(b[1]), e), mix(a[2], b[2], e), 0.
    return dict(move="travel", why=why, fn=f, hand=hand)
b32_BEAT = 3 * .31 * 1.08                                           # three steps in seconds
def b32_lungs(dur, x0, v):
    """a run while the chest goes on breathing: out for three steps from second 0, in for the next three"""
    a, b = go(dur, x0, v, 0, "b8_proud"); r = 3.4 / (2 * b32_BEAT); return [(a[0], f"breathe@{r:.4f}+{1.7 + a[0] * r:.4f}", *a[2:]), b]
b32_LAMP = (-.79, .98, 2.25); b32_HEAD = (-.15, -.35, .10)          # the bulb; the past self on the road, as he looks down at it
b32_SLOW = (.60, 4.6, .18)
b32_lie = dict(hip=(0, 0, .13), lean=-1.50, feet=two((.62, .15, .02), (.80, -.12, .02)))
b32_sit = dict(hip=(0, 0, .15), feet=two((.60, .16, .02), (.52, -.13, .02)))
POSES = dict(
    # the past self: heavy breath, the arm tries, sinks, and then gets up to the lamp
    b32_heave=A.P(**{**b32_lie, "hip": (0, 0, .145)}, hands=two((-.10, .34, .06), (-.16, -.32, .06)), yaw=.30, nod=.14, curl=-.9, brow=.8, wide=.6),
    b32_sink=A.P(**b32_lie, hands=two((-.10, .34, .06), (-.16, -.32, .06)), yaw=.30, nod=.10, curl=.5, brow=.9, wide=.5),
    b32_try=A.P(**b32_lie, hands=two((-.10, .34, .06), (.02, -.34, .36)), yaw=.05, nod=.34, curl=-.3, brow=.9, wide=1.1),
    b32_drop=A.P(**b32_lie, hands=two((-.10, .34, .06), (-.02, -.36, .20)), yaw=.05, nod=.30, curl=.4, brow=1.1, wide=1.1),
    b32_reach=A.P(**b32_lie, hands=two((-.10, .34, .06), (-.30, -.18, .80)), yaw=.0, nod=.36, curl=-.5, brow=.5, wide=1.3),
    b32_down=A.P(lean=.06, curl=-.15, nod=.72, yaw=-.95, brow=.3, wide=1.1),          # he runs upright and looks down at the one on the road
    # it hears him, looks along its own body, then up at him
    b32_hear=A.P(**b32_lie, hands=two((-.10, .34, .06), (-.26, -.18, .74)), yaw=.30, nod=.85, curl=.7, brow=1., wide=1.35),
    b32_see=A.P(**b32_lie, hands=two((-.10, .34, .06), (-.02, -.38, .22)), yaw=.16, nod=.52, lx=-.6, curl=.3, brow=1.2, wide=1.35),
    # the wind of him pulls it up: it sits and looks after him, up the hill
    b32_gust=A.P(**{**b32_lie, "lean": -1.15}, hands=two((-.24, .36, .06), (.10, -.24, .72)), yaw=.10, nod=.20, curl=.9, brow=1.2, wide=1.35),
    b32_after=A.P(**b32_sit, lean=-.22, tw=.45, curl=.2, yaw=1.15, nod=-.16, lx=.9, lz=.4, hands=two((.10, .42, .52), (-.34, -.26, .05)), brow=1.2, wide=1.3),
    b32_after2=A.P(**b32_sit, lean=-.14, tw=.50, curl=-.2, yaw=1.20, nod=-.26, lx=.9, lz=.6, hands=two((.12, .52, .74), (-.34, -.26, .05)), brow=.6, wide=1.2))
SHOTS = [
    sh(sec(491.3), "old", "tunnel", b32_ride("Y", ((-2.0, .80, 1.62), (6., -.5, 1.75), 32), ((-5.4, .75, .62), (6., -.25, 3.62), 42), "he runs out and gets small, and the old enemy stands there, whole"), dict(Y=go(5., 13.2, 4.6, -.1, "b8_drive")), **HOT, gait=dict(Y="run"), fx=[dict(k="storm", n=460, at=(28.2, 0, 0), box=(9.6, 5, 8)), *b32_water([q for q in b32_steps(5., 13.2, 4.6, -.1) if q[1] > 18.3 and q[0] < 2.9], .75, 50, False)], blur=.3),
    sh(sec(494.3), "stride", "hill", b32_ride("Y", ((.95, -1.42, .42), (.02, 0, .40), 42), ((.15, -1.50, .20), (.06, 0, .42), 42), "the feet that once fell here know the way", hand=.4), dict(Y=go(5., -19., 4.2, 0, "b8_drive")), look="hillrain", **HOT, gait=dict(Y="run"), fx=[hillrain(n=300), *b32_water(b32_steps(5., -19., 4.2)[:10], .62, 54)], blur=.4),
    sh(sec(497), "breath", "hill", b32_ride("Y", ((2.10, -1.25, 1.10), (.02, 0, 1.40), 50), ((1.85, -1.10, 1.12), (.05, 0, 1.48), 54), "his breath is calm, that is the difference", hand=.3), dict(Y=b32_lungs(5., -15., 3.1)), look="hillrain", **HOT, gait=dict(Y="run"), eyes=dict(Y=[(1.75, b32_LAMP)]), fx=[hillrain(n=240), *[breath(every=2 * b32_BEAT, size=.65) | dict(t=round(.06 + .27 * i, 3), seed=i) for i in range(3)]], blur=.3),
    sh(sec(500), "memory", "hill", hold(*LAMPCAM, "exactly the first picture of the lamp: we have been here"), dict(P=[(-1, "b32_sink", *ONBACK), (.05, "b32_heave", *ONBACK, .40), (.50, "b32_sink", *ONBACK, .40), (.95, "b32_try", *ONBACK, .40), (1.35, "b32_drop", *ONBACK, .30), (1.70, "b32_reach", *ONBACK, .60), (2.5, "e_finger", *ONBACK, .50)]), look="hillrain", feet=dict(P=("new", "new")), belt=dict(P=0), noblob=1, noant=1, ghost=dict(P=[(0, 0), (.7, .80)]), aura=dict(P=.15), fx=[hillrain(), breath("P", every=.9, size=.7)]),
    sh(sec(503.2), "both", "hill", push(up(-.70, -3.35, .70), up(-.45, .35, 1.16), 33, "for one breath both of them are here and look at each other", to=(up(-.35, -2.45, .72), up(-.12, .45, .98), 33)), dict(P=[(-1, "e_finger", *ONBACK), (.20, "b32_hear", *ONBACK, .35), (.75, "b32_see", *ONBACK, .45)], Y=go(4., -5.80, 4.2, .92, "b32_down")), look="hillrain", **HOT, noant=1, gait=dict(Y="run"), slow=[b32_SLOW], ghost=dict(P=.80), aura=dict(P=.15), eyes=dict(Y=[(.35, b32_HEAD)]), fx=[hillrain(n=420, who="Y", slow=[b32_SLOW]), breath("P", every=1.6, size=.7), *[dict(k="lift", t=t, at=up(x, y), size=.55, dur=2.6, n=54, seed=i) for i, (t, x, y) in enumerate(b32_steps(4.2, -5.80, 4.2, .92,slow=b32_SLOW)) if t > .3], dict(k="motes", n=40)], shadowres=.7),
    sh(sec(507.4), "swing", "hill", push(*LAMPCAM, "the same picture lets him go, then only the lamp still knows that he was here", to=((-1.35, -3.0, 1.30), (-.50, .6, 2.10), 37), t=(.40, 1.), hand=0), dict(P=[(-1, "b32_see", *ONBACK), (.12, "b32_gust", *ONBACK, .40), (.55, "b32_after", -.40, 0, 228, .60), (1.25, "b32_after2", -.40, 0, 228, .60)], Y=go(4., -.10, 4.8, .92, "b8_proud")), look="hillrain", **HOT, noant=1, noblob=1, gait=dict(Y="run"), ghost=dict(P=[(0, .80), (1.45, .80), (2.15, 0)]), scale=dict(P=[(2.08, 1.), (2.18, .02)]), aura=dict(P=.15), fx=[hillrain(),*b32_water(b32_steps(4., -.10, 4.8, .92)[:6], .8, 60)], blur=.3),
]
