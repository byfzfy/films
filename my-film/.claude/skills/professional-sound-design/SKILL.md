---
name: professional-sound-design
description: "Use when choosing, placing and mixing sound for a film: licensed effects, quiet backgrounds, layered hits, material sounds, distance and side, silence, sound before picture, ducking under the voice, sound.json, stems, loudness and listening tests. Voice acting is in emotional-voice-direction."
---

# Sound and mix

## Purpose
Every sound makes a thing real or a feeling stronger, and no word is ever lost.

## When to use
After the scene times are fixed. Also when a review says "annoying", "empty", "I did not understand".

## Techniques
**Rules of the director:** stories have no music. Phonk only in trait battles and lane Shorts, supplied by the director and logged. Effects are licensed recordings from our library, few and soft. Nothing is made with maths unless the director asks.

1. **Choose like a camera.** One or two sounds per scene: the one the story needs, then the one that makes the place true.
2. **Layers of a hit:** click 0 to 30 ms, body 30 to 200 ms, tail 200 to 800 ms. Two recordings are mostly enough. Everything below 40 Hz goes, except wanted rumble.
3. **Material.** Weight and surface must fit: bare foot on wood, sneaker on stone, car on road. A wrong material is worse than silence.
4. **On the picture.** The loudest moment of the sound sits on the contact picture. Whoosh 0.1 to 0.2 s earlier.
5. **Distance.** Far away: quieter, fewer highs, more room. A wall in between: only the lows.
6. **Side.** Where it is in the picture, but only half way. Voices stay within a third of the middle (phones).
7. **Background** never stops completely and never has a hole. A new place starts quietly 0.2 s before the cut.
8. **Silence** 0.4 to 0.8 s before the most important moment: take the background down too, not only the effects.
9. **Repeat with change.** The same sound the second time slightly lower or shorter, or as a wanted echo of the story.
10. **Loudness:** the whole at -14 LUFS, highest peak at -1 dBTP or lower. The voice leads; effects go down while somebody speaks.

## How we do it
`src/films/<film>/sound.json` names a scene and a second in it, so sounds move along when times change:
```json
{"music": null, "sfx_duck": 9,
 "amb": [{"file": "youtube/outside-night.mp3", "from": ["slip1", 0], "to": ["land", 1.5], "db": -30, "in": 0.3, "out": 0.8}],
 "sfx": [{"s": "drop", "t": 0.633, "file": "kenney-impact/impact-metal-heavy-002.ogg", "db": -3, "rev": 0.25},
         {"s": "drop", "t": 0.633, "file": "kenney-impact/impact-soft-heavy-001.ogg", "db": -5, "pan": 0.2, "lp": 6000}]}
```
`skip`, `len`, `rate`, `lp`, `hp`, `rev`, `pan`, `in`, `out` shape a sound; `behind` puts a voice behind a wall.
```
D:/studio/venvs/tts/Scripts/python -X utf8 studio/sound/sfx.py search "heavy metal door slam" -n 5 --max-dur 4
D:/studio/venvs/audio/Scripts/python -I studio/editor/mix.py <film>            # writes four stems and public/audio/<film>-mix.wav
```
All files are brought to the same loudness first, so `db` means the same for every sound. The licence of every file is in `studio/sound/manifest.json`.

Outside the mixer (verified 2026-12-13, 7.4 dB down under a voice): `sidechaincompress=threshold=0.05:ratio=4:attack=15:release=350` with `apad` on the voice and `amix duration=first`; without them the file ends with the voice. Threshold 0.02 and ratio 10 were too much (15 dB). Side by hand: angle = (x + 1) x 45 degrees, left = cos, right = sin; x = 0.5 gives 0.383 and 0.924.

## Examples from our films
- Layered hit: `src/films/strength/sound.json`, scene `drop` at 0.633 s: metal with some room, plus a soft heavy body.
- Sound before picture: `src/films/shadow2/sound.json`, scene `caught` at -0.02 s.
- Voice behind something: `src/films/underbed/sound.json` (`behind`).
- Day and night have their own background: `src/films/fallup/sound.json` (21 backgrounds, 88 sounds in 3.5 minutes).

## Common mistakes
- A sound for every movement and every caption.
- Groans and strain as recordings: they often sound like something else. Use once, quietly, or let breathing do it.
- Birds at night, crickets at noon.
- The same hit three times in ten seconds.
- Turning the voice up instead of the rest down.
- Judging loudness by a program and calling it listening.

## Quality checks
```
D:/studio/venvs/audio/Scripts/python -X utf8 -I studio/tools/sound_look.py <film>      # hits without sound, late sounds, holes, voice against effects
node studio/tools/listen.mjs D:/studio/<film>/listen.json 4 old.wav new.wav             # blind listening by Gemini, order swapped each round
```
Write down who heard it: Gemini hears, programs measure, Claude hears nothing. The director's ears decide.

## Sources
- University of Texas, sound perspective, https://wikis.utexas.edu/display/rtf318/Sound+perspective, and Production Expert (search summary 2026-12-23, pages not opened): fewer highs and more room for distance
- `studio/sound/manifest.json` (licences), `studio/editor/mix.py`

## Proven
- Effects under the voice and without strain sounds: the reviewers' main complaint about Fell Up went away.
- Same loudness for all files, sounds tied to scenes, ducking numbers above: measured.

## Experimental
- Sound of the next place before the cut, silence that also takes the background: rarely used so far (one sound in Shadow v2).
