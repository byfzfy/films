# Music upload for Stickman: what works (2026-12-24)

**A whole real production with a song went through every step up to "ready for your approval":** "The Last Pull-Up", 21.8 s, 15 scenes, Opus 5.6, three rounds of repairs, 90 minutes including 16 minutes of standstill (faults below). It is a private test film (`zzsongreal`), not on the website.

Measured in the finished preview (`music_verify.py`, a program; nobody listened):
| What | Result |
|---|---|
| Song in the video | 18 of 18 places found, 3 ms late |
| Cuts on a beat | 14 of 14 (by chance it would be 25 %) |
| Turn of the story on the drop | 15 ms beside it |
| Song under the voice | the voice is 10.3 dB louder |
| Loop at the end | 15 ms beside the bar |

The song was a made-up **test signal**, not real music. The first real song is in "You Lost Your 100-Day Streak": 30 of 30 cuts found lie on a beat, the turn is 7 ms from the drop, the voice is 14.9 dB louder than the song. Preview finished 06:18, waits for approval.

Faults this test found, all repaired: production stood still after the first repair of several helpers; the sound check stopped when a sentence begins before the film; a message blamed Gemini wrongly; `compare` did not run.

Not proven: how it sounds to a person; the rights of any song that is uploaded; upload on a real iPhone. Gemini did not watch the video (no credits), so there is no review from outside.
