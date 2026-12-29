"""Part r3b: the scenes drying. Everything in ../shots.py can be used here as it is. New names begin with r3b_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
SHOTS = [
    sh(sec(363.8), "drying", "kitchen", travel([(0, (1.555, .24, 1.517), (1.555, .50, 1.518), 45), (.32, (1.552, .20, 1.516), (1.552, .50, 1.517), 45), (1, *b26_END)], "the question mark has run away, and below it they sit"),
       dict(Y=b26_on(*b26_YB, "b26_hold", (0, "r1q_deep", .65), (.65, "b26_hold", .65), (1.3, "b26_smell", .7)), J=b26_on(*b26_JB, "b26_warm", (0, "r1q_rub", .45), (.45, "b26_warm", .45), (.90, "r1q_rub", .45), (1.35, "r1q_glance", .60), (2.05, "b26_warm", .55))), look="kitwarm", later="an evening in spring", blur=.5, hold=dict(cup=[(0, ("Y", "both", b26_CUP))]), fx=[dict(k="steam", t=0, at=("Y", "L"), size=.75, n=6)], **b26_KIT),
]
