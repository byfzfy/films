"""Part b8: the scenes taps2, again, catch. Everything in ../shots.py can be used here as it is. New names begin with b8_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b8_el = [(-.5, .5, -.8), (-.45, .55, -.75)]      # the tapping elbow hangs: the arm does not cover chest and ball
POSES = dict(
    # Purple: the hand comes high off the ball, so both taps are seen without sound
    b8_up=P(lean=.02, hands=[(.40, .03, .87), (.45, -.17, 1.36)], el=b8_el, nod=.04, brow=-.1),
    b8_tap=P(hip=(-.01, 0, .915), lean=.05, hands=[(.40, .03, .85), (.41, -.05, 1.19)], el=b8_el, nod=.08, brow=-.1),
    b8_close=P(lean=.02, tw=-.12, hands=[(.39, .05, .90), (.39, -.17, 1.08)], el=b8_el, nod=.0, brow=-.2),
    b8_wind=P(hip=(-.08, 0, .85), lean=-.05, hands=sym(.21, .165, 1.17), feet=A.STEP, brow=-.3),
    b8_throw=P(hip=(.09, 0, .84), lean=.24, hands=sym(.62, .11, 1.30), feet=A.STEP, brow=-.3),
    b8_after=P(hip=(.10, 0, .85), lean=.20, hands=[(.60, .13, 1.24), (.57, -.12, 1.22)], feet=A.STEP, nod=-.04, brow=.1),
    # Gold behind him: head on the chest, then the head, then the back, then the hands
    b8_down=P(hip=(-.03, 0, .885), lean=.20, curl=1.2, nod=.40, hands=sym(.12, .17, .77), feet=AP, brow=.9),
    b8_hears=P(hip=(-.02, 0, .905), lean=.04, curl=.4, hands=sym(.08, .19, .80), feet=AP, brow=1.2, wide=1.25),
    b8_hope=P(hip=(-.04, 0, .885), lean=.08, curl=.1, hands=sym(.27, .22, 1.02), feet=AP, brow=1., wide=1.2),
    # Gold catches: long arms, the ball drives them back into the chest, then all fear goes out of the shoulders
    b8_meet=P(hip=(.02, 0, .885), lean=.12, curl=.3, hands=sym(.42, .165, 1.17), feet=A.STEP, brow=.8, wide=1.3),
    b8_smack=P(hip=(-.09, 0, .85), lean=-.13, curl=.5, hands=sym(.25, .165, 1.15), feet=A.STEP, nod=.14, brow=.9, wide=1.35),
    b8_draw=P(hip=(-.05, 0, .885), lean=.02, curl=.5, hands=sym(.29, .165, 1.09), feet=A.STEP, nod=.22, brow=-.1, wide=.9),
    b8_calm=P(hip=(-.02, 0, .905), lean=.01, curl=-.5, hands=sym(.31, .165, .97), feet=A.STEP, nod=-.02, brow=-.65, wide=.92))
SHOTS = [
    sh(bar(11), "taps2", "final", hold((8.0, -1.60, 1.70), (4.21, -.324, 1.24), 45, "the same picture as at the beginning, with other hands"),
       dict(P=[*tapping("b8_up", "b8_tap", (*PS, 0), .0), (.88, "b8_close", *PS, 0, .30)], G=[(-1, "b8_down", *GC), (.45, "b8_hears", *GC, .18), (.92, "b8_hope", *GC, .34)]),
       ball=[(-1, ("P", "onL"))], fingers=F("P"), eyes=dict(P=[(-1, (5.8, -.4, 1.35)),(.90, (1., -3., 1.5))], G=[(-1, (.9, -.2, .2)), (.44, "P")]),
       fx=[dict(k="smoke", who="P", t=-1, dur=3., n=34, a=.5, pull=(.5, .6)), dict(k="inflow", at=("P", "L"), t=.45, dur=1., r=.9), dict(k="bolts", b=("P", "L"), t=.45, dur=.9, n=3, r=.6), dict(k="vortex", at=(4.3, .1, 0), t=-.2, dur=1.6, r=1.0), MIST],
       bandglow=[(.4, 0), (1.2, 1)], glow=[dict(at=("P", "L"), k=[(.4, .1), (1.2, .5)], col="#a65cff")], focus="G", fstop=13.),
    sh(beat(46), "again", "final", hold((2.85, -2.15, 1.40), (3.90, .05, 1.36), 40, "one word, then the ball leaves the picture"),
       dict(P=[(-1, "b_chest", *PS, 226), (-.14, "b_chest", *PS, 182, .34), (.48, "b8_wind", *PS, 180, .24), (.77, "b8_throw", *PS, 180, .10), (1.0, "b8_after", *PS, 180, .3)]),
       ball=[(-1, ("P", "both")), (.87, (.52, -.10, 1.13), .56, .10)], ballspin=[(.8, 0), (1.43, -1.)], fingers=F("P"), slow=[(.90, 1.43, .6)], eyes=dict(P=[(-1, (*GC[:2], 1.5))]),
       mouth=dict(P=[(.16, (0., 0.)), (.23, (0., .55)), (.33, (0., .12)), (.41, (0., .45)), (.56, (.15, 0.))]), fx=[dict(k="inflow", at=("P", "L"), t=0, dur=.75, r=.7, n=18), dict(k="bolts", b=("P", "L"), t=0, dur=.7, n=2, r=.45), MIST], bandglow=[(0, 1), (.8, 1), (1.2, .3)], focus="P", fstop=4.),
    sh(bar(12), "catch", "final", push((1.55, -1.45, 1.22), (.17, -.10, 1.20), 38, "we go to the eyes: he believes it", to=((1.14, -.74, 1.50), (.17, -.10, 1.53), 46), t=(.18, .88)),
       dict(G=[(-1, "b8_meet", *GC), (-.02, "b8_smack", *GC, .10), (.16, "b8_draw", *GC, .26), (.46, "b8_calm", *GC, .46)]), ball=[(-1, ("G", "both"))], fingers=F("G"), eyes=dict(G=[(-1, (1.6, -.3, 1.1)), (.44, (5., -1.2, 1.75))]),
       eyelight=dict(G=[(0, 0), (.10, 0), (.22, 1.), (.7, .62), (1.43, .72)]), hit=[0.], hitk=.9,
       fx=[dict(k="wave", at=(.1, -.1, 0), t=0, r=5.), dict(k="embers2", at=(.40, .25, 1.0), t=0, n=50, v=2.6), dict(k="bolts", b=(.1, .1, .06), t=0, dur=.55, n=5, r=1.5, out=1, col="#ffd45a"), dict(k="mist", n=18, push=(0, .1, -.1)), dict(k="ripple", at=(1.25, .95, 0), t=.1), dict(k="drops", at=(1.25, .95, 0), t=.06, n=16), dict(k="ribbons", who="G", t=.1, dur=1.4, a=.4)],
       glow=[dict(at=("G", "chest"), k=[(0, .8), (.5, .22)])], cheer=.2, focus="G", fstop=4.),
]
