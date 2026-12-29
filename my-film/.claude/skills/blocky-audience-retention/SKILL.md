---
name: blocky-audience-retention
description: "Use when a film has animation: blocky / Roblox Style and it must keep its viewers: why people may leave block stories, what has to change on screen and how often, a pass over script and preview, one change per test, reading YouTube Studio, and keeping the results of Normal and Roblox Style apart."
---

# Keeping viewers in a block story

## Purpose
Remove the places where a block film becomes predictable, unclear or empty, and learn from real numbers without mixing the two styles.

## When to use
Three times: on the script, on the preview, and after the upload. The general work (eight questions, review of the finished file) is in `shorts-retention-strategy`; openings are in `hook-lab`. Do those first. This page holds only what block films add.

## Techniques
**Why people may leave a block film** (from pairs of strong and weak films on the same channel, pictures only; a judgement, not a cause)

| Danger | Repair |
|---|---|
| Same place, same sky for the first quarter minute | second place or second light by 6 s |
| Grey or nearly white rooms in a row | give each place one colour family, put the hero's colour against it |
| The danger turns out harmless early | keep it open until the turn |
| The rule is only spoken | show it on light, body, height, water |
| It looks like every other town story | our voice speaks to "you"; begin with the event, not with the town |
| Small flat faces with one expression | nearer camera; the face snaps on the word that causes it, never on the cut |
| A hand or a shoulder hides the face | hands at chest height, camera on the side the person faces |
| Dark or grey faces | golden light with an own key, fill and rim for each person (`blocky-lighting`) |
| A picture that stands still between fast cuts (measured on one channel only, Sorry About The Ending: two ordinary films 18 and 31 % still half seconds, three strong ones 0 %; SensBlox shows no such difference; `research/controls-styles/watched/ROBLOX.md`) | a slow push, a grain, a light or a look in every shot; stillness only as a written choice |
| Two sides that are only different | let them hurt each other within 5 s |
| Stiff bodies while the voice explains | cut the explanation or give the hands a task |

**The change ladder.** Something new at least every 2 s in a Short, 4 s in a long film. A bigger step counts more; use small ones between big ones:
1. light or eyes, 2. feeling, 3. size of the picture, 4. a new thing or person, 5. a new place, 6. a new meaning of the rule.
Steps 1 to 3 alone for more than 8 s feel like waiting. A chosen silence before the turn is allowed: write it down.

**Faster cutting alone did not explain it.** Seconds per shot, strong against ordinary: SensBlox 1.5 to 1.9 against 1.9; the exception is Sorry About The Ending with 1.1 to 1.3 against 1.3 to 1.7 (ten films, first 60 s, counted by eye, 2026-12-23). Ask what is new after the cut.

**Marks for a Short** (our working times)

| Second | The viewer has |
|---|---|
| 0 | the wrong thing in the picture |
| 2 | the voice and who "you" are |
| 5 | seen what the rule does to somebody |
| 10 | a reason to care about one person |
| half, 35 s at the latest | the turn |
| last 3 s | the thing from the first picture, with a new meaning |

**Marks for a long film.** Every 20 to 30 s a new consequence of the *same* rule, every 60 to 90 s a new place or a changed old one. One open question that people in the film can also see. A small warm scene before each big one. Never a chapter card.

**Pass over the script.** Next to every sentence write what is nearer, lost or known after it, and its step on the ladder. Two sentences without either: cut one.

**Pass over the preview.** `hook-check.py` for the opening, `retention.py` for the whole. The second one estimates from the file. It does not know a viewer.

**Test one thing.** Put the question, the one change and the end date into `studio/knowledge/tests.json` before the upload and name the style. Good first questions for this style:
1. Does a wide wrong world hold better than a close wrong hand?
2. Does a Short that ends whole send more people to the long film than one that stops before the end?
3. Same story, one Normal and one Roblox Style? Only with the director's yes: it costs two films.

**Reading the numbers**
- *Stayed to watch* judges the opening, *average percentage viewed* the rest. Below about 1,000 views write "too early".
- Compare a block film only with block films of the same format. Say "no comparison yet" until there are three on each side.
- Write down all eight, each with its day, separately for each style: stayed to watch, swiped away, average percentage viewed, average view duration, falls in the curve, places watched again, likes and comments per 100 views, subscribers gained. Missing stays "no data".
- A fall at one second: look 2 to 4 s earlier for the cause.
- For the goal of 4,000 hours only minutes watched on long films count.

## How we do it
```
python -X utf8 -I scripts/hook-check.py <video>
D:/studio/venvs/audio/Scripts/python -I studio/tools/retention.py <film> <video>
```
After the upload: `studio/tools/learn.py` at 24 h, 48 h, 7 and 30 days.

## Examples from our films
No Roblox Style film is published. Both examples are made up.
- Lamp story (`blocky-storytelling`): 0 s the street goes dark (step 5), 2 s your face in the only light (3), 5 s a neighbour lies and stands in the dark (6), 9 s the kitchen (5), 12 s your mother's smile drops (2), 13 s the lamp dies (6).
- Weak version of the same: 0 to 9 s the voice explains the town while the camera glides over roofs. One step in nine seconds.

## Common mistakes
- Speeding up cuts instead of adding news.
- Using "stayed to watch" of our Normal Shorts as a promise for block films.
- Calling views of another channel "retention". Theirs is private: no data.
- Explaining the rule twice because the first picture did not show it.
- Joining Shorts into a compilation. In what we read most of them did badly; two joined films with one continuous story did better.

## Quality checks
- Longest stretch without step 4, 5 or 6, in seconds. More than 8 in a Short: repair.
- First 2 s without sound: a stranger says who, where, what is wrong.
- First and last picture side by side: same thing, new meaning?
- Each weak second of `retention.py` has a repair or a written reason.

## Sources
- `research/roblox-style/COMPETITORS.md`, sections 3 to 5
- `research/controls-styles/watched/ROBLOX.md`: ten films, first minute every 0.5 s (2026-12-23). Views are public, how long people watched is not
- `studio/knowledge/shorts-mastery.json` through `shorts-retention-strategy`; it already keeps results per style
- `studio/knowledge/SHORTS_ANALYTICS.json`: our own numbers, all Normal so far

## Proven
| Style | What we know |
|---|---|
| Roblox Style | **Nothing measured yet: no such film has been published** (2026-12-23) |
| Normal | see `hook-lab` and `studio/knowledge/SUCCESSFUL_HOOKS.md`. Not proof for this style |

## Experimental
- The change ladder, the marks and the seconds on this page are working rules.

## Lessons learned
None yet. After an upload: `studio/tools/learn.py` at 24 h, 48 h, 7 and 30 days, then `node studio/web/cli.mjs learn blocky "<rule>" --evidence "<number, source, date>" --film <film>`. One film is a hint. Three on each side are a comparison.
