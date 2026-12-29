"""Part r3a: the scenes greyup, hide. Everything in ../shots.py can be used here as it is. New names begin with r3a_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# hide: the umbrella never leaves his friend. He is startled, the wet shoulder goes back and the grey hand disappears behind his back
r3a_G = (.24, .20, 1.22)
r3a_E = [(-.35, .85, -.60), (-.55, .85, -.10)]
r3a_moves = MINE.update(dict(
    r3a_start=b4_still(P(hip=(-.02, .01, .915), lean=-.02, side=.03, curl=-.1, tw=-.12, hands=two(r3a_G, (.14, -.30, .96)), el=r3a_E)),
    r3a_back=b4_still(P(hip=(-.01, .02, .915), lean=-.02, side=.04, curl=-.15, tw=-.38, hands=two(r3a_G, (-.21, -.03, .99)), el=r3a_E))))
SHOTS = [
    sh(bar(5), "greyup", "eve2", along("we follow the grey up his arm and the blue down to his hand", (-1.22, -1.25, 1.24), (-.56, 0., 1.13), 54, to=((-1.22, -1.22, 1.04), (-.56, 0., .98)), t=(.35, 1.)), dict(P=walk(PX, 10.86, 1.8, "r1a_arm"), M=walk(MX, 10.8, 1.8, "m_tell")), um=umP(UP), wash=dict(P=[(.1, .30), (1.35, .49)]), run=dict(P=.099), wind=(1.0, .30), street=st(.8, .4), eyes=dict(P=[(0, "M")])),
    sh(bar(9), "hide", "eve3", along("from the front, so that one sees what his friend does not see: the grey hand goes behind the back, on purpose", (.06, -4.10, 1.50), (.02, 0., 1.26), 45), dict(P=walk(-.42, 3.30, 1.8, [(0, "p_walk"), (.16, "r3a_start"), (.44, "r3a_back")]), M=walk(.44, 3.20, 1.8, [(0, "b4_peek"), (.62, "b4_back"), (.98, "m_in"), (1.25, "b4_on")])),
       um=umP([(.16, .34, -.13, 1.25, .30, .03), (.50, .38, -.13, 1.27, .40, .03), (1.10, .38, -.13, 1.26, .38, .03), (1.70, .35, -.13, 1.25, .32, .03)]),   # it stays over his friend, only a little closer
       wash=dict(P=.47), run=dict(P=.099), street=st(1., 1.), rain=dict(n=720, slant=.22), eyes=dict(M=[(0, (-1.6, 1.95, 1.2)), (.25, (-1.6, 2.25, 1.2)), (1.02, (.36, -9., 1.6))], P=[(0, "M"), (.55, (-.1, -9., 1.9)), (1.30, "M")])),
]
