"""One-minute cut of the shadow story.  BLANK=blank60.  Same shots as shots.py where they fit, re-timed to the new lines, plus a new opening.
Formula: the fist is already coming down on frame 0, line 3 plants one question (your sister, your shadow) and the last line answers it."""
import copy
from shots import SHOTS as OLD, poses, H, sh, A
HEAD, TAIL = .1, .75
K = {s["key"]: s for s in OLD}
def use(src, at, **k): s = copy.deepcopy(K[src]); s["at"] = at; s.update(k); return s
GAP = dict(n04=.14, z1=.35, z2=.4, y06=.3, n21=.3, n22=.3, x10=.75, n28=.25, n29=.5, x14=.35, n31=.35, x18=1.15, n41=.3, z5=2.2)
SHOTS = [
 # the fist is in the air on frame 0, lands at .3 s, and the second one comes at 1.2 s
 sh(0, "open", "plaza", "day", [((.1, -5.5, .8), (.05, .4, 1.86), 38), ((.0, -4.7, .72), (.0, .4, 1.78), 38)], dict(Y=[(-.3, "ready", .1, -.4, -90), (.12, "dodgel", .5, -.4, -90, .16), (.72, "ready", .1, -.4, -90, .24), (1.08, "dodger", -.42, -.4, -90, .16)], SM=[(-.5, "fistup", -.1, 1.6, -90), (.14, "smash", -.35, 1.2, -90, .15), (.6, "fistup", .1, 1.5, -90, .3), (1.1, "smashl", .45, 1.2, -90, .15)]), scale=dict(SM=1.62), hit=[.28, 1.24], shard=[(.28, -.3, -.5, 1.1), (1.24, .35, -.5, 1.0)], raw=1),
 use("none", ("n04", None, A)),
 # the plant: brother and sister at the gate, and the gate that comes down between them
 use("firenight", ("z1", None, A)),
 use("gatefalls", ("z1", "little", -.3), act=dict(Yk=[(0, "pull", -.95, .0, 0), (.42, "shock", -.75, .0, 0, .25)], Gk=[(0, "pull", -.1, .05, 180), (.02, "away", .65, .05, 180, .55)]), bars=[(.14, 2.9), (.4, 0)], hit=[.4], shard=[(.4, 0, -.6, .4)]),
 use("stand", ("z2", None, -.1)),
 sh(("z2", "you", -.4), "forher", "plaza", "day", [((.25, -4.9, 1.0), (.05, .4, 1.5), 41), ((.1, -4.1, .95), (.05, .4, 1.5), 42)], dict(Y=[(0, "stare", -1.3, -.1, -20), (.02, "stare", -.12, -.1, -40, .5), (.55, "guard", -.12, -.1, -82, .2), (1.2, "firm", -.12, -.1, -75, .3)], G=[(0, "tiny", .52, .4, -100)], SM=[(0, "loom2", -.3, 2.5, -90), (.7, "loom", -.3, 2.5, -90, .5)]), scale=dict(SM=2.35)),
 use("clock", ("y06", None, A), key="clock60", clock=[(0, 60), (1.6, 58)]),
 sh(("y06", "every", -.35), "noonrule", "plaza", "day", [((.1, -5.4, 3.7), (0, .4, .6), 43), ((.05, -4.9, 3.5), (0, .4, .6), 44)], dict(K1=[(0, "stare", -.72, .3, -75), (.9, "look", -.72, .3, -75, .4)], K3=[(0, "stare", .72, .35, -105), (1.0, "look", .72, .35, -105, .4)]), sl=[(0, 1.7), (.25, 1.7), (1.7, .02)], clock=[(0, 40), (2, 24)]),
 use("left", ("n21", None, -.05)), use("right", ("n21", "right", -.05)), use("down", ("n21", "down", -.05)),
 use("bell", ("n22", None, -.2)), use("shrink", ("n23", None, A)),
 use("night", ("x10", None, -.15)),
 use("enormous", ("x10", "at", -.3)),
 use("itswings", ("n28", None, A)), use("eyes", ("n28", "close", -.35)), use("nothing", ("n29", None, -.35)),
 use("small", ("x14", None, A)), use("boy", ("x14", "shadow", -.3)), use("yourhair", ("x14", "with", -.25)),
 use("follow", ("n31", None, -.2)), use("two", ("n31", "has", -.4)),
 use("again", ("x18", None, -1.15)), use("setlamp", ("x18", None, A)),
 use("grow", ("n41", None, A)), use("giantface", ("n41", ">", .1)), use("tiny", ("n41", ">", 1.1)),
 # the last line is the twist, over the pictures it explains, and then it stops
 use("letsgo", ("z5", None, -.3)), use("under", ("z5", "sent", -.5)), use("stood", ("z5", "protect", .02)),
]
SFX = [("open", .28, "fx/stone2.wav", .5), ("open", 1.24, "fx/stone3.wav", .42), ("gatefalls", .4, "fx/stone0.wav", .45), ("gatefalls", .4, "fx/chain1.wav", .3), ("stand", .6, "sfx/rumble.wav", .22), ("clock60", .3, "fx/tick0.wav", .3), ("clock60", 1.0, "fx/tick1.wav", .3), ("left", .16, "fx/stone2.wav", .4), ("right", .16, "fx/stone3.wav", .4), ("down", .1, "fx/move1.wav", .35),
 ("bell", 1.05, "life/bell-noon.wav", .5), ("shrink", 1.7, "fx/fall2.wav", .16), ("enormous", .1, "sfx/rumble.wav", .25), ("itswings", .4, "fx/move3.wav", .4), ("setlamp", .8, "fx/kick1.wav", .2), ("grow", .4, "fx/swell.wav", .35), ("tiny", .2, "fx/fall3.wav", .14), ("under", .1, "fx/warm.wav", .25)]
