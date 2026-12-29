"""Part b3: the scenes d80rain, d80fog, d80wind, d80rest, d100. Everything in ../shots.py can be used here as it is. New names begin with b3_ . See studio/tools/parts.py."""
import motion
from storykit import P, PO, sym
from cinema import *
b3_LEG = dict(feet=[(.46, .10, 0), (-.16, -.11, 0)], toe=(-.35, 0))          # left heel in front, toes up: the silver tape shows
POSES = dict(
    b3_ease=P_(hip=(-.13, 0, .80), lean=.58, curl=.5, nod=.02, hands=sym(.36, .10, .52), **b3_LEG),
    b3_deep=P_(hip=(-.25, 0, .66), lean=1.02, curl=.6, nod=.02, hands=sym(.53, .08, .20), **b3_LEG),
    b3_there=P_(hip=(-.02, 0, .885), lean=.17, curl=.9, nod=.24, hands=two((.12, .20, .78), (.10, -.20, .78)), feet=A.APART),     # he has arrived and lets go
    b3_full=P_(lean=-.10, curl=-.75, nod=-.24, hands=sym(.0, .29, .84), feet=A.APART))                                             # one deep breath of the sun
b3_V, b3_L = 4.1, 4.1 * .335                                                 # speed and length of a step: three steps are two beats
b3_CAM = {**CAM80, "off": (1.45, -3.65, -.10), "lag": .04}
b3_DAY = {**DAY80, "at": (-.30, 1.6, 2.70), "size": .80}
b3_DAWN = ("roadwind", "roadrain", -12., 28.)                                # dawn with a third of the night still in it: he stays golden, not salmon
def b3_run(n):
    """morning n: the same spot of the street, but the legs go on where the scene before stopped. One run, three mornings"""
    return [(round(k[0] - n * B, 4), k[1], k[2] - n * B * b3_V, *k[3:]) for k in run(0., -9.5, gait="run", v=b3_V)]
SHOTS = [
    sh(AT, "d80rain", "road", track("Y", "the same picture on another morning: only the weather changes", **b3_CAM), Y(*b3_run(0)), look="roadrain", gait=dict(Y="run"), wear=WORN, day=b3_DAY,
       fx=[rain(n=230), dict(k="splash", t=.335, at=(-9.5 + b3_L, -1.2, 0), size=.70, n=40, crown="#4a5f98", col="#cfdcf6")]),
    sh(AT, "d80fog", "road", track("Y", "the same picture on another morning: only the weather changes", **b3_CAM), Y(*b3_run(1)), look="roadfog", gait=dict(Y="run"), wear=WORN, day=b3_DAY, fx=[dict(k="breath", who="Y", t=-.2, every=.5)]),
    sh(AT, "d80wind", "road", track("Y", "the same picture on another morning: only the weather changes", **b3_CAM), Y(*b3_run(2)), look=b3_DAWN, soft=.3, shine=dict(Y=.05), wind=(-1.6, .2), gait=dict(Y="run"), wear=WORN, day=b3_DAY,
       fx=[dict(k="leaves", n=150, at=(-7.5, -.2, 0), box=(5, 1.5, 3.4))]),
    sh(AT, "d80rest", "road", push((1.1, -4.1, .62), (.02, -1.2, .80), 38, "he also stops: rest belongs to it", by=.06), Y((-1, "b3_ease", -.1, -1.1, 0), (-.06, "b3_deep", -.1, -1.1, 0, .52)), look=b3_DAWN, soft=.3, shine=dict(Y=.05), wear=WORN,
       day=dict(n=80, at=(-.62, .5, 2.45), size=.72, still=1), fx=[dict(k="leaves", n=60, at=(.5, -.7, 0), box=(4, 1.3, 3.2)), dict(k="breath", who="Y", t=.0)]),
    sh(AT, "d100", "summit", crane((.60, -6.2, .75), (0, -.4, 1.45), ((-.55, -4.0, 1.95), (.30, 1.0, 1.75)), 28, "we come over the edge with him, and the whole city opens"), Y((-.5, "stand", 0, -3.0, 90), (-.45, "stand", 0, 0, 90, 1.5), (1.10, "b3_there", 0, 0, 90, .32), (1.48, "b3_full", 0, 0, 90, .75)),
       look=("hilldark", "sunrise", -1.2, 1.5), gait=dict(Y="run"), wear=WORN, shine=dict(Y=[(0, .1), (1.0, .3), (2.0, .9)]), day=dict(n=[(0, 99), (round(2 * B, 3), 100)], at=(-.10, 3.2, 4.05), size=1.35), fx=[dict(k="breath", who="Y", t=1.15, every=.9), dict(k="motes", n=60)]),
]
