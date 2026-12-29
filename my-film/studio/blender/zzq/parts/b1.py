"""Part b1: the scenes s1, s2, s3. Written by a program from src/films/zzq/local/*.json (local AI on this PC)."""
from storykit import P, PO, sym
from cinema import *
SHOTS = [
    dict(at=0, key="s1", set="ownempty", look="citynight", cam=cuts([(0, portrait("R", "the face shows what this does to them", size="close", side=23.5, low=0.02, by=0.1)),
                   (1.84, push((-0.77, -6.884, 3.61), (-0.77, 2, 3.21), 35, "Start full to show complete figures and wall context, pull back slightly on impact to avoid cropping, hold to let the bounce and fall register, end medium on Re", to=((-0.77, -6.884, 3.61), (-0.77, 2, 3.21), 35))),
                   (4.02, portrait("R", "the face shows what this does to them", size="close", side=23.5, low=0.02, by=0.1))], "every view shows the next thing that matters"),
         act=dict(R=[(-0.5, "pushhard_tired", -1.22, 2, 0), (0.06, "hit_tired", -1.22, 2, 0, 0.25), (0.55, "crouched_tired", -1.22, 2, 0, 0.35), (1.02, "pushhard_tired", -1.22, 2, 0, 0.4), (1.42, "hit_tired", -1.22, 2, 0, 0.3), (1.72, "fall_tired", -1.64, 2, 0, 0.3), (2.02, "lieback_tired", -1.64, 2, 0, 0.5), (2.52, "getupback_tired", -1.64, 2, 0, 0.8), (3.32, "knees_tired", -1.64, 2, 0, 0.5), (3.82, "lookdown_tired", -1.64, 2, 0, 0.3), (4.12, "think_tired", -1.64, 2, 0, 0.4), (4.87, "calm_tired", -1.64, 2, 0, 0.5)],
                  B=[(-0.5, "scared_tired", 1.05, 2, 180), (1.42, "cower_tired", 1.05, 2, 180, 0.3), (2.12, "calm_tired", 1.05, 2, 180, 0.5), (3.32, "lookdown_tired", 1.05, 2, 180, 0.5), (4.42, "breathe_tired", 1.05, 2, 180, 0.5)]),
         hold={"bag": [(0, ("R", "back")), (1.02, ("R", "back")), (2.52, ("R", "back"))]}, size={"bag": 0.3},
         eyes=dict(R=[(0, (1.465, 0.661, 1.5)), (1.84, (4.36, 2, 1.5)), (3.82, (1.045, 0.661, 1.5))]),
         hit=[0.06, 1.42], hitk=1.512, stop=[(0.06, 0.1), (1.42, 0.1)], slow=[(0.16, 0.56, 1.24), (1.52, 1.92, 1.24)],
         fx=[dict(k="dust", t=1.42, at=(-1.22, 2, 0.1)), dict(k="dust", t=2.02, at=(-1.22, 2, 0.1)), dict(k="sparks", t=1.42, at=(-1.22, 2, 0.2))]),
    dict(at=6.008, key="s2", set="ownempty", look="citynight", cam=cuts([(0, portrait("R", "we see the whole movement of the body", size="full", side=23.5, low=0.12, by=0)),
                   (1.92, portrait("B", "the face shows what this does to them", size="medium", side=-47, low=-0.16, by=0.1))], "every view shows the next thing that matters"),
         act=dict(R=[(-0.5, "crouched_fear", -1.22, 2, 0), (0.5, "pushhard_fear", -1.22, 2, 0, 1), (1.5, "trip_fear", -2.02, 2, 0, 0.5), (2, "ko_fear", -1.3, 0, 0, 1), (3, "lieback_fear", -0.8, 0, 0, 1)],
                  B=[(-0.5, "shaky_fear", 0.05, 2, 180), (2, "headhold_fear", 0.05, 2, 180, 1.11), (3.11, "breathe_fear", 0.05, 2, 180, 0.5)]),
         hold={"bag": [(0, ("R", "back"))]}, size={"bag": 0.5},
         eyes=dict(B=[(0, "R"), (1.72, (-1.628, -0.487, 5.42))]),
         hit=[1.5], hitk=1.8, stop=[(1.5, 0.1)], slow=[(1.6, 2, 1.24)],
         fx=[dict(k="dust", t=1.5, at=(-0.25, 0.15, 0.2))]),
    dict(at=10.013, key="s3", set="ownempty", look="citynight", cam=portrait("R", "we see the whole movement of the body", size="full", side=47, low=0.12, by=0),
         act=dict(R=[(-0.5, "getup_fear", -0.8, 0, 0), (0.4, "stand_determined", -0.25, 0.15, 0, 0.1), (0.5, "pulling_tired", -0.25, 0.15, 0, 1.5)],
                  B=[(-0.5, "hunch_fear", 0.05, 2, 180), (0.1, "stand_fear", 0.05, 2, 180, 0.4), (0.85, "breathe_fear", 0.05, 2, 180, 0.5)]),
         eyes=dict(R=[(0, "B")], B=[(0, "R")])),
]
