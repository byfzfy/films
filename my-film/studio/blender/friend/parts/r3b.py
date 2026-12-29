"""Part r3b: the scenes door, drops. Everything in ../shots.py can be used here as it is. New names begin with r3b_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# door: every foot takes the weight. The hips sink a little after each landing, the knee gives, then this leg pushes him up to the next step
r3b_push = A.P(lean=.25, curl=.35, nod=-.14, hands=two((.18, .21, .97), (.18, -.21, .97)))
r3b_land = A.P(hip=(0, 0, .890), lean=.15, curl=.40, nod=.02, hands=two((.20, .23, 1.00), (.22, -.22, .98)))
def r3b_f_up(t, v): return r2b_arms(b6_keys([(.70, r3b_push, "s"), (1.22, r3b_land, "s"), (1.46, r2b_dry, "s"), (1.68, r2b_door, "s")], t), v, .22, 1 - ss((t - .95) / .25))
r3b_ready = [r2b_way(("r3b_up0", "r3b_up1"), ((-.6, -.45), (-.55, DM[0], 1.65)), 1,
    [(.62, 0., .22, -1), (1.66, .30, .74, .46), (2.424, .45, 9, .98)], [(.15, 0., -.10, -1), (1.28, .15, .48, .20), (2.06, .45, 1.04, .72), (2.236, .45, 9, 1.26)],
    [(-.6, -.50), (-.06, .55), (.20, .98), (.46, 1.44), (.72, 1.84), (.98, 2.17), (1.20, 2.32), (1.40, 2.352), (1.9, 2.349)],
    [(-.6, .815), (.10, .815), (.20, .785), (.27, .800), (.44, .950), (.53, .940), (.70, 1.105), (.79, 1.095), (.96, 1.250), (1.08, 1.205), (1.26, 1.215), (1.48, 1.312), (1.9, 1.31)], r3b_f_up, 1.9)]
r3b_air = [q.update({"r3b_up0", "r3b_up1"}) for q in (A.AIRY, A.FAST)]
def r3b_print(t, x, y, z):
    """a dark wet footprint that is there from the moment the foot lands: heel and ball. (A flat ring that opens so slowly that it is a small closed spot.) It shows on which step the foot stands"""
    return [dict(k="ring", t=t, at=(x + dx, y, z - .020 + i * .002), flat=True, size=w, dur=2000., col="#15121f") for i, (dx, w) in enumerate(((-.035, 1.75), (.075, 1.95)))]
# in the puddle there is no print: the foot that leaves it makes one ripple
r3b_STEP = [dict(k="ring", t=-.12, at=(.62, .09, 0.), flat=True, size=.34, dur=.75, col="#cfe0ff")] + [q for t, x, y, z in ((.17, 1.28, -.09, .15), (.43, 1.66, .09, .30), (.69, 2.06, -.09, .45), (.95, 2.424, .09, .462), (1.23, 2.236, -.09, .462)) for q in r3b_print(t, x, y, z)]
SHOTS = [
    sh(bar(10), "door", "porch", hold((1.55, -4.3, 1.45), (1.62, 0., 1.46), 35, "we stay outside with the umbrella while he runs into the dry"), dict(M=[(-.6, "r3b_up0", -.45, 0., 0), (-.55, "r3b_up1", *DM, 0, 1.65)], P=[(0, "p_give", *DP, 0)]), z=dict(M=-r2b_Z),
       um=umP(b4_path([(0, .47, .02, 1.45, .06, 0.), (.22, .50, .02, 1.46, .10, 0.), (.72, .61, .02, 1.48, .46, 0.), (1.02, .60, .02, 1.46, .39, 0.), (1.8, .60, .02, 1.47, .42, 0.)], 1.9)), wash=dict(P=1.1), street=dict(blue=1., gut=1., pool=.6, front=0.), rain=dict(n=0, slant=.15), fx=r1c_RAIN + r3b_STEP, wind=(.03, .05), blur=.6, noblob=True,
       later="they have walked on and are home: the house with the lamp over the door",
       eyes=dict(M=[(0, (3.6, 0., 2.0)), (1.22, (2.75, -.20, 1.45))]), cling=dict(M=[(1.62, 9., "R", r2b_ON)])),
    # from the ground: the last thin blue of the big puddle still lies there and runs off, his own puddle stays, and the first yellow drop falls beside it
    sh(bar(15), "drops", "porch", hold((0., -3.05, .50), (0., -.25, .62), 34, "from the ground, where the drops fall: one on each outer side"), dict(P=[(0, "r2c_stay", *MIDP, -72)], M=[(0, "r2c_held", *MIDM, -108)]),
       um=dict(by=None, hands={"P": ("L", -.02), "M": ("R", .13, .51)}, k=(*MIDG, 0., 0.)), cling=dict(M=[(-1., 3., "R", b7_grip(0., .050))]), wash=dict(P=1.1, M=.03), run=dict(P=.4, M=.4), street=dict(blue=1., gut=1., pud=1., front=.4, pool=[(0, .30), (.85, 0.)]), rain=dict(n=260, slant=.0),
       bead=[(-1.5, (-.52, -.42), "blue"), (-1.4, (-.36, -.34), "blue"), (-1.3, (-.40, -.56), "blue"), (.20, (-.52, -.46), "blue"), (.45, (.50, -.46), "yel")], splash=[(.20, (-.52, -.46), "blue", .55), (.45, (.50, -.46), "yel", .55)]),
]
