THREE.JS BLOCK ENGINE (second way to make "Roblox Style" films; the first is Blender, studio/blender/blocky)

  node studio/blocky3/build.mjs <film> check | still 0.5 2 | strip 1.2 8 | render | same 1.2

A film is src/films/<film>/story.json and, when the voices exist, voice.json from studio/voice (word times and mouth shapes).
Without voice.json the word times are estimated. "check" writes film.json and camera.json, the same shape as in our other films.
Pictures go to D:/studio/web-data/blocky3/<film>. Example: src/films/blocky3-test/story.json

UNITS   metres, x right, y away from the viewer, z up. Facing in degrees: 0 right, 90 away, -90 to the viewer. Times inside a shot are seconds from its start.

story.json
  wide      true = 1920x1080, otherwise 1080x1920
  head tail gap   silence before, after and between the lines (gap: {"l2": 0.4})
  length    seconds, only for a film without lines
  keys      yellow caption words: {"l1": ["vote"]}
  audio     finished mix inside public/ (optional)
  cast      name -> look, the same words as people.py: skin hair hairc eyes top trim pants shoe sole wear[] hat build, plus size and role (the voice)
  lines     id, who (role), mood, text
  shots     in order, each with
    at      second, or ["l2", "rain", -0.05] = on the spoken word; null = start of the line, ">" = its end
    key     own name       idea  what happens
    set     classroom street arena        setp  changes of the set (text, list, seed, wall, low, rows, free / cars / a, b, floor)
    look    class day gold rain night arena
    cam     move (hold push pull orbit crane reveal track whip travel dollyzoom), why (always), lens, hand
            and "see": {"at": who, "size": eyes face close medium full wide far, "side": degrees, "low": m, "room": m}, or "pos" + "at"
    act     name -> [[second, pose, x, y, facing, seconds it takes], ...]. More than half a metre apart = they walk, fast = they run
    face    name -> feeling, or [[second, feeling, how long]]
    eyes    name -> [[second, other name | "camera" | [x,y,z] | null]]
    gest    name -> [[second, nod shake shrug wave clap laugh tremble bow]]
    jump    name -> [[second, seconds in the air, height]]     shiver  name -> 0.01
    hit     [second] shakes the camera, hitk = how hard         blur  0..1 motion blur (12 pictures for each frame, so about 12 times slower: only for short whips)
    crowd   [{n, area [x0,y0,x1,y1] or place (desks, stands, bench), do (watch cheer walk run or a pose), mood, walk m/s, both, at [x,y], size, colors}]
    fx      [{k: rain snow embers dust confetti sparks, t, at, n, size, wind, colors}]   dust and confetti with t = one burst, without t = in the air
    shadow  half width in metres of the sharp shadow area (9)

IN REMOTION   <Blocky story={story} voice={voice} />, length and size from blockyMeta(planOf(story, voice)).
NEW THINGS    a set: sets.ts, its floor in ground.ts, its name in names.ts. A light: looks.ts. New poses or feelings in the Blender library: run  python -X utf8 -B studio/blocky3/acting.py
RULE          nothing may remember an earlier frame. No Math.random, no clock: only the tick.
