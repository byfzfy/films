"""Part b4: the scenes mem2, stop, back, slip. Everything in ../shots.py can be used here as it is. New names begin with b4_ . See studio/tools/parts.py."""
import motion
from storykit import P, PO, sym
from cinema import *
b4_Y = -.30                                 # Purple stands this far to our side: the glow of the gate is a sheet at y 0 and cut through his head and his ink line
b4_prop = dict(feet=sym(-.72, .13, .03), toe=(1.4, 1.4))   # legs of the one who fell, he props himself on his left hand
b4_L = (.10, .23, 2.04)                     # Gold's left wrist from his root in "slip": the arm stands away from his head, so the face is free
def b4_wrist(deg, out):
    """his wrist on the strut, `out` metres farther to its loose end than usual, and a little lower: the palm stays under the strut, so the fingers never change sides"""
    a = math.radians(deg); w = strutw(deg); return (round(w[0] - out * math.cos(a), 4), w[1], round(w[2] - .035 - out * math.sin(a), 4))
b4_SINK = [(0, 4), (.10, 4), (.24, 6.6), (.35, 5.7), (.45, 6)]          # the strut gives way, swings back a little, stays lower
b4_PATH = [(0, b4_wrist(4, 0)), (.10, b4_wrist(4, .008)), (.24, b4_wrist(6.6, .035)), (.35, b4_wrist(5.7, .045)), (.45, b4_wrist(6, .05))]
b4_o = turn(b4_L, GA)
b4_R = (S0[0] - .02 - b4_o[0], S0[1] - b4_o[1])
POSES = dict(
    b4_reach0=P(hip=(0, 0, .19), lean=.84, curl=-.2, hands=two((.40, .30, .05), (.72, -.17, .52)), nod=-.56, yaw=-.26, brow=1.5, wide=1.1, **b4_prop),
    b4_reach=P(hip=(.02, 0, .20), lean=.66, curl=-.4, tw=.22, hands=two((.40, .30, .05), (.92, -.14, .80)), nod=-.56, yaw=-.34, brow=1.7, wide=1.25, **b4_prop),
    b4_sink=P(hip=(0, 0, .17), lean=.94, curl=.3, tw=.08, hands=two((.40, .30, .05), (.84, -.17, .44)), nod=-.55, yaw=-.46, tilt=.10, brow=1.6, wide=1., **b4_prop),
    b4_look=P(hip=(-.01, 0, .885), lean=-.03, curl=-.2, tw=-.70, yaw=-2.25, nod=.06, hands=two((.17, .15, .82), (-.15, -.22, .82)), feet=APART_, brow=.25, wide=1.15),
    b4_look2=P(hip=(-.03, 0, .880), lean=-.01, curl=-.1, tw=-.76, yaw=-2.36, nod=.13, hands=two((.18, .14, .82), (-.17, -.22, .83)), feet=APART_, brow=.80, wide=1.3),
    b4_slip=Q(A.mirror(_OH), hands=two(b4_L, (.24, -.36, 1.10)), side=-.05, tilt=.34, nod=-.42, yaw=.22, brow=1.1, wide=1.25),
    b4_slip2=Q(A.mirror(_OH), hands=two(b4_L, (.20, -.24, 1.42)), side=-.08, tilt=.40, nod=-.50, yaw=.30, brow=1.4, wide=1.35))
BUSY = {"b4_reach0", "b4_reach", "b4_sink", "b4_look", "b4_look2"}
SHOTS = [
    sh(10.35, "mem2", "track", push((2.04, -2.26, .50), (.50, .20, .76), 31, "and once he walked past this same hand", by=.06),
       dict(G=[(-.5, "b4_reach0", 0, 0, 0), (-.12, "b4_reach", 0, 0, 0, .46), (.45, "b4_sink", 0, 0, 0, .50)], P=[(-1, "walk", -1.75, .72, 0), (-.95, "walk", 2.15, .72, 0, 2.9)]),
       fingers=[dict(who="G", hand="R", on=("P", "L"), k=[(0, .16), (.25, .02), (.45, .04), (.9, .36)], free=1)], fx=[dict(k="motes", n=60, col="#fff0d0")], focus="G", fstop=4.),
    sh(11.25, "stop", "canyon", push((28.05, -2.45, .34), (28.02, -.32, .46), 28, "a few centimetres are missing and he does not take them", to=((28.44, -1.52, .17), (28.30, -.35, .17), 34), t=(.05, .80), hand=0),
       dict(P=[(-1, "run", 24.13, b4_Y, 0), (-.95, "calmP", XP - .07, b4_Y, 0, 1.35)]), gait=dict(P="run"), hit=[.45], hitk=.22, fx=[DRIFT], focus=(28.30, -.48, .06), fstop=3.2),
    sh(12.15, "back", "canyon", orbit("P", "something behind him is stronger than the line in front", 2, -7, r=1.75, h=1.60, z=(-.04, .02), lens=48), dict(P=[(-.6, "calmP", XP, b4_Y, 0), (.08, "b4_look", XP, b4_Y, 0, .52), (.58, "b4_look2", XP, b4_Y, 0, .34)]), fx=[DRIFT], focus="P", fstop=2.8),
    sh(13.05, "slip", "canyon", hold(add(S0, (-1.085, -.82, -.03)), add(S0, (-.070, .070, -.14)), 48, "his time is running out"), dict(G=[(-.4, "b4_slip", *b4_R, GA), (.08, "b4_slip2", *b4_R, GA, .34)]),
       z=dict(G=[(t, round(w[2] - b4_L[2], 4)) for t, w in b4_PATH]), cling=dict(G=held("L", [(t + .03, w) for t, w in b4_PATH], step=.04)), strut=b4_SINK,
       fingers=[WRAP("G", "L", "strut", None, [[(.02, 1), (.16, .14)], [(.12, 1), (.32, .88)], [(0, 1), (1, 1)], [(0, 1), (1, 1)]])], hit=[.22], hitk=.18, focus=add(S0, (0, 0, .02)), fstop=4., fx=[FALLBITS(.12, 8, (.0, -.6, -1.0), size=.7), DRIFT]),
]
