"""Part b25: the scenes pushup, slip, empty, again, backs, shakes. Everything in ../shots.py can be used here as it is. New names begin with b25_ . See studio/tools/parts.py."""
import motion
from storykit import P, PO, sym
from cinema import *
b25_up = [(-.3, .35, 1.)] * 2                                            # elbows up: the forearm comes over the rim of the ice from above and does not cut through it
def b25_way(hand, keys, end=99, step=.066):
    """a hand travels through points of the WORLD: keys = [(second, (x, y, z)), ...]. Many short holds that melt into each other, so it moves evenly and really stays on what it holds"""
    o, t = [(-1 if keys[0][0] <= 0 else keys[0][0], end, hand, keys[0][1])], keys[0][0] + step
    while t < keys[-1][0] + step:
        i = max(j for j, k in enumerate(keys) if k[0] <= t); a, b = keys[i], keys[min(i + 1, len(keys) - 1)]; u = 0 if a is b else ss((t - a[0]) / (b[0] - a[0])); o.append((round(t, 3), end, hand, tuple(round(p + (q - p) * u, 4) for p, q in zip(a[1], b[1])))); t += step
    return o
def b25_pair(keys, w, **k): return b25_way("L", [(t, (x, w, z)) for t, x, z in keys], **k) + b25_way("R", [(t, (x, -w, z)) for t, x, z in keys], **k)
def b25_shiver(hand, p, d, t0, t1, per=.20):
    """the hand trembles around the point p, d = how far"""
    o, t, s = [], t0, 1
    while t < t1: o.append((round(t, 3), round(t, 3), hand, tuple(round(a + b * s, 4) for a, b in zip(p, d)))); t += per / 2 * (1 + .12 * s); s = -s
    return o
def b25_quake(t0, t1, z=0., h=.012): return [(round(t0 + .0667 * j, 3), z + h * (j % 2)) for j in range(int((t1 - t0) / .0667))]
def b25_ft(x): return [(.30 - x, .14, .10), (.30 - x, -.14, .12)]          # his feet hang in the water at one place, wherever the body is
b25_side = P(hip=(0, 0, .14), lean=1.46, curl=.8, nod=.30, yaw=1.0, feet=two((-.94, .09, .04), (-.90, .19, .07)), toe=(1.2, 1.2), hands=two((.44, .36, .06), (.38, .30, .16)), el=[(-.4, 1., .2), (-.4, -1., .3)])
b25_side1 = dict(b25_side, lean=1.30, curl=1.8, nod=.80, feet=two((-.88, .14, .04), (-.84, .25, .07)), hands=two((.36, .30, .08), (.32, .24, .18)))
b25_wat = dict(hip=(-.05, 0, .82), el=b25_up)                            # he in the water of the hole
b25_hold = P(hip=(0, 0, .13), lean=1.42, nod=-.85, feet=sym(-.92, .12, .03), toe=(1.4, 1.4), hands=sym(.95, .10, .10), el=[(-.1, 1., -.05), (-.3, .7, .5)])
b25_push = P(hip=(-.05, 0, .82), lean=.40, curl=.3, nod=-.15, hands=sym(.56, .14, 1.16))
POSES = dict(
    # ---- Juno comes out of the hole, lies on her side and coughs
    b25_j0=P(hip=(0, 0, -.17), lean=.95, nod=-.45, hands=sym(.86, .18, .06), feet=sym(-.263, .10, -.90), el=b25_up), b25_j1=P(hip=(0, 0, .11), lean=1.30, nod=-.50, hands=sym(.60, .20, .06), feet=sym(-.684, .10, -.66), el=b25_up),
    b25_j2=P(hip=(0, 0, .12), lean=1.42, nod=-.40, hands=sym(.86, .18, .06), feet=sym(-.916, .11, .07), toe=(1.2, 1.2), el=b25_up), b25_side=b25_side, b25_side1=b25_side1,
    # ---- he
    b25_ya=dict(b25_push, feet=b25_ft(.06)), b25_yb=dict(b25_push, feet=b25_ft(.42)), b25_yc=dict(b25_push, feet=b25_ft(.00)), b25_yd=dict(b25_push, lean=.62, curl=.5, nod=.10, hands=sym(.57, .13, 1.06), feet=b25_ft(.44)),
    b25_yhang=P(**b25_wat, lean=.25, curl=.6, nod=.10, hands=sym(.55, .17, 1.45), feet=b25_ft(.60)), b25_yslip=P(**b25_wat, lean=.12, side=-.12, tilt=.20, nod=-.20, hands=two((.25, .22, .80), (.55, -.17, 1.60)), feet=b25_ft(.57)), b25_ysink=P(**b25_wat, lean=-.05, nod=-.50, hands=two((.15, .24, 1.0), (.36, -.14, 1.75)), feet=b25_ft(.50)),
    b25_ycome=P(**b25_wat, lean=.10, nod=.35, hands=two((.12, .24, .90), (.40, -.10, 1.70)), feet=b25_ft(.56)), b25_ygasp=P(**b25_wat, lean=.0, curl=-.4, nod=-.50, hands=two((.12, .24, .90), (.55, -.10, 1.50)), feet=b25_ft(.54)), b25_yweak=P(**b25_wat, lean=.20, curl=.6, nod=.12, tilt=.12, hands=two((.45, .24, 1.40), (.55, -.10, 1.40)), feet=b25_ft(.52)),
    # ---- Juno at the edge: one arm hangs over the rim into the water, then she draws back
    b25_reach=P(hip=(0, 0, .13), lean=1.40, nod=-.30, feet=sym(-.92, .14, .03), toe=(1.4, 1.4), hands=two((.77, .23, -.22), (.44, -.22, .07)), el=[(1., .25, .6), (-.3, .8, .5)]), b25_pull=dict(b25_hold, hip=(0, 0, .16), lean=1.30, nod=-.75, feet=two((-.86, .16, .03), (-.92, -.12, .03))), b25_hold=b25_hold, b25_bow=dict(b25_hold, nod=-.62, tilt=.10),
    # ---- on her back she lifts her head and turns it to him
    b25_look=P(hip=(0, 0, .13), lean=-1.10, side=-.24, curl=.6, nod=.40, tilt=.35, yaw=-.7, feet=sym(.80, .12, .02), hands=two((-.34, .44, .06), (-.10, -.36, .08)), el=[(-.6, .8, .1), (0, 1, .1)]))
BUSY = {"b25_j0", "b25_j1", "b25_j2", "b25_side", "b25_side1", "b25_ya", "b25_yb", "b25_yc", "b25_yd", "b25_yhang", "b25_yslip", "b25_ysink", "b25_ycome", "b25_ygasp", "b25_yweak", "b25_reach", "b25_pull", "b25_hold", "b25_bow", "b25_look"}
b25_JL = [(1.10, (.93, -.28, -.27)), (1.45, (.94, -.27, -.08)), (1.80, (.94, -.23, .12)), (2.20, (1.02, -.21, .15)), (2.60, (1.07, -.20, .11))]; b25_YR = [(.07, .07, -.05)] * 3 + [(.09, .08, -.05), (.09, .08, -.04)]; b25_JR = (1.20, -.09, .185); b25_D = (.007, .003, .006)
# snow that lies on them and is shaken off: where it lies, when it falls, where it ends
b25_SNOW = [((1.93, -.10, .235), .35, (1.70, -.05, .03)), ((2.00, -.34, .235), .75, (2.20, -.62, .03)), ((1.86, -.72, .205), .20, (1.66, -.70, .03)), ((2.05, -.95, .190), .95, (2.24, -1.02, .03)), ((2.86, -.12, .225), .55, (3.10, -.06, .03)), ((2.92, -.36, .225), .15, (3.14, -.44, .03)), ((2.79, -.75, .195), .85, (2.58, -.80, .03)), ((2.98, -.92, .185), .45, (3.18, -.98, .03)),
            ((1.98, -.20, .235), .60, (1.74, -.22, .03)), ((1.91, -.42, .230), .10, (1.70, -.40, .03)), ((1.84, -.90, .195), .70, (1.68, -.98, .03)), ((2.04, -.70, .200), .30, (2.20, -.80, .03)), ((2.91, -.24, .225), .80, (3.10, -.26, .03)), ((2.84, -.44, .220), .40, (2.66, -.58, .03)), ((2.96, -.68, .195), .25, (3.16, -.70, .03)), ((2.80, -1.00, .180), .65, (2.62, -1.06, .03))]
def b25_lie(end=False): return {f"snowball{i + 1}": [(0, (*c, 150, 90, 40 * i))] if end else [(0, (*a, 0, 0, 40 * i))] + [(max(.01, t - .24) + .06 * j, (a[0] + .02 * (-1) ** j, a[1] + .01 * (-1) ** j, a[2] + .012 * (j % 2), 0, 0, 40 * i)) for j in range(4)] + [(t + .10, ((a[0] + c[0] * 2) / 3, (a[1] + c[1]) / 2, a[2] - .02, 60, 40, 40 * i)), (t + .22, (*c, 150, 90, 40 * i))] for i, (a, t, c) in enumerate(b25_SNOW)}
b25_size = {f"snowball{i + 1}": (.85, .60, .75, .50, .68)[i % 5] for i in range(16)}; b25_JOIN = (2.415, -.47, .08); b25_SKY = (1.83, -.02, .74)
def b25_joined(t1): return dict(Y=[(-1, 99, "L", b25_JOIN)] + b25_shiver("L", b25_JOIN, (.012, .016, .010), 0, t1), J=[(-1, 99, "R", b25_JOIN)] + b25_shiver("R", b25_JOIN, (.012, .016, .010), 0, t1))
SHOTS = [
    sh(sec(338), "pushup", "lake", push((1.95, -2.55, .72), (1.25, 0, .14), 40, "she comes out first, that was the whole point: we go along with her", to=((2.20, -2.30, .66), (1.74, .02, .12), 39), t=(.1, .85)), dict(
        Y=[st("b25_ya", .06, 0, 0), (.12, "b25_yb", .42, 0, 0, .50), (.68, "b25_yc", .00, 0, 0, .42), (1.25, "b25_yd", .44, 0, 0, .45), (1.85, "b25_yhang", .60, 0, 0, .7)],
        J=[st("b25_j0", .66, 0, 0), (.12, "b25_j1", 1.06, 0, 0, .50), (.72, "b25_j2", 1.28, 0, 0, .42), (1.25, "u_hand", 1.95, 0, 0, .45), (1.72, "b25_side", 2.30, .10, 10, .50), (2.26, "b25_side1", 2.30, .10, 10, .14), (2.42, "b25_side", 2.30, .10, 10, .28), (2.74, "b25_side1", 2.30, .10, 10, .14)]), look="lakelow",
        z=dict(Y=[(0, -1.20), (.12, -1.20), (.62, -1.0), (1.15, -1.05), (1.25, -1.05), (1.70, -.95), (2.1, -1.10), (3.0, -1.42)], J=[(0, 0), (1.15, 0), (1.30, .05), (1.75, .05), (2.15, 0)]),
        cling=dict(Y=b25_pair([(0, .60, -.02), (.12, .60, -.02), (.62, 1.0, .14), (.80, .92, .16), (1.12, .40, .11), (1.25, .40, .11), (1.70, 1.12, .09), (1.92, 1.14, .06)], .15), J=[q for h, y, a, b in (("L", .18, (2.42, .36, .12), (2.65, .51, .06)), ("R", -.18, (2.48, .02, .06), (2.61, .44, .15))) for q in b25_way(h, [(0, (1.50, y, .06)), (.58, (1.50, y, .06)), (.76, (1.72, y, .16)), (.95, (1.95, y, .07)), (1.62, (1.95, y, .07)), (1.90, a), (2.16, b)])]),
        glove=dict(Y=0), hatoff=dict(J=1), frost=1, fx=[snow(70), dict(k="splash", t=0, at=(.55, 0, -.12), size=.7), dict(k="splash", t=1.22, at=(.70, 0, -.12), size=.5, n=14), dict(k="ring", t=1.9, at=(.60, 0, -.15), size=.5, flat=1, col="#d8ecfa", dur=1.2), breath("J", .62)]),
    sh(sec(341), "slip", "lake", hold((2.02, -.92, .36), (.98, -.02, .04), 45, "one hand lets go, then the other, and we cannot reach them"), dict(
        Y=[st("b25_yhang", .60, 0, 0), (.70, "b25_yslip", .57, 0, 0, .40), (1.30, "b25_ysink", .50, 0, 0, .45)], J=[st("b25_side", 2.30, .10, 10), (.25, "b25_side1", 2.30, .10, 10, .14), (.42, "b25_side", 2.30, .10, 10, .3)]), look="lakelow", z=dict(Y=[(0, -1.42), (.55, -1.44), (.85, -1.55), (1.25, -1.62), (1.50, -1.82), (1.72, -2.15), (1.95, -2.8)]),
        cling=dict(Y=b25_way("L", [(0, (1.14, .15, .06)), (.22, (1.14, .15, .06)), (.32, (1.11, .15, .06)), (.44, (1.10, .15, .06)), (.60, (1.02, .16, .05)), (.72, (.90, .18, -.10)), (.86, (.80, .20, -.45))]) + b25_way("R", [(0, (1.14, -.15, .06)), (.72, (1.14, -.15, .06)), (.84, (1.10, -.15, .06)), (1.10, (1.09, -.15, .06)), (1.22, (1.05, -.16, .06)), (1.36, (1.04, -.16, .05)), (1.54, (.94, -.17, .0)), (1.72, (.84, -.17, -.24)), (1.86, (.78, -.16, -.6))])),
        glove=dict(Y=0), hatoff=dict(J=1), frost=1, fingers=dict(Y="open"), fx=[snow(60), dict(k="ring", t=.78, at=(.82, .18, -.15), size=.35, flat=1, col="#d8ecfa", dur=1.0), dict(k="ring", t=1.70, at=(.82, -.16, -.15), size=.45, flat=1, col="#d8ecfa", dur=1.2), dict(k="ring", t=1.45, at=(.62, 0, -.15), size=.5, flat=1, col="#d8ecfa", dur=1.2)]),
    sh(sec(343), "empty", "lake", hold((1.55, -2.0, .98), (.05, .08, -.10), 50, "nothing happens for as long as we can bear it"), dict(), look="lakelow", fx=[snow(80)] + [dict(k="ring", t=t, at=(.76, -.10, -.15), size=z, flat=1, col="#d8ecfa", dur=1.3) for t, z in ((-.5, .5), (-.15, .42), (.2, .32), (.55, .2))]),
    sh(word("s50", None, -.1), "again", "lake", hold(*GRIPCAM(EDGE), "the third time it is her who does not let go"), dict(
        J=[st("b25_reach", 1.66, -.06, 180), (1.15, "b25_pull", 1.86, -.06, 180, .62), (1.92, "b25_hold", 2.05, -.06, 180, .62), (3.4, "b25_bow", 2.05,-.06, 180, .9)],
        Y=[st("b25_ycome", .56, -.02, 0), (2.45, "b25_ygasp", .54, -.02, 0, .5), (3.5, "b25_yweak", .52, -.02, 0, .7)]), look="lakelow", z=dict(Y=[(0, -2.0), (1.1, -2.0), (1.8, -1.72), (2.5, -1.58), (3.3, -1.42), (4.4, -1.32)]),
        cling=dict(J=b25_way("L", [(0, (.93, -.28, -.24)), (.35, (.84, -.33, -.24)), (.70, (.99, -.26, -.23)), (.95, (.93, -.28, -.27))] + b25_JL) + b25_way("R", [(0, (1.24, .16, .07)), (2.20, (1.24, .16, .07)), (2.38, (1.23, .07, .18)), (2.58, b25_JR)]) + b25_shiver("L", b25_JL[-1][1], b25_D, 2.9, 5) + b25_shiver("R", b25_JR, b25_D, 2.9, 5),
                   Y=b25_way("R", [(t, tuple(a + b for a, b in zip(p, q))) for (t, p), q in zip(b25_JL, b25_YR)]) + b25_way("L", [(3.5, (.88, .26, -.05)), (3.8, (1.02, .25, .14)), (4.0, (1.12, .25, .06))]) + b25_shiver("R", EDGE, b25_D, 2.9, 5)),
        glove=dict(Y=0), hatoff=dict(J=1), fingers=dict(Y="grip", J="grip"), ache=[(0, 0), (1.3, 0), (2.4, .22)], fx=[snow(60), dict(k="ring", t=.05, at=(.90, -.30, -.15), size=.35, flat=1, col="#d8ecfa", dur=1.), dict(k="ring", t=.65, at=(.95, -.28, -.15), size=.35, flat=1, col="#d8ecfa", dur=1.), dict(k="ring", t=1.75, at=(.66, .0, -.17), size=.32, flat=1, col="#d8ecfa", dur=.8), breath("J", .8), dict(breath("Y", .9), t=2.6)]),
    # ==== 12 it still hurts
    sh(word("s51", None, -.1), "backs", "lake", push((2.41, -.54, 2.85), (2.41, -.38, 0), 38, "they shake, and shaking means alive", by=.12), dict(Y=[st("i_backshake", 1.95, -.45, -90)], J=[st("i_backshake@.93+.05", 2.88, -.45, -90)]), look="lakedusk", noblob=0, glove=dict(Y=0), hatoff=dict(J=1), lay=b25_lie(), size=b25_size, z=dict(Y=b25_quake(0, 2), J=b25_quake(.03, 2)), cling={n: q + r for (n, q), r in zip(b25_joined(2).items(), ([(-1, 99, "R", (1.50, -.48, .08))] + b25_shiver("R", (1.50, -.48, .08), (.026, .020, .014), 0, 2, .19), [(-1, 99, "L", (3.29, -.46, .08))] + b25_shiver("L", (3.29, -.46, .08), (.026, .020, .014), .04, 2, .21)))}, fx=[snow(60), breath("Y", .8), breath("J", .9)]),
    sh(word("s51", "You'd", -.1), "shakes", "lake", hold((.12, -1.08, .46), (1.95, -.16, .50), 38, "he looks at a shaking hand as if it were a present"), dict(Y=[st("i_backshake", 1.95, -.45, -90), (.35, "i_backup", 1.95, -.45, -90, 1.0), (1.4, "i_backupshake", 1.95, -.45, -90, .1)], J=[st("i_backshake@.93+.05", 2.88, -.45, -90), (2.5, "b25_look", 2.88, -.45, -90, .8)]), look="lakedusk", noblob=0, glove=dict(Y=0), hatoff=dict(J=1), ache=.25, fingers=dict(Y="open"), lay=b25_lie(True), size=b25_size, z=dict(Y=b25_quake(0, 4.6), J=b25_quake(.03, 4.6)),
        cling=dict(Y=b25_joined(5)["Y"] + [(1.1, 99, "R", b25_SKY)] + b25_shiver("R", b25_SKY, (.014, .042, .016), 1.2, 5, .19) + [(-1, .45, "R", (1.50, -.48, .08))], J=b25_joined(5)["J"] + [(-1, 2.6, "L", (3.29, -.46, .08))]), fx=[snow(40), breath("Y", .8), breath("J", .95), dict(k="halo", t=-2, at=(30, 14.4, 12.6), dz=0, r=1.6, dur=.1), dict(k="halo", t=-2, at=(30, 14.4, 12.6), dz=0, r=.45, dur=.1)]),
]
