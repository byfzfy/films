"""Part b4: the scenes juno, page1, dance, spoon. Everything in ../shots.py can be used here as it is. New names begin with b4_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
b4_SIT = dict(hip=(0, 0, .56), feet=A.SEAT)
b4_POSES = dict(
    # juno
    b4_hug=P(**b4_SIT, lean=.02, curl=.4, nod=.10, hands=sym(.24, .09, 1.04)),                                                   # the new notebook at her chest
    b4_lay=P(**b4_SIT, lean=.12, curl=.5, nod=.36, hands=sym(.42, .13, .84)),                                                    # down on her knees
    b4_open=P(**b4_SIT, lean=.10, curl=.4, nod=.34, hands=sym(.42, .36, .88)),
    b4_ear=P(**b4_SIT, lean=.06, curl=.3, nod=.12, tilt=-.06, hands=two((.42, .34, .88), (.10, -.36, 1.33))),                    # the pencil is behind her ear
    b4_wr0=P(**b4_SIT, lean=.16, curl=.6, nod=.42, hands=two((.42, .34, .87), (.42, -.12, .97))),
    b4_wr1=P(**b4_SIT, lean=.17, curl=.6, nod=.45, hands=two((.42, .34, .87), (.43, -.20, .96))),
    b4_wait=P(lean=.0, nod=.14, hands=sym(-.02, .22, .80), feet=A.APART),
    b4_peek=P(hip=(-.12, 0, .84), lean=.52, curl=.4, nod=.05, hands=sym(.16, .19, .56), feet=A.APART),                           # hands on his knees: what is she writing?
    b4_peek2=P(hip=(-.12, 0, .83), lean=.60, curl=.5, nod=.02, tilt=.10, hands=sym(.17, .19, .54), feet=A.APART),
    # page1
    b4_page=P(**b4_SIT, lean=-.04, curl=.2, nod=.30, hands=sym(.50, .50, .94)),
    b4_page2=P(**b4_SIT, lean=-.01, curl=.3, nod=.34, hands=sym(.50, .50, .94)),
    b4_byside=P(lean=.12, nod=.30, hands=two((.05, .20, .82), (.12, -.20, 1.02)), feet=two((-.30, .14, 0), (-.34, -.14, 0))),
    b4_tapup=P(wr=(None, (0, 0, -.35)), lean=.34, curl=.4, nod=.30, hands=two((.10, .22, .84), (.50, -.04, 1.16)), feet=two((-.30, .14, 0), (-.34, -.14, 0))),
    # dance
    b4_groove0=P(hip=(0, .06, .89), side=-.12, tilt=.12, nod=-.08, hands=two((.14, .46, 1.46), (.16, -.40, 1.22)), feet=A.APART),
    b4_groove1=P(hip=(0, -.06, .89), side=.12, tilt=-.12, nod=-.08, hands=two((.16, .40, 1.22), (.14, -.46, 1.46)), feet=A.APART),
    b4_grab=P(hip=(-.02, -.05, .88), lean=.02, side=.10, yaw=-.9, nod=.20, tw=-.25, hands=two((.12, .30, 1.06), (-.12, -.50, 1.24)), feet=A.APART),    # behind her the spoon stands in a cup on the stove
    b4_aim=P(hip=(-.02, 0, .90), lean=-.04, nod=.02, hands=two((.10, .26, .96), (.32, -.20, 1.30)), feet=A.STEP),
    b4_wide=P(lean=-.10, curl=-.4, nod=-.06, hands=sym(.16, .52, 1.22), feet=A.APART),
    # spoon
    b4_chest=P(lean=-.12, curl=-.6, nod=-.05, hands=sym(-.05, .26, .84), feet=A.APART),
    b4_chest2=P(hip=(.03, 0, .92), lean=-.02, curl=-.4, nod=.10, hands=sym(-.08, .26, .86), feet=A.APART),                      # again! and he holds his forehead out
    b4_poke=P(hip=(.10, 0, .86), lean=.35, nod=.02, hands=two((.04, .28, .98), (.58, -.10, 1.50)), feet=A.STEP),
    b4_ylaugh0=P(hip=(-.08, 0, .84), lean=.46, curl=.9, nod=.18, hands=sym(.24, .10, .96), feet=A.APART),
    b4_ylaugh1=P(hip=(-.08, 0, .87), lean=.36, curl=.6, nod=.02, hands=sym(.23, .10, 1.00), feet=A.APART),
    b4_jlaugh0=P(hip=(-.18, 0, .82), lean=.44, curl=.9, nod=.16, hands=two((.14, .06, .94), (.46, -.02, 1.44)), feet=A.STEP),
    b4_jlaugh1=P(hip=(-.18, 0, .85), lean=.34, curl=.6, nod=.0, hands=two((.13, .06, .98), (.46, -.02, 1.46)), feet=A.STEP))
b4_two = lambda a, b, d: ("loop", d, [(0, b4_POSES[a], "s"), (d / 2, b4_POSES[b], "s"), (d, b4_POSES[a], "s")])
b4_CLIPS = dict(b4_write=b4_two("b4_wr0", "b4_wr1", .50), b4_hold=b4_two("b4_page", "b4_page2", 2.2), b4_groove=b4_two("b4_groove0", "b4_groove1", .62), b4_ylaugh=b4_two("b4_ylaugh0", "b4_ylaugh1", .30), b4_jlaugh=b4_two("b4_jlaugh0", "b4_jlaugh1", .34))
b4_reg = [A.POSES.update(b4_POSES), A.POSES.update({k: dict(A.BASE, sig=str(v)) for k, v in b4_CLIPS.items()}), A.CLIPS.update(b4_CLIPS), SMO.BUSY.update({*b4_POSES, *b4_CLIPS})]
def b4_way(hand, keys, end=99, step=.066):
    """a hand goes through points of the world: [(second, (x, y, z)), ...], evenly"""
    o, t = [(-1 if keys[0][0] <= 0 else keys[0][0], end, hand, keys[0][1])], keys[0][0] + step
    while t < keys[-1][0] + step:
        i = max(j for j, k in enumerate(keys) if k[0] <= t); a, b = keys[i], keys[min(i + 1, len(keys) - 1)]; u = 0 if a is b else ss((t - a[0]) / (b[0] - a[0])); o.append((round(t, 3), end, hand, tuple(round(p + (q - p) * u, 4) for p, q in zip(a[1], b[1])))); t += step
    return o
b4_EAR = TR((.02, -.27, .05)) @ RY(PI / 2 - .25)
b4_SP, b4_SPUP = RY(PI / 2 - .22), RY(PI / 2 - .50)                                                   # the spoon points at him, whatever her wrist does
b4_Y, b4_J = (.15, -.20, 0), (1.00, -.20, 180)                                                      # where the two dance and laugh, just in front of the stove
SHOTS = [
    sh(word("s8", None, -.1), "juno", "kitchen", push((-.10, -2.35, 1.05), (.24, .35, .72), 66, "a new friend and a new notebook", by=.08),
       dict(JK=[st("b4_hug", *STOOL, 0), (.22, "b4_lay", *STOOL, 0, .42), (.78, "b4_open", *STOOL, 0, .28), (1.16, "b4_ear", *STOOL, 0, .32), (1.58, "b4_write", *STOOL, 0, .36)],
            YK=[st("b4_wait", .76, .30, 180), (.62, "b4_peek", .76, .30, 180, .50), (1.45, "b4_peek2", .76, .30, 180, .50)]),
       look="kitmorn", show=("stool",), z=dict(JK=ZST), hold=dict(nbclosed=[(0, ("JK", "both", NBC)), (.22, ("JK", "both", NB), .42), (.86, AWAY)], nbblank=[(0, AWAY), (.86, ("JK", "both", NB))], pencil=[(0, ("JK", "head", b4_EAR)), (1.46, ("JK", "R", PENCIL), .10)]), size=dict(nbclosed=KID, nbblank=KID)),
    sh(word("s8", "Things", -.1), "page1", "kitchen", push((.12, .28, 1.36), (.205, .28, .62), 54, "the rule gets its first line", by=.13),
       dict(JK=[st("b4_hold", -.25, .35, 0)], YK=[st("b4_byside", .12, -.34, 90), (1.95, "b4_tapup", .12, -.34, 90, .40)]),
       look="kitmorn", show=("stool",), z=dict(JK=.02), lay=dict(nbfront=[(0, (.17, .35, .62, 0, -7, 0))]), fingers=dict(YK="open", JK="open"), ache=.12,
       cling=dict(JK=[(-1, 99, "L", (.06, .675, .635))] + b4_way("R", [(0, (.165, .20, .675)), (1.05, (.160, .02, .675)), (1.45, (.165, .02, .69)), (1.80, (.06, .025, .635))]),
                  YK=b4_way("R", [(2.15, (.235, -.04, .80)), (2.42, (.248, .070, .690)), (2.60, (.245, .062, .755)), (2.76, (.248, .070, .690)), (3.05, (.246, .064, .720)), (3.30, (.248, .070, .690)), (3.70, (.246, .055, .690))])), fstop=5.6),
    sh(word("s9", None, -.1), "dance", "kitchen", orbit((.60, -.20, .78), "the happiest moment, the room turns with them", -30, 24, r=2.75, h=.80, z=(.28, .28), lens=56),
       dict(YK=[st("b4_groove", *b4_Y), (1.62, "b4_wide", *b4_Y, .35)], JK=[st("b4_groove1", *b4_J), (.1, "b4_groove", *b4_J, .2), (1.42, "b4_grab", *b4_J, .26), (1.86, "b4_aim", *b4_J, .34)]),
       look="kitwarm", jump=dict(YK=[(-.18, .40, .17), (.80, .38, .15)], JK=[(-.14, .40, .15), (.74, .38, .17)]),
       cling=dict(JK=[(1.62, 1.82, "R", (1.23, .135, .84))]), hold=dict(cup=[(0, (1.25, .22, .785, 90))], spoon=[(0, ("cup", TR((0, 0, .07)) @ RX(.18))), (1.74, ("JK", "hangR", b4_SP), .24)])),
    sh(word("s9", "It's", -.1), "spoon", "kitchen", push((.42, -2.70, 1.02), (.64, -.20, .80), 64, "the best rule in the world and the best friend for it", by=.14),
       dict(YK=[st("b4_wide", *b4_Y), (.02, "b4_chest", *b4_Y, .30), (1.12, "b4_chest2", *b4_Y, .30), (2.15, "b4_ylaugh", *b4_Y, .30)],
            JK=[st("b4_aim", *b4_J), (.42, "b4_poke", *b4_J, .15), (.72, "b4_aim", *b4_J, .26), (1.45, "b4_poke", *b4_J, .15), (2.25, "b4_jlaugh", *b4_J, .32)]),
       look="kitwarm", cling=dict(JK=[(.55, .64, "R", (.565, -.20, 1.08)), (1.58, 2.15, "R", (.605, -.20, 1.05)), (2.38, 9, "R", (.70, -.20, .92))]), hold=dict(cup=[(0, (1.25, .22, .785, 90))], spoon=[(0, ("JK", "hangR", b4_SP)), (2.20, ("JK", "hangR", b4_SPUP), .30)])),
]
