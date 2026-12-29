"""Part r1a: the scenes fall, climb, slip. Everything in ../shots.py can be used here as it is. New names begin with r1a_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
r1a_Y = -.86   # the smooth strip of ice beside the broken places: there he has something to stand on, and his falls stay scars until the drop
r1a_flop = A.POSES.update(r1a_flop=P(hip=(0, 0, .11), lean=1.50, curl=-.1, feet=two((-.80, .16, .03), (-.78, -.20, .03)), toe=(1.4, 1.4), hands=two((.60, .40, .05), (.70, -.30, .05)), nod=.18, yaw=.25))
r1a_thumpa = A.POSES.update(r1a_thumpa=P(hip=(0, 0, .12), lean=1.42, curl=-.3, feet=two((-.80, .15, .03), (-.76, -.18, .03)), toe=(1.4, 1.4), hands=two((.58, .34, .05), (.52, -.32, .48)), nod=-.05, tw=-.12))
r1a_thumpb = A.POSES.update(r1a_thumpb=P(hip=(0, 0, .11), lean=1.48, curl=-.1, feet=two((-.80, .15, .03), (-.76, -.18, .03)), toe=(1.4, 1.4), hands=two((.60, .34, .05), (.66, -.30, .04)), nod=.22, tw=.05))
r1a_look = A.POSES.update(r1a_look=P(hip=(0, 0, .12), lean=1.38, curl=-.4, feet=two((-.80, .15, .03), (-.76, -.18, .03)), toe=(1.4, 1.4), hands=two((.50, .32, .05), (.56, -.28, .05)), nod=-.25, yaw=.9))
r1a_tug = A.POSES.update(r1a_tug=P(hip=on(-.02, .22), lean=1.38, feet=two(on(-.74, .05, .14), on(-.40, .05, -.18)), toe=(1.2, 1.), hands=two(on(.54, .05, .24), on(1.18, .05, -.10)), nod=-.40, tw=-.18))
r1a_low = A.LOW.update({"r1a_flop", "r1a_thumpa", "r1a_thumpb", "r1a_look"})
r1a_free = A.FREE.update({"r1a_tug"})
def r1a_climb(t, x, n, dt): return [(k[0], k[1], k[2], r1a_Y, *k[4:]) for k in climb(t, x, n, dt)]
SHOTS = [
    dict(at=0., key="fall", set="ice4", look="iceblue", cam=travel([(0, (-2.5, -4.3, 2.75), (1.05, 0, 2.05), 34), (.25, (-2.7, -4.7, 1.8), (-.45, .1, 1.15), 32), (1, (-2.75, -4.4, 1.35), (-.85, .28, .85), 34)], "we slide down with you and stop hard where your friend sits"),
         act=dict(Y=[(-.40, "sl_a", 2.55, 0, 0), (-.40, "sl_b", .95, 0, 0, .80), (.40, "sl_c", .15, 0, 0, .30), (.70, "r1a_flop", LX, 0, 0, .20), (1.25, "r1a_thumpa", LX, 0, 0, .28), (1.62, "r1a_thumpb", LX, 0, 0, .10), (2.00, "r1a_look", LX, 0, 0, .50), (2.85, "lift", LX, 0, 0, .60)],
                  M=[(-.5, "sitwatch", MX, MY, 0), (1.00, "laughing", MX, MY, 0), (2.20, "comfy", MX, MY, 0, .45)]),
         hold=dict(CR, chunk=[(0, (1.30, -.95, .40)), (.02, CH4, .92, .35, 1.4)]), size=dict(SZ, chunk=.5), hit=[.90], hitk=.8, eyes=dict(M=[(0, "Y")]),
         fx=[AIR, dict(k="shards", t=.06, at=(2.2, 0, 2.3), n=9, k_=.6, col=ICE, v=(-1.6, -.5, 1.6)), dict(k="dust", t=.88, at=(-.1, 0, .05), n=12, col="#ffffff")]),
    dict(at=bar(2), key="climb", set="ice4", look="iceblue", cam=track("Y", "low beside the ice we feel how steep it is, and the lamp comes nearer", off=(-.75, -4.7, -.75), h=.95, lens=34, lag=.3),
         act=dict(Y=[(-.42, "cl_a", 1.05, r1a_Y, 0), *r1a_climb(-.10, 1.05, 4, .45)], M=[(-.5, "comfy", MX, MY, 0)]), hold=dict(CR), size=SZ, eyes=dict(Y=[(0, (3.6, .6, 4.7))]), fx=[AIR]),
    dict(at=bar(3), key="slip", set="ice5", look="iceblue", cam=travel([(0, (.95, -4.5, 3.35), (2.72, -.40, 3.00), 40), (.25, (1.15, -4.2, 3.30), (2.76, -.40, 2.98), 42), (.40, (-1.9, -4.2, 2.2), (.55, 0, 1.25), 35), (.50, (-2.6, -4.6, 1.5), (-.85, .1, 1.0), 33), (1, (-2.7, -4.4, 1.35), (-.80, .15, .92), 34)], "near your boot when it goes, then all the way down with you"),
         act=dict(Y=[(-.4, "cl_a", 2.33, r1a_Y, 0), (-.05, "reach", 2.42, r1a_Y, 0, .36), (.42, "r1a_tug", 2.47, r1a_Y, 0, .34), (.86, "gone", 2.30, r1a_Y, 0, .14), (1.01, "sl_b", 1.30, -.45, 0, .32), (1.33, "sl_c", .15, -.10, 0, .27), (1.60, "r1a_flop", LX, 0, 0, .20), (2.20, "r1a_thumpa", LX, 0, 0, .30), (2.58, "r1a_thumpb", LX, 0, 0, .10), (3.05, "snowin", LX, 0, 0, .50)],
                  M=[(-.5, "sitwatch", MX, MY, 0), (1.95, "slapping", MX, MY, 0)]),
         hold=dict(CR, chunk=[(0, ledge(5)), (.88, (1.62, -1.38, .22), .02, 0, 0), (.92, CH5, 1.05, .5, 1.6)]), size=dict(SZ, chunk=[(.86, 1.), (.90, .08), (1.02, .5)]), hit=[.90, 1.80], hitk=.8, blur=1, eyes=dict(M=[(0, "Y")], Y=[(0, (3.6, .6, 4.7))]),
         fx=[AIR, dict(k="shards", t=.90, at=(2.75, 0, 2.85), n=12, col=ICE, v=(-1.6, -.6, 1.4)), dict(k="dust", t=1.78, at=(-.1, 0, .05), n=14, col="#ffffff")]),
]
