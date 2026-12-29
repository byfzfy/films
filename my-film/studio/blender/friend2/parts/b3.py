"""Part b3: the scenes crack, he, snap. Everything in ../shots.py can be used here as it is. New names begin with b3_ . See studio/tools/parts.py."""
import motion
from storykit import P, PO, sym
from cinema import *

# ------------------------------------------------------------------ the knife hand goes with the blade
def b3_slowed(t, S):
    """second of the picture -> second of act / cling, for a scene with slow motion S"""
    return t - sum(max(0., min(t - a, b - a)) * (1 - k) for a, b, k in S)
def b3_dense(K, step=.05):
    """the same soft way as keys, with a value every few hundredths of a second"""
    a, b = K[0][0], K[-1][0]; n = max(1, math.ceil((b - a) / step)); return [(round(a + (b - a) * i / n, 3), round(at_(K, a + (b - a) * i / n), 4)) for i in range(n + 1)]
def b3_stroke(K, S=()):
    """saw= and the cling of Blue's right hand out of one list, so handle and hand stay together"""
    D = b3_dense(K); return D, held("R", [(round(b3_slowed(t, S), 3), (round(-.085 - v, 4), -.215, .155)) for t, v in D], step=.05)

# ------------------------------------------------------------------ crack
b3_LOOK = (0., -.42, -1.2)          # Gold, under the edge: the only thing the two look at
# ------------------------------------------------------------------ he
b3_FOG = (-1.7, -6., -1.6)          # where Blue looks: past us, down into the fog
b3_HESAW, b3_HEHAND = b3_stroke([(0, .19), (.573, .13), (1.146, .18)])
b3_HESWING = [(0, add(WTOP, (.07, 0, 0))), (1.1, add(WTOP, (-.07, 0, 0)))]
# ------------------------------------------------------------------ snap
b3_IN = .24                         # Gold swings in from the right by this much
b3_HANG = .07                       # the rope is gone, he has not understood it yet
b3_SAW, b3_HAND = b3_stroke([(0, .16), (DROP - .55, .16), (DROP - .10, .205), (DROP + .04, .10)], SLOW)
b3_GO = round(DROPA + b3_HANG, 3)
# the part program lifts the hips of own poses by .04: they are written .04 lower here
b3_free = A.FREE.update({"b3_breath", "b3_try"})        # carried by the hand
b3_air = A.AIRY.update({"b3_fall1", "b3_fall2"})
POSES = dict(
    b3_breath=hangpose((.04, .40, .98), (.08, .10, .10), (-.10, -.10, .05), hip=(-.02, -.02, .885), nod=-.55, side=.06, brow=1.0, wide=1.35),
    b3_try=hangpose((-.04, .56, 1.60), (.20, .10, .26), (.02, -.10, .14), hip=(-.02, -.02, .885), nod=-.62, brow=1.15, wide=1.45),
    b3_fall1=P(hip=(0, 0, .88), lean=-.10, hands=two((-.02, .40, 1.92), (.03, -.34, 1.95)), feet=two((.34, .14, .36), (.00, -.16, .12)), nod=-.50, toe=(.3, .5), **FEAR),
    b3_fall2=P(hip=(0, 0, .88), lean=-.06, hands=two((.04, .46, 1.86), (-.02, -.40, 1.90)), feet=two((.06, .14, .14), (.32, -.16, .34)), nod=-.46, toe=(.5, .3), **FEAR))
BUSY = {"b3_breath", "b3_try", "b3_fall1", "b3_fall2"}
FAST = {"b3_fall1", "b3_fall2"}

SHOTS = [
    # Red's jerk lands on the 1st and 3rd beat, Purple's long pull on the 2nd: every pull drives the crack on. The camera is still when the rock sinks
    sh(T["crack"], "crack", "cliff", push((8.9, -1.45, 1.95), (4.75, .80, 1.10), 36, "past the two who only look at Gold, to what they do not see", to=((5.15, -1.05, .98), (3.12, .42, .78), 36), t=(.10, .74), hand=.12),
       dict(R=[(0, "r_pulling@1+.873", *RR)], P=[(0, "p_pulling@1+.25", *PR)]), eyes={"R": [(0, b3_LOOK)], "P": [(0, b3_LOOK)]}, strands=[(0, 1)], gz=-1.47, mouth={"R": [(0, (-.5, .5)), (.35, (-.5, .6)), (.55, (-.5, 1.3)), (1.1, (-.5, .7))], "P": (-.6, .15)}, fingers=FRP,
       crack=[(0, .66), (.48, .67), (.62, .78), (1.06, .79), (1.20, .90), (1.62, .91), (1.72, 1.)], sink=[(0, 0), (1.70, 0), (1.80, .045)], hit=[1.72], hitk=.8,
       fx=[SN, dict(k="grit", t=.52, at=(3.62, .10, .62), n=10, wide=.4, dur=.3), dict(k="grit", t=1.12, at=(3.62, .10, .62), n=12, wide=.4, dur=.3), dict(k="grit", t=1.70, at=(3.62, .10, .60), n=30, wide=.55, dur=.4), PUFF(1.72, (3.65, .0, .30), 1.3, 9)]),
    # from under Gold's fist straight up the rope. One quiet stroke of the blade, his eyes stay in the fog
    sh(T["he"], "he", "cliff", travel([(0, (.40, -1.06, -2.08), (.03, -.40, -.68), 38), (1, (.22, -1.06, -2.08), (-.08, -.40, -.68), 38)], "we hang where Gold hangs and swing with him: Blue looks past us", hand=.1),
       dict(B=BLUE()["act"], G=G((0, "g_hope", .07), (.02, "g_breath", -.07, 1.1))), eyes={"B": [(0, b3_FOG)]}, cling={"B": b3_HEHAND + BHANDS[1:], "G": held("R", b3_HESWING)}, z={"G": rootz([(0, WTOP)])}, strands=[(0, 1)], knife=KNIFE, saw=b3_HESAW, mouth={"B": (0, 0), "G": (-.5, .3)}, fingers=FB + FG, crack=1., sink=.045, fstop=8.),
    # the first picture again. Breath held, the free hand creeps up to the rope and comes too late: the strand bursts on the drop, one moment of nothing, then he falls
    sh(T["snap"], "snap", "cliff", travel([(0, *OPEN), (round(DROP / 1.718, 3), (.30, -1.85, 1.14), (.06, -.94, .32), 17.5), (1, (.22, -1.85, -.05), (.12, -.66, -2.45), 21)], "still while he holds his breath, then after him into the fog", hand=.0),
       dict(B=BLUE()["act"], G=G((0, "b3_breath", b3_IN), (.02, "b3_try", 0, round(DROPA - .04, 3)), (b3_GO, "b3_fall1", 0, .20), (b3_GO + .20, "b3_fall2", 0, .22), (b3_GO + .42, "b3_fall1", 0, .22))), cling={"B": b3_HAND + [(-1., 9., "L", (.335, .090, .590)), (DROPA + .02, 9., "L", (.350, .150, .640))], "G": held("R", [(0, add(WTOP, (b3_IN, 0, 0))), (round(DROPA - .02, 3), WTOP)], t1=b3_GO)}, z={"G": [(0, round(WTOP[2] - 1.98, 4))]}, fall={"G": [(b3_GO, -5.4)]},
       strands=[(0, 1), (DROP, 0)], knife=KNIFE, saw=b3_SAW, piece=[(0, (1.45, 1, 1))], mouth={"G": [(0, (-.4, .06)), (DROP, (-.4, .06)), (DROP + .10, (-.6, 1.4))], "B": (0, 0)}, fingers=FB[:1] + [F("B", "L", "rope", [(DROP, 1.), (DROP + .15, .5)])] + FG, crack=1., sink=.045, slow=SLOW, hit=[DROP], hitk=.6, fstop=9., fx=[SN, dict(k="grit", t=DROP, at=CUTP, n=12, wide=.07, dur=.08, size=.7)]),
]
