---
name: blocky-storytelling
description: "Use when a film has animation: blocky / Roblox Style and the idea or script is written: rules a block world can show, eight story shapes (the ten-beat formula is only one of them), beat times for a Short and a long film, five different openings compared for every film, plants, turns, last lines."
---

# Stories for block worlds

## Purpose
Find a story that is better with block people than with drawn ones, and give it a shape that fits it.

## When to use
After the idea test in `viral-story-formula`, before `hooks.json` and `script.json`. Scene and line craft: `cinematic-screenwriting`. Scores for openings: `hook-lab`. Those rules stay valid; this page adds what is special here.

## Techniques

**1. The rule must be a thing you can see.** Block worlds are good at big, simple, physical changes and weak at tiny ones. Tie the rule to light, height, water, distance, colour, weight, or something people wear. Faces are small and flat here: they show one clear feeling, not a doubt.
- Test: turn off the sound and stop at any second. Can you see whether the rule is active?
- Weak: rules that live in a sentence, a memory or a small change of a face.

**2. One rule, one hole.** Say the rule in 10 words or fewer. Give it a weakness that follows from its own words. The ending comes through that hole, never from a new power.

**3. Answer the first objection.** Viewers of block stories test the rule in the comments. Write down the first "but why don't they just..." and kill it in one picture.

**4. Pick the shape last.** Write the story in three sentences, then try at least three shapes:

| Shape | How it moves | Good for | Risk |
|---|---|---|---|
| **Ten beats** | world, examples, rule, bad sign, small hero, wise word, disaster, understanding, hero wins, warm button | a whole town under one rule | sounds like everybody else's |
| **The price** | a gift works; each use takes something; the last thing it wants is the reason you used it | powers, wishes | the prices do not climb |
| **Two sides** | two people, same task, opposite rules; at half time they swap | unfairness, siblings, school | one side is only a joke |
| **The one door** | one place, little time; each try closes one way out | tension with few sets | tries that change nothing |
| **The wrong suspect** | three clues against one person; at half time the same clues mean something else | twists, class stories | hiding a clue from the viewer |
| **The witness** | only you saw it; telling the truth costs you a friend | guilt, friendship | a hero who only watches |
| **One object, many hands** | a coat, key or lamp goes from person to person and changes a little each time | long films, few words | no main person |
| **The late thank you** | somebody helps you in secret in every scene; at the end you see their side | family, warm endings | a speech at the end |

Where to start looking, by kind of story:

| Kind | Try first |
|---|---|
| impossible world rule, alternate reality | ten beats, two sides |
| unexpected superpower, magical object | the price; one object, many hands |
| secret ability, underdog | the late thank you, ten beats |
| school, everyday situation, comedy | two sides, the one door |
| friendship and betrayal, mystery | the wrong suspect, the witness |
| survival | the one door |
| emotional family story | the late thank you; one object, many hands |
| unexpected consequences | the price |

**5. The ten beats, when you choose them** (package Kreelux, made for about 2 minutes; the other two columns are our own scaling, not tested):

| Beat | 60 s Short | 2 min | 5 min film |
|---|---|---|---|
| World goes wrong | 0-3 | 0-5 | 0-15 the disaster itself, cut before the answer |
| Examples | 3-9 | 5-15 | 15-45 |
| Rule | 9-12 | 15-20 | 45-60 |
| Bad sign | 12-15 | 20-25 | 60-75 |
| Small hero | 15-22 | 25-45 | 75-130 and one person who matters |
| Wise word | 22-25 | about 45 | 130-140 |
| Disaster | 25-31 | 50-75 | 140-175 |
| Understanding = turn | 31-35 | about 75 | 175-190 |
| Hero wins, and pays | 35-55 | 75-105 | 190-275 two tries, the first one fails |
| Warm button | 55-60 | last 10 s | 275-300 |

**6. Our voice, not the genre's.** Second person, present tense, 5 to 12 words. No "In this world", "In this town", "My name is", no part 2, no question at the end. The rule may still be a town's rule; begin with what happens to *you*.

**7. Five openings for every film.** One of each type, never five versions of one line. Each needs a picture and a line of 9 words or fewer that works without the other.

| Type | First picture | Choose it when |
|---|---|---|
| **Wrong world** | a wide place everybody knows breaks one law | the rule changes the place |
| **Wrong hand** | a close hand does the forbidden thing | the rule is an action |
| **Somebody else pays** | the rule hits another person | the rule is dangerous |
| **Side by side** | two people, same act, two results | the rule is unfair |
| **Words against picture** | a calm line over a picture that says the opposite | the story is about a lie or a secret |

Write all five into `src/films/<film>/hooks.json` (`line`, `picture`, `type`, `clear_muted`, `question`, `honest`, `chosen`, `why`). Judge the picture alone first, then the line alone. Then ask all nine: first frame clear, action at once, a feeling, curiosity, a conflict one can see, new for us, understood without sound, a reason to stay, a payoff the film really delivers. One no throws the opening out. Do not choose the same type three films in a row.

**8. Plant in the picture.** The first scene shows the thing the last scene explains. Choose the last picture first, then hide its cause in the opening.

**9. Keep the danger open.** Do not make the monster kind before the turn.

**10. Let bodies act what they can.** Carrying, pushing, falling, standing alone, a light going out: strong. Whispering, crying into a hand, a ring on a finger, a hug with fingers: weak with block hands. Move such a moment into a thing one can see.

**11. A world that can come back.** The guide the director chose works in series. We do that without part 2: each film ends whole, but the same hero or place may return under a new rule.

**12. What ten films added** (SensBlox and Sorry About The Ending, looked at in pictures from start to end, 2026-12-23; seen, not proven; details and times in `research/controls-styles/watched/ROBLOX.md`)
- **Difference is not conflict.** Two nearly equal openings of one channel: two halves that hurt each other at 4.5 s (33M), two halves that are only different (1.1M). Let them collide within 5 s.
- **Give the rule a body in the set** and leave it there in every shot: a band of light, a border, a crack. A rule that is something *missing* (no voice, no touch) was weak twice.
- **Show the clue as a weakness**, in a joke, about 40 s before it saves somebody. Better still: the solution uses the exact words of the rule.
- **Turn the insult into the honour** at the end, or end on the first set, now empty. No question.
- The ten beats stand in strong **and** ordinary films there: they are a skeleton, not a reason to watch.
- Do not tell your own hit again with another animal: 22M, then 644K (one pair, a hint).

## How we do it
```
node studio/web/cli.mjs lessons story <film>
node studio/web/cli.mjs brief
```
1. Rule in 10 words, first objection, three shapes tried, one chosen.
2. Five openings into `hooks.json`, one chosen with its reason.
3. `script.json`, then the stranger test. Voice only after that.
4. Shot list with the column "rule visible as" (`blocky-story-production`).

## Examples from our films
No Roblox Style story of ours is finished yet. Made up for this page, not a film of ours or of anybody else. Rule: **street lamps burn only while the house tells the truth.**
- Visible: light on, light off. Hole: a kind lie also counts. Objection "why not stay silent?": one picture of a silent house, half dark.
- As *ten beats*: a whole street goes dark, you are the only one who still walks in light.
- As *the witness*: your lamp dies while your mother says "I'm fine."
- As *the price*: you sell true sentences to neighbours who need light, until you have only one left.
- Five openings: the street goes dark house by house (wrong world) / your hand unscrews a burning lamp (wrong hand) / a neighbour smiles, says one word, and stands in the dark (somebody else pays) / two doors, one lit, one black, the same sentence (side by side) / "Everything is fine at home." and the lamp goes out (words against picture).
- Last picture: the one house that always burned is empty. Nobody there could lie. It stood in the first picture.

## Common mistakes
- Explaining the world before it breaks.
- Taking a plot, a title phrase or a world of another creator. Take the reason why it works, then change place, people, rule, order, turn and ending.
- Ten beats for every film. Look at the shapes of the last two and take another one.
- A rule that has exceptions as needed. One hole, planted early.
- A Short that is only the first part of something. Our choice, because long films come first. In the channels we read most later parts had fewer views, but two small channels have a part 2 as their best film.

## Quality checks
1. One sentence each: the problem, what can be lost, how it gets worse, how it pays off. A missing one sends the story back.
2. Say the rule in 10 words. Point to where it is visible in each scene of the shot list.
3. Stranger test and eight beats (`viral-story-formula`), eight questions (`shorts-retention-strategy`).
4. Would drawn people tell it just as well? Then it is a Normal film.
5. Write the shape, its reason, and two shapes you did not take into the `note` of `hooks.json`.
6. Compare with `node studio/web/cli.mjs brief` and the titles in `studio/knowledge/competitors.json`: nobody's story again.

## Sources
- Guide with the look and the ten beats: `research/roblox-style/GUIDE-KREELUX.md`. It uses a child who tells in the first person; our "you" stays
- Channels, pairs of strong and weak films, comments: `research/roblox-style/COMPETITORS.md` (2026-12-23)
- Ten beats: package Kreelux; reframe first, then its clues: package ZIP A. Both in `research/roblox-style/packages/`, used for thinking only
- Two channels looked at in pictures from start to end, strong next to ordinary: `research/controls-styles/watched/ROBLOX.md` (2026-12-23)
- Our rules: `studio/knowledge/STORYTELLING_RULES.md`, `CLAUDE.md` sections 19 to 25

## Proven
- **Nothing yet: no Roblox Style film of ours has been published** (2026-12-23). Results of Normal films do not count as proof here; they stand in `hook-lab`.

## Experimental
- The shapes, the scaled times and the five types of openings are working rules.

## Lessons learned
None from a film yet. Before the step: `node studio/web/cli.mjs lessons story <film>`. New ones: `node studio/web/cli.mjs learn blocky "<rule>" --evidence "<film, number, date>" --film <film>`. The category `blocky` keeps them apart from Normal.
