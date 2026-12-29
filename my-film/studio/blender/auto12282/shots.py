"""Shot list of "The 10-Grip Wall" (22.908 s). Plan: src/films/auto12282/PLAN.md. First version written by a program from local.json (local AI on this PC)."""
import math
from cinema import hold, push, pull, travel, track, orbit, crane
from storykit import PO
from stick_beats import *
import stick_acts as A
P, Q, sym, two = A.P, A.Q, A.sym, A.two
FINISH = "toon"
CAST = dict(B=dict(trait="Persistence", name="CLIMBER", col="#8fdcff"), R=dict(trait="Discipline", name="COUNTER", col="#ffcf2e"))
VOICE, EVENTS, SIZE = {}, [], {}
LENGTH = 22.908
HEAD = 0.1; GAP = dict(s2=3.212, s3=0.42, s4=0.632, s5=1.714)
HUD = [dict(k="count", label="SCENE", keys=[(0, 1), (("s1", 0), 1), (("s2", 2.43), 2), (("s3", 3.812), 3), (("s4", 2.764), 4), (("s5", 4.195), 5), (("s6", 4.195), 6)], t0=0, t1=LENGTH)]
GROUND = {   # height under the feet
    "ownempty": lambda x, y=0.: max([0.] + [h for a, b, c, d, h in ((-0.8, 0.8, -0.5, 4.5, 0.15), (-0.125, 0.125, 3.375, 3.625, 0.25),) if a <= x <= b and c <= y <= d]),
}
def poses(): pass
SHOTS = [
    dict(at=0, key="s1", set="ownempty", look="cold", cam=pull((-1.15, -4.977, 1.2), (-1.15, 0.9, 1.2), 35, "pull back to hold the slip, revealing the wall's scale", to=((-0.6, -5.228, 1.07), (-0.6, 2.55, 1.07), 35)),
         act=dict(B=[(-0.5, "slipping", -2.3, 1.8, 0), (0.24, "dance", -2.3, 1.8, 0, 4.772)],
                  R=[(-0.5, "stand", 0, 0, 0), (0.6, "stand", 1.1, 3.3, 0, 4.412)]),
         hold={"wall": [(0, ("B", "both"))]}, size={"wall": 0.15},
         eyes=dict(R=[(0, "B")]),
         hit=[0.24], hitk=.6),
    dict(at=5.012, key="s2", set="ownempty", look="cold", cam=hold((-0.237, 0.985, 1.02), (1.1, 3.3, 0.92), 35, "Hold on R isolates the wall and the count. Tilt down reveals the chalk marks as the physical anchor, pulling focus from the climber's struggle to the counter's discipline. Camera tracks R who is in the scene."),
         act=dict(R=[(-0.5, "stand", 1.1, 3.3, 0), (0.16, "pushhard", 0.5, 3.2, 0, 1.1)],
                  B=[(-0.5, "dance", 0, 2.1, 0), (1.32, "straining", 0, 2.1, 0, 0), (1.76, "slipping", 0, 2.1, 0, 0)]),
         hold={"wall": [(-0.5, ("R", "both")), (0.16, ("R", "both")), (1.32, ("R", "both"))], "lamp": [(-0.5, ("R", "both"))]}, size={"lamp": 0},
         eyes=dict(B=[(-0.5, "R"), (1.32, "R")]),
         fx=[dict(k="dust", t=1.32, at=(0.5, 3.2, 1))]),
    dict(at=7.542, key="s3", set="ownempty", look="cold", cam=hold((0.1, 0.331, 1.07), (0.1, 2.775, 1.07), 32, "static frame isolates the struggle, then pulls back as the shared solution locks in."),
         act=dict(B=[(-0.5, "slipping", 0, 2.1, 90), (0, "pushhard", 0, 2.35, 90, 0.44), (0.1, "slump", 0, 1.7, 90, 0.44), (0.54, "lookdown", 0, 1.7, 90, 0.22), (0.76, "lookup", 0, 1.7, 90, 0.74), (1.5, "push", 0, 1.85, 90, 0.34), (1.84, "tiredstand", 0, 1.7, 90, 0.44), (2.28, "pull", 0, 1.7, 90, 1.132)],
                  R=[(-0.5, "pace", 0.5, 3.2, 90), (0, "stand", 0.2, 3.2, 90, 0.54), (0.54, "pushhard", 0.1, 3.3, 90, 0.22), (0.76, "lean", 0.05, 3.4, 90, 0.74), (1.5, "leanwall", 0, 3.5, 90, 0.34), (1.84, "leanwall", 0, 3.5, 90, 1.572)]),
         gait=dict(B="run"),
         hold={"wall": [(-0.5, ("B", "L")), (-0.34, ("B", "L")), (0.54, ("R", "L")), (0.76, ("R", "R")), (2.28, ("B", "L"))]},
         eyes=dict(B=[(0.54, "R"), (0.76, "R"), (1.5, "R")], R=[(-0.5, "B")]),
         hit=[-0.34, 0.1], hitk=.6),
    dict(at=11.454, key="s4", set="ownempty", look="cold", cam=hold((-0.904, 0.062, 1.45), (0, 2, 1.15), 28, "No repeat of previous pull. Hold holds still for the turn."),
         act=dict(B=[(-0.5, "pull", 0, 1.7, 0), (0, "tiredstand", 0, 1.7, 0, 1), (1, "stand", 0, 1.7, 0, 0.5)],
                  R=[(-0.5, "stand", 0, 3.5, 180), (0, "leanwall", 0, 2, 180, 0.3), (0, "fidget", 0, 2, 180, 1), (1, "leanwall", 0, 2, 180, 0.5)]),
         hold={"wall": [(0, ("R", "both"))]}, size={"wall": 1.6},
         eyes=dict(B=[(-0.5, "R"), (0, "R")], R=[(-0.5, "B")]),
         hit=[0.42], hitk=.6),
    dict(at=14.318, key="s5", set="ownempty", look="cold", cam=pull((-0.05, -0.212, 1.07), (-0.05, 2, 1.07), 28, "the grip becomes the anchor, then the frame widens to show the lift", to=((-0.05, -1.228, 1.25), (-0.05, 2.35, 1.25), 28)),
         act=dict(B=[(-0.5, "pulling", 0.2, 2, 0), (0.16, "regrab", 0.2, 2, 0, 0.3), (0.36, "pulling", 0.2, 2.1, 0, 0.4), (0.54, "pullup", 0.2, 2.2, 0, 0.6), (0.74, "headdown", 0.2, 2.3, 0, 0.3), (0.9, "pulling", 0.2, 2.4, 0, 0.5), (1.12, "land", 0.2, 2.5, 0, 0.5), (1.96, "lookdown", 0.2, 2.6, 0, 0.4), (2.18, "pulluptired", 0.2, 2.7, 0, 0.3)],
                  R=[(-0.5, "leanwall", -0.3, 2, 0), (0.16, "pulling", -0.3, 2, 0, 0.4), (0.36, "headdown", -0.3, 2, 0, 0.3), (0.54, "pulling", -0.3, 2, 0, 0.5), (0.74, "chestout", -0.3, 2, 0, 0.4), (0.9, "tired", -0.3, 2, 0, 0.5), (1.12, "stand", -0.3, 2, 0, 0.5), (1.96, "lookdown", -0.3, 2, 0, 0.4), (2.18, "pulluptired", -0.3, 2, 0, 0.3)]),
         hold={"wall": [(-0.5, ("B", "both")), (0.16, ("B", "both")), (0.36, ("B", "both")), (0.54, ("B", "both")), (0.74, ("B", "both")), (0.9, ("B", "both"))]}, size={"wall": 0.28},
         hit=[0.16, 0.36], hitk=.6,
         fx=[dict(k="dust", t=0, at=(0, 2, 0))]),
    dict(at=18.613, key="s6", set="ownempty", look="cold", cam=hold((0.667, -3.138, 1.27), (0, 0, 1.07), 42, "shows who is here"),
         act=dict(B=[(-0.5, "breathe", 0, 0, 0)])),
]
import stick_body; stick_body.on(globals())
