"""Part b5: the scenes price, turn, launch. Everything in ../shots.py can be used here as it is. New names begin with b5_ . See studio/tools/parts.py."""
import motion
from storykit import P, PO, sym
from cinema import *
b5_Y = -.36            # he stands a little nearer to us than the middle of the line: the sheet of gold light of the gate (y 0) is then BEHIND him and does not cut through his body
b5_X = 26.30           # where he is on the cut from turn to launch
b5_K = .084            # so much he drifts to the far side per metre, to be on the far lane in "pass"
b5_VT = 6.3            # speed at the end of turn
b5_VL = 6.6            # speed in launch
POSES = dict(
    b5_look=P(hip=(0, 0, .885), lean=.03, curl=.15, hands=sym(.04, .20, .79), feet=APART_, brow=.35, wide=1.05),
    b5_in=P(hip=(0, 0, .895), lean=-.09, curl=-.75, nod=-.10, hands=sym(-.03, .23, .84), feet=APART_, brow=.45, wide=.95),
    b5_shut=P(hip=(0, 0, .895), lean=-.10, curl=-.80, nod=.10, hands=sym(-.03, .23, .845), feet=APART_, brow=.1, wide=.12),
    b5_pivot=P(hip=(.02, 0, .79), lean=.20, curl=.1, tw=-.30, nod=.0, hands=two((.12, .34, .98), (-.10, -.30, .94)), feet=two((.05, .19, 0), (.03, -.21, 0)), brow=-.75, wide=1.02),
    b5_set=P(hip=(-.05, 0, .60), lean=.84, curl=.1, nod=-.58, hands=two((.44, .22, .66), (-.30, -.30, .86)), feet=two((.24, .13, 0), (-.38, -.13, 0)), toe=(0, .75), brow=-.9, wide=1.05),
    b5_drive=P(hip=(.10, 0, .78), lean=.36, nod=-.26, hands=two((-.16, .24, .98), (.36, -.16, 1.18)), feet=two((.24, .13, 0), (-.38, -.13, 0)), toe=(0, .9), brow=-.9, wide=1.2))
def b5_foot(t): return (b5_X - b5_VL * t + .25, -.20 + b5_K * b5_VL * t, 0)      # about where his foot leaves the ground at second t of launch
SHOTS = [
    sh(13.5, "price", "canyon", push((29.30, -.99, 1.58), (XP + .05, b5_Y + .02, 1.67), 42, "we see in his eyes what it costs", by=.16, hand=.1),
       dict(P=[(0, "b5_look", XP, b5_Y, 0), (.12, "b5_in", XP, b5_Y, 0, .34), (.42, "b5_shut", XP, b5_Y, 0, .20)]),
       eyes=dict(P=[(0, (29.8, -.45, 1.35)), (.12, (40, -.36, 2.0))]), slow=[(.25, .9, .60)], focus="P", fstop=2.4, fx=[DRIFT]),
    # he turns over the shoulder that is on OUR side, so the eyes light up in front of us; then down, one held breath (slow), and the push exactly on the beat 14.85
    sh(14.4, "turn", "canyon", travel([(0, (28.50, -1.30, 1.22), (28.20, b5_Y, 1.42), 23), (.26, (27.72, -1.27, 1.14), (28.12, b5_Y, 1.36), 24), (.50, (26.05, -1.16, .50), (27.95, -.42, .80), 25), (1, (24.20, -1.10, .36), (26.15, -.42, .92), 25)], "with him the whole race turns round", hand=.2),
       dict(P=[(0, "b5_shut", XP, b5_Y, 0), (.01, "b5_pivot", XP, b5_Y, -90, .15), (.17, "b5_set", XP, b5_Y, -180, .14), (.33, "b5_drive", XP, b5_Y, -180, .06), (.36, "b5_drive", XP - 1.08 * b5_VT, b5_Y + 1.08 * b5_VT * b5_K, 180, 1.4)]),
       gait=dict(P="sprint"), eyes=dict(P=[(0, None), (.22, (18, -1.9, 1.0))]), slow=[(.27, .45, .5)], eyelight=dict(P=[(0, 0), (.09, 0), (.20, 1)]),
       fx=[dict(k="dust", t=.45, at=(XP + .60, b5_Y + .10, 0), n=50, size=2.1), dict(k="dust", t=.64, at=(XP - .35, b5_Y + .10, 0), n=9, size=.7), dict(k="ring", t=.45, at=(XP + .25, b5_Y, .02), flat=1, col="#d9b8ff", size=1.1), dict(k="trail", who="P", t=.45, a=.85, col="#b98cff")],
       hit=[.45], hitk=.6, focus="P", fstop=4., blur=.6),
    sh(15.3, "launch", "canyon", track("P", "low at the ground we feel how fast he gives the win away", off=(-.90, -2.25, -.62), h=1.0, lens=27, lead=.55, lag=.07),
       dict(P=[(-1, "b5_drive", b5_X + .8 * b5_VL, -.20 - .8 * b5_VL * b5_K, 180), (-.95, "b5_drive", b5_X - 1.48 * b5_VL, -.20 + 1.48 * b5_VL * b5_K, 180, 2.6)]),
       gait=dict(P="sprint"), eyelight=dict(P=1), fx=[dict(k="trail", who="P", t=-1, a=.85, col="#b98cff"), *[dict(k="dust", t=q, at=b5_foot(q), n=6, size=.55, seed=i) for i, q in enumerate((.0, .2, .4, .6, .8))], DRIFT], hit=[.45], hitk=.25, focus="P", fstop=4., blur=.8),
]
