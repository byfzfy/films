"""Part b17: the scenes again, count, chair71, checkw. Everything in ../shots.py can be used here as it is. New names begin with b17_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# A run shows the pose of the key BEFORE it, and the feet of a key in the middle of a run stand where the last two steps before it land (step length L), otherwise they slide.
# The foot behind is already up on its toes (z .07): flat on the ground it pulls the hips down on the slope
POSES = dict(
    b17_even=P_(lean=.17, curl=.35, nod=-.02, feet=two((0, .055, 0), (-1.0125, -.055, .07)), toe=(0, .8)),            # eight steps of 1.0125 m: after them he wants to keep up
    b17_spent=P_(hip=(-.02, 0, .88), lean=.28, curl=1.0, nod=.04, brow=1.1, feet=two((0, .055, 0), (-1.34, -.055, .07)), toe=(0, .8)),   # six long steps, then no air is left
    b17_easy=P_(lean=.04, curl=-.35, nod=-.05, feet=two((-1.330, .055, .07), (0, -.055, 0)), toe=(.8, 0)),             # her: thirteen steps of 1.2635 m
    b17_wave=P_(lean=.05, curl=-.35, nod=-.04, hands=two((.36, .30, 1.98), (.06, -.22, .94))),
    b17_slow=P_(hip=(-.02, 0, .895), lean=.12, curl=.9, nod=.20, brow=.9, feet=two((-.56, .085, 0), (.06, -.085, 0))),
    b17_tally1=P_(hip=(-.02, 0, .895), lean=.05, curl=.7, nod=.08, yaw=-.30, brow=.9, wide=1.1, hands=two((.46, -.25, 1.43), (.08, -.22, .82)), feet=A.STEP),
    b17_tally2=P_(hip=(.01, .01, .885), lean=.11, curl=.9, nod=.14, yaw=-.34, tilt=.05, brow=1.2, wide=.9, hands=two((.43, -.27, 1.47), (.12, -.23, .84)), feet=A.STEP),
    b17_warm=P_(hip=(0, 0, .905), lean=-.02, curl=-.1, nod=.06, brow=.2, wide=1.2, hands=two((.32, .10, 1.06), (.08, -.20, .82)), feet=A.APART),
    # work: the hand lies forgotten over the belt while the head sinks, exactly as at dinner afterwards
    b17_work=P_(hip=(0, 0, .90), lean=.08, curl=.5, nod=.20, brow=.3, hands=two((.42, .02, 1.34), (.44, -.27, .98)), feet=A.APART),
    b17_lost=P_(hip=(-.01, 0, .89), lean=.13, curl=.9, nod=.42, brow=.7, wide=1.2, hands=two((.40, .02, 1.31), (.34, -.30, .88)), feet=A.APART))
b17_busy = SMO.BUSY.update({"b17_wave"})      # this arm stays up while she runs
def b17_round(c, t):
    """from his side to over his shoulder: the number near, she far away behind it"""
    x, y, z, k = c["where"]("Y", t); o = Vector((x, y, z)); e = ss((t - 1.5) / 2.9); a = math.radians(mix(-72, -152, e)); r = mix(3.0, 1.70, e)
    return o + Vector((math.cos(a) * r, math.sin(a) * r, mix(1.30, 1.45, e))), o + Vector((.12, 0, 1.28)).lerp(Vector((.925, -.20, 1.75)), e), 40, 0.
SHOTS = [
    sh(word("s27", "Then", -.1), "again", "hill",
       b9_beside("R", 4.5, [(0, (2.3, -4.6, 1.75), (1.9, 0, 1.55), 34), (2.0, (.5, -4.0, 1.10), (.2, 0, 1.08), 34), (3.8, (.3, -4.0, 1.10), (.0, 0, 1.08), 34), (6.0, (-1.45, -5.6, .85), (-1.75, 0, .58), 34)], (9., 1.), "she comes into the same picture as if nothing had happened, and for six steps they share it"),
       dict(Y=[(-.80, "b8_drive", -16.4, .25, 0), (-.80, "b17_even", -8.3, .25, 0, 2.7), (1.90, "b17_spent", -.26, .25, 0, 1.914), (3.814, "b17_spent", 8.70, .25, 0, 3.2)],
            R=[(-.80, "b8_proud", -19.8, -.40, 0), (-.80, "b17_easy", -3.375, -.40, 0, 3.8), (3.0, "b17_wave", 12.96, -.40, 0, 3.8)]),
       look="hillclear", gait=dict(Y="run", R="run"), feet=WORN, eyes=dict(Y=[(.9, (5., -37., -1.6)), (2.2, (24., -26., 1.)), (3.1, (40., -10., 14.)), (4.3, (60., -4., 24.))], R=[(2.4, (0., 40., 0.)), (3.4, None)]), fx=[breath(every=.7), breath("R", every=1.1)]),
    sh(word("s28", None, -.2), "count", "hill", dict(move="orbit", why="we begin with his face and end behind his shoulder: the number is big, she is a dot", fn=b17_round, hand=.25),
       dict(Y=[(-.9, "b16_sunk", 1.0, 0, 0), (-.9, "b17_slow", 2.86, 0, 0, 1.4), (.5, "e_phonewalk", 5.86, 0, 0, 2.3), (2.85, "b17_tally1", 5.86, 0, 0, .45), (3.9, "b17_tally2", 5.86, 0, 0, .55)], R=go(6., 6.5, 4.3, .10, "b8_proud")),
       look="hillclear", gait=dict(R="run"), feet=WORN, hold=dict(sphone=[(0, ("Y", "hangL", PHL)), (2.6, ("Y", "hangL", TR((-.02, 0, .10)) @ RZ(.22) @ RY(.12)), .6)]), size=dict(sphone=[(0, 1.3), (2.0, 1.3), (3.4, 2.1)]), phone=[(0, "71")], fstop=11., fx=[breath(every=1.0)]),
    sh(sec(259.5), "chair71", "room", push((-4.30, -1.30, 1.45), (-2.75, 1.25, .80), 32, "the number has a chair now and grows, his clothes have the floor", to=((-3.90, -.45, 1.25), (-2.62, 1.25, 1.03), 32)),
       dict(Y=[(-.3, "e_phonewalk", 1.20, .95, 169), (-.3, "e_phonewalk", -1.50, 1.45, 169, 2.4), (2.15, "b17_warm", -1.50, 1.45, 180, .55)]),
       look="roomgold", show=("clothes",), without=("bin",), hold=INL, phone=[(0, "71")], num=dict(t="71", at=(-3.05, 1.24, .485), size=[(0, .78), (3.4, .95)], turn=-20, lum=[(0, 1.25), (3.4, 1.5)]), gold=.35, eyes=dict(Y=[(2.1, (-3.05, 1.28, 1.1))]), fx=[MOTES], focus=(-3.0, 1.2, .9), fstop=5.6),
    sh(word("s29", "You", -.1), "checkw", "depot", push((.62, -2.95, 1.32), (.22, .05, .92), 35, "the same bowed head at work, and the work falls down", by=.04),
       dict(Y=[(-1, "b17_work", .05, .1, 0), (.12, "b17_lost", .05, .1, 0, .45)]),
       hold=dict(parcel=[(0, (.72, -.52, .87, 8)), (.06, (.16, -.52, .125, 38), .32, .10), (.38, (.10, -.55, .125, 50), .15, .04)], parcel2=[(0, (-.50, -.34, .125, -25))], **INL), size=dict(sphone=1.4), phone=[(0, "72")], blueface=1, hit=[.38], hitk=.35, fx=[dict(k="dust", t=.38, at=(.14, -.58, 0), size=.4)]),
]
