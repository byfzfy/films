"""Part b26: the scenes press, ran, her1, her2, herface. Everything in ../shots.py can be used here as it is. New names begin with b26_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b26_EYES = (-6., -.1, 1.65)      # his eyes on the road: her1 and her2 look out of them
def b26_along(c, t):
    """goes up the hill beside him, then the camera gets slower and he runs out of the picture"""
    x = c["where"]("Y", t)[0]; b = max(0., t - 2.9); cx = x - .95 * b * b; e = min(1., max(0., (t - .5) / 1.4)); e = e * e * (3 - 2 * e)
    return Vector(up(cx + .75 + .35 * e, -3.0 - .55 * e, .85 + .15 * e)), Vector(up(cx + .22 + .10 * e, .05, .74 + .30 * e)), 36., 0.
def b26_search(c, t):
    """his look goes from the road in front of his feet up to the top, and finds nobody"""
    e = min(1., max(0., (t - .10) / 1.35)); e = e * e * (3 - 2 * e); a, b = Vector(up(-1.6, -.75, .35)), Vector(up(4., .1, 1.75)); q = a.lerp(b, e); q.y += .9 * math.sin(PI * e); return Vector(up(*b26_EYES)), q, 32., 0.
POSES = dict(
    b26_thumb=P_(**{**b16_KNE, "lean": .64}, nod=.12, hands=two((.17, .27, .30), (.325, .02, .335))),
    b26_press=P_(**{**b16_KNE, "lean": .72, "hip": (-.03, 0, .49)}, nod=.18, hands=two((.17, .26, .29), (.335, .055, .285))),
    b26_off=P_(**{**b16_KNE, "lean": .48, "curl": .5, "brow": .3}, nod=.10, hands=two((.24, .30, .50), (.40, -.10, .52))),
    b26_rise=P_(hip=(-.02, 0, .87), lean=.16, curl=.5, nod=.34, brow=.4, hands=two((.16, .24, .88), (.10, -.24, .86)), feet=two((.16, .10, 0), (-.12, -.11, 0))),
    b26_lift=P_(hip=(-.05, -.03, .885), lean=.10, curl=.4, nod=.40, brow=.3, hands=two((.20, .28, .98), (.04, -.28, .94)), feet=two((.20, .10, .20), (-.08, -.10, 0)), toe=(-.2, 0)),
    b26_calm=P_(lean=.04, curl=-.3, nod=-.02, brow=.08, wide=.85))
SHOTS = [
    sh(word("s44", "From", -.1), "press", "hill", push(up(-.66, .30, .36), up(-1.41, .10, .14), 74, "the same thumb on the same tape, on the day it mattered", to=(up(-.30, .42, .54), up(-1.44, .05, .54), 31), t=(.50, 1.)),
       dict(Y=[(-1, "b26_thumb", *b16_K), (.12, "b26_press", *b16_K, .22), (.55, "b26_thumb", *b16_K, .20), (.82, "b26_press", *b16_K, .20), (1.35, "b26_off", *b16_K, .45)]), look="hillrain", feet=WORN, noant=1, noblob=1, eyes=dict(Y=[(0, up(-1.40, .11, .05))]),
       size=dict(tape3=1.40, tape4=1.32), hold=dict(rag7=b16_foot(-1.48, .11, 0), tape3=[(0, ("rag7", b16_band(.060, .10)))], tape4=[(0, ("rag7", b16_band(.098, -.10)))]), fx=[hillrain(n=130)], focus=up(-1.42, .11, .14), fstop=4.),
    sh(word("s44", "ran", -.2), "ran", "hill", dict(move="travel", why="we get up with him and run beside him, until he is faster than we are", fn=b26_along, hand=.3),
       dict(Y=[(-1, "b26_off", *b16_K), (.02, "b16_push", *b16_K, .24), (.28, "b26_rise", *b16_K, .24), (.52, "b26_lift", *b16_K, .18), (.76, "b8_drive", *b16_K, .13), (.92, "b8_drive", 15., 0, 0, 4.7)]), look="hillrain", gait=dict(Y="run"), feet=WORN, noant=1,
       eyes=dict(Y=[(0, None), (.80, up(30., 0., 2.))]), hit=[.86], hitk=.2, fx=[hillrain(n=300), dict(k="splash", t=.86, at=up(-1.60, .10), size=.40), breath(every=.7)], blur=.3),
    sh(word("s45", None, -.2), "her1", "hill", dict(move="pan", why="through his eyes: he looks for her all the way up, morning after morning", fn=b26_search, hand=.6), dict(), look=("hillfog", "hillwind", .5, 1.5), fx=[dict(k="leaves", t=.7, n=70, at=up(-1.5, 0, 0), box=(5, 2.4, 3.2))]),
    sh(word("s45", "And", -.1), "her2", "hill", push(up(*b26_EYES), up(4., .1, 1.75), 32, "through his eyes she comes back, and we finally watch her", to=(up(-5.75, -.1, 1.62), up(4., .75, 1.35)), t=(.10, .75)),
       dict(R=[(-1.20, "b8_proud", -10.88, 1.25, 0), (-1.17, "e_handup", 6.48, .85, 0, 4.34)]), look="hillclear", gait=dict(R="run"), fx=[breath("R", every=.8)]),
    sh(word("s45", "Nobody", -.1), "herface", "hill", ride("R", (1.65, -1.50, 1.46), (.06, 0, 1.40), 44, "what he never looked at: a calm face", to=((1.60, -1.05, 1.50), (.06, 0, 1.44))), dict(R=go(6., -4., 3.4, 0, "b26_calm")), look="hillclear", gait=dict(R="run"),
       eyes=dict(R=[(0, up(60., -2., 1.))]), smile=dict(R=.35), fx=[breath("R", every=.8)]),
]
