# Song and story, version 2: what was built and what is proven (2026-12-25)

Request, word for word: `BRIEF.md`. Plan: `PLAN.md`. Only for Stickman videos with a song the director uploaded and chose. Nothing was downloaded, made or bought.

## What a new Stickman video with a song does now, by itself
1. **The whole song is measured** once, when it is uploaded (`studio/tools/music_sections.py`). Every passage gets six scores: feeling, build-up, drop, melody, rhythm, cinema. Loudness is shown but gives no advantage.
2. **The writer** gets the list of passages and says what the music has to do in every stretch, and which word is the turn.
3. **After the voice is recorded** `studio/tools/music_arrange.py` tries the orders of bars that fit the story and keeps up to three. The turn falls on a real drop. Joins sit on bars where the music is alike. The end leads back into the beginning.
   What it may do to the song: cut on bars, muffle it while the story is quiet, hold the bass back before the turn, half a bar of breath before a drop that has none. Whether people like the breath is not known: two reviews called it too empty.
4. **The planner** writes the big moments (turn, reveal, sacrifice, transformation, ...) with their size, and puts movements and cuts on them. `music_check.py` says which ones miss a strong place of the song and by how much.
5. **After the mix Gemini listens** to the finished sound (`studio/tools/music_listen.mjs`), through the free login. Its points go to the repair step. If the sound changes afterwards it listens again, three times at most.
6. **By hand stays by hand.** "I choose the part" keeps the handles, the times, the volume and the four ways to follow the song. Single passages can be heard and chosen. Other arrangements can be taken with one press. An order written by hand is never replaced.

## When the site may say "heard"
- Gemini must first repeat the spoken words (or find a secret test tone). Otherwise the page says that nobody listened and only measurements count.
- It is believed about cuts only when it finds a cut that was spoiled on purpose, 4 of 4 times.
- After a change of the sound the page says that it was changed after listening.
- Older listening tools told Gemini "do not use tools", which made it deaf. Repaired in `audio_review.mjs` and `gemini_review.mjs`, and both were run once for real.

## Measured
| Test | Result |
|---|---|
| Old films, old mixer against new: `auto12242`, `auto12243` as it is now, `everything`, a film without a song, a film with a part chosen by hand | the sound is identical, byte for byte |
| "Is this mix out of date" for `auto12242` and `auto12243` | the same before and after |
| One section made 3 dB louder that was not chosen | the same choice: louder does not win |
| Noise, and a song without a beat | played in one piece, never cut, and it says so |
| Eight arrangements (four songs, two stories) | the turn on a drop in all eight. Time: 3 to 19 s a film |
| Breath before the drop, seven films measured | six had none and now go to about -50 dB, then the drop at about -15 dB; one song has its own quiet there |
| Song found again in three finished video files | 0.0 ms off |
| Real jobs of the website on a test film | passages 3 s, mix 12 s, listening 331 s; the end leads back into the beginning; 0 ms off |
| Steps the site still has to do, old code against new, on a copy of the database | the same for `everything` (next: the final drawing), `auto12243` and `auto12242`. A film without a song skips the new steps |

## Really heard (by Gemini, not by a person, and not by Claude)
Every mix below was proven to be heard. Opinions, one listener each, out of 10:
- Race story, song ETERNITY: 4.9, then 5.0, then 6.3 after the bass was held back.
- 100 days story, song BLUFF: 4.8, then 4.7, then 5.2 with the breath. The same story and song once more through the website: 4.8, so half a point is only noise. Song "dm" on the same story: 5.0.
- When its ear passed the test (four times), it did not notice the weakest join: 0 of 4 every time.

**No improvement is proven by these numbers.** They move by a point on their own, and the pictures and effects of these test films were timed for other arrangements. What it said more than once: hard songs stay at one strength, effects fight the beat, and a comeback on the same loop feels less big. A song that changes more helps more than any program.

## Picking a song by itself (director, 2026-12-25: "Yes, pick for me")
New Stickman videos only, live since 02:58. Create has three choices: Pick for me (default), My song, No music.
- **Short:** the writer of the story picks one uploaded song and says why; the video is built on it. A wrong answer goes back once, then a program takes the least used song.
- **Long:** songs play only in one to three big moments, together at most 35 percent of the video (the director's wish of 2026-12-24 for the nine-minute film). The sound step names scene, second and drop; a program cuts the song. Measured on one test mix: the drop 0.0 ms from its picture, nothing of the song outside its moment.
- "No music" on the page, or in the person's own words, is respected. Films from before, Normal and Roblox are never touched. An empty library means no music.
- While a long video is being made, its songs cannot be taken out or replaced (the page says why); after a pause or at the end they can.
- Tests: song 89 of 89, page 119 of 119, make, crew, two, again and line all good, match 41 of 41, next steps of old films the same as before. Two single failures remain, both in code that was not changed: "the buttons work through the website" (daily-production test, fails the same with the code from before) and "no error in the log" (60 of 61: the automatic file check of the website refused to start twice). `styles.mjs` was not run: it needs the sandbox copy.

## Not done, not known
- No full video has been made this way yet. The next Stickman video with a song is the first.
- In long videos Gemini listens to the song moments (8 s before to 6 s after), never to the whole video. It has to prove itself first: say where each song begins and ends without being told, and hear no music in two stretches that have none. Its marks are one opinion. New long videos only; `everything` was listened to by hand, its files were not changed. A long moment is judged in pieces of at most 42 s (one question about 79 s ran into the four-minute limit every time). The marks for the same sound moved from 4.3 to 6.2 between two runs with slightly different questions, so a mark alone says little; problems named again and again say more.
- Songs are picked from measurements and names. Nobody heard them for the choice, and no real production has used the automatic choice yet.
- Rights: only the director knows. YouTube can claim or block a video.

## Files
Tools: `music_sections.py`, `music_arrange.py`, `music_fit.py`, `music_check.py`, `music_listen.mjs`, `studio/editor/mix.py`. Website: `lib/{music,song,make,crew,jobs,share,stages}.mjs`, `app/music.jsx`, `app/pages/create.jsx`. Skill: `stickman-music`. Files of a film: `music.json` (`pick`), `score.json`, `arrange.json`, `moments.json`, `music_check.json`, `music_heard.json`.
Way back: `C:/Users/gabri/studio-cache/backup-music-20261225-013019` (tools) and the newest `backup-versions-...` (website).
