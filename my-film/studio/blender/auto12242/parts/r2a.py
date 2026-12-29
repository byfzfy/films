"""Part r2a: the scenes ridge. Everything in ../shots.py can be used here as it is. New names begin with r2a_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
r2a_X, r2a_Y = 19.05, .10      # where he lands on the big beat: he comes in exactly where day1 left him
SHOTS = [
    sh(AT, "ridge", "hill", orbit("Y", "we go round him until the light on the summit stands before him", 62, -1, r=2.2, h=1.35, z=(-.22, -.80), lens=22, t=(0., .72)), Y(*b8_run(b8_HIT, r2a_X, y=r2a_Y, nm="b8_proud")), **{**b8_SUN, "soft": .12, "shine": dict(Y=[(0, .05), (b8_HIT, .08), (b8_HIT + .2, .3)])}, look=("hilldark", "hillgold", -50, 30), hit=[b8_HIT], hitk=.7, blur=.3,
       fx=[dict(k="trail", who="Y", t=0), dict(k="wave", t=b8_HIT, at=up(r2a_X, r2a_Y), size=.72, dur=.6, slope=HILLSLOPE), dict(k="sparks", t=b8_HIT, at=up(r2a_X, r2a_Y, .05), n=34, size=1.3), dict(k="motes", n=60)]),
]
