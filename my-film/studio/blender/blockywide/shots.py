"""Engine test: Bo walks to a present, lifts it, Pip speaks, Bo gives it, Pip jumps for joy."""
from cinema import *
import os
WIDE = "wide" in os.environ.get("BLOCKY_FILM", ""); SIZE = dict(Bo=1.0, Pip=.76); HEAD, TAIL = 3.45, 2.5; VOICE = dict(Pip="pip")
K = .80 if WIDE else 1.   # a wide picture may stand nearer
def sh(at, key, cam, act, **k): return dict(at=at, key=key, set="yard", look="day", cam=cam, act=act, **k)
FLOOR = (.93, -.20, .165)
BODY = "toon"   # these test films were drawn with the older people
SHOTS = [
    sh(0, "walk", track("Bo", "we walk with him to the present", off=(.55, -5.4 * K, .25), h=.98, lens=44), dict(Bo=[(0, "idle", -1.7, .1, -30), (.10, "idle", .36, .1, -30, 1.55)]), hold=dict(gift=[(0, FLOOR)]), eyes=dict(Bo=[(0, FLOOR)]), face=dict(Bo="happy"), focus="Bo", fstop=4),
    sh(1.95, "lift", push((.55, -4.5 * (K if K == 1 else .94), 1.05), (.62, .1, .88), 44, "the weight comes off the ground", by=.12), dict(Bo=[(0, "idle", .36, .1, -30), (.12, "pickup", .36, .1, -30, .40), (.78, "heavy", .36, .1, -30, .36), (1.22, "carry", .36, .1, -30, .24)]), hold=dict(gift=[(0, FLOOR), (.62, ("Bo", "both"), .16)]), eyes=dict(Bo=[(0, FLOOR), (1.1, "camera")]), face=dict(Bo=[(.70, "determined", .45), (1.25, "grin", 9)]), focus="Bo", fstop=4),
    sh(("p1", None, -.12), "say", push((1.62, -2.35 * K, 1.12), (1.76, .1, 1.17), 50, "we come close to the question", by=.14), dict(Pip=[(0, "idle", 1.75, .1, -128), (1.25, "finger", 1.75, .1, -128, .22), (2.3, "shrug", 1.75, .1, -120, .28)]), eyes=dict(Pip=[(0, (-.4, -.5, 1.6)), (1.15, "camera")]), face=dict(Pip=[(0, "hopeful", 1.0), (1.2, "embarrassed", 9)]), gest=dict(Pip=[(.25, "nod")]), focus="Pip", fstop=2.2),
    sh(("p1", ">", .15), "joy", hold((1.05, -6.1 * K, 1.20), (1.05, .1, .98), 40, "a still picture, so the jump is the only thing that moves"), dict(Bo=[(0, "carry", .30, .1, -30), (1.5, "recoil", .30, .1, -30, .16)], Pip=[(0, "idle", 1.70, .1, -150), (.42, "celebrate", 1.70, .1, -150, .36), (1.45, "happy", 1.70, .1, -140, .5)]), hold=dict(gift=[(0, ("Bo", "both"))]), jump=dict(Pip=[(.50, .52, .55)]), gest=dict(Bo=[(.95, "laugh")]), fx=[dict(k="confetti", t=.52, at=(1.70, .3, 1.1), n=110), dict(k="ring", t=1.02, at=(1.70, .1, -30), power=.5)], face=dict(Bo="happy", Pip=[(.3, "laugh", 9)]), eyes=dict(Bo=[(0, "Pip")]), puff=[(1.02, 1.70, .1, .02, .5)], focus="Pip", fstop=5.6),
]
SHOTS[3]["act"]["Bo"].pop()   # he keeps the present in his hands
