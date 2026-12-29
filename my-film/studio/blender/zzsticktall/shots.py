"""ONE MISS = LAVA. Proof film of the Stickman style: a survival battle in lanes with a live score. The idea in one picture: Discipline lands on every beat, the others do not.
No phonk was supplied, so the cues run on the provisional grid (130 beats a minute) and the film has no music."""
from cinema import hold, push, pull, orbit, crane, travel
from stick_beats import beat, bar, drop, reps
FINISH = "toon"
CAST = dict(M="Motivation", T="Talent", D="Discipline")
X = dict(M=-1.25, T=0., D=1.25); F = -90; B = beat(1)
ON, WILD, SHOW = f"@{.42 / B:.4f}", f"@{.63 / B:.4f}", f"@{.56 / B:.4f}"     # one jump per beat, three in two beats, four in three beats: never in step
ROPE = dict(M="#ffffff", T="#ffffff", D="#ffe14a")
def P(n, *k): return [(q[0], q[1], X[n] + (q[2] if len(q) > 2 else 0), q[3] if len(q) > 3 else 0, F, *q[4:]) for q in k]
def skips(act): return [dict(k="skip", who=n, keys=act[n], col=ROPE[n]) for n in act]
def scene(at, key, cam, act, fx=(), **k): return dict(at=at, key=key, set="pillars", cam=cam, act=act, fx=[*skips(act), *fx], **k)
E = (0, .313, .597, 1)   # the lanes stand under the score cards, and the last one keeps free of the buttons on the right
def lane(n, i, sec, why): a = {n: sec}; d = (-.04, 0, .19)[i]; return dict(area=(E[i], 0, E[i + 1], 1), act=a, fx=skips(a), cam=push((X[n] + .8 + d, -5.5, 1.35), (X[n] + d, 0, 1.14), 30 if n == "M" else 32, why, by=.05))
LENGTH = beat(56)
AT = dict(open=0, lanes=beat(8), show=beat(20), slip=beat(27), two=beat(36), miss=beat(41), last=beat(44))
t1, t2 = drop() - AT["slip"], beat(42) - AT["miss"]     # the two falls, seconds inside their scenes
SHOTS = [
    scene(AT["open"], "open", push((2.40, -7.0, .75), (.15, 0, .92), 33, "one is already half over the edge: who falls first", by=.10),
          dict(M=P("M", (-.06, "ropesave"), (beat(2), "ropewild" + WILD)), T=P("T", (0, "ropeshow" + SHOW)), D=P("D", (0, "rope" + ON))), [dict(k="embers", n=90), dict(k="shards", t=.02, at=(-1.2, -.5, -.05), n=6, v=(0, -.5, .3), floor=-4.6, size=.7, col="#7d7688")]),
    dict(at=AT["lanes"], key="lanes", set="pillars", act={}, cam={}, views=[
        lane("M", 0, P("M", (0, "ropewild" + WILD)), "he goes far too fast"), lane("T", 1, P("T", (0, "ropeshow" + SHOW)), "he plays with it"), lane("D", 2, P("D", (0, "rope" + ON)), "the same speed, every time")]),
    scene(AT["show"], "show", orbit("T", "we go around him because he loves to be looked at", -20, 16, r=6.7, h=.95, z=(-.2, .1), lens=33), dict(T=P("T", (0, "ropeshow" + SHOW)), D=P("D", (0, "rope" + ON)), M=P("M", (0, "ropewild" + WILD))), [dict(k="embers", n=70)]),
    scene(AT["slip"], "slip", travel([(0, (-1.9, -3.9, 1.0), (-1.50, 0, 1.28), 42), (.54, (-1.72, -3.9, 1.5), (-1.44, 0, 1.24), 39), (.72, (-1.8, -3.6, 2.9), (-1.52, -.5, 1.12), 35), (.90, (-1.7, -3.1, 3.3), (-1.54, -1.2, -3.0), 34), (1, (-1.7, -2.9, 3.2), (-1.55, -1.2, -3.8), 34)], "the rope takes his feet, and we look down after him"),
          dict(M=P("M", (0, "ropetired@1.1"), (t1 - .50, "ropemiss"), (t1 + .02, "flail@1.2", 0, -1.15, .30)), T=P("T", (0, "ropeshow" + SHOW)), D=P("D", (0, "rope" + ON))), [dict(k="embers", n=60), dict(k="sweat", who="M", t=.2, dur=1.6), *[dict(k="sparks", t=t1 + 1.11 + .05 * i, at=(-1.25, -1.15, -4.45), n=26, size=2.6 - .5 * i, seed=i, col=c) for i, c in enumerate(("#ffe08a", "#ff9a3a"))], *[dict(k="ring", t=t1 + 1.11 + .10 * i, at=(-1.25, -1.15, -4.5), size=1.5, flat=1, dur=.6, col="#ffe6a0") for i in range(2)]],
          fall=dict(M=[(t1 + .06, -8)]), slow=[(t1 - .15, t1 + .45, .40)], blur=.7, hit=[t1 - .50], hitk=.6),
    dict(at=AT["two"], key="two", set="pillars", act={}, cam={}, views=[
        dict(area=(0, 0, .56, 1), cam=push((.55, -4.9, 1.35), (-.25, 0, 1.18), 32, "now he is tired too", by=.08), act=(a := dict(T=P("T", (0, "ropeshow" + ON), (2 * B, "ropetired" + ON)))), fx=[*skips(a), dict(k="sweat", who="T", t=1.0, dur=2.0)]),
        dict(area=(.56, 0, 1, 1), cam=push((2.195, -4.9, 1.35), (1.395, 0, 1.18), 32, "nothing changed over here", by=.08), act=(b := dict(D=P("D", (0, "rope" + ON)))), fx=skips(b))]),
    scene(AT["miss"], "miss", travel([(0, (1.3, -6.0, 1.35), (.60, 0, 1.02), 36), (.45, (1.3, -5.9, 1.45), (.60, 0, .95), 36), (1, (1.3, -5.7, 2.1), (.62, 0, .50), 36)], "both in one picture without a line: one falls, the other does not even stop"),
          dict(T=P("T", (0, "ropetired" + ON), (t2 - .42, "ropemiss"), (t2 + .02, "flail@1.2", .28, -1.10, .30)), D=P("D", (0, "rope" + ON))), [dict(k="embers", n=70)], fall=dict(T=[(t2 + .06, -7)]), hit=[t2 - .42], hitk=.9, eyes=dict(D=[(0, None), (t2 + .1, (0, -.6, -.6)), (t2 + .8, None)])),
    scene(AT["last"], "last", pull((1.9, -3.9, 1.0), (1.25, 0, 1.30), 34, "only he is left, and he still lands on every beat", to=((2.40, -7.0, .75), (.15, 0, .92), 33), t=(.18, 1.)), dict(D=P("D", (0, "rope" + ON))), [dict(k="embers", n=90)]),
]
S = [dict(s) for s in SHOTS]; OUTM, OUTT = AT["slip"] + t1 + .80, AT["miss"] + t2 + .34
# free=1: the numbers are counted from the jumps themselves (reps), also while the camera looks at somebody else
HUD = [dict(k="title", t="ONE MISS = LAVA", hl="LAVA", t0=0, t1=beat(56), y=.055),
       dict(k="score", who="M", keys=reps(S, LENGTH, "M"), free=1), dict(k="score", who="T", keys=reps(S, LENGTH, "T"), free=1), dict(k="score", who="D", keys=reps(S, LENGTH, "D"), free=1),
       dict(k="names", t0=0, t1=beat(4), up=2.1), dict(k="out", who="M", at=OUTM), dict(k="out", who="T", at=OUTT), dict(k="say", who="T", t="TOO EASY.", t0=("show", 1.0), t1=("show", 2.6))]
