"""Part r3a: the scenes catch, slide. Everything in ../shots.py can be used here as it is. New names begin with r3a_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# Gold hangs with his body swung to the side: the grip is BESIDE his head, never on it. One hand holds, the other stays free (exactly how "pull" goes on)
r3a_free = A.FREE.update({"r3a_float", "r3a_taut", "r3a_kick", "r3a_back", "r3a_out", "r3a_still"})
r3a_OFF = (-.06, -.24, 0.)
def r3a_at(deg): o = turn(r3a_OFF, deg); return (round(W1[0] - o[0], 4), round(W1[1] - o[1], 4), deg)   # where he hangs when he looks to `deg`: the wrist stays on its spot
def r3a_hang(left, fl, fr, **k): return r2b_hang(left, fl, fr, **{**dict(side=.15, al=(1., 1.07), hands=two(left, (-.06, -.24, 1.97)), brow=1.3, wide=1.3), **k})
POSES = dict(
    r3a_float=r3a_hang((.06, .46, 1.60), (.24, .12, .30), (.02, -.10, .20), toe=(.5, .8), nod=-.40, wide=1.35),
    r3a_taut=r3a_hang((.10, .46, 1.34), (.02, .07, .03), (-.02, -.08, .0), toe=(.9, .9)),
    r3a_kick=r3a_hang((.16, .40, 1.08), (.28, .10, .26), (-.22, -.09, .16), toe=(.4, 1.)),
    r3a_back=r3a_hang((.10, .46, 1.24), (-.30, .08, .18), (-.16, -.09, .08), hip=(-.08, 0, .925), lean=.08, toe=(1., 1.)),
    r3a_out=r3a_hang((.20, .44, 1.40), (.26, .09, .22), (.10, -.09, .08), hip=(.04, 0, .925), lean=-.06, brow=1.1),
    r3a_still=r3a_hang((.24, .44, 1.42), (.06, .08, .10), (-.10, -.09, .05), side=.12, al=(1., 1.02), brow=.7, wide=1.15))
r3a_SH = [(0, 1.97), (.45, 1.975), (.56, 1.965), (.72, 1.94), (.9, 1.90)]
r3a_CH = [(0, 1.955), (.12, 1.955), (.30, 1.97), (.9, 1.97)]
SHOTS = [
    sh(20.7, "catch", "canyon", travel([(0, add(b8_WA, (-2.05, -.54, -.12)), add(b8_WA, (.05, -.05, .02)), 33), (.12, add(b8_WA, (-2.05, -.54, -.12)), add(b8_WA, (.05, -.05, .02)), 33), (.58, add(b8_WA, (-2.60, -.78, -.40)), add(b8_WA, (.05, -.12, -.36)), 36), (1, add(b8_WA, (-2.66, -.80, -.42)), add(b8_WA, (.05, -.12, -.38)), 36)], "the hand closes and then the weight comes: we give way with the weight"),
       dict(G=[(0, "r3a_float", *r3a_at(GA)), (.10, "r3a_taut", *r3a_at(GA), .32), (.47, "r3a_kick", *r3a_at(GA), .34)], P=[(0, "b8_grab", .04, -.17, 180), (.20, "b8_yank", .03, -.17, 180, .26)]),
       z=dict(G=b8_root(b8_CZ, r3a_CH, .9)),
       cling=dict(P=held("L", b8_path([(0, b8_ZA + .12), (.10, b8_ZA + .10), *[(t, z + .10) for t, z in b8_CZ[1:]]], .9, x=[(0, .07), (.10, .05)], y=[(0, -.12), (.08, -.02)])) + b8_BRACE, G=held("R", b8_path(b8_CZ, .9))),
       strut=[(0, 14)], strutgone=-9, eyelight=dict(P=[(0, 1), (.10, 1), (.42, 0)]),
       fingers=[dict(f, free=[(0, 1), (e, 0)]) for f, e in zip(LOCK("P", [(0, .45), (.10, 1)], [(0, .60), (.08, 1)]), (.06, .06))],
       hit=[.45], fx=[FALLBITS(.45, 14, (.0, -.35, -.25), size=1.1), DRIFT], focus="G", fstop=4., blur=.6),
    sh(21.6, "slide", "canyon", crane((-2.15, -2.45, .50), (-.12, -.26, -.62), ((-2.25, -2.55, .32), (-.14, -.28, -.80)), 31, "he could go down with him, one foot at the bar decides"),
       dict(G=[(0, "r3a_kick", *r3a_at(GA)), (.02, "r3a_back", *r3a_at(-146), .36), (.38, "r3a_out", *r3a_at(-112), .26), (.64, "r3a_still", *r3a_at(-88), .25)], P=[(0, "b8_yank", .03, -.17, 180), (.01, "r1c_slid", -.105, -.17, 180, .41), (.44, "r1c_holds", -.105, -.17, 180, .26)]),
       z=dict(G=b8_root(r1c_SZ, r3a_SH, .9)),
       cling=dict(P=held("L", b8_path([(t, z + .10) for t, z in r1c_SZ], .9, x=.05, y=-.02)) + b8_BRACE, G=held("R", b8_path(r1c_SZ, .9))),
       strut=[(0, 14)], strutgone=-9, fingers=LOCK("P"),
       hit=[.42], hitk=.7, fx=[FALLBITS(.05, 7, (.02, -.35, -.05), size=.8), FALLBITS(.42, 12, (.0, -.35, -.25), size=1.1), DRIFT], focus="G", fstop=5.),
]
