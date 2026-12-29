"""Part b10: the scenes end. Everything in ../shots.py can be used here as it is. New names begin with b10_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b10_poses = PO.update(
    # he: left hand on your right arm. you: turned half to us, so that both faces are seen. The heads stay open to the camera, the eyes go to the other one
    b10_touch=P(hip=(.0, 0, .94), lean=.02, yaw=.12, nod=-.20, lx=.9, lz=.6, hands=[(.37, .273, 1.34), (.05, -.36, .84)]),
    b10_lean=P(hip=(.03, 0, .95), lean=.05, side=.05, yaw=.22, nod=-.30, tilt=-.08, lx=.9, lz=.7, hands=[(.36, .273, 1.38), (.08, -.35, .86)]),
    b10_you=P(hip=(0, 0, .93), lean=.0, yaw=.10, nod=.12, lx=-.9, lz=-.7, hands=[(.04, .36, .85), (.02, -.35, .85)]),
    b10_bow=P(hip=(.02, 0, .92), lean=.07, yaw=.02, nod=.24, tilt=.09, lx=-.9, lz=-.7, hands=[(.10, .37, .87), (.04, -.35, .86)]))
SHOTS = [
    sh(("s13", "telling", -.35), "end", pull(frm((.03, -.7, 1.16), 6, 3.75, .22), (.03, -.7, 1.16), 46, "first the two faces, then the whole way: the water marks and the bell nobody rang", to=(frm((1.70, -.5, 2.45), 6, 9.1, .30), (1.70, -.5, 2.45), 32), t=(.24, 1.), ease=(.45, .5)), dict(You=[(0, "b10_you", .50, YY, -145), (.35, "b10_bow", .50, YY, -145, .60)], Bro=[(0, "b10_touch", -.46, YY, -40), (.70, "b10_lean", -.46, YY, -40, .55)]), W(sea(-3)), wet=sea(3), lines=[sea(2), sea(1), sea(0)], parts=G_(1), face=dict(You=[(0, "relieved"), (.40, "happy")], Bro="happy"), focus="You", fstop=11),
]
