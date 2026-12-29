"""Part r2a: the scenes s2. Written by a program from src/films/zzq/local/*.json (local AI on this PC)."""
from storykit import P, PO, sym
from cinema import *
SHOTS = [
    dict(at=6.008, key="s2", set="ownempty", look="citynight", cam=cuts([(0, portrait("R", "we see the whole movement of the body", size="full", side=23.5, low=0.12, by=0)),
                   (1.92, portrait("B", "the face shows what this does to them", size="medium", side=-47, low=-0.16, by=0.1))], "every view shows the next thing that matters"),
         act=dict(R=[(-0.5, "crouched_fear", -1.22, 2, 0), (0.5, "pushhard_fear", -1.22, 2, 0, 1), (1.5, "trip_fear", -2.02, 2, 0, 0.5), (2, "ko_fear", -1.3, 0, 0, 1), (3, "lieback_fear", -0.8, 0, 0, 1)],
                  B=[(-0.5, "shaky_fear", 0.05, 2, 180), (2, "headhold_fear", 0.05, 2, 180, 1.11), (3.11, "breathe_fear", 0.05, 2, 180, 0.5)]),
         hold={"bag": [(0, ("R", "back"))]}, size={"bag": 0.5},
         eyes=dict(B=[(0, "R"), (1.72, (-1.628, -0.487, 5.42))]),
         hit=[1.5], hitk=1.8, stop=[(1.5, 0.1)], slow=[(1.6, 2, 1.24)],
         fx=[dict(k="dust", t=1.5, at=(-0.25, 0.15, 0.2))]),
]
