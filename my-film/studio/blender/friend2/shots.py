import math, random
import motion
from storykit import P, PO, sym
from cinema import *
"""Shot list of "Your Best Friend Just Cut Your Rope" (29.783 s = 13 bars, 104.77 beats a minute, drop 16.035 = bar(7)). The plan is in src/films/friend2/PLAN.md, the places and all fields in world.py.
People: G Gold, B Blue, R Red, P Purple.   Everything above the scene list is shared: do not change a helper or a pose here, add your own with the key of your scene in front (rise_up=...).
Never leave out: look=, SN (the blown snow), fingers of a hand that holds something, knife= in every scene with Blue.
HOW GOLD HANGS: one point w = wrist of his right arm on the rope. act root = under(w), cling = held("R", w), z = rootz(...) of the same keys.
HOW BLUE CUTS: act root BR, pose b_cut, cling = BHANDS, knife=KNIFE, saw=.16 (the blade lies in the rope).
SLOW MOTION: fields that world.py reads (strands, crack, mouth, piece, rocktime ...) and fx run in real seconds, act / z / fall / cling run in slowed seconds."""
import math
from cinema import hold, push, pull, travel, track, orbit, crane, rack
from mathutils import Matrix, Vector
from storykit import PO
from stick_beats import beat, bar, bestdrop, impacts, slowinto, _lines
import stick_acts as A, stick_motion as SMO
P, Q, sym, two = A.P, A.Q, A.sym, A.two
FINISH = "round"
CAST = dict(G=dict(trait="You", name="GOLD", col="#ffb71c", mark="scarf", markc="#f0622a", face=True, build=.94),
            B=dict(trait="You", name="BLUE", col="#2f8cf0", mark="belt", markc="#5b3420", face=True, build=.96),
            R=dict(trait="You", name="RED", col="#e2362e", mark="cap", markc="#7a1518", face=True, build=1.02),
            P=dict(trait="You", name="PURPLE", col="#8a4be0", mark="wrists", markc="#efe6ff", face=True, build=1.28, size=1.06))
VOICE, HUD, EVENTS, GROUND, SIZE = {}, [], [], {}, {}
LENGTH = 29.783
WANT = dict(s1=.15, s2=2.7, s3=13.85, s4=23.0, s5=25.2); HEAD = WANT["s1"]; GAP = {}; _e = None      # set by hand: the silences belong to the story, fit() would move them
for _i, _d, _w in _lines(): GAP.update({_i: round(WANT[_i] - _e, 4)} if _e is not None else {}); _e = WANT[_i] + _d
TAIL = round(LENGTH - _e, 4)

# ------------------------------------------------------------------ geometry (the same numbers as in world.py)
CUTP, LIP = (0, -.262, .12), (0, -.20, .27)
EDGE_Z = 5.0; LAMP = (-.62, -.34); LAMPAT = (*LAMP, .44)
def add(a, *b): return tuple(round(a[i] + sum(q[i] for q in b), 4) for i in range(3))
def turn(q, deg): a = math.radians(deg); return (math.cos(a) * q[0] - math.sin(a) * q[1], math.sin(a) * q[0] + math.cos(a) * q[1], q[2])
def there(root, q): o = turn(q, root[2]); return (round(root[0] + o[0], 4), round(root[1] + o[1], 4), q[2])     # a point in somebody's own directions -> world
def under(w, hand="R", deg=-90, h=1.98): o = turn((.03, -.16 if hand == "R" else .16, h), deg); return (round(w[0] - o[0], 4), round(w[1] - o[1], 4), round(w[2] - o[2], 4))
def ease(u): u = max(0., min(1., u)); return u * u * (3 - 2 * u)
def at_(K, t):
    v = K[0][1]
    for a, b in zip(K, K[1:]):
        if t >= b[0]: v = b[1]
        elif t > a[0]: e = ease((t - a[0]) / (b[0] - a[0])); return tuple(p + (q - p) * e for p, q in zip(a[1], b[1])) if isinstance(a[1], tuple) else a[1] + (b[1] - a[1]) * e
    return v
def held(hand, path, t0=-1., t1=9., step=.066):
    """cling that follows a point: (x, y, z) or keys [(second, (x, y, z)), ...]"""
    if isinstance(path[0], (int, float)): return [(t0, t1, hand, tuple(path))]
    a, b = path[0][0], path[-1][0]; n = max(1, math.ceil((b - a) / step)); return [(t0, t1, hand, path[0][1])] + [(a + (b - a) * i / n, t1, hand, at_(path, a + (b - a) * i / n)) for i in range(1, n + 1)]
def F(who, hand, on="rope", k=1.): return dict(who=who, hand=hand, on=on, k=k)
def rootz(K, h=1.98): return [(t, round(w[2] - h, 4)) for t, w in K]
SN = dict(k="storm"); SNFAR = dict(k="storm", n=260, box=(7, 5, 8), d=8., size=2.4, sp=6.); SNSOFT = dict(k="storm", n=80, sp=2.6)
PUFF = lambda t, at, size=1.6, n=14: dict(k="puff", t=t, at=at, size=size, n=n)

W0 = (0., -.42, -1.97)                      # Gold's wrist in the first picture; the story: -1.97, after the first strand -2.07, wide -1.95, after the long pull -1.47
WTOP = (0., -.42, -1.47)
GR = under(W0)                              # Gold's root while he hangs straight, face to the camera
BR = (-.14, .30, -90)                       # Blue kneels at the edge
KNIFE = (0, 1, 0, 1, 0, 0)                  # blade to his left, edge away from him
BHANDS = [(-1., 9., "R", (-.245, -.215, .155)), (-1., 9., "L", (.335, .090, .590))]
FB = [F("B", "R", "knife"), F("B", "L")]
RR, PR = (4.55, .60, 180), (5.62, .95, 180)   # Red and Purple at the rope
FRP = [F(w, h) for w in "RP" for h in "LR"]; FG = [F("G", "R")]
OPEN = ((.30, -1.86, 1.16), (.06, -.94, .36), 17.5)   # camera of the first picture, of snap and (turned) of the last picture
OPENREL = lambda root, p: (p[0] - BR[0], p[1] - BR[1])
def like_open(root, dz=0., k=1.):
    """the camera of the first picture, seen from another place of Blue"""
    O = []
    for p in OPEN[:2]: x, y = p[0] - BR[0], p[1] - BR[1]; q = turn((-y * k, x * k, 0), root[2]); O.append((round(root[0] + q[0], 4), round(root[1] + q[1], 4), p[2] + dz))
    return (*O, OPEN[2])

# ------------------------------------------------------------------ poses
FEAR = dict(brow=1.2, wide=1.3); CALM = dict(brow=.20, wide=.90); KNEES = dict(feet=sym(-.46, .11, .03), toe=(1.2, 1.2)); _OH = A.POSES["onehand"]
def hangpose(left, fl, fr, **k): return Q(_OH, **{**dict(hip=(-.02, -.02, .925), hands=two(left, (.03, -.16, 1.98)), feet=two(fl, fr), toe=(.5, .7), tilt=.04, side=.0, **FEAR), **k})
def poses():
    PO.update(
        # Gold on the rope
        g_reach=hangpose((.06, .42, 1.96), (.22, .11, .20), (-.16, -.11, .10), nod=-.62, yaw=.05), g_reach2=hangpose((.02, .36, 2.02), (-.12, .11, .14), (.20, -.11, .24), nod=-.66, yaw=.0, side=.03),
        g_jolt=hangpose((.12, .50, 1.74), (.30, .13, .34), (-.24, -.12, .22), nod=-.50, side=-.05), g_low=hangpose((.18, .30, .98), (.05, .08, .08), (-.06, -.09, .05), nod=-.30, brow=.9, wide=1.1), g_hope=hangpose((.12, .40, 1.92), (.12, .09, .16), (-.12, -.10, .06), nod=-.60, brow=.55, wide=1.2),
        g_breath=hangpose((.22, .30, 1.20), (.08, .10, .12), (-.10, -.10, .08), nod=-.55, brow=1.0, wide=1.35), g_fall=P(hip=(0, 0, .92), lean=-.20, hands=two((.30, .34, 1.78), (.20, -.30, 1.86)), feet=two((.36, .14, .36), (.06, -.16, .20)), nod=-.45, toe=(.3, .5), **FEAR), g_fall2=P(hip=(0, 0, .92), lean=-.12, hands=two((.14, .44, 1.70), (.30, -.40, 1.76)), feet=two((.12, .14, .18), (.30, -.16, .32)), nod=-.40, toe=(.4, .3), **FEAR),
        # Gold on the ledge
        g_touch=P(hip=(-.04, 0, .80), lean=.18, hands=two((.12, .42, 1.56), (.20, -.34, 1.50)), feet=two((.06, .20, 0), (.02, -.20, 0)), nod=.0, **FEAR), g_squat=P(hip=(-.16, 0, .36), lean=.72, curl=.6, hands=two((.36, .30, .05), (.26, -.36, .52)), feet=two((.06, .20, 0), (.02, -.20, 0)), nod=-.35, el=[(-.2, .9, .2), (-.4, .8, -.3)], **FEAR), g_squat2=P(hip=(-.14, 0, .42), lean=.56, curl=.6, hands=two((.36, .30, .05), (.28, -.30, .56)), feet=two((.06, .20, 0), (.02, -.20, 0)), nod=-.20, el=[(-.2, .9, .2), (-.4, .8, -.3)], brow=.7, wide=1.2),
        g_squatup=P(hip=(-.14, 0, .44), lean=.44, curl=.3, hands=two((.36, .30, .06), (.28, -.30, .56)), feet=two((.06, .20, 0), (.02, -.20, 0)), nod=-.60, brow=1.1, wide=1.35),
        g_press=P(hip=(-.10, 0, .87), lean=-.12, curl=-.3, hands=two((-.12, .44, 1.02), (-.08, -.40, 1.00)), feet=two((.03, .13, 0), (.01, -.13, 0)), nod=-.25, **FEAR), g_flinch=P(hip=(-.12, 0, .74), lean=.10, curl=.8, hands=two((.14, .26, 1.60), (.02, -.36, 1.02)), feet=two((.03, .13, 0), (.01, -.13, 0)), nod=.20, tilt=.1, brow=1.2, wide=.45),
        g_lookup=P(hip=(0, 0, .91), lean=-.10, hands=two((.05, .22, .82), (.24, -.20, .96)), feet=A.APART, nod=-.60, brow=.6, wide=1.15), g_lookrope=P(hip=(0, 0, .91), lean=.06, curl=.3, hands=two((.06, .20, .82), (.36, -.06, 1.18)), feet=A.APART, nod=.34, brow=.35, wide=1.), g_turn=P(hip=(0, 0, .91), lean=.02, hands=two((.06, .20, .82), (.34, -.10, 1.12)), feet=A.APART, nod=.0, brow=.5, wide=1.15),
        g_sit=P(hip=(-.05, 0, .15), feet=two((.50, .16, 0), (.38, -.16, 0)), hands=two((-.10, .30, .05), (.24, -.18, .40)), lean=-.06, curl=.6, nod=-.05, brow=.45, wide=1.05), g_give=P(hip=(-.05, 0, .15), feet=two((.46, .20, 0), (.34, -.20, 0)), hands=two((-.16, .30, .05), (.32, -.26, .62)), lean=-.22, curl=.3, nod=-.45, brow=.35, wide=1.1),
        # Blue: few small movements, calm face
        b_cut=P(hip=(-.02, 0, .47), lean=1.0, curl=.3, nod=-.62, hands=two((.22, .42, .55), (.515, -.10, .155)), el=[(-.3, .8, .2), (-.5, -.6, .4)], **KNEES, **CALM), b_cut2=P(hip=(-.02, 0, .475), lean=.98, curl=.3, nod=-.60, hands=two((.22, .42, .55), (.515, -.10, .155)), el=[(-.3, .8, .2), (-.5, -.6, .4)], **KNEES, **CALM), b_rock=P(hip=(-.02, 0, .47), lean=.94, curl=.3, nod=-.72, yaw=.95, hands=two((.22, .42, .55), (.515, -.10, .155)), el=[(-.3, .8, .2), (-.5, -.6, .4)], **KNEES, brow=-.25, wide=1.),
        b_rise=P(hip=(-.10, 0, .72), lean=.40, hands=two((.24, .30, .74), (.16, -.30, .70)), feet=two((.12, .14, 0), (-.28, -.13, 0)), toe=(0, .6), nod=-.1, **CALM), b_back=P(hip=(-.06, 0, .84), lean=.12, hands=two((.16, .28, .90), (.10, -.28, .84)), feet=two((.14, .13, 0), (-.18, -.14, 0)), nod=.05, yaw=.5, **CALM),
        b_climb0=P(hip=(.04, .02, .86), lean=.03, hands=two((.27, .20, 1.86), (.27, -.22, 1.42)), feet=two((.24, .16, .12), (.24, -.16, .44)), nod=.1, toe=(.2, .2), **CALM), b_climb1=P(hip=(.04, -.02, .86), lean=.03, hands=two((.27, .20, 1.42), (.27, -.22, 1.86)), feet=two((.24, .16, .44), (.24, -.16, .12)), nod=.1, toe=(.2, .2), **CALM), b_down=P(hip=(.02, 0, .84), lean=.05, hands=two((.27, .22, 1.34), (.22, -.22, 1.22)), feet=two((.06, .12, 0), (.02, -.12, 0)), nod=.2, **CALM), b_stand=P(lean=.02, hands=two((.08, .22, .82), (.08, -.22, .82)), feet=A.APART, nod=.05, **CALM),
        b_wipe=P(hip=(-.06, 0, .50), lean=.52, curl=.4, nod=.10, hands=two((.50, .16, .54), (.06, -.26, .52)), feet=two((.24, .13, 0), (-.42, -.12, .02)), toe=(0, .9), **CALM), b_wipe2=P(hip=(-.06, 0, .50), lean=.54, curl=.4, nod=.10, hands=two((.56, .02, .52), (.06, -.26, .52)), feet=two((.24, .13, 0), (-.42, -.12, .02)), toe=(0, .9), **CALM), b_grab=P(hip=(-.06, 0, .49), lean=.56, curl=.3, nod=.05, hands=two((.485, .08, .495), (.06, -.26, .52)), feet=two((.24, .13, 0), (-.42, -.12, .02)), toe=(0, .9), **CALM), b_lift=P(hip=(-.05, 0, .56), lean=.32, curl=.2, nod=.02, hands=two((.42, .14, .74), (.06, -.26, .58)), feet=two((.24, .13, 0), (-.42, -.12, .02)), toe=(0, .9), **CALM),
        b_hook0=P(hip=(0, 0, .91), lean=.10, curl=.2, nod=.42, yaw=.45, hands=two((.26, .30, .98), (.04, -.24, .80)), feet=A.APART, **CALM), b_hook1=P(hip=(0, 0, .91), lean=.10, curl=.2, nod=.45, yaw=.55, hands=two((.10, .27, .97), (.04, -.24, .80)), feet=A.APART, el=[(-.9, .4, .1), (-.7, .7, -.3)], **CALM), b_hook2=P(hip=(0, 0, .915), lean=.03, nod=.10, yaw=.10, hands=two((.16, .36, .92), (.04, -.24, .80)), feet=A.APART, brow=.15, wide=.95),
        b_offer=P(hip=(-.14, 0, .86), lean=.84, curl=.3, nod=-.48, hands=two((.46, .16, .90), (.14, -.42, .84)), el=[(-.2, .8, -.2), (-.5, -.6, .4)], feet=two((.06, .15, 0), (-.16, -.15, 0)), brow=.45, wide=.95), b_offer2=P(hip=(-.10, 0, .86), lean=.98, curl=.3, nod=-.58, hands=two((.64, .12, .82), (.18, -.46, .86)), el=[(-.2, .8, -.2), (-.5, -.6, .4)], feet=two((.06, .15, 0), (-.16, -.15, 0)), brow=.42, wide=.92),
        # Red: short jerks, screams.   Purple: one long slow pull
        r_pull0=P(hip=(-.14, 0, .80), lean=-.16, hands=two((.50, -.06, 1.06), (.24, -.16, 1.02)), feet=two((.34, .14, 0), (-.04, -.16, 0)), nod=-.05, brow=-.8, wide=1.2), r_pull1=P(hip=(-.34, 0, .66), lean=-.55, hands=two((.32, -.06, 1.02), (.06, -.16, .98)), feet=two((.34, .14, 0), (-.04, -.16, 0)), nod=.25, brow=-1.1, wide=1.1),
        p_pull0=P(hip=(-.16, 0, .78), lean=-.18, hands=two((.48, .17, 1.00), (.20, .08, .97)), feet=two((.32, .16, 0), (-.06, -.16, 0)), nod=.05, brow=-.6, wide=.95), p_pull1=P(hip=(-.40, 0, .60), lean=-.66, hands=two((.24, .17, .94), (-.04, .08, .92)), feet=two((.32, .16, 0), (-.06, -.16, 0)), nod=.35, brow=-.9, wide=.8),
        r_seat=P(hip=(-.42, 0, .15), lean=-.30, curl=.4, hands=two((-.62, .34, .06), (-.62, -.36, .06)), feet=two((.24, .16, 0), (.06, -.18, 0)), nod=.1, **FEAR), p_seat=P(hip=(-.44, 0, .16), lean=-.22, curl=.4, hands=two((-.60, .36, .06), (-.10, -.34, .40)), feet=two((.22, .18, 0), (.04, -.18, 0)), nod=.1, **FEAR),
        lookover=P(hip=(0, 0, .13), lean=1.48, curl=-.3, feet=sym(-.80, .12, .03), toe=(1.4, 1.4), hands=two((.62, .30, .06), (.60, -.30, .06)), nod=-.55, brow=1., wide=1.3))
    A.CLIPS.update(r_pulling=("loop", 1.146, [(0, PO["r_pull0"], "s"), (.30, PO["r_pull1"], "i"), (.50, PO["r_pull1"], "l"), (1.146, PO["r_pull0"], "s")]), p_pulling=("loop", 2.291, [(0, PO["p_pull0"], "s"), (1.35, PO["p_pull1"], "s"), (1.60, PO["p_pull1"], "l"), (2.291, PO["p_pull0"], "s")]), g_kick=("loop", 1.3, [(0, PO["g_reach"], "s"), (.65, PO["g_reach2"], "s"), (1.3, PO["g_reach"], "s")]), g_falling=("loop", .44, [(0, PO["g_fall"], "s"), (.22, PO["g_fall2"], "s"), (.44, PO["g_fall"], "s")]), b_down_=("loop", 1.146, [(0, PO["b_climb0"], "s"), (.573, PO["b_climb1"], "s"), (1.146, PO["b_climb0"], "s")]), b_cutting=("loop", 1.146, [(0, PO["b_cut"], "s"), (.573, PO["b_cut2"], "s"), (1.146, PO["b_cut"], "s")]))
    A.FREE.update({"g_reach", "g_reach2", "g_jolt", "g_low", "g_hope", "g_breath", "g_kick", "b_climb0", "b_climb1", "b_down_"}); A.AIRY.update({"g_fall", "g_fall2", "g_falling"}); A.FAST.update({"g_touch", "g_squat", "g_falling", "r_pulling", "r_pull1", "g_flinch", "g_jolt", "r_seat", "p_seat"})
    A.LOW.update({"b_cut", "b_cut2", "b_cutting", "b_rock", "b_wipe", "b_wipe2", "b_grab", "b_lift", "g_squat", "g_squat2", "g_squatup", "g_sit", "g_give", "r_seat", "p_seat", "lookover"}); SMO.BUSY.update(PO.keys())

# ------------------------------------------------------------------ what comes back in many scenes
def sh(at, key, set_, cam, act, **k): return dict(at=at, key=key, set=set_, cam=cam, act=act, **{"look": dict(cliff="gale", ledge="nook")[set_], "fx": [SN], **k})
def G(*K): return [(t, n, GR[0] + dx, GR[1], -90, *d) for t, n, dx, *d in K]          # Gold on the rope: (second, pose, metres to the side[, seconds])
def BLUE(pose="b_cutting"): return dict(act=[(0, pose, *BR)], cling=BHANDS)
GOLDL = (.25, -.80)                         # Gold's place on the ledge while the others look down and Blue comes
BLAMP = (-1.15, -.42, 0)                    # Blue kneels at the lamp
BHOOK = (-.90, -.50, -75)                   # Blue stands and hangs the lamp on his hook
BEND = (-.95, -.50, 0); GEND = (.02, -.74, 172)   # last picture
LIT = {"beacon": 1.}; ONFLOOR = {"beacon": [(0, LAMPAT)]}
CLOOP = like_open(BEND, .42)
T = dict(open=0., wide=bar(1), boots=bar(2), grind=beat(10), rise=bar(3), knees=bar(4), strand=beat(19), crack=bar(5), he=bar(6), snap=beat(26), land=beat(29), up=beat(31), break_=bar(8), rock=beat(33), heads=bar(9), cut=beat(38), climb=bar(10), lamp=bar(11), hook=beat(46), hand=bar(12))
DROP = round(bestdrop() - T["snap"], 3); SLOW = slowinto(T["snap"], bestdrop(), .57, .45); DROPA = round(DROP - sum((b - a) * (1 - k) for a, b, k in SLOW), 3)     # DROPA: the drop in the slowed seconds of act

# ---- b3
def b3_slowed(t, S):
    """second of the picture -> second of act / cling, for a scene with slow motion S"""
    return t - sum(max(0., min(t - a, b - a)) * (1 - k) for a, b, k in S)
def b3_dense(K, step=.05):
    """the same soft way as keys, with a value every few hundredths of a second"""
    a, b = K[0][0], K[-1][0]; n = max(1, math.ceil((b - a) / step)); return [(round(a + (b - a) * i / n, 3), round(at_(K, a + (b - a) * i / n), 4)) for i in range(n + 1)]
def b3_stroke(K, S=()):
    """saw= and the cling of Blue's right hand out of one list, so handle and hand stay together"""
    D = b3_dense(K); return D, held("R", [(round(b3_slowed(t, S), 3), (round(-.085 - v, 4), -.215, .155)) for t, v in D], step=.05)
b3_LOOK = (0., -.42, -1.2)
b3_FOG = (-1.7, -6., -1.6)
b3_HESAW, b3_HEHAND = b3_stroke([(0, .19), (.573, .13), (1.146, .18)])
b3_HESWING = [(0, add(WTOP, (-.10, 0, 0))), (1.1, add(WTOP, (.18, 0, 0)))]      # swings out to the right; snap goes on from there (b3_IN) back to the middle
b3_IN = .24
b3_HANG = .035
b3_SAW, b3_HAND = b3_stroke([(0, .16), (DROP - .55, .16), (DROP - .10, .205), (DROP + .04, .10)], SLOW)
b3_GO = round(DROPA + b3_HANG, 3)
b3_DEEP = 1.2                                # the shine lies deeper in this scene, so there is a real way down to it
b3_FALL = [(0, round(WTOP[2] - 1.98, 4))] + [(round(b3_GO + i * .03, 3), round(WTOP[2] - 1.98 - 8.8 * (i * .03) ** 2, 4)) for i in range(21)]      # twice as fast as a real fall: from above it must be seen that he drops
b3_free = A.FREE.update({"b3_breath", "b3_try"})
b3_air = A.AIRY.update({"b3_fall1", "b3_fall2"})
b3_B = dict(hip=(-.02, 0, .47), curl=.3, hands=two((.22, .42, .55), (.515, -.10, .155)), el=[(-.3, .8, .2), (-.5, -.6, .4)], **KNEES)
POSES_0_ = dict(
    # Blue in snap: from the fog his head goes over to the rock, he never looks at Gold
    b3_past=P(**b3_B, lean=1.0, nod=-.60, yaw=-.55, lx=-.6, brow=.15, wide=.92), b3_away=P(**b3_B, lean=.96, nod=-.62, yaw=.85, lx=.9, brow=.05, wide=.95), b3_away2=P(**b3_B, lean=.98, nod=-.62, yaw=.90, lx=1., brow=-.05, wide=.95),
    b3_breath=hangpose((.04, .40, .98), (.08, .10, .10), (-.10, -.10, .05), hip=(-.02, -.02, .885), nod=-.55, side=.06, brow=1.0, wide=1.35),
    b3_try=hangpose((-.04, .56, 1.60), (.20, .10, .26), (.02, -.10, .14), hip=(-.02, -.02, .885), nod=-.62, brow=1.15, wide=1.45),
    b3_fall1=P(hip=(0, 0, .88), lean=-.10, hands=two((-.02, .40, 1.92), (.03, -.34, 1.95)), feet=two((.34, .14, .36), (.00, -.16, .12)), nod=-.50, toe=(.3, .5), **FEAR),
    b3_fall2=P(hip=(0, 0, .88), lean=-.06, hands=two((.04, .46, 1.86), (-.02, -.40, 1.90)), feet=two((.06, .14, .14), (.32, -.16, .34)), nod=-.46, toe=(.5, .3), **FEAR))
b3_low = A.LOW.update({"b3_past", "b3_away", "b3_away2"})
BUSY_0_ = {"b3_past", "b3_away", "b3_away2", "b3_breath", "b3_try", "b3_fall1", "b3_fall2"}
FAST_0_ = {"b3_fall1", "b3_fall2"}
# ---- b4
b4_FEET = two((.06, .20, 0), (.02, -.20, 0))
b4_EL = [(-.3, .9, .1), (-.4, .8, -.3)]
b4_G = (.10, -.62, -90)
b4_PALM = there(b4_G, (.34, .35, .125))
b4_NEARLAMP = (-.66, -1.42, .42)
POSES_1_ = dict(
    b4_touch=P(hip=(-.04, 0, .80), lean=.18, hands=two((.12, .33, 1.60), (.20, -.33, 1.52)), feet=b4_FEET, nod=.0, **FEAR),
    b4_low=P(hip=(-.15, 0, .33), lean=.94, curl=.7, hands=two((.34, .35, .125), (.27, -.31, .43)), feet=b4_FEET, nod=-.95, el=b4_EL, brow=.9, wide=.32),
    b4_alive=P(hip=(-.14, 0, .37), lean=.84, curl=.5, hands=two((.34, .35, .125), (.28, -.31, .51)), feet=b4_FEET, nod=-1.15, el=b4_EL, brow=.8, wide=1.25),
    b4_alarm=P(hip=(-.13, 0, .45), lean=.34, curl=.1, hands=two((.36, .27, .64), (.30, -.31, .58)), feet=b4_FEET, nod=-.95, el=[(-.6, .45, -.5), (-.4, .8, -.3)], brow=1.25, wide=1.35))
# ---- b2
b2_LFAR = (.356, -.012, .571)
b2_LNEAR = (.265, -.053, .505)
def b2_hands(saw, left):
    """both hands of Blue: the right one goes with the handle of the knife when the blade is drawn through the rope. saw = the keys of the field saw"""
    return held("R", [(t, (round(-.085 - v, 4), -.215, .155)) for t, v in saw]) + [(-1., 9., "L", left)]
b2_SAWG = [(0, .15), (.50, .19), (1.10, .13)]
b2_SAWK = [(0, .13), (.55, .19), (1.12, .13), (1.72, .17)]
b2_SAWS = [(0, .17), (.03, .17), (.11, .105), (.34, .175), (.57, .130)]
b2_UP = [(0, add(W0, (0, 0, .08))), (.14, add(W0, (0, 0, .07))), (.66, add(W0, (0, 0, .29))), (.98, add(W0, (0, 0, .27))), (1.72, add(WTOP, (0, 0, .015))), (2.0, WTOP)]
b2_CUT = dict(hip=(-.02, 0, .47), hands=two((.35, .41, .505), (.515, -.10, .155)), el=[(-.3, .8, .2), (-.5, -.6, .4)], **KNEES)
def b2_hang(left, fl, fr, **k): return P(**{**dict(hip=(-.02, -.05, .885), side=.13, hands=two(left, (.03, -.16, 1.98)), feet=two(fl, fr), toe=(.5, .7), tilt=.0), **k})
POSES_2_ = dict(
    b2_fear=b2_hang((.20, .30, .99), (.04, .09, .08), (-.08, -.09, .05), nod=-.06, brow=1.2, wide=1.3),
    b2_jerk=b2_hang((.20, .56, 1.20), (.18, .12, .30), (-.10, -.11, .16), nod=-.16, brow=1.1, wide=1.35, side=.10),
    b2_side=b2_hang((.16, .66, 1.46), (.02, .10, .10), (.10, -.10, .16), nod=-.20, brow=.8, wide=1.25, side=.14),
    b2_hope=b2_hang((.10, .46, 1.88), (.12, .10, .16), (-.12, -.10, .06), nod=-.22, brow=.55, wide=1.15),
    b2_hope2=b2_hang((.08, .42, 1.92), (.02, .10, .10), (-.02, -.10, .10), nod=-.26, brow=.5, wide=1.12, side=.15),
    b2_kneel=P(**b2_CUT, lean=1.0, curl=.3, nod=-.62, brow=.20, wide=.90),
    b2_dart=P(**b2_CUT, lean=.99, curl=.3, nod=-.62, brow=.05, wide=1.0, lx=1.1),
    b2_rock=P(**b2_CUT, lean=.94, curl=.3, nod=-.16, yaw=1.20, tilt=-.84, brow=-.25, wide=1.0, lx=.6))
BUSY_2_ = {"b2_fear", "b2_jerk", "b2_side", "b2_hope", "b2_hope2", "b2_kneel", "b2_dart", "b2_rock"}
b2_known = (A.FREE.update({"b2_fear", "b2_jerk", "b2_side", "b2_hope", "b2_hope2"}), A.LOW.update({"b2_kneel", "b2_dart", "b2_rock"}))
# ---- b5
b5_WALL = dict(feet=two((.03, .15, 0), (.00, -.15, 0)))
b5_BELLY = dict(hip=(0, 0, .13), curl=-.3, feet=sym(-.80, .12, .03), toe=(1.4, 1.4))
b5_IN, b5_OUT = (-1., .25, .05), (-.35, .9, .35)
b5_BY = dict(feet=two((.02, .17, 0), (-.02, -.17, 0)))
def b5_P(**k):
    """a pose of this part. motion.relax lifts the hip of every standing pose of a part by .04, so it is taken off here"""
    x, y, z = k["hip"]; return P(**{**k, "hip": (x, y, z - .04 if z >= .84 else z)})
POSES_3_ = dict(
    # rock: flat against the wall, higher, down behind his arm with the face away from the blow, out again
    b5_press=b5_P(hip=(-.11, 0, .885), lean=-.10, curl=-.4, hands=two((-.20, .54, 1.12), (-.18, -.54, 1.02)), el=[(-.5, .8, -.4), (-.5, .8, -.4)], nod=-.42, yaw=.30, lx=.7, lz=.7, brow=1.2, wide=1.35, **b5_WALL),
    b5_brace=b5_P(hip=(-.13, 0, .905), lean=-.14, curl=-.6, hands=two((-.21, .58, 1.28), (-.17, -.58, 1.12)), el=[(-.5, .8, -.4), (-.5, .8, -.4)], nod=-.30, yaw=.22, lx=.8, lz=.5, brow=1.3, wide=1.35, **b5_WALL),
    b5_duck=b5_P(hip=(-.12, -.03, .62), lean=.26, curl=.9, hands=two((.27, .07, 1.52), (.24, -.12, 1.00)), el=[(.2, .9, .5),(-.2, .9, -.4)], nod=.18, yaw=-.55, tilt=-.14, side=-.05, brow=1.1, wide=.30, **b5_WALL),
    b5_shake=b5_P(hip=(-.12, -.04, .59), lean=.31, curl=1.1, hands=two((.31, .05, 1.47), (.24, -.10, .97)), el=[(.2, .9, .5),(-.2, .9, -.4)], nod=.24, yaw=-.60, tilt=-.17, side=-.06, brow=1.1, wide=.30, **b5_WALL),
    b5_peek=b5_P(hip=(-.12, -.02, .70), lean=.14, curl=.6, hands=two((.28, .24, 1.34), (.22, -.14, 1.06)), el=[(.1, .9, .0),(-.2, .9, -.4)], nod=.02, yaw=-.05, tilt=-.05, lx=.9, lz=-.3, brow=1.2, wide=1.35, **b5_WALL),
    b5_after=b5_P(hip=(-.11, 0, .84), lean=-.05, curl=.0, hands=two((-.18, .44, 1.00), (.18, -.20, 1.00)), el=[(-.5, .8, -.4), (-.3, .9, -.4)], nod=.16, yaw=.22, lx=.6, lz=-.8, brow=.9, wide=1.25, **b5_WALL),
    # heads: Gold from behind
    b5_up=b5_P(hip=(0, 0, .915), lean=-.10, curl=-.1, hands=two((.06, .23, .77), (.24, -.27, .92)), nod=-.62, yaw=.10, **b5_BY),
    b5_breath=b5_P(hip=(0, .01, .928), lean=-.15, curl=-.6, hands=two((.04, .28, .81), (.24, -.31, .97)), nod=-.66, yaw=.14, **b5_BY),
    b5_sink=b5_P(hip=(-.02, 0, .89), lean=.08, curl=.7, hands=two((.07, .21, .80), (.34, -.20, 1.10)), nod=.34, yaw=-.45, tilt=.05, **b5_BY),
    # heads: the two at the edge
    b5_rlow=b5_P(lean=1.52, hands=two((.50, .26, .07), (.52, -.28, .07)), el=[b5_IN, b5_IN], nod=-.20, brow=1.1, wide=1.3, **b5_BELLY),
    b5_rsee=b5_P(lean=1.38, hands=two((.68, .24, .05), (.68, -.26, .05)), el=[b5_IN, b5_IN], nod=-.40, brow=1.2, wide=1.35, **b5_BELLY),
    b5_rwave=b5_P(lean=1.30, hands=two((.68, .24, .05), (.62, -.50, .52)), el=[b5_IN, b5_OUT ], nod=-.45, brow=.9, wide=1.25, **b5_BELLY),
    b5_rwave2=b5_P(lean=1.31, hands=two((.68, .24, .05), (.66, -.26, .60)), el=[b5_IN, b5_OUT ], nod=-.42, tilt=.12, brow=.9, wide=1.25, **b5_BELLY),
    # Purple's wide arms tear out a spike when they reach forward (skin of build 1.28), so they lie beside his body behind the snow of the edge
    b5_plow=b5_P(lean=1.52, hands=two((.02, .27, .09), (.02, -.27, .09)), el=[(.1, 1, .1), (.1, 1, .1)], nod=-.30, brow=1.0, wide=1.2, **b5_BELLY),
    b5_psee=b5_P(lean=1.38, hands=two((.05, .27, .09), (.05, -.27, .09)), el=[(.1, 1, .1), (.1, 1, .1)], nod=-.50, brow=1.1, wide=1.3, **b5_BELLY),
    b5_pease=b5_P(lean=1.47, hands=two((.03, .27, .09), (.03, -.27, .09)), el=[(.1, 1, .1), (.1, 1, .1)], nod=-.32, tilt=-.20, brow=.5, wide=.85, **b5_BELLY),
    # cut: looks, looks closer, understands, hears something at the wall
    b5_see=b5_P(hip=(0, 0, .91), lean=.07, curl=.5, hands=two((.06, .20, .82), (.36, -.17, 1.08)), nod=.26, yaw=-.14, lz=-.6, lx=-.3, brow=-.2, wide=.95, **b5_BY),
    b5_closer=b5_P(hip=(.02, 0, .905), lean=.12, curl=.7, hands=two((.07, .20, .82), (.38, -.17, 1.17)), nod=.24, yaw=-.18, tilt=.07, lz=-.8, lx=-.4, brow=-.35, wide=.78, **b5_BY),
    b5_knows=b5_P(hip=(-.03, 0, .915), lean=-.06, curl=-.1, hands=two((.05, .22, .84), (.38, -.18, 1.17)), nod=.12, yaw=-.12, lz=-.9, lx=-.4, brow=1.2, wide=1.35, **b5_BY),
    b5_eyes=b5_P(hip=(-.03, 0, .915), lean=-.05, curl=-.1, hands=two((.05, .22, .84), (.37, -.18, 1.16)), nod=.06, yaw=-.16, lz=.5, lx=-1.1, brow=1.0, wide=1.35, **b5_BY),
    b5_turn=b5_P(hip=(-.01, 0, .915), lean=-.02, curl=.0, hands=two((.05, .22, .82), (.34, -.16, 1.12)), nod=-.20, yaw=-.62, lz=.4, lx=-.6, brow=.8, wide=1.3, **b5_BY))
b5_DUST = lambda t, at, size, n, a, dur=1.3: dict(k="puff", t=t, at=at, size=size, n=n, a=a, dur=dur)
b5_HIT = round(T["break_"] + 1.145 - T["rock"], 3)
# ---- b1
def b1_w(K): return [(t, add(W0, (x, 0, z))) for t, x, z in K]
def b1_gold(K, N): return [(-.5, N[0], GR[0] + K[0][1], GR[1], -90)] + [(a[0], n, GR[0] + b[1], GR[1], -90, round(b[0] - a[0], 3)) for a, b, n in zip(K, K[1:], N[1:])]
def b1_hands(K): return held("R", [(t + .02, (round(-.085 - s, 4), -.215, .155)) for t, s in K]) + [(-1., 9., "L", (.335, .040, .562))]
b1_K = dict(KNEES, **CALM)
def b1_B(**k): return P(**{**b1_K, **dict(curl=.3, hands=two((.22, .42, .55), (.515, -.10, .155)), el=[(-.3, .8, .2), (-.5, -.6, .4)]), **k})
def b1_G(left, fl, fr, **k): return P(**{**dict(hip=(-.02, -.02, .885), hands=two(left, (.03, -.16, 1.98)), feet=two(fl, fr), toe=(.5, .7), tilt=.04, **FEAR), **k})
b1_RF = dict(feet=two((.34, .14, 0), (-.04, -.16, 0)))
b1_PE = dict(el=[(-.25, .55, -.8), (-.2, .15, -1.)])
POSES_4_ = dict(
    b1_up=b1_G((-.08, .32, 1.92), (.24, .11, .22), (-.16, -.11, .10), nod=-.62, yaw=.05, side=.02),
    b1_up2=b1_G((.05, .25, 1.95), (-.14, .11, .12), (.22, -.11, .28), nod=-.66, side=-.03),
    b1_drop=b1_G((.18, .52, 1.66), (.34, .14, .42), (-.26, -.13, .30), nod=-.50, side=-.06),
    b1_catch=b1_G((-.02, .40, 1.86), (.08, .10, .08), (-.10, -.10, .07), nod=-.60, side=.04),
    b1_cout=b1_B(hip=(-.04, .01, .475), lean=.97, nod=-.60, tw=-.08), b1_cin=b1_B(hip=(.0, -.01, .465), lean=1.09, nod=-.62, tw=.08),
    b1_close=b1_B(hip=(.0, 0, .452), lean=1.20, nod=-1.02, tw=.08), b1_close2=b1_B(hip=(-.02, .01, .460), lean=1.14, nod=-.94, tw=-.05),
    b1_rtug=P(hip=(-.13, 0, .78), lean=.02, hands=two((.48, -.06, 1.05), (.22, -.16, 1.01)), nod=.02, yaw=.60, brow=-1., wide=1.2, **b1_RF),
    b1_rcry=P(hip=(-.05, 0, .79), lean=.24, curl=-.2, hands=two((.52, -.06, 1.06), (.26, -.16, 1.02)), nod=.0, yaw=.75, brow=-1.2, wide=1.3, **b1_RF),
    b1_rback=P(hip=(-.20, 0, .76), lean=-.30, hands=two((.46, -.06, 1.05), (.20, -.16, 1.01)), nod=-.18, yaw=.45, brow=-.9, wide=1.2, **b1_RF),
    b1_pdig=P(hip=(-.10, 0, .79), lean=-.08, hands=two((.50, .16, 1.03), (.32, .09, 1.02)), feet=two((.29, .16, .10), (-.06, -.16, 0)), toe=(-.40, 0), nod=.0, yaw=.50, brow=-.6, wide=1., **b1_PE),
    b1_pset=P(hip=(-.17, 0, .75), lean=-.16, hands=two((.48, .16, 1.00), (.30, .09, .99)), feet=two((.32, .16, 0), (-.06, -.16, 0)), toe=(-.08, 0), nod=.12, yaw=.55, brow=-.8, wide=.85, **b1_PE),
    b1_pheave=P(hip=(-.37, 0, .61), lean=-.60, hands=two((.24, .16, .94), (.06, .09, .93)), feet=two((.32, .16, 0), (-.06, -.16, 0)), toe=(-.22, -.06), nod=.32, yaw=.55, brow=-1.1, wide=.75, **b1_PE))
b1_free = A.FREE.update({"b1_up", "b1_up2", "b1_drop", "b1_catch"})
b1_o = [(0, 0, 0), (.57, .05, 0), (1.145, -.03, 0), (1.32, -.04, -.17), (1.50, -.02, -.075), (1.70, .0, -.11), (2.30, .04, -.10)]
b1_os = [(-.15, .12), (.26, .25), (.573, .10), (.84, .26), (1.145, .07), (1.46, .09), (1.84, .22), (2.30, .13)]
b1_wk = [(0, .04, -.10), (.57, -.02, -.10), (1.15, .03, -.06), (1.46, .0, .06), (1.74, -.02, .015), (2.30, .02, .02)]
b1_ws = [(0, .13), (.573, .24), (1.146, .10), (1.72, .24), (2.30, .12)]
# ---- b7
b7_FEET = A.APART
b7_EL = [(-.9, .4, .1), (-.7, .7, -.3)]
b7_OE = [(-.2, .8, -.2), (-.5, -.6, .4)]
b7_OF = [(.06, .15, 0), (-.16, -.15, 0)]
b7_G = (.30, -.62, 168)
b7_GE = [(-.8, .5, .1), (-.15, -.2, -1.)]
# hand: the two wrists meet at 1.5 s (29.0 s of the film), hold, and Blue begins to pull him up
b7_HB = [(0, (-.57, -.30, .80)), (.55, (-.44, -.38, .82)), (1.05, (-.36, -.39, .80)), (1.50, (-.285, -.395, .755)), (1.72, (-.285, -.395, .755)), (2.27, (-.32, -.395, .815))]
b7_HG = [(0, (.10, -.39, .40)), (.45, (.10, -.39, .40)), (.95, (.05, -.40, .51)), (1.50, (-.125, -.405, .67)), (1.72, (-.125, -.405, .67)), (2.27, (-.16, -.405, .73))]
b7_low = A.LOW.update({"b7_sit", "b7_lift", "b7_reach", "b7_reach2"})
POSES_5_ = dict(
    # hook: lift over the hook, set down on the beat, let go, look up
    b7_bring=P(hip=(0, .01, .87), lean=.10, curl=.2, nod=.40, yaw=.45, hands=[(.25, .31, .97), (.04, -.24, .80)], feet=b7_FEET, el=b7_EL, **CALM),
    b7_over=P(hip=(.0, -.02, .875), lean=.07, curl=.2, nod=.42, yaw=.52, side=-.03, hands=[(.15, .26, 1.07), (.04, -.24, .81)], feet=b7_FEET, el=b7_EL, **CALM),
    b7_on=P(hip=(-.01, -.01, .86), lean=.12, curl=.3, nod=.45, yaw=.55, hands=[(.12, .24, .955), (.04, -.24, .80)], feet=b7_FEET, el=b7_EL, **CALM),
    b7_let=P(hip=(0, .02, .875), lean=.02, nod=.06, yaw=.34, hands=[(.20, .40, .90), (.04, -.24, .80)], feet=b7_FEET, el=b7_EL, brow=.18, wide=.95),
    # hand: Blue
    b7_off0=P(hip=(-.12, 0, .82), lean=.90, curl=.3, nod=-.50, hands=[(.38, .20, .80), (.24, -.21, .60)], el=b7_OE, feet=b7_OF, brow=.45, wide=.95),
    b7_off1=P(hip=(-.11, .01, .815), lean=.95, curl=.3, nod=-.55, hands=[(.52, .12, .82), (.24, -.21, .58)], el=b7_OE, feet=b7_OF, brow=.45, wide=.95),
    b7_off2=P(hip=(-.09, 0, .805), lean=1.0, curl=.3, nod=-.58, hands=[(.57, .11, .80), (.24, -.21, .58)], el=b7_OE, feet=b7_OF, brow=.42, wide=.92),
    # hand: Gold, on the ground, back to us
    b7_sit=P(hip=(-.05, 0, .15), feet=[(.46, .20, 0), (.34, -.20, 0)], hands=[(-.16, .30, .05), (.24, -.18, .40)], el=b7_GE, lean=-.04, curl=.6, nod=-.15, brow=.45, wide=1.05),
    b7_lift=P(hip=(-.05, 0, .15), feet=[(.46, .20, 0), (.34, -.20, 0)], hands=[(-.16, .30, .05), (.25, -.21, .47)], el=b7_GE, lean=-.08, curl=.4, nod=-.25, brow=.45, wide=1.1),
    b7_reach=P(hip=(-.04, 0, .15), feet=[(.46, .20, 0), (.34, -.20, 0)], hands=[(-.16, .30, .05), (.31, -.15, .56)], el=b7_GE, lean=.02, curl=.1, nod=-.30, brow=.35, wide=1.1),
    b7_reach2=P(hip=(-.03, 0, .15), feet=[(.46, .20, 0), (.34, -.20, 0)], hands=[(-.16, .30, .05), (.335, -.145, .58)], el=b7_GE, lean=.05, curl=.1, nod=-.33, brow=.30, wide=1.1))
BUSY_5_ = {"b7_bring", "b7_over", "b7_on", "b7_let", "b7_off0", "b7_off1", "b7_off2", "b7_sit", "b7_lift", "b7_reach", "b7_reach2"}
# ---- b6
def b6_marks():
    """the steps world.scrapes() kicked into the wall, lowest first: (side, x, height). Same dice, same order. side 0 = Blue's left while he faces the wall"""
    R = random.Random(9); z, i, O = EDGE_Z - .35, 0, []
    while z > .30:
        s = 1 if i % 2 else -1; X = -1.15 + s * .16 + R.uniform(-.05, .05); R.uniform(.22, .34); R.uniform(-.03, .03); O.append((0 if s < 0 else 1, round(X, 4), round(z, 4))); z -= R.uniform(.34, .46); i += 1
    return O[::-1]
b6_M = b6_marks()
b6_X, b6_Y = -1.15, -.46
def b6_foot(n, Z): return (-.14 - b6_Y, b6_X - b6_M[n][1], round(b6_M[n][2] + .08 - Z, 4))
def b6_Z(n): return round(b6_M[n][2] - .06, 4)
def b6_on(n, **k):
    """he stands with one boot on step n, the other one still on step n + 1. (motion.relax adds .04 to the hips)"""
    a, b = b6_foot(n, b6_Z(n)), b6_foot(n + 1, b6_Z(n)); l = b6_M[n][0] == 0
    return P(**{**dict(hip=(.04, .02 if l else -.02, .82), lean=.03, nod=.05, hands=[(.39, .20, 1.45), (.39, -.18, 1.45)], feet=[a, b] if l else [b, a], toe=(.2, .2), **CALM), **k})
b6_MOVES = [(-.13, .36, "b6_s2", b6_Z(2), "b_climb0"), (.24, .36, "b6_s1", b6_Z(1), "b_climb1"), (.61, .36, "b6_s0", b6_Z(0), "b_climb0"), (.98, .24, "b6_feel", .30, "b_climb0"), (1.225, .207, "b6_touch", 0., "b_climb0"), (1.45, .268, "b6_both", 0., None)]
b6_ZK = [(-.5, b6_Z(3))] + [q for (a, d, n, z, f), z0 in zip(b6_MOVES, [b6_Z(3)] + [m[3] for m in b6_MOVES]) for q in ((a, z0), (round(a + d, 3), z))]
b6_ACT = [(-.5, "b6_s3", b6_X, b6_Y, 90), (-.1301, "b_climb1", b6_X, b6_Y, 90, 1e6)] + [q for i, (a, d, n, z, f) in enumerate(b6_MOVES) for q in [(a, n, b6_X, b6_Y, 90, d)] + ([(round(b6_MOVES[i + 1][0] - .0001, 4), f, b6_X, b6_Y, 90, 1e6)] if f else [])]
def b6_grip(n): return (b6_M[n][1] + (.22 if b6_M[n][0] else -.17), -.12, b6_M[n][2] + .15)      # on top of the knob of stone that world.scrapes() puts beside every step
def b6_climbhand(hand, K, t1, step=.05):
    """cling along [(second, point, how far away from the wall in the middle of the way there)]"""
    def at(t):
        for (a, p, _), (b, q, w) in zip(K, K[1:]):
            if a <= t < b: u = (t - a) / (b - a); e = ease(u); return (p[0] + (q[0] - p[0]) * e + (1.5 * w * math.sin(math.pi * u) if hand == "R" else -1.5 * w * math.sin(math.pi * u)), p[1] + (q[1] - p[1]) * e - w * math.sin(math.pi * u), p[2] + (q[2] - p[2]) * e)
        return K[0][1] if t < K[0][0] else K[-1][1]
    n = math.ceil((t1 + .2) / step); T_ = [round(-.2 + i * step, 3) for i in range(n)]; return [(t, t1 if t == T_[-1] else t + .30, hand, at(t + .03)) for t in T_]
b6_LH = b6_climbhand("L", [(-1., b6_grip(6), 0), (.33, b6_grip(6), 0), (.64, b6_grip(4), .10), (1.0, b6_grip(4), 0), (1.26, b6_grip(2), .10), (1.56, b6_grip(2), 0), (1.76, (-1.40, -.43, .65), .06)], 1.78)
b6_RH = b6_climbhand("R", [(-1., b6_grip(7), 0), (-.04, b6_grip(7), 0), (.27, b6_grip(5), .10), (.70, b6_grip(5), 0), (1.01, b6_grip(3), .10), (1.33, b6_grip(3), 0), (1.53, b6_grip(1), .08), (1.64, b6_grip(1), 0), (1.80, (-.89, -.43, .65), .05)], 1.82)
b6_GEYES = [(round(i * .12, 2), (-1.15, -1.0, round(at_(b6_ZK, i * .12) + 1.6, 3))) for i in range(16)] + [(1.95, (-1.02, -.95, 1.45))]
b6_CRUMBS = [dict(k="grit", t=t, at=(b6_M[n][1], -.10, b6_M[n][2] + .04), n=7, wide=.09, dur=.18, size=1.) for t, n in ((.23, 2), (.60, 1), (.97, 0), (1.22, 0))]
b6_BK = (-1.12, -.42, -12)
b6_WIPE = [(-1., (-.72, -.27, .455)), (.02, (-.72, -.27, .455)), (.14, (-.665, -.45, .435)), (.28, (-.565, -.445, .425)), (.38, (-.53, -.42, .50)), (.55, (-.635, -.338, .474)), (.65, (-.635, -.338, .474)), (.90, (-.62, -.38, .64)), (1.15, (-.60, -.42, .82))]
POSES_6_ = dict(
    b6_s3=b6_on(3), b6_s2=b6_on(2), b6_s1=b6_on(1), b6_s0=b6_on(0),
    b6_feel=P(hip=(.04, .02, .82), lean=.06, nod=.05, hands=[(.39, .20, 1.3), (.39, -.18, 1.5)], feet=[b6_foot(0, .30), (.26, -.15, .10)], toe=(.2, .65), **CALM),
    b6_touch=P(hip=(.02, -.02, .78), lean=.10, nod=.08, hands=[(.35, .30, 1.45), (.10, -.24, .80)], feet=[(.26, .18, .34), (.08, -.14, 0)], toe=(.5, 0), **CALM),
    b6_both=P(hip=(-.02, 0, .77), lean=.14, nod=.05, hands=[(.05, .25, .65), (.04, -.26, .65)], feet=[(.03, .14, 0), (.08, -.14, 0)], **CALM),
    b6_turn=P(hip=(0, 0, .87), lean=.05, hands=[(.10, .21, .84), (.05, -.23, .81)], feet=[(.03, .14, 0), (-.03, -.14, 0)], **CALM),
    b6_bow=P(hip=(-.08, 0, .78), lean=.42, curl=.3, hands=[(.34, .18, .74), (.08, -.25, .74)], feet=[(.03, .14, 0), (-.03, -.14, 0)], **CALM),
    b6_wait=P(hip=(-.01, .01, .87), lean=-.06, hands=[(.05, .22, .82), (.32, -.10, 1.14)], feet=[(.02, .19, 0), (-.02, -.19, 0)], brow=.7, wide=1.2),
    b6_wait2=P(hip=(.01, -.02, .865), lean=.0, curl=.2, hands=[(.08, .21, .82), (.30, -.12, 1.08)], feet=[(.02, .19, 0), (-.02, -.19, 0)], brow=.6, wide=1.15),
    b6_give=P(hip=(-.14, 0, .64), lean=.36, curl=.8, hands=[(.20, .26, .58), (.28, -.20, .80)], feet=[(.02, .19, 0), (-.02, -.19, 0)], brow=.75, wide=1.1),
    b6_kneel0=P(hip=(-.06, 0, .49), lean=.48, curl=.4, hands=[(.44, .24, .46), (.06, -.26, .52)], feet=[(.17, .13, 0), (-.42, -.12, .02)], toe=(0, .9), **CALM),
    b6_kneel1=P(hip=(-.05, -.01, .485), lean=.58, curl=.5, tw=-.12, hands=[(.56, .10, .46), (.06, -.26, .52)], feet=[(.17, .13, 0), (-.42, -.12, .02)], toe=(0, .9), **CALM),
    b6_take=P(hip=(-.05, 0, .46), lean=.55, curl=.4, hands=[(.50, .19, .47), (.05, -.26, .50)], feet=[(.17, .13, 0), (-.42, -.12, .02)], toe=(0, .9), **CALM),
    b6_rise=P(hip=(-.01, .01, .69), lean=.24, curl=.2, hands=[(.55, .12, .80), (.02, -.26, .64)], feet=[(.17, .13, 0), (-.40, -.12, .02)], toe=(0, .95), brow=.25, wide=.95),
    b6_sit0=P(hip=(-.05, 0, .15), feet=[(.34, .16, 0), (.25, -.16, 0)], hands=[(-.12, .30, .05), (.20, -.18, .44)], lean=.0, curl=.7, brow=.5, wide=1.05),
    b6_sit1=P(hip=(-.05, 0, .15), feet=[(.34, .16, 0), (.25, -.16, 0)], hands=[(-.12, .30, .05), (.22, -.17, .43)], lean=-.10, curl=.3, brow=.65, wide=1.15))
SHOTS = [
    sh(T["open"], "open", "cliff", push(*OPEN, "down the rope to Gold, so we feel how far it is", to=((.285, -1.70, 1.09), (.055, -.824, .303), 17.2), hand=.12),
       dict(B=[(0, "b_cut", *BR), (.01, "b1_cout", *BR, .27), (.28, "b1_cin", *BR, .30), (.58, "b1_cout", *BR, .27), (.86, "b1_close", *BR, .32), (1.48, "b1_close2", *BR, .40), (1.88, "b1_close", *BR, .42)],
            G=b1_gold(b1_o, ["b1_up", "b1_up2", "b1_up", "b1_drop", "b1_catch", "b1_up2", "b1_up"])), cling={"B": b1_hands(b1_os), "G": held("R", b1_w(b1_o))}, z={"G": rootz(b1_w(b1_o))},
       strands=[(0, 3), (1.145, 2)], knife=KNIFE, saw=b1_os, mouth={"G": [(0, (-.6, 1.2)), (1.0, (-.6, .8)), (1.2, (-.6, 1.4)), (2.2, (-.6, 1.1))], "B": (0, 0)}, fingers=FB + FG, crack=.05, hit=[1.145], hitk=.3,
       fx=[SN, dict(k="grit", t=1.145, at=(0, -.29, .12), n=9, wide=.05, dur=.12, size=.6), dict(k="grit", t=.25, at=(-.18, -.42, -.08), n=9, wide=.16, dur=1.5, size=.8)], fstop=9.),
    sh(T["wide"], "wide", "cliff", push((2.7, -13.0, 1.3), (2.98, 0, -.1), 35, "the whole danger once, then to the two who pull and the crack beside them", to=((3.75, -8.0, 1.35), (4.14, 0, 1.12), 35), t=(.13, .60), ease=(.35, .5), hand=.1),
       dict(B=[(0, "b1_cout", *BR), (.02, "b1_cin", *BR, .50), (.573, "b1_cout", *BR, .50), (1.146, "b1_cin", *BR, .50), (1.72, "b1_cout", *BR, .50)], G=b1_gold(b1_wk, ["b1_up", "b1_up2", "b1_up", "b1_catch", "b1_up2", "b1_up"]), R=[(0, "b1_rback", *RR), (.22, "b1_rcry", *RR, .22), (1.10, "r_pull1", *RR, .34), (1.80, "b1_rcry", *RR, .40)], P=[(0, "p_pulling", *PR)]),
       cling={"B": b1_hands(b1_ws), "G": held("R", b1_w(b1_wk))}, z={"G": rootz(b1_w(b1_wk))},
       strands=[(0, 2)], knife=KNIFE, saw=b1_ws, mouth={"R": [(0, (-.4, .3)), (.36, (-.4, 1.4)), (1.15, (-.4, 1.2)), (1.35, (-.4, .3)), (1.85, (-.4, .4)), (2.1, (-.4, 1.3))], "G": (-.6, .9), "P": (-.5, 0), "B": (0, 0)}, fingers=FB + FG + FRP, crack=[(0, .28), (1.16, .28), (1.46, .40)], look="galefar",
       fx=[SNFAR, dict(k="grit", t=1.18, at=(1.7, -.35, .6), n=20, wide=.6, dur=.7, size=2.2), PUFF(1.2, (4.25, .45, 0), 1.6, 8), PUFF(1.25, (1.9, -.45, .25), 2.2, 8)], fstop=16.),
    sh(T["boots"], "boots", "cliff", hold((4.22, -2.38, .31), (4.60, .85, .80), 18, "low at the boots: both pull, and behind Red's back the rock answers"),
       dict(R=[(0, "b1_rcry", *RR), (.50, "b1_rtug", *RR, .30), (.86, "b1_rcry", *RR, .30)], P=[(0, "b1_pdig", *PR), (.02, "b1_pset", *PR, .14), (.20, "b1_pheave", *PR, .95)]), strands=[(0, 2)], gz=-1.9, mouth={"R": [(0, (-.4, 1.2)), (.5, (-.5, .5))], "P": [(0, (-.5, .0)), (.7, (-.8, .12))]},
       fingers=[F("R", "L"), F("R", "R"), F("P", "L", "rope", [(0, .45), (.20, 1.)]), F("P", "R", "rope", [(0, .7), (.14, 1.)])], crack=[(0, .40), (.50, .40), (.72, .46)],
       fx=[SN, dict(k="grit", t=.60, at=(3.40, -.10, .62), n=16, wide=.22, dur=.35, size=1.3), PUFF(.12, (5.25, .72, .02), 1.3, 12), dict(k="grit", t=.11, at=(5.24, .74, .06), n=14, wide=.10, dur=.12, size=.9), PUFF(.62, (5.30, .72, .02), 1.0, 8)]),
    sh(T["grind"], "grind", "cliff", push((.75, -3.05, 1.00), (1.28, .25, .84), 33, "the rock answers every pull with a crack, so we go to the crack", to=((1.30, -2.45, .74), (1.72, .25, .72), 43), hand=.1),
       dict(B=[(0, "b2_kneel", *BR)]), cling={"B": b2_hands(b2_SAWG, b2_LFAR)}, strands=[(0, 2)], gz=-1.75, knife=KNIFE, saw=b2_SAWG, fingers=FB, crack=[(0, .46), (.16, .46), (.28, .50), (.50, .505), (.62, .56), (1.0, .565), (1.10, .58)],
       sink=[(0, 0), (.52, 0), (.58, .016), (.74, 0)], hit=[.573], hitk=.55, fx=[SN, dict(k="grit", t=0., at=(1.03, .30, 1.0), n=9, wide=.08, dur=1.1), dict(k="grit", t=.18, at=(1.75, -.42, .62), n=10, wide=.35, dur=.4), dict(k="grit", t=.573, at=(1.50, -.38, .62), n=34, wide=.55, dur=.55), dict(k="puff", t=.573, at=(1.60, -.45, .22), size=1.3, n=7, a=.06)]),
    sh(T["rise"], "rise", "cliff", push((.80, -3.75, -1.75), (.10, -.42, -2.78), 36, "we rise with Gold and come close enough to see his hope", to=((.55, -2.75, -1.42), (.12, -.42, -2.20), 36), t=(.08, 1.), hand=.12),
       dict(G=G((0, "b2_fear", 0), (.16, "b2_jerk", .03, .42), (.70, "b2_side", -.02, .42), (1.10, "b2_hope", .02, .50), (1.72, "b2_hope2", 0, .55))), cling={"G": held("R", b2_UP)}, z={"G": rootz(b2_UP)},
       strands=[(0, 2)], mouth={"G": [(0, (-.6, .6)), (.35, (-.5, .95)), (.95, (-.2, .4)), (1.55, (.6, .10)), (2.2, (.75, .06))]}, fingers=FG, fx=[SN, dict(k="grit", t=.25, at=(-.42, -.40, -.95), n=7, wide=.18, dur=1.2), dict(k="grit", t=1.05, at=(.42, -.62, -.55), n=11, wide=.24, dur=.30, size=2.1)]),      # bigger stones of the rock fall past him while he begins to hope
    sh(T["knees"], "knees", "cliff", travel([(0, (.75, .00, .19), (-.22, .24, .34), 28), (.30, (.76, -.03, .21), (-.21, .23, .37), 28), (.72, (.83, -1.12, .96), (-.02, -.08, .86), 39), (1, (.80, -1.22, 1.00), (.0, -.10, .90), 42)], "from the snowy knee and the empty hook to the eyes that watch the rock", hand=.1),
       dict(B=[(0, "b2_kneel", *BR), (.74, "b2_dart", *BR, .10), (.90, "b2_rock", *BR, .30)]), cling={"B": b2_hands(b2_SAWK, b2_LNEAR)}, strands=[(0, 2)], gz=-1.47, knife=KNIFE, saw=b2_SAWK, mouth={"B": (0, 0)}, fingers=FB, crack=.60),
    sh(T["strand"], "strand", "cliff", hold((.42, -1.00, .34), (.055, -.22, .20), 29, "only the blade and the last threads"),
       dict(B=[(0, "b2_rock", *BR)]), cling={"B": b2_hands(b2_SAWS, b2_LNEAR)}, strands=[(0, 2), (.03, 1)], gz=-1.47, knife=KNIFE, saw=b2_SAWS, mouth={"B": (0, 0)}, fingers=FB, crack=.62, hit=[.03], hitk=.35, fx=[SN, dict(k="grit", t=.03, at=(0, -.262, .14), n=9, wide=.05, dur=.12, size=.5)]),
    sh(T["crack"], "crack", "cliff", push((8.9, -1.45, 1.95), (4.75, .80, 1.10), 36, "past the two who only look at Gold, to what they do not see", to=((5.15, -1.05, .98), (3.12, .42, .78), 36), t=(.10, .74), hand=.12),
       dict(R=[(0, "r_pulling@1+.873", *RR)], P=[(0, "p_pulling@1+.25", *PR)]), eyes={"R": [(0, b3_LOOK)], "P": [(0, b3_LOOK)]}, strands=[(0, 1)], gz=-1.47, mouth={"R": [(0, (-.5, .5)), (.35, (-.5, .6)), (.55, (-.5, 1.3)), (1.1, (-.5, .7))], "P": (-.6, .15)}, fingers=FRP,
       crack=[(0, .66), (.48, .67), (.62, .78), (1.06, .79), (1.20, .90), (1.62, .91), (1.72, 1.)], sink=[(0, 0), (1.70, 0), (1.80, .045)], hit=[1.72], hitk=.8,
       fx=[SN, dict(k="grit", t=.52, at=(3.62, .10, .62), n=10, wide=.4, dur=.3), dict(k="grit", t=1.12, at=(3.62, .10, .62), n=12, wide=.4, dur=.3), dict(k="grit", t=1.70, at=(3.62, .10, .60), n=30, wide=.55, dur=.4), PUFF(1.72, (3.65, .0, .30), 1.3, 9)]),
    sh(T["he"], "he", "cliff", travel([(0, (.20, -1.06, -2.08), (-.10, -.40, -.68), 38), (1, (.50, -1.06, -2.08), (.09, -.40, -.68), 38)], "we hang where Gold hangs and swing with him: Blue looks past us", hand=.1),
       dict(B=BLUE()["act"], G=G((0, "g_hope", -.10), (.02, "g_breath", .18, 1.1))), eyes={"B": [(0, b3_FOG)]}, cling={"B": b3_HEHAND + BHANDS[1:], "G": held("R", b3_HESWING)}, z={"G": rootz([(0, WTOP)])}, strands=[(0, 1)], knife=KNIFE, saw=b3_HESAW, mouth={"B": (0, 0), "G": (-.5, .3)}, fingers=FB + FG, crack=1., sink=.045, fstop=8.),
    sh(T["snap"], "snap", "cliff", travel([(0, *OPEN), (round((DROP + .12) / 1.718, 3), (.30, -1.85, 1.14), (.06, -.94, .32), 17.5), (1, (.27, -1.80, 1.22), (.08, -.86, -.02), 17.5)], "still beside Blue and the blade: he stays, Gold drops away from us", hand=.0),
       dict(B=[(0, "b3_past", *BR), (.06, "b3_away", *BR, .42), (.90, "b3_away2", *BR, .60)], G=G((0, "b3_breath", b3_IN), (.02, "b3_try", 0, round(DROPA - .04, 3)), (b3_GO, "b3_fall1", 0, .14), (b3_GO + .14, "b3_fall2", 0, .20), (b3_GO + .34, "b3_fall1", 0, .22))), cling={"B": b3_HAND + [(-1., 9., "L", (.335, .090, .590)), (DROPA + .02, 9., "L", (.350, .150, .640))], "G": held("R", [(0, add(WTOP, (b3_IN, 0, 0))), (round(DROPA - .02, 3), WTOP)], t1=b3_GO)}, z={"G": b3_FALL}, deep=b3_DEEP,
       strands=[(0, 1), (DROP, 0)], knife=KNIFE, saw=b3_SAW, piece=[(0, (1.58, 1, 1))], mouth={"G": [(0, (-.4, .06)), (DROP, (-.4, .06)), (DROP + .10, (-.6, 1.4))], "B": (0, 0)}, fingers=FB[:1] + [F("B", "L", "rope", [(DROP, 1.), (DROP + .15, .5)])] + FG, crack=1., sink=.045, slow=SLOW, hit=[DROP], hitk=.6, fstop=9., fx=[SN, dict(k="grit", t=DROP, at=CUTP, n=12, wide=.07, dur=.08, size=.7)]),
    sh(T["land"], "land", "ledge", hold((.30, -3.65, .50), (-.10, -.40, .74), 38, "the blow and then nothing moves"),
       dict(G=[(0, "b4_touch", *b4_G), (.01, "g_squat", *b4_G, .26), (.27, "b4_low", *b4_G, .13), (.42, "b4_alive", *b4_G, .32)]), cling={"G": [(.29, 9., "L", b4_PALM)]}, eyes={"G": [(0, "camera"), (.50, b4_NEARLAMP)]}, piece=[(0, (1.1, .9, .6)), (.10, (1.1, .7, .5)), (.36, (1., -.1, .24))], hold={"beacon": [(0, LAMPAT), (.03, add(LAMPAT, (0, 0, .035)), .05), (.08, LAMPAT, .08)]}, lit=LIT, lampsnow=1.,
       mouth={"G": [(0, (-.6, 1.2)), (.14, (-.7, .12)), (.34, (-.6, .12)), (.52, (-.4, .55)), (.85, (-.1, .18))]}, fingers=[F("G", "R")], hit=[.03], hitk=1.6,
       fx=[SNSOFT, dict(PUFF(0., (.10, -.14, 0), 1.9, 22), a=.55), dict(PUFF(0., (.74, -.40, 0), 1.3, 14), a=.55, dur=1.1), dict(PUFF(0., (-.34, -.66, 0), .8, 9), a=.34, dur=.8), dict(PUFF(.27, (.62, -1.0, 0), .5, 7), a=.34, dur=.7)]),
    sh(T["up"], "up", "ledge", hold((.42, -1.95, 2.35), (.03, -.62, .74), 35, "his face between the lamp and what comes from above"),
       dict(G=[(0, "b4_alive", *b4_G), (.05, "b4_alarm", *b4_G, .30)]), cling={"G": [(-1., .10, "L", b4_PALM)]}, eyes={"G": [(0, (-.70, -1.60, 1.5)), (.05, (.10, -1.7, 5.))]}, piece=[(0, (1., -.1, .24))], hold=ONFLOOR, lit={"beacon": 1.1}, lampsnow=1.,
       mouth={"G": [(0, (-.1, .18)), (.12, (-.3, .2)), (.32, (-.6, .95))]}, fingers=[F("G", "R")], shake=[.02],
       fx=[SNSOFT, dict(k="grit", t=-.15, at=(.05, -.62, 2.0), n=16, wide=.6, dur=.6, size=.5), dict(PUFF(.14, (.45, -1.0, 0), .7, 7), a=.30, dur=.8)]),
    sh(T["break_"], "break", "cliff", hold((-3.9, -7.4, 4.3), (2.35, .66, 1.35), 34, "the rock goes exactly where the rope hung"),
       dict(B=[(0, "b_rise", -.14, .36, -70), (.03, "b_back", .0, .78, -45, .38)], R=[(0, "r_pull1", *RR), (.03, "r_seat", *RR, .32)], P=[(0, "p_pull1", *PR), (.08, "p_seat", *PR, .36)]), eyes={"B": [(0, (1.8, -.4, 1.6))], "R": [(.12, (2.0, -.4, 1.8))], "P": [(.18, (2.0, -.4, 1.8))]}, rocktime=.18, strands=[(-3., 0)], letgo=.07, crack=1., sink=.045, knife=(.3, .2, -1, 1, 0, 0),
       mouth={"R": (-.6, 1.3), "P": (-.6, .7), "B": (0, 0)}, fingers=[F("B", "R", "knife")], hit=[.04], hitk=1.3, look="galefar",
       fx=[SNFAR, dict(PUFF(0., (2.0, -.6, .1), 3.6, 18), a=.34), dict(k="grit", t=-.2, at=(2.2, -.45, .1), n=40, wide=1.3, dur=.6, size=2.6), dict(k="shards", t=-.04, at=(2.1, -.55, .15), n=16, size=2., v=(-.3, -1.6, 1.8), floor=-8., col="#66738c"), dict(PUFF(.30, (5.0, .45, 0), 1.2, 7), a=.20), dict(PUFF(.36, (6.1, .8, 0), 1.3, 7), a=.20)], fstop=14.),
    sh(T["rock"], "rock", "ledge", hold((-1.9, -7.7, 1.75), (-.22, -.60, 2.22), 38, "the rock comes down exactly over the lamp, where he hung, and he stands beside it"),
       dict(G=[(0, "b5_press", -1.42, -.30, -90), (.10, "b5_brace", -1.42, -.30, -90, .28), (b5_HIT - .10, "b5_duck", -1.42, -.30, -90, .14), (.72, "b5_shake", -1.42, -.30, -90, .26), (1.02, "b5_peek", -1.42, -.30, -90, .26), (1.32, "b5_after", -1.42, -.30, -90, .34)]),
       rocktime=round(T["rock"] - T["break_"], 3), crack=1., piece=[(0, (1.0, -.6, .02)), (.52, (.95, .2, .20)), (.80, (.90, -.4, .02)), (1.10, (.90, .15, .18)), (1.40, (.90, -.2, .05)), (1.70, (.90, .0, .12))], hold=ONFLOOR, lit={"beacon": [(0, 1.), (b5_HIT, 1.), (b5_HIT + .09, .45), (b5_HIT + .30, 1.15), (1.15, 1.)]}, lampsnow=[(0, 1.), (.7, .8)],
       mouth={"G": [(0, (-.6, .7)), (.40, (-.6, 1.3)), (b5_HIT + .02, (-.9, .25)), (1.02, (-.8, .2)), (1.25, (-.5, .7)), (1.6, (-.3, .35))]}, fingers=[F("G", "R")], hit=[b5_HIT], hitk=1.6, fstop=9.,
       fx=[SN, b5_DUST(b5_HIT, (.3, -.6, 3.4), 5., 14, .09), b5_DUST(b5_HIT, (1.3, -.7, 2.6), 5., 14, .09), b5_DUST(b5_HIT + .10, (-.1, -1.3, .1), 4., 12, .10), b5_DUST(b5_HIT + .12, (.8, -1.5, .1), 4.5, 14, .12),
           dict(k="grit", t=b5_HIT, at=(.6, -.3, 3.1), n=44, wide=1.4, dur=.7, size=1.7), dict(k="grit", t=b5_HIT, at=(.5, -.45, 3.2), n=10, wide=1.3, dur=.25, size=2.8), dict(k="grit", t=b5_HIT + .05, at=(-1.25, -.55, 3.4), n=20, wide=.45, dur=.6, size=1.5)]),
    sh(T["heads"], "heads", "ledge", hold((-.60, -6.0, -.35), (-.20, -.35, 3.08), 54, "over his shoulder up to the two who are safe"),
       dict(G=[(0, "b5_up", -1.01, -.44, -12), (.01, "b5_breath", *GOLDL, 85, .72), (.80, "b5_sink", *GOLDL, 25, .34)],
            R=[(0, "b5_rlow", -.56, .48, -90), (.02, "b5_rsee", -.56, .34, -90, .24), (.36, "b5_rwave", -.56, .34, -90, .20), (.60, "b5_rwave2", -.56, .34, -90, .18), (.82, "b5_rwave", -.56, .34, -90, .18), (1.02, "b5_rwave2", -.56, .34, -90, .18)],
            P=[(0, "b5_plow", .46, .54, -90), (.14, "b5_psee", .46, .40, -90, .30), (.68, "b5_pease", .46, .40, -90, .34)]), z={"R": [(0, EDGE_Z)], "P": [(0, EDGE_Z)]}, piece=[(0, (.9, -.5, 0))], hold=ONFLOOR, lit=LIT, lampsnow=.8,
       mouth={"R": [(0, (-.4, .5)), (.35, (.2, 1.2)), (.70, (.5, .7)), (.95, (.4, 1.2))], "P": [(0, (-.5, .3)), (.65, (-.3, .3)), (1.0, (.6, .1))]}, fingers=[F("G", "R")], fx=[SN, b5_DUST(-.5, (.5, -.7, 3.0), 6., 14, .07, 2.2), b5_DUST(-.4, (-.4, -.9, 2.0), 5., 12, .06, 2.0)], fstop=11.),
    sh(T["cut"], "cut", "ledge", push((-.55, -2.05, 1.30), (.14, -.86, 1.42), 42, "nearer to the clean cut, now he understands", by=.10, t=(0., .7)),
       dict(G=[(0, "b5_see", *GOLDL, -102), (.01, "b5_closer", *GOLDL, -125, .30), (.44, "b5_knows", *GOLDL, -125, .16), (.76, "b5_eyes", *GOLDL, -125, .06), (.82, "b5_turn", *GOLDL, -142, .28)]), piece=[(0, (.18, .60, 1.)), (.8, (.18, .60, 1.)), (1.1, (.17, .9, 1.))], hold=ONFLOOR, lit=LIT, lampsnow=.8,
       mouth={"G": [(0, (-.3, .05)), (.42, (-.4, .05)), (.56, (-.9, .55)), (.80, (-.8, .4)), (1.05, (-.4, .2))]}, fingers=[F("G", "R")], wind=(.16, .30), fx=[SNSOFT, dict(k="grit", t=.50, at=(-.04, -.55, 2.35), n=9, wide=.12, dur=.35, size=.8)]),
    sh(T["climb"], "climb", "ledge", hold((-.98, -4.60, 1.15), (-.46, -.35, 1.54), 33, "we wait with Gold while he climbs down without a word"),
       dict(G=[(0, "b6_wait", *GOLDL, 172), (.35, "b6_wait2", *GOLDL, 172, .9), (1.80, "b6_give", *GOLDL, 172, .60)], B=b6_ACT + [(1.76, "b6_turn", -1.13, -.46, 12, .38), (2.14, "b6_bow", -1.13, -.46, 12, .42)]),
       z={"B": b6_ZK}, cling={"B": b6_LH + b6_RH}, eyes={"G": b6_GEYES, "B": [(1.62, (.20, -.80, 1.5)), (2.08, (*LAMP, .3))]}, belt=1, piece=[(0, (.17, 1., 1.))], hold=ONFLOOR, lit=LIT, lampsnow=.8,
       mouth={"B": (0, 0), "G": [(0, (-.3, .35)), (1.4, (-.2, .2)), (1.9, (.1, .15))]}, fingers=[F("G", "R"), F("B", "R", (1, 0, 0), [(0, .85), (1.60, .85), (1.68, 0.)]), F("B", "L", (1, 0, 0), [(0, .85), (1.56, .85), (1.64, 0.)])],
       fx=[SNSOFT, dict(k="puff", t=-.30, at=(-1.15, -.75, 3.45), size=2.6, n=12, dur=1.9), *b6_CRUMBS, PUFF(1.42, (-1.02, -.44, 0), 1.0, 8), PUFF(1.70, (-1.26, -.44, 0), .8, 6)], fstop=8.),
    sh(T["lamp"], "lamp", "ledge", push((-.42, -3.25, .92), (-.42, -.42, .64), 35, "nearer to the only warm thing in the storm", by=.08),
       dict(G=[(0, "b6_sit0", .04, -.50, 188), (.62, "b6_sit1", .04, -.50, 188, .5)], B=[(0, "b6_kneel0", *b6_BK), (.02, "b6_kneel1", *b6_BK, .30), (.38, "b6_take", *b6_BK, .22), (.64, "b6_rise", *b6_BK, .50)]),
       cling={"B": held("L", b6_WIPE[1:], step=.04)}, eyes={"G": [(0, (-.62, -.68, .42)), (.80, (-.62, -.70, .62)), (.95, (-.80, -.75, 1.25))], "B": [(0, (-.50, -.62, .58)), (.78, (.08, -.68, .95))]},
       belt=1, hold={"beacon": [(0, LAMPAT), (.616, ("B", "hangL"), .08)]}, lit=LIT, lampsnow=[(0, .8), (.10, .7), (.32, 0.)], mouth={"B": [(0, (.1, 0)), (.75, (.15, 0)), (1.05, (.45, 0))], "G": [(0, (0, .12)), (.8, (.05, .1)), (1.1, (.35, .15))]},
       fingers=[F("B", "L", "lamp", [(.51, 0.), (.57, 1.)])], fx=[SNSOFT, PUFF(.12, (-.56, -.46, .32), .7, 7), dict(k="grit", t=.08, at=(-.55, -.46, .34), n=12, wide=.08, dur=.26, size=1.2)]),
    sh(T["hook"], "hook", "ledge", hold((-.22, -2.60, 1.16), (-.74, -.52, 1.07), 37, "the empty hook gets its lamp back"),
       dict(B=[(0, "b7_bring", *BHOOK), (.01, "b7_over", *BHOOK, .32), (.34, "b7_on", *BHOOK, .22), (.64, "b7_let", *BHOOK, .40)]), belt=1, hold={"beacon": [(0, ("B", "hangL"))]}, lit={"beacon": .55}, onhook=.573,
       mouth={"B": [(0, (.1, 0)), (.60, (.15, 0)), (.90, (.6, 0))]}, fingers=[F("B", "L", "lamp", [(0, 1.), (.573, 1.), (.66, 0.)])], fx=[SNSOFT]),
    sh(T["hand"], "hand", "ledge", push(add(CLOOP[0], (0, 0, .12)), add(CLOOP[1], (0, 0, .18)), 18, "back to the place of the camera in the first picture", to=CLOOP, hand=.12),
       dict(B=[(0, "b7_off0", *BEND), (.02, "b7_off1", *BEND, .55), (1.25, "b7_off2", *BEND, 1.0)], G=[(0, "b7_sit", *b7_G), (.50, "b7_lift", *b7_G, .45), (.95, "b7_reach", *b7_G, .50), (1.60, "b7_reach2", *b7_G, .65)]), cling={"B": held("L", b7_HB, step=.04), "G": held("R", b7_HG, step=.04)},
       belt=1, hold={"beacon": [(0, ("B", "hangL"))]}, onhook=-5., lit=LIT, mouth={"B": [(0, (.35, 0)), (1.5, (.7, 0))], "G": [(0, (.1, .1)), (1.2, (.6, .2))]}, fingers=[F("B", "L", "hand", [(0, .16), (1.30, .16), (1.50, .85)]), F("G", "R", "hand", [(0, .5), (.8, .2), (1.30, .16), (1.52, .85)])], fx=[SNSOFT], fstop=9.),
]
import stick_body; stick_body.on(globals())
HP = globals().get("HP", {})
_poses_0 = poses
def poses():
    _poses_0()
    motion.relax(POSES_0_); PO.update(POSES_0_)
    motion.BUSY |= set(BUSY_0_)
    motion.FAST |= set(FAST_0_)
_poses_1 = poses
def poses():
    _poses_1()
    motion.relax(POSES_1_); PO.update(POSES_1_)
_poses_2 = poses
def poses():
    _poses_2()
    motion.relax(POSES_2_); PO.update(POSES_2_)
    motion.BUSY |= set(BUSY_2_)
_poses_3 = poses
def poses():
    _poses_3()
    motion.relax(POSES_3_); PO.update(POSES_3_)
_poses_4 = poses
def poses():
    _poses_4()
    motion.relax(POSES_4_); PO.update(POSES_4_)
_poses_5 = poses
def poses():
    _poses_5()
    motion.relax(POSES_5_); PO.update(POSES_5_)
    motion.BUSY |= set(BUSY_5_)
_poses_6 = poses
def poses():
    _poses_6()
    motion.relax(POSES_6_); PO.update(POSES_6_)
