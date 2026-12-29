"""Part r3a: the scenes fall, slip, look. Everything in ../shots.py can be used here as it is. New names begin with r3a_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
r3a_poses = A.POSES.update(   # on his belly, feet first, both arms trailing uphill beside the head: no hand behind the back, no hand in the ice
    r3a_sa=P(hip=on(0, .20), lean=.98, yaw=.3, tw=.12, feet=two(on(-.74, .28, .20), on(-.56, .10, -.18)), toe=(.4, 1.1), hands=two(on(.94, .22, .30), on(.74, .30, -.34)), nod=-.30),
    r3a_sb=P(hip=on(0, .26), lean=1.06, yaw=-.3, tw=-.14, feet=two(on(-.54, .34, .22), on(-.80, .12, -.16)), toe=(.2, 1.2), hands=two(on(.76, .38, .34), on(.96, .24, -.30)), nod=-.05),
    r3a_sc=P(hip=on(0, .21), lean=.92, yaw=.2, tw=.10, feet=two(on(-.80, .10, .16), on(-.56, .32, -.20)), toe=(1.2, .2), hands=two(on(.98, .26, .26), on(.82, .40, -.36)), nod=-.22),
    r3a_half=P(hip=(-.04, 0, .52), lean=.40, feet=two((.24, .10, 0), (-.48, -.12, .03)), toe=(0, 1.2), hands=two((.26, .16, .54), (.56, -.12, .88)), nod=-.55))
r3a_free = A.FREE.update({"r3a_sa", "r3a_sb", "r3a_sc"}); r3a_airy = A.AIRY.update({"r3a_sa", "r3a_sb", "r3a_sc"}); r3a_low = A.LOW.update({"r3a_half"})
SHOTS = [
    dict(at=0., key="fall", set="ice4", look="iceblue", cam=travel([(0, (-2.5, -4.3, 2.75), (1.05, 0, 2.05), 34), (.22, (-2.7, -4.7, 1.8), (-.45, .1, 1.15), 32), (.30, (-2.75, -4.5, 1.42), (-.85, .28, .85), 34), (1, (-2.75, -4.5, 1.42), (-.85, .28, .85), 34)], "we slide down with you and stop hard where your friend sits"),
         act=dict(Y=[(-.40, "r3a_sa", 2.55, r1a_Y, 0), (-.40, "r3a_sb", 1.95, r1a_Y, 0, .30), (-.10, "r3a_sa", 1.42, -.80, 0, .25), (.15, "r3a_sc", .86, -.72, 0, .25), (.40, "r3a_sb", .20, -.40, 0, .28), (.68, "r2a_prop", r2a_X, 0, 0, .16), *[(round(.86 + k[0], 3), *k[1:]) for k in r2a_down], (2.00, "r1a_look", r2a_X, 0, 0, .50), (2.85, "lift", r2a_X, 0, 0, .60)],
                  M=[(-.5, "sitwatch", MX, MY, 0), (1.00, "laughing", MX, MY, 0), (2.20, "comfy", MX, MY, 0, .45)]),
         hold=dict(CR, chunk=[(0, (.95, -1.30, .30)), (.02, (-.16, -1.40, .04), .40, .10, .3), (.42, (-.36, -1.90, .03, 20), .20, .10, .2), (.62, CH4, .30, .05)]), size=dict(SZ, chunk=.5), hit=[.90], hitk=.8, eyes=dict(M=[(0, "Y")]),
         fx=[AIR, dict(k="shards", t=.06, at=(2.2, 0, 2.3), n=9, k_=.6, col=ICE, v=(-1.6, -.5, 1.6)), dict(k="dust", t=.88, at=(-.1, 0, .05), n=12, col="#ffffff")]),
    dict(at=bar(3), key="slip", set="ice5", look="iceblue", cam=travel([(0, (.95, -4.5, 3.35), (2.72, -.40, 3.00), 40), (.25, (1.15, -4.2, 3.30), (2.76, -.40, 2.98), 42), (.40, (-1.9, -4.2, 2.2), (.55, 0, 1.25), 35), (.50, (-2.6, -4.6, 1.5), (-.85, .1, 1.0), 33), (1, (-2.7, -4.4, 1.35), (-.80, .15, .92), 34)], "near your boot when it goes, then all the way down with you"),
         act=dict(Y=[(-.4, "cl_a", 2.33, r1a_Y, 0), (-.05, "reach", 2.42, r1a_Y, 0, .36), (.42, "r1a_tug", 2.47, r1a_Y, 0, .34), (.86, "gone", 2.30, r1a_Y, 0, .14), (.98, "r3a_sa", 1.62, -.84, 0, .19), (1.17, "r3a_sc", .92, -.72, 0, .18), (1.33, "r3a_sb", .16, -.40, 0, .19), (1.50, "r2a_prop", r2a_X, 0, 0, .25), *[(round(1.75 + k[0], 3), *k[1:]) for k in r2a_down], (3.00, "snowin", LX, 0, 0, .55)],
                  M=[(-.5, "sitwatch", MX, MY, 0), (1.10, "comfy", MX, MY, 0, .3), (1.95, "slapping", MX, MY, 0)]),
         hold=dict(CR, chunk=[(0, ledge(5)), (.86, (2.25, 0, .52), .16, .12), (1.02, (.35, .10, .42), .62, .15), (1.64, (-.35, .95, .02, 70), .30, .12, 1)]), size=dict(SZ, chunk=[(.86, 1.), (1.10, .62), (1.60, .5)]), hit=[.90, 1.80], hitk=.8, blur=1, eyes=dict(M=[(0, "Y")], Y=[(0, (3.6, .6, 4.7))]),
         fx=[AIR, dict(k="shards", t=.90, at=(2.75, 0, 2.85), n=12, col=ICE, v=(-1.6, -.6, 1.4)), dict(k="dust", t=1.78, at=(-.1, 0, .05), n=14, col="#ffffff")]),
    dict(at=bar(5), key="look", set="ice5", look="iceblue", cam=travel([(0, (-.10, -3.9, .95), (-.95, .20, .74), 38), (.30, (-.10, -3.9, .95), (-.95, .20, .74), 38), (.60, (-2.35, -3.9, 1.75), (.42, .05, 1.16), 38), (1, (-2.35, -3.9, 1.75), (.42, .05, 1.16), 38)], "he laughs behind you, then only you and the edge are left"),
         act=dict(Y=[(-.5, "snowin", LX, 0, 0), (.85, "lift", LX, 0, 0, .50), (1.50, "r1b_fours", -.80, 0, 0, .50), (2.12, "r1b_half", -.58, 0, 0, .55), (2.75, "r3a_half", -.58, 0, 0, .70)], M=[(-.5, "slapping", MX, MY, 0), (.62, "laughing", MX, MY, 0, .3), (1.75, "comfy", MX, MY, 0, .5)]),
         hold=dict(CR, chunk=[(0, r2b_C)]), size=SZ5, eyes=dict(Y=[(0, (3.6, .6, 4.7)), (1.0, (.60, 0, .60))]), fx=[AIR]),
]
