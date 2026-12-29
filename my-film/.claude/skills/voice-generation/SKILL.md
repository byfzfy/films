---
name: voice-generation
description: "Use when generating dialogue or narration audio for a film - running kokoro_cast.py (Kokoro voice blends from VOICE_LIBRARY.json) or chatterbox_cast.py (emotional takes from original reference clips), producing multiple takes per line and selecting the best take by WER then perceptual review. Covers allowed and rejected engines and licences. For how a line should be performed use emotional-voice-direction."
---

# Voice generation

> **Studio system since 2026-12-22 (CLAUDE.md section 21).** The narrator is our own designed voice: `python -X utf8 studio/voice/narrate.py <film>`. Record the whole story in one take (it won 4 of 4 blind rounds), then cut it. Guide: `studio/voice/README.md`.

## Allowed engines (licences checked)
| engine | licence | where | use |
|---|---|---|---|
| Kokoro-82M (onnx) | Apache-2.0 | `tools/piper/venv` + `tools/kokoro` | drafts and backup, fast, CPU |
| Chatterbox TTS | MIT (Perth watermark) | `D:/studio/venvs/tts` (torch cu128) | backup for emotional takes, GPU |
**Rejected**: F5-TTS pretrained weights (cc-by-nc-4.0), Piper NC voices (ryan, hfc_*), Windows SAPI,
blip voices. **Never clone a real person** - the fan-made creators' real voices are off limits.
Chatterbox identity comes only from our own Kokoro reference clips `D:/studio/voice/ref/<who>.wav`.

## Input: lines.json
`[{"id": "sc3-eggchan-07", "who": "eggchan", "text": "It's... moving.", "emotion": "fear"}]`
`who`: wemmbu, eggchan, halastair, spoke, null, clownpierce, narrator (keys of `VOICE_LIBRARY.json`).
`emotion`: calm, sad, whisper, relief, happy, determined, fear, urgent, anger.

## Generate takes
```
# Kokoro: 3 takes per line (speed + blend jitter), 24 kHz, CPU
tools/piper/venv/Scripts/python studio/tools/kokoro_cast.py studio/<film>/lines.json D:/studio/voice/<film>/kokoro --takes 3
# Chatterbox: 2 takes per line, GPU - run preflight first, nothing else on the GPU
D:/studio/venvs/audio/Scripts/python -I .claude/skills/resource-management/preflight.py --job tts
D:/studio/venvs/tts/Scripts/python studio/tools/chatterbox_cast.py studio/<film>/lines.json D:/studio/voice/<film>/cbx --takes 2
```
Files: `<out_dir>/<id>_t<k>.wav`. Chatterbox also writes `takes.json` with timing and VRAM stats.

## Take selection (in this order)
1. **Intelligibility gate - WER <= 0.1** (System B):
   build `check.json` = `{"<id>_t1": "text", "<id>_t2": "text", ...}` then
   `D:/studio/venvs/audio/Scripts/python -I studio/tools/speech_check.py --batch check.json --dir D:/studio/voice/<film>/kokoro --json studio/reviews/<film>-asr.json`
   Verdict PASS = WER <= 0.1 and no missing words. Reject leading silence > 0.6 s / trailing > 0.8 s (or trim).
2. **Technical gate** (System A) on survivors: `audio_report.py <take.wav>` - no clipping runs, no abrupt cuts.
3. **Naturalness** (System C) among the PASS takes:
   `node studio/tools/gemini_review.mjs audio D:/studio/voice/<film>/kokoro/<id>_t2.wav --script line.txt --out studio/reviews/<id>-voice.md`
   Pick the take Gemini rates most natural and on-emotion. Ignore Gemini's timestamps (1-2.5 s early in the canary).
4. Copy the winner to `public/voice/<id>.wav` (resample to 48 kHz at mix time).
5. Log choice + WER + Gemini note in the decision record.

## Known results and gotchas (2026-12-13)
- 36 Kokoro takes: 30 PASS. Failures were names and urgency, not audio quality.
- Invented names need hotwords (speech_check.py has them) and pronunciation respellings in
  `VOICE_LIBRARY.json` (`pronunciation` map, applied by kokoro_cast.py).
- Urgent lines: `Wemmbu... run!` not `Wemmbu run!` (heard as "Wemmbus run").
- Whisper runs on CPU int8 (CUDA build lacks cublas64_12.dll) - fine for dialogue.
- Kokoro has no emotion knob: emotion = pace + punctuation (see `emotional-voice-direction`).

## Never
- Pitch-shift or echo the shadow character's voice (producer rule).
- Mark a voice approved without the WER file and a listening note as evidence.
