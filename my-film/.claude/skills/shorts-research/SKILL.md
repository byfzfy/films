---
name: shorts-research
description: "Older skill, use video-research instead. Use before writing a Short: free-only channel/trend research (yt-dlp collect.py, swipe.py, web search, own Studio exports), reverse-engineering of reference channels with ffmpeg+librosa+faster-whisper and rea-video as a scaffold, honest evidence labelling."
---

> **Replaced by `video-research`** (2026-12-23). Kept for its details and for old films. Where the two disagree, the new one is right.

# Research (free sources only, CLAUDE.md section 16)
1. Collect: `python -X utf8 -I .claude/skills/video-research/collect.py <channel> ...` -> `D:/studio/research/shorts/*.json`. yt-dlp needs `--js-runtimes node`; HTTP 403 happens, state download gaps in the report. Do not use browser cookies without the director's OK.
2. Select 5 newest + 5 most viewed Shorts per channel (dedupe). Save the selection JSON.
3. Analyse per video: cut detection, loudness (`ffmpeg ebur128`), tempo (librosa in `D:/studio/venvs/audio`), words (faster-whisper small.en, word timestamps), 1 fps contact sheets, caption position/size, hook seconds 0-3, reversal time, ending type (loop or not).
4. rea-video (`D:/studio/venvs/reavideo`, CLI `rea-video`): good for stems/ASR/captions/cuts; its "3D/live-action" verdicts were wrong on flat 2D channels, so never accept them without looking at frames.
5. Label every claim **O** (observed) or **I** (inferred); every number has source + date or "no data". Never publish hex colours as exact (re-encoded 608x1080 sources).
6. Outputs: `research/shorts-system/*.md` (see MASTER_RESEARCH_REPORT.md). Learnings go to the Obsidian vault via `production-learning`.

Look numbers up instead of saying you would need to: order of sources in `production-learning`.
