---
name: storyboard-design
description: "Use after the script is finished to turn the script into storyboard panels, an animatic and a validated shot-list CSV with frame ranges - before any final animation. Includes shotlist_check.py which fails on frame gaps, overlaps, too-short shots and missing objectives."
---

# Storyboard design

## Deliverables
1. `studio/<film>/shots.csv` - the shot list (validated).
2. Board panels: quick Remotion stills or Blender grey-box renders, one per shot, 960x540.
3. Animatic: panels timed to the scratch voice track, rendered at 720p.

## Shot-list CSV
Columns: `shot,start,end,size,angle,lens_mm,move,subject,objective,audio`
- `start`/`end` are frames at 30 fps, end exclusive, contiguous across the film.
- `size`: EWS, WS, MS, MCU, CU, ECU, INS, OTS. `angle`: eye, low, high, dutch, top.

Validate (helper in this folder, tested 2026-12-13):
```
D:/studio/venvs/audio/Scripts/python -I .claude/skills/storyboard-design/shotlist_check.py studio/<film>/shots.csv
```
Real test output on a 4-shot sample with planted mistakes:
```
4 shots, 10.3s, avg 2.6s/shot
ERROR 1C: 0.67s is too short for INS (min 0.7s)
ERROR 1D: starts at 220, previous ended at 215 (gap)
FAIL
```
Rules it enforces: no gaps/overlaps, shots >= 1.5 s (inserts >= 0.7 s), objective required,
warns on static shots > 8 s, 4+ same-size shots in a row, and missing wide/medium/close coverage.

## Panel content checklist (every panel)
- [ ] Shot id and frame range written on the panel.
- [ ] Frame shape 16:9 or 9:16 without black bars; safe zones as in `shot-composition`.
- [ ] Character positions consistent with the scene geography (180-degree rule, see `professional-film-director`).
- [ ] Arrows for character motion (solid) and camera motion (outlined).
- [ ] Key pose that tells the beat in silhouette - if the silhouette is unreadable, re-pose.
- [ ] Light direction marked (key side) so lighting stays consistent.

## Composition rules for panels
- Rule of thirds: eyes on the upper third line; the subject on a third, looking into the open space.
- Depth: foreground / midground / background layers in every wide.
- Leading lines (paths, fences, block edges) point to the subject.
- Contrast: the subject is the brightest or most saturated spot.

## Fast panels in this project
- Remotion still: `npx remotion still <CompositionId> out/board/3A.png --frame=<N>` - grey-box versions of the scene components.
- Blender grey-box: reuse `.claude/skills/blender-modeling/smoke_test.py` pieces (blocks, camera at the listed lens), render 640x360 EEVEE.

## Animatic procedure
1. Generate scratch voices (`voice-generation`, 1 take each).
2. Put panels on a Remotion timeline: each panel as a `<Sequence from={start} durationInFrames={end-start}>`.
3. Add scratch voice and key sfx. Render 720p: `npx remotion render <id> out/<film>-animatic.mp4 --scale=0.6666666666666666 --concurrency=2`.
4. Watch at full speed. Note dead spots (> 2 s with no new information) and confusing geography.
5. Re-time the CSV, re-validate, re-render. Only then style the shots.

## Before full production
Watch the animatic once at full speed and once without sound, check 2-3 fully styled key frames, then go on. The director does not review plans or previews (CLAUDE.md section 15).
