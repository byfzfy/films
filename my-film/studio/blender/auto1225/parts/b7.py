"""Part b7: the scenes line, know, choose, turnaway. Everything in ../shots.py can be used here as it is. New names begin with b7_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # know: both feet together on step 2, arms a little away from the jacket
    b7_foot=P(lean=.13, nod=.46, yaw=-.10, lz=-.8, hands=[(.16, .54, .96), (.16, -.54, .96)], feet=[(0, .13, 0), (0, -.13, 0)]),
    b7_line=P(lean=.08, nod=.20, yaw=-.80, lx=-.8, lz=-.5, hands=[(.14, .54, .96), (.16, -.54, .98)], feet=[(0, .13, 0), (0, -.13, 0)]),
    b7_got=P(hip=(-.04, 0, .95), lean=-.13, nod=.06, yaw=-.92, lx=-.7, lz=-.4, hands=[(.26, .60, 1.16), (.28, -.60, 1.20)], feet=[(0, .13, 0), (0, -.13, 0)]),
    # choose: the hand wants the rope, then sinks
    b7_want=P(hip=(.05, 0, .94), lean=.05, nod=-.34, hands=[(.86, .26, 1.50), (.02, -.40, .88)]),
    b7_point=P(hip=(.04, 0, .95), lean=.04, hands=[(.52, .66, 1.62), (.34, -.20, 1.20)], nod=-.14, open=.4),
    # turnaway: weight down before the turn, then he stands firm and looks at the water
    b7_wind=P(hip=(-.03, 0, .87), lean=.10, nod=.16, yaw=.12, hands=[(.10, .40, .88), (-.02, -.40, .88)]),
    b7_set=P(hip=(.02, 0, .94), lean=.05, nod=.14))
def b7_drops(*D):
    """small drops that run off the wet edge: (second, x). Each falls straight down into the water"""
    return [dict(k="debris", t=t, at=(x, -.045, sea(3) - .09 - .03 * (i % 3)), n=1, power=0., size=.019, dur=.9, seed=i, cols=[("#bfe6f2", "#8fd0e6")[i % 2]]) for i, (t, x) in enumerate(D)]
SHOTS = [
    sh(("s10", "The", -.05), "line", crane((1.62, -1.95, 1.34), (1.33, 0, 1.12), ((1.56, -1.72, 1.12), (1.33, 0, .96)), 50, "the look goes down the wet stone, just as the water did", late=.05), {}, W(sea(2), *b7_drops(*[(-.16 + .068 * i, 1.04 + (i * .377) % .62) for i in range(17)])), wet=sea(3), look="late", focus=(1.33, 0, 1.0)),
    sh(("s10", "when", -.05), "know", orbit((X(2) - .06, YY, 2.91), "the world turns a little while you understand", -24, 2, r=2.75, h=2.91, z=(.10, .02), lens=56), dict(You=[(0, "b7_foot", X(2) - .06, YY, -66), (.14, "b7_line", X(2) - .06, YY, -64, .28), (.48, "b7_got", X(2) - .06, YY, -60, .20)]), W(sea(2)), wet=sea(3), look="late", face=dict(You=[(0, "confused"), (("s10", "did", 0), "shocked")]), cheat=False, focus="You", fstop=4.5),
    sh(("s11", "The", -.05), "choose", still_((1.98, -.4, 3.0), 14, 9.6, 41, "a choice needs no movement: both ends of the stairs in one picture", up=-.3), dict(You=[(0, "lookup", X(2), YY, -22), (.30, "b7_want", X(2), YY, -20, .45), (1.02, "lookup", X(2), YY, -20, .50)], Bro=bro((.55, "b7_point", .3), pose="bars")), W(sea(2)), wet=sea(3), face=dict(You=[(0, "hopeful"), (("s11", "away", 0), "sad")], Bro="hopeful"), eyes=dict(Bro=[(0, "You")]), focus="You", fstop=16),
    sh(("s11", "But", -.05), "turnaway", push((.25, -4.15, 1.45), (3.00, -.55, 2.62), 37, "from the water up at you: you turn to us and to it", by=.08), dict(You=[(0, "lookup", X(2), YY, 4), (.08, "b7_wind", X(2), YY, -4, .22), (.32, "b7_set", X(2), YY, -165, .46)]), W(sea(2)), wet=sea(3), face=dict(You=[(0, "sad"), (.76, "determined")]), focus="You", fstop=9),
]
