"""Part b11: the scenes xray, paper, medals, later, twocups, onecup. Everything in ../shots.py can be used here as it is. New names begin with b11_ . See studio/tools/parts.py.
twocups and onecup share b11_TABLE: never change the camera of one of them alone."""
import math
import motion
from storykit import P, PO, sym
from cinema import *
b11_S = dict(hip=(0, 0, .56), feet=A.SEAT)
b11_DN = [(-.4, .9, -.4)] * 2
b11_POSES = dict(
    # doctors, seen from behind
    b11_chin=P(lean=.12, curl=.3, nod=-.12, hands=[(.16, .02, 1.05), (.22, -.06, 1.36)], feet=A.APART),
    b11_near=P(hip=(-.02, 0, .90), lean=.34, curl=.2, nod=-.22, hands=[(.16, .06, 1.02), (.30, -.08, 1.24)], feet=A.APART),
    b11_tell=P(lean=.12, curl=.2, nod=.02, yaw=.75, tw=.12, hands=[(.16, .02, 1.05), (.36, -.26, 1.22)], feet=A.APART),
    b11_show=P(lean=.16, nod=-.12, hands=[(.52, .14, 1.60), (.06, -.20, .80)], feet=A.APART),
    b11_show1=P(lean=.10, nod=.08, yaw=.35, hands=[(.52, .14, 1.50), (.06, -.20, .80)], feet=A.APART),
    b11_crane=P(lean=.24, curl=.3, nod=-.20, tilt=-.14, hands=[(-.10, .10, .98), (-.10, -.10, .98)], feet=A.APART),
    b11_crane1=P(lean=.16, curl=.2, nod=.10, hands=[(-.10, .10, .98), (-.10, -.10, .98)], feet=A.APART),
    # the sheet
    b11_sheet=P(lean=.10, curl=.2, nod=.22, hands=[(.40, .14, 1.26), (.46, -.12, 1.26)], feet=A.APART),
    b11_hang=P(lean=.22, curl=.1, nod=-.02, hands=[(.50, .14, 1.28), (.56, -.10, 1.28)], feet=A.STEP),
    b11_done=P(lean=.0, curl=.1, nod=.06, yaw=.2, hands=[(.18, .08, 1.02), (.20, -.08, 1.04)], feet=A.APART),
    b11_done1=P(lean=.02, curl=.2, nod=.16, yaw=.9, tw=.1, hands=[(.20, .05, 1.04), (.22, -.05, 1.00)], feet=A.APART),
    # he on the bench: looks at them, then he puts the hand away and looks to the other side
    b11_bench=P(**b11_S, lean=.14, curl=.6, nod=.38, hands=sym(.30, .10, .68)),
    b11_bench1=P(**b11_S, lean=.08, curl=.3, nod=-.06, yaw=.35, hands=sym(.30, .10, .68)),
    b11_bench2=P(**b11_S, lean=.18, curl=.5, nod=.42, yaw=-.15, hands=[(.30, .12, .68), (.34, -.08, .82)]),
    b11_arm=P(**b11_S, lean=.16, curl=.7, nod=.22, yaw=-.85, tw=.10, hands=[(.27, -.12, .84), (.17, .11, .86)], el=[(.2, 1, -.4), (.1, -1, -.4)]),
    b11_arm1=P(**b11_S, lean=.20, curl=.9, nod=.34, yaw=-1.0, tw=.10, hands=[(.27, -.12, .82), (.17, .11, .84)], el=[(.2, 1, -.4), (.1, -1, -.4)]),
    # in the room of medals
    b11_idle=P(**b11_S, lean=.14, curl=.6, nod=.36, hands=[(.32, .12, .68), (.30, -.13, .68)]),
    b11_rings=P(**b11_S, lean=.06, curl=.1, nod=.16, hands=[(.28, .15, .72), (.30, -.13, .68)]),
    b11_over=P(**b11_S, lean=.52, curl=.4, nod=.16, hands=[(.72, .02, .84), (.28, -.14, .67)], el=b11_DN),
    b11_flip=P(**b11_S, lean=.58, curl=.5, nod=.22, hands=[(.76, .0, .76), (.28, -.14, .67)], el=b11_DN),
    b11_back=P(**b11_S, lean=.24, curl=.7, nod=.30, hands=[(.36, .13, .68), (.28, -.14, .67)]),
    # Grandpa: looks at the empty chair, breathes out, reaches over, pulls it to himself
    b11_wait=P(**b11_S, lean=.10, curl=.6, nod=.02, hands=[(.34, .18, .84), (.32, -.16, .84)]),
    b11_sigh=P(**b11_S, lean=.18, curl=1.0, nod=.30, hands=[(.34, .18, .84), (.32, -.16, .84)]),
    b11_reach=P(**{**b11_S, "hip": (.05, 0, .56)}, lean=.86, curl=.4, nod=-.12, hands=[(.40, .18, .84), (.86, -.04, .86)], el=b11_DN),
    b11_pull=P(**b11_S, lean=.24, curl=1.0, nod=.42, hands=[(.40, .18, .84), (.40, -.04, .86)], el=b11_DN))
b11_reg = [A.POSES.update(b11_POSES), SMO.BUSY.update(b11_POSES), CAST.update(b11_C=dict(trait="Crowd", name="C", col="#a0645a", face=False, size=.93))]      # the third doctor: C of the cast is too near to A and B in colour
def b11_on(x, y, deg, first, *K):
    """somebody who stays on one place: (second, pose, how long)"""
    return [(-1, first, x, y, deg)] + [(t, p, x, y, deg, d) for t, p, d in K]
def b11_at(keys, t):
    i = max([j for j, k in enumerate(keys) if k[0] <= t] or [0]); a, b = keys[i], keys[min(i + 1, len(keys) - 1)]; u = 0 if a is b or t < a[0] else ss((t - a[0]) / (b[0] - a[0])); return tuple(round(mix(p, q, u), 4) for p, q in zip(a[1], b[1]))
def b11_way(hand, keys, t0=-1, t1=9):
    """a hand goes through points of the world: keys = [(second, (x, y, z))]. Holds from t0 to t1"""
    o, t = [(t0, t1, hand, b11_at(keys, max(0, t0)))], max(0, t0) + .066
    while t < min(t1, keys[-1][0] + .1): o.append((round(t, 3), t1, hand, b11_at(keys, t))); t += .066
    return o
def b11_off(keys, *d): return [(t, tuple(a + b for a, b in zip(p, d))) for t, p in keys]
b11_win = lambda a, b: type("b11_Win", (float,), {"__rsub__": lambda s, o: o + .01 if a <= o < b else -1.})(a)      # an effect that is seen only from a to b; its own clock is the one of the scene, so a chain of them looks like one
# the sheet: beside the picture, lifted, over the hand
b11_PAPER = [(0, (-.36, 2.02, 1.27)), (.45, (-.36, 2.02, 1.27)), (.95, (-.30, 2.03, 1.31)), (1.55, (.0, 2.15, 1.34)), (1.80, (.0, 2.172, 1.30)), (4.4, (.0, 2.172, 1.30))]
# the phone lies slantwise, it is turned over its far edge
b11_PH, b11_AX, b11_R = (.42, .38, .605), math.radians(78), .066
def b11_phone(t, a):
    r = math.radians(a); d = b11_R * (1 - math.cos(r)); return (t, (b11_PH[0] + d * math.sin(b11_AX), b11_PH[1] - d * math.cos(b11_AX), b11_PH[2] + b11_R * math.sin(r) + .021 * (a / 180), a, 0, 78))
b11_buzz = lambda t0, n: [(round(t0 + .04 * j, 3), (b11_PH[0] + .004 * (-1) ** j, b11_PH[1], b11_PH[2] + .002 * (j % 2), 0, 0, 78 + 2.2 * (-1) ** j)) for j in range(n)] + [(round(t0 + .04 * n, 3), (*b11_PH, 0, 0, 78))]
b11_edge = lambda t, a: (t, (lambda q, r: (q[0] - math.cos(r) * (b11_R + .01) * math.sin(b11_AX) - .01, q[1] + math.cos(r) * (b11_R + .01) * math.cos(b11_AX), q[2] + math.sin(r) * (b11_R + .01) + .045))(b11_phone(t, a)[1], math.radians(a)))      # the hand at the edge that goes up
# two cups
b11_TABLE = ((-1.55, -1.80, 1.12), (-1.62, .55, 1.06), 36)
b11_CUP = [(0, (-1.80, .50, .832)), (1.05, (-1.80, .50, .832)), (2.12, (-1.38, .52, .832))]
b11_OWN = (-1.36, .30, .832, 0, 0, 180)
SHOTS = [
    sh(word("s25", None, -.1), "xray", "clinic", push((.10, -2.75, 1.50), (-.62, 1.60, 1.30), 30, "the whole room admires the strong half of the picture", to=((.02, -.70, 1.62), (.02, 2.2, 1.60), 33), t=(.12, .95)),
       dict(A=b11_on(-.50, 1.38, 88, "b11_chin", (.25, "b11_near", .45), (1.25, "b11_tell", .35), (2.05, "b11_near", .40), (3.0, "b11_chin", .40)),
            B=b11_on(.52, 1.72, 95, "b11_show", (.9, "b11_show1", .35), (1.6, "b11_show", .35), (2.6, "b11_show1", .40)),
            b11_C=[st("stand", -1.38, .96, 60), (.10, "b11_crane", -1.04, 1.44, 74, .80), (1.55, "b11_crane1", -1.04, 1.44, 74, .30), (2.15, "b11_crane", -1.04, 1.44, 74, .35), (2.95, "b11_crane1", -1.04, 1.44, 74, .30)],
            Y=b11_on(-2.3, .9, 0, "b11_bench", (.35, "b11_bench1", .35), (1.5, "b11_bench2", .35))),
       cling=dict(B=b11_way("L", [(0, (.17, 2.17, 1.72)), (.5, (.17, 2.17, 1.72)), (1.2, (.17, 2.17, 1.42)), (1.6, (.17, 2.17, 1.45)), (2.1, (.17, 2.17, 1.72)), (2.9, (.17, 2.17, 1.46))])), z=dict(Y=-.02), fx=[dict(k="motes", n=40, col="#cfeaff")]),
    sh(word("s25", "Where"), "paper", "clinic", push((.30, .35, 1.24), (-.03, 2.2, 1.10), 40, "the weak place gets covered, and then we look where the hand is that belongs to it", to=((.55, -1.95, 1.45), (-1.35, 1.95, 1.02), 41), t=(.47, .74)),
       dict(A=[st("b11_sheet", -.60, 1.72, 32), (.55, "b11_hang", -.35, 1.84, 42, .75), (2.10, "b11_done", -.62, 1.62, 60, .45), (3.05, "b11_done1", -.62, 1.62, 60, .40)],
            Y=b11_on(-2.3, .9, 0, "b11_bench1", (2.30, "b11_bench2", .35), (2.85, "b11_arm", .45), (3.65, "b11_arm1", .50))),
       show=("xline",), z=dict(Y=-.02), lay=dict(paper=[(t, (*p, 0, r, 0)) for (t, p), r in zip(b11_PAPER, (-7, -7, -5, 3, 0, 0))]),
       cling=dict(A=b11_way("L", b11_off(b11_PAPER, -.15, -.045, -.04), -1, 2.0) + b11_way("R", b11_off([k for k in b11_PAPER if k[0] < 1.7], .09, -.045, -.04) + [(1.80, (.09, 2.127, 1.26)), (2.05, (.07, 2.127, 1.10))], -1, 2.08)), fx=[dict(k="motes", n=40, col="#cfeaff")]),
    sh(word("s26", None, -.1), "medals", "medals", push((.98, -1.55, 1.22), (.02, .55, 1.02), 33, "a room full of prizes and one person who calls", to=((.86, -1.02, 1.16), (.15, .47, .92), 32), t=(.12, .80)),
       dict(Y=b11_on(-.35, .45, 0, "b11_idle", (.38, "b11_rings", .16), (.85, "b11_over", .55))), z=dict(Y=-.03), lay=dict(phone=[(0, (*b11_PH, 0, 0, 78))] + b11_buzz(.32, 9) + b11_buzz(1.05, 9)), size=dict(phone=1.5), screen=[(0, 0), (.28, 0), (.32, 1)],
       cling=dict(Y=[(1.25, 9, "L", (.29, .47, .775))])),
    sh(word("s26", "You", -.1), "later", "medals", push((.56, -.22, 1.24), (.38, .36, .65), 50, "the name first, then one small movement, and Sunday is over", to=((.70, -.50, 1.10), (.40, .36, .66), 44), t=(.18, .55)),
       dict(Y=b11_on(-.35, .45, 0, "b11_over", (.38, "b11_flip", .25), (1.28, "b11_back", .55))), z=dict(Y=-.03),
       lay=dict(phone=[(0, (*b11_PH, 0, 0, 78))] + b11_buzz(.02, 8) + [b11_phone(t, a) for t, a in ((.60, 0), (.70, 35), (.80, 85), (.88, 140), (.95, 180))]), size=dict(phone=1.5), screen=[(0, 1), (.84, 1), (.94, 0)], hit=[.95], hitk=.2,
       cling=dict(Y=b11_way("L", [(0, (.29, .47, .775)), (.28, (.29, .47, .775)),(.52, b11_edge(0, 0)[1])] + [b11_edge(t, a) for t, a in ((.60, 0), (.70, 35), (.80, 85), (.88, 120))] + [(.97, (.53, .34, .69)), (1.22, (.53, .34, .69))], -1, 1.30))),
    sh(sec(168.8), "twocups", "kitchen", hold(*b11_TABLE, "two cups and one person: he still makes it for two"),
       dict(G=b11_on(*SEATR, "b11_wait", (.22, "b11_sigh", .35), (.62, "b11_reach", .38), (1.08, "b11_pull", 1.05))), look="kitthin", z=dict(G=-.03), clock=[(0, 8.70), (2.3, 8.71)],
       lay=dict(cup=[(t, (*p, 0, 0, 0)) for t, p in b11_CUP], cup1=[(0, b11_OWN)]), size=dict(cup=1.3, cup1=1.3),
       cling=dict(G=b11_way("R", [(.95, (-1.79, .592, .845))] + b11_off(b11_CUP[1:], .01, .092, .013), .95) + [(-1, 9, "L", (-1.27, .33, .80))]),
       fx=[dict(k="steam", t=b11_win(-1, 1.05), at=(-1.80, .50, .90), size=1.1)] + [dict(k="steam", t=b11_win(1.05 + j / 15, 1.05 + (j + 1) / 15 + (9 if j == 16 else 0)), at=(*b11_at(b11_CUP, 1.08 + j / 15)[:2], .90), size=1.1) for j in range(17)] + [dict(k="motes", n=30)]),
    sh(word("s27", None, -.1), "onecup", "kitchen", hold(*b11_TABLE, "the same picture without him says it alone"), dict(), look="kitcold", show=("caphook",), pane="winter", clock=[(0, 8.62), (4.0, 8.92)], lay=dict(cup1=[(0, b11_OWN)]), size=dict(cup1=1.3), fx=[dict(k="motes", n=90, col="#ffffff"), dict(k="panefall", kind="snow", t=0, n=60)]),
]
