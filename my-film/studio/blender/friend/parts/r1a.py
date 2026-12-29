"""Part r1a: the scenes gust, story, greyup. Everything in ../shots.py can be used here as it is. New names begin with r1a_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# the wet arm hangs long: at a bent elbow the running colour tears into flat strips. In story he lifts the hand, there only one thin stream runs (run under .10)
r1a_G = (.24, .20, 1.22)
r1a_moves = MINE.update(dict(
    r1a_arm=b2_two(P(lean=.06, curl=.3, hands=two(r1a_G, (.08, -.32, .66))), P(lean=.06, curl=.3, hands=two(r1a_G, (.02, -.33, .66))), .96),   # just out of reach: with every step the hips sink a little, and a hand that is nearly at full reach would make the elbow twitch
    r1a_long=b2_two(P(lean=.06, curl=.3, hands=two(r1a_G, (.09, -.26, .65))), P(lean=.06, curl=.3, hands=two(r1a_G, (-.02, -.26, .65))), .96),
    r1a_burst=b2_two(P(lean=-.12, curl=-.5, nod=-.18, **b1_two((.30, .40, 1.62), (.34, -.10, 1.18))), P(lean=-.07, curl=-.4, nod=-.10, tilt=.08, **b1_two((.28, .44, 1.50), (.34, -.12, 1.08))), .45)))
SHOTS = [
    sh(0., "gust", "eve1", along("the first look is the fight for the umbrella, we walk with them", *FRONT, hand=.4), dict(P=b1_way("b1_gust", PX - .02, 17., b1_SLOW), M=b1_way("b1_laugh", MX - .02, 17.15, b1_QUICK)),
       um=umP([(0, .43, -.27, 1.50, .64, .12), (.36, .53, -.30, 1.58, .88, .15), (.62, .47, -.27, 1.50, .82, .13), (1.12, .33, -.16, 1.28, .27, .03), (1.35, .36, -.13, 1.23, .40, .03), (1.70, *UP)], gust=[(0, 1.), (.62, 1.), (1.12, .20), (1.38, 0.)]),
       wash=dict(P=.05), run=dict(P=1.6), street=st(.5), rain=dict(n=560, slant=[(0, .55), (.62, .55), (1.4, .16)]), eyes=dict(P=[(0, (.8, 15.6, 2.2)), (1.15, "M")]), hit=[1.35], hitk=.8),
    sh(bar(3), "story", "eve2", along("first the new thing, his grey forearm, then back to the one who tells and tells and does not see it", (-1.00, -1.42, 1.06), (-.30, 0., 1.06), 33, to=((-1.32, -2.30, 1.24), (.12, 0., 1.22)), t=(.08, .72), _n="pull"), dict(P=walk(PX, 15., 1.8, [(0, "r1a_long"), (.45, "b2_palm"), (1.25, "p_walk")]), M=walk(MX, 14.95, 1.8, [(0, "b2_wide"), (.38, "b2_small"), (.80, "r1a_burst")])), um=umP(UP), wash=dict(P=.30), run=dict(P=.09), street=st(.7, .25), eyes=dict(P=[(0, "M"), (.48, (-.62, 13.75, .95)), (1.12, "M")]),
       later="another evening: it is darker and the grey has reached his forearm"),
    sh(bar(5), "greyup", "eve2", along("we follow the grey up his arm and the blue down to his hand", (-1.22, -1.25, 1.24), (-.56, 0., 1.13), 54, to=((-1.22, -1.22, 1.04), (-.56, 0., .98)), t=(.35, 1.)), dict(P=walk(PX, 10.86, 1.8, "r1a_arm"), M=walk(MX, 10.8, 1.8, "m_tell")), um=umP(UP), wash=dict(P=[(.1, .30), (1.35, .49)]), run=dict(P=.099), wind=(1.0, .30), street=st(.8, .4), eyes=dict(P=[(0, "M")])),
]
