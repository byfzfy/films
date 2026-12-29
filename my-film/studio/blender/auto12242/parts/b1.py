"""Part b1: the scenes open, smile, zero, d1run, d1far. Everything in ../shots.py can be used here as it is. New names begin with b1_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
import motion
# ---- the loss: his feet stay behind him from the first picture on, the body falls forward onto the knees. brow > 0 = worried, never angry
b1_FT = A.sym(-.46, .12, .0)
b1_FK = A.sym(-.46, .11, .03)
b1_HOPE = dict(brow=1.3, wide=1.2)
b1_SAD = dict(brow=1.4, wide=.9)
# ---- the fall on the hill ends with the right hand far in front of him: that hand stays on its point of the road
b1_GRAB = (1.60, -.27, .05)
b1_low = A.LOW.update({"b1_dive", "b1_smash", "b1_down", "b1_pull", "b1_spent"})
POSES = dict(
    b1_totter=P_(hip=(-.34, 0, .70), lean=.16, curl=.3, nod=-.16, hands=A.two((.44, .24, 1.12), (.04, -.36, .66)), feet=b1_FT, toe=(.20, .20), **b1_HOPE),
    b1_buckle=P_(hip=(-.22, 0, .61), lean=.24, curl=.6, nod=-.20, hands=A.two((.50, .26, 1.20), (.00, -.42, .70)), feet=b1_FT, toe=(.60, .60), **b1_HOPE),
    b1_land=P_(hip=(-.10, 0, .43), lean=.46, curl=1.0, nod=.20, hands=A.two((.36, .30, .60), (.30, -.34, .56)), feet=b1_FK, toe=(1.2, 1.2), **b1_SAD),
    b1_sink=P_(hip=(-.12, 0, .465), lean=.24, curl=1.1, nod=.44, hands=A.sym(.18, .20, .44), feet=b1_FK, toe=(1.2, 1.2), **b1_SAD),
    b1_plead=P_(hip=(-.10, 0, .48), lean=.02, curl=.1, nod=-.22, hands=A.two((.40, .16, .98), (.20, -.22, .56)), feet=b1_FK, toe=(1.2, 1.2), **b1_HOPE),
    b1_flinch=P_(hip=(-.16, 0, .43), lean=.40, curl=1.4, nod=.30, tilt=-.10, hands=A.two((.30, .20, 1.10), (.28, -.22, 1.00)), feet=b1_FK, toe=(1.2, 1.2), **b1_SAD),
    b1_kneel=P_(hip=(-.10, 0, .47), lean=.14, curl=.9, nod=.30, hands=A.sym(.14, .20, .46), feet=b1_FK, toe=(1.2, 1.2), **b1_SAD),
    b1_fold=P_(hip=(-.18, 0, .40), lean=.92, curl=1.2, nod=.42, hands=A.sym(.50, .17, .08), feet=b1_FK, toe=(1.2, 1.2), **b1_SAD),
    b1_loom=P_(lean=.13, curl=.5, nod=.20, hands=A.two((.12, .20, .80), (.10, -.20, .80))),
    b1_smug=P_(lean=.17, curl=.2, nod=.02, tilt=.20, side=-.05, hands=A.two((.10, .22, .81), (.12, -.22, .81))),
    b1_worn=P_(hip=(-.07, .02, .83), lean=.46, curl=.9, side=.05, nod=.02, hands=A.sym(.16, .20, .76), **b1_HOPE),
    b1_stagger=P_(hip=(-.10, .03, .79), lean=.62, curl=1.0, nod=.14, side=.10, tilt=.12, hands=A.two((.22, .26, .56), (.14, -.30, .62)), **b1_SAD),
    b1_catch=P_(hip=(.10, 0, .86), lean=.80, nod=-.25, hands=A.two((.50, .30, 1.10), (.46, -.32, 1.34)), feet=A.two((-.10, .10, .10), (-.40, -.10, .22)), toe=(.5, 1.0), **b1_HOPE),
    b1_dive=P_(hip=(.42, 0, .46), lean=1.32, nod=-.35, hands=A.two((1.00, .26, .22), (1.34, -.28, .36)), feet=A.two((-.24, .10, .26), (-.30, -.10, .42)), toe=(1.2, 1.3), **b1_HOPE),
    b1_smash=A.Q(A.DOWN, hip=(.56, 0, .15), curl=-.3, nod=-.10, yaw=-.60, feet=A.two((-.20, .10, .14), (-.22, -.10, .22)), hands=A.two((1.06, .30, .04), b1_GRAB), **b1_SAD),
    b1_down=A.Q(A.DOWN, nod=-.35, yaw=-1.15, curl=-.2, hands=A.two((1.06, .30, .04), b1_GRAB), **b1_SAD),
    b1_pull=A.Q(A.DOWN, hip=(.71, 0, .17), lean=1.40, nod=-.72, yaw=-.45, curl=-.4, feet=A.two((-.10, .11, .03), (-.02, -.13, .03)), hands=A.two((1.12, .30, .04), b1_GRAB), **b1_HOPE),
    b1_spent=A.Q(A.DOWN, hip=(.62, 0, .13), nod=-.10, yaw=-1.20, curl=.2, hands=A.two((1.06, .32, .04), b1_GRAB), **b1_SAD))
def b1_into(cam, pos, at, lens, a, b):
    """a camera that leaves its first move between second a and b and comes to rest somewhere else: here it falls down together with him"""
    old, p1, g1 = cam["fn"], Vector(pos), Vector(at)
    def f(c, t):
        p, g, l, r = old(c, t); e = glide((t - a) / (b - a), .55, .35); return p.lerp(p1, e), g.lerp(g1, e), mix(l, lens, e), r
    return {**cam, "fn": f}
b1_NUM = (.20, 1.05, 3.02)
b1_SHOES = (.58, -.44, 0, -35)
SHOTS = [
    sh(AT, "open", "room", travel([(0, (.32, -3.95, .80), (.12, .3, 1.40), 34), (.27, (.26, -3.52, .70), (.12, .3, 1.33), 34), (1, (.22, -3.36, .80), (.10, .3, 1.36), 34)], "we fall towards him as fast as he falls, then stay with the damage"),
          dict(Y=[(-.55, "b1_totter", *RUG), (-.24, "b1_buckle", *RUG, .44), (.17, "b1_land", *RUG, .30), (.52, "b1_sink", *RUG, .36), (.95, "b1_plead", *RUG, .40), (round(beat(3), 3) - .03, "b1_flinch", *RUG, .13), (round(beat(3), 3) + .20, "b1_kneel", *RUG, .32)],
               S=[(-1, "stare", -1.02, 1.75, -65), (.55, "b1_loom", -1.02, 1.75, -65, 1.3)]),
          count=dict(at=b1_NUM, size=1., burst=-.06, zero=round(beat(3), 3)), hold={"wpair": [(0, b1_SHOES)]}, hit=[round(beat(1), 3), round(beat(3), 3)], hitk=1., smile=dict(S=0.), eyes=dict(S=[(0, "Y")]), shine=dict(Y=[(0, 1.3), (1.35, .9), (1.6, .45)]), focus="Y",
          fx=[dict(k="goldfly", t=-.10, at=(.2, .9, 2.9), dur=.95, n=44, size=.34), dict(k="ring", t=round(beat(1), 3), at=(.05, -.08, .01), size=.6, flat=1, dur=.35, col="#ffcf7a"), dict(k="motes", n=50), dict(k="sparks", t=round(beat(3), 3), at=(.2, .9, 3.0), n=34, size=1.6, col="#ff5a3c")], blur=.5),
    sh(AT, "smile", "room", push((.02, -1.75, 1.12), (-.90, 1.65, 1.86), 40, "past his bowed head we see the thing that enjoys it", to=((.13, -1.47, 1.14), (-.88, 1.65, 1.90), 42)), dict(S=[(-1, "b1_loom", -1.02, 1.75, -72), (.12, "b1_smug", -1.02, 1.75, -72, .85)], Y=[(-1, "b1_kneel", *RUG)]),
          smile=dict(S=[(0, 0), (.22, 0), (.88, 1)]), count=dict(at=(1.05, 1.05, 3.0), size=.80, zero=-9, dim=1.7), hold={"wpair": [(0, b1_SHOES)]}, eyes=dict(S=[(0, (0, -.4, .9)), (.16, "camera")]), focus="S", fstop=1.8, fx=[dict(k="motes", n=40), dict(k="halo", at=("S", "head"), r=1.3, dz=0, dur=.1, col="#6a35ff", a=.35, t=-1)]),
    sh(AT, "zero", "room", push((.95, -2.5, .42), (0, .25, 1.30), 28, "from the floor the red zero stands over him like a verdict", by=.12), dict(Y=[(-1, "b1_kneel", *RUG), (.10, "b1_fold", *RUG, .42)], S=[(-1, "b1_loom", -1.02, 1.75, -65)]),
          smile=dict(S=1.), eyes=dict(S=[(0, "Y")]), count=dict(at=NUM, size=.80, zero=-9), hit=[round(B, 3)], hitk=.35, shine=dict(Y=.5), focus=[(0, "Y"), (.55, "Y"), (.90, .42)],
          hold={"wpair": [(0, (.60, -.74, 0, -35))], "piece": [(-1, (-.60, .30, 3.9, 190)), (0, (-.20, -.50, 1.95, 25), .50), (.50, (.77, -1.83, .63, 19), .50)]}, fx=[dict(k="motes", n=40)], blur=.5),
    sh(AT, "d1run", "hill", b1_into(track("Y", "we go along with him, every step gets heavier, and we go down with him", off=(1.5, -3.9, .05), h=1.22, lens=34, lead=.2), (1.52, -1.62, HILL(1.52, 0) + .36), (.08, -.05, HILL(.08, 0) + .36), 28, 1.18, 1.74),
          Y((-.6, "b1_worn", -4.35, 0, 0), (-.5, "b1_stagger", *FALL, 1.70), (1.21, "b1_catch", *FALL, .15), (1.34, "b1_dive", *FALL, .24), (1.53, "b1_smash", *FALL, .16), (1.72, "b1_down", *FALL, .28)),
          gait=dict(Y="run"), wear=NEW, hit=[H("d1run", 5.69)], hitk=.8, fingers=dict(Y=("R", [(1.60, 0), (1.95, 1)])), day=dict(n=1, at=(-1.15, 1.6, 2.92), size=.62, follow="Y", t=.0),
          fx=[dict(k="sweat", who="Y", t=.1, dur=1.2), dict(k="breath", who="Y", t=0, dur=1.6, every=.5), dict(k="splash", t=H("d1run", 5.69), at=up(.10, .32), size=.6)], blur=.5),
    sh(AT, "d1far", "hill", push(*LAMPCAM, "he is on the ground, and the hill has only begun", to=((-5.0, -8.8, 1.5), (.6, 1.8, 3.65), 24), t=(.24, 1.)), Y((-1.2, "b1_down", *FALL), (.14, "b1_pull", *FALL, .50), (.98, "b1_spent", *FALL, .34)), wear=NEW, fingers=dict(Y=("R", 1.)), fx=[dict(k="breath", who="Y", t=.2, dur=2)]),
]
