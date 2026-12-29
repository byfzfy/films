"""Part b7: the scenes steal, drive, trail, stop. Everything in ../shots.py can be used here as it is. New names begin with b7_ . See studio/tools/parts.py.
How the dribble works here: the legs, the shoulders and the LEFT arm belong to the running engine. Only the right hand is led, because it really works on the ball: b7_hand gives its place in the world for every tick, and the field cling puts it there."""
from storykit import P, PO, sym
from cinema import *
import math
b7_K = 1.08                                        # size of Purple
b7_V = 4.2                                         # his speed, m/s
def b7_far(t, t0, T, D, a, b):
    """how far a runner has come t seconds into the scene (the same sums as the engine): a, b = seconds to speed up and to slow down"""
    u = clamp(t - t0, 0, T); v = D / (T - a / 2 - b / 2)
    return v * u * u / (2 * a) if a and u < a else v * (u - a / 2) if u < T - b else D - v * (T - u) ** 2 / (2 * b) if b else v * (u - a / 2)
def b7_steps(D, T): v = D / T / b7_K; return max(1, round(D / (clamp(v * .31 * 1.08, .78, 1.34) * b7_K)))
def b7_hand(x, y, t, tc, per):
    """right hand on the ball: highest when the ball arrives (tc), then it follows it down"""
    c = math.cos(2 * math.pi * (t - tc) / per); return (x + (.37 + .03 * c) * b7_K, y - .27 * b7_K, (.875 + .06 * c) * b7_K)
def b7_lead(f, i0, i1): return [(i / 30, i / 30, "R", f(i / 30 - .02)) for i in range(i0, i1)]   # one point for every tick; .02 = the engine looks this much ahead
# the long run of drive and trail: sets off at -.95, needs 2.9 s, so nothing of the start or the stop is in the picture
b7_T, b7_D = 2.9, b7_V * (2.9 - .32)
b7_L = b7_D / b7_steps(b7_D, b7_T); b7_PER = 2 * b7_L / b7_V   # one bounce in two steps
b7_TC = -.80 + 1.28 * b7_L / b7_V                  # the ball comes up when the left knee is in front, as with a real right hand
def b7_run(x, y):
    """act keys and cling of Purple who is at x when the scene begins"""
    x0 = x - b7_V * .80; return dict(act=[(-1, "b7_sprint", x0, y, 0), (-.95, "b7_sprint", x0 + b7_D, y, 0, b7_T)], cling=b7_lead(lambda t: b7_hand(x0 + b7_far(t, -.95, b7_T, b7_D, .30, .34), y, t, b7_TC, b7_PER), -4, 48))
def b7_splash(x, y, n=7):
    """a little water at every foot that comes down"""
    x0 = x - b7_V * .80; return [dict(k="drops", t=round(-.80 + (j - .24) * b7_L / b7_V, 3), at=(round(x0 + j * b7_L + .10, 3), y, .02), n=n, size=.45) for j in range(1, 10) if 0 < -.80 + (j - .24) * b7_L / b7_V < 1.3]
b7_DRIVE, b7_TRAIL = b7_run(-4.2, .20), b7_run(-.95, .35)
b7_SMOKE = dict(k="smoke", who="P", t=-1, n=60, a=.66, col="#4b3bc4", col2="#7a4ff0")
# the stop: one run that brakes hard and ends on PS; the ball comes up into both hands
b7_TS = 1.836; b7_DS = b7_V * (b7_TS - .32); b7_XA = PS[0] - b7_DS; b7_TG = .55
def b7_sx(t): return b7_XA + b7_far(t, -1.08, b7_TS, b7_DS, .30, .34)
def b7_ballc(t):
    """middle of the ball from the moment it is in the hands: down with the weight, then up to the chest"""
    u = ss((t - b7_TG) / .17); w = ss((t - .74) / .24); return (b7_sx(t) + mix(.40, mix(.29, .30, w), u) * b7_K, PS[1] + mix(-.27, 0, u) * b7_K, (mix(.935 - .167, 1.0, u) + .20 * w) * b7_K)
def b7_gather(t, i):
    x, y, z = b7_ballc(t); u = ss((t - b7_TG) / .15); return (x, y + .178, z) if i == 0 else (x, y - .178 * math.sin(u * math.pi / 2), z + .18 * math.cos(u * math.pi / 2))
b7_STOPC = b7_lead(lambda t: b7_hand(b7_sx(t), PS[1], t, b7_TG, .56) if t < b7_TG else b7_gather(t, 1), -4, 31) + [(i / 30, i / 30, "L", b7_gather(max(i / 30 - .02, b7_TG), 0)) for i in range(16, 31)]
POSES = dict(
    b7_sprint=P(hip=(-.02, 0, .87), lean=.13, hands=sym(.20, .22, 1.0), nod=-.12, brow=-.6),
    b7_low=P(hip=(-.10, 0, .76), lean=.26, hands=sym(.28, .30, 1.0), feet=two((.12, .26, 0), (-.08, -.26, 0)), nod=-.15, brow=-.6),
    b7_tuck=P(hip=(-.08, 0, .76), lean=.26, hands=sym(.36, .165, 1.02), feet=two((.22, .13, 0), (-.24, -.13, 0)), nod=-.20, brow=-.6),
    b7_go=P(hip=(.08, 0, .80), lean=.36, hands=sym(.44, .165, .98), feet=two((.36, .11, 0), (-.36, -.11, 0)), toe=(0, .7), nod=-.30, brow=-.6),
    b7_rgrab=P(hip=(.03, 0, .84), lean=.26, hands=sym(.54, .15, 1.20), feet=two((.24, .15, 0), (-.20, -.17, 0)), nod=-.10, brow=.2),
    b7_rempty=P(hip=(-.04, 0, .87), lean=-.04, curl=.2, hands=sym(.24, .46, 1.10), feet=two((.24, .15, 0), (-.20, -.17, 0)), nod=.12, brow=1.2, wide=1.3),
    b7_oops=P(hip=(-.06, 0, .87), lean=-.10, curl=.3, hands=sym(.20, .38, 1.12), feet=two((.27, .10, 0), (-.27, -.10, 0)), brow=1.3, wide=1.35),
    b7_hold=P(hip=(-.02, 0, .87), lean=.06, hands=sym(.33, .165, 1.08), feet=two((.02, .19, 0), (-.02, -.19, 0)), nod=.12, brow=-.2),
    b7_brake=P(hip=(-.06, 0, .78), lean=.22, hands=sym(.30, .165, 1.02), feet=two((.24, .15, 0), (-.12, -.15, 0)), nod=-.05, brow=-.3))
SHOTS = [
    sh(beat(36), "steal", "final", hold((4.15, -4.65, .70), (2.68, .1, 1.17), 29.5, "low in the line of the pass, all three can be read"),
       dict(B=[(-1, "b_pass0", 3.86, .05, 212), (.30, "b_pass", 3.86, .05, 182, .22), (.80, "b7_oops", 3.86, .05, 180, .26)],
            R=[(-1, "b_wait", 1.42, .05, 0), (.50, "b7_rgrab", 1.42, .05, 0, .20), (.84, "b7_rempty", 1.42, .05, 0, .28)],
            P=[(-1, "b7_low", 2.62, 1.20, -60), (.22, "b_steal", 2.54, .25, -10, .38), (.78, "b7_tuck", 2.54, .25, -30, .24), (1.06, "b7_go", 2.76, .10, -14, .34)]),
       gait=dict(P="walk"), ball=[(-1, ("B", "both")), (.50, ("P", "both"), .216, .03)], ballspin=[(.5, 0), (.72, .4)], fingers=F("B") + F("P"),
       eyes=dict(P=[(-1, "B"), (.95, (7, 0, 1.5))], R=[(-1, "B"), (.80, "P")], B=[(-1, "R"), (.76, "P")]), hit=[.716], hitk=.3, focus="P", fstop=8., fx=[MIST]),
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
]
