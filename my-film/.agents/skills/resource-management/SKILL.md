---
name: resource-management
description: "Use before and during any heavy job (Blender render, voice model, Whisper, Remotion, downloads): fit 32 GB RAM, 8 GB graphics memory and the disks, choose render quality and number of workers, continue after a stop, plan production time, and keep OneDrive and drive C: free. Includes preflight.py (GO or WAIT)."
---

# Rendering and production speed

## Purpose
Good pictures without a full graphics card, a full disk or lost work.

## When to use
Before every heavy job, when a render is slow or stops, and when planning how long a film takes.

## Techniques
- **The PC:** Ryzen 7 5700X (8 cores), 32 GB RAM, RTX 5060 with 8 GB. The graphics memory is the limit, not the processor.
- **One heavy thing at a time.** Never a voice model and Blender together. The website's queue does this by itself; by hand, look first.
- **Three Blender workers for full size.** Measured pictures per second: 1 worker 1.45, 2: 2.48, 3: 3.01, 4: 2.92 with full memory, 6: 0.75.
- **Rough before fine.** Draft (270x480) for moves and times, preview (540x960) for the whole film, production once at the end.
- **Test the heaviest scene first,** at full size, before the whole film. Most lost hours came from a scene that only failed at full size.
- **Draw only what changed.** A new caption takes about 12 s, a new mix about 4 s, three changed scenes about a minute (preview, measured).
- **Plan the time:** pictures = seconds x 60; at 3 pictures a second a 60 s Short takes about 20 minutes, a 4 minute film about 80, plus the assembly. Heavy night scenes take longer.
- **Time goes into redoing.** Two checks on drafts save more than any setting.
- **Test pictures: never many at once.** Measured on the umbrella Short (2026-12-23, PC also busy with other work): 128 picture calls took 53 of the 70 minutes of the animation step; eight asked for at the same moment needed 6 to 7 minutes each. Alone, starting Blender takes about 10 s and one picture 1.3 to 2.5 s. So write all scenes first, then look at them, and wait for each `strip <film> <scene>` before asking for the next.

## How we do it
```
D:/studio/venvs/audio/Scripts/python -I .claude/skills/resource-management/preflight.py --job blender    # or tts, remotion, whisper: GO or WAIT
python -X utf8 studio/render/render.py <film> production --plan                                          # what would be drawn
python -X utf8 studio/render/render.py <film> preview --shots drop,noodle                                # only some scenes
```
Pause: write `{"do": "pause"}` into `C:/Users/gabri/studio-cache/<film>/control.json`; the same command goes on later. Finished pictures are never lost.

| What | Where |
|---|---|
| finished pictures (cache) | `C:/Users/gabri/studio-cache`, never in OneDrive |
| big working files, voice takes, models | `D:/studio` (`venvs`, `hf`, `models`, `voice`, `blender`, `tmp`) |
| finished films | `out/<film>-final`, a copy on D: |

Keep 15 GB free on C: and 20 GB on D:. `render.py <film> <preset> --prune` clears old pictures of a film. Ask before deleting anything that is not clearly scratch.
Models: `python -X utf8 studio/tools/models.py status`. Download only what a film needs. Paid services, keys and logins: ask the director first.

## Examples from our films
- Shadow v2, ten seconds (574 pictures, 60 a second): 573 s with the old engine for half the pictures, 187 s now (`studio/render/BENCHMARK.md`).
- Fell Up is wide and 3.5 minutes: settings in `src/films/fallup/render.json`.

## Common mistakes
- Four workers "because there are eight cores": two of them lost their shadows and the picture was wrong without an error.
- Ignoring yellow lines in the Blender log ("Shadow buffer full").
- Rendering into OneDrive: the upload fights with the render.
- Ending a program by hand that somebody else started.
- Rendering in the final quality to look at a movement.

## Quality checks
- Before: preflight says GO, disk has room. During: graphics memory under 7.5 GB, no "Shadow buffer full".
- After: number of pictures right, `studio/editor/qc.py` clean, first run of the log read.
- Write the real time of each production into its history, then plan the next one with it.

## Sources
- `studio/render/BENCHMARK.md`, own measurements 2026-12-22 (`studio/render/sysmon.py`)
- Blender manual 5.x, EEVEE volumes and shadows (bundled manual, read 2026-12-23)

## Proven
- Three workers, only changed scenes, cache outside OneDrive, no invented pictures with RIFE: all measured.

## Experimental
- The time estimate for long films: calculated from ten measured seconds, only roughly right.
