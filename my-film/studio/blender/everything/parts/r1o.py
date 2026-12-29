"""Part r1o: the scenes press, ran, her1, her2, herface, mem1. Everything in ../shots.py can be used here as it is. New names begin with r1o_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
SHOTS = [
    sh(word("s44", "From", -.1), "press", "hill", push(up(-.66, .30, .36), up(-1.41, .10, .14), 74, "the same thumb on the same tape, on the day it mattered", to=(up(-.30, .42, .54), up(-1.44, .05, .54), 31), t=(.50, 1.)),
       dict(Y=[(-1, "b26_thumb", *b16_K), (.12, "b26_press", *b16_K, .22), (.55, "b26_thumb", *b16_K, .20), (.82, "b26_press", *b16_K, .20), (1.35, "b26_off", *b16_K, .45)]), look="hillrain", feet=WORN, noant=1, noblob=1, eyes=dict(Y=[(0, up(-1.40, .11, .05))]),
       size=dict(tape3=1.40, tape4=1.32), hold=dict(rag7=b16_foot(-1.48, .11, 0), tape3=[(0, ("rag7", b16_band(.060, .10)))], tape4=[(0, ("rag7", b16_band(.098, -.10)))]), fx=[hillrain(n=130)], focus=up(-1.42, .11, .14), fstop=4., blur=.3),
    sh(word("s44", "ran", -.2), "ran", "hill", dict(move="travel", why="we get up with him and run beside him, until he is faster than we are", fn=b26_along, hand=.3),
       dict(Y=[(-1, "b26_off", *b16_K), (.02, "b16_push", *b16_K, .24), (.28, "b26_rise", *b16_K, .24), (.52, "b26_lift", *b16_K, .18), (.76, "b8_drive", *b16_K, .13), (.92, "b8_drive", 15., 0, 0, 4.7)]), look="hillrain", gait=dict(Y="run"), feet=WORN, noant=1,
       eyes=dict(Y=[(0, None), (.80, up(30., 0., 2.))]), hit=[.86], hitk=.2, fx=[hillrain(n=300), dict(k="splash", t=.86, at=up(-1.60, .10), size=.40), breath(every=.7)], blur=.3),
    sh(word("s45", None, -.2), "her1", "hill", dict(move="pan", why="through his eyes: he looks for her all the way up, morning after morning", fn=b26_search, hand=.6), dict(), look=("hillfog", "hillwind", .5, 1.5), blur=.3, fx=[dict(k="leaves", t=.7, n=70, at=up(-1.5, 0, 0), box=(5, 2.4, 3.2))]),
    sh(word("s45", "And", -.1), "her2", "hill", push(up(*b26_EYES), up(4., .1, 1.75), 32, "through his eyes she comes back, and we finally watch her", to=(up(-5.75, -.1, 1.62), up(4., .75, 1.35)), t=(.10, .75)),
       dict(R=[(-1.20, "b8_proud", -10.88, 1.25, 0), (-1.17, "e_handup", 6.48, .85, 0, 4.34)]), look="hillclear", gait=dict(R="run"), blur=.3, fx=[breath("R", every=.8)]),
    sh(word("s45", "Nobody", -.1), "herface", "hill", ride("R", (1.65, -1.50, 1.46), (.06, 0, 1.40), 44, "what he never looked at: a calm face", to=((1.60, -1.05, 1.50), (.06, 0, 1.44))), dict(R=go(6., .75, 3.4, .95, "b26_calm")), look="hillclear", gait=dict(R="run"), blur=.3,
       eyes=dict(R=[(0, up(60., -2., 1.))]), smile=dict(R=.35), fx=[breath("R", every=.8)]),
    sh(sec(413.8), "mem1", "stairs", hold((.15, -2.30, 1.75), (-1.18, .25, 1.62), 38, "one step on the stairs, no longer"),
       dict(Y=[(-1, "b8_feel", -1.34, .30, 180), (.14, "b8_down", -1.06, .30, 180, .42)]), feet=NEW),
]
