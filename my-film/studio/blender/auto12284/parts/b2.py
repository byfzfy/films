"""Part b2: the scenes s4, s5, s6. Written by a program from src/films/auto12284/local/*.json (local AI on this PC)."""
from storykit import P, PO, sym
from cinema import *
SHOTS = [
    dict(at=12.015, key="s4", set="ownempty", look="citynight", cam=cuts([(0, portrait("B", "the face shows what this does to them", size="close", side=-47, low=-0.16, by=0.1, floor=4.82)),
                   (1.002, portrait("R", "the decision is read in the eyes", size="close", side=47, low=0.02, by=0.25, floor=0))], "every view shows the next thing that matters"),
         act=dict(R=[(-0.5, "stand_tired", -0.2, 0.15, 0), (0.15, "lookdown_relief", -0.23, 0.15, 0, 0.01), (0.38, "stand_relief", -0.25, 0.15, 0, 0.01), (0.99, "calm_relief", -0.25, 0.15, 0, 0.5)],
                  B=[(-0.5, "fidget_relief", 0.07, 2, 180), (0.2, "cower_relief", 0.05, 2, 180, 0.1), (0.3, "stand_relief", 0.05, 2, 180, 1.5)]),
         eyes=dict(R=[(0, "B"), (0.16, "B"), (0.38, "B"), (0.802, (2.746, -0.007, 2.4))], B=[(0, (-0.927, -0.837, 5.42)), (1.002, "R"), (1.1, "R")])),
    dict(at=14.018, key="s5", set="ownempty", look="citynight", cam=cuts([(0, portrait("R", "we see the whole movement of the body", size="full", side=-38, low=0.12, by=0, floor=0.356)),
                   (1.5, portrait("R", "close to the effort of the hands and the back", size="close", side=64, low=0.02, by=0.1, floor=1.076)),
                   (2.5, portrait("B", "the face shows what this does to them", size="close", side=-47, low=-0.16, by=0.1, floor=4.82))], "every view shows the next thing that matters"),
         act=dict(R=[(-0.5, "lookup_fear", -0.15, 0.15, 0), (0.5, "climb_fear", 0.57, 0.85, 90, 0.58), (1.08, "climb_fear", 1.02, 0.85, 90, 0.58), (1.66, "climb_fear", 1.47, 0.85, 90, 0.58), (2.24, "climb_fear", 1.92, 0.85, 90, 0.58), (2.82, "climb_fear", 2.37, 0.85, 90, 0.58), (3.4, "climb_fear", 2.82, 0.85, 90, 0.6)],
                  B=[(-0.5, "lookdown_fear", 0.15, 2, 180), (0.16, "scared_fear", 0.25, 2, 180, 0.18), (0.34, "lookdown_fear", 0.35, 2, 180, 0.28), (0.62, "stand_fear", 0.35, 2, 180, 0.18), (1.4, "breathe_fear", 0.35, 2, 180, 0.5)]),
         eyes=dict(R=[(1.3, (4.381, 1.576, 2.576)), (2.5, (1.92, 6.85, 2.936))])),
    dict(at=18.023, key="s6", set="ownempty", look="citynight", cam=cuts([(0, portrait("R", "we see the whole movement of the body", size="full", side=38, low=0.12, by=0, floor=2.42)),
                   (2, push((3.95, -3.432, 6.12), (3.95, 2, 6.02), 50, "Starts close on R's effort, pulls back as help is offered, holds still at the end to let the image of shared success land.", by=.12))], "every view shows the next thing that matters"),
         act=dict(R=[(-0.5, "climb_tired", 2.7, 0.85, 90), (0.3, "climb_tired", 3.15, 0.85, 90, 0.95), (1.25, "climb_tired", 3.6, 0.85, 90, 0.65), (1.9, "knees_tired", 3.6, 1.9, -40, 0.8), (2.5, "offer_relief", 3.6, 1.9, -40, 0.4), (2.9, "pulling_relief", 3.6, 1.9, -40, 1.105)],
                  B=[(-0.5, "cower_tired", 0.05, 2, -40), (0, "stand_tired", 0.05, 2, -40, 0.5), (0.729, "stand_tired", 4.3, 2.1, -140, 1.771), (2.53, "knees_tired", 4.3, 2.1, -140, 0.35), (3, "stand_relief", 4.3, 2.1, -140, 1.005)]),
         eyes=dict(R=[(0, "B"), (2.7, "B")], B=[(0, "R"), (2.7, "R")])),
]
