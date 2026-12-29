"""Five cover pictures of promiserock: each scene is one still."""
from cinema import *
from mathutils import Matrix
LENGTH = 12; BODY = "classic"; WIDE = False; SIZE = dict(Bo=1., Mia=.96, Kid=.78, Ben=.88, May=1., Dad=1.06, Ga=.86, Gb=.86); HEAD, TAIL = .12, .35; VOICE = {}; GAP = {}
BACK = ("Dad", "back", Matrix.Translation((-.92, 0, .38)) @ Matrix.Rotation(math.pi, 4, "Z")); W = "one picture that must be understood at the size of a thumb"
def sh(i, key, cam, act, **k): return dict(at=i * 2, key=key, set=k.pop("set", "yard"), cam=cam, act=act, hold=k.pop("hold", {}), walk="none", **k)
SHOTS = [
    sh(0, "what", hold((.30, -3.9, 1.05), (.02, .5, 1.50), 35, W), dict(Dad=[(0, "heavy", .25, .2, -84)], Kid=[(0, "hips", -.72, -.45, -70)]), set="race", look="day", hold=dict(big=[(0, BACK)]), face=dict(Dad="worried", Kid="shocked"), eyes=dict(Dad=[(0, "camera")], Kid=[(0, "camera")]), focus="Dad", fstop=8),
    sh(1, "hammer", hold((-.10, -3.7, 1.10), (.06, .3, 1.36), 31, W), dict(Kid=[(0, "hips", -.52, -.75, -72)]), look="gold", hold=dict(big=[(0, (.62, .85, 1.02, 60))], sledge=[(0, (.42, -.95, .36))]), face=dict(Kid="shocked"), eyes=dict(Kid=[(0, "camera")]), focus="Kid", fstop=9),
    sh(2, "falls", hold((.30, -3.5, 1.30), (.02, .1, 1.70), 43, W), dict(Bo=[(0, "idle", -.05, .1, -80)]), look="day", hold=dict(pay=[(0, (.02, -.25, 2.40, -88))]), face=dict(Bo="grin"), eyes=dict(Bo=[(0, "camera")]), focus="Bo", fstop=9),
    sh(3, "under", hold((.15, -3.4, .75), (.0, .3, 1.40), 32, W), dict(Dad=[(0, "heavy", .0, .1, -88)]), look="gold", hold=dict(big=[(0, BACK)]), face=dict(Dad="shocked"), eyes=dict(Dad=[(0, "camera")]), focus="Dad", fstop=9),
    sh(4, "race", hold((.25, -4.0, 1.00), (.05, .5, 1.46), 33, W), dict(Ga=[(0, "celebrate", -.72, -.35, -76)], Dad=[(0, "heavy", .45, .9, -92)]), set="race", look="day", hold=dict(big=[(0, BACK)]), face=dict(Ga="laugh", Dad="embarrassed"), eyes=dict(Ga=[(0, "camera")], Dad=[(0, "camera")]), focus="Ga", fstop=9),
    sh(5, "end", hold((.2, -4, 1.2), (0, .3, 1.2), 35, W), dict(Kid=[(0, "idle", 0, 0, -90)])),
]
