# Review and fixes: auto12252, "Everyone Picked Him Last. Until Today."

2026-12-26. Score of the review: **7 of 10**, given before these fixes. Nobody has scored the film again.

**Who looked:** the critic saw pictures of the preview video. I (Claude) looked at pictures of the scenes, before and after. Gemini was away, so this is no Gemini review. Nobody has listened to the music, the voice or the effects; levels and beats are only measured.

## Third round: the film was not the fault, the word check is unsteady

The same finished video file was checked three times on 2026-12-26 (jobs 762, 764, 766 of the website). Only the word check changed its answer:

| Job | Result | What the recogniser wrote |
|---|---|---|
| 762 | 24 of 31, failed | "young man i wanna believe in you" added |
| 764 | 25 of 31, failed | "my best my best my best" instead of "again" |
| 766 | **31 of 31, everything passed** | "my my my my my my", not counted as it lies between the lines |

- **Most likely cause:** the song has singing in it, and the recogniser guesses there, differently every time. This is read from the logs and the code. It is not proven, and `qc.py` may have been changed between the first and the second check.
- **Tried and taken back:** "Again." louder. The limiter then had to press 10.8 dB instead of 7.7 and the film got quieter (-15.4 LUFS). The sound is exactly the old one again (same fingerprint 04e6e3a97d99).
- **Not touched:** the check itself, because it counts for all films. It can still fail by chance. A repair would be to let it recognise without random guesses (`temperature=0` in `studio/tools/speech_check.py`). This is written down as a task.
- **Looked at again in the finished video:** all five weak moments, all six arm scenes, the first 1.2 s, the taps, the pointing arm, the pass. The repairs are really there. No scene was changed in this round, nothing has to be drawn again.
- **The cut check names jumps of place** at 24.3 s and in the running scenes 27 to 30 s, and a camera inside the band at 50 s. The first is a turn of view to the gate, the running scenes skip ahead, the last is the planned move through the cloth. Left.
- **Not as the person asked:** 59.77 s and 3,586 pictures instead of exactly 60 s and 3,600. It was set on purpose to stay under a minute, because of the note in `shots.py` about claims on the song.

## Second round, after the final check failed (its guess about the crowds was wrong, see above)

The check "every word heard through the music" said 27 of 31. Read closely: **all 31 script words were recognised**. The recogniser also wrote four words nobody says ("my miss my miss"), and the check counts extra words like lost ones.

- **Where they come from is not known.** The report gives no second, and the tool that lists the times needs an approval that was not there. Possible: the recorded crowds (real people talking), voices in the song, or a mistake of the recogniser.
- **Changed:** six crowd recordings in `sound.json` lose their high tones (now cut at 1400 to 1800 Hz), so that speech in them is less clear. Mixed again: -15.2 LUFS, peak -1.6 dB, voice 12.5 dB over everything else.
- **Not proven:** the check has not run on the new sound. It can fail again.
- **Not touched:** the song, the check and its limit. If it fails again, the honest repair is in `studio/editor/qc.py`: report extra words separately from lost ones. That is a decision for the person, because it changes a check for all films.

Looked at the finished full-quality film again. The six arm scenes are right there. Two more things repaired:
- 48.7 s: PICKED ANYBODY stood on Purple's eyes for a moment. It ends at the cut now.
- 51.5 to 53 s: the near hand is a fist under the wrist, the far hand ties on top. The band is never covered any more. Cuts before and after looked at: fine.

The scene `tie` has been drawn again since then and is in the finished video.

## The five weak moments: all repaired

| Time | What the review said | What is different now | Still not perfect |
|---|---|---|---|
| 44.5 s | After the winning basket the picture is empty | Starts on Gold's face, he laughs, then the camera pulls back and both arms go up. Warm light on the crowd | The crowd is still grey, Purple comes only at 45.8 s |
| 51.6 s | Hands and band are a puzzle | Both children in the picture, the band goes on, is pulled tight, they look at each other | The fingers do not really pinch two ends |
| 57.3 s | Unclear time, the gift of the ball does not read | Jerseys stay on from 55.1 s, the ball travels low and ends between Gold's hands | At the loop the jerseys disappear and the ball is a little smaller |
| 15.75 s | The jersey moves by itself | It hangs from Purple's fist until the throw, the arm stays out in the next scene | Violet cloth on a violet person |
| 48.75 s | WHY ME? looks like Purple's words | Gold's words are gold, WHY ME? is below Purple's chin | Only Purple is in the picture while Gold's words are heard |

## The six wrong arms: all repaired

- One cause for Red (3.1, 10, 22.4 and 35.8 s): the skin under thick arms was tied to the chest and pulled the hands into blades. Repaired for the four main people of this film.
- 10 s: Red also has a real gesture now (arms open, "me", hand out).
- 15.7 and 16.6 s: the jersey is held, thrown, and the arm follows it.
- 35.8 s: closed fists, larger swing, more upright.

## Found by myself

- 53.0, 53.7 and 55.1 s: Purple's far hand looked like a lump in front of the hips. It is behind the hip now.
- 44.9 s: my first pull-back was too fast and measured as a jump. It is longer now and has motion blur.
- 59.3 s: the sound of the push was moved to the new push, and the sound was mixed again.

## "Cause, effect and target always stand in one picture"

True in all three places, seen in pictures:
- 5.7 s: Gold's tap and Purple's turning head are in one shot.
- 12.2 s: Purple's arm with the band, the empty air and Gold are together in the picture, the arm is straight for about 0.7 s.
- 31.5 s: the two taps and Gold's lifted head are in one shot, before "Again".

## Left as it is, and why

- **The loop of the song.** By measurement the film stops 366 ms beside the bar. A clean loop needs 60.13 s; the film stays at 59.77 s so that it is under a minute.
- **11.5 s:** Purple's shoulders turn with the legs for a moment (measured). In the pictures it reads as a calm walk.
- **13.6 s:** the camera changes sides between two scenes. Gold turns to us there, and it can be followed.
- **12.4 s:** the pointing finger is hard to see, the straight arm is clear.
- **Long stretches without words** (4 to 9.5 s, 12.9 to 33.1 s): on purpose, the pictures tell it.

## Measured after the fixes

- Quick check: 0 problems, 92 smaller remarks (mostly jerseys lying on bodies).
- Movement: 0 warnings, 1 remark (11.5 s, see above).
- Music: 49 of 50 cuts on a beat, the turn is 2 ms from the drop, 5 of 5 big moments on a strong place.
- Sound: -15.2 LUFS, peak -1.6 dB.
- Length 59.77 s and all word times are unchanged.

The old values are in `studio/blender/auto12252/parts/was/before-review-fixes.txt`. No full render was started in this step.
