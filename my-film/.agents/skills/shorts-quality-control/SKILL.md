---
name: shorts-quality-control
description: "Use after every real render: automated and visual QC of a Short (format, loudness, black/white frames, safe areas, caption timing, drop sync, contact sheet review) and fix loop."
---
# QC checklist

> **Studio system since 2026-12-22 (AGENTS.md section 21).** Run `studio/editor/qc.py`, `studio/tools/retention.py` and a Gemini review (send a copy under about 20 MB). Passing programs is not enough: check crops by eye, then fix and render again. Never claim a review that did not happen.
1. `ffprobe`: 1080x1920, 30 fps, 180 s at most, H.264 yuv420p, AAC.
2. `ffmpeg -af ebur128`: -14 +-1 LUFS, true peak <= -1 dBTP; re-master if not.
3. `blackdetect` and a luminance scan: no black/white frames except the planned 2-4 frame flash.
4. Contact sheet every 60 frames + stills at each cut and at the drop; check: hero visible in the upper 60%, captions legible, nothing in the bottom 22% / right 12%, no clipping through geometry.
5. Sync check: impact SFX frame = drop frame = flash frame (+-1).
6. Read the render time/RAM from the log into PRODUCTION_PIPELINE.md.
7. Fix, re-render only what changed (use `--frames=a-b` for segments when possible), re-run.
