"""Part b1: the scenes fall, climb, slip. Everything in ../shots.py can be used here as it is. New names begin with b1_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
SHOTS = [
    dict(at=0., key="fall", set="ice4", look="iceblue", cam=travel([(0, (-2.5, -4.3, 2.75), (1.05, 0, 2.05), 34), (.25, (-2.7, -4.7, 1.8), (-.45, .1, 1.15), 32), (1, (-2.75, -4.4, 1.35), (-.85, .28, .85), 34)], "we slide down with you and stop hard where your friend sits"),
         act=dict(Y=[(-.40, "sl_a", 2.55, 0, 0), (-.40, "sl_b", .95, 0, 0, .80), (.40, "sl_c", .15, 0, 0, .30), (.70, "snowin", LX, 0, 0, .20), (2.35, "lift", LX, 0, 0, .55)],
                  M=[(-.5, "sitwatch", MX, MY, 0), (1.00, "laughing", MX, MY, 0), (2.20, "comfy", MX, MY, 0, .45)]),
         hold=dict(CR, chunk=[(0, ledge(4)), (.05, CH4, .95, .55, 1.4)]), size=dict(SZ, chunk=[(.1, 1.), (.9, .5)]), hit=[.90], hitk=.8, eyes=dict(M=[(0, "Y")]),
         fx=[AIR, dict(k="shards", t=.06, at=(2.2, 0, 2.3), n=9, k_=.6, col=ICE, v=(-1.6, -.5, 1.6)), dict(k="dust", t=.88, at=(-.1, 0, .05), n=12, col="#ffffff")]),
    dict(at=bar(2), key="climb", set="ice4", look="iceblue", cam=travel([(0, (-1.7, -4.9, 1.5), (.95, 0, 1.75), 33), (1, (-1.0, -4.7, 2.9), (1.95, 0, 2.75), 33)], "you go up and the lamp comes nearer, the camera climbs with you"),
         act=dict(Y=[(-.42, "cl_a", 1.05, 0, 0), *climb(-.10, 1.05, 4, .45)], M=[(-.5, "comfy", MX, MY, 0)]), hold=dict(CR), size=SZ, eyes=dict(Y=[(0, (3.6, .6, 4.7))]), fx=[AIR]),
    dict(at=bar(3), key="slip", set="ice5", look="iceblue", cam=travel([(0, (.75, -3.1, 3.25), (2.45, 0, 2.72), 40), (.25, (.95, -2.8, 3.15), (2.45, 0, 2.66), 42), (.40, (-1.9, -4.2, 2.2), (.55, 0, 1.25), 35), (.50, (-2.6, -4.6, 1.5), (-.85, .1, 1.0), 33), (1, (-2.7, -4.4, 1.35), (-.80, .15, .92), 34)], "near your boot when it goes, then all the way down with you"),
         act=dict(Y=[(-.4, "cl_a", 2.33, 0, 0), (-.05, "reach", 2.42, 0, 0, .40), (.86, "gone", 2.30, 0, 0, .14), (1.01, "sl_b", 1.30, 0, 0, .32), (1.33, "sl_c", .15, 0, 0, .27), (1.60, "snowin", LX, 0, 0, .20)],
                  M=[(-.5, "sitwatch", MX, MY, 0), (1.95, "slapping", MX, MY, 0)]),
         hold=dict(CR, chunk=[(0, ledge(5)), (.90, CH5, 1.10, .6, 1.6)]), size=dict(SZ, chunk=[(.95, 1.), (1.95, .5)]), hit=[.90, 1.80], hitk=.8, eyes=dict(M=[(0, "Y")], Y=[(0, (3.6, .6, 4.7))]),
         fx=[AIR, dict(k="shards", t=.90, at=(2.75, 0, 2.85), n=12, col=ICE, v=(-1.6, -.6, 1.4)), dict(k="dust", t=1.78, at=(-.1, 0, .05), n=14, col="#ffffff")]),
]
