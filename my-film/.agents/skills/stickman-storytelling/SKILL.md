---
name: stickman-storytelling
description: "Use when a film has animation: stick / Stickman and the idea or script is written: which stories are stronger with stick figures, four forms with their numbers, words that become things, personality through rhythm, letting the viewer know more than the hero, beat times, last picture, and a test before the voice is recorded."
---

# Stories for stick figures

> For films whose style is `stick`. On 2026-12-23 the director asked for Stickman as an own style again (3D stick figures, first reference MindFrame Animation). For these films that wish stands above older lines in `CLAUDE.md` and other skills that say stick figures are not used any more. Everything else there stays in force: nothing copied, no closing question, no black or white start, licensed sounds, no upload.

## Purpose
Find a story that a figure without a face can tell, and give it one clear situation.

## When to use
After the idea test in `viral-story-formula`, before `hooks.json` and `script.json`. Keeping viewers second by second: `stickman-retention`. How the word becomes a picture in detail: `stickman-visual-metaphors`.

## Techniques

**1. One situation, readable as black shapes.** Say it in one line: *who does what against what*. If somebody must explain it, it is a lecture. Hang, push, dig, climb, carry, build, wait, repair, run.

**2. Pick the form.** Middle value of views on MindFrame Animation, 23 of its 26 Shorts (left out: one only hours old, one ranked race 2.6M, one fight 400K), read 2026-12-23, ages mixed, one channel, so a hint and no law:

| Form | Middle | Good for | Risk |
|---|---|---|---|
| 3 or 4 rivals, same task, all visible | 2.9M (7) | habits, traits | everybody has seen it; needs a new task |
| 2 sides, same problem | 0.9M (6) | one wrong belief | one side only a joke |
| one hero, one road | 0.6M (6) | underdog, own past | a row of scenes without a question |
| parables or training montage | 0.16M (4) | hardly anything | a new situation when the old one was just understood |

Not every film is a contest. A quiet film about one figure and one habit is right when the change can be seen in a thing (a path worn into the floor, a wall that grows).

**3. Same task, other person.** Everybody gets the same thing. Write per figure one line: what does it do **differently**, what does that cost, where does it end. Two figures with the same line: remove one.

| Trait | Rhythm | At the obstacle | At the end |
|---|---|---|---|
| Discipline | equal, with rest | looks first, does the next step | arrives, able to go on tomorrow |
| Motivation | fast, then stops | big start, first pain is a reason | explains why it was unfair |
| Obsession | fast, no rest | through it, breaks something | arrives and has paid too much |
| Anger | in bursts | hits it | strong once, tool gone |
| Fear | small, stops | waits for it to pass | the danger grows |
| Ego | poses for others | wants to be seen doing it | misses the moment |
| Laziness | leans on everything | looks for the easy side | sometimes finds a clever way: use that for a turn |

**4. The word becomes a thing with weight.** Laziness does not get a sign, it holds a foot. Test: take the label away. Still clear? Keep it. Not clear? Change the thing, not the label.

**5. The viewer sees more.** One thing in the picture that the figure cannot see: how near it is, what stands behind the door, who watches. This was the best single idea we found (judgement). Plant it before the figure decides.

**6. What was against him becomes his tool.** Plant it in the first third as a nuisance. The figure uses it when nothing else is left. No new power, no luck.

**7. The one who stops stays.** He sits in the picture until the end and comments. One to five words. The joke is the excuse, never the weakness.

**8. Repetition with change.** Three times the same act; each time the place, the price or the speed changes. The fourth time he does something else. That is the turn.

**9. Marks stay.** Dust, a bent tool, a torn wrap, finished things in the background. They tell time without a card. No blood, no broken limbs.

**10. The last picture turns the first one round.** Write it first. The refused one opens a door; the one who was carried carries. Then stop: no sentence, no question.

**Beats for a Short of 30 to 45 s** (our scaling, not tested):

| Time | What |
|---|---|
| 0.0 to 1.0 | everybody already in it, question or trouble visible |
| 1 to 6 | each one's way of doing it |
| 6 to 12 | first one stops, or first way fails; we see something he does not |
| 12 to 25 | the thing grows (water, height, weight, weather), two different prices |
| 25 to 35 | the turn from who somebody is |
| last 3 to 5 | the picture that turns the first one round |

Long films: the same rule as a road with several places. Each place asks the trait something new. The order changes, somebody everybody believed in fails early.

**11. Few words.** 1 to 5 words per speech, one figure at a time. A voice only when the action cannot say it. In our voice: second person, present tense.

## How we do it
```
node studio/web/cli.mjs lessons story <film>
node studio/web/cli.mjs brief
```
1. Situation in one line. Three forms tried, one chosen, reason into the `note` of `hooks.json`.
2. Table: figure, difference, price, end.
3. Last picture, then its plant in the first scene.
4. Five openings (`hook-lab`), one chosen. Then `script.json`, stranger test, shot list with the column "seen without sound as".

## Examples
Made up for this page, not a film of ours or of anybody else. *Four have to keep a lighthouse burning through one winter with the same small pile of wood.* Motivation makes a huge fire on the first night. Discipline burns three logs every evening. Obsession burns his own chair and bed. Fear saves the wood and never lights it. We see the ship long before they do. The ship comes on the last night: only one light is there, small.
- Measure that always runs: the pile. Viewer knows more: the ship. Last picture turns the first one round: the smallest fire is the only one.

## Examples from our films
Only the two unpublished test films `studio/blender/zzsticktall/shots.py` and `studio/blender/zzstickwide/shots.py` (2026-12-23). They show what the engine can do and prove nothing about viewers.

## Common mistakes
- A sentence first, pictures added later. Three small parables in one Short.
- The same recipe again with another sport. On the channel we read, 35M became 2.9M and 1.0M, and 6.8M became 369K for part 2.
- All figures do the same at different speed.
- Discipline that never rests. Then it is Obsession.
- Taking a task, title, slogan or scene of another film: bar for a year, diamond mine, insult stones, sculptor heads, flooding cellar, forged door.

## Quality checks
1. Black shapes only, sound off, stop at 0.5 s, half, end: is it clear who, what, against what?
2. Labels off: who is Discipline?
3. One line each: what is at stake, how does it grow, how does it pay off?
4. What does the viewer know that the figure does not?
5. Would drawn people with faces tell it better? Then it is a Normal film.
6. Compare with `research/controls-styles/watched/STICKMAN.md` part 1 and `STICKMAN-2.md`: nobody's story again.

## Sources
- `research/controls-styles/watched/STICKMAN.md` (26 Shorts of MindFrame Animation, seen in pictures, 2026-12-23), `STICKMAN-2.md` (Varkyn, Day One Films)
- Older battle recipes: `stickman-rivalry-shorts` (its look and its closing questions are replaced)
- Our rules: `studio/knowledge/STORYTELLING_RULES.md`

## Proven
- **Nothing of ours in this new style yet** (2026-12-23). Older stick films of ours used another look; their numbers stand in `CLAUDE.md` section 18.

## Experimental
- The trait table, the beat times and the four forms.

## Lessons learned
None from a film yet. There is no own category for this style, so begin the rule with "Stickman:":
`node studio/web/cli.mjs learn story "Stickman: <rule>" --evidence "<film, number, date>" --film <film>`
