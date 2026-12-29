"""Part b22: the scenes hatby, pain, sleeve, grip. Everything in ../shots.py can be used here as it is. New names begin with b22_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b22_SW = dict(hip=(0, 0, .92), toe=(1.3, 1.3))
b22_UP, b22_DN = two((-.74, .10, 1.08), (-.76, -.10, .80)), two((-.76, .10, .80), (-.74, -.10, 1.08))                       # the two halves of a leg kick
b22_out = P(**b22_SW, lean=1.30, nod=-.85, hands=two((.10, .32, .86), (1.04, -.10, 1.08)), feet=b22_UP)                    # the right hand far out in front
b22_out2 = P(**b22_SW, lean=1.30, nod=-.82, hands=two((.12, .32, .85), (1.04, -.08, 1.10)), feet=b22_UP)                   # the same, the hand shakes
b22_POSES = dict(
    b22_a=P(**b22_SW, lean=1.28, nod=-.85, hands=two((.86, .26, 1.14), (1.00, -.10, 1.07)), feet=b22_UP),                  # the left arm reaches forward
    b22_b=P(**b22_SW, lean=1.34, nod=-.88, hands=two((.02, .40, .84), (1.04, -.10, 1.10)), feet=b22_DN),                   # and has pulled him along
    b22_jerk=P(hip=(0, 0, .92), lean=.95, curl=-.2, nod=-.60, hands=two((.50, .24, 1.12), (.60, -.14, 1.22)), feet=two((-.60, .10, .72), (-.50, -.10, .56)), toe=(1.1, 1.1)),            # the hand snaps back
    b22_fold=P(hip=(0, 0, .92), lean=1.08, curl=1.5, nod=.55, hands=two((.38, -.02, .90), (.36, -.12, 1.00)), feet=two((-.10, .10, .38), (-.02, -.10, .32)), toe=(.9, .9)),             # bent double, the left hand round the right wrist
    b22_fold2=P(hip=(0, 0, .92), lean=1.13, curl=1.5, nod=.62, hands=two((.35, -.02, .92), (.33, -.12, 1.02)), feet=two((-.06, .10, .41), (.02, -.10, .35)), toe=(.9, .9)),
    b22_half=P(hip=(0, 0, .92), lean=1.12, curl=.5, nod=-.45, hands=two((.56, -.02, 1.02), (.70, -.13, 1.08)), feet=two((-.50, .10, .62), (-.44, -.10, .48)), toe=(1.1, 1.1)),          # the head comes up, the left hand pushes the right one forward
    b22_out=b22_out, b22_out2=b22_out2,
    b22_back=P(**b22_SW, lean=1.28, nod=-.82, hands=two((.12, .32, .86), (.98, -.10, 1.10)), feet=b22_DN),                 # takes a breath before the last bit
    b22_given=P(hip=(0, 0, .92), lean=.10, curl=.3, nod=.45, hands=two((.30, .20, .98), (.62, -.06, 1.24)), feet=two((-.12, .10, .12), (-.22, -.10, .20)), toe=(.9, .9)),              # she hangs in the water, the hand in front of her
    b22_given2=P(hip=(0, 0, .92), lean=.12, curl=.3, nod=.49, hands=two((.29, .21, .96), (.60, -.05, 1.20)), feet=two((-.16, .10, .14), (-.18, -.10, .18)), toe=(.9, .9)))
b22_reg = [A.POSES.update(b22_POSES), A.AIRY.update(b22_POSES), SMO.BUSY.update(b22_POSES)]                                  # nobody walks here: all of them hang in the water
def b22_shake(p, q, t0, t1, x0, x1, per=.10):
    """small quick shaking between two poses while the body drifts from x0 to x1"""
    n = int(round((t1 - t0) / per)); return [(round(t0 + per * i, 3), (q, p)[i % 2], round(x0 + (x1 - x0) * (i + 1) / n, 3), 0, 0, per) for i in range(n)]
SHOTS = [
    sh(sec(309), "hatby", "under", travel([(0, (9.10, -2.6, 1.62), (9.10, 0, 1.62), 60), (.45, (9.20, -2.6, 1.64), (9.20, 0, 1.64), 60), (1, (10.25, -2.6, 1.48), (10.25, 0, 1.48), 60)], "a piece of her comes by, and he does not stop"),
       dict(Y=[st("u_reach", 8.0, 0, 0), (0, "b22_a", 8.25, 0, 0, .55), (.55, "b22_b", 8.55, 0, 0, .50), (1.05, "b22_a", 8.85, 0, 0, .45), (1.50, "b22_b", 9.45, 0, 0, .40), (1.90, "b22_a", 9.93, 0, 0, .32), (2.22, "b22_b", 10.45, 0, 0, .34)]),
       z=dict(Y=[(0, .45), (1.2, .40), (2.5, .28)]), glove=dict(Y=0), ache=[(0, .8), (.6, 1.5), (1.4, .9), (2.5, .9)], fingers=dict(Y="open"),
       lay=dict(hat=[(0, (10.15, .02, 1.78, 15, 25, 0)), (.75, (9.37, .02, 1.88, 25, 5, 25)), (1.05, (9.16, .02, 2.13, 30, -15, 40)), (1.5, (8.80, .0, 2.09, 40, -30, 60)), (2.6, (7.9, -.05, 1.90, 60, -50, 100))]), fx=[drift()]),
    sh(sec(311.5), "pain", "under", push((10.65, -2.5, 1.26), (10.65, 0, 1.26), 62, "it hurts so much that he stops, and goes on anyway", to=((10.95, -2.25, 1.28), (10.95, 0, 1.28), 62)),
       dict(Y=[st("b22_b", 10.30, 0, 0), (-.05, "b22_a", 10.44, 0, 0, .30), (.25, "b22_jerk", 10.48, 0, 0, .14), (.39, "b22_fold", 10.52, 0, 0, .30)] + b22_shake("b22_fold", "b22_fold2", .70, 1.30, 10.52, 10.55) + [(1.30, "b22_half", 10.60, 0, 0, .38), (1.68, "b22_out", 10.72, 0, 0, .42)] + b22_shake("b22_out", "b22_out2", 2.10, 2.70, 10.72, 10.75)),
       z=dict(Y=[(0, .28), (.4, .30), (1.3, .24), (2.5, .26)]), glove=dict(Y=0), ache=[(0, .9), (.22, .9), (.32, 1.7), (.7, 1.1), (1.0, 1.3), (1.3, 1.0), (2.2, 1.7)], fingers=dict(Y="open"), fx=[drift(), bub((11.05, .55, 1.40), 18, t=.35)]),
    sh(sec(314), "sleeve", "under", push((11.98, -1.12, 1.00), (11.50, 0, 1.22), 50, "at the edge of his light there is a hand", by=.08),
       dict(Y=[(-1, "b22_out", 9.30, 0, 0), (-.2, "b22_out", 10.42, 0, 0, 1.0)] + b22_shake("b22_out", "b22_out2", .80, 2.40, 10.42, 10.62, .16), J=[st("b22_given", 12.62, .04, 180), (-.3, "b22_given2", 12.63, .04, 180, 1.1), (.8, "b22_given", 12.62, .04, 180, 1.1)]),
       look="undergrip", z=dict(Y=.12, J=.02), glove=dict(Y=0), hatoff=dict(J=1), ache=1.1, fingers=dict(Y="open", J="open"), fx=[drift()]),
    sh(sec(316), "grip", "under", hold(*GRIPCAM(DEEP), "the same picture as when they were six"),
       dict(Y=[st("b22_out", 10.62, 0, 0), (0, "b22_back", 10.61, 0, 0, .36), (.36, "b22_out", 10.90, 0, 0, .22), (.70, "b22_back", 10.94, 0, 0, .50)], J=[st("b22_given", 12.62, .04, 180)]),
       look="undergrip", z=dict(Y=.12, J=.02), cling=dict(Y=[(.60, 9, "R", (11.97, -.03, 1.22))], J=[(.60, .66, "R", (12.08, .05, 1.23)), (.78, 9, "R", (12.05, .05, 1.22))]),
       glove=dict(Y=0), hatoff=dict(J=1), ache=[(0, 1.1), (.6, 1.3), (1.0, 1.0)], fingers=dict(Y=[(0, "open"), (.62, "grip")], J="open"), fx=[drift(still=.65), bub((12, 0, .9), 10, still=.65)]),
]
