"""Part b26: the scenes winter, rain, drying, sip, good. Everything in ../shots.py can be used here as it is. New names begin with b26_ . See studio/tools/parts.py."""
import motion
from storykit import P, PO, sym
from cinema import *
b26_F = dict(hip=(-.05, 0, .15), feet=[(.52, .14, 0), (.42, -.14, 0)])      # sits on the floor, knees up
b26_OUT = [(0, 1, -.35)] * 2                                             # elbows outside the knees
b26_DN = [(-.2, .9, -.6)] * 2
b26_HUG = [(.42, .06, .50), (.40, -.06, .49)]                            # arms round the knees
POSES = dict(
    # he cries into his hands: folded, heaving, a breath in between
    b26_cry0=P(**b26_F, lean=.52, curl=1.2, nod=.55, hands=sym(.50, .075, .55), el=b26_OUT),
    b26_cry1=P(**b26_F, lean=.64, curl=1.7, nod=.64, hands=sym(.55, .075, .48), el=b26_OUT),
    b26_cry2=P(**b26_F, lean=.38, curl=.6, nod=.40, hands=sym(.45, .080, .66), el=b26_OUT),
    # he leans against her, one hand still over his eyes
    b26_side=P(**b26_F, lean=.26, side=.26, tilt=-.20, curl=.8, nod=.42, tw=.15, hands=[(.27, .13, .58), (.385, .10, .69)], el=b26_DN),
    b26_side1=P(**b26_F, lean=.35, side=.27, tilt=-.20, curl=1.3, nod=.52, tw=.15, hands=[(.27, .13, .57), (.45, .10, .62)], el=b26_DN),
    b26_up=P(**b26_F, lean=-.08, curl=-.4, nod=-.22, side=.04, hands=b26_HUG, el=b26_OUT),
    b26_quiet=P(**b26_F, lean=.08, curl=.3, nod=.02, side=.07, hands=b26_HUG, el=b26_OUT),
    # her hand on his back: up and down, then resting
    b26_back0=P(**b26_F, lean=.14, side=-.10, curl=.5, nod=.18, yaw=-.5, tw=-.25, hands=[(.27, .12, .58), (.39, -.287, .67)]),
    b26_back1=P(**b26_F, lean=.17, side=-.12, curl=.6, nod=.22, yaw=-.5, tw=-.25, hands=[(.27, .12, .58), (.33, -.287, .53)]),
    b26_backs=P(**b26_F, lean=.14, side=-.18, tilt=.15, curl=.5, nod=.20, yaw=-.4, tw=-.25, hands=[(.27, .12, .58), (.33, -.24, .63)]),
    b26_backs1=P(**b26_F, lean=.17, side=-.19, tilt=.15, curl=.6, nod=.24, yaw=-.4, tw=-.25, hands=[(.27, .12, .58), (.31, -.24, .54)]),
    b26_backq=P(**b26_F, lean=.08, side=-.09, curl=.3, nod=.05, yaw=-.4, tw=-.2, hands=[(.27, .12, .58), (.22, -.32, .56)]),
    # the cup
    b26_hold=P(**b26_F, lean=.18, curl=.6, nod=.30, hands=sym(.36, .105, .60), el=b26_DN),
    b26_smell=P(**b26_F, lean=.20, curl=.6, nod=.26, hands=sym(.37, .105, .65), el=b26_DN),
    b26_sip=P(**b26_F, lean=.02, curl=.3, nod=-.22, hands=sym(.205, .105, .78), el=b26_OUT),
    b26_burnt=P(hip=(-.07, 0, .15), feet=[(.52, .14, 0), (.46, -.14, .12)], toe=(0, -.2), lean=-.28, curl=-.4, nod=-.42, hands=[(.42, .13, .58), (-.02, -.02, .82)], el=b26_OUT),
    b26_fan0=P(**b26_F, lean=-.14, curl=.1, nod=-.12, hands=[(.42, .13, .57), (.13, -.03, .80)], el=b26_OUT),
    b26_fan1=P(**b26_F, lean=-.12, curl=.1, nod=-.08, hands=[(.42, .13, .57), (.21, -.20, .78)], el=b26_OUT),
    b26_look=P(**b26_F, lean=.14, curl=.6, nod=.42, hands=sym(.36, .105, .62), el=b26_DN),
    b26_tell=P(**b26_F, lean=-.04, side=.10, tw=.25, yaw=.8, curl=.2, nod=-.04, hands=sym(.37, .105, .60), el=b26_DN),
    # she sits beside him, turns, takes it, drinks
    b26_warm=P(**b26_F, lean=.14, curl=.6, nod=.08, hands=b26_HUG, el=b26_OUT),
    b26_jstart=P(**b26_F, lean=-.16, side=-.05, tw=-.20, yaw=-.6, curl=-.2, nod=-.10, hands=b26_HUG, el=b26_OUT),
    b26_jturn=P(**b26_F, lean=-.06, side=-.15, tw=-.45, yaw=-.9, curl=.2, nod=.12, hands=b26_HUG, el=b26_OUT),
    b26_lift=P(**b26_F, lean=.04, side=-.12, tw=-.40, yaw=-.3, curl=.2, nod=.05, hands=[(.27, -.24, .86), (.12, -.38, .86)], el=b26_DN),
    b26_reach=P(**b26_F, lean=.12, side=-.17, tw=-.55, yaw=-.5, curl=.3, nod=.25, hands=[(.11, -.50, .70), (-.11, -.50, .70)], el=[(0, .3, -1)] * 2),
    b26_bring=P(**b26_F, lean=.12, side=-.08, tw=-.20, curl=.4, nod=.25, hands=[(.34, .04, .68), (.29, -.17, .68)], el=b26_DN),
    b26_low=P(**b26_F, lean=.12, side=-.17, tilt=.12, curl=.5, nod=.12, hands=sym(.35, .105, .60), el=b26_DN),
    # his hands are empty, he looks at them, at her, and leans over
    b26_empty=P(**b26_F, lean=.12, curl=.4, nod=.34, hands=sym(.40, .17, .60), el=b26_DN),
    b26_turn=P(**b26_F, lean=.04, side=.10, tw=.35, yaw=.9, nod=-.02, hands=sym(.38, .17, .57), el=b26_DN),
    b26_lean=P(**b26_F, lean=.12, side=.25, tilt=-.15, tw=.08, curl=.5, nod=.08, hands=b26_HUG, el=b26_OUT))
BUSY = {"b26_cry0", "b26_cry1", "b26_cry2", "b26_side", "b26_side1", "b26_up", "b26_quiet", "b26_back0", "b26_back1", "b26_backs", "b26_backs1", "b26_backq", "b26_hold", "b26_smell", "b26_sip", "b26_burnt", "b26_fan0", "b26_fan1", "b26_look", "b26_tell", "b26_warm", "b26_jstart", "b26_jturn", "b26_lift", "b26_reach", "b26_bring", "b26_low", "b26_empty", "b26_turn", "b26_lean"}
def b26_on(x, y, deg, first, *K):
    """somebody who stays on one place: (second, pose, how long)"""
    return [(-1, first, x, y, deg)] + [(t, p, x, y, deg, d) for t, p, d in K]
def b26_during(a, b):
    """start time of an effect that also ends (snow and rain at the window have no end of their own)"""
    return type("b26_During", (float,), {"__rsub__": lambda s, o: -1. if o >= b else o - a})(a)
def b26_fall(kind, a, b, n): return dict(k="panefall", kind=kind, t=b26_during(a, b), dur=round(b - a, 2), n=n)
b26_CUP = TR((.035, 0, .045)) @ RZ(PI)                                   # the mug stands out of the hands, so one sees it
b26_CUPT = TR((.035, 0, .045)) @ RY(-.50) @ RZ(PI)                       # tilted to the mouth
b26_CUPL = TR((.035, -.105, .045)) @ RZ(PI)                              # the same place, held by the left hand only
b26_CUPJ = TR((0, -.03, 0)) @ RZ(PI)                                     # taken over by her
b26_Y, b26_J = (.22, -.40, 0), (-.14, -.02, -12)                         # winter
b26_YB, b26_JB = (-.10, -.36, -6), (.30, .10, 0)                         # beside each other under the blankets
b26_CAM = ((-.95, -3.1, .95), (.0, -.25, .67), 42)                       # winter and rain: the same picture
b26_END = ((1.50, -2.95, .96), (.15, -.18, .67), 46)
b26_KIT = dict(show=("drying", "caphook"), wrap=dict(Y=1, J=1), glove=dict(Y=0), hatoff=dict(J=1), size=dict(cup=1.4))
SHOTS = [
    sh(word("s52", None, -1.2), "winter", "kitchen", hold(*b26_CAM, "he cries and does not ask it to stop"),
       dict(Y=b26_on(*b26_Y, "b26_cry0", (0, "b26_cry1", .16), (.22, "b26_cry0", .16), (.42, "b26_cry1", .16), (.64, "b26_cry2", .42), (1.10, "b26_cry1", .22), (1.38, "b26_cry0", .14), (1.54, "b26_side", .55), (2.18, "b26_side1", .20)),
            J=b26_on(*b26_J, "b26_back0", (0, "b26_back1", .50), (.60, "b26_back0", .50), (1.15, "b26_back1", .35), (1.55, "b26_backs", .55))),
       look="kitwinter", show=("caphook",), clock=16.6, pane="winter", glove=dict(Y=0), hatoff=dict(J=1), fx=[dict(k="panefall", t=0, kind="snow")]),
    sh(word("s52", "This", -.1), "rain", "kitchen", hold(*b26_CAM, "a whole winter goes by in one place"),
       dict(Y=b26_on(*b26_Y, "b26_side1", (.05, "b26_side", .22), (.36, "b26_side1", .18), (.62, "b26_side", .32), (1.08, "b26_side1", .28), (1.45, "b26_side", .55), (2.45, "b26_up", .95), (3.65, "b26_quiet", .75)),
            J=b26_on(*b26_J, "b26_backs", (.40, "b26_backs1", .60), (1.15, "b26_backs", .70), (2.50, "b26_backq", .95))),
       look=("kitwinter", "kitspring", 1.2, 3.8), later="snow, rain, sun: the whole winter", show=("caphook",), clock=[(0, 16.6), (.7, 16.6), (4.2, 28.6)], pane="winter", swap=[(2.7, "pane_winter", "pane_day"), (3.4, "pane_day", "pane_spring")], fire=[(0, .9), (1.2, .9), (3.8, .5)], glove=dict(Y=0), hatoff=dict(J=1),
       fx=[b26_fall("snow", 0, 1.35, 20), b26_fall("snow", 0, 1.05, 20), b26_fall("snow", 0, .75, 20), b26_fall("rain", .95, 3.0, 30), b26_fall("rain", 1.3, 2.7, 40)]),
    sh(sec(363.8), "drying", "kitchen", travel([(0, (1.55, -.06, 1.53), (1.555, .50, 1.535), 45), (.30, (1.55, -.16, 1.52), (1.545, .50, 1.525), 45), (1, *b26_END)], "the question mark has run away, and below it they sit"),
       dict(Y=b26_on(*b26_YB, "b26_hold", (1.3, "b26_smell", .7)), J=b26_on(*b26_JB, "b26_warm")), look="kitwarm", hold=dict(cup=[(0, ("Y", "both", b26_CUP))]), fx=[dict(k="steam", t=0, at=("Y", "L"), size=.75, n=6)], **b26_KIT),
    sh(word("s53", None, -1.5), "sip", "kitchen", hold((1.22, -2.55, .86), (.08, -.16, .60), 60, "the first hot thing in ten years that burns him"),
       dict(Y=b26_on(*b26_YB, "b26_smell", (.10, "b26_sip", .50), (.84, "b26_burnt", .13), (1.16, "b26_fan0", .20), (1.38, "b26_fan1", .14), (1.54, "b26_fan0", .14), (1.72, "b26_look", .45), (2.38, "b26_tell", .45), (3.05, "b26_look", .50)),
            J=b26_on(*b26_JB, "b26_warm", (.94, "b26_jstart", .20), (1.40, "b26_jturn", .50))), look="kitwarm",
       hold=dict(cup=[(0, ("Y", "both", b26_CUP)), (.35, ("Y", "both", b26_CUPT), .25), (.84, ("Y", "hangL", b26_CUPL), .12), (2.08, ("Y", "both", b26_CUP), .15)]), fx=[dict(k="steam", t=0, at=("Y", "L"), size=.75, n=6)], **b26_KIT),
    sh(word("s54", None, -1.0), "good", "kitchen", hold((1.55, -2.85, .95), (.22, -.18, .68), 50, "one word, one cup, and nobody has to say more"),
       dict(Y=b26_on(*b26_YB, "b26_look", (.52, "b26_empty", .25), (1.05, "b26_turn", .40), (2.55, "b26_lean", .80)),
            J=b26_on(*b26_JB, "b26_jturn", (.12, "b26_reach", .36), (.60, "b26_lift", .24), (.90, "b26_bring", .38), (1.45, "b26_sip", .45), (2.30, "b26_low", .60))), look="kitwarm",
       hold=dict(cup=[(0, ("Y", "both", b26_CUP)), (.50, ("J", "both", b26_CUPJ), .10), (.90, ("J", "both", b26_CUP), .30), (1.65, ("J", "both", b26_CUPT), .25), (2.25, ("J", "both", b26_CUP), .30)]), fx=[dict(k="steam", t=.8, at=("J", "L"), size=.75, n=6)], **b26_KIT),
]
