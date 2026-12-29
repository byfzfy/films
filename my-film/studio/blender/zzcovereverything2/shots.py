"""Cover pictures of everything2: same people, same lake, same things, only cameras and a few poses are new.   node studio/web/cli.mjs look zzcovereverything2 <key>"""
import os; _s = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../everything2/shots.py"); exec(compile(open(_s, encoding="utf8").read(), _s, "exec"))
import bpy
_r = bpy.context.scene.render
if _r.resolution_percentage == 50: _r.resolution_percentage = 100   # a single picture (look) comes out in full size, 1920x1080
HUD, EVENTS, GAP, HEAD, TAIL = [], [], {}, .1, .1
_last[0] = -9.
def still(p, a, lens): return hold(p, a, lens, "a cover, read in one second")
SHOTS = [
    # the promise: her huge open hand under the clear ice, he stands far behind with his back to it
    sh(0., "her", "lake", still((-.25, -5.10, 1.85), (-.02, -2.35, .10), 32),
       dict(Y=[st("b1_feel", .80, .20, 62)], J=[st("b1_hand", -1.90, -4.45, 38)]), look="lakelow", z=dict(Y=-1.02, J=-1.98), scale=dict(J=3.4, Y=1.25), fingers=dict(J="open"), hatoff=dict(J=1), fx=[snow(40)], focus=1.9, fstop=16.),
    # the steaming cup he holds without feeling it: head and cup big, room for words on the right
    sh(1., "cup", "kitchen", still((-1.62, -.42, 1.12), (-2.12, .50, .95), 46),
       dict(YK=[st("b7_cup1", *SEATL)]), look="kitwarm", z=dict(YK=ZKL), hold=dict(cup=[(0, ("YK", "both", b7_CUP))]), size=dict(cup=1.25), fx=[dict(k="steam", t=-3, at=("YK", "L"), size=1.3, n=12)], focus="YK", fstop=11.),
    # the crane and the sandwich
    sh(2., "crane", "city", still((1.35, -3.3, .72), (.62, .3, 1.42), 38),
       dict(Y=[st("b10_got", 0, 0, 0)]), lay=dict(crane=b10_crane(b10_sag, .9)), cling=dict(Y=b10_under(b10_sag, -.1, .9)), hold=dict(sandwich=[(0, b10_SW)]), size=dict(sandwich=1.6), focus="Y", fstop=11.),
    # the smoking sleeve on the red stove
    sh(3., "stove", "kitchen", still((.95, -1.35, 1.32), (1.02, .45, .98), 40),
       dict(YK=[st("b3_leanlook", *ATSTOVE)]), look="kitwarm", fire=.55, fx=[dict(k="smoke", t=-3, at=("YK", "R"), size=1.3, n=12, col="#d8d4dc")], fstop=8.),
    # the page: only her name
    sh(4., "page", "porch", still((-.304, -.052, 1.47), (-.288, -.052, 1.212), 125),
       dict(Y=[st("r1i_pageoff", *b14_ATP)]), lay=dict(nbfull=[(0, b14_PAGE)]), size=b14_SIZE, fstop=16.)]
LENGTH = 5.0
