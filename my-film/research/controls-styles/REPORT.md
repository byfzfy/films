# Report: project buttons, Trash, three styles, twelve ideas

Checked against the files on 2026-12-23, last look on 2026-12-24 at 02:20.

**In one line:** the project buttons and the Trash are on the website and tested with throwaway projects. The better Normal style and the new 3D Stickman style are switched on for new videos. No whole video has been made with them yet.

## Part A: project buttons and Trash

| Asked | State | Proof, and what is missing |
|---|---|---|
| Menu (⋯) with Resume, Pause, Cancel, Restart, Rename, Duplicate, Archive, Delete | Done and tested | 59 of 59 checks, on throwaway projects |
| Cancel really stops everything | Done and tested | A real Blender drawing stopped in 2.5 s, three helpers in 3.4 s, a voice recording twice |
| Cancelled stays cancelled | Done and tested | Still cancelled after the website restarted |
| Delete shows name, files, space, finished video | Done and tested | Part of the 59 checks |
| Trash: restore, delete for good, empty, space | Done and tested | Every file came back after Restore |
| Shared parts can never be deleted | Done and tested | The website refuses them |
| Clean phone menu, red for danger | Partly | Pressed in phone size on the PC. Not on a real iPhone |
| Swipe left on a card | Partly | Tested with a simulated finger, not with a real one |
| Several projects at once | Done and tested | Cancel, Trash, Pause and Archive are all tested for several projects at once (press test: phone 42, PC 38 checks good). Not on a real iPhone |
| None of your projects touched | Done and tested | Compared before and after. Your Trash is empty |

## Part B: three styles

| Asked | State | Proof, and what is missing |
|---|---|---|
| Create page with three style cards | Done | All three styles can be chosen. The Stickman card shows a picture of the new engine |
| Options that fit the style | Done and tested | `studio/web/lib/styles.mjs`, styles test 238 good |
| Never change a style in secret | Done and tested | An unknown style gives an error. A fault that lost the style in Generate was repaired |
| Style decides research, story, look and checks | Partly | Tested with stand-in programs. **Never with a real full production** |
| Badges and filters everywhere | Done and tested | Styles test good. The Home badge was repaired at 22:55 |
| "Make another video in this style" | Done and tested | In the styles test. No real video made with it |
| Watch MindFrame | Partly | All 26 Shorts were watched as pictures. No sound |
| MindFrame in the daily research | Partly | In the program and in the test run of the twelve ideas. It has a profile on the Competitors page (26 Shorts, 5 described). Its subscribers are "no data" |
| Miko, Day One, Varkyn, Alan Becker and others | Partly | Notes in `watched/` and `MIKO.md`. The middle of eight long Day One films and four endings were not seen |
| 18 new skills | Partly | All 18 exist and are listed in the library. Most were never used in a real film |
| Results kept apart for each style | Partly | Filters are there. No published video was made in the new styles, so there is nothing to compare |
| Stickman kinds: battles, self-improvement, days and progress, survival, live score, quiet stories | Partly | All can be chosen. Previews exist only for one competition and one climbing story |
| Stickman with your phonk, cuts on the beat | Partly | The program reads the beats of a supplied track. Without a track it stays silent. Not checked with a real track |
| Stickman without speech | Partly | The engine allows it. No finished film |
| Why score competitions held viewers better | Partly | Measured: 10 Shots had the best value, 74.6 % stayed. The reason is still a guess |
| Compare our previews with the reference | Partly | Our own eyes only. No blind comparison |
| Quality check for each style | Partly | The style of the engine is checked in every film. The other checks ran on short tests only |
| Roblox Style stays independent | Done and tested | See `research/roblox-style/REPORT.md` |

### Stickman engine: SWITCHED ON (2026-12-24)

- **Works:** 3D figures with bones and thick outlines, 22 personalities in their own colours, 88 movements, places with real light, rain, reflections, slow motion, split lanes, live scores, names and OUT marks.
- **Proved with two finished clips in full size,** 60 pictures a second, no doubled pictures: a tall competition of 26 seconds (1080x1920) and a wide climbing story of 38 seconds (1920x1080). Both have sound and passed the final check. The wide one is only "too short for a long video", because it is a test.
- **Seen by eye:** overview pictures of both, and the two falls picture by picture. The rope, the cut off rivals and the lanes were corrected after the first look.
- **Speed:** 1.24 s for a tall picture, 0.80 s for a wide one. A Short of 30 seconds needs about 40 minutes of drawing.
- **Compared with MindFrame** (our own eyes, not blind): movement, camera and light are close. Theirs have more things in the places and richer surfaces. Our figures have no face, like theirs.
- **Weak:** a tiny light spot in the armpit, a small line at the ankle, toes sink a little into steep ground. In the wide clip one stone floats; that is corrected in the engine, the clip was not drawn again.
- **Not proven:** a whole video started from the website, and what viewers think. Nobody listened to the sound.

### Better Normal style (base-next): SWITCHED ON for new videos (2026-12-24, 00:22)

- New people with natural bodies, hands that really hold things, planted feet, three places (rain street, kitchen, school) and clearly different light.
- **Compared with the old one** by a second helper, picture by picture: better in 12 of 14 points. The helper could tell which one was new, so this was not blind.
- **One small film, tall and wide,** went through the whole chain: voice, captions, sound, final check, and one second at full size with 60 pictures a second.
- **Speed:** a calm scene takes 0.76 s for a picture, the old engine 0.65 s. A scene with motion blur costs about 3.9 s on the new engine, because every picture is drawn four times. The old engine follows the same rule.
- Old videos keep the old engine. Checked for auto12232, auto12233 and strength.
- **Weak:** heads are flat drawings, a cup or a sheet of paper can cross a face, a blink can look cross for a moment, only three places.
- **Not proven:** a whole film at full size, and what viewers think of it. Nobody listened to the sound.
- The way back: `ok` to `false` in `studio/blender/base-next/ready.json`.

### The six combinations

Small test films of about 7 seconds with voice, captions and sound. Each one also has one second at full size (1080x1920 or 1920x1080, 60 pictures a second, every picture really drawn).

| Style | Short | Long |
|---|---|---|
| Normal, old engine | Done | Done |
| Normal, new engine | Done | Done |
| Roblox Style | Done | Done |
| Stickman | Done, 26 s | Done, 38 s |

They were made with the same programs the website uses, but not started from the website. Normal and Roblox are not longer than 7 seconds, the Stickman clips are whole small films without a voice.

### The real run of the twelve ideas

- **Works.** On a private copy of the data the real Claude made twelve ideas in 10 minutes: four for each style, two long and two short in each. A second run with three repairs also gave twelve.
- Repaired after it: what we learned from the watched channels now really reaches Claude, no more ideas without a voice, and a failed style says why.
- **Left out of the test on purpose:** the live YouTube search (saved videos stood in for it) and reading YouTube Studio.
- The first run by the clock is on 2026-12-24 at 4:00. The PC must be on, you must be signed in, Chrome must be open.

## Website tests

- All twelve groups passed on the version that was installed on 2026-12-24 at 00:21: run 82, edit 50, live 29, remote 51, match 41, projects 60, research 42, improve 50, refs 36, mastery 26, crew and make all good. Styles 415 (run in a separate copy).
- Two checks had failed once. One looked at a list that another test was filling, the other counted the Blender programs of our own helpers. Both were looked into, then passed.
- The test for the page buttons is now part of the project (`studio/web/test/press.mjs`).
- The way back: `C:/Users/gabri/studio-cache/backup-web-2026-12-24`.

## Limits

- No full video has been made through the new version yet.
- No test on a real iPhone.
- Nobody heard any sound. It was only measured by software.
- Gemini has no credits. The voice step can now go on without it, but that was only tested on a copy.
- The Roblox terms pages could not be read. The rules for monetised videos are unconfirmed.
- The middle of some long reference films was not seen.

## Only you can do this

- Press **Try again** on auto12233 and **Go on** for auto12232.
- Say whether these two should have been another style. The website had lost the choice, so both are Normal.
- `CLAUDE.md` still says "no stick figures" in two places (sections 17 and 20). The website works around it. Say if the text may be changed.
