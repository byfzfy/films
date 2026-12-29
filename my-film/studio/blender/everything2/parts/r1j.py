"""Part r1j: the scenes leaves, crack, here1, here2, here3. Everything in ../shots.py can be used here as it is. New names begin with r1j_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# he nearly reaches out while she waits, then he lets it be
r1j_POSES = dict(r1j_nearly=P(**b15_H, lean=.17, curl=.2, nod=-.02, hands=two((.15, .21, .87), (.36, -.20, 1.02))))
r1j_reg = [A.POSES.update(r1j_POSES), SMO.BUSY.update(r1j_POSES)]
r1j_WIND = (-.95, .10)       # out of the house door, away from his back: the ends of the scarf hang free and do not go through him
SHOTS = [
    sh(word("s36", None, -1.6), "leaves", "porch", hold(*C_PORCH, "she stops once and gives him a last chance, and he does nothing"),
       dict(Y=[st("b15_still", *STEPY), (.75, "b15_after", *STEPY, .6), (1.36, "r1j_nearly", *STEPY, .50), (2.00, "b15_after", *STEPY, .50), (2.60, "b15_hand", *STEPY, .45)],
            J=[st("b15_go", .45, 0, 105), (0, "b15_go", .45, 0, 20, .34), (.30, "b15_go", 1.95, .02, 4, .95), (1.27, "b15_half", 1.95, .02, 4, .30), (1.80, "b15_go", 1.95, .02, 4, .25), (2.05, "b15_go", 6.0, .05, 2, 2.70)]),
       z=dict(Y=.18), wind=r1j_WIND, hold=dict(nbclosed=[(0, ("J", "both", b15_NBC))]), fx=[snow(80), *b15_prints((.60, .88, 1.14, 2.25, 2.52, 2.80, 3.08, 3.35))]),
    sh(word("s40", None, -.4), "crack", "lake", hold((-8.45, -5.7, 1.55), (-8.45, .1, .62), 43, "the line on the ice is faster than he is"),
       dict(Y=[st("b16_held", -11.4, -.2, 0), (.62, "b16_reach", -11.4, -.2, 0, .40), (1.55, "i_handhalf", -11.4, -.2, 0, .45)], J=[st("b16_rise", -5.6, .2, 180), (.22, "b16_hear", -5.6, .2, 180, .22), (1.14, "b16_drop", -5.6, .2, 180, .16)]),
       ice=[(0, "whole"), (1.18, "O")], crack=[(0, 0), (.20, 0), (.95, 1), (2., 1)], fall=dict(J=[(1.18, -2.8)]), noblob=0,
       hold=dict(nbblank=[(0, ("J", "both", NB)), (1.18, (-6.65, .75, .02, 150), .42, .40, 1)]), size=dict(nbblank=.8), hit=[1.18],
       fx=[snow(48), dict(k="shards", t=1.18, at=(-5.6, .2, .05), n=16, size=1.3, col="#d4ecf8", v=(0, 0, 2.6)), dict(k="splash", t=1.36, at=(-5.6, .2, -.1), size=1.1)]),
    # the fists come down in seven pictures instead of five: no hand jumps, and they still land on the hit
    sh(word("s41", None, -.1), "here1", "lake", hold((-2.35, -.75, .50), (-3.85, 1.65, .52), 42, "the first wrong place"),
       dict(Y=b17_on(-4.42, 1.7, 0, "b17_fist", (-.05, "b17_in", .26), (.28, "b17_in1", .20), (.48, "b17_in2", .24))), ice=[(0, "O"), (.13, "B")], noblob=0, hit=[.13], hitk=1.2, fx=[snow(50), *b17_break(.13, (-3.72, 1.62), 1.)]),
    sh(word("s41", "Then", -.1), "here2", "lake", hold((-3.95, -3.75, .62), (-2.40, -1.45, .50), 42, "the second wrong place, from the other side"),
       dict(Y=b17_on(-2.96, -1.5, 0, "b17_both", (-.05, "b17_down", .26), (.29, "b17_wide", .22), (.54, "b17_down", .24))), ice=[(0, "B"), (.13, "C")], noblob=0, hit=[.13], hitk=1.5, fx=[snow(50), *b17_break(.13, (-2.25, -1.5), 1.15, 20)]),
    sh(word("s41", "Then", -.1, 1), "here3", "lake", push((-1.46, 2.18, 5.2), (-1.46, 2.6, 0), 88, "from above: his arms are in the water and find nothing", by=.08),
       dict(Y=b17_on(-1.98, 2.6, 0, "b17_deep", (-.05, "b17_deep1", .32), (.36, "b17_empty", .36))), ice="D", noblob=0, fx=[snow(40), dict(k="splash", t=.44, at=(-1.32, 2.6, -.08), size=.45, n=18)]),
]
