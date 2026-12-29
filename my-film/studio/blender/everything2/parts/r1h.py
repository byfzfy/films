"""Part r1h: the scenes watch, sees, ache. Everything in ../shots.py can be used here as it is. New names begin with r1h_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # the mourners: small, slow, each in an own rhythm. The umbrella hand stays where it is, so the umbrella only sways
    r1h_sob=P(hip=(-.02, .02, .90), lean=.12, curl=1.0, nod=.66, hands=two((.08, .19, .84), (.27, -.12, 1.14))),       # sinks a little
    r1h_tear=P(hip=(.0, -.02, .92), lean=.03, curl=.6, nod=.38, hands=two((.27, .02, 1.42), (.26, -.12, 1.17)), el=[(-.1, .8, -.6), (-.4, -.5, -.8)]),   # wipes a tear with the free hand
    r1h_sigh=P(hip=(.0, .03, .92), lean=-.02, curl=.3, nod=.34, hands=two((.05, .20, .81), (.25, -.12, 1.18))),        # breathes in, head up a little
    r1h_bow1=P(hip=(-.02, .0, .90), lean=.11, curl=1.0, nod=.66, hands=two((.21, .05, 1.02), (.21, -.05, 1.04))),      # Juno presses her hands together and bends deeper
    r1h_watch1=P(lean=.12, curl=.6, nod=.60, yaw=-.12, tw=-.12, hands=[(.31, -.13, 1.33), (.09, -.21, .80)], el=[(-.1, .9, -.4), (-.9, -.3, -.3)]))   # he brings the watch nearer: how long still?
BUSY = {"r1h_sob", "r1h_tear", "r1h_sigh", "r1h_bow1", "r1h_watch1"}
def r1h_row(a, b): return dict(A=[st("y_bowu", -.10, 1.2, 0)] + [(t, p, -.10, 1.2, 0, d) for t, p, d in a], B=[st("y_bowu", 1.78, 1.60, 0)] + [(t, p, 1.78, 1.60, 0, d) for t, p, d in b])
SHOTS = [
    sh(word("s30", "you", -.1), "watch", "yard", push((2.25, -2.60, 1.46), (1.42, .30, 1.24), 50, "everybody looks down for the same reason, only he does not: we lean to his wrist with him", to=((2.12, -2.20, 1.44), (1.40, .20, 1.27), 50)), dict(Y=[st("b13_down", b13_X, 0, 0), (.12, "b13_sleeve", b13_X, 0, -14, .28), (.44, "b13_watch", b13_X, 0, -28, .30)], J=[st("b13_bow", 2.0, .35, 0), (.25, "r1h_bow1", 2.0, .35, 0, .60), (1.05, "b13_bow", 2.0, .35, 0, .55)], **r1h_row([(.10, "r1h_tear", .60), (1.00, "y_bowu", .60)], [(.35, "r1h_sob", .65), (1.15, "y_bowu", .50)])), hold=b13_umb(), fx=[snow(80), breath("J")]),
    sh(word("s30", "Juno", .15), "sees", "yard", push((3.42, -1.02, 1.46), (1.72, .18, 1.27), 48, "she is the only one who sees it, and we are nearer to her than to him", by=.10), dict(Y=[st("b13_watch", b13_X, 0, -28), (.40, "r1h_watch1", b13_X, 0, -28, .45), (1.15, "b13_watch", b13_X, 0, -28, .45), (1.85, "b13_down", b13_X, 0, 0, .65)], J=[st("b13_bow", 2.0, .35, 0), (.35, "b13_turn", 2.0, .35, -100, .60), (1.25, "b13_turn1", 2.0, .35, -108, .50), (2.40, "b13_turn", 2.0, .35, -108, .60)], **r1h_row([(.30, "r1h_sob", .70), (1.30, "r1h_sigh", .70), (2.20, "y_bowu", .60)], [(.05, "r1h_sigh", .70), (.95, "r1h_tear", .60), (1.80, "r1h_sob", .70), (2.60, "y_bowu", .55)])), hold=b13_umb(), fx=[snow(70), breath("J")], focus="J", fstop=1.8),
    sh(word("s31", None, -.1), "ache", "yard", hold((1.36, -1.66, 1.04), (.98, -.05, .99), 60, "one part of him still knows what day it is"), dict(Y=[st("b13_down", b13_X, 0, 0), (1.34, "b13_hold", b13_X, 0, 0, .26), (1.72, "b13_hold1", b13_X, 0, 0, .35)], J=[st("b13_turn", 2.0, .35, -108), (.20, "b13_bow", 2.0, .35, 0, .80)], **r1h_row([(.15, "r1h_sigh", .70), (1.05, "r1h_sob", .70), (1.85, "y_bowu", .50)], [(.35, "r1h_sob", .65), (1.20, "r1h_sigh", .70), (1.95, "y_bowu", .50)])), cling=dict(Y=b13_way("R", b13_JERK, 1.36)), hold=b13_umb(), fx=[snow(60)], fstop=5),
]
