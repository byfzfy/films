"""More camera moves for NEW films (base-next), made of the moves in cinema.py. Every one needs why=.
  over      over the shoulder of one person to the other: the back in front gives depth and says who looks
  insert    a detail as big as the picture (hand, letter, handle): what the story is about right now
  follow    behind a walking person: we go into the unknown together
  punch     stands still and jumps a little closer on one word, then stands again
  tilt      stands, the look goes from one thing to the other (face -> what is in the hand)
  passby    slides along behind things that stand in front
  turned    a picture that is not level (sick, dizzy, wrong)
sizes(shots) warns when too many pictures in a row have the same size, side or height."""
import math
from cinema import *
from cinema import _mv, V3, glide
def over(a, b, why, lens=50, right=True, ha=1.52, hb=1.45, back=1.05, out=.42, by=.06, **k):
    """a, b = (x, y) of the person in front (from behind) and of the one we see"""
    A, B = Vector((*a, 0)), Vector((*b, 0)); d = (B - A).normalized(); s = Vector((d.y, -d.x, 0)) * (1 if right else -1); p = A - d * back + s * out + Vector((0, 0, ha + .10)); t = B + Vector((0, 0, hb)) - s * .06; m = push(tuple(p), tuple(t), lens, why, by=by, **k); m["move"] = "over"; return m
def insert(pt, why, size=.55, side=0., up=18., lens=60, by=.06, **k):
    """size = metres of the world from top to bottom; side, up = degrees around the thing"""
    d = size * lens / 36; a, e = math.radians(side), math.radians(up); p = Vector(pt) + Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))) * d; m = push(tuple(p), tuple(pt), lens, why, by=by, **k); m["move"] = "insert"; return m
def follow(who, why, dirn=(0, 1), back=2.1, side=.35, h=1.25, up=.30, lens=34, lag=.30, hand=.45):
    d = Vector((*dirn, 0)).normalized(); s = Vector((d.y, -d.x, 0)); m = track(who, why, off=tuple(-d * back + s * side + Vector((0, 0, up))), h=h, lens=lens, lag=lag, lead=.5, hand=hand); m["move"] = "follow"; return m
def punch(pos, at, lens, why, t, by=.13, dur=.10, hand=0.):
    p, a = V3(pos), V3(at)
    def f(c, tr): u = (tr - t) / dur; e = 0 if u <= 0 else (ss(u) if u < 1 else 1 + .10 * math.exp(-(tr - t - dur) * 14) * math.sin((tr - t - dur) * 24)); return p.lerp(a, by * e), a, lens, 0.
    return _mv("punch", why, f, hand=hand)
def tilt(pos, a, b, lens, why, t=(.25, .75), by=0., roll=(0., 0.), hand=.12):
    p, x, y = V3(pos), V3(a), V3(b)
    def f(c, tr): e = glide((tr / c["dur"] - t[0]) / max(t[1] - t[0], 1e-3), .3, .5); q = x.lerp(y, e); return p.lerp(q, by * e), q, lens, mix(*roll, e)
    return _mv("tilt", why, f, hand=hand)
def passby(pos, at, lens, why, slide=(1.4, 0, 0), look=.35, hand=.2):
    """the camera goes on evenly by slide; look = how much of it the target goes along"""
    p, a, d = V3(pos), V3(at), V3(slide)
    def f(c, tr): e = .55 * clamp(tr / c["dur"]) + .45 * glide(tr / c["dur"], .3, .4) - .5; return p + d * e, a + d * e * look, lens, 0.
    return _mv("passby", why, f, hand=hand)
def turned(m, deg):
    f = m["fn"]; r = math.radians(deg); m["fn"] = lambda c, t: (lambda q: (q[0], q[1], q[2], q[3] + r))(f(c, t)); return m
def shift(m, v):
    """the same move, but the whole camera stands v metres beside it: leaves room in front of a walking person"""
    f = m["fn"]; w = Vector(v); m["fn"] = lambda c, t: (lambda q: (q[0] + w, q[1] + w, q[2], q[3]))(f(c, t)); return m
def size_name(h): return min(SIZES, key=lambda k: abs(math.log(SIZES[k] / max(h, .05))))
def sizes(rows):
    """rows = [(key, metres shown at the subject, camera height over the look, side in degrees)] -> sentences"""
    W = []
    for i in range(len(rows) - 2):
        a = rows[i:i + 3]; n = {size_name(r[1]) for r in a}
        if len(n) == 1: W.append(f"{a[0][0]}, {a[1][0]}, {a[2][0]}: three times the size '{n.pop()}'")
    if len(rows) > 3 and not any(size_name(r[1]) in ("eyes", "face") for r in rows): W.append("no picture goes as close as a face")
    if len(rows) > 3 and not any(size_name(r[1]) in ("wide", "far") for r in rows): W.append("no picture shows the whole place")
    if len(rows) > 3 and all(abs(r[2]) < .25 for r in rows): W.append("every camera is at eye height: one low or high picture tells who is strong")
    return W
