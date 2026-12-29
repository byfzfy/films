"""Part b1: the scenes s1, s2, s3. Written by a program from src/films/auto12284/local/*.json (local AI on this PC)."""
from storykit import P, PO, sym
from cinema import *
SHOTS = [
    dict(at=0, key="s1", set="ownempty", look="citynight", cam=cuts([(0, portrait("R", "the face shows what this does to them", size="medium", side=23.5, low=0.02, by=0.1, floor=0)),
                   (1.72, push((-0.295, -5.36, 3.56), (-0.295, 2, 3.21), 35, "Start medium to center both figures clearly, push in on impact to fill the frame and prevent edge cropping, hold to let the bounce register, end close on Red's", to=((-0.295, -5.36, 3.56), (-0.295, 2, 3.21), 35))),
                   (4.22, portrait("R", "the face shows what this does to them", size="close", side=23.5, low=0.02, by=0.1, floor=0))], "every view shows the next thing that matters"),
         act=dict(R=[(-0.5, "pushhard_tired", -1.22, 2, 0), (0.06, "hit_tired", -1.22, 2, 0, 0.25), (0.55, "crouched_tired", -1.22, 2, 0, 0.35), (1.02, "pushhard_tired", -1.22, 2, 0, 0.4), (1.42, "hit_tired", -1.22, 2, 0, 0.3), (1.72, "fall_tired", -1.64, 2, 0, 0.3), (2.02, "knees_tired", -1.64, 2, 0, 0.5), (2.52, "crouched_tired", -1.64, 2, 0, 0.5)],
                  B=[(-0.5, "scared_tired", 1.05, 2, 180), (1.42, "cower_tired", 1.05, 2, 180, 0.3), (2.12, "calm_tired", 1.05, 2, 180, 0.5), (3.32, "lookdown_tired", 1.05, 2, 180, 0.5), (4.42, "breathe_tired", 1.05, 2, 180, 0.5)]),
         hold={"bag": [(0, ("R", "back")), (1.02, ("R", "back")), (2.52, ("R", "back"))]}, size={"bag": 0.3},
         eyes=dict(R=[(0, (1.465, 0.661, 1.5)), (1.72, (4.36, 2, 1.5)), (4.02, (1.045, 0.661, 1.5))]),
         hit=[0.06, 1.42], hitk=1.253, stop=[(0.06, 0.1), (1.42, 0.1)], slow=[(0.16, 0.56, 1.24), (1.52, 1.92, 1.24)],
         fx=[dict(k="dust", t=1.42, at=(-1.22, 2, 0.1)), dict(k="dust", t=2.02, at=(-1.22, 2, 0.1)), dict(k="sparks", t=1.42, at=(-1.22, 2, 0.2))]),
    dict(at=6.008, key="s2", set="ownempty", look="citynight", cam=cuts([(0, portrait("R", "we see the whole movement of the body", size="full", side=23.5, low=0.12, by=0, floor=0)),
                   (1.4, portrait("R", "the face shows what this does to them", size="medium", side=-18.5, low=0.02, by=0.1, floor=0)),
                   (2.2, portrait("B", "the face shows what this does to them", size="medium", side=-47, low=-0.16, by=0.1, floor=4.82))], "every view shows the next thing that matters"),
         act=dict(R=[(-0.5, "crouched_fear", -1.22, 2, 0), (0.8, "pushhard_fear", -1.22, 2, 0, 0.6), (1.283, "recoil_fear", -2.12, 2, 0, 0.917), (2.2, "ko_fear", -0.8, 0, 0, 0.8), (3, "lieback_fear", -0.8, 0, 0, 1)],
                  B=[(-0.5, "shaky_fear", 0.05, 2, 180), (1.4, "headhold_fear", 0.05, 2, 180, 2.6)]),
         hold={"bag": [(0, ("R", "back"))]}, size={"bag": 0.5},
         eyes=dict(R=[(0, (1.465, 0.661, 2.4)), (1.2, (-1.02, -0.791, 2.4)), (2.2, "B")], B=[(0, "R"), (2, (-1.123, -0.761, 5.42))]),
         hit=[1.4], hitk=1.788,
         fx=[dict(k="dust", t=1.4, at=(-0.25, 0.15, 0.25))]),
    dict(at=10.013, key="s3", set="ownempty", look="citynight", cam=portrait("R", "we see the whole movement of the body", size="full", side=47, low=0.12, by=0, floor=0),
         act=dict(R=[(-0.5, "getup_fear", -0.8, 0, 0), (0.4, "stand_determined", -0.25, 0.15, 0, 0.1), (0.5, "pulling_tired", -0.25, 0.15, 0, 1.5)],
                  B=[(-0.5, "hunch_fear", 0.05, 2, 180), (0.1, "backoff_fear", 0.05, 2, 180, 0.4), (0.85, "shaky_fear", 0.05, 2, 180, 0.5)]),
         eyes=dict(R=[(0, (2.746, -0.007, 2.4))], B=[(0, "R")])),
]
