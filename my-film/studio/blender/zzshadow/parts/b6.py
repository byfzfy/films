"""Part b6: the scenes drop1, start, drop, ground. Everything in ../shots.py can be used here as it is. New names begin with b6_ . See studio/tools/parts.py."""
import motion
from storykit import P, PO, sym
from cinema import *
# the film adds .04 to the hips of every standing pose of a part, so they are written .04 lower here
b6_TALL = dict(hip=(0, 0, .885), lean=-.05, curl=-.5, brow=-.10, hands=two((.02, .23, .81), (.05, -.23, .81)), feet=A.APART)
b6_FEET = dict(feet=two((-.50, .11, .02), (.22, -.10, 0)), toe=(.85, 0))
POSES = dict(
    b6_stand=P_(**b6_TALL, yaw=-.42, nod=.02),
    b6_press=P_(**{**b6_TALL, "lean": .02, "toe": (.42, 0)}, yaw=-.44, nod=.04),
    b6_low=P_(hip=(-.15, 0, .48), lean=1.15, curl=.3, yaw=-.72, nod=-.72, tilt=.5, brow=-.12, hands=two((.40, .19, .072), (-.30, -.26, .64)), **b6_FEET),
    b6_coil=P_(hip=(-.11, 0, .495), lean=1.22, curl=.1, yaw=-.74, nod=-.82, tilt=.52, brow=-.16, hands=two((.40, .19, .072), (-.27, -.26, .86)), **b6_FEET))
b6_SLOW = slowinto(AT["start"], bestdrop(), before=.6, k=.35)
b6_V = 1.242 / (B / 2)                                              # metres in a second of the sprint
b6_HOT = {**GO, "shine": dict(Y=1.5)}
def b6_blast(c, t):
    """the blow throws the camera back, then it swings round to his front, so that the shadow stays behind him in the picture"""
    e, g = 1 - math.exp(-t * 7.5), ss((t - .15) / 1.2); x = .05 + b6_V * t
    off = Vector((1.15, -1.45, .22)).lerp(Vector((2.75, -1.75, .42)), e).lerp(Vector((2.85, -.95, .62)), g); at = Vector((.02, 0, .66)).lerp(Vector((-.15, 0, .98)), e)
    return Vector((x, -1.2, 0)) + off, Vector((x, -1.2, 0)) + at, mix(22, 26, e), .07 * math.exp(-t * 5)
SHOTS = [
    sh(AT, "drop1", "road", push((.22, -2.22, .17), (-.76, -1.24, .21), 52, "everything becomes as small and quiet as one drop", by=.08), Y((-2, "b6_stand", -.85, -1.2, 0), (.62, "b6_press", -.85, -1.2, 0, .3)),
       wear=WORN, eyelight=LIT, shine=dict(Y=.6), focus=[(0, (-.40, -1.62, .1)), (.55, (-.40, -1.62, .1)), (.90, (-.70, -1.24, .1))], fstop=3.2, fx=[dict(k="bead", at=(-.40, -1.62, 0), size=.46, high=.58, land=round(B, 3), fall=.5), rain(n=90, slow=[(0, 9, .25)])]),
    sh(AT, "start", "road", push((2.5, -2.9, .72), (-.80, -1.15, .92), 40, "eye to eye with somebody who has decided", to=((1.44, -2.36, .48), (-.62, -1.15, .64), 38)), wind=(-1.3, 0), act=dict(Y=[(-1.5, "b6_press", -.85, -1.2, 0), (-.04, "b6_low", -.85, -1.2, 0, .42), (.38, "b6_coil", -.85, -1.2, 0, .24)], S=[(-1, "scared", -2.35, -.92, 0), (.22, "scared", -2.60, -.86, 0, .32)]),
       wear=WORN, eyelight=LIT, shine=dict(Y=[(0, .6), (1, 1.5)]), smile=dict(S=0.), slow=b6_SLOW, focus="Y", fx=[rain(n=200, slow=b6_SLOW), dict(k="motes", n=40)]),
    sh(AT, "drop", "road", dict(move="travel", why="the blow throws the camera back and he comes after it", fn=b6_blast, hand=.3), dict(Y=run(.0, .05), S=[(-1, "scared", -2.60, -.86, 0), (.05, "recoil", -2.90, -.86, 0, .2), (.9, "slump", -2.90, -.86, 0, .5)]), smile=dict(S=0.), **b6_HOT, hit=[0.0], hitk=1.5, blur=.7,
       fx=[dict(k="splash", t=-.03, at=(.1, -1.2, 0), size=1.9, n=70, dur=.95, col="#ffd98a", crown="#ffb63a"), dict(k="splash", t=0, at=(.1, -1.2, 0), size=1.2, n=50, dur=.8, seed=5), dict(k="wave", t=-.02, at=(.1, -1.2, 0), size=2.6, dur=.9), dict(k="wave", t=.12, at=(.1, -1.2, 0), size=1.7, dur=.8), dict(k="lift", t=.05, at=(.1, -1.2, 0), size=1.8, n=90), dict(k="sparks", t=0, at=(.1, -1.2, .05), n=60, size=1.9, col="#ffc23a"),
           rain(), dict(k="trail", who="Y", t=.1), *[dict(k="splash", t=round(B / 2 * i, 3), at=(.05 + 1.242 * i, -1.2, 0), size=.6, seed=i, col="#ffe6b0", crown="#ffcf80") for i in range(1, 8)]]),
    sh(AT, "ground", "road", track("Y", "down at the road every step is an earthquake", off=(1.55, -1.40, -.82), h=.98, lens=22, lag=.08), Y(*run(0., -9.0)), **b6_HOT, blur=.6, hit=[0., round(B, 3)], hitk=.45,
       fx=[rain(), dict(k="trail", who="Y", t=0), *[dict(k="splash", t=round(B / 2 * i, 3), at=(-9.0 + 1.242 * i, -1.2, 0), size=.8, dur=.5, n=90, seed=i, lean=(.30, -.35), col="#ffe6b0", crown="#a8743a") for i in range(4)], *[dict(k="ring", t=round(B / 2 * i, 3), at=(-9.0 + 1.242 * i, -1.2, 0), size=.8, flat=1, dur=.4, col="#ffce62") for i in range(4)]]),
]
