"""Part b2: the scenes grind, rise, knees, strand. Everything in ../shots.py can be used here as it is. New names begin with b2_ . See studio/tools/parts.py."""
import motion
from storykit import P, PO, sym
from cinema import *
# Blue's left hand: in front of the rope, the palm on it, so that one sees a hand that holds (the shared place lies behind the rope)
b2_LFAR = (.356, -.012, .571)      # grind: farther from the edge, so that it is in the picture
b2_LNEAR = (.265, -.053, .505)     # knees, strand
def b2_hands(saw, left):
    """both hands of Blue: the right one goes with the handle of the knife when the blade is drawn through the rope. saw = the keys of the field saw"""
    return held("R", [(t, (round(-.085 - v, 4), -.215, .155)) for t, v in saw]) + [(-1., 9., "L", left)]
b2_SAWG = [(0, .15), (.50, .19), (1.10, .13)]
b2_SAWK = [(0, .13), (.55, .19), (1.12, .13), (1.72, .17)]
b2_SAWS = [(0, .17), (.03, .17), (.11, .105), (.34, .175), (.57, .130)]
# Gold's wrist: two heaves of Purple, the second one ends at WTOP
b2_UP = [(0, add(W0, (0, 0, .08))), (.14, add(W0, (0, 0, .07))), (.66, add(W0, (0, 0, .29))), (.98, add(W0, (0, 0, .27))), (1.72, add(WTOP, (0, 0, .015))), (2.0, WTOP)]
b2_CUT = dict(hip=(-.02, 0, .47), hands=two((.35, .41, .505), (.515, -.10, .155)), el=[(-.3, .8, .2), (-.5, -.6, .4)], **KNEES)
def b2_hang(left, fl, fr, **k): return P(**{**dict(hip=(-.02, -.05, .885), side=.13, hands=two(left, (.03, -.16, 1.98)), feet=two(fl, fr), toe=(.5, .7), tilt=.0), **k})
POSES = dict(
    b2_fear=b2_hang((.20, .30, .99), (.04, .09, .08), (-.08, -.09, .05), nod=-.06, brow=1.2, wide=1.3),
    b2_jerk=b2_hang((.20, .56, 1.20), (.18, .12, .30), (-.10, -.11, .16), nod=-.16, brow=1.1, wide=1.35, side=.10),
    b2_side=b2_hang((.16, .66, 1.46), (.02, .10, .10), (.10, -.10, .16), nod=-.20, brow=.8, wide=1.25, side=.14),
    b2_hope=b2_hang((.10, .46, 1.88), (.12, .10, .16), (-.12, -.10, .06), nod=-.22, brow=.55, wide=1.15),
    b2_hope2=b2_hang((.08, .42, 1.92), (.02, .10, .10), (-.02, -.10, .10), nod=-.26, brow=.5, wide=1.12, side=.15),
    b2_kneel=P(**b2_CUT, lean=1.0, curl=.3, nod=-.62, brow=.20, wide=.90),
    b2_dart=P(**b2_CUT, lean=.99, curl=.3, nod=-.62, brow=.05, wide=1.0, lx=1.1),
    b2_rock=P(**b2_CUT, lean=.94, curl=.3, nod=-.16, yaw=1.20, tilt=-.84, brow=-.25, wide=1.0, lx=.6))
BUSY = {"b2_fear", "b2_jerk", "b2_side", "b2_hope", "b2_hope2", "b2_kneel", "b2_dart", "b2_rock"}
b2_known = (A.FREE.update({"b2_fear", "b2_jerk", "b2_side", "b2_hope", "b2_hope2"}), A.LOW.update({"b2_kneel", "b2_dart", "b2_rock"}))     # hangs on the rope; kneels on purpose
SHOTS = [
    sh(T["grind"], "grind", "cliff", push((.75, -3.05, 1.00), (1.28, .25, .84), 33, "the rock answers every pull with a crack, so we go to the crack", to=((1.30, -2.45, .74), (1.72, .25, .72), 43), hand=.1),
       dict(B=[(0, "b2_kneel", *BR)]), cling={"B": b2_hands(b2_SAWG, b2_LFAR)}, strands=[(0, 2)], gz=-1.75, knife=KNIFE, saw=b2_SAWG, fingers=FB, crack=[(0, .42), (.16, .42), (.28, .47), (.50, .475), (.62, .56), (1.0, .565), (1.10, .58)],
       sink=[(0, 0), (.52, 0), (.58, .016), (.74, 0)], hit=[.573], hitk=.55, fx=[SN, dict(k="grit", t=0., at=(1.03, .30, 1.0), n=9, wide=.08, dur=1.1), dict(k="grit", t=.18, at=(1.75, -.42, .62), n=10, wide=.35, dur=.4), dict(k="grit", t=.573, at=(1.50, -.38, .62), n=34, wide=.55, dur=.55), dict(k="puff", t=.573, at=(1.60, -.45, .22), size=1.3, n=7, a=.06)]),
    sh(T["rise"], "rise", "cliff", push((.80, -3.75, -1.75), (.10, -.42, -2.78), 36, "we rise with Gold and come close enough to see his hope", to=((.55, -2.75, -1.42), (.12, -.42, -2.20), 36), t=(.08, 1.), hand=.12),
       dict(G=G((0, "b2_fear", 0), (.16, "b2_jerk", .03, .42), (.70, "b2_side", -.02, .42), (1.10, "b2_hope", .02, .50), (1.72, "b2_hope2", 0, .55))), cling={"G": held("R", b2_UP)}, z={"G": rootz(b2_UP)},
       strands=[(0, 2)], mouth={"G": [(0, (-.6, .6)), (.35, (-.5, .95)), (.95, (-.2, .4)), (1.55, (.6, .10)), (2.2, (.75, .06))]}, fingers=FG, fx=[SN, dict(k="grit", t=.25, at=(-.42, -.40, -.95), n=7, wide=.18, dur=1.2)]),
    sh(T["knees"], "knees", "cliff", travel([(0, (.75, .00, .19), (-.22, .24, .34), 28), (.30, (.76, -.03, .21), (-.21, .23, .37), 28), (.72, (.83, -1.12, .96), (-.02, -.08, .86), 39), (1, (.80, -1.22, 1.00), (.0, -.10, .90), 42)], "from the snowy knee and the empty hook to the eyes that watch the rock", hand=.1),
       dict(B=[(0, "b2_kneel", *BR), (.74, "b2_dart", *BR, .10), (.90, "b2_rock", *BR, .30)]), cling={"B": b2_hands(b2_SAWK, b2_LNEAR)}, strands=[(0, 2)], gz=-1.47, knife=KNIFE, saw=b2_SAWK, mouth={"B": (0, 0)}, fingers=FB, crack=.60),
    sh(T["strand"], "strand", "cliff", hold((.42, -1.00, .34), (.055, -.22, .20), 29, "only the blade and the last threads"),
       dict(B=[(0, "b2_rock", *BR)]), cling={"B": b2_hands(b2_SAWS, b2_LNEAR)}, strands=[(0, 2), (.03, 1)], gz=-1.47, knife=KNIFE, saw=b2_SAWS, mouth={"B": (0, 0)}, fingers=FB, crack=.62, hit=[.03], hitk=.35, fx=[SN, dict(k="grit", t=.03, at=(0, -.262, .14), n=9, wide=.05, dur=.12, size=.5)]),
]
