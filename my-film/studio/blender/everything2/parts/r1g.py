"""Part r1g: the scenes onecup, cry, eggs, church. Everything in ../shots.py can be used here as it is. New names begin with r1g_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# ---- eggs: two boiled eggs, each a thing of its own (small white balls), so that one after the other goes from the plate to his mouth
r1g_L = (.40, .20, .86)
r1g_POSES = dict(
    r1g_fork=P(**b12_SIT, lean=.20, curl=.3, nod=.32, hands=[r1g_L, (.32, -.07, 1.04)]),
    r1g_dig=P(**b12_SIT, lean=.24, curl=.3, nod=.36, hands=[r1g_L, (.344, -.06, 1.025)]),        # the nearer egg
    r1g_dig2=P(**b12_SIT, lean=.27, curl=.3, nod=.36, hands=[r1g_L, (.454, -.06, 1.025)]),        # the farther one
    r1g_bite=P(**b12_SIT, lean=.26, curl=.2, nod=.08, hands=[r1g_L, (.62, -.09, 1.06)]),        # the head comes to meet the fork, the glove stays in front of the face
    r1g_chew=P(**b12_SIT, lean=.12, curl=.2, nod=.20, hands=[r1g_L, (.60, -.16, .99)]),
    # ---- church: the mourners live, their right hands hold still because the umbrellas hang on them
    r1g_umb=P(lean=.04, curl=.8, nod=.50, hands=two((.06, .19, .80), (.43, -.17, 1.16))),       # like y_bowu, but the stick of the umbrella stands in front of the head and not in it
    r1g_glance=P(lean=.02, curl=.4, nod=.12, yaw=-.95, tw=-.20, hands=two((.06, .19, .80), (.43, -.17, 1.16))),
    r1g_cold=P(hip=(-.02, .02, .89), lean=.06, curl=1.0, nod=.56, hands=two((.22, .02, 1.10), (.45, -.17, 1.16))),
    r1g_sigh=P(hip=(.0, -.02, .90), lean=.0, curl=.4, nod=.28, hands=two((.08, .20, .82), (.43, -.17, 1.17))),
    r1g_tear=P(lean=.06, curl=.8, nod=.48, hands=[(.18, .06, .94), (.26, -.10, 1.40)]),
    r1g_tear1=P(lean=.08, curl=.9, nod=.52, hands=[(.18, .06, .95), (.25, -.04, 1.42)]),
    r1g_sob=P(lean=.10, curl=1.05, nod=.62, hands=[(.18, .06, .98), (.18, -.06, 1.00)]))
r1g_reg = [A.POSES.update(r1g_POSES), SMO.BUSY.update(r1g_POSES)]
def r1g_tool(a, far=.10): return ("Y", "hangR", TR((math.sin(a) * far, 0, math.cos(a) * far)) @ RY(a))      # the handle ends inside the fist
def r1g_on(a): return ("Y", "hangR", TR((math.sin(a) * .265, 0, math.cos(a) * .265)) @ RY(a))      # an egg on the tines
def r1g_eaten(x, t0, t1, d, t2): return [(0, (x, .50, .820)), (t0, r1g_on(2.28), .07), (t1, r1g_on(-.80), d), (t2, AWAY)]
SHOTS = [
    sh(word("s27", None, -.1), "onecup", "kitchen", push(*b11_TABLE, "first the same picture without him, then we go to the chair where he always sat", to=((-1.36, -.95, 1.10), (-1.24, .55, .92), 36), t=(.02, 1.06), hand=0), dict(), look="kitcold", later="another winter: Grandpa is gone", show=("caphook",), pane="winter", clock=[(0, 8.62), (4.0, 8.92)], lay=dict(cup1=[(0, b11_OWN)]), size=dict(cup1=1.3), fx=[dict(k="motes", n=90, col="#ffffff"), dict(k="panefall", kind="snow", t=0, n=60)]),
    sh(word("s28", None, -.1), "cry", "kitchen", hold(*C_CRY, "the hours run over him and he does not move from the spot, nobody can help"),
       dict(Y=[st("w_sob", *FLOOR), (1.12, "b12_shk", *FLOOR, .45)]), look="kitnight", later="the night after", show=("caphook",), clock=[(0, 1.4), (1.05, 4.0)]),
    sh(word("s29", None, -.35), "eggs", "kitchen", hold((-1.55, -1.60, 1.62), (-2.20, .50, 1.11), 60, "good appetite is the most frightening thing in this kitchen"),
       dict(Y=[st("r1g_fork", *SEATL), (.10, "r1g_dig", *SEATL, .28), (.45, "r1g_bite", *SEATL, .40), (.88, "r1g_chew", *SEATL, .24), (1.15, "r1g_dig2", *SEATL, .36), (1.55, "r1g_bite", *SEATL, .36), (1.94, "r1g_chew", *SEATL, .22), (2.18, "b12_wipe0", *SEATL, .34), (2.54, "b12_wipe1", *SEATL, .22), (2.78, "b12_wipe2", *SEATL, .24), (3.04, "b12_wipe0", *SEATL, .2)]),
       look="kitmorn", later="the next morning", fire=0, pane="day", show=("caphook", "plate0"), clock=7, z=dict(Y=-.03),
       hold=dict(fork=[(0, r1g_tool(2.28)), (.45, r1g_tool(-.80), .40), (1.15, r1g_tool(2.28), .36), (1.55, r1g_tool(-.80), .36), (2.18, r1g_tool(1.75), .34)], bread=[(0, ("Y", "hangL", TR((.045, -.01, -.04)) @ RY(2.3)))],
                 snowball1=r1g_eaten(-2.075, .37, .45, .40, .92), snowball2=r1g_eaten(-1.965,1.47, 1.55, .36, 1.98)),
       size=dict(fork=1.5, snowball1=[(0, .58), (.80, .58), (.92, .15)], snowball2=[(0, .58), (1.86, .58), (1.98, .15)]), fx=[dict(k="motes", n=24)]),
    sh(word("s30", None, -2.4), "church", "yard", track("Y", "he walks to his grandfather's grave like to a bus stop", off=(.75, -3.85, .20), h=1.10, lens=36), dict(
        Y=[st("b13_walk", -2.5, 0, 0), (-.7, "b13_walk", b13_X, 0, 0, 3.25), (2.62, "b13_down", b13_X, 0, 0, .45)],
        J=[st("b13_bow", 2.0, .35, 0), (.15, "r1g_tear", 2.0, .35, 0, .50), (.70, "r1g_tear1", 2.0, .35, 0, .30), (1.02, "r1g_tear", 2.0, .35, 0, .30), (1.40, "b13_bow", 2.0, .35, 0, .50), (2.00, "r1g_sob", 2.0, .35, 0, .28), (2.32, "b13_bow", 2.0, .35, 0, .50)],
        A=[st("r1g_umb", -.10, 1.2, 0), (.30, "r1g_glance", -.10, 1.2, 0, .45), (1.45, "r1g_umb", -.10, 1.2, 0, .55), (2.10, "r1g_sigh", -.10, 1.2, 0, .45), (2.60, "r1g_umb", -.10, 1.2, 0, .45)],
        B=[st("r1g_umb", 1.78, 1.60, 0), (.05, "r1g_cold", 1.78, 1.60, 0, .55), (.75, "r1g_sigh", 1.78, 1.60, 0, .60), (1.50, "r1g_cold", 1.78, 1.60, 0, .55), (2.25, "r1g_umb", 1.78, 1.60, 0, .60)]), hold=b13_umb(), fx=[snow(80), breath("Y")]),
]
