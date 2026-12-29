"""Running test (not a story): the same runner from the side, the front, behind and at an angle. No glow, no particles, no motion blur, so every joint can be seen.
The scene old_side shows the arms as they were before stick_joints.py: the checker must complain about it, and about no other."""
from cinema import track
import stick_body
CAST = dict(Y=dict(trait="You", name="YOU", col="#ffae1c", face=True))
FINISH = "round"
CAM = dict(side=(.1, -4.2, .0), front=(4.4, -.25, .1), rear=(-4.4, .25, .3), three=(3.0, -3.0, .1))
def sc(i, k, view, gait, v, **q): return dict(at=i * 1.2, key=k, set="track", cam=track("Y", "to see the joints", off=CAM[view], h=1.0, lens=46, lag=.04, lead=0, hand=0), act=dict(Y=[(-1.2, "stand", -8, 0, 0), (-1.1, "stand", -8 + v * 3, 0, 0, 3.)]), gait=dict(Y=gait), **q)
SHOTS = [sc(0, "old_side", "side", "sprint", 4.9, joints=0), sc(1, "s_side", "side", "sprint", 4.9), sc(2, "s_front", "front", "sprint", 4.9), sc(3, "s_rear", "rear", "sprint", 4.9), sc(4, "s_three", "three", "sprint", 4.9), sc(5, "r_side", "side", "run", 3.4), sc(6, "r_front", "front", "run", 3.4), sc(7, "r_rear", "rear", "run", 3.4)]
LENGTH = 1.2 * len(SHOTS)
stick_body.on(globals())
