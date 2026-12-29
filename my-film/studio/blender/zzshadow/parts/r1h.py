"""Part r1h: the scenes ridge, land. Everything in ../shots.py can be used here as it is. New names begin with r1h_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
SHOTS = [
    sh(AT, "ridge", "hill", orbit("Y", "we go round him until the light on the summit stands before him", 62, -1, r=2.2, h=1.35, z=(-.22, -.80), lens=22, t=(0., .72)), Y(*b8_run(b8_HIT, 20.0, y=0, nm="b8_proud")), **{**b8_SUN, "soft": .12, "shine": dict(Y=[(0, .05), (b8_HIT, .08), (b8_HIT + .2, .3)])}, look=("hilldark", "hillgold", -50, 30), hit=[b8_HIT], hitk=.7, blur=.3,
       fx=[dict(k="trail", who="Y", t=0), dict(k="wave", t=b8_HIT, at=up(20.0, 0), size=.72, dur=.6, slope=HILLSLOPE), dict(k="sparks", t=b8_HIT, at=up(20.0, 0, .05), n=34, size=1.3), dict(k="motes", n=60)]),
    sh(AT, "land", "hill", push(up(27.0, -.75, .26), up(25.6, 0, .60), 24, "the last step comes at us and breaks into the first picture", by=.08), Y(*b8_run(round(B - .26 * .55, 3), 25.6, y=0, nm="b8_drive")), **{**b8_SUN, "soft": .10, "shine": dict(Y=.04)}, look=("hilldark", "hillgold", -65, 35), slow=[(round(B - .26, 3), round(B, 3), .45), (round(B, 3), 1.1, .15)], hit=[round(B, 3)], hitk=1.3, blur=.5,
       fx=[dict(k="goldfly", t=round(B, 3), at=up(25.7, 0, .12), dur=.56, n=170, size=.62), dict(k="goldfly", t=round(B + .12, 3), at=up(25.7, 0, .15), dur=.50, n=120, size=.60, seed=5), dict(k="wave", t=round(B, 3), at=up(25.6, 0), size=1.2, dur=.6, slope=HILLSLOPE), dict(k="sparks", t=round(B, 3), at=up(25.6, 0, .05), n=40, size=1.3)]),
]
