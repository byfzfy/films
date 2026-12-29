---
name: stickman-competitor-research
description: "Use when a film has animation: stick / Stickman and an idea needs evidence, or when the notes about stick figure channels are renewed: which channels in which order, free sources, how to look at Shorts in pictures and bursts, comparing forms and strong with weak, honest words for seen, measured and guessed, and what may never be taken."
---

# Reading other stick figure channels

> For films whose style is `stick`. On 2026-12-23 the director asked for Stickman as an own style again (3D stick figures, first reference MindFrame Animation). For these films that wish stands above older lines in `CLAUDE.md` and other skills that say stick figures are not used any more. Everything else there stays in force: nothing copied, no closing question, no black or white start, licensed sounds, no upload.

## Purpose
Know what works for others today with honest numbers, and turn the reason into our own ideas.

## When to use
Before new ideas when the notes are older than about 14 days or do not cover the subject. Not for every film: read the notes first. General method: `video-research`, one film in depth: `video-analysis`.

## Techniques

**Whom, in this order**

| Channel | Why | Notes |
|---|---|---|
| MindFrame Animation `@mindframeanim` | first reference of the director: look, metaphors, lanes | `research/controls-styles/watched/STICKMAN.md`, 26 Shorts |
| Day One Films `@dayonefilmsofficial` | long films about habits | `STICKMAN-2.md` |
| Varkyn `@Varkynyt` | four equal lanes, fixed colours | `STICKMAN-2.md` |
| Alan Becker `@alanbecker` | movement and wit without words | `STICKMAN-2.md` |

**Four words, never mixed.** *Seen* (in pictures I looked at), *measured* (counted, or a public number with date), *judgement* (my conclusion), *no data* (watch time, swipes, income, sound). Nobody here hears a film.

**Views need an age.** Write views, date of reading and date of publishing together. A film younger than three days is never called weak. Compare films of the same weeks first.

**Compare forms, not single hits.** Sort the films by form (lanes, two sides, one hero, parables), take the middle of each group and say how many. Fewer than six in a group: only a hint. Then ask what also differs: age, repeat of an older recipe.

**Look for the repeat.** The second film with the same recipe says more about the idea than the first one.

**Questions for each film**
1. Picture 0 and 0.5 s: who, what, against what?
2. Which measure runs? What does the viewer know that the figure does not?
3. How does each figure do the same thing differently?
4. How many situations? When do they change?
5. When is the turn, and does it come from who somebody is?
6. Last picture: does it turn the first one round?
7. In the weak one: which of these is missing?

**Movement** needs pictures 0.03 to 0.07 s apart around one action, for about 1 s. Count from the widest pose to the next widest one.

## How we do it
1. `studio/knowledge/competitors.json`, `node studio/web/cli.mjs brief`, the two notes above.
2. New numbers through the free ways of the website (`studio/web/lib/sources.mjs`). `search` is limited to 100 a day for everything; use 5 at most. vidIQ only after asking the director.
3. Pictures, only when the task asks for it, one browser at a time, 10 to 20 s between films:
```
node D:/studio/tools/playwright/watch-clean.mjs list <channel url>/shorts <out.json>
node D:/studio/tools/playwright/watch-clean.mjs video <url> <folder> 0.5 0 end 720x1280
node D:/studio/tools/playwright/watch-clean.mjs burst <url> <folder> <start,start> <how many> <gap> 720x1280
```
   This is a copy of `D:/studio/tools/playwright/watch.mjs` that hides the words of the YouTube page over a tall film. Look at the first picture before you measure: a rim at the side means the page moved the film. Is the copy gone, use the original and read its first lines. Asks YouTube for a sign-in or a robot check: stop and say what is missing. Never solve it. No like, comment, follow.
4. Pictures into `C:/Users/gabri/studio-cache/watch/<channel>/<id>/`, never into the project. Make sheets, look at them, then write.
5. Add to the notes: table line, what is new, what is contradicted. Then three ideas of our own that use the reason and nothing else.

## Examples
What a finding looks like: "7 Shorts with three or more lanes: middle 2.9M, lowest 1.0M. 4 with parables or montage: middle 0.16M, highest 769K (measured, read 2026-12-23, ages 21 to 43 days). Judgement: one situation holds better than three. Not proven: one channel."

What we do with it: not another bar for a year, but a new task for our own figures where a wrong pace costs something one can see.

## Examples from our films
Only the two unpublished test films `studio/blender/zzsticktall/shots.py` and `studio/blender/zzstickwide/shots.py` (2026-12-23). They show what the engine can do and prove nothing about viewers.

## Common mistakes
- Writing what a title promises instead of what the pictures show.
- Calling a film weak on its first day.
- "They use X, so X works." The strong and the weak films of one channel often share X (black start, closing question, look).
- Describing music, voice or sound.
- Copying numbers that browser add-ons show on the page.

## Quality checks
1. Every number has a source, a date and, for views, an age.
2. Every "because" is marked as judgement.
3. Missing films and pictures are listed.
4. For each own idea: task, place, rule, order, turn and ending differ from the film it came from.
5. Nothing taken: characters, scenes, titles, slogans, lettering, sound, pictures.

## Sources
- `research/controls-styles/watched/STICKMAN.md`, `STICKMAN-2.md`, `studio/knowledge/competitors.json`

## Proven
- The way of reading works: 26 of 26 Shorts were captured (with the copy named above) and read on 2026-12-23. That it leads to better films of ours is **not proven yet**.

## Experimental
- Groups by form as the main comparison.

## Lessons learned
- 2026-12-23: two Shorts broke off at the first try and one later; a second try after a pause worked. YouTube served 360 x 640 pictures, good for shapes and timing, weak for exact colours. The original tool left page words and in one film a white rim in the picture; the rim made our first brightness numbers wrong. They were measured again on clean pictures.
- New ones: `node studio/web/cli.mjs learn research "Stickman: <rule>" --evidence "<source, date>"`
