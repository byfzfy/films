"""Part r1c: the scenes door, handle. Everything in ../shots.py can be used here as it is. New names begin with r1c_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# the fist closes OVER the lever (it runs away from the camera, y -.35 to -.20, x 2.73, z 1.45): the whole lever lies inside the mitt, only the plate on the door is seen
r1c_GRIP, r1c_DOWN = (2.652, -.345, 1.482), (2.652, -.345, 1.462)
# still telling when he arrives, but small and before his chest: nothing touches the door before the hand goes to the handle
r1c_moves = MINE.update(dict(
    r1c_tell=("once", .60, [(0, P(lean=.05, hands=two((.18, .22, 1.02), (.20, -.22, 1.02))), "s"), (.20, P(lean=-.07, curl=-.3, nod=-.12, hands=two((.22, .34, 1.30), (.24, -.24, 1.16))), "s"), (.34, P(lean=-.06, curl=-.3, nod=-.08, hands=two((.20, .38, 1.34), (.26, -.26, 1.12))), "s"), (.60, P(lean=.04, curl=.1, hands=two((.18, .26, .98), (.32, -.28, 1.16))), "s")])))
# rain only where the sky is open: behind the house front and to the left of the porch roof, never between us and the roof
r1c_RAIN = [dict(k="rain", n=430, at=(2.0, 3.7, 0.), box=(3.6, 2.4, 5.2), slant=.15, seed=3), dict(k="rain", n=80, at=(.45, -1.55, 0.), box=(.95, .60, 5.2), slant=.15, seed=8)]
SHOTS = [
    sh(bar(10), "door", "porch", hold((1.55, -4.3, 1.45), (1.62, 0., 1.46), 35, "we stay outside with the umbrella while he runs into the dry"), dict(M=[(-.6, "stand", -.50, -.20, 0), (-.6, "stand", *DM, 0, 1.22), (.76, "r1c_tell", *DM, 0, .22), (1.30, "m_door", *DM, 0, .42)], P=[(0, "p_give", *DP, 0)]),
       um=umP(b4_path([(0, .47, .02, 1.45, .06, 0.), (.22, .50, .02, 1.46, .10, 0.), (.72, .61, .02, 1.48, .46, 0.), (1.02, .60, .02, 1.46, .39, 0.), (1.8, .60, .02, 1.47, .42, 0.)], 1.9)), wash=dict(P=1.1), street=dict(blue=1., gut=1., pool=.6, front=0.), rain=dict(n=0, slant=.15), fx=r1c_RAIN, wind=(.06, .05), blur=.6,
       later="they have walked on and are home: the house with the lamp over the door",
       eyes=dict(M=[(0, (3.6, 0., 2.0)), (1.22, (2.75, -.20, 1.45))]), cling=dict(M=[(1.70, 9., "R", r1c_GRIP)])),
    sh(bar(11), "handle", "porch", hold((2.54, -1.72, 1.57), (2.655, -.30, 1.455), 76, "everything stands still, only his hand decides"), dict(M=[(0, "m_door", *DM, 0), (.36, "m_sink", *DM, 0, .55)]), wash=dict(P=1.1), cling=dict(M=b4_slide(r1c_GRIP, r1c_DOWN, .08, .30) + b4_slide(r1c_DOWN, r1c_GRIP, .46, .80)[1:]), street=dict(blue=1., gut=1., pool=.8, front=0.), rain=dict(n=1500, slant=.10), fstop=8.),
]
