"""blender -b --factory-startup -P studio/blender/fallup/flip_audit.py -- <out> shots 5 all 0
Poses every tick of every shot without drawing it and reports legs and arms that jump between "in front of the body" and "behind the body" (the flicker found on 2026-12-23 in the last scene). A run or a turn may flip; somebody who sits or hangs may not."""
import os, sys, bpy
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "film.py"); __file__ = P; G = {"__file__": P, "__name__": "film"}
KEYS = [k for k in os.environ.get("KEYS", "").split(",") if k]; TURN = float(os.environ.get("TURN", 0))   # KEYS=her,why TURN=8: only these shots, everybody turned 8 degrees more
def turned(SH):
    for s in SH:
        if TURN and s["key"] in KEYS: s["act"] = {n: [(*a[:4], a[4] + TURN, *a[5:]) for a in A] for n, A in s["act"].items()}
    return SH
G["TURNED"] = turned; src = open(P, encoding="utf8").read(); assert src.count("\nSH = SHOTS") == 1
exec(compile(src.replace("\nSH = SHOTS", "\nSH = TURNED(SHOTS)"), P, "exec"), G)
import toon25
C = next(c for c in vars(toon25).values() if isinstance(c, type) and hasattr(c, "draw_legs")); old = C.draw_legs; LOG = {}
def legs(s):
    for i in (0, 1):
        a, b, e = s.legs[i]; hz = (s.Hp[2] + s.Np[2]) / 2 - .035; zz = e[2] * .7 + b[2] * .3
        if abs(zz - hz) > .02 and zz > hz: LOG.setdefault((id(s), "leg", i), []).append((T, round(b[2] - s.Hp[2] - .24, 3)))
        else: LOG.setdefault((id(s), "leg", i), []).append((T, -1))
        a, b, e = s.arms[i]; dep = (b[2] + e[2]) / 2 - (s.Hp[2] + s.Np[2]) / 2; LOG.setdefault((id(s), "arm", i), []).append((T, round(max(dep + .05, abs(e[0] - s.Hp[0]) - .28), 3)))
    return old(s)
C.draw_legs = legs; bad = 0
for s in G["SH"]:
    if KEYS and s["key"] not in KEYS: continue
    LOG.clear()
    for T in range(0, s["f1"] - s["f0"]): G["setframe"](s["f0"] + T)
    names = {id((G["who"](s, n) if "who" in G else G["CAST"][n])): n for n in s["act"]}
    for (w, part, i), L in LOG.items():
        L = dict(L); ks = sorted(L); fl = [t for t, u in zip(ks[1:], ks) if (L[t] > 0) != (L[u] > 0)]
        if fl: bad += 1; print("FLIP", s["key"], names.get(w, "?"), part, i, "at ticks", fl[:12], "of", len(ks), "margins", L[fl[0] - 1], L[fl[0]], flush=True)
print("shots", len(G["SH"]), "parts that flip:", bad, flush=True)
