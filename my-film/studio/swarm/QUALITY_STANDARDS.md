# Quality standards

One standard for every worker. Claude, ChatGPT, Gemini, Antigravity and the local AI go through the same steps, the same engine and the same checks. No provider has an easier door.

## 1. What a program decides (must pass, no exceptions)

| Where | What | Limit |
|---|---|---|
| after every step | the step's own check: `node studio/web/cli.mjs ready <film> <step>` | READY |
| `studio/editor/qc.py` on the finished file | format | 1080x1920 (Short) or 1920x1080, 30 or 60 fps, h264, yuv420p, aac |
| | length | over 15 and up to 180 s for a Short, over 60 and up to 900 s for a long film (the director wants 60 s at most for Shorts) |
| | pictures | all there (1 may differ), none frozen for 4 or more, none black, no flash, no jump outside a cut |
| | 60 fps | at most 2 % doubled pictures in moving places |
| | loudness | -15 to -13 LUFS, true peak at most -0.9 dBTP |
| | sound | no silent hole over 0.35 s before the end |
| | words | every spoken word is compared with the script, captions sit on the words and inside the picture |
| `studio/tools/scene_audit.py` and `inspect.mjs` on every scene | body jumps, joints, sliding feet, things through things, cut-off heads, cuts, camera, light | each finding carries its measured value and its limit |

## 2. What eyes decide

- An independent reviewer (never the maker) looks at the scenes and at the moving arms and legs, picture by picture, and names the five weakest moments.
- Every one of the five is repaired, or left with a reason. Another look compares before and after.
- A repair round that leaves more faults than before is taken back by the studio.
- Pictures only: a reviewer who did not hear the sound writes `"heard": false`.

## 3. What nobody on this PC can decide

- The local vision model (4B and 9B) was right on 7 of 12 test pictures when asked if a picture is good. So it gives **no** scores. It only names things to look at.
- Taste in music, acting of a voice and emotion are not judged locally. The local ears measure words, times, loudness, clipping, pauses, pitch and sync.
- A score that nobody gave stays empty. It is never filled with a guess.

## 4. When a video may be called finished

1. All steps are done and `qc.json` says ok.
2. No open "problem" that a reviewer calls visible.
3. The delivery folder has the video, cover, texts, credits and the honest review ledger.
4. Upload stays the person's button. A video that fails a must-check is never offered for upload.

## 5. Comparing Claude and the local AI

Same request, same engine, same checks. A reviewer who is not told which is which looks at both. Scores are written down as given. The aim is 95 % of the Claude film; if it is less, the report says how much less and why.
