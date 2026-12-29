---
name: cinematic-reasoning
description: "Use before any non-trivial creative or technical decision in the film studio (choosing a style, a tool, a shot approach, a voice engine, a fix for a QC defect) and whenever you are tempted to call work done. Runs the 13-step evidence loop and writes a decision record. Code that runs or renders is never treated as approval."
---

# Cinematic reasoning: the evidence loop

**Rule zero: code running is not approval.** A render that finishes, a script that exits 0 or a
lint that passes proves only that the thing executes. Quality is claimed only with evidence: a
measured number, a reviewed frame sequence, or the producer's words.

## The 13 steps (do them in order, write each down)
1. **Objective**: one sentence, viewer-facing. "The viewer feels Eggchan is cornered", not "add a CU".
2. **Inspect**: look at what exists now. Run the real tools first:
   `D:/studio/venvs/audio/Scripts/python -I studio/tools/video_report.py out/x.mp4 --json studio/reviews/x-video.json --sheet studio/reviews/x-sheet.png`
3. **Research**: read the house rules (`AGENTS.md`, `PRODUCTION_STATE.md`, `VOICE_LIBRARY.json`) and the relevant skill.
4. **Constraints**: hardware (8 GB VRAM, 32 GB RAM, see `resource-management`), licences (Kokoro and
   Chatterbox OK, F5-TTS and Piper NC voices rejected), producer rules (original designs, no
   creator voice cloning, no pitch-down/echo on the shadow character, ask before money or credentials).
5. **Compare options**: at least two, in a table: cost in hours, risk, expected quality, reversibility.
6. **Choose**: pick one and state why the others lost.
7. **Prototype**: smallest test that can fail (a 3-second shot, one line of dialogue, a 640x360 still).
8. **Render**: draft settings (720p, `--concurrency=2`, EEVEE 16 samples).
9. **Inspect the result**: sequential frames at several timestamps, never one screenshot. Audio through `audio_report.py` and `speech_check.py`.
10. **Defects**: list each with timestamp, category and severity (blocker / major / minor).
11. **Improve**: fix the worst blocker first. One change per iteration so the effect is attributable.
12. **Validate**: re-run the same measurements; numbers must move the right way. Use `independent-quality-review` for a second opinion.
13. **Record**: write the decision record below and log the outcome with `production-learning`.

## Decision record template (paste into the vault note or REVIEW_HISTORY.md)
```
### DR-<YYYYMMDD>-<n>: <decision title>
Objective:      <viewer-facing sentence>
Evidence now:   <tool + file + key numbers, e.g. video_report: frozen 16.8-18.7 s>
Constraints:    <hardware / licence / producer rule that applied>
Options:        A) ...  B) ...  C) ...
Chosen:         <A> because <reason>; rejected B because <reason>
Prototype:      <file path, settings, render time>
Result:         <measured numbers before -> after>
Defects left:   <list with timestamps>
Status:         EXPERIMENT | VERIFIED (evidence: <path>) | FAILED | PRODUCER-APPROVED (<date, quote>)
```

## Stop conditions
- Two iterations without a measurable improvement: stop, re-open step 5 with a different option.
- A fix needs money, a login, a download or a new licence: stop and ask the producer.
- A QC category is below 8/10: the work is not approvable (see `visual-quality-control`).

## Words to avoid in reports
"Looks great", "should work", "fixed" without a before/after number. Write
"lip sync scored 1/10 (Gemini r1) -> 6/10 (r2); still below the 8 bar".
