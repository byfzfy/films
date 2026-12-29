"""Part r2c: the scenes looks, answer, offer. Everything in ../shots.py can be used here as it is. New names begin with r2c_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
r2c_low = A.LOW.update({"r2c_in", "r2c_over", "r2c_over2", "r2c_let", "r2c_say", "r2c_shrug", "r2c_race", "r2c_lift0", "r2c_lift"})
# ---- the two at the finish stay there: Blue cheers, Red comes in second, bent and slow
r2c_BLUE = [(-.5, "cheerjump", *b10_WIN)]
r2c_RED = [(-1, "tired", 24.6, 1.0, 0), (-.95, "tired", 27.1, 1.0, 0, 3.0)]
# ---- offer: the pull at the end really takes Gold off the ground
r2c_UP = [(1.12, (0, 0, -.02)), (1.45, (.055, -.035, .09)), (1.8, (.09, -.05, .17))]
r2c_PW = [*r1d_PW[:4], *[(t, add(b11_W, b11_O, d)) for t, d in r2c_UP]]
r2c_GW = [*r1d_GW[:3], *[(t, add(b11_W, d)) for t, d in r2c_UP]]
POSES = dict(
    # looks: the chest goes with the head, the left arm swings back with it, he still breathes hard
    r2c_in=b10_kp(hip=(-.05, 0, .515), lean=.03, curl=-.5),
    r2c_over=b10_kp(hip=(-.04, -.01, .50), lean=.06, side=-.04,curl=.1, tw=.62, yaw=.4, hands=two((-.10, .30, .62), (.32, -.10, .62)), wide=1.1, el=[(-.8, .6, .1), (-.95, .22, -.25)]),
    r2c_over2=b10_kp(hip=(-.04, -.02, .485), lean=.14, side=-.06,curl=.7, tw=.66, yaw=.4, hands=two((-.08, .30, .58), (.32, -.10, .60)), wide=.9, el=[(-.8, .6, .1), (-.95, .22, -.25)]),
    r2c_let=b10_kp(lean=.16, curl=.7, nod=.12, wide=.85),
    # answer: breath in, a small shrug with an open hand on "just", breath out on "race"
    r2c_say=b10_kp(lean=.05, curl=-.4, hip=(-.05, 0, .515), tilt=-.04, wide=1.),
    r2c_shrug=b10_kp(lean=.03, curl=-.5, hip=(-.05, 0, .52), side=-.01, tw=-.04, tilt=.15, nod=-.04, hands=two((.36, .17, .98), (.32, -.13, .62)), brow=-.05, wide=1.05, el=[(-.5, .5, -.8), (-.95, .22, -.25)]),
    r2c_race=b10_kp(lean=.22, curl=.8, hip=(-.05, 0, .485), side=-.02, nod=.14, tilt=-.08, hands=two((.20, .19, .62), (.32, -.13, .60)), wide=.50),
    # offer: heels in, weight back, and Gold leaves the ground
    r2c_haul=b11_giving(hip=(-.10, 0, .81), lean=.17, hands=two((.55, .15, .98), (-.16, -.28, .88)), feet=two((.20, .14, 0), (-.18, -.14, 0)), brow=-.3, wide=.85),
    r2c_lift0=r1d_sitting((.50, -.16, .90), hip=(-.02, 0, .165), lean=.26, curl=.1, brow=.3),
    r2c_lift=r1d_sitting((.52, -.17, 1.0), hip=(.03, 0, .34), lean=.34, curl=.0, brow=.1, hands=two((.02, .32, .24), (.52, -.17, 1.0))))
SHOTS = [
    sh(28.8, "looks", "canyon", hold((.35, -1.08, 1.18), (2.24, -.725, 1.20), 45, "the gold is still there behind him and he lets it be"),
       dict(P=[(-.3, "b10_kp1", *b10_P), (0, "r2c_in", *b10_P, .28), (.28, "r2c_over", *b10_P, .40), (.74, "r2c_over2", *b10_P, .36), (1.14, "r2c_let", *b10_P, .46)], B=r2c_BLUE, R=r2c_RED),
       eyes=dict(P=[(0, b10_GO), (.30, (1.0, -.85, 1.25)), (.40, (1.4, -1.9, 1.3)), (.52, b10_BACK), (1.12, (1.4, -1.9, 1.3)), (1.22, (1.0, -.85, 1.2)), (1.32, b10_GO)]), wind=(6.0, 1.2), strut=[(0, 14)], strutgone=-9, focus="P", fstop=5., fx=[DRIFT]),
    sh(30.6, "answer", "canyon", push((1.02, -.10, 1.14), (b10_P[0], b10_P[1] - .01, 1.20), 37, "he says it as if it was nothing", to=((.92, -.06, 1.06), (b10_P[0], b10_P[1] - .06, 1.58), 35), t=(.52, .98), ease=(.5, .4)),
       dict(P=[(-.3, "r2c_let", *b10_P), (0, "r2c_say", *b10_P, .20), (.18, "r2c_shrug", *b10_P, .26), (.54, "r2c_race", *b10_P, .28), (.95, "b10_push", *b10_P, .28), (1.22, "b10_up", *b10_P, .46)]),
       eyes=dict(P=[(0, b10_GO)]), wind=(2.0, -.4), strut=[(0, 14)], strutgone=-9, focus="P", fstop=3.5, fx=[DRIFT]),
    sh(32.4, "offer", "canyon", push((-2.35, -.10, .80), (1.90, -.07, .98), 46, "the hand from the memory comes back, this time from above", by=.17, t=(.25, 1.)),
       dict(G=[(0, "r1d_gsit", *b11_G), (.34, "r1d_reach", *b11_G, .22), (.56, "r1d_take", *b11_G, .22), (.98, "r2c_lift0", *b11_G, .16), (1.16, "r2c_lift", *b11_G, .56)],
            P=[(-.2, "calmP", *b11_P), (.02, "b11_give", *b11_P, .36), (1.06, "r2c_haul", *b11_P, .56)], B=r2c_BLUE, R=[(-1, "tired", *r2c_RED[1][2:5])]),
       cling=dict(P=held("L", r2c_PW, .34, 9), G=held("R", r2c_GW, .77)),
       fingers=[dict(WRAP("P", "L", "G", "R", [(0, .45), (.72, .40), (.84, .75), (.92, 1)]), free=[(0, 1), (.74, 1), (.88, 0)]), dict(WRAP("G", "R", "P", "L", [(0, .45), (.76, .40), (.88, .75), (.97, 1)]), free=[(0, 1), (.78, 1), (.92, 0)])],
       eyes=dict(G=[(0, "P"), (.20, r1d_WAIT), (1.0, "P")], P=[(0, (1.50, .30, .85))]), wind=(-.50, .42), strut=[(0, 14)], strutgone=-9, focus=b11_W, fstop=5., fx=[DRIFT]),
]
