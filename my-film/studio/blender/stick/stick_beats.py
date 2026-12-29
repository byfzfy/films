"""Beats of the song the director uploaded, for shots.py:   from stick_beats import *;   dict(at=beat(8), ...), hit=[bar(3) - beat(8)], HUD keys at drop()
Reads src/films/<film>/beatmap.json (studio/tools/music_fit.py; older films: beatmap.py). Without a map it counts on a provisional grid (shots.BPM or 130) and says so; no music is ever made up."""
import json, os
_p = os.path.join(os.environ.get("STICK_FILM", "."), "../../../src/films", os.path.basename(os.environ.get("STICK_FILM", "x")), "beatmap.json"); MAP = json.load(open(_p, encoding="utf8")) if os.path.exists(_p) else None; BPM = [130.]
B_ = (MAP or {}).get("beats_s") or []; R_ = (MAP or {}).get("bars_s") or B_[::4]; D_ = sorted((MAP or {}).get("drops_s") or [])
if not MAP: print("BEATS no beatmap.json: provisional grid,", BPM[0], "beats a minute")
def _at(L, n, step):
    if not L: return n * step
    i = int(n); f = n - i; a = L[min(i, len(L) - 1)] + max(0, i - len(L) + 1) * step; b = L[i + 1] if i + 1 < len(L) else a + step; return a + (b - a) * f
def beat(n): return round(_at(B_, n, 60 / BPM[0]), 3)      # beat(8), beat(8.5) = halfway to the next
def bar(n): return round(_at(R_, n, 240 / BPM[0]), 3)
def drop(n=0): return round(D_[n], 3) if n < len(D_) else bar(8 * (n + 1))

# ---- a song the director uploaded (beatmap.json version 2, made by studio/tools/music_fit.py; MUSIC.md next to it says the same in words)
SYNC = (MAP or {}).get("sync"); HITS = (MAP or {}).get("hits") or []; BUILDS = (MAP or {}).get("builds") or []; BREAKS = (MAP or {}).get("breaks") or []; SECTIONS = (MAP or {}).get("sections") or []; ENDS = (MAP or {}).get("loop_ends") or []
_f = os.path.dirname(_p); _j = lambda n, d: json.load(open(f"{_f}/{n}", encoding="utf8")) if os.path.exists(f"{_f}/{n}") else d
def bestdrop():
    """second of the strongest drop, or None when the song has no clear one"""
    d = (MAP or {}).get("best_drop_s"); return round(d, 3) if d is not None else None
def near(t, kind="beat", far=9e9):
    """the beat, bar, hit or drop next to t. Further away than far: t stays"""
    L = {"beat": B_, "bar": R_, "drop": D_, "hit": [h["t"] for h in HITS]}[kind] or ([bar(round(t * BPM[0] / 240))] if kind == "bar" else [beat(round(t * BPM[0] / 60))] if kind == "beat" else [])
    b = min(L, key=lambda x: abs(x - t), default=t); return round(b if abs(b - t) <= far else t, 3)
def energy(t): E = (MAP or {}).get("energy") or [.5]; return E[max(0, min(len(E) - 1, int(t * 10)))]
def part(t): return next((s["kind"] for s in SECTIONS if s["a"] <= t < s["b"]), None)     # calm, build, high, low, end
def tempo(move, beats=2):
    """a movement whose one round lasts exactly so many beats:  (0, tempo("pullup", 2))"""
    import stick_acts as A
    nm = move.split("@")[0]; n = 2 if isinstance(REP.get(nm), tuple) else 1; return f"{nm}@{A.CLIPS[nm][1] / (n * beats * 60 / ((MAP or {}).get('bpm') or BPM[0])):.4f}"
def impacts(at, end, n=3, k=.55):
    """the strongest bass hits of a scene from at to end, in seconds of the scene: hit=impacts(...), or the t of an effect. At least .4 s apart"""
    O = []
    for h in sorted((h for h in HITS if at + .05 <= h["t"] < end - .1 and h["k"] >= k), key=lambda h: -h["k"]):
        if len(O) < n and all(abs(h["t"] - x) >= .4 for x in O): O.append(h["t"])
    return [round(x - at, 3) for x in sorted(O)]
def slowinto(at, t, before=.9, k=.35): return [(round(max(0, t - at - before), 3), round(t - at, 3), k)] if t is not None and t - at > .15 else []     # slow motion that ends exactly on t (a drop): slow=slowinto(AT, bestdrop())
def ending(t, far=1.4):
    """the next bar end after t at which the song goes on into its beginning: LENGTH = ending(last second you need)"""
    L = [x for x in ENDS if t - .02 <= x <= t + far] or [x for x in R_ if t - .02 <= x <= t + far]; return round(L[0], 3) if L else round(t, 3)
def _lines():
    V = _j("voice.json", None) or {}; O = []
    for g in _j("script.json", {}).get("segments", []):
        v = V.get(g["id"])
        if not v:   # the same estimate as the engine
            t = 0; w = []
            for q in " ".join(g["lines"]).split(): w.append([q, round(t, 2)]); t += .16 + .035 * len(q) + (.35 if q[-1] in ".!?" else 0)
            v = dict(dur=t, words=w)
        O.append((g["id"], v["dur"], v["words"]))
    return O
def _word(W, w): c = [(q.strip(".,!?'\""), s) for q, s in W]; return next((s for q, s in c if q == w), None) or next((s for q, s in c if q.startswith(w)), 0.) if w else 0.
_T = {}
def fit(turn=None, head=.2, least=.12, most=1.6, tail=.3):
    """The voice on the song, for films with narration:   GAP, HEAD, TAIL = fit(turn=("s6", "stood"))
    Every line begins on a beat (cinematic and beat sync), the word of the turn falls exactly on a drop (turn=("s6", ">"): the line ENDS .3 s before the drop and nobody speaks for a second after it: the strongest way), and the film ends at a bar end where it can loop. Words are never cut or stretched: only the pauses between the lines change.
    Prints what it could not do, and then the score.json that would solve it."""
    L = _lines(); G = {}; S = {}
    if not L or not MAP or SYNC == "bed": G = {}; t = head; [S.__setitem__(i, t := (t if n == 0 else t + .25)) or (t := t + d) for n, (i, d, w) in enumerate(L)]; _T.update(S); return {}, head, tail
    snap = SYNC in ("auto", "beat")
    def lay(extra=0., upto=None):
        S = {}; t = head
        for n, (i, d, w) in enumerate(L):
            s = t if n == 0 else t + (least if snap else .25) + (extra if upto is None or n <= upto else 0)
            if snap and n: b = next((x for x in B_ if x >= s - .001), s); s = b if b - s <= 60 / ((MAP or {}).get("bpm") or 120) + .02 else s
            S[i] = round(s, 3); t = s + d
        return S, t
    S, t = lay()
    if turn and turn[0] in S and D_:
        n = [i for i, _, _ in L].index(turn[0]); tail_ = len(turn) > 1 and turn[1] == ">"; w = L[n][1] + .3 if tail_ else _word(L[n][2], turn[1] if len(turn) > 1 else None); T0 = S[turn[0]] + w; room = most + .45 * max(0, n - 1); C = [d for d in D_ if T0 - .03 <= d <= T0 + room]
        if C:
            goal = max(C, key=lambda d: next((x["k"] for x in (MAP.get("drops") or []) if abs(x["t"] - d) < .02), 1)); need = goal - T0; e = max(0, (need - most * .75) / max(1, n - 1)) if n > 1 else 0
            S, t = lay(e, n - 1); S[turn[0]] = round(goal - w, 3); prev = L[n - 1]; gap = S[turn[0]] - (S[prev[0]] + prev[1] if n else 0); t = S[turn[0]] + L[n][1]
            if n and gap < .02: S, t = lay(); print("MUSIC the turn could not be moved onto the drop at", goal)
            else:
                for m in range(n + 1, len(L)):
                    s = t + (1.3 if tail_ and m == n + 1 else least if snap else .25); b = next((x for x in B_ if x >= s - .001), s) if snap else s; S[L[m][0]] = round(b if b - s < .75 else s, 3); t = S[L[m][0]] + L[m][1]
                print("MUSIC turn", turn, "falls on the drop at", round(goal, 2), "s, with", round(gap, 2), "s of silence before it")
        else:
            d = min(D_, key=lambda x: abs(x - T0)); P = (MAP.get("parts") or [{"at": 0, "play": 0}])[0]["play"]; BL = 4 * 60 / (MAP.get("bpm") or 120); shift = int((d - T0) / BL) * BL if d > T0 else 0; print(f"MUSIC the turn is spoken at {T0:.2f} s, the next drop comes at {d:.2f} s: too far for pauses." + (f' Write src/films/<film>/score.json {{"parts": [{{"at": 0, "play": {P + shift:.3f}}}], "why": "the drop belongs to the turn"}}, run cli.mjs music <film>, and call fit again.' if d > T0 else " Give the lines before the turn more time (longer action without words), or take a later drop."))
    end = 0.
    for n, (i, d, w) in enumerate(L):
        if n: G[i] = round(S[i] - end, 4)
        end = S[i] + d
    _T.clear(); _T.update(S); stop = ending(end + max(.12, tail - .15)); return G, S[L[0][0]], round(stop - end, 4)
def said(line, word=None): return round(_T[line] + _word(next(w for i, _, w in _lines() if i == line), word), 3)     # after fit(): the second a word is spoken
def cut(line, word=None, far=.28, kind="beat"): return near(said(line, word) - .04, kind, far)     # after fit(): the beat next to a word, for `at` of a scene. More than far away: the word itself

# ---- counting what is really done: the second inside one round of a movement at which the repetition is complete
REP = dict(pullup=.42, pulluptired=1.55, pushup=1.10, pushupbad=1.85, squat=1.30, barsquat=1.5, curl=.6, situp=1.2, press=.6, deadlift=.75, jacks=.5, rope=.415, ropeshow=(.415, .835), ropewild=(.415, .835), ropetired=.415, chisel=.30, swing=.76)
def reps(shots, length, who, start=0, only=None):
    """HUD keys [(second, count), ...]: one more for every finished repetition that is on the picture. shots = SHOTS, length = LENGTH, only = scene keys that count"""
    import stick_acts as A
    K = [(0, start)]; n = start
    for i, s in enumerate(shots):
        end = (shots[i + 1]["at"] if i + 1 < len(shots) else length) - s["at"]
        if only and s["key"] not in only: continue
        after = shots[i + 1] if i + 1 < len(shots) else {}; goes_on = any(who in v.get("act", {}) for v in after.get("views") or [after])   # a landing right on a cut is seen in the first picture after it
        for v in s.get("views") or [s]:
            keys = v.get("act", {}).get(who, ())
            for j, k in enumerate(keys):
                b, sp, ph, _ = A.split(k[1])
                if b not in REP: continue
                D, stop = A.CLIPS[b][1] / sp, keys[j + 1][0] if j + 1 < len(keys) else end; R = REP[b] if isinstance(REP[b], tuple) else (REP[b],); i = 0; on = j + 1 < len(keys) and A.split(keys[j + 1][1])[0] in REP; lim = stop + .03 if stop < end and on else stop - .02 if stop < end or not goes_on else end + .03
                while (t := k[0] + (R[i % len(R)] - ph) / sp + i // len(R) * D) < lim:
                    if t > .04: n += 1; K.append((round(s["at"] + t, 3), n))
                    i += 1
    return K
