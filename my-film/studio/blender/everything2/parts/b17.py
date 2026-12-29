"""Part b17: the scenes runs, here1, here2, here3. Everything in ../shots.py can be used here as it is. New names begin with b17_ . See studio/tools/parts.py.
Three blows in 2.4 seconds: every blow is already falling at the cut, breaks the ice in the fourth picture, and the rest of the scene is the search in the water."""
import motion
from storykit import P, PO, sym
from cinema import *
b17_K = dict(feet=sym(-.46, .11, .03), toe=(1.2, 1.2))                   # on both knees at the edge
b17_E = [(-.3, .9, .2)] * 2                                              # elbows to the outside while the arms are in the water
b17_POSES = dict(
    # one breath, then the weight goes back and down before he runs
    b17_gasp=P(lean=-.07, curl=-.5, nod=-.12, hands=[(.02, .24, .90), (.20, -.27, 1.24)]),
    b17_load=P(hip=(-.05, 0, .84), lean=.17, curl=.2, nod=-.08, hands=[(.16, .22, .92), (-.10, -.25, .88)]),
    # one fist
    b17_fist=P(**b17_K, hip=(-.10, 0, .47), lean=-.12, curl=-.3, nod=.25, tw=-.35, hands=[(.28, .24, .62), (-.02, -.24, 1.50)]),
    b17_in=P(**b17_K, hip=(-.08, 0, .42), lean=1.24, curl=.3, nod=-.25, tw=.20, hands=[(.10, .30, .07), (.68, -.10, -.03)], el=b17_E),
    b17_in1=P(**b17_K, hip=(-.08, 0, .41), lean=1.28, curl=.5, nod=-.05, tw=.20, hands=[(.10, .30, .07), (.62, -.32, -.07)], el=b17_E),
    b17_in2=P(**b17_K, hip=(-.07, 0, .41), lean=1.30, curl=.5, nod=-.10, tw=.25, hands=[(.10, .30, .07), (.68, .10, -.08)], el=b17_E),
    # both fists, harder
    b17_both=P(**b17_K, hip=(-.10, 0, .48), lean=-.18, curl=-.5, nod=.25, hands=sym(-.02, .13, 1.52)),
    b17_down=P(**b17_K, hip=(-.07, 0, .41), lean=1.28, curl=.3, nod=-.25, hands=sym(.68, .11, -.04), el=b17_E),
    b17_wide=P(**b17_K, hip=(-.07, 0, .39), lean=1.34, curl=.5, nod=-.05, hands=sym(.60, .32, -.08), el=b17_E),
    # to the shoulders in the water, then up with nothing in the hands
    b17_deep=P(**b17_K, hip=(-.06, 0, .33), lean=1.46, curl=.3, nod=-.30, hands=[(.70, .10, -.16), (.72, -.22, -.16)], el=b17_E),
    b17_deep1=P(**b17_K, hip=(-.06, 0, .33), lean=1.48, curl=.4, nod=-.25, hands=[(.58, .38, -.14), (.60, -.36, -.14)], el=b17_E),
    b17_empty=P(**b17_K, hip=(-.12, 0, .46), lean=.34, curl=.6, nod=.36, hands=[(.48, .31, .54), (.50, -.29, .56)], el=[(-.2, .8, -.6)] * 2))
b17_reg = [A.POSES.update(b17_POSES), A.LOW.update(k for k in b17_POSES if k not in ("b17_gasp", "b17_load")), SMO.BUSY.update(k for k in b17_POSES if k != "b17_load"), A.FAST.update(("b17_in", "b17_down"))]      # b17_load is not busy: the engine keeps the pose before a run through the whole run, and the arms must swing
def b17_on(x, y, deg, first, *K):
    """somebody who stays on one place: (second, pose, how long)"""
    return [(-1, first, x, y, deg)] + [(t, p, x, y, deg, d) for t, p, d in K]
def b17_break(t, at, k, n=16):
    """the ice gives way: pieces fly up, water after them"""
    return [dict(k="shards", t=t, at=(at[0], at[1], .04), n=n, size=1.35 * k, col="#cfeaf8", v=(.5, 0, 3.1)), dict(k="splash", t=t + .03, at=(at[0], at[1], -.08), size=.85 * k)]
SHOTS = [
    sh(sec(248.6), "runs", "lake", track("Y", "one breath with him, then we have to run too, and he passes the place where she sat", off=(.55, -3.55, -.12), h=1.0, lens=36, lag=.20, lead=.70),
       dict(Y=[st("i_handhalf", -11.4, -.2, 0), (.03, "b17_gasp", -11.4, -.2, 0, .24), (.30, "b17_load", -11.4, -.2, -5, .18), (.50, "stand", -4.1, -1.45, -10, 1.9)]), ice="O", noblob=0, lay=dict(nbblank=[(0, (-6.65, .75, .02, 0, 0, 150))]), size=dict(nbblank=.8),
       fx=[snow(70), breath("Y", .55), dict(k="dust", t=.60, at=(-11.3, -.2, 0), n=9, size=.8, col="#eef3fa"), dict(k="dust", t=.98, at=(-9.9, -.45, 0), n=7, size=.6, col="#eef3fa"), dict(k="dust", t=1.35, at=(-8.2, -.75, 0), n=7, size=.6, col="#eef3fa")]),
    sh(word("s41", None, -.1), "here1", "lake", hold((-2.35, -.75, .50), (-3.85, 1.65, .52), 42, "the first wrong place"),
       dict(Y=b17_on(-4.42, 1.7, 0, "b17_fist", (-.02, "b17_in", .20), (.28, "b17_in1", .20), (.48, "b17_in2", .24))), ice=[(0, "O"), (.13, "B")], noblob=0, hit=[.13], hitk=1.2, fx=[snow(50), *b17_break(.13, (-3.72, 1.62), 1.)]),
    sh(word("s41", "Then", -.1), "here2", "lake", hold((-3.95, -3.75, .62), (-2.40, -1.45, .50), 42, "the second wrong place, from the other side"),
       dict(Y=b17_on(-2.96, -1.5, 0, "b17_both", (-.02, "b17_down", .20), (.29, "b17_wide", .22), (.54, "b17_down", .24))), look=("lakeeve", "lakelow", -1., 1.), ice=[(0, "B"), (.13, "C")], noblob=0, hit=[.13], hitk=1.5, fx=[snow(50), *b17_break(.13, (-2.25, -1.5), 1.15, 20)]),
    sh(word("s41", "Then", -.1, 1), "here3", "lake", push((-1.46, 2.18, 5.2), (-1.46, 2.6, 0), 88, "from above: his arms are in the water and find nothing", by=.08),
       dict(Y=b17_on(-1.98, 2.6, 0, "b17_deep", (-.05, "b17_deep1", .32), (.36, "b17_empty", .36))), look=("lakeeve", "lakelow", -1., 1.), ice="D", noblob=0, fx=[snow(40), dict(k="splash", t=.44, at=(-1.32, 2.6, -.08), size=.45, n=18)]),
]
