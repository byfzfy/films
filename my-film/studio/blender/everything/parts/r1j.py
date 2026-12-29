"""Part r1j: the scenes alone1, alone2, alone3, again. Everything in ../shots.py can be used here as it is. New names begin with r1j_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
POSES = dict(
    # her: fourteen steps of 1.2635 m, so the left foot is the one that has just landed
    r1j_easy=P_(lean=.04, curl=-.35, nod=-.05, feet=two((0, .055, 0), (-1.330, -.055, .07)), toe=(0, .8)))
# four different mornings in the same picture: only the weather changes at the cuts (match cut), that is why each one has later=
SHOTS = [
    sh(word("s27", None, -.1), "alone1", "hill", ride("Y", (.45, -4.3, 1.05), (-.20, 0, 1.02), 43, "the same picture on every morning, only the empty road stays"), dict(Y=go(3., -14., 2.9, 0, "b8_drive")), look="hillrain", gait=dict(Y="run"), feet=WORN, eyes=dict(Y=[(0, b16_BACK), (1.35, None)]), fx=[hillrain(), breath(every=.7)], blur=.3, later="the first of nine mornings"),
    sh(word("s27", "nobody", -1.2), "alone2", "hill", ride("Y", (.45, -4.3, 1.05), (-.20, 0, 1.02), 43, "the same picture, another weather, nobody behind him"), dict(Y=go(3., -14., 2.7, 0, "b16_wind")), look=("hillwind", "hillfog", -300., 260.), gait=dict(Y="run"), feet=WORN, wind=(-1.3, .2), eyes=dict(Y=[(0, None), (.40, b16_BACK)]), fx=[dict(k="leaves", n=170, at=(-12.5, -.6, 0), box=(6, 2, -6.5))], blur=.3, later="another morning, wind"),
    sh(word("s27", "nobody", -.1), "alone3", "hill", ride("Y", (.45, -4.3, 1.05), (-.20, 0, 1.02), 43, "the same picture for the third time, he stops looking round"), dict(Y=go(3., -14., 2.4, 0, "b16_sunk")), look="hillclear", gait=dict(Y="run"), feet=WORN, eyes=dict(Y=[(0, (-20., -5., 4.)), (.55, (-6., 0., -6.))]), fx=[breath(every=.7)], blur=.3, later="another morning, clear"),
    sh(word("s27", "Then", -.1), "again", "hill",
       b9_beside("R", 4.5, [(0, (2.3, -4.6, 1.75), (1.9, 0, 1.55), 34), (2.0, (.5, -4.0, 1.10), (.2, 0, 1.08), 34), (3.8, (.3, -4.0, 1.10), (.0, 0, 1.08), 34), (6.0, (-1.45, -5.6, .85), (-1.75, 0, .58), 34)], (9., 1.), "she comes into the same picture as if nothing had happened, and for six steps they share it"),
       # her wave starts after 14 steps, when the left hand swings forward anyway: after 13 it was behind her and had to jump up
       dict(Y=[(-.80, "b8_drive", -16.4, .25, 0), (-.80, "b17_even", -8.3, .25, 0, 2.7), (1.90, "b17_spent", -.26, .25, 0, 1.914), (3.814, "b17_spent", 8.70, .25, 0, 3.2)],
            R=[(-.80, "b8_proud", -19.8, -.40, 0), (-.80, "r1j_easy", -2.112, -.40, 0, 4.0923), (3.2923, "b17_wave", 12.96, -.40, 0, 3.5077)]),
       look="hillclear", gait=dict(Y="run", R="run"), feet=WORN, eyes=dict(Y=[(.9, (5., -37., -1.6)), (2.2, (24., -26., 1.)), (3.1, (40., -10., 14.)), (4.3, (60., -4., 24.))], R=[(2.4, (0., 40., 0.)), (3.4, None)]), fx=[breath(every=.7), breath("R", every=1.1)], blur=.3, later="the morning she is back"),
]
