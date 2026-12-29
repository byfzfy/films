"""Part b4: the scenes land, up, break. Everything in ../shots.py can be used here as it is. New names begin with b4_ . See studio/tools/parts.py."""
import motion
from storykit import P, PO, sym
from cinema import *
b4_FEET = two((.06, .20, 0), (.02, -.20, 0))                 # the same two footprints from the contact to the end of "up"
b4_EL = [(-.3, .9, .1), (-.4, .8, -.3)]
b4_G = (.10, -.62, -90)
b4_PALM = there(b4_G, (.34, .35, .125))                      # his left palm in the snow: outside the left boot, nearer to us
b4_NEARLAMP = (-.66, -1.42, .42)                             # he looks at the lamp, but the face stays on our side
POSES = dict(
    b4_touch=P(hip=(-.04, 0, .80), lean=.18, hands=two((.12, .33, 1.60), (.20, -.33, 1.52)), feet=b4_FEET, nod=.0, **FEAR),
    b4_low=P(hip=(-.15, 0, .33), lean=.94, curl=.7, hands=two((.34, .35, .125), (.27, -.31, .43)), feet=b4_FEET, nod=-.95, el=b4_EL, brow=.9, wide=.32),
    b4_alive=P(hip=(-.14, 0, .37), lean=.84, curl=.5, hands=two((.34, .35, .125), (.28, -.31, .51)), feet=b4_FEET, nod=-1.15, el=b4_EL, brow=.8, wide=1.25),
    b4_alarm=P(hip=(-.13, 0, .45), lean=.34, curl=.1, hands=two((.36, .27, .64), (.30, -.31, .58)), feet=b4_FEET, nod=-.95, el=[(-.6, .45, -.5), (-.4, .8, -.3)], brow=1.25, wide=1.35))
SHOTS = [
    sh(T["land"], "land", "ledge", hold((.30, -3.65, .50), (-.10, -.40, .74), 38, "the blow and then nothing moves"),
       dict(G=[(0, "b4_touch", *b4_G), (.01, "g_squat", *b4_G, .19), (.20, "b4_low", *b4_G, .14), (.37, "b4_alive", *b4_G, .34)]), cling={"G": [(.25, 9., "L", b4_PALM)]}, eyes={"G": [(0, "camera"), (.50, b4_NEARLAMP)]}, piece=[(0, (1.1, .9, .6)), (.10, (1.1, .7, .5)), (.36, (1., -.1, .24))], hold={"beacon": [(0, LAMPAT), (.03, add(LAMPAT, (0, 0, .035)), .05), (.08, LAMPAT, .08)]}, lit=LIT, lampsnow=1.,
       mouth={"G": [(0, (-.6, 1.2)), (.14, (-.7, .12)), (.34, (-.6, .12)), (.52, (-.4, .55)), (.85, (-.1, .18))]}, fingers=[F("G", "R")], hit=[.03], hitk=1.6,
       fx=[SNSOFT, dict(PUFF(0., (.10, -.14, 0), 1.9, 22), a=.55), dict(PUFF(0., (.74, -.40, 0), 1.3, 14), a=.55, dur=1.1), dict(PUFF(0., (-.34, -.66, 0), .8, 9), a=.34, dur=.8), dict(PUFF(.22, (.62, -1.0, 0), .5, 7), a=.34, dur=.7)]),
    sh(T["up"], "up", "ledge", hold((.42, -1.95, 2.35), (.03, -.62, .74), 35, "his face between the lamp and what comes from above"),
       dict(G=[(0, "b4_alive", *b4_G), (.05, "b4_alarm", *b4_G, .30)]), cling={"G": [(-1., .10, "L", b4_PALM)]}, eyes={"G": [(0, (-.70, -1.60, 1.5)), (.05, (.10, -1.7, 5.))]}, piece=[(0, (1., -.1, .24))], hold=ONFLOOR, lit={"beacon": 1.5}, lampsnow=1.,
       mouth={"G": [(0, (-.1, .18)), (.12, (-.3, .2)), (.32, (-.6, .95))]}, fingers=[F("G", "R")], shake=[.02],
       fx=[SNSOFT, dict(k="grit", t=-.15, at=(.05, -.62, 2.0), n=16, wide=.6, dur=.6, size=.5), dict(PUFF(.14, (.45, -1.0, 0), .7, 7), a=.30, dur=.8)]),
    sh(T["break_"], "break", "cliff", hold((-3.9, -7.4, 4.3), (2.35, .66, 1.35), 34, "the rock goes exactly where the rope hung"),
       dict(B=[(0, "b_rise", -.14, .36, -70), (.03, "b_back", .0, .78, -45, .38)], R=[(0, "r_pull1", *RR), (.03, "r_seat", *RR, .32)], P=[(0, "p_pull1", *PR), (.08, "p_seat", *PR, .36)]), eyes={"B": [(0, (1.8, -.4, 1.6))], "R": [(.12, (2.0, -.4, 1.8))], "P": [(.18, (2.0, -.4, 1.8))]}, rocktime=.18, strands=[(-3., 0)], letgo=.07, crack=1., sink=.045, knife=(.3, .2, -1, 1, 0, 0),
       mouth={"R": (-.6, 1.3), "P": (-.6, .7), "B": (0, 0)}, fingers=[F("B", "R", "knife")], hit=[.04], hitk=1.3, look="galefar",
       fx=[SNFAR, dict(PUFF(0., (2.0, -.6, .1), 3.6, 18), a=.34), dict(k="grit", t=-.2, at=(2.2, -.45, .1), n=40, wide=1.3, dur=.6, size=2.6), dict(k="shards", t=-.04, at=(2.1, -.55, .15), n=16, size=2., v=(-.3, -1.6, 1.8), floor=-8., col="#66738c"), dict(PUFF(.30, (5.0, .45, 0), 1.2, 7), a=.20), dict(PUFF(.36, (6.1, .8, 0), 1.3, 7), a=.20)], fstop=14.),
]
