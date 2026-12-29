"""Part r1f: the scenes lampd, past1, nobird, lampknow. Everything in ../shots.py can be used here as it is. New names begin with r1f_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
SHOTS = [
    sh(sec(154.4), "lampd", "hill", hold(*LAMPCAM, "always the same picture, and now he looks up"),
       dict(Y=[(-1, "b10_lean", *b10_POLE), (.50, "b10_head", *b10_POLE, .75), (1.45, "b10_tall", *b10_POLE, .80)]), look="hillclear", feet=USED, eyes=dict(Y=[(0, None), (.55, (14, 2, 9))]), later="another morning, weeks after the windy one",
       fx=[breath(every=1.2), dict(k="leaves", n=26, at=(-.3, -.6, .2), box=(4.5, 1.6, 3.2)), dict(k="leaves", n=26, at=(-.8, -2.2, 0), box=(2.4, .8, 2.6), seed=7)]),      # some leaves near the camera: the only wind of a still morning
    sh(sec(157), "past1", "hill", hold(*LAMPCAM, "the camera waits for him to stop, and he does not"), dict(Y=go(6., -8.2, 2.9, 0, "b8_proud")), look="hillclear", gait=dict(Y="run"), feet=USED,
       eyes=dict(Y=[(1.5, (b10_KERB, -1.6, 1.0)), (3.75, None)]), smile=dict(Y=[(1.6, 0), (2.2, .7)]), size=dict(duck=1.35),
       hold=dict(duck=[(0, (b10_KERB, -1.62, .115, 175)), (1.0, (b10_KERB, -1.62, .115, 150), .25), (2.55, (b10_KERB, -1.62, .115, 195), .22), (3.35, (b10_KERB + .05, -1.62, .115, 90), .26, .07), (3.80, (b10_KERB + .10, -1.62, .115, 15), .26, .05), (5.45, (b10_KERB + .10, -1.62, .115, 165), .35),
                      # nobody else comes: it hops after him, twice, and gives up too
                      (6.05, (b10_KERB + .10, -1.62, .115, 15), .28), (6.42, (b10_KERB + .30, -1.62, .115, 10), .26, .09), (6.80, (b10_KERB + .50, -1.62, .115, 10), .26, .09), (7.25, (b10_KERB + .50, -1.62, .115, 160), .32)]),
       later="another morning: this time he does not stop",
       fx=[breath(every=.9), dict(k="leaves", t=2.75, n=26, at=(.3, .3, .1), box=(2.2, .9, 1.9)), dict(k="leaves", t=2.9, n=44, at=(.2, -.8, .2), box=(4.2, 1.4, 2.8)), dict(k="leaves", t=3.1, n=28, at=(-.8, -2.2, 0), box=(2.4, .8, 2.6), seed=7)]),
    sh(sec(164.2), "nobird", "hill", push(up(4.1, -3.7, 1.25), up(8.35, .1, 1.05), 52, "far above he notices that something is missing", by=.17),
       dict(Y=[(-.8, "b8_proud", 5.6, 0, 0), (-.7, "b8_proud", b11_X, 0, 0, 1.2), (.52, "b11_brake", b11_X, 0, 0, .22), (.95, "b11_back", b11_X, 0, 0, .50), (1.90, "b11_kerb", b11_X, 0, -105, .60), (2.95, "b11_other", b11_X, 0, -105, .50), (3.75, "b11_huh", b11_X, 0, -105, .45)]),
       later="the same run, further up the hill", look="hillclear", feet=USED, eyes=dict(Y=[(0, None), (1.95, up(7.9, -1.65, .1)), (2.85, None)]), fx=[breath(every=.8), dict(k="leaves", t=0, n=30, at=up(8, .5, .6), box=(5, 2, 1.6)), dict(k="dust", t=.55, at=up(8.15, -.1), size=.3)]),
    sh(word("s18", "The", -.2), "lampknow", "hill", hold(up(-2.0, -1.13, 3.0), (.75, .68, 2.75), 42, "the lamp is the only witness, so it gets the picture and we keep still"),
       dict(Y=[(-1, "b11_huh", b11_X, 0, -105), (1.05, "ready", b11_X, 0, 0, .45), (1.55, "b8_proud", 14.5, 0, 0, 2.6)]), look="hillclear", feet=USED, focus=(-.80, .95, 2.4), fstop=2.8,
       fx=[dict(k="leaves", t=0, n=36, at=(-.4, .8, 1.9), box=(2.4, .9, 1.6))]),
]
