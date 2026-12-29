"""Shot list of "He Counted Your Falls. He Missed This." (19.798 s). Plan: src/films/zzlocal1/PLAN.md. First version written by a program from local.json (local AI on this PC)."""
import math
from cinema import hold, push, pull, travel, track, orbit, crane
from storykit import PO
from stick_beats import *
import stick_acts as A
P, Q, sym, two = A.P, A.Q, A.sym, A.two
FINISH = "toon"
CAST = dict(Y=dict(trait="You", name="YOU", col="#4a9bf0"), M=dict(trait="Motivation", name="FRIEND"))
VOICE, EVENTS, SIZE = {}, [], {}
LENGTH = 19.798
HEAD = 0.1; GAP = dict(s2=1.54, s3=0.51, s4=5.598)
HUD = [dict(k="count", label="FALLS", keys=[(0, 4), (("climb", 2), 5)], t0=0, t1=LENGTH)]
GROUND = {   # height under the feet
    "wall": lambda x, y=0.: max([0.] + [h for a, b, c, d, h in ((1.325, 1.875, -0.6, 1, 0.3), (1.875, 2.425, -0.6, 1, 0.6), (2.425, 2.975, -0.6, 1, 0.9), (2.975, 3.525, -0.6, 1, 1.2), (3.525, 4.075, -0.6, 1, 1.5),) if a <= x <= b and c <= y <= d]),
}
def poses(): pass
SHOTS = [
    dict(at=0, key="fall", set="wall", look="night", cam=push((1.797, -6.548, 1.22), (-0.025, 0.25, 0.92), 40, "we stay with him now", to=((0.852, -4.798, 1.4), (-0.5, 0.25, 1.2), 40)),
         act=dict(Y=[(-0.5, "trip", 0.3, 0, 0), (1.6, "getup", 0.3, 0, 0, 0.3), (3.4, "tiredstand", 0.3, 0, 0, 0.4)],
                  M=[(-0.5, "showoff", -1.3, 0.5, 0)]),
         eyes=dict(M=[(0, "Y")]),
         hit=[0.9], hitk=.6,
         fx=[dict(k="dust", t=0.9, at=(0.6, 0, 0))]),
    dict(at=4.5, key="climb", set="wall", look="night", cam=track("Y", "we stay with him now", off=(0.791, -2.951, 0.3), h=0.92, lens=40),
         act=dict(Y=[(-0.5, "ready", -1, 0, 0), (0.4, "lookingup", 1, 0, 0, 1)]),
         gait=dict(Y="run"),
         hold={"key": [(0, ("Y", "R")), (2, (1.2, -0.4, 0.05), 0.4, 0.4)]}, size={"key": 2}),
    dict(at=8.1, key="look", set="wall", look="night", cam=travel([(0, (1.791, -2.951, 1.22), (1, 0, 0.92), 40), (1, (-0.748, -4.803, 1.3), (1, 0, 1.1), 40)], "we stay with him now"),
         act=dict(Y=[(-0.5, "hunched", 1, 0, 0), (1.4, "lookingup", 1, 0, 0, 0.5)]),
         hold={"key": [(0, (1.2, -0.4, 0.05))]}, size={"key": 2},
         eyes=dict(Y=[(1.4, (1.2, -0.4, 0.05))])),
    dict(at=12.599, key="steps", set="wall", look="night", cam=travel([(0, (2.323, -4.937, 1.4), (1, 0, 1.1), 40), (1, (5.123, -4.937, 2.8), (3.8, 0, 2.6), 40)], "we stay with him now"),
         act=dict(Y=[(-0.5, "ready", 1, 0, 0), (0.2, "relief", 3.8, 0, 0, 2.6)])),
    dict(at=16.198, key="top", set="wall", look="night", cam=orbit("Y", "we stay with him now", 15, -30, r=3.056, h=2.42, z=(0.3, 0.2), lens=40),
         act=dict(Y=[(-0.5, "relief", 3.8, 0, 0), (1.2, "calm", 3.8, 0, 180, 0.5)])),
]
import stick_body; stick_body.on(globals())
