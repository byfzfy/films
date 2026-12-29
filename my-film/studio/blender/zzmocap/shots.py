"""Walking test (not a story): the same walker with the old walk (mocap=0) and with ../stick/stick_mocap.py, from the side, the front and at an angle. No glow, no motion blur, so every joint can be seen.
The last scenes test what is around a walk: a stop, a walk that becomes a run, two bodies with something in hand."""
from cinema import track
import stick_body, stick_mocap
CAST = dict(Y=dict(trait="You", name="YOU", col="#ffae1c", face=True))
FINISH = "round"
CAM = dict(side=(.1, -4.2, .0), front=(4.4, -.25, .1), three=(3.0, -3.0, .1))
def sc(i, k, view, v, act=None, gait="walk", **q): return dict(at=i * 1.2, key=k, set="track", cam=track("Y", "to see the joints", off=CAM[view], h=1.0, lens=46, lag=.04, lead=0, hand=0), act=dict(Y=act or [(-1.2, "stand", -8, 0, 0), (-1.1, "stand", -8 + v * 3, 0, 0, 3.)]), gait=dict(Y=gait), **q)
SHOTS = [sc(0, "o_side", "side", 1.35, mocap=0), sc(1, "n_side", "side", 1.35), sc(2, "o_front", "front", 1.35, mocap=0), sc(3, "n_front", "front", 1.35), sc(4, "o_fast", "side", 1.65, mocap=0), sc(5, "n_fast", "side", 1.65), sc(6, "o_three", "three", 1.35, mocap=0), sc(7, "n_three", "three", 1.35),
         sc(8, "n_stop", "side", 0, act=[(-1.6, "stand", -3, 0, 0), (-1.5, "stand", -.3, 0, 0, 2.)]),
         *[sc(9 + i, "on"[i] + "_seam", "side", 0, act=[(-1.6, "stand", -5, 0, 0), (-1.5, "stand", -2.4, 0, 0, 2.), (.5, "stand", 4.6, 0, 0, 2.)], gait={1: "walk", 2: "run"}, **({} if i else dict(mocap=0))) for i in (0, 1)],
         *[sc(11 + i, "on"[i] + "_carry", "three", 0, act=[(-1.2, "carry", -8, 0, 0), (-1.1, "carry", -4, 0, 0, 3.)], **({} if i else dict(mocap=0))) for i in (0, 1)]]
LENGTH = 1.2 * len(SHOTS)
stick_body.on(globals())
stick_mocap.on(globals())
