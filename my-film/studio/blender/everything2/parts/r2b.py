"""Part r2b: the scenes dive, again. Everything in ../shots.py can be used here as it is. New names begin with r2b_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    r2b_leap=P(hip=(.25, 0, .90), lean=1.80, nod=.15, hands=two((1.13, .12, .40), (1.13, -.12, .36)), feet=two((-.605, .10, 1.30), (-.75, -.10, .80)), toe=(2.6, 2.1)),       # pushes off: arms ahead, both legs stretched, one higher than the other
    r2b_coil=P(hip=(-.08, 0, .70), lean=.62, curl=.6, nod=-.05, hands=[(.24, .27, .82), (.28, -.29, .82)], feet=A.APART),      # crouches, the arms already swing forward
    r2b_down=P(hip=(.25, 0, .90), lean=2.85, curl=.1, nod=.2, hands=two((.60, .09, -.10), (.62, -.09, -.12)), feet=two((-.056, .10, 1.745), (-.363, -.10, 1.592)), toe=(3.0, 2.7)))      # straight down, the legs follow
BUSY = {"r2b_coil", "r2b_leap", "r2b_down"}
r2b_reg = [A.AIRY.update({"r2b_leap", "r2b_down"})]
def r2b_z(t):
    """height of the dive: one curve up and down without a stop, taken off the height of the hips in the pose"""
    u = t - .947; h = -.15 + 2.4 * u - 4.9 * u * u if t < 1.192 else .144 - 7.5 * (t - 1.192) ** 2; return round(h - mix(.70, .90, ss(clamp(u / .18))), 4)
SHOTS = [
    sh(sec(292), "dive", "lake", push((2.20, -1.70, .84), (.18, .10, .28), 42, "he goes where it hurts, and we stay behind with his glove", to=((1.95, -1.65, 1.25), (.05, .28, -.02), 42), t=(.55, 1.)),
       dict(Y=[(-1, "b20_yank1", 0, 0, -45)] + b20_on(0, 0, 0, "b20_air", (.05, "b20_air", .46), (.66, "r2b_coil", .27))[1:] + [(.947, "r2b_leap", -.28, 0, 0, .18), (1.127, "r2b_down", -.10, 0, 0, .33)]),
       look="lakelow", blur=.5, z=dict(Y=[(0, INW), (.947, INW)] + [(round(.967 + i / 60, 4), r2b_z(.967 + i / 60)) for i in range(50)]), glove=dict(Y=0), lay=dict(glove1=[(0, b20_LIES)]), ache=.8, fingers=dict(Y="open"),
       fx=[snow(60), dict(k="splash", t=1.20, at=(.62, 0, -.10), size=.8), dict(k="splash", t=1.50, at=(.15, 0, -.10), size=.6), dict(k="ring", t=1.85, at=(.12, 0, -.15), size=.7, flat=1, col="#d8ecfa", dur=1.5), breath("Y", .8, dur=.9)]),
    sh(word("s50", None, -.1), "again", "lake", hold(*GRIPCAM(EDGE), "the third time it is her who does not let go"), dict(
        J=[st("b25_reach", 1.66, -.06, 180), (1.15, "b25_pull", 1.86, -.06, 180, .62), (1.92, "b25_hold", 2.05, -.06, 180, .62), (3.4, "b25_bow", 2.05,-.06, 180, .9)],
        Y=[st("r1q_ycome", .56, -.02, 0), (2.45, "r1q_ygasp", .54, -.02, 0, .5), (3.5, "r1q_yweak", .52, -.02, 0, .7)]), look="lakelow", z=dict(Y=[(0, -2.0), (1.1, -2.0), (1.8, -1.72), (2.5, -1.58), (3.3, -1.42), (4.4, -1.32)]),
        cling=dict(J=b25_way("L", [(0, (.93, -.28, -.24)), (.35, (.84, -.33, -.24)), (.70, (.99, -.26, -.23)), (.95, (.93, -.28, -.27))] + b25_JL) + b25_way("R", [(0, (1.24, .16, .07)), (2.20, (1.24, .16, .07)), (2.38, (1.23, .07, .18)), (2.58, b25_JR)]) + b25_shiver("L", b25_JL[-1][1], b25_D, 2.9, 5) + b25_shiver("R", b25_JR, b25_D, 2.9, 5),
                   Y=b25_way("R", [(t, tuple(a + b for a, b in zip(p, q))) for (t, p), q in zip(b25_JL, r1q_YR)]) + b25_way("L", [(3.5, (.88, .26, -.05)), (3.8, (1.02, .25, .14)), (4.0, (1.12, .25, .06))]) + b25_shiver("R", r1q_HAND, b25_D, 2.9, 5)),
        glove=dict(Y=0), hatoff=dict(J=1), frost=[(0, 1), (r1q_T - .002, 1), (r1q_T, 0)], lay={f"snowball{i + 1}": r1q_chip(i, *q[:3]) for i, q in enumerate(r1q_ICE)}, size={f"snowball{i + 1}": q[3] for i, q in enumerate(r1q_ICE)}, fingers=dict(Y="grip"), ache=[(0, 0), (1.3, 0), (2.4, .22)], fx=[snow(60), dict(k="dust", t=r1q_T, at=(.90, -.22, .06), n=9, size=.30, col="#eef6fd"), dict(k="ring", t=r1q_T + .36, at=(.86, -.28, -.15), size=.35, flat=1, col="#d8ecfa", dur=1.),dict(k="ring", t=.05, at=(.90, -.30, -.15), size=.35, flat=1, col="#d8ecfa", dur=1.), dict(k="ring", t=.65, at=(.95, -.28, -.15), size=.35, flat=1, col="#d8ecfa", dur=1.), dict(k="ring", t=1.75, at=(.66, .0, -.17), size=.32, flat=1, col="#d8ecfa", dur=.8), breath("J", .8), dict(breath("Y", .9), t=2.6)]),
]
