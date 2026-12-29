---
name: stickman-music
description: "Use when a Stickman film (animation: stick) has a song the director uploaded (src/films/<film>/music.json exists): building the story on the song, putting the turn on the drop, cuts and movements on beats, slow motion into a drop, the four sync modes, talking over music, the loop at the end, and how to measure if it really sits. Never for Normal or Roblox Style, never without an uploaded song."
---

# A song in a Stickman film

Only the director's own upload. Never download, make or suggest other music. No `music.json` and `want.json` without `"song": "auto"` = no music, and nobody asks for it.
`"song": "auto"` (default for new films since 2026-12-25) = the studio picks from the uploaded songs. Short: the story step writes `"song": {"id","why"}` into script.json and builds the story on it. Long: the sound step writes `"music_moments"` into sound.json, one to three big moments, and a program turns them into `"music"`: never edit that list by hand.
Files: `music.json` (the choice, never change it), `beatmap.json` and `MUSIC.md` (beats, drops, sections in seconds of the film), `score.json` (the order of the passages), `music_check.json` (what a program measured), `music_heard.json` (what Gemini heard, or that nobody heard it).

## Who chooses the part: `pick` in music.json
- `"auto"` (new songs): the studio measures the whole song (`sections.json` in the library: feeling, build-up, drop, melody, rhythm, cinema for every passage; loudness gets no advantage). After the voice is recorded `music_arrange.py <film> --all` joins the passages that fit `music_plan` best, puts a real drop on `turn` and writes `score.json` and `arrange.json` (up to three orders, with reasons). You do not choose passages. You write `music_plan` and `turn` in script.json (story step) and `moments.json` (plan step).
- `"hand"`, or no `pick` (older films): exactly the part the person chose. Never move it.
- A `score.json` that somebody wrote by hand is never replaced.
- What the arranger may do to the song: whole bars, joins where the music is alike, muffled while the story is quiet, the bass held back before the turn, half a bar of breath before a drop that has none. Never another song, never new notes.

## moments.json (plan step)
`[{"scene","at","kind":"turn|reveal|sacrifice|transformation|hit|decision|loss|reunion|calm","who","what","big":1-3}]`, `at` in seconds of the scene. A 3 must fall on a drop, the start of a phrase, a strong bass hit or a sudden quiet; a 2 on a bar; a 1 is free. `music_check.py` tells which ones miss, and by how much. Movements and camera cuts belong to the big ones first.
Command: `node studio/web/cli.mjs music <film>` lays the song under the film again, runs the engine and says what misses the song.

## Order
1. **Story on sections.** Calm part: who it is and what it costs. Build-up: the trouble grows. Drop: the turn. High part: the comeback or the fight, without talking. End: the last picture falls into the first.
2. **Voice.** Few words, about 1.6 a second on average. A short line right before the drop, then silence: the drop answers it.
3. **Times.** `GAP, HEAD, TAIL = fit(turn=("s6", ">"))`: line s6 ends just before the drop and nobody speaks for a second after it. (`"stood"` instead of `">"` puts that word on the drop: only for one single strong word at the end of its sentence.) Scenes at `cut("s3", "But")`, `bar(8)`, `bestdrop()`. Only pauses change, never a recorded word.
4. **Movements.** `tempo("pullup", 2)` = one pull-up in two beats. The contact is on the beat (the chin over the bar, the foot on the ground), not the start of the movement.
5. **Slow motion.** `slow=slowinto(AT, bestdrop())`: slow until the drop, full speed from the drop on. Once or twice in a film.
6. **Hits.** `impacts(at, end)` for `hit=[...]`, dust and sparks. At most three in a scene, and only where something in the picture really hits.
7. **End.** `LENGTH = ending(t)` or the TAIL of `fit`: the film stops at a bar end where the song goes on into its beginning.

## The four modes
| Mode | Cuts | Movement | Hits |
|---|---|---|---|
| Automatic cinematic | on beats, big ones on bars | the most important one | drop and a few more |
| Aggressive beat | every one or two bars, faster in strong parts | on the beat all the time | every strong one that has a contact |
| Emotional | where the section changes | free | none |
| Background only | for the story | free | none |

## Mistakes
- An effect on every beat: after five seconds nobody feels it any more.
- The drop on a quiet picture, or the turn half a second after the drop.
- Talking through the strong part. The program lowers the song under every word, so a voice there takes the power away.
- Many sound effects on top of a song.
- Saying that somebody heard it when `music_heard.json` says `"heard": false`. `music_listen.mjs` believes Gemini only after it repeated the spoken words (or found a secret tone), and believes it about joins only when it finds a cut that was spoiled on purpose. Its opinion is one opinion. Never write "do not use tools" in a listening question: that makes Gemini deaf.
- A loud drop before the turn: it takes the force out of the turn (heard 2026-12-25).
- Saying that the rights are fine. Only the director knows. YouTube can claim or block the video.
