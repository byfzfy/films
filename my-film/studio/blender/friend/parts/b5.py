"""Part b5: the scenes around, grey. Everything in ../shots.py can be used here as it is. New names begin with b5_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
def b5_keys(K, t):
    if t <= K[0][0]: return dict(K[0][1])
    for a, b in zip(K, K[1:]):
        if t < b[0]: return A.mixp(a[1], b[1], A.EASE[b[2]]((t - a[0]) / (b[0] - a[0])))
    return dict(K[-1][1])
def b5_still(nm, f, dur):
    """f(second after its key) -> pose of somebody who stands"""
    MINE[nm] = ("loop", 12., [(i / 30, f(i / 30), "l") for i in range(int(dur * 30) + 8)] + [(11.4, f(-.6), "l"), (12., f(0.), "l")])
def b5_round(why, frm, to, r, h, z, lens, t=(0., 1.), ease=(.3, .5), hand=.1):
    """a circle round Patience that also comes nearer: r, h, z = (start, end)"""
    def f(c, tr):
        e = glide((tr / c["dur"] - t[0]) / (t[1] - t[0]), *ease); a = math.radians(mix(frm, to, e)); p = Vector((DP[0], DP[1], mix(*h, e))); return p + Vector((math.sin(a), -math.cos(a), 0)) * mix(*r, e) + Vector((0, 0, mix(*z, e))), p, lens, 0.
    return _mv("orbit", why, f, hand=hand)

# ---- around. The last breath goes out of him, the head goes first, the chest after it, then two steps on the spot. The hand slips off the handle and falls
b5_FT = two((.10, .10, 0), (-.10, -.10, 0))
b5_sink = A.P(hip=(-.01, 0, .890), lean=.11, curl=1.15, nod=.36, hands=two((.10, .18, .76), (.34, -.27, .97)), feet=b5_FT)
b5_half = A.P(hip=(0, 0, .900), lean=.05, curl=.75, nod=.22, tw=-.22, hands=two((-.05, .22, .79), (-.02, -.25, .80)))      # the hands stay at his sides
b5_seen = A.P(hip=(-.01, 0, .920), lean=.0, curl=.15, nod=.10, hands=two((-.02, .23, .79), (.0, -.24, .79)))
b5_heavy = A.P(hip=(-.01, 0, .908), lean=.05, curl=.55, nod=.18, hands=two((.05, .21, .77), (.05, -.21, .77)))
b5_from = A.P(hip=(0, 0, .900), lean=.10, curl=.9, nod=.30, hands=two((.10, .18, .78), (.36, -.28, .98)), feet=b5_FT)      # as he stands at the end of handle
def b5_f_out(t): return b5_keys([(0, b5_from, "s"), (.20, b5_sink, "s")], t)
def b5_f_half(t): return dict(b5_half)
def b5_f_see(t): return b5_keys([(0, b5_half, "s"), (.34, b5_seen, "s"), (.70, b5_heavy, "s")], t)

# ---- grey. He only breathes: in, and then the shoulders sink. The arm with the umbrella gets heavy and comes up again
b5_G = (.52, .14, 1.44)
b5_give = A.P(hip=(.03, 0, .915), lean=.15, curl=.05, hands=two(b5_G, (.06, -.20, .79)), feet=two((.16, .10, 0), (-.18, -.10, 0)), toe=(0, .25))
b5_in = A.Q(b5_give, hip=(.03, 0, .921), lean=.12, curl=-.25, hands=two(b5_G, (.05, -.21, .81)))
b5_out = A.Q(b5_give, hip=(.02, 0, .903), lean=.17, curl=.60, nod=.05, hands=two(b5_G, (.08, -.19, .77)))
def b5_f_give(t): return b5_keys([(0, b5_give, "s"), (.62, b5_in, "s"), (1.35, b5_out, "s"), (1.85, b5_give, "s")], t)
b5_ready = [b5_still(*b5_q) for b5_q in (("b5_out", b5_f_out, .9), ("b5_turn", b5_f_half, .9), ("b5_see", b5_f_see, .9), ("b5_give", b5_f_give, 1.8))]

SHOTS = [
    sh(beat(46), "around", "porch", push((.62, -.75, 1.22), (2.25, 0., 1.78), 34, "from the place of the one who waits: at last he turns around", by=.08), dict(M=[(0, "b5_out", *DM, 0), (.12, "b5_turn", *DM, -82, .38), (.50, "b5_see", *DM, -178, .46)]), wash=dict(P=1.1), street=dict(blue=1., gut=1., pool=.8, front=0.), rain=dict(n=560, slant=.10),
       cling=dict(M=[(-1., .27, "R", (2.640, -.25, 1.452))]), eyes=dict(M=[(0, (2.64, -.25, 1.35)), (.13, (3.0, -.9, 1.5)), (.30, (2.2, -1.5, 1.5)), (.48, (1.2, -1.4, 1.5)), (.62, (.05, 0., 1.5))])),
    sh(bestdrop(), "grey", "porch", without=("rail",), cam=b5_round("round him, from the friend he knew to the half he never looked at", 150, 36, (2.05, 1.80), (1.08, 1.02), (.22, .10), 26, t=(0., .94)), act=dict(P=[(0, "b5_give", *DP, 0)]),
       um=umP([(0, .56, .14, 1.44, .34, 0.), (.65, .56, .14, 1.45, .33, 0.), (1.35, .56, .14, 1.415, .37, 0.), (1.8, .56, .14, 1.44, .34, 0.)]), wash=dict(P=1.1), run=dict(P=[(0, .7), (1.6, .4)]), street=dict(blue=1., gut=1., pool=1., front=0.), rain=dict(n=520, slant=.10), eyes=dict(P=[(0, (2.33, 0., 1.9))])),
]
