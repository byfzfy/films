"""Part r2b: the scenes water, drain, open. Everything in ../shots.py can be used here as it is. New names begin with r2b_ . See studio/tools/parts.py."""
from storykit import P, PO, sym
from cinema import *
# One step down = three keys, and in each key a shoe does only one small thing:
#   edge   the front shoe slides to the edge of the step, the knees give
#   down   the front shoe goes down close behind the edge, the back shoe comes to the edge
#   join   the back shoe follows
# The floor under a shoe falls only between edge - .01 and edge - .13. A shoe that crosses this narrow strip in a long stride drops in one picture; from the edge it takes three or four.
# Every change of You takes .27 s or more: a shorter one gets a wind-up from the engine, and that lifts the shoes a second time (the hop of the last version).
r2b_K = .95 * .835
def r2b_p(x, deg, L, R, low, h, hands, lean=.08, nod=.32, hx=0.):
    """x: place of the body. L, R: x of the shoes in the world. low: height of the lower step. h: hips above the lower step, in the measure of the body"""
    a = math.radians(deg); c, s = math.cos(a), math.sin(a); F = []
    for X_, q in ((L, 1), (R, -1)): dx, dy = X_ + s * q * .10 * r2b_K - x, c * q * .15 * r2b_K; F.append(((c * dx + s * dy) / r2b_K, (-s * dx + c * dy) / r2b_K, 0))
    return P(hip=(hx, 0, h + (low - RISE * ((x - X(-2)) / TREAD + 1)) / r2b_K), lean=lean, nod=nod, hands=hands, feet=F)
r2b_LF = [(.20, .46, .98), (.10, -.30, .96)]      # arms a little open for balance, the far one in front: behind it is the wall
r2b_LB = [(.04, .48, .94), (.24, -.30, 1.00)]
POSES = dict(
    # water: step 1 -> 0, the left shoe (near us) first
    r2b_wa=r2b_p(2.27, -168, 2.125, 2.28, top(0), 1.04, r2b_LB),
    r2b_wb=r2b_p(2.14, -168, 1.945, 2.125, top(0), .88, r2b_LF, lean=.10),
    r2b_wc=r2b_p(1.91, -168, 1.945, 1.865, top(0), .90, [(.12, .44, .94), (.17, -.31, .92)], lean=.05, nod=.30),
    # drain: step 0 -> -1 with the left shoe, then -1 -> -2 with the right one, like walking
    # the scene begins in the middle of the first step, so the second one has time and the body stays tall and over the front foot
    r2b_db=r2b_p(1.65, -166, 1.525, 1.715, top(-1), .92, r2b_LF),
    r2b_dc=r2b_p(1.48, -166, 1.525, 1.445, top(-1), .91, r2b_LF),
    r2b_dd=r2b_p(1.44, -164, 1.525, 1.285, top(-2), 1.17, r2b_LF, lean=.05),
    r2b_de=r2b_p(1.21, -164, 1.295, 1.065, top(-2), .92, r2b_LB),
    r2b_df=r2b_p(1.07, -160, 1.12, 1.05, top(-2), .92, [(.16, .38, .94), (.08, -.38, .86)], lean=.07, nod=.12),
    # open: step -2 -> the ledge
    r2b_oa=r2b_p(1.04, -168, .865, 1.12, 0, 1.16, [(.02, .50, .94), (-.14, -.48, .92)], lean=.05),   # the far arm stays behind the body: his arm is there
    r2b_ob=r2b_p(.79, -166, .645, .87, 0, .92, [(.16, .46, .94), (-.14, -.46, .90)]),
    # the brother: both hands on the bars, he leans on the gate, it gives way, and the arms still point after it
    r2b_push=P(hip=(.04, 0, .91), lean=.24, hands=[(.52, .17, 1.16), (.52, -.17, 1.16)], nod=-.10),
    r2b_gave=P(hip=(.0, 0, .93), lean=.08, hands=[(.50, .20, 1.10), (.50, -.20, 1.10)], nod=-.04))
SHOTS = [
    sh(("s12", "straight", .20), "water", push(frm((1.98, -.7, 1.00), -16, 3.3, .16), (1.98, -.7, 1.00), 46, "low beside your shoes, nearly still: you go down through the picture and the water runs from you", to=(frm((1.94, -.7, .95), -16, 3.25, .17), (1.94, -.7, .95)), t=(.15, .95)), dict(You=[(0, "b8_wow", X(1), YY, -165), (.10, "r2b_wa", 2.27, YY, -168, .28), (.32, "r2b_wb", 2.14, YY, -168, .28), (.66, "r2b_wc", 1.91, YY, -168, .32)]), W(DOWN(0, .58)), wet=sea(3), lines=[sea(2), sea(1)], face=dict(You="hopeful"), focus=(1.8, -.9, .9), fstop=9),
    sh(("s12", ">", .02), "drain", crane((.80, -5.0, 1.45), (.52, -.1, 1.12), ((.80, -5.0, 1.20), (.52, -.1, .90)), 48, "the look sinks with the water: knees, feet, stone, he comes free", t=(.10, .75)),
       dict(Bro=[(0, "b9_down", 0, BY, -84), (.24, "b9_light", 0, BY, -84, .24), (.56, "b9_other", 0, BY, -84, .24), (.92, "b9_up", 0, BY, -72, .28)],
            You=[(0, "r2b_db", 1.65, YY, -166), (.04, "r2b_dc", 1.48, YY, -166, .28), (.36, "r2b_dd", 1.44, YY, -164, .27), (.58, "r2b_de", 1.21, YY, -164, .28), (.93, "r2b_df", 1.07, YY, -160, .28)]),
       W([(0, sea(0)), (.18, sea(0)), (.44, sea(-1) - .02), (.60, sea(-1)), (.72, sea(-1)), (1.02, sea(-2) - .02), (1.2, sea(-2))], b9_drops(.16, (-.25, -.5, .12)), b9_drops(.18, (.45, -.6, .12))),
       wet=sea(3), lines=b9_LINES, face=dict(Bro=[(0, "scared"), (.60, "hopeful")], You="hopeful"), eyes=dict(You=[(1.02, "Bro")], Bro=[(.90, "You")]), focus="Bro", fstop=9),
    sh(("s12", ">", 1.42), "open", still_((.55, -.45, 1.50), -3, 7.8, 44, "a wide breath: he leans on the gate, it gives way, and the whole way out lies in the picture", up=.45),
       dict(You=[(0, "b9_watch", X(-2), YY, -160), (.14, "r1e_awe", 1.14, YY, -176, .28), (.56, "r2b_oa", 1.04, YY, -168, .28), (.78, "r2b_ob", .79, YY, -166, .28), (1.13, "r1e_wait", .58, YY, -164, .30)],
            Bro=[(0, "b9_back", 0, BY + .06, -80), (.10, "r2b_push", 0, BY + .06, -88, .27), (.48, "r2b_gave", 0, BY + .06, -84, .28), (.80, "b9_free", -.14, .035, -72, .30), (1.13, "b9_free", -.28, -.16, -62, .30)]),
       W(DOWN(-3, .94)), wet=sea(3), lines=b9_LINES, parts=G_((0, 0), (.22, 0), (.32, .03), (.40, .04), (.90, .97), (1.02, 1.03), (1.18, .99), (1.35, 1)),
       face=dict(You=[(0, "hopeful"), (.34, "shocked"), (.96, "hopeful")], Bro=[(0, "hopeful"), (.52, "happy")]), eyes=dict(You=[(0, "Bro")], Bro=[(0, (.5, -.3, .9)), (.42, (-1.2, -1.2, .8)), (.92, "You")]), focus="Bro", fstop=9),
]
