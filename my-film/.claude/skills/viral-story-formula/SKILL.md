---
name: viral-story-formula
description: "Use before writing or animating ANY Short or long video for this channel: idea test, the eight beats, stranger test, first two seconds, battle recipe, long videos in the Miko structure, titles, and what separated hits from flops on channels like ours and on our own. Scene and line craft is in cinematic-screenwriting, openings are scored in hook-lab."
---

# The story formula

> **Every Short, Normal and Roblox Style:** also work through the skill `shorts-retention-strategy` (eight questions before production, review of the finished video, lessons in `studio/knowledge/shorts-mastery.json`).

## Purpose
Pick an idea people stop for, and give it a shape that keeps paying until the last line.

## When to use
First step of every video. Long videos come first (goal: 4,000 watch hours, `CLAUDE.md` section 22); a Short sends people to a long one. Shorts: 180 s at most, best 25 to 50 s. Up to 180 s is allowed since 2026-12-23 (director) when the story needs it; every extra second must earn its place.

## Techniques
**Idea test**
1. Everybody already knows the thing: a shadow, a birthday, a lost wallet, school lunch.
2. One "wait, what?": shadows can fight.
3. One sentence of 12 words or fewer. If it is weak, change the idea, not the animation.
4. Would people watch this for many minutes? If not, it is a Short.
5. Not one of our films again, and nobody else's story, characters or pictures.

**The eight beats of a Short**

| # | Beat | When | Rule |
|---|---|---|---|
| 1 | **In it** | 0 s | "You" are already inside the situation and the thing is already happening. No intro, no "imagine", no "you won't believe". |
| 2 | **Wrong** | by 5 s | One thing is wrong or missing. |
| 3 | **Plant** | by 8 s | One line plants the question that the last line answers. |
| 4 | **Clock or threat** | by 15 s | One limit the viewer can see: seconds, water, a fist. |
| 5 | **Plan works, then breaks** | middle | "But then..." It gets worse, never flat. |
| 6 | **Wrong belief** | middle | The viewer is sure of something. You act on it. |
| 7 | **Turn** | about half way | Something impossible or kind happens. It has to come before the average viewer leaves. |
| 8 | **Twist = last line** | last 3 to 4 s | It answers the plant and changes the meaning of the start. **Then stop.** No lesson, no goodbye, no question. It should run into the first line when it loops. |

**Lines:** join with but, so, until. 5 to 12 words, present tense, to "you". One thing from the first lines returns in the last. One feeling that is not only excitement.

**Stranger test before recording:** list every name, "he", "your ..." and event in the last three beats and point to the line that planted it. Cutting a long story short breaks this every time.

**Long videos (Miko structure, seen in "1,000-Pound Weights", 14:52)**
1. Open on the worst moment with one impossible thing and one person who matters. Then go back.
2. An impossible situation with rules a child can repeat. Every rule is used later.
3. New consequence, then a discovery, then a higher price: about every 20 s something is different.
4. Real numbers as events. Check the math.
5. One relationship carries it. One small object comes back and means more each time.
6. The turn is a choice that costs something. The twist is logical when you look back.
7. End on the feeling. No question, no goodbye.
8. Length must be earned: 3 to 6 minutes first. A strong four minutes beats a stretched ten.

**Battle Shorts (lanes)**
1. One question, big, on screen from the first picture to the end.
2. The same trap for everybody and a clock you can see. The trap decides, not the layout.
3. Three or four named lanes: plan, setback, new plan or collapse. One is out every 5 to 7 s.
4. The winner fails first, then thinks. The win changes the colour.
5. 18 to 45 s. Phonk is allowed here, never in stories.

**Title:** "What If You ___?" with an extreme, or "Who ___? A vs B vs C". Cover: `youtube-thumbnail-system`.

## How we do it
Story sound: no music, only voice, effects and quiet background (`"music": null`). Files per film: `hooks.json`, `script.json`, `voice.json`, then `studio/blender/<film>/shots.py`.
```
node studio/web/cli.mjs brief                     # where the channel stands, open tests
python -X utf8 studio/tools/ideas.py              # the idea list; then read studio/knowledge/NEXT_VIDEO.md and FAILED_HOOKS.md
node studio/web/cli.mjs tool getRetentionData '{}'   # where viewers left in the last videos
```
Look everything up instead of saying you would need to check (order of sources: skill `production-learning`).

## Examples from our films
- Eight beats in 53 s: `src/films/shadow2/script.json`: in it (it rips itself off), wrong (now they can hit you), threat (the giant), rule (closer light, bigger shadow), wrong belief (yours ran away), turn (nothing hits you), last line (you sent it).
- Long: `src/films/fallup/script.json`: an impossible thing at 9 o'clock, a rule with numbers (64 feet, 400 feet), five passes of the same clue, a choice, one last picture.
- Broken: the first short cut of No Shadow said "since the fire" with no fire in it.

## Common mistakes
- A new rule in the last third.
- The twist needs a sentence of explanation.
- A middle that only gets louder.
- Copying the layout of a hit instead of its clear danger.
- A hook the ending does not answer.
- Near copies of our own Shorts: YouTube judges the whole channel for repetitive videos (guidance of July 2026).

## Quality checks
- The seven questions in `cinematic-screenwriting`, answered in writing.
- Muted test and sound-only test of the first two seconds (`hook-lab`).
- One reader who knows nothing retells the story in two sentences. If the retelling is wrong, the script is.
- Numbers in the story: `node studio/tools/facts_check.mjs <film>`.

## Sources
- Zack D. Films, three Shorts with 1.8M to 5.8M views, watched picture by picture 2026-12-22
- Varkyn, MindsetEvolving, Miko: public numbers and watched videos, 2026-12-21/22 (table in `reference.md`)
- Creators about their own numbers: YouTube vXmPnwIoJa4, DHjR3HpA0PI, 3ZGwY1YAa1U, XcTzxw9JAnM, Hhx-O7f_N7A (their claims)
- Our YouTube Studio, 2026-12-21/22

## Proven
- In our own Shorts: question, named rivals and a live score held best (10 Shots 74.6 %). One video is a hint.
- The stranger test found real holes in our scripts.

## Experimental
- The eight beats, the kind of ending and "you" stories: patterns from bigger channels. Our first film with them, No Shadow, held 36.6 %; Shadow v2, Strength and Fell Up have no numbers yet.
