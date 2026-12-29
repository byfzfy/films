---
name: production-learning
description: "Use after any experiment, review, render or fix (success or failure) to record what was tried, the measured result and the lesson - in REVIEW_HISTORY.md in the project and the Obsidian vault folder Cinematic Film Studio - and to update the relevant skill so the studio does not repeat mistakes. Also use when starting work, to read what was already learned."
---

# Production learning

## Where knowledge lives
| place | purpose | status 2026-12-13 |
|---|---|---|
| `REVIEW_HISTORY.md` (project root) | chronological log of every review/score per film version | **does not exist yet - create it on first use** with the header below |
| Obsidian vault, folder `Cinematic Film Studio` | lessons, techniques, decision records, tool notes | **pending (TASKS.md item 12)** - create via the obsidian MCP |
| `PRODUCTION_STATE.md` | current state, read first when resuming | exists |
| `.Codex/skills/*/SKILL.md` | procedures | update when a lesson changes a procedure |

## When to log
After: a QC review, a Gemini/Codex review, a failed tool attempt, a new tool verified, a producer
decision, a render that revealed a defect, a fix that moved a score.

## REVIEW_HISTORY.md format
Header (create once):
```
# Review history
Newest first. Scores 1-10 per QC category. Evidence paths required.
```
Entry:
```
## 2026-12-13 - AGAIN r1 - Gemini video review
Scores: lip_sync 1, camera 2, lighting 2, animation 2
Evidence: studio/reviews/gemini-again-video-r1.md, studio/reviews/again-video.json
Defects: frozen 16.8-18.7 s, 87-92 s; title card 141-148 s; shadow character leg-gap shape
Next: unified silhouette glow; moving holds; viseme lip sync
```

## Vault notes (obsidian MCP)
- Search first: `mcp__obsidian__search_simple` (avoid duplicate notes).
- Write: `mcp__obsidian__vault_write` with path `Cinematic Film Studio/<Area>/<Title>.md`.
- Append to a running log: `mcp__obsidian__vault_append`.
Areas: `Experiments/`, `Decisions/`, `Tools/`, `Techniques/`, `Reviews/`.

Experiment note template:
```
---
status: verified | failed | experiment
date: 2026-12-13
skill: lip-sync
---
# <What was tried>
Goal: ...
Setup: command / settings / file
Result: numbers (before -> after), evidence path
Lesson: one sentence a future session must know
Skill updated: yes (<skill>/SKILL.md section) | no (why)
```

## Lessons already known (log them once the vault exists)
- VERIFIED: Kokoro 36 takes, 30 PASS on Whisper; ellipsis after a name fixes "Wemmbus run".
- VERIFIED: yt-export two-pass loudnorm, AGAIN -14.1 LUFS / -1.1 dBTP (old exports +0.5..+0.8 dBTP).
- VERIFIED: Blender 5.2.3 headless EEVEE; all recipes in blender-modeling/smoke_test.py OK (7 s).
- VERIFIED: ffmpeg ducking threshold 0.05 / ratio 4 = 7.4 dB; needs apad + duration=first.
- VERIFIED: Gemini found the shadow character leg-gap artifact; fix = unified silhouette.
- FAILED: faster-whisper on CUDA (missing cublas64_12.dll) -> CPU int8.
- REJECTED: F5-TTS (cc-by-nc weights), Piper NC voices, SAPI, blip voices.
- LIMIT: Gemini timestamps 1-2.5 s early -> timing from Whisper only.

## Updating a skill from a lesson
1. Only verified lessons change procedures; experiments go to the vault as `status: experiment`.
2. Edit the specific section and add the evidence (number + file). Keep SKILL.md under ~120 lines; move detail to `reference.md`.
3. Re-run the discovery check:
   `D:/studio/venvs/audio/Scripts/python -I .Codex/skills/autonomous-film-production/check_skills.py .Codex/skills`
4. Never edit the third-party `remotion-*` skills.
