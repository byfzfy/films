"""Part b9: the scenes rush, cross, plant. Everything in ../shots.py can be used here as it is. New names begin with b9_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # Gold: the hand goes down with the ball and comes up with it
    b9_Lp=P(hip=(-.06, 0, .75), lean=.40, hands=[(.31, .27, .73), (.28, -.28, .97)], feet=[(-.18, .20, 0), (.20, -.20, 0)], nod=-.32, brow=-.6),
    b9_Rp=P(hip=(-.06, 0, .75), lean=.40, hands=[(.28, .28, .97), (.31, -.27, .73)], feet=[(.20, .20, 0), (-.18, -.20, 0)], nod=-.32, brow=-.6),
    b9_sell=P(hip=(-.04, .10, .70), lean=.36, side=.24, hands=[(.30, .36, .80), (.30, -.22, 1.02)], feet=[(.06, .36, 0), (-.04, -.24, 0)], nod=-.25, yaw=.35, brow=-.7),   # everything says: I go left
    b9_go=P(hip=(-.02, -.08, .70), lean=.42, side=-.22, hands=[(.32, .16, .96), (.34, -.22, .80)], feet=[(-.06, .28, 0), (.12, -.30, 0)], nod=-.30, yaw=-.25, brow=-.8),
    b9_load=P(hip=(-.03, .04, .84), lean=.10, hands=[(.24, .19, 1.02), (.30, -.15, 1.00)], feet=[(-.18, .13, 0), (.30, -.14, .34)], toe=(0., -.25), nod=-.10, brow=-.7),   # knee up, then the foot comes down
    b9_deep=P(hip=(-.15, .02, .58), lean=.44, hands=[(.25, .20, .86), (.31, -.16, .81)], feet=[(-.26, .14, .02), (.40, -.14, 0)], toe=(.7, 0), nod=-.45, brow=-.8),
    # Red
    b9_wide=P(hip=(-.05, 0, .74), lean=.30, hands=sym(.24, .60, 1.26), feet=[(.10, .30, 0), (-.06, -.30, 0)], nod=-.24, brow=-.9),
    b9_turn=P(hip=(-.04, .02, .72), lean=.10, side=.26, hands=[(.42, .32, 1.52), (-.34, -.36, 1.14)], feet=[(.06, .30, 0), (-.04, -.30, 0)], tw=.3, brow=1.1, wide=1.2))
b9_on = (SMO.BUSY.update({"b9_Lp", "b9_Rp", "b9_sell", "b9_go"}), A.FAST.update({"b9_Lp", "b9_Rp", "b9_go"}))
def b9_pump(up, down, xyd, t0, per, n): return [k for i in range(n) for k in ((round(t0 + i * per, 3), down, *xyd, .12), (round(t0 + i * per + .17, 3), up, *xyd, .16))]   # the ball leaves the hand at t0, t0 + per, ...
b9_G = (GC[0], GC[1], -12); b9_E = (.52, -.72, -6)               # where Gold waits; where the crossover ends and the plant begins
SHOTS = [
    sh(beat(50), "rush", "final", hold((-1.70, -1.25, 1.24), (1.75, -.29, 1.08), 27, "from behind Gold: the danger comes at both of us"),
       dict(G=[(-1, "b_dribL", *b9_G), *b9_pump("b_dribL", "b9_Lp", b9_G, -.364, .36, 3)], R=[(-1, "r_guard", 7.0, -.10, 180), (-.95, "r_guard", 1.95, -.25, 180, 1.42), (.49, "b9_wide", 1.72, -.22, 180, .22)]),
       gait=dict(R="run"), dribble=[(-1.084, 9, "G", "L", .36)], ball=[(-1, ("G", "underL"))], fingers=F("G"), eyelight=dict(G=.8), eyes=dict(R=[(-1, "G")]), glow=[dict(at=("G", "chest"), k=.25), dict(at=(1.05, -.45, 1.25), k=[(0, .2), (.6, .65)])], fx=[dict(k="trail2", who="G", t=-1, a=.4), MIST], focus="R", fstop=5.6),
    sh(beat(51), "cross", "final", push((-1.65, -2.55, 1.14), (.55, .17, .98), 26, "behind Gold: left is the double, right is he, both ways can be read at once", to=((-1.52, -2.62, 1.04), (.69, .03, .96), 26), t=(.25, .95), hand=0),
       dict(G=[(-1, "b_dribL", *b9_G), (.04, "b9_sell", .16, .16, 14, .30), (.42, "b9_go", .26, -.23, -16, .20), (.62, "b_dribR", .43, -.60, -14, .22), (.86, "b9_Rp", .48, -.67, -8, .16), (1.04, "b_dribR", *b9_E, .16), (1.20, "b9_Rp", *b9_E, .10), (1.31, "b_dribR", *b9_E, .12)],
            R=[(-1, "b9_wide", 1.55, -.10, 180), (.02, "b9_wide", 1.34, -.02, 178, .20), (.26, "r_guard!", 1.20, .22, 176, .20), (.52, "r_lean!", 1.10, .45, 174, .26), (.84, "r_lean!", 1.02, .60, 176, .26)]),
       dribble=[(-.72, .36, "G", "L", .36), (.73, 9, "G", "R", .351)], ball=[(-1, ("G", "underL")), (.42, (.58, -.08, .125), .15, .002), (.57, ("G", "underR"), .16, .03)], ballspin=[(.40, 0), (.75, -.8)], fingers=F("G"), eyelight=dict(G=.8),
       glow=[dict(at=("G", "chest"), k=.28), dict(at=(.80, .15, 1.1), k=[(.38, .35), (.55, .75), (1.3, .3)])],
       fx=[dict(k="after", who="G", t=.40, dur=1.0, v=(-.10, 1.9), a=.95), dict(k="trail2", who="G", t=.42, a=.8), dict(k="embers2", at=(.2, -.05, .15), t=.42, n=24, v=2.), dict(k="drops", at=(.2, .3, 0), t=.43, n=14, size=.7), MIST],
       eyes=dict(R=[(-1, "G"), (.44, (.75, 1.3, 1.3)), (.75, (.95, 2.4, 1.3)), (1.20, "G")]), focus="G", fstop=8., blur=.4),
    sh(beat(53), "plant", "final", hold((2.12, -2.80, .32), (1.12, -.1, .74), 25, "low at the foot where the light runs out"),
       dict(G=[(-1, "b_dribR", *b9_E), (.0, "b9_Rp", .56, -.71, -4, .12), (.17, "b_dribR", .60, -.70, -2, .16), (.36, "b9_load", .70, -.69, 0, .22), (.60, "b_plant", .78, -.68, 0, .15), (.75, "b9_deep", .78, -.68, 0, .12), (.96, "b_plant", .78, -.68, 0, .34)],
            R=[(-1, "r_lean!", 1.02, .60, 176), (.06, "b9_turn", 1.10, .64, 200, .28), (.70, "r_slip", 1.36, .86, 192, .24), (.96, "r_sit", *RSIT, .16)]),
       dribble=[(-.36, .36, "G", "R", .36)], ball=[(-1, ("G", "underR")), (.36, ("G", "both"), .16)], fingers=F("G"), hit=[.716, 1.10], hitk=.9, eyelight=dict(G=.8),
       fx=[dict(k="wave", at=(1.16, -.81, 0), t=.716, r=6.5, dur=.8), dict(k="wave", at=(1.16, -.81, 0), t=.84, r=4., dur=.55, a=.6), dict(k="embers2", at=(1.16, -.81, .1), t=.716, n=60, v=3.4), dict(k="bolts", b=(1.16, -.81, .06), t=.716, dur=.5, n=5, r=1.6, out=1, col="#ffd45a"), dict(k="drops", at=(1.16, -.81, 0), t=.716, n=20, size=.9), dict(k="drops", at=(3.3, -.95, 0), t=.80, n=22, size=1.2), dict(k="drops", at=(1.35, .85, 0), t=1.10, n=34, size=1.3), dict(k="ripple", at=(1.25, .95, 0), t=.78), dict(k="mist", n=18, push=(.716, 1.1, -.8))],
       glow=[dict(at=(1.25, -1.05, .45), k=[(.70, 0), (.75, .34), (1.4, .12)]), dict(at=("G", "chest"), k=.2)], eyes=dict(G=[(-1, (4., -1.6, 1.3))], R=[(-1, "G"), (.72, (1.16, -.81, .1)), (1.0, "G")]), focus=(1.1, -.6, .4), fstop=8., cheer=.3),
]
