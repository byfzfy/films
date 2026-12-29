"""Part b8: the scenes reach, catch, slide. Everything in ../shots.py can be used here as it is. New names begin with b8_ . See studio/tools/parts.py.
One movement over three scenes, counted from the wrist of Gold (height b8_ZA when the hands meet, x and y of W1):
  reach  Purple lies on the plate with his hips, his chest goes down over the edge, the hand comes past Gold's fingers to the wrist
  catch  the hand closes (0 to .12), Gold's body goes on falling until both arms are straight (.30), then it pulls Purple's chest down and stops on the beat (.45)
  slide  Purple is dragged over the edge, his left foot (it lies over the low bar at x .70) runs against the bar at .42 and holds. Gold swings under him and takes the grip with his other hand"""
import motion
from storykit import P, PO, sym
from cinema import *
b8_ZA = -.865                       # height of Gold's wrist when the hand closes
b8_ZC = -.965                       # after the weight
b8_ZE = -1.10                       # after the slide
b8_WA = (W1[0], W1[1], b8_ZA)
b8_EDGE = (.055, .20, .055)         # Purple's right hand on the edge of the plate, the same place in all three scenes
b8_FOOT = (-1.005, .10, .205)       # his left foot behind the low bar. LEGS OF WHO LIES ON HIS BELLY STAY STRETCHED: the engine bends their knees upwards, that is the wrong way
b8_EL = [(-.1, .95, .25), (.5, .8, .3)]
def b8_lin(K, t):
    v = K[0][1]
    for a, b in zip(K, K[1:]):
        if t >= b[0]: v = b[1]
        elif t > a[0]: return a[1] + (b[1] - a[1]) * (t - a[0]) / (b[0] - a[0])
    return v
def b8_path(z, dur, x=0., y=0.):
    """the wrist, a point for every tick; z, x, y: numbers or keys [(second, metres)]"""
    f = lambda k, t: k if isinstance(k, (int, float)) else b8_lin(k, t)
    return [(i / 30, (W1[0] + f(x, i / 30), W1[1] + f(y, i / 30), f(z, i / 30))) for i in range(round(dur * 30) + 1)]
def b8_root(z, h, dur): return [(i / 30, round(b8_lin(z, i / 30) - b8_lin(h, i / 30), 4)) for i in range(round(dur * 30) + 1)]
# reach
b8_RG = [(0, b8_ZA - .13), (.27, b8_ZA - .085), (.45, b8_ZA)]
b8_RP = [(0, b8_ZA + .50), (.18, b8_ZA + .465), (.32, b8_ZA + .36), (.45, b8_ZA + .12)]
# catch
b8_CZ = [(0, b8_ZA), (.16, b8_ZA), (.24, b8_ZA - .012), (.32, b8_ZA - .045), (.40, b8_ZA - .09), (.45, b8_ZA - .122), (.50, b8_ZA - .114), (.58, b8_ZA - .092), (.70, b8_ZA - .104), (.9, b8_ZC)]
b8_CH = [(0, 1.945), (.08, 1.945), (.16, 1.955),(.24, 1.975),(.30, 1.995), (.50, 1.995), (.58, 1.982), (.70, 1.993), (.9, 1.99)]
# slide
b8_SZ = [(0, b8_ZC), (.40, b8_ZE), (.45, b8_ZE - .022), (.56, b8_ZE + .018), (.70, b8_ZE - .004), (.9, b8_ZE + .004)]
b8_SH = [(0, 1.99), (.45, 1.995), (.56, 1.98), (.70, 1.99), (.9, 1.985)]
POSES = dict(
    # Purple
    b8_lunge=P(hip=(0, 0, .115), lean=1.90, curl=-.3, feet=two(b8_FOOT, (-1.0, -.16, .03)), toe=(1.55, 1.35), hands=two((.30, .15, -.40), (.0, -.35, .05)), nod=-.80, yaw=.5, brow=-.7, wide=1.15, el=b8_EL),
    b8_grab=P(hip=(0, 0, .115), lean=2.20, curl=-.3, feet=two(b8_FOOT, (-1.0, -.16, .03)), toe=(1.55, 1.35), hands=two((.40, .15, -.80), (.0, -.35, .05)), nod=-.90, yaw=.8, brow=-.8, wide=1.2, el=b8_EL),
    b8_yank=P(hip=(0, 0, .105), lean=2.40, curl=-.2, feet=two(b8_FOOT, (-.985, -.18, .14)), toe=(1.55, 1.2), hands=two((.40, .15, -.95), (.0, -.35, .05)), nod=-.80, yaw=.85, brow=-1., wide=1.3, el=b8_EL),
    b8_slid=P(hip=(0, 0, .070), lean=2.80, curl=-.2, feet=two((-.998, .10, .193), (-.90, -.22, .33)), toe=(1.55, 1.2), hands=two((.30, .15, -1.05), (-.14, -.35, .05)), nod=-.75, yaw=.85, brow=-1., wide=1.3, el=b8_EL),
    b8_holds=P(hip=(0, 0, .075), lean=2.74, curl=-.35, feet=two((-.998, .10, .193), (-.995, -.18, .05)), toe=(1.55, 1.35), hands=two((.30, .15, -1.05), (-.14, -.35, .05)), nod=-.85, yaw=.7, brow=-.9, wide=.8, el=b8_EL),
    # Gold on his right arm
    b8_float=P(hip=(-.02, -.02, .955), side=-.06, hands=two((-.08, .44, 1.62), (.05, -.16, 1.90)), feet=two((.24, .12, .30), (.02, -.10, .20)), toe=(.5, .8), nod=-.48, yaw=.10, brow=1.3, wide=1.35),
    b8_taut=P(hip=(-.02, -.02, .955), side=-.10, hands=two((-.16, .42, 1.40), (.03, -.16, 1.98)), feet=two((-.03, .07, .03), (.05, -.08, .0)), toe=(.9, .9), nod=-.40, yaw=.30, brow=1.3, wide=1.35),
    b8_kick=P(hip=(.02, -.02, .96), side=-.10, lean=-.04, hands=two((-.18, .38, 1.04), (.03, -.16, 1.98)), feet=two((.32, .10, .26), (-.27, -.09, .16)), toe=(.4, 1.0), nod=-.44, yaw=.35, brow=1.3, wide=1.3),
    b8_back=P(hip=(-.16, -.02, .97), side=-.08, lean=.17, hands=two((-.26, .40, 1.10), (.03, -.16, 1.98)), feet=two((-.42, .07, .16), (-.28, -.08, .08)), toe=(1., 1.), nod=-.55, yaw=.30, brow=1.3, wide=1.35),
    b8_forth=P(hip=(.10, -.02, .965), side=-.06, lean=-.10, hands=two((-.06, .56, 1.42), (.03, -.16, 1.98)), feet=two((.28, .07, .14), (.12, -.08, .05)), toe=(.4, .7), nod=-.40, yaw=.25, brow=1.1, wide=1.2),
    b8_both=P(hip=(-.01, -.01, .96), side=-.03, lean=.0, hands=two((.086, -.05, 1.90), (.03, -.16, 1.98)), feet=two((-.08, .06, .08), (.05, -.08, .03)), toe=(.8, .8), nod=-.42, yaw=.15, brow=.6, wide=1.1))
b8_free = A.FREE.update({"b8_lunge", "b8_grab", "b8_yank", "b8_holds", "b8_float", "b8_taut", "b8_kick", "b8_back", "b8_forth", "b8_both"})     # carried by hands or lying: no steps
b8_air = A.AIRY.add("b8_slid")      # he slides with even speed until the foot stops him
b8_low = A.LOW.update({"b8_lunge", "b8_grab", "b8_yank", "b8_holds", "b8_slid"})
b8_BRACE = [(-1, 9, "R", b8_EDGE)]
SHOTS = [
    sh(20.25, "reach", "canyon", push(add(b8_WA, (-1.28, -.84, -.02)), add(b8_WA, (.07, -.07, .03)), 46, "for one breath nobody knows if it is enough", by=.10, hand=.1),
       dict(G=[(0, "b8_float", *G1[:2], GA)], P=[(0, "b8_lunge", .04, -.17, 180), (.02, "b8_grab", .04, -.17, 180, .45)]),
       z=dict(G=b8_root(b8_RG, [(0, 1.94), (.45, 1.945)], .45)),
       cling=dict(P=held("L", b8_path(b8_RP, .45, x=[(0, .11), (.45, .07)], y=[(0, -.07), (.26, -.12), (.45, -.12)])) + b8_BRACE, G=held("R", b8_path(b8_RG, .45, x=[(0, -.02), (.45, 0)]))),
       strut=[(0, 14)], strutgone=-.25, eyelight=dict(P=1), fingers=[dict(WRAP("P", "L", "G", "R", [(0, .02), (.30, .08), (.45, .22)]), free=1), dict(WRAP("G", "R", "P", "L", [(0, .02), (.45, .10)]), free=1)], fx=[DRIFT], focus=add(b8_WA, (0, 0, .08)), fstop=4.),
    sh(20.7, "catch", "canyon", push(add(b8_WA, (-.50, -1.75, -.45)), add(b8_WA, (.02, 0, .08)), 36, "the hand closes and then the weight comes", to=(add(b8_WA, (-.95, -2.65, -1.0)), add(b8_WA, (.05, 0, -.42)), 31), t=(.08, .52), ease=(.6, .2)),
       dict(G=[(0, "b8_float", *G1[:2], GA), (.12, "b8_taut", *G1[:2], GA, .34), (.47, "b8_kick", *G1[:2], GA, .34)], P=[(0, "b8_grab", .04, -.17, 180), (.20, "b8_yank", .03, -.17, 180, .26)]),
       z=dict(G=b8_root(b8_CZ, b8_CH, .9)),
       cling=dict(P=held("L", b8_path([(0, b8_ZA + .12), (.10, b8_ZA + .10), *[(t, z + .10) for t, z in b8_CZ[1:]]], .9, x=[(0, .07), (.10, .05)], y=[(0, -.12), (.10, -.02)])) + b8_BRACE, G=held("R", b8_path(b8_CZ, .9))),
       strut=[(0, 14)], strutgone=-9, eyelight=dict(P=[(0, 1), (.10, 1), (.42, 0)]),
       fingers=[dict(f, free=[(0, 1), (e, 0)]) for f, e in zip(LOCK("P", [(0, .22), (.12, 1)], [(0, .1), (.22, 1)]), (.10, .20))],
       hit=[.45], fx=[FALLBITS(.45, 14, (.0, -.35, -.25), size=1.1), DRIFT], focus="G", fstop=4.),
    sh(21.6, "slide", "canyon", crane((-.35, -2.95, .85), (.13, -.25, -.33), ((-.60, -3.35, .35), (-.08, -.28, -.88)), 32, "he could go down with him, one foot decides"),
       dict(G=[(0, "b8_kick", *G1[:2], GA), (.02, "b8_back", *G1[:2], GA, .40), (.40, "b8_forth", *G1[:2], GA, .30), (.64, "b8_both", *G1[:2], GA, .26)], P=[(0, "b8_yank", .03, -.17, 180), (.01, "b8_slid", -.105, -.17, 180, .41), (.44, "b8_holds", -.105, -.17, 180, .26)]),
       z=dict(G=b8_root(b8_SZ, b8_SH, .9)),
       cling=dict(P=held("L", b8_path([(t, z + .10) for t, z in b8_SZ], .9, x=.05, y=-.02)) + b8_BRACE, G=held("R", b8_path(b8_SZ, .9)) + [(.78, 9, "L", (W1[0] - .02, W1[1] - .11, b8_ZE - .04))]),
       strut=[(0, 14)], strutgone=-9, fingers=[*LOCK("P"), WRAP("G", "L", "P", "L", [(0, .1), (.72, .15), (.86, 1)])],
       hit=[.42], hitk=.7, fx=[FALLBITS(.05, 7, (.02, -.35, -.05), size=.8), FALLBITS(.42, 12, (.0, -.35, -.25), size=1.1), DRIFT], focus="G", fstop=5.),
]
