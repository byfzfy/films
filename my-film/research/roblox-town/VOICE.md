# The voice in "In this town" Shorts

Measured on 26 December 2026 in the director's Chrome with `voice.js` (the sound that plays, nothing stored). **Nobody heard anything:** Claude cannot hear, and Gemini answered that it cannot play a YouTube link. Music and effects under the voice are part of the measurement, so take the numbers as rough.

| Short | Part | Middle pitch | Low to high (10 to 90 %) | Words a second (captions) |
|---|---|---|---|---|
| Paint (11M) | 0 to 18 s | 242 Hz | 123 to 364 | 4.3 |
| Paint | 45 to 63 s | 239 Hz | 121 to 364 | 5.2 |
| Forget at 12 (2.9M) | 0 to 20 s | 281 Hz | 140 to 364 | 4.4 |
| Forget at 12 | 25 to 43 s | 239 Hz | 113 to 372 | 5.2 |
| Unfinished sentence (637K) | 0 to 17 s | 286 Hz | 142 to 421 | 3.0 (the pauses are the joke) |
| Unfinished sentence | 30 to 48 s | 286 Hz | 121 to 421 | 3.7 |
| **Our narrator** (What If films) | 2 takes of 30 s | **125 Hz** | 103 to 156 | 3.3 |

## What it means
- The storyteller sounds young or is pitched up, and jumps far up and down. Ours is a calm grown man. For this kind of Short he is the wrong person.
- It is fast. A line is over before you can swipe. The one slow Short is slow because its rule is about unfinished sentences.
- Whether they use a computer voice, a real person or a pitch effect: **not known**.

## What we do
- Own storytellers in `studio/series/town/voices.json`, designed from words. Nobody is copied.
- Aim: middle pitch 220 to 290 Hz, 4 to 5 words a second, wide melody.
- Measure ours with `python -X utf8 studio/tools/voice_measure.py <file> <number of words>`.
