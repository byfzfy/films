# Contract of the Stickman style (key `stick`)

Written 2026-12-23, second version: the figures and places are real 3D now, drawn by **Blender (EEVEE)**. The first version of this file (pictures from Chrome) is void.

## What the website needs

| What | Value |
|---|---|
| Style key | `stick` (Normal = no key / `story`, Roblox Style = `blocky`) |
| Engine | `studio/blender/stick/engine.py` |
| Proof which engine drew a film | `studio/blender/<film>/film.py` matches `/stick\/engine\.py/`; `src/films/<film>/plan.json` and `film.json` carry `"style": "stick"`; the `data` command prints `STYLE stick <finish>` |
| film.py of a new film | exactly the three lines below |
| Seed folder to copy | `studio/blender/zzstickdemo/` (film.py + shots.py) |
| Guide for the animating agent | `studio/blender/stick/README.md` |
| Files a film owns | `shots.py`, `world.py` (optional), in `studio/blender/<film>/` |
| Format | `src/films/<film>/render.json` `"wide": true` = 1920x1080, otherwise 1080x1920 (tests: env `SH_WIDE=1`) |
| Overlay (captions, score, labels) | `<StickFilm film={F} name="<film>" ... />` from `src/stick/StickFilm.tsx`; copy `src/films/zzsticktall/Overlay.tsx` |
| Ready mark | `studio/blender/stick/ready.json`, written only by the main session |

```python
"""Stickman film. The engine is ../stick/engine.py; only shots.py and world.py belong to this film."""
import os; HERE = os.path.dirname(os.path.abspath(__file__)); os.environ["STICK_FILM"] = HERE; ENGINE = os.path.join(HERE, "../stick/engine.py")
exec(compile(open(ENGINE, encoding="utf8").read(), ENGINE, "exec"))
```

A film whose style is `stick` but whose film.py does not match the regex must be stopped with a clear message, never drawn with another engine.

## Commands (the same as for the other styles)

```
blender -b --factory-startup -P studio/blender/<film>/film.py -- <out> data
... -- <out> shots [scale%] [key,key|all] [n]        ... -- <out> <first> <last> [scale%] [step]
... -- <out.json> probe                              ... -- <out.json> manifest       ... -- <job.json> work
python -X utf8 studio/render/render.py <film> draft|preview|production --workers 1
```
`data` also reports heads behind the score board and scores that change unseen; these lines count as warnings.
`blender -b --factory-startup -P studio/blender/stick/feet_check.py -- <film>` measures sliding feet on the drawn skin.

`data` writes `film.json` (scenes, lines, HUD in ticks, steps, head positions for labels), `camera.json`, `plan.json` and prints a movement audit (`N motion warnings`, `MOVE ...`, `FEET ... largest slip`). `scene_audit.py`, `cuts.py`, `part_run.py`, parallel agents that write scenes, single scene redraw and Live clips use the same protocol as `blocky`.

## Running arms and the joint check (2026-12-24)

The last line of every new film's `shots.py`, after `SHOTS`, is `import stick_body; stick_body.on(globals())`. Write it exactly like this, without the name `SHOTS`: `studio/tools/parts.py` refuses a film in which `SHOTS` is used after the list, and then no scene animator can work. Without the line the elbows of `run` and `sprint` flip backwards (measured in `auto12242` and `everything`). `data` then prints one `JOINTS` line with the ranges and one `JOINT` line for each wrong elbow, shoulder, knee, hand or head; repair them all before a render. `joints=0` on a scene keeps the old arms, `armk` changes the swing.
Look at a run without glow, sparks and blur too, effects hide broken arms: test film `zzstickrun` (side, front, rear). Another film is measured without touching it by `zzjointcheck` (film name in `src/films/zzjointcheck/check.json`).
The same line also turns the shoulders of walkers against the legs, lets the rear foot leave the ground when one run goes over into another (before, the body sank to the road for four pictures), and calms heads that jump more than 10 degrees in a tick. `air=("pose",)` names movements that are no steps (rolling, being carried), `extra={"scene": dict(...)}` sets a value for a scene that somebody else is writing. `WALKS` is the line for walkers. `stick_joints.py` is part of the fingerprint of running scenes: a change there draws them again in every film that uses it.

## Settings a film may carry in shots.py

`FINISH = "toon"` (default: two flat tones, ink line) or `"round"` (softly shaded, ink line). `CAST`, `HUD`, `LENGTH`, `VOICE`, `BPM`: see README.md.

## Skills per step

| Step | Skills |
|---|---|
| idea | stickman-production, stickman-storytelling, stickman-trait-battles or stickman-discipline-stories, stickman-competitor-research |
| story | stickman-storytelling, stickman-visual-metaphors, stickman-retention |
| scenes | stickman-animation, stickman-environments, stickman-cinematography, stickman-character-design |
| battles | stickman-competition-design, stickman-physics, phonk-beat-sync |
| check | stickman-quality-control |
| covers | youtube-thumbnail-system (picture from this film, stick figures) |

## Pictures the website may show

`studio/blender/stick/pictures/`: `characters.jpg`, `movements.jpg`, `places.jpg`, `finish.jpg` (toon beside round), `button_tall.jpg` and `button_wide.jpg` (one own production still each, for the style button). `before_after.jpg` may be shown too. `reference.jpg` and `finish_reference.jpg` contain pictures of another creator: internal only, never on the website and never in a film.

## Known limits

- The finished `zzstickwide` clip was drawn before the last fix in `mountain()` (stones now lie as deep as the lowest ground under them): in its scenes `fall` and `dark` one flat stone by the lantern still floats. New films do not have this. The next render of the clip draws all its scenes again.
- Two traits of nearly the same colour in one shot give a warning in `data` (Discipline / Focus / SelfControl, Consistency / Persistence / Patience, HardWork / Courage / Confidence). The website may simply not offer them together.
- `render.py` goes on with an old `manifest.json` when the manifest command of a film crashes; then old pictures are used again. After an engine error delete `C:/Users/gabri/studio-cache/<film>/manifest.json` before the next render.
- `scene_audit.py` says "the camera does not move at all" for orbits and pushes toward a person. It measures how the target moves in the picture.

## Sound rules

Music only when the director uploaded a song for this film (`music.json`, any kind of story, skill `stickman-music`). Without it the cues run on a provisional grid and the film stays without music. Narration is optional: a film without `script.json` lines needs `LENGTH` in shots.py.
