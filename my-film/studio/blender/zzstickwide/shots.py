"""THE SMALL LIGHT. Proof film of the Stickman style: wide, a story without a word. One picture idea: every hard thing you do makes the light you carry a little brighter, and in the end others can see it.
What happens: in the storm his light almost dies. It is only as strong as what he did for it: got up, studied, trained. Then he falls, loses it, goes back for it. On the mountain other small lights follow his."""
from cinema import hold, push, pull, orbit, track, travel, crane, see
FINISH = "toon"
CAST = dict(Y=dict(trait="You", name="You"), S=dict(trait="Shadow", name="The easy way"), A=dict(trait="Consistency", name="A"), B=dict(trait="Courage", name="B"), C=dict(trait="Motivation", name="C"))
R = ("Y", "hangR"); BX, BY = 2.30, 1.28
L = lambda *k: dict(lantern=list(k))
LENGTH = 38.0
SHOTS = [
    dict(at=0., key="storm", set="mountain", look="storm", without=("evening",), wind=(-1.5, .15), cam=track("Y", "the storm pushes against him and the light is almost out", off=(1.1, -3.7, .25), h=.95, lens=42), gait=dict(Y="trudge"),
         act=dict(Y=[(-.6, "tired", -3.9, .1, 0), (-.6, "tired", -1.7, .1, 0, 4.5)]), hold=dict(lantern=[(0, R)]), lit=L((0, .55), (.7, .20), (1.2, .5), (2.0, .10), (2.6, .28), (3.3, .06)), fx=[dict(k="rain", n=460, slant=-.55), dict(k="leaves", n=26)]),
    dict(at=3.6, key="bed", set="bedroom", look="night", later="the same evening light, weeks before", cam=push((.2, -2.3, 2.15), (1.75, 1.45, .70), 36, "the bed is warm and the light is only a spark", by=.20),
         act=dict(Y=[(0, "sleep", BX, BY, -90), (1.3, "wake", BX, BY, -90)], S=[(0, "lean", -.1, 2.06, -70)]), z=dict(Y=[(0, .625)]), hold=dict(lantern=[(0, (1.45, .75, .30))]), lit=L((0, .10), (1.6, .10), (2.4, .45)), eyes=dict(S=[(0, "Y")])),
    dict(at=7.0, key="desk", set="office", look="late", later="nights later", cam=push((.2, -2.5, 1.7), (-1.0, 1.2, .95), 40, "he stays with it while everything around him is dark", by=.18),
         act=dict(Y=[(0, "write", -1.55, .98, 90)], S=[(0, "yawn", -.02, 2.06, -100), (2.0, "lean", -.02, 2.06, -100)]), hold=dict(lantern=[(0, (-.85, 1.35, 1.06))]), lit=L((0, .5), (3.2, .9))),
    dict(at=10.4, key="gym", set="gym", look="night", later="mornings later", cam=hold((1.45, -2.1, .30), (.30, .3, .42), 34, "low beside him and still: only he moves"),
         act=dict(Y=[(0, "pushup", 0, .3, 0)]), hold=dict(lantern=[(0, (1.25, .1, .30))]), lit=L((0, .9), (3.4, 1.35)), fx=[dict(k="sweat", who="Y", t=.4, dur=2.8), dict(k="motes", n=50)]),
    dict(at=14.0, key="run", set="street", look="rain", later="evenings later", cam=track("Y", "now the light runs in front of him", off=(.9, -4.0, -.30), h=1.0, lens=38), gait=dict(Y="run"),
         act=dict(Y=[(-.5, "run", -5.4, -.5, 0), (-.5, "run", 6.3, -.5, 0, 3.8)]), hold=dict(lantern=[(0, R)]), lit=L((0, 1.4), (3.2, 1.6)), fx=[dict(k="rain", n=200)]),
    dict(at=17.2, key="fall", set="mountain", look="storm", without=("evening",), wind=(-1.5, .15), later="back in the storm", cam=travel([(0, (-.2, -4.4, 1.2), (-.9, 0, .95), 38), (.32, (.3, -4.0, 1.0), (.0, 0, .55), 38), (1, (1.0, -3.3, .75), (.75, 0, .35), 38)], "he falls, and we stay with the light that rolls away"), gait=dict(Y="run"),
         act=dict(Y=[(-.5, "run", -4.5, .1, 0), (-.5, "run", -.55, .1, 0, 1.5), (1.02, "trip", -.45, .1, 0), (1.75, "stir@.85", -.45, .1, 0)]), hold=dict(lantern=[(0, R), (1.32, (1.38, -.62, .30, 0), .62, .55, 1.)]), lit=L((0, .6), (1.3, .6), (1.95, .40), (3.2, .10)), hit=[1.60], hitk=.8,
         fx=[dict(k="rain", n=420, slant=-.45), dict(k="dust", t=1.58, at=(.2, .1, 0), n=6), dict(k="sparks", t=1.94, at=(1.38, -.62, .45), n=16, col="#ffb050")]),
    dict(at=20.8, key="dark", set="mountain", look="storm", without=("evening",), wind=(-1.5, .15), cam=push((.75, -3.0, .95), (.98, -.1, .60), 40, "nearly dark: only his hand and the spark count now", by=.16),
         act=dict(Y=[(-.4, "crawl", .02, .13, 0), (-.4, "crawl", .62, -.1, 0, 3.1)]), hold=dict(lantern=[(0, (1.38, -.62, .30, 0))]), lit=L((0, .10), (2.2, .08), (2.9, .6), (3.4, .9)), fx=[dict(k="rain", n=420, slant=-.45)], cling=dict(Y=[(2.3, 9, "R", (1.30, -.52, .62))])),
    dict(at=24.4, key="climb", set="mountain", look="night", later="the storm is over", cam=track("Y", "he goes on, and the light is bigger than before", off=(1.5, -4.2, .35), h=1.0, lens=36), gait=dict(Y="walk"),
         act=dict(Y=[(-.5, "stand", 4.35, .1, 0), (-.5, "stand", 11.0, .1, 0, 5.1)]), hold=dict(lantern=[(0, R)]), lit=L((0, 1.2), (4.4, 2.2)), fx=[dict(k="embers", n=30)]),
    dict(at=28.8, key="top", set="mountain", look="night", later="a few steps later", eyes=dict(Y=[(3.4, "B")]), cam=travel([(0, (11.7, -2.2, 3.15), (12.4, 0, 4.12), 30), (.24, (12.0, -2.4, 3.35), (12.3, 0, 4.20), 32), (1, (12.0, -7.4, 4.5), (9.75, .3, 3.55), 36)], "he lifts it, and only from far away we see who followed"),
         act=dict(Y=[(0, "stand", 12.4, .1, 20), (.9, "liftlamp", 12.4, .1, -95)], A=[(-.6, "stand", 5.3, .1, 0), (-.6, "stand", 10.2, .1, 0, 10.)], B=[(-.6, "stand", 3.1, .2, 0), (-.6, "stand", 8.4, .2, 0, 10.)], C=[(-.6, "tired", 1.5, .1, 0), (-.6, "tired", 6.4, .1, 0, 10.)]), gait=dict(A="walk", B="walk", C="trudge"),
         hold=dict(lantern=[(0, R)], lantern2=[(0, ("A", "hangR"))], lantern3=[(0, ("B", "hangR"))], lantern4=[(0, ("C", "hangL"))]), lit=dict(lantern=[(0, 2.2), (1.7, 4.2), (6., 7.)], lantern2=[(0, .9)], lantern3=[(0, .7)], lantern4=[(0, .45)]), fx=[dict(k="embers", n=40), dict(k="halo", at=("Y", "R"), t=1.3, dur=2.5, r=.75, a=.6)]),
]
HUD = []
