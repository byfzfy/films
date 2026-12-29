"""Part r1i: the scenes stops, gives, wind, after. Everything in ../shots.py can be used here as it is. New names begin with r1i_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # stops: we see only her legs, so the run is still in them: weight on one leg, the other heel comes up, then she stands
    r1i_shift=P_(hip=(.0, .07, .875), lean=.10, side=.06, curl=.3, nod=.20, hands=two((.08, .22, .78), (.12, -.20, .79)), feet=two((.05, .13, 0), (-.10, -.13, .14)), toe=(0, .95)),
    r1i_shift2=P_(hip=(.01, -.07, .870), lean=.06, side=-.06, curl=.2, nod=.22, hands=two((.06, .20, .80), (.10, -.22, .78)), feet=two((-.08, .13, .14), (-.03, -.13, 0)), toe=(.95, 0)))
SHOTS = [
    sh(word("s26", None, -.6), "stops", "hill", push(up(-.72, .66, .34), up(-1.95, .32, .24), 34, "from his shoe we see the feet that never stop, stop", to=(up(-.98, .70, .30), up(-2.05, .38, .20), 34), t=(.30, 1.)),
       dict(Y=[(-1, "b15_touch", *b15_K), (.15, "b15_lift", *b15_K, .35), (.6, "b15_touch", *b15_K, .35), (1.35, "b15_up", *b15_K, .5)], R=[(-.7, "b8_proud", -8.3, .55, 0), (-.65, "b8_proud", -2.45, .55, 0, 1.65), (1.0, "b15_calm", *b15_R, .35), (1.50, "r1i_shift", *b15_R, .45), (2.15, "r1i_shift2", *b15_R, .50), (2.90, "b15_calm", *b15_R, .50)]),
       look="hillrain", gait=dict(R="run"), feet=dict(Y=("open", "used")), noant=1, focus=[(0, up(-1.42, .11, .08)), (.95, up(-1.42, .11, .08)), (1.5, up(-2.40, .55, .10))], fstop=4., blur=.3,
       fx=[hillrain(n=200), dict(k="splash", t=.35, at=up(-4.2, .55), size=.7), dict(k="splash", t=.68, at=up(-3.3, .55), size=.8), dict(k="splash", t=1.0, at=up(-2.35, .5), size=1.), *[dict(k="bead", t=1.2 + .42 * i, at=up(-2.28 - .05 * (i % 2), .80), high=.95, land=.35, fall=.35) for i in range(5)]]),
    sh(word("s26", "She", -.1), "gives", "hill", hold(up(-.64, 1.34, 1.17), up(-1.98, .22, 1.02), 37, "a hand comes down to him, and nothing else moves"),
       dict(Y=[(-1, "b15_up", *b15_K), (.10, "b15_reach", *b15_K, .45), (.80, "b15_got", *b15_K, .5)], R=[(-1, "b15_calm", *b15_R), (-.35, "b15_give", *b15_R, .75), (.80, "b15_calm", *b15_R, .60)]),
       look="hillrain", feet=dict(Y=("open", "used")), noant=1, noblob=1, size=dict(tape=1.6), hold=dict(tape=[(0, ("R", "R", TR((0, 0, -.07)))), (.64, ("Y", "R", TR((0, 0, -.07))), .12)]), lit=dict(tape=.03), eyes=dict(R=[(0, "Y")], Y=[(0, "R")]), smile=dict(R=.2), focus=up(-1.75, .3, .95), fstop=4, fx=[hillrain()]),
    sh(sec(238.8), "wind", "hill", push(up(-.30, .56, .42), up(-1.46, .04, .44), 31, "from his worried face down to the small thing that will hold", to=(up(-.62, .56, .40), up(-1.44, .07, .19), 38), t=(.12, .80)),
       dict(Y=[(-1, "b16_right", *b16_K), (.10, "b16_over", *b16_K, .22), (.32, "b16_left", *b16_K, .20), (.52, "b16_front", *b16_K, .20), (.72, "b16_right", *b16_K, .18), (.90, "b16_over", *b16_K, .20), (1.10, "b16_left", *b16_K, .18), (1.32, "b16_tear", *b16_K, .16), (1.62, "b16_thumb", *b16_K, .24), (1.95, "b16_thumb2", *b16_K, .22)]),
       look="hillrain", feet=dict(Y=[(0, ("open", "used")), (.36, ("worn", "used"))]), noant=1, noblob=1, eyes=dict(Y=[(0, up(-1.40, .11, .05))]), size=dict(tape=1.3, tape3=1.40, tape4=1.32),
       hold=dict(rag7=b16_foot(-1.48, .11, 0), tape3=[b16_AWAY, (.40, ("rag7", b16_band(.060, .10)))], tape4=[b16_AWAY, (1.02, ("rag7", b16_band(.098, -.10)))], tape=[(0, ("Y", "R", TR((0, 0, -.07)))), (1.60, ("Y", "L", TR((0, 0, -.07))), .16)]),
       fx=[hillrain(n=130)], focus=up(-1.42, .11, .12), fstop=4.),
    sh(sec(241.3), "after", "hill", travel([(0, up(-3.5, -2.5, 1.10), up(-.9, .1, 1.00), 34), (1, up(-3.5, -2.5, 1.10), up(.6, .1, 1.05), 38)], "we stay behind and only look after him: he has to be quick if he wants to say thank you", hand=.25),
       dict(Y=[(-1, "b16_thumb", *b16_K), (.0, "b16_see", *b16_K, .24), (.30, "b16_push", *b16_K, .18), (.46, "b8_drive", *b16_K, .14), (.56, "b8_drive", 7., 0, 0, 2.6)], R=go(4., 3.2, 3.8, .3, "b8_proud")), look="hillrain", feet=WORN, noant=1, blur=.3, eyes=dict(Y=[(0, "R")]), fx=[hillrain(), dict(k="splash", t=.62, at=up(-1.4, -.1), size=.22), dict(k="splash", t=.95, at=up(-.6, .1), size=.22)]),
]
