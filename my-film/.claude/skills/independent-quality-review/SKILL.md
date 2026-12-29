---
name: independent-quality-review
description: "Use when you need an outside opinion on a film, shot, voice take, design or mix that is not anchored on your own judgement - packaging evidence (multiple timestamps, sequential frame strips, audio, script, brief) for Gemini via gemini_review.mjs (proven) or Codex (unverified for this project), and reconciling their scores with measured data. Timing always comes from Whisper/librosa, never from Gemini."
---

# Independent quality review

## Reviewers and how far to trust them
| reviewer | status | strengths | weaknesses |
|---|---|---|---|
| Gemini via `studio/tools/gemini_review.mjs` (Antigravity CLI `agy.exe -p`, producer's login, no API key) | **proven** (canary 2026-12-13) | transcribes speech, speaker sex, tones, perceptual quality, concrete visual defects | timestamps 1-2.5 s early - never use them for sync |
| Codex (ember-codex MCP / codex-cli) | **unverified for this project** (MCP defaults to another project) | code review of Remotion/bpy | not tested on film review - run a canary before relying on it |
| Producer | final authority | taste, approval | - |

## Commands
```
node studio/tools/gemini_review.mjs video out/<film>-draft.mp4 --brief "<what the scene should show, intended emotion, what to check>" --out studio/reviews/<film>-video-r<N>.md
node studio/tools/gemini_review.mjs image D:/studio/tmp/strip_16.8.png D:/studio/tmp/strip_87.0.png --brief "sequential frames, 30 fps, check foot sliding and frozen poses"
node studio/tools/gemini_review.mjs audio out/<film>.mp4 --script studio/<film>/script.txt
```
Reviews save to `studio/reviews/`. If the tool fails, record the failure; **never write a review yourself and attribute it to Gemini**.

## Review package (build before asking)
1. The render (720p draft is fine) and the script/brief: intended story beat, emotion, style rules (dark cartoon look, fan-made original designs).
2. **Multiple timestamps + sequential frames, never one screenshot**: strips of 12 consecutive frames at every flagged time from `video_report.py` plus start/middle/end of each scene.
3. The technical facts (`video_report.py`, `audio_report.py`, `speech_check.py` JSON summaries) so the reviewer does not waste effort on what is measured.
4. The QC category list and rubric (`visual-quality-control/reference.md`) and the request: score 1-10 per category, cite timestamps, give concrete fixes.
5. A blind question as well: "What is the worst thing in this video?" - catches what the rubric misses (Gemini found the inappropriate leg-gap shape on the shadow character this way).

## Honest baseline (AGAIN, Gemini r1)
lip sync 1, camera 2, lighting 2, animation 2 (categories 1-5/10). The target is >= 8 in every category.
Compare every new review against this baseline in REVIEW_HISTORY.md (`production-learning`).

## Reconciling results
- Measured facts beat opinions: if Gemini says "audio clips at 0:40" but `audio_report.py` shows no clipping, record a disagreement and listen yourself.
- Gemini timestamps: map to real times with `speech_check.py --words` or the shot list before acting.
- Two reviewers disagree by >= 3 points: pull more frames at the disputed shots and re-ask with a narrower brief.
- Never average away a blocker: one reviewer's credible blocker stays open until fixed or disproven with evidence.

## Output
Append to `studio/reviews/<film>-scorecard.json` per category: `{"score": n, "evidence": "studio/reviews/<file>.md", "reviewer": "gemini"}`
and run the gate in `visual-quality-control`.

## The reviewer looks at movement (2026-12-24)
- A review of a preview has `"movement"` in critic.json: one entry for every row of `node studio/web/cli.mjs limbs <film> <sheet>`, with scene, person, second, the three letters from the picture, what elbows, hands and legs do, and right / wrong / cannot tell. A program checks that nothing is missing.
- "wrong" goes to the repairer and holds the final video back. After the repair the second reviewer looks at new moving pictures of the same scenes.
- Gemini gets the whole video and does not answer limb by limb. It never replaces this look. (The film with the wrong arms was never seen by Gemini: it was away.)
