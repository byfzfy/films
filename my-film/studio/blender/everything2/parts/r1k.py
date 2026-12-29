"""Part r1k: the scenes black, pull, tiny, silence. Everything in ../shots.py can be used here as it is. New names begin with r1k_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
r1k_sw = dict(hip=(0, 0, .92))
POSES = dict(
    # the LEFT hand (camera side) shades the eyes: seen from the side nothing hides behind the head
    r1k_peer=P(**r1k_sw, lean=.26, nod=.10, hands=two((.33, .15, 1.56), (.02, -.24, .84)), feet=two((-.16, .10, .10), (.06, -.10, .20)), toe=(.9, .9)),
    r1k_peer2=P(**r1k_sw, lean=.18, nod=.02, hands=two((.33, .15, 1.55), (-.04, -.24, .85)), feet=two((.04, .10, .20), (-.14, -.10, .10)), toe=(.9, .9)),
    # he swims up: arms reach, arms press down, the legs change
    r1k_up0=P(**r1k_sw, lean=.12, nod=-.40, hands=two((.30, .20, 1.72), (.26, -.20, 1.78)), feet=two((.16, .10, .32), (-.20, -.10, .06)), toe=(.7, 1.1)),
    r1k_up1=P(**r1k_sw, lean=.04, nod=-.45, hands=two((.06, .42, .92), (.04, -.42, .94)), feet=two((-.20, .10, .06), (.12, -.10, .22)), toe=(1.1, .7)),
    r1k_low=P(hip=(-.05, 0, .85), lean=.36, curl=1.1, nod=.80, hands=sym(.24, .21, .74), feet=A.APART),      # he sinks into himself, slowly, the whole stillness long
)
BUSY = {"r1k_peer", "r1k_peer2", "r1k_up0", "r1k_up1", "r1k_low"}
SHOTS = [
    sh(word("s41", "Every", -.1), "black", "lake", hold((.05, -4.30, 1.00), (.05, -2.30, -.10), 26, "again only we see where she is: her hand passes right in front of us while he looks into the wrong water"),
       dict(Y=[st("b1_look", 0, .30, 90), (.35, "h_feelR", 0, .30, 90, .45), (1.25, "h_feelL", 0, .30, 90, .50), (2.35, "h_gone", 0, .30, 90, .85)],
            J=[(-1, "b1_hand", -2.465, -3.40, 12), (-.5, "u_hand", 26.035, -3.40, 12, 30.)]),
       z=dict(Y=INW, J=-1.072), scale=dict(J=1.90), jump=dict(J=[(-1., 1000., 0.)]), cling=dict(J=[(.80, .88, "R", (.05, -3.38, -.145))]), fingers=dict(J="open"), hatoff=dict(J=1), look="lakelow", later="he has gone on to the last hole", fx=[snow(60)]),
    sh(word("s42", "Anybody", -.1), "pull", "under", push((1.35, -2.45, 1.60), (.30, 0, 1.80), 38, "his scarf knows it, he does not", to=((1.30, -2.45, 1.75), (.32, 0, 2.42), 38)),
       dict(Y=[st("u_lookdown", .15, 0, 0), (.05, "u_lookdown", .15, 0, 179, .75), (.85, "r1k_peer", .15, 0, 180, .50), (1.75, "r1k_peer2", .15, 0, 222, .60), (2.85, "r1k_up0", .15, 0, 180, .42), (3.30, "r1k_up1", .15, 0, 180, .42), (3.75, "r1k_up0", .15, 0, 180, .42), (4.20, "r1k_up1", .15, 0, 180, .42)]), look="underlight",
       z=dict(Y=[(0, .75), (.8, .70), (2.6, .78), (2.95, .70), (4.5, 1.50)]), wind=(3., 0), fx=[drift(v=.9, n=200), bub((-.1, 0, 2.1), 18)]),
    sh(word("s43", None, -.1), "tiny", "lake", push((0, -4.2, 6.4), (-.1, .3, 0), 32, "all the holes he made, and nobody in them", to=((0, -5.4, 11.0), (-.9, .5, 0), 32)),
       dict(Y=[st("h_stand", 0, 0, 0), (.20, "h_left", 0, 0, 0, .55), (1.0, "h_right", 0, 0, 0, .65), (1.95, "h_gone", 0, 0, 0, .85)]), look="lakelow", z=dict(Y=INW), fx=[snow(80)]),
    sh(sec(266), "silence", "lake", hold((2.0, -2.45, .78), (.10, 0, .44), 48, "nothing is left to do, so nothing moves"),
       dict(Y=[st("h_gone", 0, 0, 0), (.3, "r1k_low", 0, 0, 0, 2.6), (2.95, "h_gone", 0, 0, 0, 1.2)]), look="lakelow", z=dict(Y=INW),
       fx=[drift(v=.5, still=1.1, n=170, d=3.2, box=(3., 2.6, 1.6)), snow(8), breath("Y", 1.8)]),
]
