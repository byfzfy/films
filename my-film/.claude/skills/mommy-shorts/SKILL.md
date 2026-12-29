---
name: mommy-shorts
description: Use whenever a Mommy Short is wanted ("Make a Mommy Short", "another Mommy Short", "three Mommy Shorts", "a Mommy Christmas episode", "a sequel", "a Mommy version of this idea"). A family-friendly 3D cartoon comedy about Tater the bunny, Mommy and Crumb the hamster, driven by dialogue. Holds the cast, the permanent voices, the way of writing the jokes, the Blender engine and every step from idea to finished video.
---

# Mommy Shorts

A separate series from the What If Shorts. Real 3D cartoon characters in Blender, talking to each other. No narrator, no music, no numbers on screen.
Read first: `studio/series/mommy/BIBLE.md` (who everybody is), `research/mommy-shorts/REFERENCES.md` (what was learned from the reference creators, and what we never copy).

## Two different shows (director, 2026-12-23) - never mix them
| | **A. The bunny one** (`kind: "bunny"`, default) | **B. The other one: storytime** (`kind: "story"`) |
|---|---|---|
| Who | the Thistles: Tater, Mommy, Crumb | cartoon people: a kid who tells what happened, and their mommy |
| Told by | characters talking to each other, no narrator | the kid, first person, straight to us; the others get their own lines |
| Pace | slow and dry, long silences, few cuts | fast: a new picture and a new face about every second |
| Joke | the kid is serious, the world is silly, three sizes | the strangest sentence first, a twist in the last line |
| Captions | whole short sentence, speaker's colour, low | one or two words at a time, middle of the picture |
| Light | night, lamps, blue and warm | warm and soft, blurred background, face close to the camera |
| Learned from | the bunny reference: timing, holds, light | the storytime reference: craft only, never its romantic or crude subjects, never blocky game people |
| State | first episode `underbed` | cast still to be built |
The steps below are the same for both.

## What the words mean
| The person says | Do |
|---|---|
| "Make a Mommy Short" | 15 ideas for yourself, pick the strongest, make the whole episode. Do not ask which idea |
| "Another one" / "three Mommy Shorts" | the same, one after the other. Never repeat an idea in `studio/series/mommy/episodes.json` |
| "Christmas episode", "at the supermarket" | the theme is fixed, the joke is yours |
| "Part 2", "a sequel" | read the last episode's `script.json`; one thing from it comes back, bigger |
| "10 ideas" | only ideas: title, one sentence, the last line. No production |
| "Change the voice / character" | `voices.json` or `SPEC` in `cast.py`; every later episode changes with it, so say that first |

## 1. Idea (15, keep 1)
One everyday family fight that every kid knows, then one impossible thing that everybody treats as normal. Score each from 0 to 10: do I know this from home; is it funny with the sound off; does the last line surprise; can it be made with the sets we have. Drop everything that needs explaining.

## 2. Script (`src/films/<film>/script.json`, 20 to 60 seconds)
Up to 180 s is allowed since 2026-12-23 (director) when the story needs it; every extra second must earn its place.
- `segments`: `{id, who, mood, act, lines}`. `act` tells the voice how to play it: feeling, speed, where the pause is. Under 9 words a line. 10 to 16 lines.
- Start inside the problem: the first picture and the first line are the trouble. No "one day".
- It gets worse three times, each time more exact and more silly, and nobody finds it strange.
- Tater is never cheeky for its own sake: he is serious and has a point. Mommy is tired, warm and quick. She wins with fewer words.
- The biggest laugh is a silence: leave 1 to 2.5 seconds before it. **Mommy looks at us once per episode**, right after the impossible thing.
- The last line is short, flat, and lets the first picture start again.
- Family-friendly always: nothing sexual, no romance jokes, no insults, no hitting, no danger that a child could copy.

## 3. Voices (permanent)
`studio/series/mommy/voices.json`; reference recordings in `studio/series/mommy/voices/`. They are our own, made from written descriptions; never clone a real person or a reference creator.
`python -X utf8 studio/voice/cast_record.py <film> [line,line] [--fresh]` does all of it: record the lines that are missing or changed, check every word, pick the take that sounds most like the character. To do one step by hand:
```
D:/studio/venvs/qwen/Scripts/python  -X utf8 studio/voice/cast_lines.py <film> design 4
D:/studio/venvs/qwen/Scripts/python  -X utf8 studio/voice/cast_lines.py <film> clone 4
D:/studio/venvs/audio/Scripts/python -X utf8 studio/voice/cast_pick.py <film> check
D:/studio/venvs/audio/Scripts/python -X utf8 studio/voice/cast_pick.py <film> make [line=file,...]
```
Every word must be heard right (WER 0). Listen to the best takes with `node studio/tools/listen.mjs` (Gemini hears; Claude does not: say who listened). Keep one character sounding like one person: look at `like`.
A new character needs three written voices, three takes each, a blind test, then a reference file.

## 4. Pictures
- `studio/blender/<film>/film.py` is three lines (copy `underbed`: `import look; look.run("<film>", HERE)`), `shots.py` holds the acting. The engine `studio/blender/mommy/engine.py` adds breathing, blinking, eye darts, lip sync, late ears and squash by itself.
- People: `build("tater" | "mommy" | "crumb" | "mouse" | "mole")` in `cast.py`. Places: `sets.py`. A new place is a new function there, so that the next episode has it too.
- One shot per line, plus reaction shots without words. Poses are named pieces (`"bed", "hold", "scared"`) with a time. Eyes move first, then the head, then the body.
- Heads and ears stay whole in the picture: use `back` to step away. Words sit at 1330 from the top; nothing important in the lowest 22% or the right 12%.
- Look at pictures before moving pictures: `blender -b --factory-startup -P studio/blender/<film>/film.py -- <folder> shots 35 all 1`, then `python -X utf8 studio/tools/sheet.py <out.jpg> 7 260 <folder>`. Then look at strips 3 to 5 pictures apart.

- One quick look at a scene: `node studio/web/cli.mjs strip <film> <scene>` (12 pictures, about 8 seconds). Look at every scene like that before the full render, for these faults of episode 1:
  - something hanging in front of a face (move it away before the face arrives);
  - a thing in an open hand: `cR=.95` closes the hand around it, and the thing stays until he puts it down in the picture, also after a cut;
  - an arm above the shoulder pulls the sleeve into a web: keep hands below about .52;
  - an upside-down head that hovers: its shadow must touch it;
  - a paw that turns shows its loose arm: move it, do not turn it.
- A change in `engine.py`, `cast.py` or `sets.py` makes every scene count as new. A change in `shots.py` redraws only that scene.

## 5. Sound, edit, checks
A voice behind something: `"behind": {"<line>": 2600}` in `sound.json` takes the high tones away.
`sound.json` with `"music": null`. Licensed recordings only, quiet and few; leave the biggest laugh completely silent. `studio/editor/mix.py <film>`.
Captions: `src/films/mommy/CastFilm.tsx` (each speaker has a colour).
`python -X utf8 studio/render/render.py <film> preview`, look, fix, then `production` (1080x1920, 60 pictures a second).
Then `studio/editor/qc.py`, `scripts/hook-check.py`, a Gemini review of the real video, fixes, and again.

## 6. Hand over
`out/<film>-final/`: FINAL_SHORT.mp4, THUMBNAIL.png, one upload text (title, description, hashtags, tags, file locations), QUALITY_REVIEW.md, a small watch copy sent first. Add the episode to `studio/series/mommy/episodes.json`. **Never publish.** Shorts do not count towards the 4,000 watch hours: link the episode to a long video.

## Look it up first (director, 2026-12-22)

Never write "I would need to check". Check, then give the number with its source and time.
- Channel, video, retention, swipe and watch-hour numbers: `node studio/web/cli.mjs brief`, then `node studio/web/cli.mjs tool <name> '{}'` (`getChannelStatistics`, `getVideoAnalytics`, `getRetentionData`, `getSwipeAwayRate`, `getMonetizationProgress`, `refreshYouTubeAnalytics`).
- Order of sources: StudioCraft's own data, a fresh update, YouTube Studio, vidIQ (save the credits), TubeBuddy, the last snapshot with its date.
- "Qualified" watch hours come only from Studio's Earn page.
- If every source fails, say which ones failed. Never invent a number or claim a lookup that did not happen.
