"""Part b2: the scenes story, laugh, greyup. Everything in ../shots.py can be used here as it is. New names begin with b2_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
def b2_still(p): return ("loop", 1., [(0, p, "s"), (1., p, "s")])
def b2_two(p, q, d): return ("loop", d, [(0, p, "s"), (d / 2, q, "s"), (d, p, "s")])
b2_moves = MINE.update(dict(
    # story: "it was THIS wide ... I come nearer, small ... and then it jumped up!"   his inner hand stays in front of him, beside him is the handle
    b2_wide=b2_still(P(lean=-.05, curl=-.3, tilt=.06, hands=two((.24, .48, 1.40), (.30, -.18, 1.02)))),
    b2_small=b2_still(P(hip=(-.02, 0, .89), lean=.26, curl=.7, nod=-.05, hands=two((.42, .13, 1.16), (.42, -.08, 1.12)))),
    b2_burst=b2_two(P(lean=-.12, curl=-.5, nod=-.18, hands=two((.12, .42, 1.78), (.32, -.10, 1.20))), P(lean=-.07, curl=-.4, nod=-.10, tilt=.08, hands=two((.18, .48, 1.62), (.34, -.12, 1.08))), .45),
    # Patience lifts his grey hand a little and looks at it, nobody asks
    b2_palm=b2_still(P(lean=.07, curl=.5, hands=two((.24, .20, 1.22), (.33, -.24, 1.08)))),
    # laugh: bends over his own joke, then the head falls back and the shoulders jump
    b2_fold=b2_still(P(hip=(-.05, 0, .88), lean=.36, curl=.9, nod=.22, hands=two((.24, .12, 1.02), (.26, -.08, 1.06)))),
    b2_ha=b2_two(P(hip=(.03, 0, .925), lean=-.33, curl=-.5, nod=-.62, hands=two((.10, .36, 1.22), (.16, -.12, 1.08))), P(hip=(.01, 0, .885), lean=-.22, curl=.25, nod=-.46, hands=two((.16, .32, 1.08), (.18, -.10, .99))), .30),
    b2_tend=b2_still(P(lean=.02, side=.07, curl=0., nod=-.10, hands=two((.24, .20, 1.22), (.06, -.20, .80)))),
    # greyup: the wet arm hangs a little away from him, so that one sees all of it
    b2_arm=b2_two(P(lean=.06, curl=.3, hands=two((.24, .20, 1.22), (.10, -.27, .81))), P(lean=.06, curl=.3, hands=two((.24, .20, 1.22), (.0, -.28, .80))), .96)))
SHOTS = [
    sh(bar(3), "story", "eve2", along("his grey forearm is near us while the other one tells and tells", (-1.32, -2.30, 1.24), (.12, 0., 1.22), 33), dict(P=walk(PX, 15., 1.8, [(0, "p_walk"), (.45, "b2_palm"), (1.25, "p_walk")]), M=walk(MX, 14.95, 1.8, [(0, "b2_wide"), (.38, "b2_small"), (.80, "b2_burst")])), um=umP(UP), wash=dict(P=.30), run=dict(P=.20), street=st(.7, .25), eyes=dict(P=[(0, "M"), (.48, (-.62, 13.75, .95)), (1.12, "M")])),
    sh(bar(4), "laugh", "eve2", along("we are at the side of the one who has fun and see behind him what he misses", (1.72, -1.98, 1.44), (.13, 0., 1.46), 37), dict(P=walk(PX, 13.0, 1.8, [(0, "p_walk"), (.45, "b2_tend"), (1.35, "p_walk")]), M=walk(MX, 12.92, 1.8, [(0, "b2_fold"), (.16, "b2_ha")])), um=umP([(.62, *UP), (1.35, .37, -.13, 1.28, .47, .03)]), wash=dict(P=.30), run=dict(P=.4), street=st(.7, .3), eyes=dict(P=[(0, "M"), (.42, (.15, 11.2, 2.6)), (1.35, "M")])),
    sh(bar(5), "greyup", "eve2", along("we follow the grey up his arm and the blue down to his hand", (-1.22, -1.25, 1.24), (-.56, 0., 1.13), 54, to=((-1.22, -1.22, 1.04), (-.56, 0., .98)), t=(.35, 1.)), dict(P=walk(PX, 10.86, 1.8, "b2_arm"), M=walk(MX, 10.8, 1.8, "m_tell")), um=umP(UP), wash=dict(P=[(.1, .30), (1.35, .49)]), run=dict(P=.33), street=st(.8, .4), eyes=dict(P=[(0, "M")])),
]
