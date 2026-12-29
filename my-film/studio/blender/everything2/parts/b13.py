"""Part b13: the scenes church, watch, sees, ache, pocket. Everything in ../shots.py can be used here as it is. New names begin with b13_ . See studio/tools/parts.py."""
import motion
from storykit import P, PO, sym
from cinema import *
def b13_way(hand, keys, end, step=.0334):
    """a hand travels through points of the WORLD: keys = [(second, (x, y, z)), ...]; every hold is short and melts into the next one"""
    o, t = [], keys[0][0]
    while t <= keys[-1][0]:
        i = max(j for j, k in enumerate(keys) if k[0] <= t + 1e-6); a, b = keys[i], keys[min(i + 1, len(keys) - 1)]; u = 0 if a is b else ss((t - a[0]) / (b[0] - a[0])); o.append((round(t, 3), round(min(end, t + .12), 3), hand, tuple(round(p + (q - p) * u, 4) for p, q in zip(a[1], b[1])))); t += step
    return o
def b13_shiver(hand, p, d, t0, t1):
    o, t, s = [], t0, 1
    while t < t1: o.append((round(t, 3), round(t + .12, 3), hand, tuple(round(a + b * s, 4) for a, b in zip(p, d)))); t += .085 + .015 * s; s = -s
    return o
b13_X = 1.2                                                              # his place in the row, the same in all five scenes
b13_h = lambda x, y, z: (b13_X + x, y, z)
b13_HANG = b13_h(.09, -.21, .80)
# the hand jerks twice, the second time harder, and nothing else of him moves
b13_JERK = [(0, b13_HANG), (.32, b13_HANG), (.39, b13_h(.21, -.26, .94)), (.48, b13_h(.10, -.23, .84)), (.55, b13_h(.18, -.26, .91)), (.70, b13_HANG), (.94, b13_HANG), (1.01, b13_h(.29, -.25, 1.05)), (1.10, b13_h(.12, -.25, .88)), (1.17, b13_h(.24, -.25, 1.00)), (1.27, b13_h(.13, -.24, .88)), (1.36, b13_h(.18, -.20, .92))]
b13_RH, b13_LH = (.25, -.13, .96), (.27, -.20, 1.03)                     # the right hand, and the left one that holds it from the outside
b13_row = lambda: dict(A=[st("y_bowu", -.10, 1.2, 0)], B=[st("y_bowu", 1.78, 1.60, 0)])
b13_umb = lambda: dict(umbrella1=[(0, ("A", "hangR"))], umbrella2=[(0, ("B", "hangR"))])
POSES = dict(
    b13_walk=P(lean=.02, nod=.12), b13_down=P(lean=.04, curl=.4, nod=.40, hands=[(.08, .19, .80), (.09, -.21, .80)]),
    b13_sleeve=P(lean=.0, nod=.22, hands=[(.40, .10, 1.36), (.09, -.21, .80)], el=[(-.1, .9, -.4), (-.9, -.3, -.3)]), b13_watch=P(lean=.05, curl=.4, nod=.52, yaw=-.12, tw=-.12, hands=[(.34, -.12, 1.25), (.09, -.21, .80)], el=[(-.1, .9, -.4), (-.9, -.3, -.3)]),
    b13_bow=P(lean=.04, curl=.8, nod=.55, hands=[(.18, .06, .92), (.18, -.06, .94)]), b13_turn=P(lean=.02, curl=.3, nod=.24, yaw=-.45, tw=-.15, hands=[(.18, .06, .92), (.18, -.06, .94)]), b13_turn1=P(lean=.15, curl=.3, nod=.36, yaw=-.45, tw=-.15, hands=[(.18, .06, .96), (.18, -.06, .98)]),
    b13_hold=P(lean=.12, curl=.8, nod=.45, tw=-.10, hands=[b13_LH, b13_RH], el=[(.1, .9, -.4), (-.8, -.5, -.3)]), b13_hold1=P(hip=(-.02, 0, .90), lean=.20, curl=1.1, nod=.52, tw=-.10, hands=[b13_LH, b13_RH], el=[(.1, .9, -.4), (-.8, -.5, -.3)]),
    b13_push=P(lean=.06, curl=.7, nod=.38, hands=[(.24, .06, 1.36), (.22, -.08, 1.22)], el=[(.0, .8, -.6), (-.2, -.7, -.7)]), b13_hide=P(lean=.0, curl=.5, nod=.10, hands=[(.21, .05, 1.30), (.17, -.03, 1.29)], el=[(.0, .8, -.6), (-.2, -.7, -.7)]),
    b13_peer=P(lean=-.03, curl=.4, nod=.04, yaw=-1.05, tw=-.35, hands=[(.21, .03, 1.30), (.17, -.03, 1.29)], el=[(.0, .8, -.6), (-.2, -.7, -.7)]), b13_calm=P(lean=.02, curl=.4, nod=.16, yaw=-.55, tw=-.15, hands=[(.09, .19, .81), (.17, -.03, 1.28)], el=[(-.9, .3, -.3), (-.2, -.7, -.7)]))
BUSY = {"b13_sleeve", "b13_watch", "b13_bow", "b13_turn", "b13_turn1", "b13_hold", "b13_hold1", "b13_push", "b13_hide", "b13_peer", "b13_calm"}
SHOTS = [
    sh(word("s30", None, -2.4), "church", "yard", track("Y", "he walks to his grandfather's grave like to a bus stop", off=(.75, -3.85, .20), h=1.10, lens=36), dict(Y=[st("b13_walk", -2.5, 0, 0), (-.7, "b13_walk", b13_X, 0, 0, 3.25), (2.62, "b13_down", b13_X, 0, 0, .45)], J=[st("b13_bow", 2.0, .35, 0)], **b13_row()), hold=b13_umb(), fx=[snow(80), breath("Y")]),
    sh(word("s30", "you", -.1), "watch", "yard", push((2.25, -2.60, 1.46), (1.42, .30, 1.24), 50, "everybody looks down for the same reason, only he does not: we lean to his wrist with him", to=((2.12, -2.20, 1.44), (1.40, .20, 1.27), 50)), dict(Y=[st("b13_down", b13_X, 0, 0), (.12, "b13_sleeve", b13_X, 0, -14, .28), (.44, "b13_watch", b13_X, 0, -28, .30)], J=[st("b13_bow", 2.0, .35, 0)], **b13_row()), hold=b13_umb(), fx=[snow(80), breath("J")]),
    sh(word("s30", "Juno", -.1), "sees", "yard", push((3.42, -1.02, 1.46), (1.72, .18, 1.27), 48, "she is the only one who sees it, and we are nearer to her than to him", by=.10), dict(Y=[st("b13_watch", b13_X, 0, -28), (1.85, "b13_down", b13_X, 0, 0, .65)], J=[st("b13_bow", 2.0, .35, 0), (.35, "b13_turn", 2.0, .35, -100, .60), (1.25, "b13_turn1", 2.0, .35, -108, .50), (2.40, "b13_turn", 2.0, .35, -108, .60)], **b13_row()), hold=b13_umb(), fx=[snow(70), breath("J")], focus="J", fstop=1.8),
    sh(word("s31", None, -.1), "ache", "yard", push((1.36, -1.66, 1.04), (.98, -.05, .99), 60, "one part of him still knows what day it is", by=.08), dict(Y=[st("b13_down", b13_X, 0, 0), (1.34, "b13_hold", b13_X, 0, 0, .26), (1.72, "b13_hold1", b13_X, 0, 0, .35)], J=[st("b13_bow", 2.0, .35, 0)], **b13_row()), cling=dict(Y=b13_way("R", b13_JERK, 1.36)), hold=b13_umb(), fx=[snow(60)]),
    sh(word("s31", "You", -.1), "pocket", "yard", push((1.92, -2.70, 1.40), (1.58, .12, 1.22), 43, "he hides the only thing that is still alive, and looks the wrong way", by=.12), dict(Y=[st("b13_hold1", b13_X, 0, 0), (.35, "b13_push", b13_X, 0, 0, .40), (.85, "b13_hide", b13_X, 0, 0, .32), (1.40, "b13_peer", b13_X, 0, -78, .50), (3.05, "b13_calm", b13_X, 0, -88, .60)], J=[st("b13_bow", 2.0, .35, 0), (1.15, "b13_turn", 2.0, .35, -100, .55), (2.35, "b13_turn1", 2.0, .35, -135, .60)], **b13_row()), hold=b13_umb(), fx=[snow(70), breath("Y")]),
]
