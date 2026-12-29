# Review ledger, auto12242 (2026-12-24)

**Who looked:** Claude alone, on pictures (the whole preview at 2 pictures a second, then strips of single scenes).
Gemini was away, so this is **not a Gemini review**. Nobody listened to the sound and no viewer has seen the film.
The preview video is from before the fixes. The fixes were seen in new strips of the changed scenes, not in a finished video.

**Score: 8 of 10** (before the fixes 7 of 10). One person's own judgement, not a measurement.

## Fixed

| Second | Scene | What was wrong | What was done |
|---|---|---|---|
| 4.0 | d1run | stretched flat hand looked like a pointing finger, DAY 1 was cut in half at the top edge | loose fingers for most of the run, DAY 1 goes before the edge cuts it |
| 6.0 | d1far | almost a still picture (weak place 2) | the camera keeps pulling away, Y lifts the head, then sinks back on the beat |
| 9.5 | d20foot | the leg came into the picture late, the splash was weak | camera runs along from the first picture, big splash on the beat |
| 30.0 to 41 | drop, ground, puddle, side, orbit, shoulder, climb, stride, climb2 | water looked like hard spikes or was missing | own water effect with round drops and thin tongues, small at small steps |
| 39.5 | climb2 | orange trail hid the feet | trail removed, small splashes |
| 41.1 | past | the face of the past self could not be read | the past self is denser, the tired face is readable |
| 47.6 | land | gold specks did not match the first picture | thick golden pieces like those of the breaking 100, they nearly fill the last picture |

## The four measured weak places

1. 4.1 to 22.3 s without a word: **left.** Five days told in pictures, each with its number, a new scene every 0.5 to 2.5 s.
2. 6.5 to 8.1 s almost still: **fixed**, see d1far. It still gets calm at the very end, because Y lies there spent.
3. 23.3 to 42.3 s without a word: **left.** The order asks for a comeback without narration, and the drop is in it.
4. 45.4 to 48.1 s after the last word: **left.** The ridge (45.56 s) and the last landing (about 47.6 s) still tell the story and lead to the first picture.

## Left, still not perfect

- **Day 50 differs from the order:** it asks that Y puts the controller down gently. In the film Y refuses it from the shadow's hand, and in the next picture it lies on the table. Y never holds it. The scene lasts 1.5 s and both hands are busy with phone and shoes.
- d1run, about 5.2 s: for one moment a finger still lies across the face just before the fall.
- The scarf ends sometimes lie over the back of the head while running (shoulder, climb2).
- climb2 is a plain picture from behind with much empty dark, 0.5 s long.
- Small position jumps at the cuts to d50out, drop, lamp and day1 (0.5 to 0.8 m). All sit on a beat and change the angle.

## Checks

- `data`: 0 movement warnings, largest foot slip 12.7 mm.
- `check --quick`: 0 problems, 17 smaller remarks.
- `music`: 39 of 39 cuts on a beat, turn 4 ms from the drop. Measured by a program, not heard.
- The remark that the captions "you" (whisper) and "your" (day1) come late: a still at 22.5 s shows the right words, at 42.5 s "YOUR STREAK" is on screen. Probably a misreading of the program, not proven.
- **Not run:** `cuts.py --probe` and `hook-check.py` (both need a permission this step did not have). `compare` found no older pictures to set beside the new ones, so old and new strips were compared by eye.
- **Still to do after the next render:** look at the finished video once and listen to it.
