# Quality Standards

A piece of work is "done" only when every gate below has **measured evidence** (a report file). No invented scores, and no "approved" without the producer.

## Video gate (`studio/tools/video_report.py`)
- Resolution and fps exactly as briefed: 1920x1080@30 for final, 1280x720@30 for drafts.
- No black segment longer than 0.5 s unless it is a deliberate fade.
- No frozen segment longer than 1.0 s unless it is a deliberate hold, and then it still needs breathing or blinks.
- No duplicate-frame runs longer than 3 frames.
- Optical flow is not zero for more than 1 s in any shot.
- Contact sheet viewed by eye: faces lit, framing on the eyes, no clipped heads, no stray geometry.

## Audio gate (`studio/tools/audio_report.py`)

| Measure | YouTube master | Scene excerpt |
|---|---|---|
| Integrated loudness | -14 ±1 LUFS | -16 ±1 LUFS |
| True peak | ≤ -1.0 dBTP | ≤ -1.0 dBTP |

- No clipping runs, no unintended silence over 1 s, and no abrupt cuts (> 30 dB drop) inside dialogue.
- Dialogue sits on top: music ducked about 8 dB under speech.
- 48 kHz delivery.

## Speech gate (`studio/tools/speech_check.py`)
- Every line: Whisper word error rate is 0 against the script, after allowing for normalised contractions.
- No repeated or missing words, and leading and trailing silence under 0.3 s once trimmed.
- Names must be heard correctly. Use hotwords; a pause after a name in urgent lines.

## Perceptual gate (Gemini through `studio/tools/gemini_review.mjs`, short prompts)
- Gemini scores are **one opinion, not truth**. Gemini timestamps are 1–2.5 s early, so use it for perception only.
- Targets before the producer sees a cut:

  | Measure | Target |
  |---|---|
  | Voice naturalness | ≥ 7/10 |
  | Voice emotion | ≥ 7/10 |
  | Characters clearly distinct | yes |
  | Mix balance | ≥ 6/10 |

- Each review is saved to `studio/reviews/` and logged in `REVIEW_HISTORY.md`.

## Licence gate
- Every engine, model and asset is listed in `ASSET_MANIFEST.json` with its licence.
- NC licences (for example F5-TTS weights, cc-by-nc) are rejected.
- No downloaded audio, images or video in films. Sound and music are synthesised in code.

## Labelling
- Fan-made content is labelled.
- Synthetic voices are labelled as synthetic performances.
