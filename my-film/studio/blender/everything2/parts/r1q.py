"""Part r1q: the scenes again, backs, rain, drying, sip, good. Everything in ../shots.py can be used here as it is. New names begin with r1q_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
r1q_DN = [(-.4, .6, -.7)] * 2                                             # elbows hang down and out, not up
POSES = dict(
    r1q_ycome=dict(POSES_2_["b25_ycome"], el=r1q_DN), r1q_ygasp=dict(POSES_2_["b25_ygasp"], el=r1q_DN), r1q_yweak=dict(POSES_2_["b25_yweak"], el=r1q_DN),
    r1q_pat=P(**b26_F, lean=.15, side=-.15, tilt=.16, curl=.5, nod=.18, yaw=-.4, tw=-.22, hands=[(.27, .12, .58), (.32, -.27, .68)]),                    # rain: her hand goes up his back once more
    r1q_rub=P(**b26_F, lean=.21, curl=.7, nod=.18, hands=[(.50, .08, .54), (.36, -.08, .46)], el=b26_OUT),                                             # drying: she warms her hands
    r1q_glance=P(**b26_F, lean=.08, side=-.08, tw=-.15, yaw=-.55, curl=.4, nod=.10, hands=[(.40, .07, .48), (.45, -.07, .52)], el=b26_OUT),              # and looks over to him
    r1q_deep=P(**b26_F, lean=.09, curl=.3, nod=.16, hands=sym(.34, .105, .66), el=b26_DN),                                                               # a breath in over the cup
    r1q_jlean=P(**b26_F, lean=.06, side=-.24, tw=-.45, tilt=.12, yaw=-.9, curl=.4, nod=.26, hands=[(.45, .06, .54), (.38, -.06, .45)], el=b26_OUT),      # sip: she leans over to see it
    r1q_rest=P(**b26_F, lean=.18, side=-.21, tilt=.20, curl=.7, nod=.24, hands=sym(.33, .105, .67), el=b26_DN))                                         # good: the head comes to rest, the cup under the chin
BUSY = {"r1q_ycome", "r1q_ygasp", "r1q_yweak","r1q_pat", "r1q_rub", "r1q_glance", "r1q_deep", "r1q_jlean", "r1q_rest"}
r1q_T = 3.0                                                              # again: the frost on his arm breaks off
r1q_YR = [(.05, .08, -.02), (.05, .08, .0)] + [(.06, .08, .015)] * 3; r1q_HAND = (1.13, -.12, .125)      # his hand lies behind her hand and above the rim, so nothing cuts through anything
r1q_ICE =[(.74, -.20, .02, .50), (.80, -.24, .05, .62), (.85, -.19, .09, .52), (.89, -.25, .03, .58), (.94, -.22, .09, .64), (.98, -.26, .04, .50), (1.02, -.23, .02, .44), (.78, -.18, .08, .44), (.91, -.26, .07, .40), (.83, -.26, .01, .46), (.96, -.20, .11, .42), (.71, -.23, .06, .48)]
def r1q_chip(i, x, y, z):
    """a piece of frost: nowhere, then on the arm, then it falls into the water. The first three come loose a little earlier"""
    t = r1q_T - (.36, .24, .12)[i] if i < 3 else r1q_T; vx, vy, vz = .30 * math.sin(i * 2.3), -.10 - .12 * (i % 3), .45 + .12 * (i % 4)
    return [(0, AWAY + (0, 0, 0)), (t - .002, AWAY + (0, 0, 0))] + [(round(t + .05 * j, 3), (x + vx * .05 * j, y + vy * .05 * j, z + vz * .05 * j - 4.9 * (.05 * j) ** 2, 40 * i + 25 * j, 30 * j, 50 * i)) for j in range(10)] + [(t + .55, AWAY + (0, 0, 0))]
SHOTS = [
    sh(word("s50", None, -.1), "again", "lake", hold(*GRIPCAM(EDGE), "the third time it is her who does not let go"), dict(
        J=[st("b25_reach", 1.66, -.06, 180), (1.15, "b25_pull", 1.86, -.06, 180, .62), (1.92, "b25_hold", 2.05, -.06, 180, .62), (3.4, "b25_bow", 2.05,-.06, 180, .9)],
        Y=[st("r1q_ycome", .56, -.02, 0), (2.45, "r1q_ygasp", .54, -.02, 0, .5), (3.5, "r1q_yweak", .52, -.02, 0, .7)]), look="lakelow", z=dict(Y=[(0, -2.0), (1.1, -2.0), (1.8, -1.72), (2.5, -1.58), (3.3, -1.42), (4.4, -1.32)]),
        cling=dict(J=b25_way("L", [(0, (.93, -.28, -.24)), (.35, (.84, -.33, -.24)), (.70, (.99, -.26, -.23)), (.95, (.93, -.28, -.27))] + b25_JL) + b25_way("R", [(0, (1.24, .16, .07)), (2.20, (1.24, .16, .07)), (2.38, (1.23, .07, .18)), (2.58, b25_JR)]) + b25_shiver("L", b25_JL[-1][1], b25_D, 2.9, 5) + b25_shiver("R", b25_JR, b25_D, 2.9, 5),
                   Y=b25_way("R", [(t, tuple(a + b for a, b in zip(p, q))) for (t, p), q in zip(b25_JL, r1q_YR)]) + b25_way("L", [(3.5, (.88, .26, -.05)), (3.8, (1.02, .25, .14)), (4.0, (1.12, .25, .06))]) + b25_shiver("R", r1q_HAND, b25_D, 2.9, 5)),
        glove=dict(Y=0), hatoff=dict(J=1), frost=[(0, 1), (r1q_T - .002, 1), (r1q_T, 0)], lay={f"snowball{i + 1}": r1q_chip(i, *q[:3]) for i, q in enumerate(r1q_ICE)}, size={f"snowball{i + 1}": q[3] for i, q in enumerate(r1q_ICE)}, fingers=dict(Y="grip"), ache=[(0, 0), (1.3, 0), (2.4, .22)], fx=[snow(60), dict(k="dust", t=r1q_T, at=(.90, -.22, .06), n=9, size=.30, col="#eef6fd"), dict(k="ring", t=r1q_T + .36, at=(.86, -.28, -.15), size=.35, flat=1, col="#d8ecfa", dur=1.),dict(k="ring", t=.05, at=(.90, -.30, -.15), size=.35, flat=1, col="#d8ecfa", dur=1.), dict(k="ring", t=.65, at=(.95, -.28, -.15), size=.35, flat=1, col="#d8ecfa", dur=1.), dict(k="ring", t=1.75, at=(.66, .0, -.17), size=.32, flat=1, col="#d8ecfa", dur=.8), breath("J", .8), dict(breath("Y", .9), t=2.6)]),
    sh(word("s51", None, -.1), "backs", "lake", push((2.41, -.54, 2.85), (2.41, -.38, 0), 38, "they shake, and shaking means alive", by=.12), dict(Y=[st("i_backshake", 1.95, -.45, -90)], J=[st("i_backshake@.93+.05", 2.88, -.45, -90)]), look="lakedusk", later="she has pulled him out, the day has gone", noblob=0, glove=dict(Y=0), hatoff=dict(J=1), lay=b25_lie(), size=b25_size, z=dict(Y=b25_quake(0, 2), J=b25_quake(.03, 2)), cling={n: q + r for (n, q), r in zip(b25_joined(2).items(), ([(-1, 99, "R", (1.50, -.48, .08))] + b25_shiver("R", (1.50, -.48, .08), (.026, .020, .014), 0, 2, .19), [(-1, 99, "L", (3.29, -.46, .08))] + b25_shiver("L", (3.29, -.46, .08), (.026, .020, .014), .04, 2, .21)))}, fx=[snow(60), breath("Y", .8), breath("J", .9)]),
    sh(word("s52", "This", -.1), "rain", "kitchen", hold(*b26_CAM, "a whole winter goes by in one place"),
       dict(Y=b26_on(*b26_Y, "b26_side1", (.05, "b26_side", .22), (.36, "b26_side1", .18), (.62, "b26_side", .32), (1.08, "b26_side1", .28), (1.45, "b26_side", .55), (2.45, "b26_up", .95), (3.65, "b26_quiet", .75)),
            J=b26_on(*b26_J, "b26_backs", (.40, "b26_backs1", .60), (1.15, "b26_backs", .70), (2.50, "b26_backq", .95), (3.40, "r1q_pat", .75), (4.15, "b26_backq", .80))),
       look=("kitwinter", "kitspring", 1.2, 3.8), later="snow, rain, sun: the whole winter", show=("caphook",), clock=[(0, 16.6), (.7, 16.6), (4.2, 28.6)], pane="winter", swap=[(2.7, "pane_winter", "pane_day"), (3.4, "pane_day", "pane_spring")], fire=[(0, .9), (1.2, .9), (3.8, .5)], glove=dict(Y=0), hatoff=dict(J=1),
       fx=[b26_fall("snow", 0, 1.35, 20), b26_fall("snow", 0, 1.05, 20), b26_fall("snow", 0, .75, 20), b26_fall("rain", .95, 3.0, 30), b26_fall("rain", 1.3, 2.7, 40)]),
    sh(sec(363.8), "drying", "kitchen", travel([(0, (1.555, .24, 1.517), (1.555, .50, 1.518), 45), (.32, (1.552, .20, 1.516), (1.552, .50, 1.517), 45), (1, *b26_END)], "the question mark has run away, and below it they sit"),
       dict(Y=b26_on(*b26_YB, "b26_hold", (0, "r1q_deep", .65), (.65, "b26_hold", .65), (1.3, "b26_smell", .7)), J=b26_on(*b26_JB, "b26_warm", (0, "r1q_rub", .45), (.45, "b26_warm", .45), (.90, "r1q_rub", .45), (1.35, "r1q_glance", .60), (2.05, "b26_warm", .55))), look="kitwarm", later="an evening in spring", blur=.5, hold=dict(cup=[(0, ("Y", "both", b26_CUP))]), fx=[dict(k="steam", t=0, at=("Y", "L"), size=.75, n=6)], **b26_KIT),
    sh(word("s53", None, -1.5), "sip", "kitchen", hold((1.22, -2.55, .86), (.08, -.16, .60), 60, "the first hot thing in ten years that burns him"),
       dict(Y=b26_on(*b26_YB, "b26_smell", (.10, "b26_sip", .50), (.84, "b26_burnt", .13), (1.16, "b26_fan0", .20), (1.38, "b26_fan1", .14), (1.54, "b26_fan0", .14), (1.72, "b26_look", .45), (2.38, "b26_tell", .45), (3.05, "b26_look", .50)),
            J=b26_on(*b26_JB, "b26_warm", (.94, "b26_jstart", .20), (1.40, "b26_jturn", .50), (1.95, "r1q_jlean", .70), (2.75, "b26_jturn", .75))), look="kitwarm",
       hold=dict(cup=[(0, ("Y", "both", b26_CUP)), (.35, ("Y", "both", b26_CUPT), .25), (.84, ("Y", "hangL", b26_CUPL), .12), (2.08, ("Y", "both", b26_CUP), .15)]), fx=[dict(k="steam", t=0, at=("Y", "L"), size=.75, n=6)], **b26_KIT),
    sh(word("s54", None, -1.0), "good", "kitchen", hold((1.55, -2.85, .95), (.22, -.18, .68), 50, "one word, one cup, and nobody has to say more"),
       dict(Y=b26_on(*b26_YB, "b26_look", (.52, "b26_empty", .25), (1.05, "b26_turn", .40), (2.55, "b26_lean", .80)),
            J=b26_on(*b26_JB, "b26_jturn", (.12, "b26_reach", .36), (.60, "b26_lift", .24), (.90, "b26_bring", .38), (1.45, "b26_sip", .45), (2.30, "b26_low", .60), (2.95, "r1q_rest", .75), (3.75, "b26_low", .80))), look="kitwarm",
       hold=dict(cup=[(0, ("Y", "both", b26_CUP)), (.50, ("J", "both", b26_CUPJ), .10), (.90, ("J", "both", b26_CUP), .30), (1.65, ("J", "both", b26_CUPT), .25), (2.25, ("J", "both", b26_CUP), .30)]), fx=[dict(k="steam", t=.8, at=("J", "L"), size=.75, n=6)], **b26_KIT),
]
