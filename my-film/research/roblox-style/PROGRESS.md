# Roblox Style: progress (read this first after an interruption)

Brief word for word: `BRIEF.md`. Both ZIP files: `packages/`. ZIP A unpacked: `D:/studio/ref/zipA`. Never upload, never pay, never delete, nothing invented.

## Decisions (2026-12-23)
- Main engine: **Blender**, new folder `studio/blender/blocky/`. Built on `base/film.py`, because it already has walking with fixed feet, probe, plan.json, wide pictures and the camera system. The drawn people are replaced by real block people.
- Second engine: the Three.js code of ZIP A, for crowds and big places, drawing the same shots and the same people. Chosen for a whole film, never for one scene.
- Do not edit `cinema.py`, `motion.py`, `storykit.py`, `toon25.py`, `mommy/*`: finished films depend on them.
- The animation type is saved in the film folder (`src/films/<film>/style.json`, `{"style": "blocky"}`) and in the website's own record. Missing = Normal. The step "scenes" fails when the engine does not fit the type.
- Channel rules win over the packages: 60 pictures a second, Shorts up to 180 s (director, 2026-12-23), own voice, no music in stories.
- Sounds: only the 10 `extra-sounds` (CC0, credits in the package). The 18 pack sounds have no usable licence: not used. The ten are only allowed: on 2026-12-23 they are neither in `studio/sound/manifest.json` nor in any film.
- **Changed by the director on 2026-12-23 (see GUIDE-KREELUX.md):** Roblox Style must look clearly like Roblox. Body = the Blocky rig of the Roblox Starter Rigs (Softy and Paribes, commercial use allowed, sharing prohibited; kept in D:/studio/assets/starter-rigs, never in the project). Skies from Poly Haven (CC0). Sketchfab only with the director's own account, not needed yet. Faces, clothes and hair stay our own drawings; no logo, no catalogue items, not the pack's HD faces. The Three.js engine still has the old look, so it is not used for Roblox Style films until it matches. Replaces: "No Roblox rigs, faces, clothes or logo. Everything is drawn by our own code."

## State
| Part | State |
|---|---|
| Both packages read | done |
| Test scene through the whole line | done, tall and wide (see "Classic body") |

## Three.js engine
Second engine of the Roblox Style, works (2026-12-23). Guide to story.json: `studio/blocky3/README.txt`.
- Tool: `node studio/blocky3/build.mjs <film> check | still 0.5 2 | strip 1.2 8 | render | same 1.2`. "check" explains mistakes in story.json, measures feet, hands and camera and writes film.json and camera.json like our other films. It has its own small Remotion project (`studio/blocky3/entry.tsx`), so a fault in another film cannot stop it.
- Code: `src/blocky/` (plan, act, people, crowd, sets, ground, looks, fx, engine, Blocky.tsx). Every picture is worked out from its time alone, half ticks too. Same look words, poses, feelings and mouth shapes as `studio/blender/blocky`: `studio/blocky3/acting.py` copies the numbers from there into `acting.json`; run it again when they change.
- Has: 3 sets (classroom, street, arena), 6 lights, 16 hair styles, 6 hats, 10 camera moves, crowds up to 600, rain, snow, embers, dust, confetti, sparks, captions from `src/studio/Captions.tsx`.
- Tests: `src/films/blocky3-test` (1080x1920) and `blocky3-test-wide` (1920x1080), 4.63 s, 60 fps, in Root as `Blocky3-Test`. Pictures and videos: `D:/studio/web-data/blocky3`.
- Speed (RTX 5060, nothing else rendering, 2 tabs, 60 fps): 0.089 s a frame upright, 0.088 s wide, about 5.3 s for one second of film (0.07 s a frame without start-up). While Blender films rendered beside it: 0.45 s a frame.
- Measured: planted feet of the main cast move 0.0 mm a frame when walking, 2.4 mm at most when running (crowds are not measured). A frame drawn alone and in a series with 2 tabs is almost equal: 0 to 2,760 of 2 million pixels differ, biggest difference 8 of 255, cause not found, not visible.
- A real voice file (blockytest) was tried too: cut on the spoken word and mouth shapes fit. film.json also has the footfalls of walking and running, for the sound.
- From the package only ideas were taken (hidden WebGL picture copied to a canvas, one chain of passes, steady noise, copied crowd parts, cuts on words). No code, people, sets or sounds: there is no licence text for its code, only for some sounds and the Poppins font.
- Limits: no sound yet and the two test films have no voice file, so word times are estimated there. The last caption of a line stays about 8 ticks, also over a cut (that is how `Captions.tsx` works). No props to hold, only 3 sets. Hands can go through glasses or a sleeve in poses like facepalm. Soft bodies and cloth do not exist.

## Research and story skills
Done on 2026-12-23 (brief, parts 6, 7, 8, 21 and seven skills of part 22; all 13 rewritten for the classic look later that day).
- **Report:** `research/roblox-style/COMPETITORS.md`. Eight block channels with public numbers of 2026-12-23, 13 films looked at in pictures (no sound heard), five pairs of strong and weak films, what other creators teach, risks, what is not known.
- **List for the website:** `studio/knowledge/competitors.json` has seven new channels in the group "Blocky stories" (sensblox, oddlyblox, kip-stories, noobified, blocko, koozo, azureblox) and `"style": "blocky"` on them and on Sorry About The Ending. Nothing old was changed. Copy from before: `D:/studio/backups/roblox-2026-12-23/competitors.json`. `studio/web/test/refs.mjs`: 36 good, 0 bad.
- **Skills** (in `.claude/skills/` and the same in `.agents/skills/`): blocky-story-production, blocky-storytelling, blocky-audience-retention, blocky-competitor-research, blocky-character-design, blocky-cinematography, blocky-quality-control. Names of functions, poses, clothes and files were compared with the code.
- **Nothing in them is proven with viewers.** No Roblox Style film is published; each skill says so.

Open, for whoever works on the website:
1. `rivals.mjs` puts all channels into one list of 24 breakouts; 11 of them are block films now (3 of Sorry About The Ending were there before). The page and the daily ideas should separate by `style`.
2. `market.mjs` follows every channel of the list by itself: seven more channels are read each day.
3. Done on 2026-12-23: all 13 blocky skills have the headings the website reads ("How we do it", "Examples from our films", "Sources", "Proven", "Experimental") and describe the classic body. The marks "CHECK AFTER ENGINE" were all answered on the same day (18:35). Copy from before: `D:/studio/backups/robloxlook-2026-12-23/`.
4. Length of Shorts is settled by the newer decision above: the skills say 180 s at most, best 25 to 50 s.

## Engine (Blender, measured 2026-12-23)
Files: `studio/blender/blocky/` engine.py, people.py, acts.py (poses, hands, jump, gestures), fx.py (10 effects), sheets.py (sheets and rig check). Test films: blockytest (tall, street), blockywide (16:9, hallway), blockydrive (taxi, scooter, two places from the side).

| Render, 60 pictures a second, nothing else drawing | Pictures | Blender time | Per second |
|---|---|---|---|
| blockytest 1080x1920, first run | 558 | 377 s | 1.48 (0.68 s each) |
| blockytest 1080x1920, second run | 558 | 273 s | 2.05 (0.49 s each) |
| blockywide 1920x1080 | 558 | about 297 s | 1.88 (0.53 s each) |
| blockytest preview 540x960, 30 fps (small stand-in yard, not the street) | 279 | 36 s | 7.7 |

- Same film, same settings: the two tall runs differ by 28%, cause unknown. Plan with the slow number: 60 s of video = 3600 pictures = about 30 to 41 minutes, for scenes with one or two people. Crowds and big places are not measured.
- blockytest went through data, probe, cuts, scene audit, 60 fps render, mix, captions and qc. Whole last run 299 s. qc: 558 of 558 pictures, no doubled ones, -14.0 LUFS; its only FAIL is "length" (9.3 s, it is a test).
- blockywide and blockydrive: pictures and checks only, no captions, sound or qc. blockywide was drawn before the last engine edits; its checks were repeated after them.
- Sound was measured by programs. Nobody listened to it.
- Floor height (pavement, rug) is measured by the engine, so feet and things stand on it. `track("cab", ...)` follows a vehicle.
- A film without speech needs `LENGTH = seconds` in shots.py.

### Classic body (the default since 2026-12-23)
Files: `classic.py` (body from the rig, which is only read from outside the project), `stage.py` (sky, light on people), `README.md` starts with this body. The three older test films keep the old body with `BODY = "toon"`.

| Render, 60 pictures a second, 3 Blender programs | Pictures | Blender time | Per second |
|---|---|---|---|
| blockyclassic 1080x1920, street, 2 people | 688 | 329 s | 2.09 |
| blockyclassicw 1920x1080, living room, 3 people (other programs used the card for a part of the time) | 616 | 403 s | 1.53 |

- Both went through data, probe, cuts, scene audit, mix, 60 fps render, captions and qc; the only FAIL is "length" (tests of 11.5 s and 10.3 s). Whole runs: 363 s and 434 s. No "missing shadows", also not in a still with 12 people.
- Repaired in the kit on the way: sitting down (feet stay), a box in the lap (`sithold`), small things in one hand (they were inside the hand; `"up"` keeps a cup upright), endless loop when two people look at each other, `probe` now sees arms and people in front of a face.
- **Changed after the style was opened (18:25):** `engine.py` and `classic.py`, last at 18:35: small things in one hand sit at the end of the arm, the word `"up"`, and the new face check in `probe`. Repeated after it: data, probe and audit of both classic films, stills of the small things. The two finished videos are from before this; a normal start draws them again, `--kept` does not.
- After the last repair 20 stills of the old body were compared with the ones from before: no difference beyond the noise of two equal runs.
- `src/films/mommy/CastFilm.tsx` puts captions below a wide picture, and qc does not notice. Wide films place `src/studio/Captions` like `src/films/blockyclassicw/BlockyClassicW.tsx`.
- Weak: `facepalm` ends .30 m early, `upB`, `flop`, `sprawl` hands short, lying poses look like sitting, half covered faces are not reported, a phone shows its edge and not its screen, people at `SIZE` 1 do not fit the school chairs. In the bedroom the feet have almost no contact shadow.

### Old body
Weak: "armscrossed" looks like clasped hands. "facepalm" on a child pushes the elbow into the head. Wide bodies cannot reach "hips" and "kneel" exactly (11 cm off). Closed cars hide who sits inside (dark glass). Dark skin at dusk from the side is hard to read without an extra lamp. Rig check: 126 poses on 6 builds, 5 findings, all in these poses.

## 2026-12-23, 18:25: OPEN
- `ready.json` written. Tall test `blockyclassic` (688 pictures) and wide test `blockyclassicw` (616 pictures, 1.53 a second) went through the whole line; frames and strips looked at by the main session. Normal tall and wide drawn as stills in the same check.
- `limits.mjs`: the style closes itself when the Roblox body file is missing. Classroom board is empty by default. New button picture.
- Not proved: nobody listened to the sound; no full Generate in Roblox Style has been finished yet; Roblox's own rules for monetised videos could not be read.
