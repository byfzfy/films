# Camera and editing: what our numbers say (26 December 2026)

## In short
1. **Cut speed does not explain our best Shorts.** "The Quiet Friend" (16,054 views) has 0.32 cuts a second. "When your rival" (8,711 views) has 0.83. They are opposites.
2. **Viewers seem to leave faster once the result is known.** It stands out in 4 of 7 Shorts (two of them are nearly the same edit), not in the other 3. A hint, not proof.
3. **No camera move, picture size or shot length clearly loses viewers.** The differences are as small as chance.
4. **New tool:** `studio/tools/eyetrace.py` finds cuts where the eyes must search. It found 8 in two finished films; 7 looked right.

## Where the numbers come from
- Views, "stayed to watch" and curves: `D:/studio/web-data/studio.db`, read on 26 Dec 2026. Views are the latest saved count. Stayed is the 28-day value up to 24 Dec. Curves were saved on 25 and 26 Dec.
- Cuts, sizes and camera moves: from the code of each film. The length fits the finished file for 13 of 14. Obsession has no saved file length; it was only compared with YouTube (60 s against 61 s).
- Most of the old video files are gone from the disk, so I did not look at those pictures again.
- Trap was left out: the code is 25 s, the uploaded video 27 s. JAx53, dNUwG, UpWtW and BvLwB have a curve but no shot list: no data. The long videos (Lies, and Life with 71 views) and older uploads from before the studio were left out too.
- "When your rival" (zF1AXDDE8X4) has **no curve and no stayed number yet**: no data. Only its editing is described.

## The 14 Shorts with a curve
Loss = part of the remaining viewers lost each second, from 3 s to 2 s before the end. "Moving" = share of the time the camera moves.

| Short | Stayed % | Views | Length s | Cuts | Cuts/s | First cut s | Average shot s | Moving % | Loss %/s |
|---|---|---|---|---|---|---|---|---|---|
| Quiet friend | 74.3 | 16054 | 28.0 | 9 | 0.32 | 2.33 | 2.8 | 95 | 1.05 |
| Obsession | 63.4 | 1421 | 60.0 | 14 | 0.23 | 4.17 | 4.0 | 100 | 2.17 |
| Boulder (lanes) | 60.4 | 1318 | 50.0 | 1 | 0.02 | 44.3 | 25 | 0 | 5.26 |
| Cliff | 59.7 | 2206 | 26.7 | 3 | 0.11 | 1.40 | 6.7 | 0 | 3.35 |
| Penalty (lanes) | 55.9 | 1312 | 18.0 | 0 | 0 | none | 18 | 0 | 3.49 |
| Quicksand (lanes) | 52.9 | 1724 | 28.0 | 0 | 0 | none | 28 | 0 | 2.73 |
| Twin promo | 50.9 | 1224 | 43.2 | 20 | 0.46 | 2.47 | 2.1 | 100 | 3.16 |
| Wall (lanes) | 50.6 | 1360 | 50.1 | 1 | 0.02 | 44.3 | 25 | 0 | 3.67 |
| Lava | 49.3 | 1439 | 38.4 | 16 | 0.42 | 3.00 | 2.3 | 74 | 2.75 |
| Ice | 47.6 | 1474 | 38.4 | 16 | 0.42 | 3.00 | 2.3 | 74 | 2.57 |
| Discipline vs Ego | 47.4 | 1260 | 60.1 | 23 | 0.38 | 1.97 | 2.5 | 40 | 2.58 |
| Flood | 46.6 | 1713 | 29.3 | 3 | 0.10 | 1.40 | 7.3 | 0 | 3.00 |
| No shadow | 43.8 | 1257 | 140.7 | 66 | 0.47 | 2.17 | 2.1 | 100 | 1.33 |
| Bridge | 34.8 | 1481 | 31.0 | 14 | 0.45 | 1.47 | 2.1 | 100 | 4.04 |

"Moving" leaves out shake, small zooms on hits, title and end cards, and in Bridge the opening and rewind. Lane Shorts count as still.

Without a curve, measured from `plan.json`:

| Short | Views | Length s | Cuts/s | First cut s | Middle shot s | Camera still % |
|---|---|---|---|---|---|---|
| When your rival (auto12243) | 8711 | 36.0 | 0.83 | 3.77 | 0.77 | 12 |
| 100-day streak (auto12242) | not compared | 48.1 | 0.81 | 2.00 | 1.00 | 6 |
| Water rises (auto1225) | not compared | 44.6 | 0.67 | 1.57 | 1.40 | 20 |

## What I tested
**Whole videos (14):** more cuts per second goes with *less* stayed to watch (rank correlation -0.49, p = 0.08). That is not proof. I tried 18 such pairs, so one or two look strong by chance. The strongest was length: longer Shorts do worse against other videos of the same length on YouTube (-0.59, p = 0.03).

**Single shots (77 shots from 7 Shorts, only the first 80 % of each):** compared with the normal decline of the same video. No Shadow is missing here: its shots are too short for the 100 points of its curve. The lane Shorts, Cliff and Flood have no real cuts inside the story.

| Compared | Shots | Extra loss %/s | p |
|---|---|---|---|
| 3 s or longer / shorter | 23 / 54 | +0.02 / -0.16 | 0.26 |
| wide / close | 19 / 18 | -0.47 / +0.37 | 0.12 |
| still / moving | 22 / 55 | +0.13 / -0.21 | 0.60 |
| push-in / other moves | 45 / 10 | -0.24 / -0.03 | 0.62 |
| first second after a cut / rest of the shot | 55 | 2.26 / 2.35 (full loss) | 0.86 |

So: a cut itself neither loses nor holds people here. A weak hint: in 19 shots of 3 s or more, the second half loses more than the first (+0.67 against -0.68, p = 0.06).

**Size of the figure:** wide and close are only compared inside one film; for the 14 Shorts there is no absolute number. Measured from `plan.json`, the middle head height as a share of the picture: When your rival 17 % (11 of 27 measured scenes above 25 %), 100-day streak 12.5 %, Water rises 12.5 %. So the better one shows bigger faces. Three films, no proof.

**After the result** (2.5 s before against up to 2.5 s after, loss %/s). The last column is a control: how many other moments in the last 40 % of the same video have a smaller rise.

| Short | Before | After | Rise is bigger than |
|---|---|---|---|
| Quiet friend (24.5 s, real friend named) | 0.5 | 2.2 | 100 % |
| Ice (33.3 s) | 1.9 | 6.0 | 96 % |
| Lava (33.3 s) | 2.5 | 7.5 | 90 % |
| Quicksand (21.3 s, first one out) | 1.7 | 2.7 | 85 % |
| Cliff (18.1 s, ledge breaks) | 1.2 | 4.4 | 60 % |
| Wall (38.1 s) | 2.5 | 3.9 | 43 % |
| Flood (22.0 s) | 1.0 | 0.9 | 26 % |

I chose the moments by reading the code, and that matters. With another moment the effect is gone: Quiet friend at 18.7 s ("came back") and Cliff at 20.3 s show almost no rise. For Cliff I first used 20.3 s. Every Short also falls near its end. The other 7 are missing because the result is too close to the end (Penalty) or I could not name one clear moment from the code.

**End cards** (5 old Shorts): 14 to 36 % of the remaining viewers were lost each second in the first 2 to 3 s of the card. In Wall and Boulder the fall had already begun before the card. We already have the rule "no end card"; this supports it.

**What the best Short does:** the person in trouble ("YOU") is in all 10 shots. Its first shot is 2.3 s with a slow move in. One film, so only an idea to try.

## The tool: eyetrace.py
At a cut the eyes rest on one head. The tool measures how far it is to the edge of the next head, in picture widths. It names the cuts with 0.35 or more, says when the next scene is also short (1.2 s or less), and tells how far to aim the camera to fix it.

    python -X utf8 studio/tools/eyetrace.py <film> [--all]
    python -X utf8 studio/tools/eyetrace.py <film> --video <finished.mp4> --sheet <picture.jpg>

**Proof by looking** (pictures in this folder; yellow = before, green = after):
- The measured points sat on the heads in all three films, stick and blocky.
- `flagged-auto12243.jpg`: 4 named as far, 4 right. Worst: `mem2 > stop` at 11.6 s. The eyes are at the lower right on the fallen friend, the runner stands cut off at the top left, and the scene lasts 0.73 s. `tear > leap` at 19.5 s: small person on the other side, only 0.37 s.
- `flagged-auto12242.jpg`: 4 named as far, 3 right. `d1far > d20bed` is weak: the eyes land on the same person's legs.
- `calm-auto12243.jpg`: 5 cuts it called calm. 4 are easy to follow. In `mem1 > mem2` the eyes meet the runner, but the scene is about the fallen friend further away. The tool now names such cuts "other person". 5 of these in the three films; most are harmless, so read them as a note.
- `near-limit-auto1225.jpg`: nothing named as far, but 0.31 to 0.34 looks nearly as far as 0.35. The limit is soft.
- A mistake put in on purpose (person moved in the numbers) was found: 0.00 became 0.67.

**Changed after the first look:** version one named 9 cuts in auto12243. Some were wrong: big close faces, where the eyes already land on the face, and a hand scene with half a head at the edge. Now it measures to the edge of the head and says "cannot judge" for cut-off heads. I made this change on auto12243, so auto12242 is the fairer test.

**What it cannot do:** it does not know hands, captions, light or movement. 6 of 30 cuts in auto12243 cannot be judged. The limits 0.35 and 1.2 s are our own. It was run on one long wide film (6 of 156 cuts named), but I did not look at those pictures. **No viewer number shows that fewer jumps bring more views:** "When your rival" has 4 such cuts and did well.

## What others say
- Smith and Henderson 2008, eye tracking, only 7 people: 32 % of cuts on a movement were not noticed, against 9 % of cuts between scenes. https://www.mdpi.com/1995-8692/2/2/11
- Smith and Martin-Portugues Santacreu 2017: movement *after* the cut hides it, movement before it made no difference; without sound the effect mostly went away. Read as a search summary only. https://eprints.bbk.ac.uk/id/eprint/14904
- Smith and Mital 2013 (summary page): the first eye movements go to the middle, to people and to things that move. https://ualresearchonline.arts.ac.uk/id/eprint/21177/
- David Bordwell on Mad Max: fast cuts stay readable when the important thing stays in one area. Leaving the middle works as an accent. https://www.davidbordwell.net/blog/2016/02/10/off-center-mad-maxs-headroom/
- Bevy example after a GDC talk by Squirrel Eiserloh: shake grows with the square of the hit, moves smoothly and fades by itself. I read the example, not the talk. https://docs.rs/bevy/0.17.3/src/2d_screen_shake/2d_screen_shake.rs.html
- FilmDaft: a push-in works only when something has changed at its end; choose the last picture first. https://filmdaft.com/?p=18959
- Fstoppers, upright video: too much empty space over the head is a common mistake, and shake is seen more. https://fstoppers.com/originals/tips-shooting-vertical-video-pro-336284

## Try next
1. Run `eyetrace.py` after `film.py ... data`. Fix cuts marked "search" by aiming the camera, unless the jump is meant as a shock.
2. Test it: end one Short within about 2 s after the result and compare its curve.
3. Read the curve of "When your rival" as soon as it is there. It is the best test of fast cutting we have.

## Not done
No new camera move was built, and Blender was not used. By mistake I also read `plan.json` of auto12252 and friend2 (reading only). Those numbers are not used here.
