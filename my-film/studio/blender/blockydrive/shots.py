"""Driving test: a taxi comes and brakes, Bo rides a scooter, two places seen from the side."""
from cinema import *
SIZE = dict(Bo=1.0); LENGTH = 6.8; VOICE = {}
def sh(at, key, set, look, cam, act, **k): return dict(at=at, key=key, set=set, look=look, cam=cam, act=act, **k)
BODY = "toon"   # these test films were drawn with the older people
SHOTS = [
    sh(0, "cab", "road", "morning", hold((.2, -6.4, 1.5), (.1, 1.6, .95), 34, "a still camera shows how fast the taxi brakes"), dict(Bo=[(0, "idle", -.9, .2, 40), (.35, "wave", -.9, .2, 40, .3), (1.9, "happy", -.9, .2, 20, .3)]), go=dict(cab=[(0, -8.5, 2.75, 0, (0, .75)), (2.0, .7, 2.75, 0)]), eyes=dict(Bo=[(0, (-6, 2.7, 1)), (1.3, (.7, 2.7, 1))]), face=dict(Bo="hopeful"), fstop=6),
    sh(2.4, "ride", "road", "morning", track("Bo", "we roll along beside him", off=(1.2, -4.8, .15), h=.98, lens=42), dict(Bo=[(0, "scoot", -4, .1, 0)]), go=dict(scoot=[(0, -4.2, .1, 0), (2.4, 2.4, .1, 0)]), ride=dict(Bo=("scoot", (-.06, 0, .203))), face=dict(Bo="grin"), focus="Bo", fstop=4, later=True),
    sh(4.8, "castle", "castle", "dusk", push((4.6, -1.2, 1.5), (0, 0, 1.05), 32, "the castle from the side", by=.05), dict(Bo=[(0, "armscrossed", 0, 0, 0)]), focus="Bo", fstop=5),
    sh(5.8, "kitchen", "kitchen", "indoor_day", push((-3.0, -1.6, 1.4), (0, 0, 1.0), 26, "the kitchen from the side", by=.05), dict(Bo=[(0, "hips", 0, 0, -150)]), focus="Bo", fstop=5)]
