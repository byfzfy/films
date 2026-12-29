"""Writes src/films/fallup/sound.json. Every rope, slip, crash, soup and room sound won a blind listening test of candidates (2026-12-23): a list of names is not enough, "creak" was a squeaky toy and "belt" was jingling keys.
python -X utf8 studio/blender/fallup/sounds.py"""
import json, os
D = "src/films/fallup/"; A, S = [], []; SH = {q["k"]: q for q in json.load(open(D + "film.json"))["shots"]}
def am(f, a, b, db, skip=0, **k): A.append(dict(file=f, **{"from": [a, 0], "to": [b, 0] if b else 999}, db=db, skip=skip, **k))
def fx(s, t, f, db, **k): assert s in SH, s; S.append(dict(s=s, t=t, file=f, db=db, **k))
WIND = "youtube/soft-wind.mp3"
def room(a, b, sk, db=-21): am(WIND, a, b, db, sk, lp=350, out=1.2, **{"in": .6})
def night(a, b, sk, db=-23): am("youtube/outside-night.mp3", a, b, db, sk, lp=1800, out=1.2, **{"in": .4})
def high(a, b, sk, db=-11): am(WIND, a, b, db - 2, sk, lp=1200, out=1.8, **{"in": .6})
high("sky", "house", 0, -16); night("house", "teeth", 5); room("teeth", "outdoors", 0); night("outdoors", "ft16", 12); high("ft16", "rule", 2, -11); room("rule", "inside", 12); night("inside", "bus", 30); night("bus", "outnine", 40, -17); high("outnine", "hedge", 6, -20); night("hedge", "hole", 60, -25)
room("hole", "breaks", 3); high("breaks", "shorter", 4, -18); room("shorter", "sixty", 5); night("sixty", "almost", 60); room("almost", "thruceil", 14); high("thruceil", "climbroof", 0, -19); high("intosky", "snaps", 14, -28); high("climbroof", "climbroom", 12, -20); room("climbroom", "noknot", 8, -25)
def strain(s, t, db=-9): fx(s, t, "rubberduck/door-01.ogg", db, rate=.5, lp=1500, len=1.6, out=.5, on=0)
def slip(s, t, db=-3, ln=.9): fx(s, t, "youtube/sheet-woosh-thin.mp3", db, rate=.8, lp=4000, skip=.5, len=ln, out=.2, on=0)
def taut(s, t, db=-2): fx(s, t, "kenney/leather-drop.ogg", db, rate=.6); fx(s, t, "rubberduck/hit-04.ogg", db - 5, rate=.7)
def body(s, t, db=0, n=7): fx(s, t, f"rubberduck/body-hit-0{n}.ogg", db); fx(s, t, "kenney-impact/impact-plank-medium-000.ogg", db - 4, rate=.85)
def air(s, t, db=-13, r=.8): fx(s, t, "youtube/rake-swing-whoosh-close.mp3", db - 5, len=.6, rate=r, lp=5000)
def steps(s, T, db, k="kenney-impact/step-concrete-00%d.ogg", m=5):
    for i, t in enumerate(T): fx(s, t, k % (i % m if m == 5 else 1 + i % m), db)
WOOD = "rubberduck/footstep-wood-0%d.ogg"
slip("slips", .52, -18); taut("slips", .82, -15); taut("sky", .27, -19)
for i in range(4): fx("teeth", .15 + i * .36, "rubberduck/paper-0%d.ogg" % (1 + i % 4), -25, rate=1.5, len=.2, lp=3000)
CHIME = "kenney-impact/impact-bell-heavy-001.ogg"; fx("nine", 0, "youtube/clock-ticking.mp3", -4, len=1.2, lp=4000); fx("nine", 1.0, CHIME, -18, rate=.8, lp=2500); fx("ninesixty", .05, CHIME, -18, rate=.8, lp=2500); fx("letgo", 1.08, "kenney-impact/impact-wood-light-000.ogg", -4)
air("ceiling", .05, -15); body("ceiling", .42, -4, 7); air("floor", .65, -15); body("floor", 1.05, -3, 2)
steps("sister", (.35, .85, 1.35), -22, WOOD, 4)
body("two", .75, -12, 7)
air("outdoors", .3, -10, .7); air("ft16", .3, -13); air("ft64", .25, -13, .75); air("ft400", .3, -12, .65)
fx("bus", .2, "youtube/sports-car-tunnel-passing.mp3", -19, skip=4, len=2.2, out=.9, lp=900, **{"in": .7}, on=0)
steps("running", [.12 + i * .29 for i in range(int((SH["running"]["d"] / 30 - .1) / .29))], -15); steps("frontdoor", [.12 + i * .29 for i in range(int((SH["frontdoor"]["d"] / 30 - .5) / .29))], -18)
air("outnine", .1, -9, .7); fx("lamp", .5, "kenney-impact/impact-metal-medium-000.ogg", -9, rate=.5, lp=1800); fx("lamp", .5, "rubberduck/body-hit-07.ogg", -6)
fx("shoefall", 1.2, "kenney-impact/step-concrete-002.ogg", 0, rate=.85); fx("shoefall", 1.36, "kenney-impact/step-concrete-003.ogg", -8)
air("eleven", .95, -14); fx("hedge", .12, "tinyworlds/step-leaves-01.ogg", -14, rate=.7); fx("hedge", .17, "tinyworlds/step-leaves-02.ogg", -13, rate=.75); fx("hedge", .12, "rubberduck/body-hit-07.ogg", -10); fx("hedge", 1.2, "tinyworlds/step-leaves-02.ogg", -12)

fx("soup", 1.80, "kenney-impact/impact-wood-light-000.ogg", -13)
CRASH = "pixabay/falling-pebbles-rocks-boulders.mp3"; BR = "rubberduck/breaking-01.ogg"
fx("crack", .75, BR, -16, rate=.7, len=.6); fx("breaks", .0, CRASH, -17, skip=.1, len=1.5, out=.8); fx("breaks", .05, "kenney-impact/impact-plank-medium-001.ogg", -11, rate=.7)

am("youtube/ambient-hum-pitched.mp3", "laundry", "gloves", -12, 8, lp=900, out=1.0); am("youtube/ambient-hum-pitched.mp3", "noknot", None, -21, 3, lp=600, out=.7, **{"in": 1.2}); steps("laundry", (.2, .65, 1.1), -14, WOOD, 4); fx("breakfast", .3, "rubberduck/dishes-02.ogg", -18, lp=5000)
fx("almost", 0, "youtube/clock-ticking.mp3", -4, len=1.2, lp=4000); slip("knot", .55, -11, .4)
taut("halfway", .55, -5); slip("dont", .72, -18, .35); slip("dont", 1.0, -17, 1.2)
fx("thruceil", .45, "kenney-impact/impact-wood-light-000.ogg", -16, rate=.8); air("thruceil", .1, -13, .7);  air("thruroof", .15, -14, .6)
taut("snaps", .40, -13); fx("snaps", .40, "rubberduck/body-hit-01.ogg", -7, rate=.7); strain("snaps", .95, -22)
slip("slip1", .53, -8, .45); slip("slip2", .23, -7, .45)
for q, t, db in (("climb1", .4, -13), ("climb1", 1.3, -15), ("climbroof", .7, -14), ("climbroom", .5, -14), ("climbhole", .8, -15)): fx(q, t, "youtube/sheet-woosh-thin.mp3", db, rate=1.25, lp=3000, skip=.5, len=.45, out=.2, on=0)
fx("climbhole", .55, "rubberduck/footstep-wood-02.ogg", -12, rate=.8)

strain("feetpipe", .6, -20); slip("wornout", .7, -11, .5)
body("land", .70, -5, 2); fx("land", .84, "rubberduck/body-hit-07.ogg", -9)
BREATH = "youtube/short-breath-series.mp3"; fx("frontdoor", .1, BREATH, -15, len=1.6, out=.4, on=0); fx("climbhole", .1, BREATH, -17, len=1.5, out=.4, on=0); fx("fiftyone", .1, BREATH, -17, skip=.4, len=1.4, out=.4, on=0)
B = {x["file"] for x in S + A if not os.path.exists("D:/studio/assets/sfx/" + x["file"])}; assert not B, B
one = lambda x: "  " + json.dumps(x)
open(D + "sound.json", "w", newline="").write('{"music": null, "sfx_duck": 9,\n "amb": [\n' + ",\n".join(map(one, A)) + '\n ],\n "sfx": [\n' + ",\n".join(map(one, S)) + "\n ]}\n"); print(len(S), "sounds,", len(A), "backgrounds")
