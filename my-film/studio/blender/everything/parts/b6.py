"""Part b6: the scenes slope, fall, lamp1, back. Everything in ../shots.py can be used here as it is. New names begin with b6_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b6_HEAD = (-.79, .96, HILL(0, 1.4) + 2.25)                    # the hanging head of the lamp
def b6_steps(t0, T, x0, x1, y=0.):
    """[(second, x, y), ...] of the landings of one run on the hill"""
    D = x1 - x0; v = D / T; N = max(1, round(D / max(.78, min(1.34, v * .335)))); L = D / N; w = D / (T - .32)
    return [(round(t0 + .15 + (j - .24) * L / w, 3), x0 + j * L, y + .055 * (1 if j % 2 == 0 else -1)) for j in range(1, N) if t0 + .15 + (j - .24) * L / w > 0]
def b6_water(S, size=.5, n=36): return [dict(k="spray", t=t, at=up(x, y), size=size, n=n, lean=(-.22, -.05), col="#cfe0ff", sheet="#a9c4f0", dur=.5, seed=i * 13) for i, (t, x, y) in enumerate(S)]
def b6_with(who, keys, why, hand=.35):
    """a path of the camera that counts from the ground under somebody: keys like travel()"""
    q = travel(keys, why)["fn"]
    def f(c, t): x, y, z, k = c["where"](who, t); o = Vector((x, y, z)); p, a, l, r = q(c, t); return o + p, o + a, l, r
    return dict(move="travel", why=why, fn=f, hand=hand)
b6_gr = two((1.06, .30, .04), _GR)
POSES = dict(
    b6_bent=P_(hip=(-.05, 0, .86), lean=.36, curl=.6, nod=-.02, hands=sym(.16, .20, .80), brow=1., wide=1.),
    # he runs out of breath: hands on the knees, back up and down, then on
    b6_knees=P_(hip=(-.14, 0, .76), lean=.82, curl=.7, nod=-.06, hands=two((.20, .15, .50), (.24, -.15, .50)), feet=A.STEP, brow=1.3, wide=.7),
    b6_knees2=P_(hip=(-.14, 0, .79), lean=.66, curl=.4, nod=-.30, hands=two((.20, .15, .51), (.24, -.15, .51)), feet=A.STEP, brow=1.2, wide=1.2),
    b6_heavy=P_(hip=(-.10, .02, .80), lean=.52, curl=.9, side=.07, nod=-.10, hands=two((.24, .22, .60), (.08, -.24, .62)), brow=1.3, wide=.9),
    # on the ground
    b6_bounce=Q(A.DOWN, hip=(.58, 0, .19), curl=-.5, nod=.05, yaw=-.70, feet=two((-.18, .10, .24), (-.20, -.10, .30)), hands=b6_gr, brow=1.4, wide=.5),
    b6_heave=Q(A.DOWN, hip=(.61, 0, .165), nod=-.12, yaw=-1.15, curl=.1, hands=b6_gr, brow=1.2, wide=.7),
    b6_try=Q(A.DOWN, hip=(.56, 0, .15), lean=1.18, nod=-.50, yaw=-.35, curl=-.5, hands=two((.98, .30, .04), (1.00, -.30, .04)), brow=1.3, wide=1.4),
    b6_drop=Q(A.DOWN, hip=(.62, 0, .13), nod=.10, yaw=-.60, curl=.3, hands=b6_gr, brow=1.4, wide=.25),
    # on his back: big breath in, long breath out
    b6_in=P_(hip=(0, 0, .15), lean=-1.42, feet=_BK["feet"], hands=two((-.20, .43, .06), (-.24, -.41, .06)), yaw=.10, nod=-.15, curl=-.85, brow=1., wide=1.3),
    b6_out=P_(hip=(0, 0, .125), lean=-1.50, feet=_BK["feet"], hands=two((-.10, .35, .06), (-.16, -.33, .06)), yaw=.24, nod=.16, curl=.55, brow=.8, wide=.7))
SHOTS = [
    sh(sec(71.6), "slope", "hill", b6_with("Y", [(0, (1.0, -3.5, 1.45), (.35, 0, 1.12), 45), (.45, (.9, -3.4, 1.25), (.30, 0, 1.00), 44), (1., (.35, -3.5, .80), (.75, 0, 1.38), 33)], "the camera gets lower while the hill gets heavier"), dict(Y=[(-.80, "b6_bent", -10.6, 0, 0), (-.75, "b6_bent", -4.0, 0, 0, 3.05), (2.36, "b6_knees", -4.0, 0, 0, .24), (2.66, "b6_knees2", -4.0, 0, 0, .26), (2.94, "b6_heavy", -2.2, 0, 0, 2.25)]), look="hillrain", gait=dict(Y={1: "run", 4: "trudge"}), feet=NEW, belt=NOBELT, eyes=dict(Y=[(0, None), (2.6, b6_HEAD)]), fx=[hillrain(), dict(k="sweat", who="Y", t=0, dur=6), breath(every=.45, size=.6), *b6_water(b6_steps(-.75, 3.05, -10.6, -4.0))]),
    sh(word("s9", None, -.5), "fall", "hill", push((1.0, -4.5, HILL(1.0, 0) + .85), (-.55, 0, .98), 41, "we go down to the ground together with him", by=.14), dict(Y=[(-.6, "b6_heavy", -2.95, 0, 0), (-.5, "b6_heavy", *FALL, 1.7), (1.22, "b1_catch", *FALL, .15), (1.38, "b1_dive", *FALL, .22), (1.60, "b1_smash", *FALL, .10), (1.71, "b6_bounce", *FALL, .13), (1.86, "b6_drop", *FALL, .16), (2.20, "b1_down", *FALL, .50)]), look="hillrain", gait=dict(Y="trudge"), feet=NEW, belt=NOBELT, eyes=dict(Y=[(0, b6_HEAD), (1.2, None)]), hit=[1.64], hitk=.9, fx=[hillrain(), breath(every=.5, size=.6), dict(k="splash", t=1.64, at=up(.05, -.05), size=1.0), *b6_water([(1.64, .10, -.25), (1.66, -.35, -.10)], .9, 60)], blur=.3),
    sh(word("s9", "You", -.1), "lamp1", "hill", push(*LAMPCAM, "he believed it was over, but the hill has only begun", to=((-5.6, -12.5, 2.6), (1.4, 3., 4.0), 30), t=(.30, 1.)), dict(Y=[(-1, "b1_down", *FALL), (.10, "b6_heave", *FALL, .50), (.95, "b6_try", *FALL, .60), (2.25, "b6_drop", *FALL, .20), (2.75, "b6_heave", *FALL, .60), (3.8, "b1_spent", *FALL, .80), (5.2, "b6_heave", *FALL, .90)]), look="hillrain", feet=NEW, belt=NOBELT, noblob=1, eyes=dict(Y=[(0, None), (1.1, (30., 20., 26.)), (2.2, None)]), fx=[hillrain(n=340), breath(), dict(k="splash", t=2.40, at=up(.25, -.05), size=.35)]),
    sh(word("s10", None, -.2), "back", "hill", push((-.30, .22, 4.30), (-.30, .38, 0.), 45, "past the head of the lamp we look down at someone who can only breathe", by=.07), dict(Y=[(-1, "b6_out", *ONBACK), (-.1, "b6_in", *ONBACK, .30), (.24, "b6_out", *ONBACK, .32), (.60, "b6_in", *ONBACK, .36), (1.0, "b6_out", *ONBACK, .42), (1.48, "b6_in", *ONBACK, .50), (2.05, "b6_out", *ONBACK, .60)]), look="hillrain", feet=NEW, belt=NOBELT, noblob=1, noant=1, eyes=dict(Y=[(0, b6_HEAD)]), fx=[hillrain(n=200), breath(every=.8, size=.6)]),
]
