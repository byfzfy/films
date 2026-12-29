"""Part b3: the scenes stove, bucket, allnight, leans, smoke. Everything in ../shots.py can be used here as it is. New names begin with b3_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
def b3_P(**k): return P(**{"hip": (0, 0, .885), "feet": [(.02, .15, 0), (-.02, -.15, 0)], **k})
# ---- places. Child .66, Grandpa .97: metres of the room -> metres of the pose
b3_BED = (0, 2.02, 180); b3_CHAIR = (1.42, 1.35, 180); b3_TABLE = (-1.0, 1.15, 215); b3_BREAD = (-1.42, .87, .782, 0, 0, 30); b3_KNEEL = (.98, -.10, 180)
def b3_win(x, z): return (-x / .66, -(2.315 - 2.02) / .66, (z - .50) / .66)           # his hand on the frosted glass
b3_LIE = dict(hip=(0, 0, .13), lean=-1.50, el=[(0, 1, .5), (.2, -.6, -.5)])
b3_LEG = dict(hip=(.02, -.03, .86), feet=[(.16, -.03, 0), (.0, -.10, 0)], el=[(-.35, 1, 0), (-.3, -.4, -.8)])   # legs crossed, one hand on the plate
b3_PLATE = (.58, -.10, 1.15)
b3_SIT = dict(hip=(-.05, 0, .15), feet=[(.34, .24, 0), (.30, .06, 0)])
b3_KN = dict(hip=(-.05, 0, .48), feet=[(.27, .11, 0), (-.42, -.11, .02)], toe=(0, .9))
POSES = dict(
    # ---- the stove hurts
    b3_high=b3_P(lean=.08, nod=.16, hands=[(.10, .20, .92), (.44, -.12, 1.44)]),
    b3_near=b3_P(lean=.17, nod=.24, hands=[(.10, .20, .92), (.58, -.09, 1.235)]),
    b3_peek=b3_P(lean=.24, curl=.3, nod=.30, hands=[(.14, .20, .96), (.61, -.08, 1.215)]),
    b3_snap=b3_P(hip=(-.10, 0, .82), lean=-.16, nod=-.22, hands=[(.26, .28, 1.24), (.24, -.22, 1.56)]),
    b3_clutch=b3_P(hip=(-.12, 0, .76), lean=.52, curl=1.3, nod=.50, hands=[(.25, .04, .98), (.26, -.05, 1.03)]),
    b3_rock=b3_P(hip=(-.12, 0, .80), lean=.36, curl=1.0, nod=.28, tilt=.10, hands=[(.22, .04, 1.05), (.23, -.05, 1.10)]),
    b3_stamp=b3_P(hip=(-.08, .04, .82), lean=.46, curl=1.2, nod=.44, tilt=-.10, feet=[(.02, .15, 0), (.06, -.13, .16)], hands=[(.24, .04, 1.00), (.25, -.05, 1.05)]),
    # ---- the bucket
    b3_dip=b3_P(**b3_SIT, lean=.24, curl=.9, nod=.42, hands=[(.18, .20, .40), (.44, -.36, .31)]),
    b3_dip2=b3_P(**b3_SIT, lean=.32, curl=1.1, nod=.52, hands=[(.20, .18, .42), (.46, -.34, .29)]),
    b3_dipup=b3_P(**b3_SIT, lean=.16, curl=.6, nod=-.06, tilt=.14, hands=[(.18, .20, .40), (.44, -.37, .31)]),
    b3_gkneel=b3_P(**b3_KN, lean=.34, curl=.5, nod=.24, hands=[(.25, .17, .60), (.22, -.14, .60)]),
    b3_ghand=b3_P(**b3_KN, lean=.60, curl=.5, nod=.14, el=[(-.4, 1, .1), (-.4, -1, -.2)], hands=[(.57, .235, .44), (.24, -.14, .58)]),
    b3_gpat=b3_P(**b3_KN, lean=.56, curl=.5, nod=.20, el=[(-.4, 1, .1), (-.4, -1, -.2)], hands=[(.56, .245, .50), (.24, -.14, .58)]),
    # ---- the night
    b3_night=b3_P(**b3_LIE, feet=[(.78, .12, .02), (.62, -.10, .02)], yaw=-.75, nod=.10, hands=[(-.22, .10, .30), b3_win(.20, .90)]),
    b3_night2=b3_P(**b3_LIE, feet=[(.74, .13, .02), (.66, -.10, .02)], yaw=-.55, nod=.16, hands=[(-.21, .09, .32), b3_win(.20, .895)]),
    b3_slide=b3_P(**b3_LIE, feet=[(.76, .12, .02), (.64, -.10, .02)], yaw=-.85, nod=.14, hands=[(-.22, .10, .30), b3_win(.205, .785)]),
    b3_doze=P(hip=(0, 0, .56), feet=[(.40, .11, 0), (.40, -.11, 0)], lean=.10, curl=.9, nod=.58, hands=[(.31, .17, .71), (.43, -.28, .885)]),
    b3_doze2=P(hip=(0, 0, .56), feet=[(.40, .11, 0), (.40, -.11, 0)], lean=.16, curl=1.2, nod=.80, tilt=.12, hands=[(.31, .17, .71), (.43, -.28, .885)]),
    # ---- the morning
    b3_lean=b3_P(**b3_LEG, lean=.12, side=.08, nod=.06, yaw=.15, hands=[(.03, .17, .98), b3_PLATE]),
    b3_leanlow=b3_P(**b3_LEG, lean=.19, side=.08, nod=.12, yaw=.10, hands=[(.03, .17, .98), b3_PLATE]),
    b3_leanlook=b3_P(**b3_LEG, lean=.10, side=.08, nod=-.06, yaw=1.15, tw=.25, hands=[(.03, .17, .98), b3_PLATE]),
    b3_ask=b3_P(**{**b3_LEG, "el": [(-.3, .8, -.5), (-.3, -.4, -.8)]}, lean=.06, side=.08, nod=-.12, yaw=1.15, tw=.30, hands=[(.10, .46, 1.22), b3_PLATE]),
    b3_slice0=b3_P(lean=.16, curl=.5, nod=.36, hands=[(.42, .11, .88), (.40, -.08, 1.02)]),
    b3_slice1=b3_P(lean=.20, curl=.6, nod=.40, hands=[(.42, .11, .88), (.47, -.06, .90)]),
    b3_gturn=b3_P(lean=.03, curl=.3, nod=.05, hands=[(.18, .20, .98), (.22, -.18, 1.02)]),
    b3_gshock=b3_P(hip=(-.08, 0, .84), lean=-.18, nod=-.05, hands=[(.26, .32, 1.34), (.28, -.32, 1.38)]),
    b3_greach=b3_P(hip=(0, 0, .85), lean=.36, nod=.10, hands=[(.30, .24, 1.08), (.56, -.04, 1.12)], feet=[(.24, .10, 0), (-.24, -.10, 0)]),
    b3_ggrab=b3_P(hip=(.02, 0, .84), lean=.42, nod=.16, hands=[(.28, .26, 1.02), (.635, .01, .97)], feet=[(.24, .10, 0), (-.24, -.10, 0)]),
    b3_glift=b3_P(hip=(-.06, 0, .87), lean=.02, nod=.02, hands=[(.16, .34, 1.02), (.60, .01, 1.26)], feet=[(.20, .13, 0), (-.20, -.13, 0)]),
    b3_gsee=b3_P(hip=(-.04, 0, .87), lean=.10, curl=.3, nod=.20, tilt=.12, hands=[(.14, .26, .92), (.60, .01, 1.255)], feet=[(.20, .13, 0), (-.20, -.13, 0)]),
    b3_kick=b3_P(hip=(0, 0, .88), lean=.10, curl=.5, nod=-.10, hands=[(.16, .44, 1.20), (.34, -.34, 1.30)], feet=[(.26, .09, .26), (-.16, -.09, .10)], toe=(.6, .8)),
    b3_dangle=b3_P(hip=(0, 0, .88), lean=.20, curl=.7, nod=.36, hands=[(.08, .30, .92), (.40, -.10, 1.24)], feet=[(-.06, .09, .12), (.10, -.09, .16)], toe=(.8, .8)))
BUSY = {"b3_high", "b3_near", "b3_peek", "b3_snap", "b3_clutch", "b3_rock", "b3_stamp", "b3_dip", "b3_dip2", "b3_dipup", "b3_gkneel", "b3_ghand", "b3_gpat", "b3_night", "b3_night2", "b3_slide", "b3_doze", "b3_doze2", "b3_lean", "b3_leanlow", "b3_leanlook", "b3_ask", "b3_slice0", "b3_slice1", "b3_gturn", "b3_gshock", "b3_greach", "b3_ggrab", "b3_glift", "b3_gsee", "b3_kick", "b3_dangle"}
SHOTS = [
    sh(sec(27), "stove", "kitchen", hold(*C_STOVE, "the same hand and the same movement, ten years earlier"),
       dict(YK=[st("b3_high", *ATSTOVE), (-.12, "b3_near", *ATSTOVE, .42), (.80, "b3_peek", *ATSTOVE, .45), (1.46, "s_touch", *ATSTOVE, .14), (1.84, "b3_snap", .84, .45, 0, .15), (2.06, "b3_clutch", .80, .45, 0, .24), (2.50, "b3_stamp", .80, .45, 0, .24), (2.80, "b3_clutch", .80, .45, 0, .24), (3.20, "b3_rock", .80, .45, 0, .34), (3.70, "b3_clutch", .80, .45, 0, .40)]), look="kitwarm", fire=.75),
    sh(word("s6", None, -1.2), "bucket", "kitchen", push((.52, -2.55, 1.02), (.68, -.05, .60), 47, "somebody stays with him while it hurts", by=.10),
       dict(YK=[st("b3_dip", .32, -.18, 0), (.15, "b3_dip2", .32, -.18, 0, .4), (.80, "b3_dip", .32, -.18, 0, .35), (1.25, "b3_dipup", .32, -.18, 0, .45)], G=[st("b3_gkneel", *b3_KNEEL), (.40, "b3_ghand", *b3_KNEEL, .5), (1.20, "b3_gpat", *b3_KNEEL, .25), (1.48, "b3_ghand", *b3_KNEEL, .28)]), look="kitwarm", fire=.75, lay=dict(bucket=[(0, (.63, -.42, 0))]), size=dict(bucket=.85)),
    sh(word("s6", "and", -.1), "allnight", "attic", hold((.05, -.45, 1.55), (.52, 1.80, .80), 43, "the whole night in one still picture: one is awake, one stays"),
       dict(YK=[st("b3_night", *b3_BED), (.30, "b3_night2", *b3_BED, 1.1), (1.55, "b3_slide", *b3_BED, 1.7)], G=[st("b3_doze", *b3_CHAIR), (.20, "b3_doze2", *b3_CHAIR, 1.3), (1.75, "b3_doze", *b3_CHAIR, .35), (2.25, "b3_doze2", *b3_CHAIR, 1.2)]), z=dict(YK=.50, G=-.03),
       lay=dict(glove=[(0, (.20, 2.42, .885, 0, 0, 0))]), size=dict(glove=.88)),
    sh(word("s7", None, -.1), "leans", "kitchen", hold((-.05, -2.80, 1.10), (.12, .50, .88), 45, "he leans on fire as if it were a table"),
       dict(YK=[st("b3_lean", *ATSTOVE), (.10, "b3_leanlow", *ATSTOVE, .45), (.85, "b3_leanlook", *ATSTOVE, .45)], G=[st("b3_slice0", *b3_TABLE), (.05, "b3_slice1", *b3_TABLE, .28), (.40, "b3_slice0", *b3_TABLE, .28), (.75, "b3_slice1", *b3_TABLE, .28), (1.10, "b3_slice0", *b3_TABLE, .28), (1.45, "b3_slice1", *b3_TABLE, .28)]), look="kitmorn", fire=.5,
       lay=dict(bread=[(0, b3_BREAD)]), fx=[dict(k="smoke", t=.7, at=("YK", "R"), size=.55, n=5, col="#c4c0c8")]),
    sh(word("s7", "and", -.1), "smoke", "kitchen", travel([(0, (1.72, -1.75, 1.22), (.62, .55, .92), 40), (.30, (1.70, -1.80, 1.22), (.60, .55, .92), 40), (.62, (1.35, -2.25, 1.25), (.40, .47, .96), 41), (1, (1.30, -2.15, 1.25), (.42, .47, .98), 42)], "we stand at the hot stove and see Grandpa come for him", hand=.1),
       dict(YK=[st("b3_leanlook", *ATSTOVE), (.30, "b3_ask", *ATSTOVE, .35), (1.45, "b3_leanlook", *ATSTOVE, .35), (2.62, "b3_kick", .55, .47, 0, .55), (3.25, "s_hang", .55, .47, 0, .45), (3.90, "b3_dangle", .55, .47, 0, .45)],
            G=[st("b3_slice1", *b3_TABLE), (.05, "b3_gturn", -.72, 1.26, -30, .60), (1.15, "b3_gshock", -.72, 1.26, -30, .24), (1.58, "b3_greach", .22, .47, 0, .78), (2.36, "b3_ggrab", .24, .47, 0, .22), (2.62, "b3_glift", -.10, .47, 0, .55), (3.45, "b3_gsee", -.10, .47, 0, .5)]),
       z=dict(YK=[(0, 0), (2.62, 0), (3.17, .30), (3.6, .28)]), look="kitmorn", fire=.5, lay=dict(bread=[(0, b3_BREAD)]), fx=[dict(k="smoke", t=-3, at=("YK", "R"), size=.75, n=7, col="#c4c0c8")]),
]
