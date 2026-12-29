"""Part r1d: the scenes drive, trail, stop, again. Everything in ../shots.py can be used here as it is. New names begin with r1d_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
SHOTS = [
    sh(beat(38), "drive", "final", track("P", "low in front of him: speed, and his calm face", off=(1.75, -3.15, -.62), h=1.02, lens=29, lag=.12),
       dict(P=b7_DRIVE["act"]), gait=dict(P="run"), cling=dict(P=b7_DRIVE["cling"]), dribble=[(-1 + (b7_TC + 1) % b7_PER, 9, "P", "R", b7_PER)], ball=[(-1, ("P", "underR"))], ballspin=[(0, 0), (1.43, 1.2)],
       fx=[b7_SMOKE, dict(k="bolts", b=("P", "L"), t=.35, dur=1.1, n=2, r=.40, w=.007), MIST] + b7_splash(-4.2, .2), glow=[dict(at=("P", "feet"), k=.12, col="#6a4cff")], eyelight=dict(P=.5), eyes=dict(P=[(-1, (9, -.6, 1.7))]), fingers=F("P", "R"), focus="P", fstop=5.6, blur=.6),
    sh(beat(40), "trail", "final", hold((4.0, -2.0, .98), (.10, -.34, 1.10), 34, "Purple leaves, Gold gives up in the same picture"),
       dict(P=b7_TRAIL["act"], G=[(-1, "g_walk", -4.068, -.1, 0), (-.95, "g_walk", -1.40, -.1, 0, 1.07), (.12, "g_left", *GC, .95), (1.05, "g_left2", *GC, .36)]), gait=dict(P="run", G="run"), cling=dict(P=b7_TRAIL["cling"]),
       dribble=[(-1 + (b7_TC + 1) % b7_PER, 9, "P", "R", b7_PER)], ball=[(-1, ("P", "underR"))], ballspin=[(0, 0), (1.43, 1.2)], fx=[b7_SMOKE, MIST] + b7_splash(-.95, .35), glow=[dict(at=("P", "feet"), k=.12, col="#6a4cff")], eyelight=dict(P=.5),
       eyes=dict(P=[(-1, (9, .2, 1.7))], G=[(-1, "P"), (.80, (2.6, -.4, .5))]), fingers=F("P", "R"), focus="G", fstop=7., blur=.5),
    sh(beat(42), "stop", "final", travel([(0, (3.5, -4.1, .80), (2.55, 0, 1.50), 27), (.45, (5.35, -4.1, .84), (4.45, 0, 1.62), 27), (.72, (6.05, -4.0, .88), (4.98, 0, 1.66), 27), (1, (6.10, -3.95, .90), (5.0, 0, 1.66), 27)], "the free hoop comes into the picture with him, and then he does not take it"),
       dict(P=[(-1.5, "b7_sprint", b7_XA, PS[1], 0), (-1.08, "b7_brake", *PS, 0, b7_TS), (.80, "b_chest", *PS, 0, .34), (1.06, "b7_hold", *PS, -12, .34)]), gait=dict(P="run"), cling=dict(P=b7_STOPC),
       dribble=[(b7_TG - 1.12, b7_TG, "P", "R", .56)], ball=[(-1, ("P", "underR")), (b7_TG, ("P", "both"), .15)], ballspin=[(0, 0), (.55, .5)],
       fx=[dict(b7_SMOKE, dur=1.5), dict(k="mist", n=22, t=.45, at=(3.0, .1, 0), box=(.6, .35), size=.62, a=.75, col="#5a48d8", push=(.60, 2.2, .1)), dict(k="drops", t=.70, at=(4.55, 0, .02), n=16, size=.7), dict(k="ripple", t=.72, at=(4.45, -.25, 0), n=3), MIST],
       glow=[dict(at=("P", "feet"), k=.12, col="#6a4cff")], eyelight=dict(P=[(0, .5), (1.2, .2)]), eyes=dict(P=[(-1, (6.4, 0, 2.6)), (.95, (6.2, -.5, 1.2))]), fingers=F("P"), hit=[.716], hitk=.35, focus="P", fstop=6., blur=.5),
    sh(beat(46), "again", "final", hold((2.85, -2.15, 1.40), (3.97, .05, 1.34), 37, "one word, then the ball leaves the picture"),
       dict(P=[(-1, "b_chest", *PS, 286), (-.04, "b_chest", *PS, 182, .44), (.48, "b8_wind", *PS, 180, .24), (.77, "b8_throw", *PS, 180, .10), (1.0, "b8_after", *PS, 180, .3)]),
       ball=[(-1, ("P", "both")), (.87, (.52, -.10, 1.13), .56, .10)], ballspin=[(.8, 0), (1.43, -1.)], fingers=F("P"), slow=[(.90, 1.43, .6)], eyes=dict(P=[(-1, (*GC[:2], 1.5))]),
       mouth=dict(P=[(.16, (0., 0.)), (.23, (0., .55)), (.33, (0., .12)), (.41, (0., .45)), (.56, (.15, 0.))]), fx=[dict(k="inflow", at=("P", "L"), t=0, dur=.75, r=.7, n=18), dict(k="bolts", b=("P", "L"), t=0, dur=.7, n=2, r=.45), MIST], bandglow=[(0, 1), (.8, 1), (1.2, .3)], focus="P", fstop=4.),
]
