"""Part r2b: the scenes s3, s5. Written by a program from src/films/zzq/local/*.json (local AI on this PC)."""
from storykit import P, PO, sym
from cinema import *
SHOTS = [
    dict(at=10.013, key="s3", set="ownempty", look="citynight", cam=portrait("R", "we see the whole movement of the body", size="full", side=47, low=0.12, by=0),
         act=dict(R=[(-0.5, "getup_fear", -0.8, 0, 0), (0.4, "stand_determined", -0.25, 0.15, 0, 0.1), (0.5, "pulling_tired", -0.25, 0.15, 0, 1.5)],
                  B=[(-0.5, "hunch_fear", 0.05, 2, 180), (0.1, "stand_fear", 0.05, 2, 180, 0.4), (0.85, "breathe_fear", 0.05, 2, 180, 0.5)]),
         eyes=dict(R=[(0, "B")], B=[(0, "R")])),
    dict(at=14.018, key="s5", set="ownempty", look="citynight", cam=cuts([(0, portrait("R", "we see the whole movement of the body", size="full", side=-38, low=0.12, by=0)),
                   (1.95, portrait("R", "close to the effort of the hands and the back", size="medium", side=64, low=0.02, by=0.1))], "every view shows the next thing that matters"),
         act=dict(R=[(-0.5, "lookup_fear", -0.15, 0.15, 0), (0, "pulling_fear", -1.22, 2, 0, 0.89), (0.44, "stand_fear", -1.22, 0.85, 90, 0.403), (0.863, "climb_fear", 0.57, 0.85, 90, 0.607), (1.47, "climb_fear", 1.02, 0.85, 90, 0.58), (2.05, "climb_fear", 1.47, 0.85, 90, 0.58), (2.63, "climb_fear", 1.92, 0.85, 90, 0.58), (3.21, "climb_fear", 2.37, 0.85, 90, 0.58), (3.79, "climb_fear", 2.82, 0.85, 90, 0.6)],
                  B=[(-0.5, "lookdown_fear", 0.15, 2, 180), (0.16, "scared_fear", 0.25, 2, 180, 0.18), (0.34, "lookdown_fear", 0.35, 2, 180, 0.28), (0.62, "stand_fear", 0.35, 2, 180, 0.18), (1.4, "breathe_fear", 0.35, 2, 180, 0.5)]),
         eyes=dict(R=[(1.75, (4.831, 1.576, 2.936))])),
]
