"""Part b2: the scenes shut, goal, bell, two. Everything in ../shots.py can be used here as it is. New names begin with b2_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # ---- shut. b2_strain is the last pose of the scene before; the hands stay on the bars, the hips do the way
    b2_strain=P(hip=(-.03, 0, .86), lean=.27, side=-.04, hands=[(.60, .29, 1.12), (.48, -.27, 1.12)], feet=[(.06, .16, 0), (-.38, -.17, 0)], nod=-.14),
    b2_brace=P(hip=(-.02, 0, .82), lean=.34, side=.08, hands=[(.54, .29, 1.10), (.46, -.27, 1.10)], feet=[(.06, .16, 0), (-.38, -.17, 0)], nod=-.16),
    b2_thrown=P(hip=(-.24, 0, .93), lean=-.18, side=.06, hands=[(.42, .30, 1.24), (.42, -.28, 1.24)], feet=[(.06, .16, 0), (-.38, -.17, 0)], nod=.04),
    b2_shaken=P(hip=(-.21, 0, .91), lean=-.13, side=-.03, hands=[(.40, .30, 1.20), (.40, -.28, 1.20)], feet=[(.06, .16, 0), (-.38, -.17, 0)], nod=-.10),
    # ---- goal: the look goes up the steps, then the weight goes forward
    b2_steps=P(lean=.02, nod=.02, hands=[(.06, .36, .88), (.06, -.36, .88)]),
    b2_see=P(hip=(-.02, 0, .95), lean=-.06, nod=-.38, hands=[(.08, .37, .90), (.08, -.37, .90)]),
    b2_go=P(hip=(.07, 0, .89), lean=.22, nod=-.42, hands=[(.24, .38, 1.00), (-.12, -.36, .90)]))
FAST = {"b2_thrown"}
def b2_W(level, wave, *more): w = W(level)[0]; return [dict(w, wave=wave, spray=26), *more]
def b2_drops(t, at, n=22, k=.4, size=.04): return dict(k="debris", t=t, at=at, n=n, power=k, size=size, dur=.70, cols=["#ffffff", "#bfeef6", "#7fd3e4"])
def b2_ring(t, z, k, dur, size=.055, n=26): return dict(k="ring", t=t, at=(-.05, -.42, z), power=k, size=size, n=n, dur=dur, cols=["#ffffff", "#e8fbff"])
b2_you = (2.3, -.6, 2.7)
SHOTS = [
    # "holds": the gate gives way against him. "shut": the wave hits the boards, the gate slams
    sh(("s2", "The", -.05), "shut", look((.05, -.05, .98), 26, 3.2, 50, "close beside the bars, so we are in there with him", up=.16, by=.12),
       dict(Bro=bro((.40, "b2_brace", .34), (1.28, "b2_thrown", .12), (1.50, "b2_shaken", .30), pose="b2_strain")),
       b2_W([(0, .56), (.9, .54), (1.28, .60), (1.6, .55), (1.9, .56)], [dict(t=.42, frm=(0, -2.6), dir=90, speed=2.8, h=.13, length=.45, wide=3.0, dur=.95, grow=.25)],
            b2_drops(1.28, (-.40, -.30, .60), 20, .50), b2_drops(1.29, (.45, -.30, .60), 20, .50)),
       parts=G_((0, .09), (.40, .095), (.80, .055), (1.0, .075), (1.18, .07), (1.28, 0), (1.36, .012), (1.44, 0)), hit=[1.28], hitk=.6,
       face=dict(Bro=[(0, "determined"), (1.30, "shocked"), (1.66, "scared")]), eyes=dict(Bro=[(0, (.2, -1.6, .6)), (1.5, b2_you)]), focus="Bro"),
    sh(("s3", "Three", -.05), "goal", push((.72, -4.45, 2.45), (3.02, -.55, 2.60), 31, "over your shoulder: what you see and want", by=.07),
       dict(You=[(0, "b2_steps", X(1), YY, 20), (.12, "b2_see", X(1), YY, 18, .46), (.78, "b2_go", X(1), YY, 12, .38)]), W(sea(1)), face=dict(You="hopeful"), focus="You", fstop=11),
    sh(("s3", "bell", -.08), "bell", crane((3.05, -4.9, 2.10), (4.46, -.6, 2.95), ((3.05, -4.6, 2.40), (4.40, -.6, 3.46)), 46, "the look climbs up the rope to the way out", late=.05),
       {}, W(sea(1)), parts=dict(bell=[(0, .10), (.22, .34), (.50, -.26), (.80, .14)]), focus=(3.9, -.6, 3.8), fstop=9),
    # the foot lands at .34: in the same moment the water jumps
    sh(("s3", "rescue", -.05), "two", look((1.56, -.3, 1.98), 31, 7.7, 48, "you step to the goal and he sinks deeper behind you", up=.45, by=.05),
       dict(You=[(0, "lookup", X(1), YY, -14), (.06, "liftR", X(1), YY, -14, .16), (.22, "stepR", X(1), YY, -14, .12), (.38, "lookup", X(2), YY, -10, .36)],
            Bro=bro((.40, "chinup", .16), (.62, "reachL", .22), pose="bars")),
       W(UP(2, .32), b2_ring(.36, sea(2) + .02, .52, .55), b2_drops(.36, (-.05, -.40, sea(2)), 24, .45)),
       face=dict(You="determined", Bro=[(0, "scared"), (.42, "shocked")]), eyes=dict(Bro=[(0, "You")]), focus="You", fstop=9),
]
