"""Part r2b: the scenes s3, s5. Written by a program from src/films/auto12284/local/*.json (local AI on this PC)."""
from storykit import P, PO, sym
from cinema import *
SHOTS = [
    dict(at=10.013, key="s3", set="ownempty", look="citynight", cam=portrait("R", "we see the whole movement of the body", size="full", side=47, low=0.12, by=0, floor=0),
         act=dict(R=[(-0.5, "getup_fear", -0.8, 0, 0), (0.4, "stand_determined", -0.25, 0.15, 0, 0.1), (0.5, "pulling_tired", -0.25, 0.15, 0, 1.5)],
                  B=[(-0.5, "hunch_fear", 0.05, 2, 180), (0.1, "backoff_fear", 0.05, 2, 180, 0.4), (0.85, "shaky_fear", 0.05, 2, 180, 0.5)]),
         eyes=dict(R=[(0, (2.746, -0.007, 2.4))], B=[(0, "R")])),
    dict(at=14.018, key="s5", set="ownempty", look="citynight", cam=cuts([(0, portrait("R", "we see the whole movement of the body", size="full", side=-38, low=0.12, by=0, floor=0.356)),
                   (1.5, portrait("R", "close to the effort of the hands and the back", size="close", side=64, low=0.02, by=0.1, floor=1.076)),
                   (2.5, portrait("B", "the face shows what this does to them", size="close", side=-47, low=-0.16, by=0.1, floor=4.82))], "every view shows the next thing that matters"),
         act=dict(R=[(-0.5, "lookup_fear", -0.15, 0.15, 0), (0.5, "climb_fear", 0.57, 0.85, 90, 0.58), (1.08, "climb_fear", 1.02, 0.85, 90, 0.58), (1.66, "climb_fear", 1.47, 0.85, 90, 0.58), (2.24, "climb_fear", 1.92, 0.85, 90, 0.58), (2.82, "climb_fear", 2.37, 0.85, 90, 0.58), (3.4, "climb_fear", 2.82, 0.85, 90, 0.6)],
                  B=[(-0.5, "lookdown_fear", 0.15, 2, 180), (0.16, "scared_fear", 0.25, 2, 180, 0.18), (0.34, "lookdown_fear", 0.35, 2, 180, 0.28), (0.62, "stand_fear", 0.35, 2, 180, 0.18), (1.4, "breathe_fear", 0.35, 2, 180, 0.5)]),
         eyes=dict(R=[(1.3, (4.381, 1.576, 2.576)), (2.5, (1.92, 6.85, 2.936))])),
]
