"""Part r1a: the scenes s2. Written by a program from src/films/auto12284/local/*.json (local AI on this PC)."""
from storykit import P, PO, sym
from cinema import *
SHOTS = [
    dict(at=6.008, key="s2", set="ownempty", look="citynight", cam=cuts([(0, portrait("R", "we see the whole movement of the body", size="full", side=23.5, low=0.12, by=0, floor=0)),
                   (1.5, portrait("R", "the face shows what this does to them", size="medium", side=-18.5, low=0.42, by=0.1, floor=0))], "every view shows the next thing that matters"),
         act=dict(R=[(-0.5, "crouched_fear", -1.22, 2, 0), (0.8, "pushhard_fear", -1.22, 2, 0, 0.6), (1.383, "recoil_fear", -2.12, 2, 0, 0.917), (2.2, "ko_fear", -1.64, 2, 0, 1), (3.2, "lieback_fear", -0.8, 0, 0, 0.8)],
                  B=[(-0.5, "shaky_fear", 0.05, 2, 180), (1.2, "crouch_fear", 0.05, 2, 180, 0.3), (1.5, "headhold_fear", 0.05, 2, 180, 2.6)]),
         hold={"bag": [(0, ("R", "back"))]}, size={"bag": 0.5},
         eyes=dict(R=[(0, (1.465, 0.661, 2.4)), (1.3, (-0.54, -0.791, 1.3))], B=[(0, "R")]),
         hit=[1.5], hitk=1.8,
         fx=[dict(k="dust", t=1.5, at=(-0.25, 0.15, 0.25))]),
]
