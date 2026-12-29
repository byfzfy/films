# Final drawing of `everything`: where the time goes and what makes it faster (2026-12-24)

Nothing is installed. Ready files: `C:/Users/gabri/studio-cache/speedlab/ready/studio/render/`. Lab and test scripts: `C:/Users/gabri/studio-cache/speedlab/`.
All times come from a loaded PC (six agents working), one worker, old and new in turn. Trust the proportions more than the seconds.

## Two steps, one decision
- **Step A, inside your rule:** `stickfast.py`, `shadowguard.py`, `render.py`. Same pictures as today. The data step takes 10 s instead of 201 s, `view` about half the time, other scenes a few percent.
- **Step B, needs your OK:** `tuned.json` switches Vulkan on. **This is the big gain (31 to 43 % less drawing time), but strictly it breaks the rule "within the difference between two runs of the old code":** mean difference 0.13 of 255 where two old runs differ by 0.06, and a few single pixels more. I could not see it, also not at the worst places enlarged three times. Details under change 1.

## Result
| 30 scenes, 3 pictures each, real worker | OpenGL (now) | Vulkan | Vulkan + quicker Python + dark lamps off |
|---|---|---|---|
| sum of seconds per picture, first round | 62.0 | 35.2 | |
| second round | 48.5 | 33.5 | |
| third round | | 32.9 | 30.1 |
| whole run with opening and first pictures | 331 / 251 s | 222 / 204 / 198 s | 120 s |

Drawing takes 31 to 43 % less time with Vulkan, and about 8 % less again with the rest. The step before every render (`film.py ... data`): 201 s before, 10 s after (one run each).

## Where the time goes (32,982 pictures = 58,542 renders, because 8,520 blurred pictures are drawn in 4 parts)
| Part | Worker-seconds for the film | How known |
|---|---|---|
| drawing 24,462 plain pictures | OpenGL 23,000 to 28,800, Vulkan about 15,100 | mean of 20 scenes x number |
| drawing 8,520 blurred pictures | OpenGL 23,600 to 29,600, Vulkan about 15,500 | mean of 9 scenes x number |
| Python placing everything (included above, except `view`) | about 2,300, half of it `view` | every scene of the film measured |
| working out the movement when a worker opens a scene | about 200 per pass over the film | all 156 scenes measured |
| checking the film before drawing (`data`) | 201 | measured once |

One render has a fixed cost of 0.17 to 0.24 s before any sample is drawn.

## The changes
None touches the fingerprint. Pictures already drawn stay valid (740 of 32,982 at 17:57). A real `render.py` run in the lab gave the same folder keys as the live cache.

**1. Vulkan instead of OpenGL** (`render.py`, `tuned.json`: `"backend": {"production": "vulkan"}`)
- Same samples, same settings, other graphics driver path. Only for `production`; previews stay as they are.
- Not bit for bit the same: mean difference 0.13 of 255 (OpenGL to itself 0.06, Vulkan to itself 0.03), SSIM at least 0.997 in 30 scenes. In `tunnel` 0.05 % of the pixels differ by more than 8; single pixels up to 41 in `bus1`. So it is outside the noise of two old runs.
- The two worst scenes next to two old runs: `bus1` largest pixel difference 41, 26, 12 (old against old 8, 6, 7), at most 0.0007 % of the pixels over 8 (old 0). `tunnel` 28, 30, 25 (old 8, 8, 7), 0.056 % over 8 (old 0).
- Looked at by me: `box`, `wetrun`, and `bus1` and `tunnel` whole and enlarged at the worst pixel. No visible difference. The other 26 scenes were only measured.
- The same scenes needed the same coarser shadows on both.
- If a worker crashes, half written pictures are moved away and the rest is drawn with OpenGL. Tried by killing a worker of my own in the middle: the run went on by itself, and a later run finished all 74 pictures.

**2. `stickfast.py`, quicker Python with the same numbers** (new file, started by `render.py` in front of film.py)
- `Actor.foot` asked for the same footstep again and again; now it remembers. Working out the movement of all 156 scenes: 191.5 s before, 5.0 s after.
- `Fx.put`, `Fx.draw`, `Fx.f_halo` with number arrays instead of lists. `view`: 4.16 s a picture before, 2.29 s after.
- Proof: all 156 scenes compared, movement data equal in all, 536 effect meshes in 134 scenes equal byte for byte (points, faces, edges, colours, normals). `film.json`, `camera.json`, `plan.json` equal.
- Only active when `stick_fx.py` and `stick_motion.py` are exactly the tested versions. **If somebody edits one of them, that part switches itself off** and the log says "is another version: the old way stays". `STICK_FAST=0` switches it off by hand.

**3. Lamps with no light do not cast shadows** (`shadowguard.py`)
- Many scenes hold a sun with strength 0 that still cost its shadow maps. It is hidden during the picture and put back. 3 to 7 % per picture in 7 scenes that have one.
- 2 and 3 together on OpenGL (step A as delivered), 10 scenes: like two old runs (mean 0.02 to 0.22, at most 11), when the scenes are drawn in the same order. See "Also seen" for the order.
- 2 and 3 together against Vulkan alone, 90 pictures: mean difference 0.023 of 255, at most 9, SSIM at least 0.9989. That is the noise of Vulkan against itself.

## Estimate for the whole film (drawing only)
- One worker: OpenGL 46,500 to 58,500 s, new 29,600 s, plus about 1,000 s (before) or 200 s (after) extra for `view`.
- Step A alone, OpenGL: 45,000 to 57,000 s, so only about 3 % less drawing, plus 3 minutes less before every render.
- Three workers draw 2.1 times as much as one (BENCHMARK.md, measured with OpenGL). **Before about 6.3 to 8 hours, step A about 6 to 7.7, step A and B about 4 hours.** The 4 hours assume that three Vulkan workers scale like three OpenGL workers, which is not tested. With other programs on the PC it takes longer. Putting the film together (Remotion, ffmpeg) comes on top and is unchanged.

## Not tested: several Vulkan workers at once
Only one Blender was allowed here. One Vulkan worker uses 0.8 GB of graphics memory in the middle and up to 2.5 GB for moments (OpenGL: 2.0 and 2.1). Three such moments together would be about 8.5 GB on a card with 8.15 GB.
Before the big render, with the other Blenders quiet (about 8 minutes):
`python -X utf8 C:/Users/gabri/studio-cache/speedlab/try3.py 3:opengl 3:vulkan 4:vulkan`
Tried with one worker and two scenes: it works. It prints pictures a second, the highest graphics memory, exit codes, and compares the pictures with those of OpenGL (a card without memory can draw rubbish and still report success). A mean up to about 0.35 is normal; clearly more is not. render.py itself only notices a crash, not damaged pictures. Take `4:vulkan` only if it is clearly faster and stays under about 7.5 GB; then `workers.production` in `tuned.json` becomes 4.

## Install (order matters, not while a render is starting)
1. Check that the live files are still the ones I started from (sha256): `render.py` f5d5e17a1c0d, `shadowguard.py` 8dac296aea8b, `tuned.json` 1447be6ceaa8. Still true at 18:16. If one differs, carry the change over by hand.
2. Keep copies of the three old files.
3. Copy to `studio/render/`: `stickfast.py`, `shadowguard.py`, `render.py`, and, only if you accept step B, `tuned.json` (it switches Vulkan on). Note the time.
4. In the first worker log look for "STICKFAST stick_motion on" and "STICKFAST stick_fx on".

A render that already runs has read its code and `tuned.json` before. Its later workers only pick up the new `shadowguard.py`. Quicker Python and Vulkan need a newly started render.

**Undo:** only Vulkan: take `"backend"` out of `tuned.json`. Only the quicker Python: delete `stickfast.py`. Everything: put the three old files back and delete `stickfast.py`. Vulkan pictures lie in the same folders under the same names as OpenGL ones, so undoing does not remove them. To draw them again, find them by date (newer than the time you noted).

## Tried, no use
- Keeping scene data between pictures, compositor on GPU, CPU or off, ray tracing off, fewer shadow rays, depth of field off, smaller world light: no gain, so there was no reason to touch the look.
- Smaller shadow memory (512): 5 % faster, but most scenes need more.
- Drawing many pictures as one Blender animation: 0.04 to 0.09 s less per render in a small test, but no clear gain in the real worker, and `box` differed by 0.6 of 255. Not included (`speedlab/later/`).

## Also seen
- **Already in the old code:** a picture depends a little on what the worker drew before it. The very first picture of a worker differs most: `open` 59, 0.10 % of the pixels, up to 137 of 255; `box` 60, 0.22 % around x 982, y 776. It could show as a flicker of one picture. `view` differs by 0.2 of 255 on average (at most 17) between the start and the end of a run. Old against new in the same order is equal (`view` byte for byte). Not repaired, worth a look in the finished video.
- `studio/web/lib/jobs.mjs` ("Check the movement") starts film.py itself and does not get the quicker Python. Adding `"-P", "studio/render/stickfast.py"` before the film's `-P` should save it the same 3 minutes; not tried there.
- After this film: move the three quicker functions into `stick_fx.py` and `stick_motion.py` and delete `stickfast.py`. That changes the fingerprint, so not before.
