"""Part r1b: the scenes pullback, steady, notcold, leans, smoke, juno. Everything in ../shots.py can be used here as it is. New names begin with r1b_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# Grandpa cuts the bread at the left end of the counter: at the table he stood right behind the chair and it looked as if it went through him
r1b_COUNTER = (.60, 1.95, 0); r1b_BREAD = (1.04, 1.93, .912, 0, 0, 90)
r1b_POSES = dict(r1b_slice0=b3_P(lean=.12, curl=.5, nod=.34, hands=[(.42, .11, 1.01), (.40, -.08, 1.15)]), r1b_slice1=b3_P(lean=.16, curl=.6, nod=.38, hands=[(.42, .11, 1.01), (.47, -.06, 1.03)]))
r1b_reg = [A.POSES.update(r1b_POSES), SMO.BUSY.update(r1b_POSES)]
SHOTS = [
    sh(word("s3", "and", -.1), "pullback", "lake", push((1.95, -2.45, .42), (.50, 0, .62), 46, "he understands what his strength would do", by=.20, t=(.12, .85)),
       dict(Y=[st("b2_high", b2_X, 0, 0), (.04, "b2_wind", b2_X, 0, 0, .34), (.44, "b2_stop", b2_X, 0, 0, .18), (.98, "b2_back", b2_X, 0, 0, .50), (1.50, "b2_catch", b2_X, 0, 0, .34), (1.95, "b2_hold", b2_X, 0, 0, .55), (2.90, "b2_stare", b2_X, 0, 0, .90)]),
       z=dict(Y=INW), focus="Y", fstop=5.6, fx=[snow(90), breath("Y", .9), dict(k="ring", flat=1, t=.62, at=(.35, -.05, -.17), size=.45, dur=1.4, col="#7f9cba")]),
    sh(word("s4", None, -.1), "steady", "lake", hold((1.72, -1.12, .46), (.80, 0, .17), 52, "two hands that should shake and do not"),
       dict(Y=[st("b2_edge0", b2_X, 0, 0), (.25, "b2_edge1", b2_X, 0, 0, 1.5)]), z=dict(Y=INW), cling=dict(Y=[(-1, 99, "both", ((b2_X + .60, .17, .08), (b2_X + .60, -.17, .08)))]),
       lay={f"snowball{i + 1}": b2_flake(*q[:4]) for i, q in enumerate(b2_FL)}, size={f"snowball{i + 1}": q[4] for i, q in enumerate(b2_FL)},
       fx=[snow(130), breath("Y", 1.2, size=.8)], fstop=3.2, focus=(.92, -.14, .10)),
    sh(word("s4", "You", -.1), "notcold", "lake", push((1.90, -2.35, .72), (.52, 0, .50), 50, "the thing that should save him is the thing that is wrong", by=.14),
       dict(Y=[st("b2_edge1", b2_X, 0, 0), (.15, "b2_lift", b2_X, 0, 0, .55), (.95, "b2_turn", b2_X, 0, 0, .50), (1.75, "b2_turn2", b2_X, 0, 0, .55), (2.62, "b2_cock", b2_X, 0, 0, .42), (3.04, "b2_wind", b2_X, 0, 0, .75), (3.94, "b2_swing", b2_X, 0, 0, .30), (4.20, "b2_strike", b2_X, 0, 0, .46)]),
       z=dict(Y=INW), focus="Y", fstop=5.6, fx=[snow(90), breath("Y", 1.4)]),
    sh(word("s7", None, -.1), "leans", "kitchen", hold((-.40, -2.60, 1.10), (.62, .50, .90), 46, "he leans on fire as if it were a table"),
       dict(YK=[st("b3_lean", *ATSTOVE), (.10, "b3_leanlow", *ATSTOVE, .45), (.85, "b3_leanlook", *ATSTOVE, .45)], G=[st("r1b_slice0", *r1b_COUNTER)] + [(round(.05 + .35 * i, 2), f"r1b_slice{(i + 1) % 2}", *r1b_COUNTER, .28) for i in range(5)]), look="kitmorn", fire=.5,
       lay=dict(bread=[(0, r1b_BREAD)]), fx=[dict(k="smoke", t=.7, at=("YK", "R"), size=.55, n=5, col="#c4c0c8")]),
    sh(word("s7", "and", -.1), "smoke", "kitchen", travel([(0, (1.72, -1.75, 1.22), (.62, .55, .92), 40), (.30, (1.70, -1.80, 1.22), (.60, .55, .92), 40), (.62, (1.35, -2.25, 1.25), (.40, .47, .96), 41), (1, (1.30, -2.15, 1.25), (.42, .47, .98), 42)], "we stand at the hot stove and see Grandpa come for him", hand=.1),
       dict(YK=[st("b3_leanlook", *ATSTOVE), (.30, "b3_ask", *ATSTOVE, .35), (1.45, "b3_leanlook", *ATSTOVE, .35), (2.62, "b3_kick", .55, .47, 0, .55), (3.25, "s_hang", .55, .47, 0, .45), (3.90, "b3_dangle", .55, .47, 0, .45)],
            G=[st("r1b_slice1", *r1b_COUNTER), (.02, "stand", *r1b_COUNTER, .22), (.20, "stand", -.25, 1.50, -40, .92),(1.15, "b3_gshock", -.25, 1.50, -40, .24), (1.58, "b3_greach", .22, .47, 0, .78), (2.36, "b3_ggrab", .24, .47, 0, .22), (2.62, "b3_glift", -.10, .47, 0, .55), (3.45, "b3_gsee", -.10, .47, 0, .5)]),
       z=dict(YK=[(0, 0), (2.62, 0), (3.17, .30), (3.6, .28)]), ride=dict(YK=dict(t=2.62)), look="kitmorn", fire=.5, lay=dict(bread=[(0, r1b_BREAD)]), fx=[dict(k="smoke", t=-3, at=("YK", "R"), size=.75, n=7, col="#c4c0c8")]),
    sh(word("s8", None, -.1), "juno", "kitchen", push((-.10, -2.35, 1.05), (.24, .35, .72), 66, "a new friend and a new notebook", by=.08),
       dict(JK=[st("b4_hug", *STOOL, 0), (.22, "b4_lay", *STOOL, 0, .42), (.78, "b4_open", *STOOL, 0, .28), (1.16, "b4_ear", *STOOL, 0, .32), (1.58, "b4_write", *STOOL, 0, .36)],
            YK=[st("b4_wait", .76, .30, 180), (.62, "b4_peek", .76, .30, 180, .50), (1.45, "b4_peek2", .76, .30, 180, .50)]),
       look="kitmorn", show=("stool",), z=dict(JK=ZST), hold=dict(nbclosed=[(0, ("JK", "both", NBC)), (.22, ("JK", "both", NB), .42), (.86, AWAY)], nbblank=[(0, AWAY), (.86, ("JK", "both", NB))], pencil=[(0, ("JK", "head", b4_EAR)), (1.46, ("JK", "R", PENCIL), .10)]), size=dict(nbclosed=KID, nbblank=KID)),
]
