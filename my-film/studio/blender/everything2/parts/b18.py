"""Part b18: the scenes black, current, pull, tiny, silence. Everything in ../shots.py can be used here as it is. New names begin with b18_ . See studio/tools/parts.py."""
import motion
from storykit import P, PO, sym
from cinema import *
b18_sw = dict(hip=(0, 0, .92))
POSES = dict(
    b18_dip=P(hip=(-.04, 0, .86), lean=.80, curl=.5, nod=.30, hands=two((.42, .30, .98), (.54, -.16, .66)), feet=A.APART),          # bent over the water, the gloved arm hangs in it
    b18_dip2=P(hip=(-.03, 0, .85), lean=.84, curl=.5, nod=.36, hands=two((.42, .30, .97), (.59, -.17, .67)), feet=A.APART),         # the water carries the slack arm a little along
    b18_peer=P(**b18_sw, lean=.26, nod=.10, hands=two((.40, .26, 1.02), (.30, -.14, 1.56)), feet=two((-.16, .10, .10), (.06, -.10, .20)), toe=(.9, .9)),   # hand over the eyes, looks into the dark
    b18_peer2=P(**b18_sw, lean=.18, nod=.02, hands=two((.34, .32, 1.10), (.30, -.14, 1.55)), feet=two((.04, .10, .20), (-.14, -.10, .10)), toe=(.9, .9)),
    b18_low=P(hip=(-.02, 0, .875), lean=.19, curl=1.0, nod=.72, hands=sym(.13, .21, .81), feet=A.APART),                            # the breath goes out of him
)
BUSY = {"b18_dip", "b18_dip2", "b18_peer", "b18_peer2", "b18_low"}
SHOTS = [
    # her palm slides by under the clear ice (.75 m/s, once it holds on and is torn off), far behind it he feels left and right in the black water with his back to her
    sh(word("s41", "Every", -.1), "black", "lake", push((.05, -4.30, 1.00), (.05, -2.30, -.10), 26, "again only we see where she is: her hand passes right in front of us while he looks into the wrong water", by=.05),
       dict(Y=[st("b1_look", 0, .30, 90), (.35, "h_feelR", 0, .30, 90, .45), (1.25, "h_feelL", 0, .30, 90, .50), (2.35, "h_gone", 0, .30, 90, .85)],
            J=[(-1, "b1_hand", -2.465, -3.40, 12), (-.5, "u_hand", 26.035, -3.40, 12, 30.)]),
       z=dict(Y=INW, J=-1.072), scale=dict(J=1.90), jump=dict(J=[(-1., 1000., 0.)]), cling=dict(J=[(.80, .88, "R", (.05, -3.38, -.145))]), fingers=dict(J="open"), hatoff=dict(J=1), fx=[snow(60)]),
    sh(word("s42", None, -.1), "current", "under", hold((.44, -1.20, 2.34), (.25, -.16, 2.585), 45, "the water shows the way, his glove feels nothing"),
       dict(Y=[st("b18_dip", -.34, 0, 0), (.45, "b18_dip2", -.34, 0, 0, .6)]), look="underlight", z=dict(Y=1.90),
       lay=dict(pencil=[(0, (-.24, -.26, 2.50, 0, 70, 10)), (.45, (.10, -.265, 2.47, 0, 48, 4)), (.80, (.25, -.27, 2.45, 0, 62, -10)), (1.4, (.66, -.30, 2.50, 0, 105, -25))]), size=dict(pencil=1.35),
       fx=[drift(v=.9, n=170, d=1.6, box=(1.6, .9, .9)), bub((.02, -.2, 2.15), 9)]),
    # under water: down, then to the left and to the front, never to the right, where the scarf points
    sh(word("s42", "Anybody", -.1), "pull", "under", push((1.35, -2.45, 1.60), (.30, 0, 1.80), 38, "his scarf knows it, he does not", to=((1.30, -2.45, 1.75), (.32, 0, 2.42), 38)),
       dict(Y=[st("u_lookdown", .15, 0, 180), (.85, "b18_peer", .15, 0, 180, .50), (1.75, "b18_peer2", .15, 0, 222, .60), (2.95, "u_knock0", .15, 0, 180, .60)]), look="underlight",
       z=dict(Y=[(0, .75), (.8, .70), (2.6, .78), (2.95, .70), (4.5, 1.50)]), wind=(6., 0), fx=[drift(v=.9, n=200), bub((-.1, 0, 2.1), 18)]),
    sh(word("s43", None, -.1), "tiny", "lake", push((0, -4.2, 6.4), (-.1, .3, 0), 32, "all the holes he made, and nobody in them", to=((0, -7.0, 15.0), (-.9, .5, 0), 32)),
       dict(Y=[st("h_stand", 0, 0, 0), (.20, "h_left", 0, 0, 0, .55), (1.0, "h_right", 0, 0, 0, .65), (1.95, "h_gone", 0, 0, 0, .85)]), z=dict(Y=INW), fx=[snow(80)]),
    # the wind dies: the flakes in the air slow down and hang there, only his breath goes on
    sh(sec(266), "silence", "lake", hold((2.0, -2.45, .78), (.10, 0, .44), 48, "nothing is left to do, so nothing moves"),
       dict(Y=[st("h_gone", 0, 0, 0), (.5, "b18_low", 0, 0, 0, 1.3), (2.8, "h_gone", 0, 0, 0, 1.2)]), look="lakelow", z=dict(Y=INW),
       fx=[drift(v=.5, still=1.1, n=170, d=3.2, box=(3., 2.6, 1.6)), snow(8), breath("Y", 1.8)]),
]
