---
name: audio-understanding
description: "Use when you need to know what is actually in an audio file or a film's soundtrack - loudness, peaks, clipping, silences, noise floor, abrupt cuts (audio_report.py), spoken words, WER and word timings (speech_check.py), and perceptual judgement (gemini_review.mjs audio). Explains which system to trust for what, so audio claims are measured, not guessed."
---

# Audio understanding: three systems, three jobs

| system | tool | trust it for | do not trust it for |
|---|---|---|---|
| A technical | `studio/tools/audio_report.py` | loudness (EBU R128), true peak, clipping runs, silence >= 1 s, noise floor, dynamic range, abrupt cuts, band energy | whether it sounds good |
| B speech | `studio/tools/speech_check.py` (faster-whisper small.en, CPU int8, hotwords) | words heard, WER vs script, missing/extra/repeated words, word timings, gaps | pronunciation detail (preliminary only), emotion |
| C perceptual | `studio/tools/gemini_review.mjs audio` (Antigravity CLI, producer's login) | naturalness, emotion, speaker sex/character, mix balance opinion | **timestamps** (canary: 1-2.5 s early), exact numbers |
Rule: timing from B (or librosa), levels from A, taste from C. If C fails, never invent its review.

## Commands
```
PY=D:/studio/venvs/audio/Scripts/python
# A: technical report (target defaults -14 LUFS, -1 dBTP)
$PY -I studio/tools/audio_report.py out/<film>.mp4 --json studio/reviews/<film>-audio.json
$PY -I studio/tools/audio_report.py out/<film>.mp4 --target-lufs -16 --tp -1
# B: one line vs script / a batch / word timings
$PY -I studio/tools/speech_check.py public/voice/x.wav --expect "The line as written."
$PY -I studio/tools/speech_check.py --batch lines_check.json --dir public/voice --json studio/reviews/asr.json
$PY -I studio/tools/speech_check.py public/voice/x.wav --words studio/<film>/x.words.json
# C: perceptual
node studio/tools/gemini_review.mjs audio out/<film>.mp4 --script studio/<film>/script.txt --out studio/reviews/<film>-audio-gemini.md
```
`--batch` file format: `{"file-id": "expected text", ...}`, files at `<dir>/<file-id>.wav`.

## Reading the results
- Integrated loudness: final master -14 to -16 LUFS. True peak <= -1 dBTP (masters from
  `scripts/yt-export.mjs` target -1.5 dBTP; AGAIN re-export measured -14.1 LUFS / -1.1 dBTP).
  Old exports measured +0.5 to +0.8 dBTP - over 0 means clipping after encoding.
- Clipping runs: any run of consecutive full-scale samples is a defect; fix at the source stem.
- Silence >= 1 s inside a film: intentional only if the shot calls for it; otherwise fill with ambience.
- Abrupt cuts: a step change in level at an edit - add 5-20 ms fades (`afade`) or crossfades.
- Noise floor above -60 dBFS in dialogue stems: synthetic voices should be near silent between words.
- WER > 0.1: regenerate or rewrite the line (see `voice-generation`). Low-confidence words are hints, not verdicts.

## Typical investigations
- "Is the dialogue audible over the music?" -> A band energy + C mix opinion; then check ducking (`professional-sound-design`).
- "Is the line said correctly?" -> B with `--expect`; listen yourself to the flagged words.
- "Where exactly does the line start?" -> B `--words` (first word start). Never Gemini.
- "Does it sound natural?" -> C, plus your own listen.

## Evidence format for reports
`audio_report: -14.1 LUFS, -1.1 dBTP, 0 clipping runs, silences: none (studio/reviews/again-audio.json)`.
Always cite the JSON/MD path.

## Receipt-checked Gemini audio (2026-12-13)
- Use `node studio/tools/audio_review.mjs <file> --brief "..." --out studio/reviews/x.md [--model gemini-4-neon-medium]`. It runs a preflight (ffprobe), stages a fresh MP3 outside OneDrive, and runs a receipt test: Gemini must report a duration within 30% of the true one. Only after that does the review run. Exit 2 means not received, and no review is written.
- On 2026-12-13 (evening), agy 1.5.30 returned CANNOT_HEAR for every file on every Gemini 4 model, even the canary that worked that morning. When that happens, build a manual listening package (`out/review/listening_package/` with a README of hit points and questions) and ask the human.
- Phone-speaker test: `pan=mono, highpass 300 Hz x2, lowpass 9 kHz` and ebur128; also measure 150-600 Hz loudness to judge how the bassline reads on a phone.
