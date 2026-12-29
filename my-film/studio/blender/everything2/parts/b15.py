"""Part b15: the scenes mean, leaves, begs, gone. Everything in ../shots.py can be used here as it is. New names begin with b15_ . See studio/tools/parts.py."""
import motion
from storykit import P, PO, sym
from cinema import *
b15_F = dict(feet=sym(.08, .13, 0)); b15_H = dict(hip=(.04, 0, .895), **b15_F)      # Y keeps his feet on the same two spots from "leaves" to "gone"
POSES = dict(
    b15_look=P(lean=.05, curl=.3, nod=-.10, hands=sym(.44, .16, 1.09), feet=A.APART),                                             # over the book into his face
    b15_shut=P(lean=.10, curl=.7, nod=.36, hands=two((.40, .045, 1.24), (.40, -.045, 1.24)), feet=A.APART),                         # the palms bring the two halves together
    b15_hug=P(lean=.12, curl=.8, nod=.36, hands=two((.235, .06, 1.20), (.235, -.05, 1.12)), feet=A.APART),
    b15_hug1=P(lean=.15, curl=1.0, nod=.52, hands=two((.235, .06, 1.18), (.235, -.05, 1.10)), feet=A.APART),
    b15_go=P(lean=.12, curl=.8, nod=.30, hands=two((.235, .06, 1.20), (.235, -.05, 1.12))),
    b15_half=P(lean=.02, curl=.4, nod=.04, yaw=-1.05, tw=-.30, hands=two((.235, .06, 1.20), (.235, -.05, 1.12))),                   # stops, the head comes round half way
    b15_still=P(**b15_H, lean=.04, nod=.08, hands=two((.10, .20, .84), (.08, -.20, .82))),
    b15_after=P(**b15_H, lean=.12, nod=-.04, hands=two((.14, .21, .86), (.13, -.21, .85))),                                         # leans after her, nothing more
    b15_hand=P(**b15_H, lean=.12, curl=.6, nod=.32, hands=two((.12, .20, .84), (.19, .00, 1.20))),
    b15_press=P(hip=(-.02, 0, .82), **b15_F, lean=.36, curl=1.1, nod=.45, hands=two((.24, .05, 1.02), (.25, -.04, 1.07))),
    b15_drop=P(hip=(-.24, 0, .52), **b15_F, lean=.62, curl=1.1, nod=.30, hands=two((.12, .06, .82), (.12, -.05, .87))),
    b15_rise=P(hip=(-.14, 0, .60), **b15_F, lean=.72, curl=.5, nod=-.05, hands=sym(.26, .17, .60)),                                 # hands push on the knees
    b15_up=P(**b15_H, lean=.03, nod=.0, hands=two((.10, .20, .84), (.12, -.24, .95))),
    b15_brush=P(**b15_H, lean=.08, nod=.22, hands=two((.10, .20, .84), (.20, -.17, 1.80))),
    b15_brush1=P(**b15_H, lean=.12, nod=.34, hands=two((.12, .22, .86), (.02, -.24, 1.78))),
    b15_stretch=P(**b15_H, lean=-.10, curl=-.5, nod=-.20, hands=sym(.0, .27, 1.88)),
    b15_stretch1=P(**b15_H, lean=-.14, curl=-.6, nod=-.28, hands=sym(-.05, .34, 1.86)),
)
BUSY = {"b15_look", "b15_shut", "b15_hug", "b15_hug1", "b15_go", "b15_half", "b15_still", "b15_after", "b15_hand", "b15_press", "b15_drop", "b15_rise", "b15_up", "b15_brush", "b15_brush1", "b15_stretch", "b15_stretch1"}
b15_reg = [SMO.BUSY.update({"b15_go", "b15_half", "b15_hug", "b15_hug1"})]      # both arms hold the notebook while she walks, they do not swing
b15_PI = 3.14159265
b15_NBC = TR((-.045, 0, .0)) @ NBC                                  # closed, flat between her chest and her hands
# the book really folds: two halves turn around the spine while the palms come together
def b15_leaf(side, a, d): return TR((.07 - d * -.68, 0, .02 - d * .73)) @ RY(-.75) @ RX(side * a) @ TR((0, side * .11, 0)) @ RX(b15_PI if side > 0 else 0)
def b15_fold(t, side, last): return [(0, AWAY), (t, ("J", "both", b15_leaf(side, 0, 0))), (t + .001, ("J", "both", b15_leaf(side, b15_PI / 2 - .05, .11)), .30), last]
# her footprints come one by one, each when her foot has left it (the same places as the finished row)
def b15_prints(when): return [dict(k="ring", t=t, at=(.75 + .42 * i + o, .02 + .11 * (1 if i % 2 else -1), -.02), size=1.25, dur=1e6, flat=1, col="#6c80b0") for i, t in enumerate(when) for o in (-.045, .045)]
# snow on him: balls that sit inside head and back and only look out at the top
b15_ON = dict(snowball1=("Y", "head", TR((-.05, 0, .060))), snowball2=("Y", "back", TR((-.045, .03, .06))), snowball3=("Y", "back", TR((-.035, -.05, .10))))
b15_CAM = ((.30, -2.05, .95), (-.90, 0, .74), 42)
SHOTS = [
    sh(word("s35", "That's", -.1), "mean", "porch", push((-.20, -2.05, 1.42), (.50, 0, 1.30), 52, "she looks at him once more, then she closes the book, and something else with it", by=.14),
       dict(J=[st("p_take", *STEPJ), (.10, "b15_look", *STEPJ, .35), (1.05, "b15_shut", *STEPJ, .30), (1.50, "b15_hug", *STEPJ, .42), (1.95, "b15_hug1", *STEPJ, .45)]),
       hold=dict(nbfull=[(0, ("J", "both", NB)), (1.05, AWAY)], nbclosed1=b15_fold(1.05, 1, (1.50, ("J", "both", b15_NBC), .42)), nbclosed2=b15_fold(1.05, -1, (1.42, AWAY))), fx=[snow(60), breath("J")]),
    sh(word("s36", None, -1.6), "leaves", "porch", hold((-2.0, -1.90, 1.75), (1.35, .28, 1.05), 46, "she stops once and gives him a last chance, and he does nothing"),
       dict(Y=[st("b15_still", *STEPY), (.75, "b15_after", *STEPY, .6), (2.60, "b15_hand", *STEPY, .45)],
            J=[st("b15_go", .45, 0, 20), (0, "b15_go", 1.95, .02, 4, 1.25), (1.27, "b15_half", 1.95, .02, 4, .30), (1.80, "b15_go", 1.95, .02, 4, .25), (2.05, "b15_go", 6.0, .05, 2, 2.70)]),
       z=dict(Y=.18), hold=dict(nbclosed=[(0, ("J", "both", b15_NBC))]), fx=[snow(80), *b15_prints((.45, .78, 1.10, 2.25, 2.52, 2.80, 3.08, 3.35))]),
    sh(word("s36", "And", 1.1), "begs", "porch", push((.55, -2.65, 1.05), (-.82, 0, 1.00), 42, "the pain comes, and he already knows how to get rid of it: we go down to him", to=b15_CAM, t=(.12, .85)),
       dict(Y=[st("b15_hand", *STEPY), (.12, "b15_press", *STEPY, .42), (.66, "b15_drop", *STEPY, .30), (.96, "p_step", *STEPY, .28), (1.40, "p_sob", *STEPY, .3)]), z=dict(Y=.18), show=("prints",),
       hold={k: [(0, w)] for k, w in b15_ON.items()}, size=dict(snowball1=[(0, 1.55), (3.1, 2.15)], snowball2=[(0, 1.0), (3.1, 1.75)], snowball3=[(0, .9), (3.1, 1.6)]), fx=[snow(110), breath("Y", .8)]),
    sh(word("s37", None, -.3), "gone", "porch", push(*b15_CAM, "the same place: only the light and the pain have changed; we get up with him", to=((.62, -2.80, 1.14), (-.85, 0, 1.12), 42), t=(.26, .62)),
       dict(Y=[st("p_step", *STEPY), (.25, "p_step1", *STEPY, 1.1), (1.55, "p_stepup", *STEPY, .50), (2.10, "b15_rise", *STEPY, .35), (2.45, "b15_up", *STEPY, .42), (2.90, "b15_brush", *STEPY, .26), (3.17, "b15_brush1", *STEPY, .24), (3.55, "b15_stretch", *STEPY, .50), (4.10, "b15_stretch1", *STEPY, .5)]),
       look=("porchnight", "porchmorn", .15, 1.5), z=dict(Y=.18), later="the night passes in one picture", show=("prints",), swap=[(.75, "prints", "b15_none")],
       hold=dict(snowball1=[(0, b15_ON["snowball1"]), (3.18, (-1.22, -.36, .41), .46, .36)], snowball2=[(0, b15_ON["snowball2"]), (2.42, (-1.16, .10, .40), .34, .03)], snowball3=[(0, b15_ON["snowball3"]), (2.36, (-1.14, -.22, .40), .34, .03)]),
       size=dict(snowball1=[(0, 2.15), (1.2, 2.40), (3.18, 2.40), (3.32, 1.25)], snowball2=[(0, 1.75), (1.2, 2.0), (2.42, 2.0), (2.56, 1.0)], snowball3=[(0, 1.6), (1.2, 1.9), (2.36, 1.9), (2.5, .85)]),
       fx=[snow(40), dict(k="dust", t=3.20, at=(-.72, -.12, 1.94), n=9, size=.55, col="#f4f8ff"), dict(k="dust", t=3.62, at=(-1.22, -.36, .37), n=7, size=.4, col="#f4f8ff"), dict(k="dust", t=2.40, at=(-1.0, -.05, 1.25), n=7, size=.4, col="#f4f8ff")]),
]
