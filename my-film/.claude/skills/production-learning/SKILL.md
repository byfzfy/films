---
name: production-learning
description: "Use at the start of every step of a film to read what the studio already knows, and after every test, review, render, fix or number check to save the lesson with its proof: lessons.json, films, tests, YouTube numbers at 24 h, 48 h, 7 and 30 days. Also holds the rule look it up first."
---

# Learning

## Purpose
Make each mistake once, and know which of our rules are really proven.

## When to use
Before writing, animating, cutting, sound and rendering (read), and after each of them (save).

## Techniques
**One place:** `studio/knowledge/lessons.json`. Every lesson is one sentence that tells what to do, with proof, source, films and one of three states:
- **viewers:** our own YouTube numbers support it.
- **checked:** we compared or measured it on real pictures or sound.
- **untested:** read, seen elsewhere, or our own idea.

A rule of the director is marked as a rule. That is not proof that viewers like it, but it is followed.

**Moving up.** Untested becomes checked with a comparison (what against what, how often, which file). Checked becomes viewers only with a video, a number and a date. Down again when new numbers disagree.

**One change per test.** Else nobody knows what helped.

**After every film, answer:** what worked, what failed, which opening, which techniques, how long it took, what was drawn twice and why, one thing to try next. After the upload: numbers at 24 h, 48 h, 7 days, 30 days, where viewers left, what they wrote.

**Few numbers are weak numbers.** Under about 1,000 views or with one video write "hint".

## How we do it
```
node studio/web/cli.mjs lessons animation            # what is known for one step
node studio/web/cli.mjs learn animation "sentence that tells what to do" "proof: file, number, date"
python -X utf8 studio/tools/learn.py due             # which numbers are missing
```
```js
import { add, after } from "./studio/web/lib/lessons.mjs";
const id = add({ cat: "camera", text: "Hold the camera still while a joke lands", source: "study of a reference video, 2026-12-23", evidence: "seen in one video", parts: ["camera"], formats: ["short"], status: "untested" });
after("strength");   // reads the finished film: scenes, moves, sounds, open problems
```
The website reads the fitting lessons before each step of a film and shows them on the Knowledge page. Skills change only when a lesson is at least checked; the new sentence goes under "Proven", ideas under "Experimental".

**Look it up first** (director, 2026-12-22). Never write "I would need to check". Check, then give the number with source and time.
- `node studio/web/cli.mjs brief`, then `node studio/web/cli.mjs tool <name> '{}'` with `getChannelStatistics`, `getVideoAnalytics`, `getRetentionData`, `getSwipeAwayRate`, `getMonetizationProgress`, `refreshYouTubeAnalytics`.
- Order: the studio's own data, a fresh update, YouTube Studio, vidIQ (save the credits), TubeBuddy, the last saved number with its date.
- "Qualified" hours come only from Studio's Earn page. If every source fails, say which ones. Never invent a number.

## Examples from our films
- Shadow v2 changed from "all pictures look good" to "strips find frozen scenes"; since then every film gets strips.
- `studio/knowledge/tests.json`: two hook tests wait for their upload.
- `studio/knowledge/lessons.json`, part `films`: what Fell Up, Shadow v2 and Under my bed really used.

## Common mistakes
- Writing "always" after one video.
- Saving a feeling as a proof.
- The same lesson in five files. Put it into `lessons.json`, link from elsewhere.
- Changing a procedure because one reviewer said so.
- Deleting a failed attempt: failures are the most useful part.

## Quality checks
- `D:/studio/venvs/audio/Scripts/python -I .claude/skills/autonomous-film-production/check_skills.py .claude/skills` after editing skills.
- Every new lesson: does it tell what to do? Is the proof a file, a number or a date?
- Once a month: lessons marked weak, and untested ones older than three films. Test or remove.

## Sources
- `studio/knowledge/lessons.json`, `studio/knowledge/tests.json`, `REVIEW_HISTORY.md`
- YouTube Help about retention and "stayed to watch", https://support.google.com/youtube/answer/9314415 and https://support.google.com/youtube/answer/12220281 (read 2026-12-23)

## Proven
- Written lessons stopped repeats of frozen openings and flashes: later films were checked for both.

## Experimental
- Lessons handed to every step automatically (since 2026-12-23). Whether films get better through it is not known yet.
