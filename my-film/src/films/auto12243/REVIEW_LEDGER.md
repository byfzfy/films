# Review ledger: auto12243

Two reviews of the same preview (before the repairs):
- independent reviewer (`critic.json`, still pictures only, no sound): **6 of 10**
- Gemini (`D:/studio/auto12243/review/auto12243-1.md`, picture and sound): **5 of 10** overall. Design 7, consistency 4, movement 5, faces 5, body language 5, camera 7, light 7, effects 6, story 6, emotion 4, pace 6, captions 7, voice 4, music and sound 4.

Nobody has scored the repaired film yet. All repairs were judged on pictures; the sound was not heard. Changed files: `studio/blender/auto12243/shots.py` and two moved or added sounds in `sound.json`. Length, words and cut times are the same.

## Second pass, 2026-12-25, after "Checking the final video" failed

Looked at pictures of the finished production video; the sound was not heard. Some times in the lists below are from before the scenes moved: the grip closes at 20.9 s, the offered hand is at 33.2-33.7 s, the last grip starts at 34.5 s.

**Loudness (-11.4 LUFS, allowed -15 to -13): NOT fixed, will fail again.** The mix itself is right (-14.6). `edit.json` has the song at +6 dB on the timeline. `studio/render/render.py` line 231 measures the mix WITHOUT that change (`J["audio"]`) and applies the result to the changed sound (`snd`), so the video comes out about 2.6 dB too loud. Not touched, because the person's song volume may not be changed (who set the +6 is not recorded; only this film has one) and render.py is shared by all films. Two ways out:
1. Repair render.py: measure `snd` too and use the smaller gain, `g = min(-14 - mix, -14 - snd)`. The +6 stays, everything together gets quieter.
2. The person sets the song back to 0 dB on the timeline.

**Every word heard (15 of 17): NOT fixed, will probably fail again.** The only difference is "could've", written down as "could have". That is the same word, counted as two mistakes; `norm()` in `studio/tools/speech_check.py` does not know short forms. The check was not changed. It is still true that the voice is close to the song: 7.7 dB above it in the mix, so only about 1.7 dB with the +6.

**The listener's four points (Gemini, heard the mix without the +6):**

| Second | Point | Done |
|---|---|---|
| 9 | the song jumps in loudly after the loss | Left. Only arrangement C stays muffled until 15 s, and it gives up the strongest drop at the turn (0.79 instead of 1.0), which the person asked for |
| 19, 21 | the song covers the tearing pipe and the catch | Effects 3 to 4 dB louder (creak, breaking metal, catch, grip). The song was not touched |
| 24 | the hard beat goes on until 27 s | Left. All three arrangements keep the strong part here, and the song's level may not be changed |
| 33-35 | clanks, scrapes and a grunt under the closed hands | Belt and leather sounds replaced by soft cloth, the breath at 35.2 s taken out |

**New picture fault, fixed:** in the offer (33.1-34 s) Purple's other hand hung in front of the hip and showed as a lump on the body. It is beside the hip now. Compared before and after, scenes `answer` and `lock` still fit.

**Seen and left:** fingers pass through each other for a moment at 20.9 s; Gold hangs almost still on Blue's last fingers for about 0.7 s (6.0-6.75 s); cut fingertips in the last close-up. The quick check, run before the offer repair, listed 18 problems and 41 smaller remarks, most of them opinions of Gemini about grips and poses; they were not all repaired.

**After the changes:** `data` 0 motion warnings, 3 joint remarks of 1 tick each (turn, pass). `music` 30 of 30 cuts on a beat, turn 0 ms from the drop. Mix -14.6 LUFS, peak -1.6 dB. The scene `offer` has to be drawn again and the video joined again. No render was started.

## Fixed (first pass)

| Second | What the review said | What was done |
|---|---|---|
| 6.0-7.6 | Blue's opened hand grips again after the cut, letting go is not visible (both reviews) | The wide picture starts with one finger holding. It opens, the open hand stays in the air about a third of a second, then he pulls it back |
| 18.9-19.0 | Gold's only holding hand opens for a moment while the pipe breaks | The hand came down later than the pipe. It now goes down with it and stays closed, looked at one by one from 18.9 to 19.1 s |
| 19.8-20.2 | The pipe breaks but Gold does not fall | He drops about 0.7 m, knees up, while Purple lands and reaches after him |
| 20.3-20.7 | The hands only overlap, the grip closes on the cut (both reviews) | The fingers close inside the close-up, the next scene starts with the closed grip. The grip sound was moved there |
| 22.5-24.3 | Arms pressed to the head, no body to be seen, nothing changes (both reviews) | One arm holds, the other is free, background shows between arm and head. Up, one slip down, up again. The slip has its own soft sound |
| 28.8-30.6 | Too many looks, no feeling, Blue cheers without end (both reviews) | One look at the line, shoulders and lids sink, the camera comes closer. Blue cheers once and stands alone |
| 32.4-34.2 | Purple's hand is not an offered hand, both hands are one ball | Open hand, palm up, clear against the sky for about half a second, then Gold's hand is laid in |
| 34.2-36.0 | Fingers in two clumps, arm cuts into the head (both reviews) | One clean wrist grip, his head beside the arm, the whole face in the last picture |

## Left, and why

- **Song under the last words (27-35 s), hard end:** the director's song may not be changed, and its level belongs to the sound step. Still open and probably the biggest weakness left, according to Gemini.
- **Same calm voice for narrator, Gold and Purple:** belongs to the voice step.
- **Memory only about 1.4 s (9.9-11.25 s):** the cuts sit on the song. Longer would push the turn away from the drop.
- **Memory pictures (Gold on the ground, hand near Purple's hip):** an earlier try did not solve it; not touched here.
- **Purple's glowing eyes end at 21 s:** on purpose. The glow fades inside the catch, from 20.8 to 21.1 s, when he has reached Gold.
- **Gold still looks worried at the end:** the last picture has to run into the first one. The brows are softer than before.
- **"OR FIRST PLACE" stays a little long:** caption step. The check also says "or" comes 0.42 s before the voice.
- **Red's arm crosses his head in the jump (8.0 s), Gold's scarf ends (25-27 s), fast climb onto the plate (24.3 s):** small in the picture and not among the big weak places.

## Still not good

- Fingertips are tubes with flat ends. This shows in the last close-up. It sits in the file that draws every scene, so a change means drawing the whole film again.
- For about two pictures while the hands close (20.5 s) fingers pass through each other.
- Thumb and first finger of Blue's open hand look a little stiff (6.8 s).
- In the reach and in the last scene the face sits low, where YouTube puts its text.
- At the cut from the pull to the climb (24.3 s) the camera changes sides and the two swap places. This was a choice of the continuity step, so that both faces show.

## Checks after the last change

- `data`: 31 scenes, 36.0 s, 0 motion warnings, largest foot slip 1.5 mm. 6 joint problems of 1 or 2 ticks, all in scenes not touched here (turn, pass).
- `music`: 30 of 30 cuts on a beat, the turn 1 ms from the drop, the end can loop. Measured, not heard.
- `check --quick`: 4 problems left: the scarf, the song under the words, and two notes about the cut to the climb. Besides those 40 smaller remarks, among them the fingers slipping off the pipe at 13.05 s, which were not touched here.
- `compare`: worked only for the tear scene. For the other scenes it had no older pictures any more; those were judged against the reviewer's sheets and the old preview.
- `limbs`: could not measure the changed scenes, because no new moving preview exists. They were judged on 12 pictures per scene.
- The sound has to be mixed again, because two sounds changed.

## Third pass, 2026-12-25, 06:05: both faults of the final check are fixed

- **Loudness:** `render.py` now also measures the sound after timeline changes and uses the smaller gain. The song stays at +6 dB as it was set. Result -14.1 LUFS, peak -3.8 dBTP. The picture is byte for byte the same.
- **Words:** `qc.py` counts "could've" and "could have" as the same words. 18 of 18.
- **Song proven:** the finished sound was compared with all four songs of the library by a program; only Death Is No More fits, at the planned passages.
- **Upload text** named the old song. Corrected, and from now on it follows a changed song by itself.
- Still open, one listener's opinion (Gemini, 5.83 of 10): the drop covers the metal sounds at 19 and 21 s, and the hard beat goes on from 24 to 27 s.
