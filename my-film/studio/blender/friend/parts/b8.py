"""Part b8: the scenes look, myshoulder, again. Everything in ../shots.py can be used here as it is. New names begin with b8_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# ---- the same two rhythms as in the first scenes: Patience slow and even, Motivation quick. (second he sets off, how long the way takes)
b8_SLOW, b8_QUICK = (-.75, 3.20), (-.50, 2.75)
def b8_way(nm, x, y, w): return [(w[0] - .1, nm, x, round(y - V * w[0], 4), -90), (w[0], nm, x, round(y - V * (w[0] + w[1]), 4), -90, w[1])]
def b8_play(nm, w, f, dur):
    """f(second of the scene) -> pose, laid under the walk w so that second 0 is the first picture"""
    o = 12 - w[0] - w[1] + .1
    MINE[nm] = ("loop", 12., [(0, f(-.6), "l")] + [(round(o + i / 30, 4), f(i / 30), "l") for i in range(-18, int(dur * 30) + 8)] + [(12., f(-.6), "l")])
def b8_keys(K, t):
    """K = [(second, pose, ease), ...]"""
    if t <= K[0][0]: return dict(K[0][1])
    for a, b in zip(K, K[1:]):
        if t < b[0]: return A.mixp(a[1], b[1], A.EASE[b[2]]((t - a[0]) / (b[0] - a[0])))
    return dict(K[-1][1])
def b8_plus(p, hz=0., L=(0, 0, 0), R=(0, 0, 0), **k):
    """small movement on top of a pose"""
    q = dict(p, **{n: p[n] + v for n, v in k.items()}); q["hip"] = (p["hip"][0], p["hip"][1], p["hip"][2] + hz); q["hands"] = [tuple(a + b for a, b in zip(h, d)) for h, d in zip(p["hands"], (L, R))]; return q
def b8_ap(t): return math.cos(2 * math.pi * (t - .115) / .993)      # Patience: right arm forward with the left leg, the left arm the other way
def b8_am(t): return -math.cos(2 * math.pi * (t - .25) / .843)       # Motivation: his free left arm forward with the right leg
b8_G = (.24, -.20, 1.22)      # Motivation's hand on the umbrella (um= places it)

# ---- look. Patience lifts his head and reaches up to the cloth with the grey hand: it really is over him. Then he turns to his friend, and the hand sinks
b8_off = A.P(lean=.03, curl=.15, hands=two((.05, .19, .77), (.05, -.19, .77)))
b8_up = A.P(hip=(-.02, 0, .930), lean=-.13, curl=-.45, nod=-.40, hands=two((.02, .20, .78), (.20, -.20, 1.76)), el=[A.elbow((.02, .20, .78)), (.35, .25, -.85)])
b8_him = A.P(hip=(0, .02, .920), lean=.02, curl=.0, side=.08, tilt=.12, hands=two((.05, .20, .77), (.12, -.19, .84)))
b8_mid = A.P(hip=(-.01, 0, .925), lean=-.05, curl=-.15, nod=-.20, hands=two((.03, .20, .78), (.42, -.24, 1.22)))      # the hand goes round in front of him, not through his face
b8_mid2 = A.P(hip=(-.01, .01, .925), lean=-.05, curl=-.2, nod=-.16, side=.04, tilt=.06, hands=two((.03, .20, .78), (.42, -.24, 1.26)))
def b8_f_look(t):
    a = b8_ap(t); free = 1 - ss(t / .3); return b8_plus(b8_keys([(.0, b8_off, "s"), (.20, b8_mid, "i"), (.44, b8_up, "o"), (.66, b8_up, "l"), (.86, b8_mid2, "i"), (1.14, b8_him, "o")], t), L=(-.10 * a, 0, .02 * abs(a)), R=(.10 * a * free, 0, .015 * math.sin(t * 6)))
# Motivation keeps his eyes on the way. One nod with the whole back: yes
b8_bear = A.P(lean=.03, curl=.1, hands=two((.05, .20, .76), b8_G))
b8_lift = A.P(lean=-.04, curl=-.2, nod=-.14, hands=two((.04, .21, .76), b8_G))
b8_yes = A.P(hip=(0, 0, .910), lean=.13, curl=.5, nod=.48, hands=two((.08, .20, .78), b8_G))
b8_proud = A.P(lean=-.03, curl=-.25, nod=-.04, hands=two((.04, .20, .76), b8_G))
def b8_f_nod(t): a = b8_am(t); return b8_plus(b8_keys([(.40, b8_bear, "s"), (.60, b8_lift, "s"), (.84, b8_yes, "s"), (.92, b8_yes, "l"), (1.22, b8_proud, "s")], t), L=(.12 * a, 0, .03 * abs(a)))

# ---- myshoulder. The same flinch as his friend had, the same push of the umbrella away from himself, then the wind takes hold of the cloth
b8_down = A.P(lean=.06, curl=.3, hands=two((.04, .21, .75), b8_G))
b8_cold = A.P(hip=(0, -.02, .900), lean=.12, curl=1.0, side=-.07, tilt=-.10, nod=.14, hands=two((.10, .23, .82), b8_G))
b8_more = A.P(hip=(0, -.02, .920), lean=.04, curl=.05, side=-.09, tilt=-.12, nod=-.08, hands=two((.03, .22, .75), b8_G))
b8_wind = A.P(hip=(-.02, -.03, .900), lean=.08, curl=.3, side=-.04, tilt=-.12, nod=-.12, hands=two((.02, .25, .80), b8_G))
def b8_f_cold(t): a = b8_am(t); return b8_plus(b8_keys([(.12, b8_down, "s"), (.34, b8_cold, "o"), (.52, b8_cold, "l"), (.90, b8_more, "s"), (1.30, b8_wind, "s")], t), L=(.07 * a, 0, .02 * abs(a)), side=.012 * math.sin(t * 40) * ss((t - .28) / .1) * (1 - ss((t - .52) / .15)))

# ---- again. The poses of the first picture, left and right exchanged: a braced moment, torn away on the beat (.45), and he gets it as far as the first picture shows it
b8_brace = A.P(hip=(-.02, .01, .880), lean=.10, curl=.4, side=.03, hands=two((.06, .23, .82), b8_G))
b8_far = A.P(hip=(.04, -.02, .885), lean=.16, side=-.19, tilt=-.20, nod=-.14, hands=two((-.10, .36, 1.14), b8_G))
b8_torn = A.P(hip=(.02, .02, .895), lean=.12, side=-.05, tilt=-.14, nod=-.10, hands=two((-.06, .25, .94), b8_G))
def b8_f_again(t): w = ss((t - .3) / .15); return b8_plus(b8_keys([(0, b8_wind, "s"), (.17, b8_brace, "s"), (.45, b8_far, "i"), (.56, b8_far, "l"), (.90, b8_torn, "s")], t), L=(0, 0, .03 * math.sin(t * 19) * w), side=.02 * math.sin(t * 17) * w)
# and this time it is Patience who laughs, in his own small way
b8_ha = A.P(hip=(-.03, -.02, .895), lean=-.13, curl=-.2, nod=-.36, side=-.06, tilt=-.08, hands=two((.20, .10, 1.02), (.10, -.30, 1.04)))
def b8_f_ha(t):
    a, w = b8_ap(t), ss((t - .22) / .28); h = abs(math.sin(math.pi * t / .24)) * w; return b8_plus(A.mixp(b8_off, b8_ha, w), hz=-.014 * h, L=(-.10 * a * (1 - w), 0, .03 * h), R=(.10 * a * (1 - w), 0, .05 * h), curl=.28 * h, lean=.04 * h, nod=.06 * h)
def b8_f_off(t): a = b8_ap(t); return b8_plus(b8_off, L=(-.10 * a, 0, .02 * abs(a)), R=(.10 * a, 0, .02 * abs(a)))
b8_ready = [b8_play(*b8_q) for b8_q in (("b8_look", b8_SLOW, b8_f_look, 1.35), ("b8_nod", b8_QUICK, b8_f_nod, 1.35), ("b8_off_", b8_SLOW, b8_f_off, 1.35), ("b8_cold_", b8_QUICK, b8_f_cold, 1.35), ("b8_ha_", b8_SLOW, b8_f_ha, .9), ("b8_again", b8_QUICK, b8_f_again, .9))]

SHOTS = [
    sh(bar(18), "look", "morning", along("closer: he cannot believe that it covers him", (-.03, -3.05, 1.42), (-.03, 0., 1.42), 37, to=((-.01, -2.65, 1.44), (-.01, 0., 1.44)), _n="push"), dict(P=b8_way("b8_look", PX, 10.79, b8_SLOW), M=b8_way("b8_nod", MX - .02, 10.75, b8_QUICK)),
       um=umM(UM), wash=dict(P=1.1, M=.05), run=dict(M=1.), street=st(.12, .15, yel=.5), rain=dict(n=360, slant=-.10), eyes=dict(P=[(0, (-.2, 9.2, 2.6)), (.66, "M")])),
    sh(beat(75), "myshoulder", "morning", SIDE("the mirror of his picture: now the other shoulder pays", 1), dict(P=b8_way("b8_off_", PX, 9.24, b8_SLOW), M=b8_way("b8_cold_", MX, 9.20, b8_QUICK)),
       um=umM([(.50, -.31, -.15, 1.20, -.24, .0), (.90, -.37, -.15, 1.22, -.40, .0), (1.35, -.35, -.16, 1.26, -.33, .0)], gust=[(.9, 0.), (1.35, .35)]), wash=dict(P=1.1, M=.05), run=dict(M=1.5), street=st(.12, .15, yel=.6), rain=dict(n=400, slant=[(.9, -.12), (1.35, -.3)]), eyes=dict(P=[(0, "M")])),
    sh(beat(78), "again", "morning", along("the first picture of the film again with exchanged roles", *FRONT, hand=.4), dict(P=b8_way("b8_ha_", PX + .02, 18.18, b8_SLOW), M=b8_way("b8_again", MX + .02, 18.035, b8_QUICK)),
       um=umM([(0, -.33, -.15, 1.26, -.30, .0), (.16, -.31, -.16, 1.25, -.22, .02), (.45, -.48, -.30, 1.58, -.76, .15), (.56, -.46, -.30, 1.57, -.74, .15), (.90, -.37, -.27, 1.52, -.58, .12)], gust=[(0, .3), (.16, .4), (.42, 1.)]), wash=dict(P=1.1, M=.05), run=dict(M=1.6), street=st(.12, .15, yel=.5), rain=dict(n=520, slant=[(0, -.3), (.3, -.55)]),
       eyes=dict(P=[(0, "M")], M=[(0, (.3, 10., 1.6)), (.12, (-.8, 16., 2.2))]), hit=[.45], hitk=.4),
]
