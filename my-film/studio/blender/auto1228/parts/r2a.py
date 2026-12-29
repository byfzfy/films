"""Part r2a: the scenes fall, climb, slip. Everything in ../shots.py can be used here as it is. New names begin with r2a_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
r2a_X = LX - .14   # he lands a little further from the ice, so the head falls into the snow and not through the slope
r2a_poses = A.POSES.update(
    r2a_sa=P(hip=on(0, .20), lean=.92, yaw=.5, tw=.25, feet=two(on(-.74, .30, .22), on(-.52, .06, -.20)), toe=(.4, 1.1), hands=two(on(.86, .12, .42), on(.30, .34, -.46)), nod=-.35),
    r2a_sb=P(hip=on(0, .30), lean=1.12, yaw=-.6, tw=-.35, feet=two(on(-.46, .42, .24), on(-.82, .10, -.14)), toe=(.2, 1.2), hands=two(on(.34, .46, .40), on(.92, .16, -.30)), nod=.05),
    r2a_sc=P(hip=on(0, .22), lean=.80, yaw=.4, tw=.30, feet=two(on(-.80, .08, .16), on(-.50, .36, -.24)), toe=(1.2, .2), hands=two(on(.98, .20, .22), on(.52, .52, -.42)), nod=-.25),
    r2a_prop=P(hip=(0, 0, .20), lean=.62, curl=-.2, feet=two((-.72, .20, .10), (-.62, -.24, .03)), toe=(1.3, 1.2), hands=two((.34, .34, .30), (.30, -.36, .38)), nod=.25, tw=.2))
r2a_free = A.FREE.update({"r2a_sa", "r2a_sb", "r2a_sc", "r2a_prop"}); r2a_airy = A.AIRY.update({"r2a_sa", "r2a_sb", "r2a_sc", "r2a_prop"}); r2a_low = A.LOW.update({"r2a_prop"})
r2a_down = [(.0, "r1a_flop", r2a_X, 0, 0, .12), (.32, "r1a_thumpa", r2a_X, 0, 0, .28), (.70, "r1a_thumpb", r2a_X, 0, 0, .10)]
SHOTS = [
    dict(at=0., key="fall", set="ice4", look="iceblue", cam=travel([(0, (-2.5, -4.3, 2.75), (1.05, 0, 2.05), 34), (.22, (-2.7, -4.7, 1.8), (-.45, .1, 1.15), 32), (.30, (-2.75, -4.5, 1.42), (-.85, .28, .85), 34), (1, (-2.75, -4.5, 1.42), (-.85, .28, .85), 34)], "we slide down with you and stop hard where your friend sits"),
         act=dict(Y=[(-.40, "r2a_sa", 2.55, r1a_Y, 0), (-.40, "r2a_sb", 1.95, r1a_Y, 0, .30), (-.10, "r2a_sa", 1.42, -.80, 0, .25), (.15, "r2a_sc", .86, -.72, 0, .25), (.40, "r2a_sb", .20, -.40, 0, .28), (.68, "r2a_prop", r2a_X, 0, 0, .16), *[(round(.86 + k[0], 3), *k[1:]) for k in r2a_down], (2.00, "r1a_look", r2a_X, 0, 0, .50), (2.85, "lift", r2a_X, 0, 0, .60)],
                  M=[(-.5, "sitwatch", MX, MY, 0), (1.00, "laughing", MX, MY, 0), (2.20, "comfy", MX, MY, 0, .45)]),
         hold=dict(CR, chunk=[(0, (1.30, -.95, .40)), (.02, CH4, .92, .35, 1.4)]), size=dict(SZ, chunk=.5), hit=[.90], hitk=.8, eyes=dict(M=[(0, "Y")]),
         fx=[AIR, dict(k="shards", t=.06, at=(2.2, 0, 2.3), n=9, k_=.6, col=ICE, v=(-1.6, -.5, 1.6)), dict(k="dust", t=.88, at=(-.1, 0, .05), n=12, col="#ffffff")]),
    dict(at=bar(2), key="climb", set="ice4", look="iceblue", cam=track("Y", "low beside the ice we feel how steep it is, and the lamp comes nearer", off=(-.75, -4.7, -.75), h=.95, lens=34, lag=.3),
         act=dict(Y=[(-.42, "cl_a", 1.05, r1a_Y, 0), *r1a_climb(-.10, 1.05, 4, .45)], M=[(-.5, "comfy", MX, MY, 0)]), hold=dict(CR), size=SZ, eyes=dict(Y=[(0, (3.6, .6, 4.7))]), fx=[AIR]),
    dict(at=bar(3), key="slip", set="ice5", look="iceblue", cam=travel([(0, (.95, -4.5, 3.35), (2.72, -.40, 3.00), 40), (.25, (1.15, -4.2, 3.30), (2.76, -.40, 2.98), 42), (.40, (-1.9, -4.2, 2.2), (.55, 0, 1.25), 35), (.50, (-2.6, -4.6, 1.5), (-.85, .1, 1.0), 33), (1, (-2.7, -4.4, 1.35), (-.80, .15, .92), 34)], "near your boot when it goes, then all the way down with you"),
         act=dict(Y=[(-.4, "cl_a", 2.33, r1a_Y, 0), (-.05, "reach", 2.42, r1a_Y, 0, .36), (.42, "r1a_tug", 2.47, r1a_Y, 0, .34), (.86, "gone", 2.30, r1a_Y, 0, .14), (1.00, "r2a_sa", 1.62, -.84, 0, .20), (1.20, "r2a_sc", .92, -.74, 0, .18), (1.38, "r2a_sb", .20, -.40, 0, .20), (1.58, "r2a_prop", r2a_X, 0, 0, .15), *[(round(1.75 + k[0], 3), *k[1:]) for k in r2a_down], (3.00, "snowin", LX, 0, 0, .55)],
                  M=[(-.5, "comfy", MX, MY, 0), (.30, "sitwatch", MX, MY, 0, .3), (1.10, "comfy", MX, MY, 0, .3), (1.95, "slapping", MX, MY, 0)]),
         hold=dict(CR, chunk=[(0, ledge(5)), (.86, (2.25, 0, .52), .16, .12), (1.02, (.35, .10, .42), .62, .15), (1.64, (-.35, .95, .02, 70), .30, .12, 1)]), size=dict(SZ, chunk=[(.86, 1.), (1.10, .62), (1.60, .5)]), hit=[.90, 1.80], hitk=.8, blur=1, eyes=dict(M=[(0, "Y")], Y=[(0, (3.6, .6, 4.7))]),
         fx=[AIR, dict(k="shards", t=.90, at=(2.75, 0, 2.85), n=12, col=ICE, v=(-1.6, -.6, 1.4)), dict(k="dust", t=1.78, at=(-.1, 0, .05), n=14, col="#ffffff")]),
]
