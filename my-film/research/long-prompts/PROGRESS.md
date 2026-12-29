# Long prompts (100,000 characters): progress

Brief: `BRIEF.md`. Rules between editor and pipeline: `CONTRACT.md`. Backup of the live website before this: `C:/Users/gabri/studio-cache/backup-web-2026-12-24-prompts`.

## Done in `studio/web-next`, not yet live (2026-12-24 03:25)
- One limit for everything: `LIMIT` in `lib/recipes.mjs`. Too long = refused with the number, nothing is cut.
- `lib/wish.mjs` (new) carries the text. Every step that decides something gets it whole: idea, story, plan, every scene animator, sound, edit, repairs, texts. Joining and correcting get a pointer to it.
- `src/films/<film>/REQUEST.md` holds the text word for word. It is put right before each step.
- Text over 2,000 characters: Claude also writes `request_check.json` (every instruction, where it goes). A program checks that the quotes are real and no passage is missing.
- Text over about 200,000 tokens: Claude reads it from the project in parts (`cli.mjs request <film> <part>`); the step does not count until every part was opened.
- Found and fixed: "Generate for me" lost the text after the idea step; "Change it" was cut at 4,000; the chat at 20,000; a question stopped by the limit continued with 4,000; copies kept 3,000; reasons for a no 2,000; ChatGPT tools 3,000 / 4,000 / 8,000; what was written in Improve Idea did not reach the production.
- Improve Idea splits long texts into pieces of 12,000 and checks wishes in groups of 40.

## Measured
- `test/long.mjs` 302 of 302: 10,000 / 25,000 / 50,000 / 100,000 characters x Normal, Stickman, Roblox Style x own idea and Generate for me, letter for letter. Claude was a stand-in there.
- Real Opus 5.6, one message, 100,000 characters: six secret codes from start to end given back (`test/long-real.mjs`).
- Real Opus 5.6, reading in parts: 42,001 characters, 5 of 5 parts opened, 5 of 5 words (`test/parts-real.mjs`).
- Orders without a wish: 0 of 648 changed. Orders with a wish: 68 changed, on purpose.
- Older tests: improve 56, research 42, limit 41, make, crew, refs 36, mastery 26, run 85, runs 24, remote 51, styles 415. projects 60 of 61: the check "no other project changed" ran while the music test video was being written; to be repeated.

## Not proven
- No whole video was made from a 100,000-character text.
- No real iPhone.

## Editor (2026-12-24 03:46)
- `app/prompt.jsx`, `lib/drafts.mjs`, `test/editor.mjs`: 177 page checks and the API checks good; press 82 on a quiet PC (it stumbled twice while the music video was being made at the same time). Pictures: `D:/studio/editor-pics2`.
- When the sign-in runs out, a text that is not on the computer yet stays on the device and is sent after the next sign-in.

## Found on the way: production with several helpers stood still after the first repair
- `lib/crew.mjs`: a repair changes the scenes, that made the check out of date, and the round waited for the check while the check waited for the round. Fixed, with a test (`test/repair.mjs`: the old code fails it, the new one passes). The small music video went on after the fix.

## Open
- Installed live 2026-12-24 03:57 (backup `C:/Users/gabri/studio-cache/backup-web-2026-12-24-prompts`). Checked live: pages answer, 100,001 characters are refused with the number, pictures of Home and Create at PC and phone size. Not checked: a real iPhone.
- Check the 4:00 research (Opus, twelve ideas).
- Repeat `test/projects.mjs` when no test video is being made.

## Three more faults the music test video found (2026-12-24 04:07), fixed
- `studio/tools/sound_look.py` stopped when a sentence begins before the film (the empty start of a recording is skipped). It now measures the part inside, and reports a sentence whose words are cut off at the start. Old version: `D:/studio/backups/sound_look-2026-12-24.py`.
- `lib/make.mjs`: the message blamed Gemini whenever its name stood in the list of parts. Now only when Gemini is the reason.
- `lib/see.mjs`: `compare` called a function that no longer exists.
- The first one works everywhere at once. The other two are in `studio/web-next` and go live when the 4:00 research is finished.

## The first real long text (2026-12-24 04:02)
- The director started `auto12242` with a text of 22,003 characters. It arrived complete, letter for letter, in the idea, story and plan steps (checked in the job files).
- The button said "Long video", the text said "YouTube Short, 1080x1920, 40 to 50 seconds". The plan step was told to draw wide pictures. 04:13: paused with the website's button, format set to Short and 48 s, plan started again with the whole text. Story, voice and titles kept. The old setting: `D:/studio/backups/auto12242-format/`.
- New on the Create page (`formatIn` in `lib/recipes.mjs`): a notice when the text names another format than the button, with one press to put it right. Tests: `test/format.mjs`, editor 94 (PC) + 97 (phone), projects 61, repair, crew.
- LIVE since 2026-12-24 06:19 (backup `studio-cache/backup-web-2026-12-24-format`): `lib/make.mjs`, `lib/see.mjs`, `lib/recipes.mjs`, `app/pages/create.jsx`, `app/css/prompt.css`, `test/`.
- The 4:00 research ran by itself: done after 12.3 minutes, 12 ideas (7 long, 5 Shorts), every AI step answered by claude-opus-5-6 (table `runs`).

## The finished preview of that text (2026-12-24 06:18)
- `auto12242` is ready for the director's yes: upright, 48.07 s, 40 scenes. Measured by a program: 30 of 30 cuts found lie on a beat (39 planned), the turn is 7 ms from the drop, the song dips 14.9 dB under the voice. `hook-check.py`: pass. Nobody listened; Gemini did not watch it (no credits). Claude's own score 8 of 10.
- Known differences from the text: day 50 (Y refuses the controller instead of putting it down gently), no chromatic aberration.
- FOUND: the text asks for `FINAL_SHORT_NO_MUSIC.mp4` and three YOUTUBE_ files. `request_check.json` said "made in the last step", but no step made them. NEW, live since 06:29 (backup `backup-web-2026-12-24-extras`): `extras()` in `lib/wish.mjs` finds such wishes, the export writes the text files, and the new last step `nomusic` (`studio/editor/no_music.py`) makes the version without music from the stems and checks that the song is really gone. Tried on the real preview: song found 0.961 before, 0.023 after. Test: `test/extras.mjs`.
- NOT PROVEN: the whole last stretch (final render, check, export, no-music) on this film. It starts when the director approves.
- Open: the Stick engine draws scenes without their own look in "night" (task 31). Repair only after this film is finished, because its pictures are tuned to it.
