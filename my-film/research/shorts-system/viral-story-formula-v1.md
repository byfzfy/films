---
name: viral-story-formula
description: Use before writing or animating ANY Short or long video for this channel. Holds what separated hits from flops on channels like ours (Varkyn, MindsetEvolving, Miko, unswipeable) and on our own channel, turned into rules for hook, story, layout, animation, camera, editing, sound, thumbnail and title, plus the 3D Blender kit that implements them.
---

# What separates hits from flops (watched and measured 2026-12-21/22)

View counts are public YouTube numbers read on 2026-12-22. These are patterns from a few channels, not laws. Never copy characters, stories, art or audio.

## Evidence
| Video | Views | What it does |
|---|---|---|
| Varkyn (66K subs) "Mentalities Stuck In Prison: Who Escapes First?" 35 s | 30.9M | 4 stacked lanes, one question on screen all 35 s, same trap, water rising, each mindset solves it differently, two characters transform, warm light when they escape |
| Varkyn "Stuck In A Corridor: The Shredder" 42 s | 4.3M | same layout, a growing danger from the left, exits at different times |
| Varkyn "Who Stops The Train?" 34 s (flop, 178K) | 178K | same lanes, but opens mid-chaos, then resets at 2.5 s, and the goal is hard to read |
| MindsetEvolving (28K subs) "Who did you guess to win?" 45 s | 14.9M | one unbroken climb, camera follows, question gone by 1.5 s, one rival drops out every 5 to 6 s, the winner turns back to help the last one |
| MindsetEvolving, five other Shorts | 15K to 63K | one hit does not lift the rest |
| Miko (116K subs) "What If You Wore 1,000-Pound Weights for 10 Years?" 14:52 | 8.4M in about 2 weeks | see Long videos |
| Ours: "Who Wins in 10 Shots?" 19 s | 1.6K | best "stayed to watch" (74.6%) and 112% watched: lanes + live score + question |

So the layout is not the secret. **The trap is.** Hits: you understand the danger in one second, it keeps getting worse, and every rival has a different plan.

## Shorts recipe
1. One question, big, on screen from frame 0 to the end ("WHO ESCAPES THE FREEZER?").
2. Same trap for everybody. A clock you can see (water, blades, temperature).
3. 3 or 4 named lanes. Each lane is its own little story: plan, setback, new plan or collapse.
4. Something changes in at least one lane every 1 to 2 s. One rival is out about every 5 to 7 s.
5. The winner fails first, then thinks. Give the win a colour change (cold blue to warm light).
6. 2 to 5 word speech lines, in character. Little other text.
7. 18 to 45 s. No rewind, no reset, no explaining. The last second may swap the title to "WHICH ONE ARE YOU?" without stopping the action. No separate end card.
8. Topics people have lived or feared beat abstract ones (being trapped beat mazes, shadows and treasure).

## Long videos (Miko's structure)
1. Cold open on the climax with one impossible object and one person who matters. Then go back.
2. The viewer is "you", weak in everybody's eyes, with a secret only the viewer knows.
3. A real number every 15 to 20 s, used as a story beat, not a lecture. Check the math.
4. One relationship carries it. One small object returns (plum stone, jar) and means more each time.
5. Power has a cost. The climax is a choice, not a fight.
6. Dialogue mixed into narration. Present tense, short sentences.
7. Bright, saturated colour worlds, one per place. Big faces. Soft background blur in close-ups.
8. End on the feeling. No question, no goodbye.
9. The hits run 11 to 20 minutes, but our first one held only 2:26 of 15:48 (19 views). Earn length: 5 to 6 minutes first, longer once average view passes half.

## Animation and camera
- Every action: wind-up, action, overshoot, settle. Holds are never frozen (breathing, blinking, sway).
- Lip-sync from the voice loudness. Eyes and brows change on the word that hurts.
- Several shots per line: wide, medium, close. Cut on the word. Small push at each cut, shake only on a real hit.
- Props react: doors come off, jars break, phones crush. Hands touch what they move.

- **Use `studio/blender/motion.py` for every new film** (the director called the older movement weird, 2026-12-22). It plants the feet, hangs the arms, times gestures to stressed words, lets the eyes lead the head and settles everything with springs. `relax(PO)` repairs the old pose library. Never go back to storykit's `actor()`.
- What looked weird, so check for it: feet sliding, half-squatting legs, fists on hips, only the mouth moving during speech, hands in front of the face, sitting down through the air, walking in mid-air.
- Judge motion, never stills: `story.py -- x audit` measures every frame without rendering, `studio/tools/motion_strip.py` lays consecutive frames side by side.
- Edit: cuts start on words ("@word-3" in `lies/shots.py`), captions light up word by word, whip pans only for jumps in time or place, a reaction shot after every big line, footsteps placed on the exact frame the foot lands.
- **Mix in real 2D art** (director, 2026-12-22): hand-drawn doodles over the 3D picture for lies, thoughts and maps, comic focus lines on shocks, speed lines on runs. Kit: `src/films/lies/Doodles.tsx`. Check a still of each one: never cover a face or the captions.
- Speed: merge fixed scenery and keep only the shot's objects in the scene (`merge()` and `stage()` in `lies/story.py`); four processes gave about 5 full-size frames a second.

## Sound (the director found the effects annoying)
- Fewer than 8 effects per 20 s, none on captions, never the same sound on a loop. Halve them under speech.
- Use the soft kit `public/fx/` (`scripts/make-fx.mjs`), almost no energy above 2 kHz.

- Ambience beds (wind, crowd, monitor beeps) at 0.03 to 0.07 only: they were the noise people find annoying.
- **Voices must match the age on screen.** The adult "you" voice on a 12-year-old was the first thing a listener noticed. Kids: refs `life-kid.wav` and `life-mia.wav` (`scripts/make-kid-refs.py`), then `scripts/kid-voices.py` lifts each take to about 205 Hz (boy) or 290 Hz (small girl).
- Leave Chatterbox voices raw. Mastering lost every blind test. Check every line with `speech_check.py` after any edit.
- One score per film, soft piano and pads, no fast plucks.
- Judge sound in the full mix, and swap A/B order when using an AI judge.

## Thumbnail and title
- One picture, one number, 2 to 4 words. A small character against something huge. Bright sky, thick outlines.
- Title: "What If You ___?" with a measurable extreme, or "Who ___? A vs B vs C".

## Code
- Character kit: `studio/blender/toonrig.py` (sizes, hair, smile, eyes, IK, freeze tint).
- Battle example: `studio/blender/freezer/lanes.py` + `src/films/freezer/`. Story example: `studio/blender/onepct/story.py` (shots as data) + `src/films/onepct/`.
- New story film: `studio/blender/storykit.py` (sets, poses, walking actor) + a `sets.py` and `story.py` per film; copy `studio/blender/lies/`. Voices: `scripts/pick-voice.py <film>`, timing: `scripts/film-timeline.py <film>`, score: `scripts/score-kit.mjs`, soft action sounds: `scripts/make-soft-foley.mjs`. Values that change on screen (ages, scores) live in one JSON used by Blender and Remotion.
- One-arena Short (friends on a falling floor): `studio/blender/friends/floor.py` exports `heads.json`, so name tags follow the heads.
- Test one still per shot before rendering: `story.py -- <out> shots 34 [ids]`.
- Export: `bash scripts/pack-short.sh <Comp> <dir>`; opening check: `scripts/hook-check.py`.

## Monetisation safety
YouTube's July 2026 guidance targets repetitive, template-made videos and judges the whole channel. Vary the trap, the setting, the story and the art. Never publish near-copies.

## Story Shorts and the current look (director, 2026-12-22)
- The director wants "what if you..." story Shorts like the villain-story reference they sent, up to 3 minutes. Original stories only.
- Observed in that reference: second person, present tense, about 2 to 2.5 s per sentence, a real fact drawn as a diagram over the scene, one relationship that turns, spoken dialogue between narration.
- Look: **2D drawn people in a painted 3D world** (`studio/blender/flat2d.py`, `studio/blender/paint.py`). Example: `studio/blender/blank/` (shots as data, cut on words) and `src/films/blank/` (captions, diagrams, countdown).
- Workflow: script and voices, `blank.py -- <out> data` for the timeline, every 6th frame at 30% plus `studio/tools/preview_cut.py` to watch the whole edit, then the full render.
- Traps already hit:
  - Blender drops shear when you set `matrix_world`. Use the `put()` parent-inverse trick for flat shadows.
  - `k={(t - a) / 6 - cl(...)}` never fades out. Clamp the first part too.
  - "Left" and "right" must match the viewer's left and right.
  - One-word voice lines ("Ivy?") come out garbled. Use at least two or three words.
  - Check finished exports with a contact sheet, not only single stills.

## Escaping 1K views (watched in full by transcript, 2026-12-22)
Source: "I Found 45 Shorts Channels That Escaped 1K Views" (Tested for Creators, youtube Hhx-O7f_N7A). One creator's sample and their claims, not proof.
- Before making a Short, ask: does everyone already know this thing, and is there a side of it that makes them go "wait, what?" If not, fix the idea first.
- Keep the recipe if a few Shorts do better than the rest. If everything is flat after 20 to 30 Shorts, change the recipe and give the new one about 10 tries.
- Spark = a Short with 3 times the channel's normal views. Make three follow-ups, each with its own twist, before posting the first.
- They re-checked 400+ Shorts stuck near 1K two weeks later: none reached 5,000. Give a Short a day or two, then stop watching it. Never delete or restyle because of one flop.
- Our reading (Studio, 2026-12-22): our Shorts sit around 850 to 2,000 views with no 3x spark, so the everyday-thing story recipe gets about 10 tries.
- **Shorts are 1 minute max** (director, 2026-12-22). The twist must come before the average viewer leaves.
