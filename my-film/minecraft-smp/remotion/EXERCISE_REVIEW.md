# Editing exercises: review (2026-12-20)

Renders: `D:/studio/renders/mc/` — MC-Ex1-Footstep-A.mp4, MC-Ex1-Footstep-B.mp4, MC-Ex2-Betrayal.mp4, MC-Ex3-Chase.mp4, MC-Ex4-Army.mp4, MC-Ex5-Dawn.mp4, MC-Practice-Reel-master.mp4 (103.8 s).
Everything is original: code-drawn blocks and characters (no Mojang textures or skins), synthesised SFX and score (`tools/make_sfx.py`, `tools/make_score.py`), Kokoro voices (`tools/make_voice.py`).
Review method: stills and a 3-second contact sheet of the real render were inspected by eye (by Claude, from images), ffmpeg blackdetect/freezedetect, `audio_review.py` and ebur128. **Nobody has listened to it yet.** Audio judgements below are measurements, not listening.

Reel loudness after mastering: **-13.8 LUFS integrated, true peak -1.2 dBTP** (raw Remotion mix was -15.3 LUFS with a +0.2 dBFS peak: always master the export).

| Exercise | Worked | Failed / fixed | Next improvement |
|---|---|---|---|
| A. Missing footstep (24 s) | The rule is taught by repetition from one locked angle. The guard's red visor reads through the bars. The reverse-angle hallway is readable. The cut to black before the turn lands. | First stills: dust motes were huge white squares, the corridor was too dark to see the guard, and the hand insert framed empty bars. Fixed: smaller motes, a hanging lantern as a story light, and the insert re-aimed with hand math (`handPos`). | The shot 3 door hold frames mostly wall: centre the lock and let the door slide out of frame. |
| B. Betrayal (20 s) | The reverse angle shows the signal and the guard's visor lighting up before the hero knows (suspense). The close-up face swap, from smile to angry brow and flat mouth, reads clearly. The music hard-cuts on the visor frame. | Two caption tracks overlapped ("YOU ACTUA/TRUST"). Fixed: the last word lingers only 8 frames. The face close-up was too tight; widened. | Character heads look grey and flat in side light. Add a rim light, and show the banner key clearly in shot 1 (it's hidden by the arms). |
| C. Chase (18 s) | The low tracking shot ahead of the runner, with the visors behind him, is the strongest frame of the reel. The red alarm light pulse sells urgency. | The side track first cropped the hero to his torso, and the gate shot had a guard filling the lens. Fixed: wider fov, and a high angle on the gate. | The mix is loud (-10.7 LUFS on the clip: alarm + steps + heartbeat). Thin the steps and drop the alarm under the dialogue. The slide under the gate needs a dust burst. |
| D. Army reveal (20 s) | Hide, then reveal works now: the low camera sees only sky and the ridge, and the crane shows rows of glowing visors, banners and the fortress against the sunset. The map's borders draw on, with a route. | The first version showed the army over the ridge (reveal spoiled). Fixed: a raised crest. The title was cropped. Fixed: scale 0.42, and the smoke moved behind the letters. | There's a ~10-frame dark gap at the title cut before the letters arrive: start the letter drop 6 frames earlier. Light the title from the front-side so the blocks read. |
| E. Dawn ending (20 s) | The over-the-shoulder shot with the banner key in hand, the sun beside the far prison and a soft DOF background is the best composition. The telephoto cut to the warden silhouette works as the cliffhanger. | The first framing missed the hero (out of frame). Fixed by geometry. | The warden is a dark silhouette. Add a single glowing detail (gold chest glint) so viewers on a phone see "someone" at once. |

## A/B result for exercise A (measured, needs a human listen)
- A (no score): steps-only bed at -19.7 dB mean (12.0-14.7 s), then -32.6 dB on the missing beat. A 13 dB drop.
- B (pulse that stops 4 frames before the missing step): bed at -17.7 dB, then the same -32.6 dB. **A 15 dB drop, so B gives the bigger contrast into the silence.** Both have the same quiet gap at 14.84-16.26 s (audio_review).
- Provisional pick: **B**, because the stop of the pulse marks the missing beat even for viewers who didn't count the steps. Confirm on phone speakers with a person who hasn't seen it ("what changed?"), as the vault lab asks.

## Reusable pieces (minecraft-smp/remotion/lib)
textures.ts (procedural 16x16 blocks, faces), world.ts (voxel builder, terrain, `top()`), Voxels.tsx (instanced, reveal build-up), Blocky.tsx (original rig: walk/run/idle poses, `handPos`, CAST), fx3d.tsx (Torch, LightShaft, Dust, Smoke, Explosion, Searchlight), MCPost.tsx (bloom, DOF from depth, lift/gamma/gain grade, split tone, grades), cameras.ts (orbitReveal, craneUp, pushIn, lowTrack, handheld, locked), overlay.tsx (word captions, TopLine, Letterbox, transitions flash/blockwipe/iris/whip, VoxelTitle, KingdomMap), sound.tsx (CueList, MusicBed with auto-duck and hard cut), stage.tsx (Stage, Sky, sets: prison, corridor, valley, dawn hill).
Tools: make_sfx.py, make_score.py, make_voice.py, captions.py (verified: word JSON from the voice lines), duck.py (verified: -13.9 LUFS / -1.5 dBTP on a test mix).

Note: Explosion and Searchlight are written and type-checked but not yet used in any render.
