"""Part b29: the scenes ear, pocket, porch, drop. Everything in ../shots.py can be used here as it is. New names begin with b29_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b29_STEP = (-3.50, 2.80, -90)               # on the step of the house door with the small red roof (door x -3.5, step .14 high, front edge of the roof y 2.42, z 2.50)
b29_DROP = (-3.42, 2.40, .13)               # where the one drop hits the pavement
def b29_z(t): return b29_DROP[2] + .03 + 2.32 * (1 - min(1., max(0., (t + .05) / 2.58)) ** 1.7)      # height of that drop, the same curve as fx k="bead" with land 2.53 and fall 2.58
def b29_with(c, t):
    """the camera sinks together with the drop: past his face, past his hands, down to the shoes"""
    z = b29_z(t); e = min(1., max(0., t / 2.4)); e = e * e * (3 - 2 * e); return Vector((-3.72 + .10 * e, 1.42 + .06 * e, .20 + (z - .20) * .93)), Vector((-3.46, 2.40, z - .10 * (1 - e) - .02 * e)), 34., 0.
def b29_drip(x, *T): return [dict(k="bead", at=(x, 2.40, .13), size=.42, high=2.35, land=t, fall=.75) for t in T]
POSES = dict(
    # the knot: he gathers strength over the shoe, pulls, and sits up
    b29_dip=Q("sit", hip=(0, 0, .605), lean=.93, curl=.9, nod=.16, yaw=.25, hands=two((.53, .155, .29), (.53, .045, .29))),
    b29_look=Q("sit", hip=(0, 0, .605), lean=.50, curl=.0, nod=-.26, yaw=.10, brow=-.25, hands=two((.50, .20, .56), (.50, -.12, .56))),
    b29_bend=P_(hip=(-.16, 0, .72), lean=.74, curl=.6, nod=-.05, hands=two((.10, .24, .66), (.14, -.24, .64)), feet=A.APART),
    b29_ear=P_(hip=(-.12, 0, .69), lean=.90, curl=.6, nod=-.10, tilt=.16, hands=two((.16, .26, .60), (.20, -.26, .58)), feet=A.APART),
    b29_jolt=P_(hip=(-.14, 0, .72), lean=.18, curl=.9, nod=.10, brow=1.2, wide=1.3, hands=two((.26, .20, 1.00), (.24, -.20, .98)), feet=A.APART),
    b29_back=P_(hip=(-.08, 0, .77), lean=.12, curl=1.0, nod=.14, brow=1.2, hands=two((.22, .10, .98), (.20, -.10, .94)), feet=A.APART),
    # at the house door: phone away, hand on the knob, push
    b29_phone=P_(hip=(0, 0, .885), lean=.02, curl=.1, nod=.0, hands=two((.30, .10, 1.13), (.04, -.21, .80)), feet=A.APART),
    b29_tuck=P_(hip=(-.01, .01, .885), lean=.05, curl=.3, nod=.02, hands=two((.155, .055, .985), (.06, -.21, .82)), feet=A.APART),
    b29_knob=P_(hip=(.02, 0, .875), lean=.08, curl=.1, nod=-.02, hands=two((.06, .20, .80), (.50, -.36, 1.04)), feet=A.STEP),
    b29_push=P_(hip=(.08, 0, .85), lean=.20, curl=.1, nod=-.10, hands=two((-.04, .22, .84), (.64, -.28, 1.08)), feet=A.STEP),
    b29_open=P_(hip=(.04, 0, .895), lean=-.02, curl=-.4, nod=-.10, brow=-.1, hands=two((.02, .22, .80), (.30, -.27, .92)), feet=A.STEP),
    # one breath
    b29_wait=P_(hip=(0, 0, .90), lean=.02, curl=.35, nod=.12, brow=.2, hands=sym(.05, .21, .81), feet=A.APART),
    b29_in=P_(hip=(-.01, 0, .945), lean=-.10, curl=-.8, nod=-.14, brow=.1, wide=.12, hands=sym(.0, .29, .89), feet=A.APART),
    b29_out=P_(hip=(0, 0, .875), lean=.05, curl=.55, nod=.08, brow=-.05, wide=.5, hands=sym(.07, .20, .75), feet=A.APART),
    b29_calm=P_(hip=(0, 0, .885), lean=.0, curl=.15, nod=-.08, brow=-.25, wide=1., hands=sym(.05, .20, .77), feet=A.APART),
    b29_ready=P_(hip=(.05, 0, .80), lean=.22, curl=.3, nod=-.10, brow=-.4, hands=two((.24, .19, 1.02), (-.12, -.22, .92)), feet=two((.10, .10, 0), (-.16, -.10, .03)), toe=(0, .55)))
SHOTS = [
    sh(word("s49", None, -.2), "ear", "room", push((.10, -1.35, .92), (1.42, .60, .88), 38, "its last sentence is answered by a knot", to=((-.10, -1.72, 1.02), (1.50, .50, 1.00), 36), t=(.42, .85)),
       dict(Y=[(-1, "b28_loop2", *BESIDE), (.95, "b29_dip", *BESIDE, .30), (1.38, "b5_pull", *BESIDE, .20), (2.00, "b29_look", *BESIDE, .55)],
            S=[(-1, "b29_bend", 1.92, .0, 130), (.05, "b29_ear", 1.92, .0, 130, .50), (1.46, "b29_jolt", 1.96, -.06, 130, .24), (2.00, "b29_back", 2.16, -.12, 140, .60)]),
       look="roomblue", soft=1.6, vio=dict(S=1.8), feet=WORN, scale=dict(S=1.10), eyelight=dict(Y=[(1.4, 0), (2.2, .7)]), eyes=dict(S=[(0, "Y")]), smile=dict(S=[(0, .3), (1.4, .3), (1.55, 0)]), hit=[1.52], hitk=.3,
       fx=[dict(k="lace", who="Y", foot="L", size=1.6, keys=[(0, .3), (1.35, .25), (1.52, 1)]), MOTES]),
    sh(sec(450.4), "pocket", "stairs", push((2.60, -2.00, 1.22), (2.32, -.24, 1.16), 36, "no look at the phone, the door is more important", to=((1.25, -2.40, 1.25), (2.45, -.20, 1.16)), t=(.32, .9)),
       dict(Y=[(-1, "b29_phone", 2.24, -.25, -48), (.14, "b29_tuck", 2.24, -.25, -44, .42), (.92, "b29_knob", 2.30, -.25, 0, .38), (1.45, "b29_push", 2.38, -.25, 0, .40), (1.95, "b29_open", 2.40, -.25, 0, .50)]),
       look=("stairsdim", "roomblue", 1.4, 2.3), leaf=[(0, 0), (1.45, 0), (2.15, 1)], feet=WORN, belt=dict(Y=1), hold=dict(sphone=[(0, ("Y", "hangL", PHL))]), size=dict(sphone=[(0, 1), (.42, 1), (.60, .02)]), phone=[(0, "dark")], eyes=dict(Y=[(0, (9, -.3, 1.6))])),
    sh(sec(453), "porch", "road", push((-4.05, -.45, 1.20), (-3.50, 2.75, 1.48), 32, "one quiet breath before everything", by=.40),
       dict(Y=[(-1, "b29_wait", *b29_STEP), (.20, "b29_in", *b29_STEP, 1.15), (1.55, "b29_out", *b29_STEP, .85), (2.45, "b29_calm", *b29_STEP, .60)]), look="roadrain", z=dict(Y=.14), noblob=1, eyelight=dict(Y=.7), shine=dict(Y=.6), feet=WORN,
       fx=[dict(k="storm", n=420, at=(-3.6, .55, 0), box=(5, 1.7, 6.5)), dict(k="breath", who="Y", t=1.62, every=9., size=.8), *b29_drip(-4.05, .5, 1.9), *b29_drip(-2.95, 1.2, 2.7)], focus="Y"),
    sh(sec(456.2), "drop", "road", dict(move="travel", why="everything becomes as small and quiet as one drop, and we sink with it", fn=b29_with, hand=.1),
       dict(Y=[(-1, "b29_calm", *b29_STEP), (1.15, "b29_ready", *b29_STEP, .90)]), look="roadrain", z=dict(Y=.14), noblob=1, eyelight=dict(Y=.7), shine=dict(Y=.6), feet=WORN,
       fx=[dict(k="bead", at=b29_DROP, size=.8, high=2.32, land=2.53, fall=2.58), dict(k="storm", n=300, at=(-3.6, .55, 0), box=(5, 1.7, 6.5), slow=[(0, 9., .12)])], focus=1.02, fstop=2.8),
]
