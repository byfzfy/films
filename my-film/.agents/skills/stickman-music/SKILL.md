---
name: stickman-music
description: "Use when a Stickman film (animation: stick) has a song the director uploaded (src/films/<film>/music.json exists): building the story on the song, putting the turn on the drop, cuts and movements on beats, slow motion into a drop, the four sync modes, talking over music, the loop at the end, and how to measure if it really sits. Never for Normal or Roblox Style, never without an uploaded song."
---

# A song in a Stickman film

Only the director's own upload. Never download, make or suggest other music. No `music.json` = no music, and nobody asks for it.
Files: `music.json` (the choice, never change it), `beatmap.json` and `MUSIC.md` (beats, drops, sections in seconds of the film), `score.json` (yours, only when the song must begin at another bar), `music_check.json` (what a program measured).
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
- Saying that somebody heard it. Programs measure; the director listens.
- Saying that the rights are fine. Only the director knows. YouTube can claim or block the video.
