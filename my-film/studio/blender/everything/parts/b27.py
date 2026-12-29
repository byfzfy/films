"""Part b27: the scenes mem1, mem2, mem3, withhim, away, close. Everything in ../shots.py can be used here as it is. New names begin with b27_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b27_SLOW = .5                   # the memory of the puddle runs at half speed: the same step as in "puddle", but now we have time to see it
b27_LOOSE = GRIP @ TR((.02, 0, -.05)) @ RY(.25)      # how the shoes hang at the end of "snow"
POSES = dict(
    # the hand closes, the shoes come up over the rim and to the chest
    b27_snap=P_(hip=(-.02, 0, .865), lean=.13, curl=.7, nod=.46, brow=.9, wide=1.2, hands=two((.06, .22, .86), (.52, -.09, 1.07)), feet=_F, el=_EL),
    b27_lift=P_(hip=(-.05, 0, .885), lean=-.03, curl=.1, nod=.26, brow=.8, wide=1.2, hands=two((.24, .16, .98), (.46, -.07, 1.40)), feet=_F),
    b27_chest=P_(hip=(-.02, 0, .875), lean=.05, curl=.8, nod=.42, brow=.7, hands=two((.30, .02, 1.00), (.22, -.04, 1.29)), feet=_F),
    b27_keep=P_(hip=(-.01, 0, .89), lean=.02, curl=.55, nod=.36, tilt=.08, brow=.5, wide=.8, hands=two((.25, .02, 1.03), (.18, -.04, 1.32)), feet=_F))
SHOTS = [
    sh(sec(413.8), "mem1", "stairs", hold((.15, -2.30, 1.75), (-1.18, .25, 1.62), 38, "one step on the stairs, no longer"),
       dict(Y=[(-1, "b8_feel", -1.34, .30, 180), (.14, "b8_down", -1.06, .30, 180, .42)]), feet=NEW),
    sh(sec(414.7), "mem2", "canal", ride("Y", (1.75, -1.35, 1.40), (.18, 0, 1.40), 44, "one breath in the frost, no longer"), dict(Y=go(2., -6., 2.5, .1, "hunch")), feet=NEW, eyes=dict(Y=[(0, (40., -6., 1.5))]),
       fx=[*[breath(every=3., size=q) | dict(t=.10) for q in (.8, 1.05, 1.3)], dict(k="snow", n=50)]),
    sh(sec(415.6), "mem3", "road", hold((-7.6, -3.6, .40), (-8.0, -1.2, .70), 34, "the same picture as on day two, only slower"), dict(Y=go(3.4, -8.35, 2.6, -1.2, "hunch")), feet=NEW, slow=[(0, 4., b27_SLOW)], hit=[.28], hitk=.3,
       fx=[rain(who="Y"), dict(k="spray", t=.28, at=(-7.95, -1.28, 0), size=1., n=110, dur=1.1, col="#bcd6ff", sheet="#b4ccec"), dict(k="splash", t=.28, at=(-7.95, -1.28, 0), size=.8)]),
    sh(word("s46", None, -.2), "withhim", "hill", ride("Y", (1.35, -2.9, 1.0), (.25, 0, 1.36), 34, "this time the camera does not wait at the lamp, it goes with him", to=((2.1, -2.5, 1.15), (-.15, 0, 1.36))), dict(Y=go(5., -4.6, 2.9, 0, "b8_proud")), look="hillclear", gait=dict(Y="run"), feet=USED,
       eyes=dict(Y=[(.6, "duck"), (2.35, None)]), smile=dict(Y=[(0, 0), (.9, .1), (1.5, .7)]), go=dict(duck=[(0, 1.80, -1.35, 150), (1.2, 1.80, -1.35, 150), (2.6, 2.20, -1.48, -20)]), fx=[breath(every=.9)]),
    sh(sec(420.3), "away", "hill", ride("Y", (2.05, .50, 1.50), (-3.0, .72, .72), 30, "we look back with him, and the lamp gets small"), dict(Y=go(5., 3.0, 3.1, -.6, "b8_proud")), look="hillclear", gait=dict(Y="run"), feet=USED, smile=dict(Y=.6), fx=[breath(every=.9)]),
    sh(sec(423.2), "close", "room", push((-2.60, -1.45, 1.28), (-1.60, .28, 1.14), 42, "the hand answers before he does", by=.12),
       dict(Y=[(-1, "b5_loose", *BINAT), (.55, "b27_snap", *BINAT, .16), (1.00, "b27_lift", *BINAT, .55), (1.75, "b27_chest", *BINAT, .55), (2.45, "b27_keep", *BINAT, 1.30)]),
       look="roomcold", fingers=dict(Y=("R", [(.3, .25), (.62, 1)])), hold=dict(wpair=[(0, ("Y", "hangR", b27_LOOSE)), (.55, ("Y", "hangR", GRIP), .14)]), grey=dict(Y=[(.55, .45), (1.5, 0)]), drain=[(.5, .15), (1.4, 0)], hit=[.64], hitk=.25, focus="Y", fstop=4., fx=[MOTES]),
]
