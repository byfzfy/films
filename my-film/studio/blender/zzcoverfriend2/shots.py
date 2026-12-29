"""Cover pictures of friend2: same people, same rope, same cliff, only cameras and a few poses are new.   node studio/web/cli.mjs look zzcoverfriend2 <key> 0"""
import os, importlib; _d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../friend2")
import stick_beats; _e0 = os.environ["STICK_FILM"]; os.environ["STICK_FILM"] = os.path.abspath(_d); importlib.reload(stick_beats); os.environ["STICK_FILM"] = _e0   # the beats and lines of the film, only for its sums
_s = _d + "/shots.py"; exec(compile(open(_s, encoding="utf8").read(), _s, "exec"))
import bpy
_r = bpy.context.scene.render
if _r.resolution_percentage == 50: _r.resolution_percentage = 100   # a single picture (look) comes out in full size, 1080x1920
HUD, EVENTS, GAP, HEAD, TAIL = [], [], {}, .1, .1
def still(p, a, lens): return dict(move="hold", why="cover", hand=0, fn=lambda c, tr: (Vector(p), Vector(a), lens, 0.))
SCREAM = (-.6, 1.4)
WHI = (0., -.42, -1.50)                                    # Gold a little higher than in the first picture, as after the long pull
POSES_C = dict(
    c_reach=hangpose((-.04, .34, 2.00), (.24, .11, .22), (-.16, -.11, .10), hip=(-.02, -.02, .885), nod=-.55, yaw=.05, brow=1.4, wide=1.45),
    c_fall=P(hip=(0, 0, .88), lean=-.10, hands=two((.10, .46, 1.84), (.10, -.42, 1.84)), feet=two((.34, .16, .36), (.02, -.18, .14)), nod=-.62, toe=(.3, .5), brow=1.5, wide=1.5),
    c_cry=P(hip=(-.13, 0, .78), lean=.02, hands=two((.48, -.06, 1.05), (.22, -.16, 1.01)), nod=.0, yaw=.95, brow=-1.2, wide=1.35, feet=two((.34, .14, 0), (-.04, -.16, 0))),
    c_offer=P(hip=(-.09, 0, .805), lean=.62, curl=.3, nod=-.30, yaw=-.75, hands=[(.60, .02, .86), (.10, -.46, .92)], el=b7_OE, feet=b7_OF, brow=.42, wide=.95),
    c_doubt=P(hip=(-.05, 0, .15), feet=[(.46, .20, 0), (.34, -.20, 0)], hands=[(-.16, .30, .05), (.24, -.22, .50)], el=b7_GE, lean=-.12, curl=.3, nod=-.30, yaw=.80, brow=1.3, wide=1.4))
_poses_c = poses
def poses(): _poses_c(); motion.relax(POSES_C); PO.update(POSES_C)
A.FREE.add("c_reach"); A.AIRY.add("c_fall"); A.LOW.add("c_doubt")
GH = under(WHI)
SHOTS = [
    # the promise: blade halfway in, frayed rope, calm Blue, tiny Gold over the light
    sh(0., "cut", "cliff", still((.27, -1.58, 1.06), (.05, -.84, .52), 15.5),
       dict(B=[(-1, "b_cut", *BR)], G=[(-1, "c_reach", GH[0], GH[1], -90)]), cling={"B": BHANDS, "G": held("R", WHI)}, z={"G": [(0, GH[2])]},
       strands=[(-2, 3), (-1, 2)], knife=KNIFE, saw=.16, mouth={"G": SCREAM, "B": (0, 0)}, fingers=FB + FG, crack=.3, fstop=16., knifek=1.45),
    # the fall: Gold's face, the cut end, the knife over him
    sh(1., "why", "cliff", still((.12, -1.30, .62), (.05, -.62, -.32), 20),
       dict(B=[(-1, "b_cut", *BR)], G=[(-1, "c_fall", .02, -.55, -90)]), cling={"B": BHANDS}, z={"G": [(0, -2.55)]},
       strands=[(-1, 0)], piece=[(0, (.55, 1., 1.))], knife=KNIFE, saw=.10, mouth={"G": SCREAM, "B": (0, 0)}, fingers=FB[:1] + FG, crack=1., fstop=16.),
    # the loud friend screams, the rock beside him is splitting
    sh(2., "holdon", "cliff", still((3.45, -1.45, 1.15), (4.30, .60, 1.36), 25),
       dict(R=[(-1, "c_cry", *RR)], P=[(-1, "p_pull1", *PR)]), eyes={"R": [(-1, (3.4, -1.6, .9))]}, strands=[(0, 1)], gz=-1.47, mouth={"R": (-.4, 1.4), "P": (-.6, .5)}, fingers=FRP, crack=.92, fstop=16.),
    # we hang beside Gold and look up: Blue cuts and looks past him
    sh(3., "wont", "cliff", still((.34, -2.10, -1.9), (.10, -.35, -.86), 20),
       dict(B=[(-1, "b_cut", *BR)], G=[(-1, "c_reach", GH[0], GH[1], -90)]), cling={"B": BHANDS, "G": held("R", WHI)}, z={"G": [(0, GH[2])]}, eyes={"B": [(-1, b3_FOG)]},
       strands=[(-2, 3), (-1, 1)], knife=KNIFE, saw=.16, mouth={"G": SCREAM, "B": (0, 0)}, fingers=FB + FG, crack=1., fstop=16., knifek=1.35),
    # the open hand, the knife in the other one
    sh(4., "friends", "ledge", still((-.20, -3.3, 1.10), (-.28, -.6, 1.12), 25),
       dict(B=[(-1, "c_offer", *BEND)], G=[(-1, "c_doubt", .30, -.66, 172)]), knife=(-.2, -1, .25, -1, 0, 0), hold={"beacon": [(0, ("B", "hangL"))]}, onhook=-5., lit=LIT,
       mouth={"B": (.3, 0), "G": (-.4, .5)}, fingers=[F("B", "R", "knife"), F("B", "L", "hand", .16), F("G", "R", "hand", .4)], fx=[SNSOFT], fstop=11.)]
LENGTH = 5.0
