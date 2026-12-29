---
name: cinematic-screenwriting
description: "Use when writing or repairing the scenes, narration and dialogue of a story, Short or long: goal, stakes, turns, planting and paying off, dramatic irony, foreshadowing, real choices, endings that are earned, and script.json with moods and pauses for our narrator. The idea and the overall shape are in viral-story-formula, the first seconds in hook-lab."
---

# Writing scenes and lines

## Purpose
Every scene changes what the viewer knows, or what somebody wants.

## When to use
After the idea passed `viral-story-formula`, before any voice is recorded, and when a middle part drags.

## Techniques
**One line per scene before writing it:** who wants what, what stands in the way, what is different at the end. If nothing is different, delete the scene.

**Seven questions for the whole script**
1. Is the problem clear in the first five seconds?
2. Is there one goal we can see being reached or missed?
3. What is lost if it goes wrong, and do we care about the one who loses it?
4. Does each step cost more than the last?
5. Does the picture show what the voice says, or something better?
6. Was the ending prepared, and is it still a surprise?
7. Which sentences can go?

**Join scenes with "but", "so" or "until".** "And then" means one of them is weak.

**Plant and pay off.** Every answer at the end is shown at least twice before, in passing, once as something funny or annoying. The viewer sees it and explains it wrongly.

**The viewer knows more** (dread, tenderness) or **less** (surprise) than the hero. Decide per scene. Wait as long as it hurts.

**Escalate in kind, not only in size:** first funny, then useless, then dangerous, then personal.

**A choice shows a person.** The climax is something they do although it costs them. Not luck, not a fact.

**Real facts are plot.** One number at a time, spoken when it hurts somebody.

**Dialogue.** People hide what they mean. Three to eight words. One of them never answers the question. Two people never sound the same.

**Last line.** It answers the first question, uses an old thing in a new meaning, and is the last thing we hear.

## How we do it
`src/films/<film>/script.json`: segments with `id`, `mood` and `lines`; `who` for characters, `beats` for longer pauses. 2 to 2.6 spoken words a second; numbers written as spoken.
```json
{"prefix": "fup", "segments": [
  {"id": "f2b", "who": "mara", "mood": "suspicion", "lines": ["My hands are cold."], "act": "Too quick, casual, a small lie."},
  {"id": "f2c", "who": "narrator", "mood": "mystery", "lines": ["It is June."]}],
 "beats": {"h4": [["slips.", 0.3], ["foot.", 0.3]]}}
```
Write the picture next to every line at once (who, where, what the hands do). A line without a picture is not finished.

## Examples from our films
Fell Up (`src/films/fallup/script.json`), one secret planted five times:
- "I am so sick of your drama." (a3c): she seems not to care.
- A rope "tied to the boiler. Don't touch it. Don't ask." (e1b)
- "She has started wearing gloves. Even at breakfast." (f2a), "It is June." (f2c): we see it and laugh.
- "Boilers don't slip." (h5): the turn in three words.
- "The rope was never tied to the house. It was tied to her." (j2): the first question answered, the rope means something new.

Shadow v2 (`src/films/shadow2/script.json`): "ran" in line one becomes "You sent it, to protect your sister" in the last line. Same picture, other meaning.

## Common mistakes
- Explaining the feeling: "you are very sad now".
- A name or event at the end that nobody has seen before.
- Two facts in one sentence.
- A twist that makes everything before it meaningless.
- A rescue by something that was never shown.
- Lines that only a reader understands: brackets, long clauses, "the former".

## Quality checks
- Stranger test: read only the last three beats and list every name, thing and event; point to the line that showed it first.
- Read it aloud with a watch. Stumble twice: rewrite.
- Cover the pictures: do the words work? Cover the words: do the pictures work?
- `node studio/tools/facts_check.mjs <film>` when the film has `facts.json`.
- Look at `studio/knowledge/ideas.json` and our own titles: is this story new for us?

## Sources
- Trey Parker and Matt Stone, "but / therefore" (search summary 2026-12-23, page not opened)
- `research/studio-upgrade/BRIEF.md`, part 7 (the seven questions)
- `studio/knowledge/STORYTELLING_RULES.md`

## Proven
- Stranger test: it found the missing fire in the short cut of No Shadow.
- Reading the script next to the pictures: it found four wrong moments in Fell Up.

## Experimental
- Everything about what viewers feel. Fell Up and Shadow v2 have no viewer numbers yet.
