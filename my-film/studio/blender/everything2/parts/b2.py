"""Part b2: the scenes slab, pullback, steady, notcold. Everything in ../shots.py can be used here as it is. New names begin with b2_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b2_X = .30                                                              # where he stands in the hole: the ice edge is under his hands
b2_ft = A.APART
# ---- movements in the hole. Ice is at height .85 of a pose, a hand that lies on it at .93
b2_high = P(hip=(0, 0, .91), lean=.04, nod=.15, hands=two((.50, .22, .93), (.12, -.26, 1.90)), feet=b2_ft)
b2_wind = P(hip=(-.05, 0, .92), lean=-.14, tw=-.18, nod=.16, hands=two((.44, .24, .97), (-.02, -.28, 1.92)), feet=b2_ft)
b2_stop = P(hip=(-.05, 0, .885), lean=.35, curl=.4, nod=.26, hands=two((.54, .24, .93), (.65, -.12, 1.05)), feet=b2_ft)      # the fist stands still a hand's width over the ice
b2_back = P(hip=(-.04, 0, .87), lean=.24, curl=.5, nod=.38, hands=two((.50, .24, .95), (.52, -.14, 1.19)), feet=b2_ft)
b2_catch = P(hip=(-.03, 0, .88), lean=.16, curl=.6, nod=.42, hands=two((.43, -.02, 1.17), (.44, -.12, 1.24)), feet=b2_ft)    # the other hand takes hold of it
b2_hold = P(hip=(-.02, 0, .90), lean=-.06, curl=.4, nod=.30, hands=two((.31, .03, 1.15), (.27, -.05, 1.24)), feet=b2_ft)
b2_stare = P(hip=(-.03, 0, .88), lean=.12, curl=.9, nod=.42, hands=two((.33, .02, 1.12), (.30, -.05, 1.20)), feet=b2_ft)      # looks at the place he nearly hit
b2_edge0 = P(hip=(-.05, 0, .89), lean=.30, curl=.5, nod=.34, hands=sym(.60, .17, .93), feet=b2_ft)
b2_edge1 = P(hip=(-.05, 0, .885), lean=.35, curl=.8, nod=.42, hands=sym(.60, .17, .93), feet=b2_ft)
b2_lift = P(hip=(-.03, 0, .895), lean=.14, curl=.6, nod=.42, hands=two((.42, .13, 1.12), (.43, -.13, 1.13)), feet=b2_ft)
b2_turn = P(hip=(-.02, 0, .90), lean=.07, curl=.6, nod=.40, tilt=.10, hands=two((.40, .16, 1.06), (.39, -.09, 1.24)), feet=b2_ft)       # first the one, then the other
b2_turn2 = P(hip=(-.02, 0, .90), lean=.09, curl=.7, nod=.42, tilt=-.10, hands=two((.39, .08, 1.24), (.41, -.17, 1.06)), feet=b2_ft)
b2_cock = P(hip=(-.04, 0, .90), lean=.02, tw=-.14, nod=.26, hands=two((.46, .20, .98), (-.02, -.40, 1.30)), feet=b2_ft)      # the fist goes up beside the shoulder, not across the face
b2_swing = P(hip=(-.05, 0, .91), lean=.12, curl=.2, nod=.10, hands=two((.50, .25, .94), (.62, -.24, 1.62)), feet=b2_ft)      # the arm comes over in a wide arc, stretched
b2_strike = P(hip=(-.06, 0, .895), lean=.34, curl=.4, nod=.14, hands=two((.54, .26, .93), (.64, -.14, 1.04)), feet=b2_ft)      # little drop of the body: a fast one squashes him and the hand slips through the glove
b2_POSES = dict(b2_high=b2_high, b2_wind=b2_wind, b2_stop=b2_stop, b2_back=b2_back, b2_catch=b2_catch, b2_hold=b2_hold, b2_stare=b2_stare, b2_edge0=b2_edge0, b2_edge1=b2_edge1, b2_lift=b2_lift, b2_turn=b2_turn, b2_turn2=b2_turn2, b2_cock=b2_cock, b2_swing=b2_swing, b2_strike=b2_strike)
b2_reg = [A.POSES.update(b2_POSES), A.FAST.update({"b2_stop"}), SMO.BUSY.update({*b2_POSES})]
# ---- the slab under the ice
def b2_sink(t): return clamp((t - .10) / 1.55, 0, 1.2) ** 1.8           # tips first, then falls ever faster
def b2_slab(t): f = b2_sink(t); q = ss(t / .9); return (.05 - .45 * f, -.05 - 1.75 * f, 2.98 - 4.9 * f, round(6 * q + 62 * f, 2), round(10 * q + 30 * f, 2), round(35 * f, 2))
# ---- snow that lands on two hands and stays there: (second it lands, x, y, height, size)
b2_FL = [(.25, .93, -.15, .170, .30), (.55, .87, .18, .172, .26), (.80, .98, -.19, .155, .24), (1.05, .90, -.20, .165, .32), (1.25, .95, .15, .168, .28), (1.50, .84, -.16, .165, .24), (1.70, .96, -.14, .160, .26)]
def b2_flake(t, x, y, z): return [(0, (x + .10, y + .05, z + .62 + t * .35, 0, 0, 0)), (max(.01, t - .9), (x + .10, y + .05, z + .62, 0, 0, 0)), (t - .45 if t > .5 else t * .5, (x - .03, y + .01, z + .30, 40, 0, 0)), (t, (x, y, z, 90, 0, 0))]
SHOTS = [
    sh(word("s3", None, -1.0), "slab", "under", hold((-.95, -2.35, -1.15), (.02, .05, 2.05), 27, "from her side the help looks like a falling weight"), dict(), look="underlight",
       lay=dict(slab=[(round(i / 30, 4), b2_slab(i / 30)) for i in range(57)], hat=[(0, (-1.9, -1.15, .95, 30, 25, 0)), (1.9, (1.15, -.95, 1.30, 75, -20, 80))]), size=dict(slab=1.55, hat=1.3), lit=dict(hat=.16),
       fx=[drift(n=190), bub((.1, 0, 2.3), 34), bub((-.3, -.7, .6), 26, t=.75)], fstop=8.0),
    sh(word("s3", "and", -.1), "pullback", "lake", push((1.95, -2.45, .42), (.50, 0, .62), 46, "he understands what his strength would do", by=.20, t=(.12, .85)),
       dict(Y=[st("b2_high", b2_X, 0, 0), (.04, "b2_wind", b2_X, 0, 0, .34), (.44, "b2_stop", b2_X, 0, 0, .18), (.98, "b2_back", b2_X, 0, 0, .50), (1.50, "b2_catch", b2_X, 0, 0, .34), (1.95, "b2_hold", b2_X, 0, 0, .55), (2.90, "b2_stare", b2_X, 0, 0, .90)]),
       z=dict(Y=INW), focus="Y", fstop=5.6, fx=[snow(90), breath("Y", .9), dict(k="ring", flat=1, t=.62, at=(.35, -.05, -.17), size=.45, dur=1.4, col="#7f9cba")]),
    sh(word("s4", None, -.1), "steady", "lake", hold((1.72, -1.12, .46), (.80, 0, .17), 52, "two hands that should shake and do not"),
       dict(Y=[st("b2_edge0", b2_X, 0, 0), (.25, "b2_edge1", b2_X, 0, 0, 1.5)]), z=dict(Y=INW), cling=dict(Y=[(-1, 99, "both", ((b2_X + .60, .17, .08), (b2_X + .60, -.17, .08)))]),
       lay={f"snowball{i + 1}": b2_flake(*q[:4]) for i, q in enumerate(b2_FL)}, size={f"snowball{i + 1}": q[4] for i, q in enumerate(b2_FL)},
       fx=[snow(130), breath("Y", 1.2, size=.8)], fstop=3.2, focus=(.92, -.14, .10)),
    sh(word("s4", "You", -.1), "notcold", "lake", push((1.90, -2.35, .72), (.52, 0, .50), 50, "the thing that should save him is the thing that is wrong", by=.14),
       dict(Y=[st("b2_edge1", b2_X, 0, 0), (.15, "b2_lift", b2_X, 0, 0, .55), (.95, "b2_turn", b2_X, 0, 0, .50), (1.75, "b2_turn2", b2_X, 0, 0, .55), (2.62, "b2_cock", b2_X, 0, 0, .42), (3.04, "b2_wind", b2_X, 0, 0, .75), (3.94, "b2_swing", b2_X, 0, 0, .30), (4.20, "b2_strike", b2_X, 0, 0, .46)]),
       z=dict(Y=INW), focus="Y", fstop=5.6, fx=[snow(90), breath("Y", 1.4)]),
]
