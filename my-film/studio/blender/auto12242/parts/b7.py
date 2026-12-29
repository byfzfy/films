"""Part b7: the scenes puddle, side, orbit, shoulder. Everything in ../shots.py can be used here as it is. New names begin with b7_ . See studio/tools/parts.py."""
import math
import motion
from storykit import P, PO, sym
from cinema import *
POSES = dict(b7_fly=P_(lean=.12, curl=-.15, nod=-.08, brow=-.08))                # full speed with an open chest: fast, and it costs him nothing
def b7_run(T, X): return [(k[0], "b7_fly", *k[2:]) for k in run(T, X)]           # the feet are worked out by run(), then the body gets its own pose
def b7_wet(t, x, size=.6, y=-1.2, **k): return {**dict(k="splash", t=round(t, 3), at=(x, y, 0), size=size, n=40, col="#ffe2a6", crown="#a8742c"), **k}   # gold in the water, but dark enough to look through
b7_HOT = {**GO, "shine": dict(Y=1.5)}
b7_HIT = H("orbit", 35.44)                                                       # the strong hit of the song inside the orbit
b7_SLOW = [(round(b7_HIT - .54, 3), round(b7_HIT, 3), round(1 - (b7_HIT - 2 * B) / .54, 3))]   # the fifth step lands exactly on it
b7_LAND = [B / 2 * i for i in range(4)] + [b7_HIT + B / 2 * i for i in range(3)]
def b7_over(c, t):
    """close behind his shoulder. The camera falls back a little while the lens gets longer: he stays the same size, the hill behind him grows"""
    e = ss(t / c["dur"]); L = mix(23, 37, e); d = 1.50 * L / 23; x, y, z, k = c["where"]("Y", t)
    p = Vector((x - d, y - mix(.40, .40, e), mix(1.50, 1.42, e))); return p, p + Vector((10, 0, mix(1.55, 1.75, e))), L, mix(.03, 0, e)
SHOTS = [
    sh(AT, "puddle", "road", push((5.00, -2.75, .24), (4.30, -1.22, .30), 34, "the picture of Day 20 again, with another man in the shoes", by=.08), Y(*b7_run(.05, 4.25)), **b7_HOT, slow=[(.08, .52, .22)], hit=[.05], hitk=.6, blur=.4,
       fx=[rain(n=160, slow=[(.08, .52, .22)]), b7_wet(.04, 4.32, .66, y=-1.25, n=0, dur=2.6, lean=(.2, -.35), crown="#7d5522"), b7_wet(.05, 4.32, .52, y=-1.25, n=60, dur=1.2, lean=(.1, -.15), col="#ffbe48", crown="#3a2c1c"), b7_wet(.19, 4.36, .58, y=-1.22, n=70, dur=1.2, seed=5, lean=(-.1, .05), col="#ffcc66", crown="#3a2c1c"), dict(k="ring", t=.05, at=(4.3, -1.25, 0), size=.9, flat=1, dur=.7, col="#ffce62")]),
    sh(AT, "side", "road", track("Y", "close enough to feel how easily he flies", off=(.15, -3.25, -.55), h=1.12, lens=31, lead=.15, lag=.06), Y(*b7_run(0., 10.7)), **b7_HOT, blur=.5,
       fx=[rain(n=180), dict(k="trail", who="Y", t=0), b7_wet(0, 10.7), b7_wet(B / 2, 11.94, seed=3)]),
    sh(AT, "orbit", "road", orbit("Y", "we go around him because nothing can stop him now", 70, -58, r=2.75, h=1.05, z=(-.60, -.10), lens=25, ease=(.25, .3)), Y(*b7_run(0., -11.0)), **b7_HOT, slow=b7_SLOW, hit=[b7_HIT], hitk=.6, blur=.4,
       fx=[rain(n=200, slow=b7_SLOW), rain(n=620, at=(-5.5, -1.2, 0), box=(7., 1.25, 3.4), seed=8, slow=b7_SLOW), dict(k="trail", who="Y", t=0), *[b7_wet(t, -11 + 1.242 * i, .85 if i == 4 else .55, seed=i) for i, t in enumerate(b7_LAND)], dict(k="ring", t=b7_HIT, at=(-11 + 1.242 * 4, -1.2, 0), size=1.1, flat=1, dur=.5, col="#ffce62")]),
    sh(AT, "shoulder", "road", dict(move="dollyzoom", why="over his shoulder the old enemy appears and grows: the hill", fn=b7_over, hand=.3), Y(*b7_run(0., 1.0)), **b7_HOT, blur=.3, look=("roadrain", "hilldark", -.35, 4.0),   # the sky clears toward the night of the hill, so the hill stands out
       fx=[rain(n=170), dict(k="trail", who="Y", t=0, a=.3), *[b7_wet(B / 2 * i, 1 + 1.242 * i, .5, seed=i) for i in range(8)]]),
]
