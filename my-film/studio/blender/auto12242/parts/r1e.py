"""Part r1e: the scenes puddle, side, orbit, shoulder. Everything in ../shots.py can be used here as it is. New names begin with r1e_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# One unbroken run: every scene starts where the scene before left him. V = metres a second of the sprint, slow motion costs way.
r1e_V = 1.242 / (B / 2)
r1e_G = -9.0 + r1e_V * 2 * B                                 # where the scene ground leaves him (its first landing is at -9.0)
r1e_SL = [(.08, .52, .22)]                                   # slow motion of puddle, the scene is one beat long
r1e_P = round(r1e_G + .05 * r1e_V, 3)                        # puddle: the foot lands at second .05
r1e_S = round(r1e_G + (.08 + (B - .08) * .22) * r1e_V, 3)    # side
r1e_O = round(r1e_S + r1e_V * B, 3)                          # orbit
r1e_H = round(r1e_O + 1.242 * 6, 3)                          # shoulder: orbit has six steps, its slow motion eats exactly one beat
r1e_PY = -1.42                                               # puddle: a little nearer to the water at (-4.0, -1.9)
def r1e_run(T, X, y=-1.2): return [(k[0], "b7_fly", *k[2:]) for k in run(T, X, y=y)]
SHOTS = [
    sh(AT, "puddle", "road", push((r1e_P + .75, r1e_PY - 1.55, .24), (r1e_P + .05, r1e_PY - .02, .30), 34, "the picture of Day 20 again, with another man in the shoes", by=.08), Y(*r1e_run(.05, r1e_P, r1e_PY)), **b7_HOT, slow=r1e_SL, hit=[.05], hitk=.6, blur=.4,
       fx=[rain(n=160, slow=r1e_SL), b7_wet(.04, r1e_P + .07, .66, y=r1e_PY - .05, n=0, dur=2.6, lean=(.2, -.35), crown="#7d5522"), b7_wet(.05, r1e_P + .07, .52, y=r1e_PY - .05, n=60, dur=1.2, lean=(.1, -.15), col="#ffbe48", crown="#3a2c1c"), b7_wet(.19, r1e_P + .11, .58, y=r1e_PY - .02, n=70, dur=1.2, seed=5, lean=(-.1, .05), col="#ffcc66", crown="#3a2c1c"), dict(k="ring", t=.05, at=(r1e_P + .05, r1e_PY - .05, 0), size=.9, flat=1, dur=.7, col="#ffce62")]),
    sh(AT, "side", "road", track("Y", "close enough to feel how easily he flies", off=(.10, -3.25, -.42), h=1.06, lens=45, lead=.15, lag=.06), Y(*r1e_run(0., r1e_S)), **b7_HOT, blur=.5,
       fx=[rain(n=180), dict(k="trail", who="Y", t=0), b7_wet(0, r1e_S), b7_wet(B / 2, r1e_S + 1.242, seed=3)]),
    sh(AT, "orbit", "road", orbit("Y", "we go around him because nothing can stop him now", 70, -58, r=2.75, h=1.05, z=(-.60, -.10), lens=25, ease=(.25, .3)), Y(*r1e_run(0., r1e_O)), **b7_HOT, slow=b7_SLOW, hit=[b7_HIT], hitk=.6, blur=.4,
       fx=[rain(n=200, slow=b7_SLOW), rain(n=620, at=(r1e_O + 5.5, -1.2, 0), box=(7., 1.25, 3.4), seed=8, slow=b7_SLOW), dict(k="trail", who="Y", t=0), *[b7_wet(t, r1e_O + 1.242 * i, .85 if i == 4 else .55, seed=i) for i, t in enumerate(b7_LAND)], dict(k="ring", t=b7_HIT, at=(r1e_O + 1.242 * 4, -1.2, 0), size=1.1, flat=1, dur=.5, col="#ffce62")]),
    sh(AT, "shoulder", "road", dict(move="dollyzoom", why="over his shoulder the old enemy appears and grows: the hill", fn=b7_over, hand=.3), Y(*r1e_run(0., r1e_H)), **b7_HOT, blur=.3, look=("night", "hilldark", 0., 4.0),   # starts in the light of the run before it; the sky clears toward the night of the hill, so the hill stands out
       fx=[rain(n=170), dict(k="trail", who="Y", t=0, a=.3), *[b7_wet(B / 2 * i, r1e_H + 1.242 * i, .5, seed=i) for i in range(8)]]),
]
