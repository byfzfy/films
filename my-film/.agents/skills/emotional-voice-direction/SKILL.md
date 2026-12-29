---
name: emotional-voice-direction
description: "Use when directing how a line is performed by the synthetic cast - choosing the emotion tag, punctuation, pacing, pauses, Kokoro speed versus Chatterbox exaggeration/cfg, and judging whether a take sells the emotion of the beat. Generation commands live in voice-generation."
---

# Emotional voice direction

## Know the knobs
| engine | what changes emotion | values (from the tools) |
|---|---|---|
| Kokoro (`kokoro_cast.py`) | speed multiplier per emotion + punctuation + blend jitter per take | sad 0.88, whisper 0.85 (and volume x0.55), relief 0.92, determined 0.97, calm 1.0, happy 1.05, anger 1.05, fear 1.08, urgent 1.15 |
| Chatterbox (`chatterbox_cast.py`) | exaggeration, cfg_weight, temperature per emotion | calm (0.45, 0.5, 0.75), sad (0.4, 0.35, 0.7), whisper (0.3, 0.35, 0.7), relief (0.55, 0.45, 0.8), happy (0.75, 0.45, 0.85), determined (0.65, 0.4, 0.8), fear (0.85, 0.35, 0.85), urgent (0.9, 0.3, 0.85), anger (0.95, 0.3, 0.85) |
Higher exaggeration = more intense; lower cfg = slower, more deliberate. Use Chatterbox for peaks
(fear, anger, grief), Kokoro for neutral exposition and narration.

## Writing the line for the performance
- **Pauses**: `...` = ~0.3-0.6 s beat. Use after names, before reveals, inside hesitation ("I... I can't").
- **Energy**: `!` raises energy; more than one `!` does nothing more. Keep caps out (TTS may spell them).
- **Urgency**: short clauses, no commas: "Run. Now. Go!"
- **Sadness**: longer vowels via softer words and commas; fewer hard consonants.
- **Whisper**: emotion `whisper`, 3-8 words, and lower it in the mix rather than boosting it.
- **Questions**: end with `?` - Kokoro raises pitch; check it does not sound like a statement.

## Per-line direction card (put in lines.json notes or the decision record)
```
id: sc3-eggchan-07   beat: discovery -> fear   intensity: 7/10
subtext: she knows she should tell Wemmbu and won't
delivery: breathy, slow start, pause after "It's", rise on "moving"
engine: chatterbox fear (0.85/0.35)   fallback: kokoro fear
```

## Judging a take (listen, then measure)
1. Does the emotion match the beat card? (Gemini naturalness + emotion question; perceptual only.)
2. Is the stressed word the right one? Wrong stress = regenerate with punctuation moved.
3. Intelligibility still WER <= 0.1 (`speech_check.py`) - big exaggeration can slur words.
4. Consistency: same character sounds like the same person across the scene (compare with the previous chosen line).
5. Ask Gemini: `node studio/tools/gemini_review.mjs audio <take.wav> --script line.txt` and in
   the brief name the intended emotion; reject takes it calls flat or robotic.

## Scene-level shape
- Emotional arc rises across the scene; do not play every line at 9/10.
- Contrast: a quiet line right before a shout makes the shout bigger.
- Overlaps/interruptions: cut the first line's tail 2-4 frames early in the edit (`remotion-editing`).

## Rules
- No pitch-down, echo or reverb tricks to make the shadow character scary - direct the performance
  (slow, calm, close) and let visuals/music carry menace.
- Never clone or imitate the real creators' voices; the voice library blends are original.
- Score `voice_acting` and `voice_naturalness` in `visual-quality-control`; both need >= 8 with the Gemini review file as evidence.
