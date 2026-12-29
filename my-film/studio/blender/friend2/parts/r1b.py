"""Part r1b: the scenes land, heads. Everything in ../shots.py can be used here as it is. New names begin with r1b_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
SHOTS = [
    sh(T["land"], "land", "ledge", hold((.30, -3.65, .50), (-.10, -.40, .74), 38, "the blow and then nothing moves"),
       dict(G=[(0, "b4_touch", *b4_G), (.01, "g_squat", *b4_G, .26), (.27, "b4_low", *b4_G, .13), (.42, "b4_alive", *b4_G, .32)]), cling={"G": [(.29, 9., "L", b4_PALM)]}, eyes={"G": [(0, "camera"), (.50, b4_NEARLAMP)]}, piece=[(0, (1.1, .9, .6)), (.10, (1.1, .7, .5)), (.36, (1., -.1, .24))], hold={"beacon": [(0, LAMPAT), (.03, add(LAMPAT, (0, 0, .035)), .05), (.08, LAMPAT, .08)]}, lit=LIT, lampsnow=1.,
       mouth={"G": [(0, (-.6, 1.2)), (.14, (-.7, .12)), (.34, (-.6, .12)), (.52, (-.4, .55)), (.85, (-.1, .18))]}, fingers=[F("G", "R")], hit=[.03], hitk=1.6,
       fx=[SNSOFT, dict(PUFF(0., (.10, -.14, 0), 1.9, 22), a=.55), dict(PUFF(0., (.74, -.40, 0), 1.3, 14), a=.55, dur=1.1), dict(PUFF(0., (-.34, -.66, 0), .8, 9), a=.34, dur=.8), dict(PUFF(.27, (.62, -1.0, 0), .5, 7), a=.34, dur=.7)]),
    sh(T["heads"], "heads", "ledge", hold((-.60, -6.0, -.35), (-.20, -.35, 3.08), 54, "over his shoulder up to the two who are safe"),
       dict(G=[(0, "b5_up", -1.01, -.44, -12), (.01, "b5_breath", *GOLDL, 85, .72), (.80, "b5_sink", *GOLDL, 25, .34)],
            R=[(0, "b5_rlow", -.56, .48, -90), (.02, "b5_rsee", -.56, .34, -90, .24), (.36, "b5_rwave", -.56, .34, -90, .20), (.60, "b5_rwave2", -.56, .34, -90, .18), (.82, "b5_rwave", -.56, .34, -90, .18), (1.02, "b5_rwave2", -.56, .34, -90, .18)],
            P=[(0, "b5_plow", .46, .54, -90), (.14, "b5_psee", .46, .40, -90, .30), (.68, "b5_pease", .46, .40, -90, .34)]), z={"R": [(0, EDGE_Z)], "P": [(0, EDGE_Z)]}, piece=[(0, (.9, -.5, 0))], hold=ONFLOOR, lit=LIT, lampsnow=.8,
       mouth={"R": [(0, (-.4, .5)), (.35, (.2, 1.2)), (.70, (.5, .7)), (.95, (.4, 1.2))], "P": [(0, (-.5, .3)), (.65, (-.3, .3)), (1.0, (.6, .1))]}, fingers=[F("G", "R")], fx=[SN, b5_DUST(-.5, (.5, -.7, 3.0), 6., 14, .07, 2.2), b5_DUST(-.4, (-.4, -.9, 2.0), 5., 12, .06, 2.0)], fstop=11.),
]
