---
name: visual-quality-control
description: "Use when scoring a film, scene or prototype against the studio's 20 QC categories (character design to technical reliability) with the 1-10 rubric anchors in reference.md, and before ever calling work approved. Includes qc_gate.py, which blocks approval if any category is below 8 or lacks an evidence file."
---

# Visual (and full-film) quality control

## The bar
Every category >= **8/10**, each score backed by an evidence file (review MD, report JSON, frame strip).
Passing the gate makes work *approvable* - only the producer approves.

## The 20 categories (rubric anchors 4 / 6 / 8 in reference.md)
character_design, consistency, environment, animation, faces, body_language, camera, cinematography,
lighting, vfx, story, emotion, voice_naturalness, voice_acting, lip_sync, sfx, music, mix, editing,
technical_reliability.

## Procedure
1. **Technical pass**: `video-analysis` (video_report.py) + `audio_report.py` + `speech_check.py`. Technical defects cap scores (a frozen 2 s stretch caps animation at 5).
2. **Evidence**: frame strips at multiple timestamps (never one screenshot), contact sheet, review MDs.
3. **Score yourself** using reference.md anchors, citing timestamps per score.
4. **Independent review** (`independent-quality-review`): Gemini scores the same categories.
5. **Reconcile**: take the lower score unless measurement disproves it.
6. Write `studio/reviews/<film>-scorecard.json`:
```json
{"film": "again", "version": "r2",
 "scores": {"lip_sync": {"score": 6, "evidence": "studio/reviews/gemini-again-video-r2.md", "reviewer": "gemini"},
            "technical_reliability": {"score": 8, "evidence": "studio/reviews/again-video.json", "reviewer": "video_report"}}}
```
7. **Gate**:
```
D:/studio/venvs/audio/Scripts/python -I .Codex/skills/visual-quality-control/qc_gate.py studio/reviews/<film>-scorecard.json
```
Exit 0 = APPROVABLE (still needs producer sign-off), exit 1 = BLOCKED.

Real run 2026-12-13 on the AGAIN r1 baseline (5 categories filled from the Gemini review):
```
 - lighting: 2 < 8.0
 - vfx: NOT SCORED
 ...
 - lip_sync: 1 < 8.0
 - technical_reliability: score 8 has NO EVIDENCE
BLOCKED: 20 problem(s)        (exit code 1)
```

## Defect list format (feeds the fix loop in cinematic-reasoning)
`t=16.8-18.7s | animation | character frozen 1.9 s mid-line | blocker | fix: moving hold + blink`
Severity: blocker (category < 6 or breaks immersion), major (keeps category < 8), minor (polish).

## Common score caps
| defect | caps category at |
|---|---|
| any frozen stretch > 1 s without intent | animation 5 |
| mouths not matching words | lip_sync 3 |
| true peak > -1 dBTP or clipping | mix 5, technical_reliability 5 |
| wrong resolution/fps in master | technical_reliability 2 |
| 180-degree rule broken without motivation | cinematography 6 |
| off-model character between shots | consistency 5 |
| shadow character per-limb outline artifact | character_design 4 |

## Never
- Approve from code running, lint passing or one good-looking frame.
- Fill a missing category with a guess - mark it NOT SCORED and let the gate block.

## ChatGPT director report (permanent rule, 2026-12-13)
After every milestone, session, quality review, major fix or blocker, update `CHATGPT_DIRECTOR_REPORT.md`, copy it to `reports/chatgpt/<date>_v<n>.md`, and attach the file to the reply with SendUserFile. Include one combined MP4 preview when footage exists. See AGENTS.md section 14 for the contents. Measured facts and perceptual reviews stay separate. A missing review is written as "none", never invented.
