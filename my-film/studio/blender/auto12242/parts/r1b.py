"""Part r1b: the scenes d80fog, d80wind, d80rest. Everything in ../shots.py can be used here as it is. New names begin with r1b_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
SHOTS = [
    sh(AT, "d80fog", "road", track("Y", "the same picture on another morning: only the weather changes", **b3_CAM), Y(*b3_run(1)), look="roadfog", gait=dict(Y="run"), wear=WORN, day=b3_DAY, blur=.4, fx=[dict(k="breath", who="Y", t=-.2, every=.5)]),
    sh(AT, "d80wind", "road", track("Y", "the same picture on another morning: only the weather changes", **b3_CAM), Y(*b3_run(2)), look=b3_DAWN, soft=.3, shine=dict(Y=.05), wind=(-1.6, .2), gait=dict(Y="run"), wear=WORN, day=b3_DAY, blur=.4,
       fx=[dict(k="leaves", n=150, at=(-7.5, -.2, 0), box=(5, 1.5, 3.4))]),
    sh(AT, "d80rest", "road", push((1.1, -4.1, .62), (.02, -1.2, .80), 38, "he also stops: rest belongs to it", by=.06), Y((-1, "b3_ease", -.1, -1.1, 0), (-.06, "b3_deep", -.1, -1.1, 0, .52)), look=b3_DAWN, soft=.3, shine=dict(Y=.05), wear=WORN,
       day=dict(n=80, at=(-.62, .5, 2.45), size=.72, still=1), fx=[dict(k="leaves", n=60, at=(.5, -.7, 0), box=(4, 1.3, 3.2)), dict(k="breath", who="Y", t=.0, size=.5)]),
]
