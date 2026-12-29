"""Part r1b: the scenes mem2, pass. Everything in ../shots.py can be used here as it is. New names begin with r1b_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# mem2: Gold lies on his left forearm (elbow bent, hand flat in front of him). Before, that arm was a straight dark peg that went into the ground like a leg
r1b_prop = dict(feet=two((-.80, .15, .03), (-.76, -.13, .03)), toe=(1.4, 1.4), el=[(-.7, .35, -.5), (-.2, -.4, -.8)])
r1b_L = (.74, .27, .05)
POSES = dict(
    r1b_reach0=P(hip=(0, 0, .15), lean=1.10, curl=-.35, hands=two(r1b_L, (.84, -.17, .50)), nod=-.80, yaw=-.26, brow=1.5, wide=1.1, **r1b_prop),
    r1b_reach=P(hip=(.02, 0, .16), lean=1.00, curl=-.45, tw=.16, hands=two(r1b_L, (.93, -.15, .76)), nod=-.82, yaw=-.34, brow=1.7, wide=1.25, **r1b_prop),
    r1b_sink=P(hip=(0, 0, .14), lean=1.20, curl=-.1, tw=.06, hands=two(r1b_L, (.92, -.18, .38)), nod=-.80, yaw=-.42, tilt=.08, brow=1.6, wide=1., **r1b_prop))
r1b_low = A.LOW.update({"r1b_reach0", "r1b_reach", "r1b_sink"})
BUSY = {"r1b_reach0", "r1b_reach", "r1b_sink"}
# pass: Purple has the near side of the bridge for himself, Red and Blue run one behind the other on the far side. He meets Red at .85 s and Blue at 1.08 s
SHOTS = [
    sh(10.35, "mem2", "track", push((1.30, -2.95, .66), (.16, .20, .74), 29, "and once he walked past this same hand", by=.06),
       dict(G=[(-.5, "r1b_reach0", 0, 0, 0), (-.12, "r1b_reach", 0, 0, 0, .46), (.45, "r1b_sink", 0, 0, 0, .50)], P=[(-1, "walk", -1.75, .72, 0), (-.95, "walk", 2.15, .72, 0, 2.9)]), later="further on in the same old race: Gold has fallen, Purple walks past",
       fingers=[dict(who="G", hand="R", on=("P", "L"), k=[(0, .16), (.25, .02), (.45, .04), (.9, .36)], free=1)], fx=[dict(k="motes", n=60, col="#fff0d0")], focus="G", fstop=4.),
    sh(16.2, "pass", "canyon", b6_with("P", "the others run to the prize and he runs to a person", [(0, (3.0, -.90, 1.70), (-1.1, -.35, 1.05), 25), (.12, (3.0, -.84, 1.68), (-1.05, -.35, 1.05), 25), (.34, (2.17, -.60, 1.60), (-.95, -.30, 1.05), 25), (.44, (1.65, -.87, 1.54), (-.70, -.28, 1.05), 25), (.53, (.85, -1.95, 1.45), (-.35, -.25, 1.05), 25), (.62, (-.25, -2.75, 1.38), (.05, -.2, 1.05), 25), (.71, (-1.70, -1.80, 1.38), (.60, -.25, 1.05), 25), (.765, (-2.40, -.85, 1.40), (.85, -.25, 1.05), 25), (.865, (-2.82, -.62, 1.40), (.95, -.32, 1.05), 25), (1, (-2.25, -.55, 1.40), (1.0, -.25, 1.05), 25)]),   # the path stays inside the arches (x 18.5, 6.6) and inside the cables (x 16.6, 8.4)
       dict(P=[(-1, "b6_focus", 25.94, -.01, 180), (-.95, "b6_focus", 2.70, -.39, 180, 3.678)],
            B=[(-1, "b6_blue", 7.854, .44, 0), (-.95, "b6_blue", 17.03, .44, 0, 3.717)],
            R=[(-1, "b6_red", 9.91, .70, 0), (-.95, "b6_red", 19.78, .33, 0, 3.85)]), own_clips=[b6_RED, b6_BLUE],
       gait=dict(P="sprint", B="run", R="run"), eyelight=dict(P=1.4), eyes=dict(R=[(.42, "P"), (1.10, (40, -.5, 1.5))], B=[(.55, "P")]), strut=[(0, 6)], fx=[dict(k="trail", who="P", t=-1), DRIFT], focus="P", fstop=5.6, blur=.7),
]
