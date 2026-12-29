# Report: the big studio upgrade

Checked against the files on 2026-12-23, last look at 23:16. Nothing was uploaded, published or bought.

**In one line:** the tools, the knowledge and the website are built and tested in parts, but no video has been finished with them yet.

How to read this: **measured** = a program counted it. **Judged** = Claude or Gemini looked and gave an opinion. **Not checked** = nobody knows yet.

| State | Meaning |
|---|---|
| Done and tested | It exists, and a test result or a picture was seen |
| Partly | It exists, but something is missing or was never tried for real |
| Missing | Not there |
| Broken | It is there and does not work |
| Needs the director | Only you can do the next step |

## Asked, state, proof

| Nr | Asked | State | Proof, and what is missing |
|---|---|---|---|
| 1 | Reference library | Partly | Notes on the creators in `research/studio-upgrade/creators/`. One TikTok was studied. The note does not say whether it is the one from your list (elmer_ralph) |
| 2 | Competitor research | Partly | 23 channels in `studio/knowledge/competitors.json`. In the first study at most 3 videos were looked at per channel, 5 channels by numbers only. Later notes go deeper: `research/controls-styles/watched/` |
| 3 | Niches and strategy | Done and tested | 18 niches with a recommendation in `creators/README.md`. The numbers are measured, the choice is judged |
| 4 | Anti-swipe | Partly | Five openings per film and a check are built. "Stayed to watch" is known once for 15 videos. No readings at 24 h, 48 h, 7 days and 30 days yet |
| 5 | Deep 3D places | Done and tested | 18 places, picture sheet `studio/blender/rooms/pictures/rooms.jpg` |
| 6 | Professional movement | Partly | Works in test scenes (`before-after/camera-light-acting.mp4`). Not seen in a finished new video |
| 7 | Storytelling system | Partly | Seven story questions are asked for every film (`studio/web/lib/recipes.mjs`). Not proven with a finished film |
| 8, 9 | Camera, composition, light | Done and tested | `studio/blender/cinema.py`, before and after clips below |
| 10 | Editing | Partly | Rules and skills exist. No finished video shows them yet |
| 11 | Sound and voice | Partly | Loudness is measured. Nobody listened |
| 12 | Faster rendering | Partly | The big speed gains were measured on 2026-12-22, before this upgrade. New here: the better light costs no real time (`studio/render/BENCHMARK.md`) |
| 13 | Quality control | Partly | `cuts.py`, `light_check.py`, `scene_audit.py` in `studio/tools/` work. Watching the film was Gemini's job, and Gemini has no credits |
| 14 | Skills and knowledge | Partly | 112 skills, 130 lessons, file check says "nothing wrong". 34 skills have no plain sentence on the Skills page |
| 15 | Website for PC and phone | Partly | Tests passed in phone size. Not tested on a real iPhone |
| 16 | Competitor page | Done and tested | Test of the page: 36 good |
| 17 | Learn from a pasted video | Partly | One real YouTube video (a Ricks Clips film) was analysed. A TikTok link and a file from the PC: not checked |
| 18 | Match videos with YouTube | Needs the director | 16 of 210 linked. Three finished files wait for your answer in My Videos |
| 19 | Create page | Done and tested | Looked at on PC and in phone size |
| 20 | Generate for me, all steps | Partly | **No video has been finished by it.** auto12232 is paused at the edit, auto12233 stopped at the voice |
| 21 | Titles, tags, covers | Partly | Made from real research. Not proven in a finished video |
| 22 | Learning after each video | Partly | The storage is there. Only 3 of 130 lessons rest on viewers |
| 25 | Free research without vidIQ | Partly | Works with YouTube, Studio, search box, Google Trends and TubeBuddy. Viewstats, TunePocket and ThumbsUp are by hand only |
| 26 | Research every day at 4:00 | Partly | One run on 2026-12-23, but at 15:35. **No run at 4:00 has happened yet** |
| - | Earn page that updates itself | Partly | It was read 4 times for real. It is read once a day, but only while Chrome is open |

## 1. Everything implemented

- A camera, light and acting system for our 3D films, and 18 finished places.
- Checks for cuts, jumping heads, dark pictures and light.
- Studies of 23 channels and 18 niches.
- 130 lessons that Claude reads before each step.
- The Create page with Generate, the Competitors page, and learning from a pasted video.
- Matching of our files with YouTube, and research every day by a Windows timer.

## 2. Skills improved

- There are 112 skill folders now. The older report said 80.
- The check program found nothing wrong: 405 file names and 33 scene names exist. It does not run the code examples.
- 16 skills have no plain sentence on the Skills page. The 18 new style skills have one since 2026-12-24.
- Two skills differ between the Claude copy and the ChatGPT copy: `shot-composition` and `stickman-rivalry-shorts`.

## 3. New knowledge added

130 lessons: **3 rest on real viewers, 75 were checked by us, 52 are untested.** The older report said 120.

## 4. Competitor research completed

- **Recommended lane (judged):** one strange rule, told as a long What If story at home or at school.
- **Series ideas:** The Price, House Rules, The City Where.
- **Against it:** ideas are copied within days, and we only see the videos that worked.
- 16 channels were studied first. 7 channels with block people came later.

## 5. Website improvements

- All test groups were good on a still copy of the website, for example edit 50 of 50, live 29 of 29, remote control 51 of 51.
- The version installed on 2026-12-24 at 00:21 passed all groups again.
- The first real research run took 7 min 16 s and gave ten ideas. YouTube Studio did not answer in that run and was read later by hand.
- The timer works only when the PC is on and you are signed in. No setting was found that wakes the PC from sleep.
- A second start while one runs is refused. If the PC was off, the research runs later the same day.
- vidIQ: 4 credits left on 2026-12-23. The research spent nothing. An older note (2026-12-21) already found only 2.

**Where the numbers come from**

| Source | How it is read |
|---|---|
| YouTube's free interface | By program. The studio stops at 90 searches a day |
| YouTube Studio | In your own Chrome, only reading |
| YouTube's search box | By program |
| Google Trends | Public daily list. Single words by hand |
| TubeBuddy | Its home page in Chrome, when you press the button |
| vidIQ | Only the balance, which is free |
| Viewstats, TunePocket, ThumbsUp | By hand only, because of their rules |

### Two corrections

- **Match scores.** It was said that the right file always scores 0.94 to 0.999 and a wrong one never more than 0.6. That is wrong. The right file for The Wall scores only **0.757** on average, and **0.275** on its weakest picture. So the website asks you instead of linking it by itself.
- **Viewer curves.** It was said there are 166 curves for 208 videos. The database now holds 174 curves for 210 videos.

## 6. Animation engine improvements

- `studio/blender/cinema.py`: camera moves with a reason, light and acting.
- `studio/blender/base-next/`: the start of every new Normal film since 2026-12-24 (details in `research/controls-styles/REPORT.md`). Videos begun before keep `studio/blender/base/`.
- `studio/blender/rooms/`: the 18 places.
- Repaired: heads that jumped between side and front view, and a cut that was nearly the same picture twice.

## 7. Before-and-after comparisons

Gemini compared pictures five times without knowing which was new. This result comes from our notes of that day. Nobody judged the sound.

| What | New | Old | See |
|---|---|---|---|
| Light only, on two scenes of a finished film | 5 | 0 | `before-after/light-on-a-finished-film.jpg`, `light-half-speed.mp4` |
| Camera, light and acting, 9 second test | 5 | 0 | `before-after/camera-light-acting.mp4` |

In the second test Claude wrote the "old" camera itself, in the old style. It is not from a published film. An earlier try of it had a cut-off arm in 3 of 5 rounds. It was repaired and tested again. None of this proves that viewers stay longer.

## 8. Measured performance changes

**From this upgrade (2026-12-23):** the new light for dark rooms needs 112.8 s for 276 pictures. The old light needed 112.0 s. So the better picture costs no real time. No speed gain was measured for this upgrade.

**Older work (2026-12-22), still in use:**

| What | Measured |
|---|---|
| Ten second test, old engine and new engine | 573 s and 187 s |
| One drawing program, three drawing programs | 1.45 and 3.01 pictures a second |
| Preview, everything drawn new | 206 s |
| Preview, only 3 of 35 scenes changed | 66 s |
| Preview, only one caption word changed | 12 s |
| Preview, only the sound changed | 4 s |

## 9. Remaining limitations

- No full video has been made through the new version yet.
- No test on a real iPhone. Only phone size on the PC.
- Nobody heard any sound. It was only measured by software.
- Gemini has no credits since 21:18, so no film is watched from start to end by a second reviewer.
- The Roblox terms pages could not be read. The rules for monetised videos are unconfirmed.
- The middle of some long reference films was not seen.
- Four programs drawing at once is not safe: the shadows run out of memory.

## 10. Recommended next steps

1. Press Try again on auto12233 and Go on for auto12232. Then we have the first real proof.
2. Answer the open video questions in My Videos.
3. Leave the PC on and signed in tonight, and look at the ideas in the morning.
4. Read the 24 hour numbers of the newest videos in YouTube Studio.
5. Watch one finished film with sound yourself.
