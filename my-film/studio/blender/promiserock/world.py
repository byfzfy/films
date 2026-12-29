"""World of "In This Town, Every Promise Turns Into A Rock": a street, the brother's room, rocks with the promise written on them, a wheelbarrow. All own designs."""
from places import *
from places import _np
import numpy as np
import more
street("yard"); bedroom("room"); kitchen("kit"); school("race"); hospital("hosp"); more.walkers("yard", 8)
def own(name, g, letters=()):
    """a thing of our own; letters = [(text, size, colour, place)] on its front (+x)"""
    o = g.make("th_" + name); THINGS[name] = o; WHEELS[name] = []; o.location = (0, 0, -50)
    for t, s, c, at in letters: q = words(t, s, c, (0, 0, 0), rot=(0, 0, 0), depth=.006); q.parent = o; q.matrix_basis = TR(at) @ RZ(PI / 2) @ RX(PI / 2)
    return o
def rock_geo(g, r, seed, at=(0, 0, 0), col="#8f8a96", sca=(.8, 1.05, .9), flat=.62):
    """a heavy, slightly angular stone with a flat front for the writing"""
    q = np.random.default_rng(seed); D = q.normal(size=(16, 3)); D /= np.linalg.norm(D, axis=1)[:, None]; H = q.uniform(.74, .88, 16)
    def cut(x, y, z):
        P = np.stack([x, y, z], 1) / r
        for d, h in zip(D, H): k = P @ d; P = P - np.maximum(k - h, 0)[:, None] * d
        P[:, 0] = np.minimum(P[:, 0], flat); P[:, 2] = np.maximum(P[:, 2], -.80); P = P * np.array(sca) * r + np.array(at); return P[:, 0], P[:, 1], P[:, 2]
    n = people.Mesh(); n.ball(r, (0, 0, 0), "#ffffff", nu=56, nv=34); g.add(_np(n.P, n.N, n.F), col, "stone", warp=cut); return r * flat * sca[0]
def rock(name, r, lines=(), size=None, seed=1, col="#8f8a96", ink="#fff6e0"):
    g = Big(); f = rock_geo(g, r, seed, col=col); s = size or r * .34; n = len(lines); own(name, g, [(t, s, ink, (f + .004, 0, (n - 1) / 2 * s * 1.02 - i * s * 1.02 + r * .03)) for i, t in enumerate(lines)])
rock("pay", .40, ("I'LL PAY", "YOU BACK"), .118, 3); rock("gym", .30, ("GYM", "MONDAY"), .13, 5, "#a08f86"); rock("call", .36, ("I'LL", "CALL YOU"), .110, 8, "#86909c"); rock("peb", .27, ("SHARE",), .13, 11, "#9a9486"); rock("clean", .37, ("CLEAN", "MY ROOM"), .100, 14)
def barrow(name, full=True):
    g = Big(); B = g.box
    B((1.25, 1.05, .10), (0, 0, .50), "#c8503c", "metalb", .03); [B((1.35, .08, .42), (0, q * .55, .72), "#d85a44", "metalb", .03, rot=RX(-q * .18)) for q in (-1, 1)]; [B((.08, 1.05, .42), (q * .64, 0, .72), "#d85a44", "metalb", .03) for q in (-1, 1)]
    [g.rod((.55, q * .34, .46), (-1.35, q * .40, .86), .035, "#a8743f", "woodz") for q in (-1, 1)]; [g.rod((-.40, q * .36, .46), (-.48, q * .36, .02), .035, "#4a4450", "metalb") for q in (-1, 1)]; g.add(g_rod(.24, .14, .24, 20), "#2b2d38", "plastic", TR((.80, .07, .24)) @ RX(PI / 2))
    for i, (x, y, z, r) in enumerate(() if not full else (((-.32, -.22, .82, .32), (.30, .20, .84, .34), (-.28, .28, .86, .28), (.32, -.27, .80, .28), (.02, 0, 1.18, .36), (-.38, .05, 1.20, .24), (.30, .06, 1.42, .25), (-.04, -.12, 1.62, .26)))): rock_geo(g, r, 30 + i, (x, y, z), ("#8f8a96", "#a08f86", "#86909c", "#9a9486")[i % 4], flat=.9)
    own(name, g)
rock("big", 1.18, ("I'LL ALWAYS", "BE THERE"), .285, 21, "#8b8794"); rock("help", .30, ("I'LL ALWAYS", "HELP YOU"), .088, 25, "#a08f86")
def fridge(name): g = Big(); B = g.box; B((.80, .90, 1.95), (0, 0, .98), "#e8ecf2", "metalb", .05); B((.03, .86, .04), (.40, 0, 1.30), "#8a93a4", "metalb", .005); [B((.05, .05, h), (.43, -.34, z), "#aeb6c4", "metalb", .015) for h, z in ((.40, 1.58), (.60, .85))]; [B((.02, .16, .20), (.41, y, z), c, "block", .005) for y, z, c in ((.18, 1.62, "#ffd84a"), (-.05, 1.70, "#e2574c"), (.12, .95, "#8ad0ff"))]; own(name, g)
def gate(name): g = Big(); B = g.box; [B((2.2, .30, 3.4), (q * 1.98, 0, 1.7), "#c96f52", "stone", .02) for q in (-1, 1)]; B((6.2, .30, .95), (0, 0, 2.93), "#c96f52", "stone", .02); [B((.14, .40, 2.45), (q * .94, 0, 1.22), "#fff3dc", "wood", .02) for q in (-1, 1)]; B((2.02, .40, .16), (0, 0, 2.50), "#fff3dc", "wood", .02); own(name, g)
def finish(name):
    g = Big(); B = g.box; [B((.16, .16, 3.0), (0, q * 2.0, 1.5), "#e2483c", "woodz", .03) for q in (-1, 1)]; B((.08, 4.2, .62), (0, 0, 2.85), "#fff6e0", "cloth", .02); [B((.09, .21, .10), (.004, -1.99 + .42 * i + .21 * j, 3.10 - .10 * j), "#22232c", "cloth", .002) for i in range(10) for j in range(2)]; own(name, g, [("FINISH", .34, "#22232c", (.05, 0, 2.76))])
def sledge(name): g = Big(); g.rod((0, 0, -.35), (0, 0, .75), .04, "#a8743f", "woodz"); g.box((.24, .50, .26), (0, 0, .80), "#6d6a7c", "metalb", .03); own(name, g)
def baby(name): g = Big(); g.ball(.20, (0, 0, 0), "#fff3dc", "cloth", (.9, 1.5, .95)); g.ball(.125, (.09, .16, .05), "#8a5634", "block"); [g.ball(.016, (.205, .16 + q * .05, .07), "#17131c", "plastic") for q in (-1, 1)]; own(name, g)
fridge("fridge"); gate("gate"); finish("finish"); sledge("sledge"); baby("baby")
barrow("barrow"); barrow("empty", False)
def mess(name, n=9, high=.05, wide=.95):
    """clothes, a pizza box and socks: what he promised to put away"""
    g = Big(); q = np.random.default_rng(4)
    for i in range(n): c = ("#e2574c", "#3f8fd0", "#ffd84a", "#6fbf6a", "#8f6fe0", "#f4f1ea", "#e78a3c", "#3fa8a0", "#5d4a8a")[i % 9]; a = q.uniform(0, 6.3); d = q.uniform(.25, 1.) * wide * (1 - .75 * i / n if n > 12 else 1); g.box((q.uniform(.3, .5), q.uniform(.22, .4), q.uniform(.07, .16)), (d * math.cos(a), d * .8 * math.sin(a), .07 + (high * i if n > 12 else .05 * (i % 3))), c, "cloth", .04, rz=q.uniform(0, 3), n=2)
    g.box((.52, .52, .06), (.55, -.45, .05), "#d8a468", "block", .01, rz=.4); g.box((.50, .06, .50), (.62, -.18, .27), "#d8a468", "block", .01, rz=.4); own(name, g)
mess("mess"); mess("heap", 46, .034, 1.35)
CAST = dict(
    Bo=(dict(skin="#c98a5e", hair="side", hairc="#3a261c", top="#3f8fd0", trim="#ffffff", pants="#4a4450", wear=["stripe"]), 11),
    Mia=(dict(skin="#f0c39c", hair="bob", hairc="#7a3420", top="#e78a3c", trim="#fff3dc", pants="#39505e", wear=["pocket"]), 5),
    Kid=(dict(skin="#8a5634", hair="braids", hairc="#1f1718", top="#f0b429", trim="#e2483c", pants="#39405e", wear=["hoodie"]), 7),
    Ben=(dict(skin="#8a5634", hair="messy", hairc="#1f1718", top="#6fbf6a", trim="#fff3dc", pants="#5d4a8a", wear=["stripes"]), 13),
    May=(dict(skin="#f3cba6", hair="grey", hairc="#d9d4d0", top="#33384a", trim="#ffd24a", pants="#33384a", wear=["suit", "beard"]), 17))
CAST.update(
    Dad=(dict(skin="#8a5634", hair="crop", hairc="#1f1718", top="#e8dcc0", trim="#c9694a", pants="#7d5a3a", wear=["overalls", "beard"]), 19),
    Ga=(dict(skin="#f0c39c", hair="buns", hairc="#e4e0dc", top="#8f6fe0", trim="#ffffff", pants="#4a4450", wear=["glasses", "stripe"]), 23), Gb=(dict(skin="#c98a5e", hair="bob", hairc="#cfcac6", top="#3fa8a0", trim="#ffffff", pants="#5d4a8a", wear=["glasses", "scarf"]), 29))
LOOKS = dict(night=ALL["night"], day=ALL["day"], gold=ALL["gold"], room_day=ALL["room_day"])
