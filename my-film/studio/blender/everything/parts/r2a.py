"""Part r2a: the scenes lamp1, shut, past1. Everything in ../shots.py can be used here as it is. New names begin with r2a_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # the offer was not taken: the blanket sinks and his head with it, still holding it
    r2a_sink=P_(hip=(.0, 0, .87), lean=.14, curl=.8, nod=.30, tilt=-.10, hands=two((.10, .20, .80), (.34, -.12, .94)), feet=A.APART))
SHOTS = [
    sh(word("s9", "You", -.1), "lamp1", "hill", push(*LAMPCAM, "he believed it was over, but the hill has only begun", to=((-5.6, -12.5, 2.6), (1.4, 3., 4.0), 30), t=(.30, 1.)), dict(Y=[(-1, "b1_down", *FALL), (.10, "b6_heave", *FALL, .50), (.95, "b6_try", *FALL, .60), (2.25, "b6_drop", *FALL, .20), (2.75, "b6_heave", *FALL, .60), (3.8, "b1_spent", *FALL, .80), (4.95, "b6_try", *FALL, .50), (5.50, "r1c_sit", *ONBACK, .65), (6.25, "r1c_back", *ONBACK, .35), (6.55, "b6_out", *ONBACK, .35), (7.00, "b6_in", *ONBACK, .45), (7.50, "b6_out", *ONBACK, .45)]), look="hillrain", feet=NEW, belt=NOBELT, noblob=1, eyes=dict(Y=[(0, None), (1.1, (30., 20., 26.)), (2.2, None)]), fx=[hillrain(n=340), breath(), dict(k="splash", t=2.40, at=up(.25, -.05), size=.35)]),
    sh(sec(126.3), "shut", "stairs", push((5.5, -.95, 1.35), (2.6, 0, 1.18), 38, "he passes us, and we go to the door until nothing is left of the talk but wood", to=((3.68, -.28, 1.28), (2.93, -.255, 1.25), 48), t=(.42, .93)), dict(Y=[(-1, "stand", 2.40, -.25, 0), (.05, "e_scarfup", 2.40, -.25, 0, .32), (.65, "hunch", 6.25, .85, 12, 2.1)], S=[(-1, "b8_offer2", 1.25, -.42, 0), (.35, "b8_offer", 1.25, -.42, 0, .45), (.95, "e_blanketarm", 1.25, -.42, 6, .55), (1.50, "r2a_sink", 1.25, -.42, 6, .95)]), leaf=[(0, 1), (1.45, 1), (2.0, 0)], hit=[2.0], hitk=.4, blur=.3, feet=NEW, belt=dict(Y=1), smile=dict(S=[(0, .7), (.8, .6), (1.5, .1)]), hold=dict(blanket=[(0, ("S", "hangR", TR((-.10, 0, .02))))]), eyes=dict(S=[(0, "Y")]), fx=[breath(every=1.)]),
    sh(sec(157), "past1", "hill", hold(*LAMPCAM, "the camera waits for him to stop, and he does not"), dict(Y=go(6., -8.2, 2.9, 0, "b8_proud")), look="hillclear", gait=dict(Y="run"), feet=USED,
       eyes=dict(Y=[(1.5, (b10_KERB, -1.6, 1.0)), (3.75, None)]), smile=dict(Y=[(1.6, 0), (2.2, .7)]), size=dict(duck=1.35),
       hold=dict(duck=[(0, (b10_KERB, -1.62, .115, 175)), (.25, (b10_KERB - .16, -1.62, .115, 180), .24, .06), (.62, (b10_KERB, -1.62, .115, 170), .24, .06), (1.0, (b10_KERB, -1.62, .115, 150), .25), (2.55, (b10_KERB, -1.62, .115, 195), .22), (3.35, (b10_KERB + .05, -1.62, .115, 90), .26, .07), (3.80, (b10_KERB + .10, -1.62, .115, 15), .26, .05), (5.45, (b10_KERB + .10, -1.62, .115, 165), .35),
                      # nobody else comes: it hops after him, twice, and gives up too
                      (6.05, (b10_KERB + .10, -1.62, .115, 15), .28), (6.42, (b10_KERB + .30, -1.62, .115, 10), .26, .09), (6.80, (b10_KERB + .50, -1.62, .115, 10), .26, .09), (7.25, (b10_KERB + .50, -1.62, .115, 160), .32)]),
       later="another morning: this time he does not stop",
       fx=[breath(every=.9), dict(k="leaves", n=40, at=(-.3, -.6, .2), box=(4.5, 1.6, 3.2)), dict(k="leaves", n=34, at=(-.8, -2.2, 0), box=(2.4, .8, 2.6), seed=7),   # the light wind of lampd goes on, so the picture lives before he comes
                                  dict(k="leaves", t=2.75, n=26, at=(.3, .3, .1), box=(2.2, .9, 1.9)), dict(k="leaves", t=2.9, n=44, at=(.2, -.8, .2), box=(4.2, 1.4, 2.8)), dict(k="leaves", t=3.1, n=28, at=(-.8, -2.2, 0), box=(2.4, .8, 2.6), seed=7)]),
]
