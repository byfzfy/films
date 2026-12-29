---
name: professional-film-director
description: "Use when planning or reviewing a whole scene or film as the director - turning an approved story into scene objectives, blocking, coverage, pacing and a shot list with frame ranges for the 1920x1080 30 fps Remotion or Blender pipeline. Covers 180-degree rule, eyelines, shot length and scene objectives per shot. For lens and camera-move details use cinematic-camera; for the drawn boards use storyboard-design."
---

# Professional film director

## Inputs before directing
- Approved story / beat sheet (`cinematic-screenwriting`). No directing before story approval.
- House look: `AGENTS.md` (dark cartoon look, Bangers titles, 60 px letterbox, hook-story captions).
- Cast sheet and voices: `VOICE_LIBRARY.json`; character turnarounds (`character-design`).

## Scene breakdown (one block per scene)
```
SCENE 3 - THE CRACKED EGG       frames 1800-2700 (30.0 s)
Objective: Eggchan realises the egg is hatching and hides it from Wemmbu.
Turn:      trust -> secrecy        Emotion arc: curious 3 -> afraid 7 -> guilty 6
Geography: Wemmbu screen-left, Eggchan screen-right, egg on table centre. Axis = line between them.
```

## Shot-list table (the director's deliverable)
| shot | frames (start-end, end exclusive) | size | angle | lens | move | subject / action | objective | audio |
|---|---|---|---|---|---|---|---|---|
| 3A | 1800-1950 | WS | eye | 24 mm | slow push in | both at table | establish geography | room tone, clock |
| 3B | 1950-2040 | MS | eye | 50 mm | static | Eggchan sees crack | discovery | sfx crack |
| 3C | 2040-2070 | INS | high | 85 mm | static | crack spreads | clue | sfx crack 2 |
| 3D | 2070-2190 | CU | low | 85 mm | slight drift | Eggchan's eyes dart | fear | line eg-07 |

Save it as CSV (`shot,start,end,size,angle,lens_mm,move,subject,objective,audio`) and validate:
`D:/studio/venvs/audio/Scripts/python -I .Codex/skills/storyboard-design/shotlist_check.py shots.csv`
(contiguous frames, minimum lengths, objective on every shot, coverage mix).

## Coverage pattern per dialogue scene
1. **Wide / master** (EWS or WS) to establish geography - first shot of the scene, and again after any big move.
2. **Medium / two-shot or OTS** for the exchange.
3. **Close-ups** for decisions and emotional peaks only - a CU is a spotlight; overuse kills it.
4. **Inserts** (object detail) for clues, 0.7-2 s.

## Rules that cause the most visible mistakes
- **180-degree rule**: keep the camera on one side of the axis between two characters. If A looks
  right-to-left in shot 1, A looks right-to-left in every shot until you show a camera move across
  the line or cut through a neutral (head-on) shot.
- **Eyeline match**: in singles the eyes point to where the other character is in the wide; keep the
  eyeline height consistent (child looks up, adult looks down).
- **30-degree rule**: consecutive shots of the same subject change angle by at least 30 degrees or size by
  two steps (WS -> CU, not MS -> MCU), otherwise it reads as a jump cut.
- **Screen direction**: a character exiting right enters the next shot from the left.
- **Motivated cuts**: cut on action (start of a gesture), on a look, or on a sound. Never mid-hold for no reason.

## Shot length guidance at 30 fps
| content | typical length |
|---|---|
| insert / reaction | 20-60 frames (0.7-2 s) |
| dialogue single | 60-180 frames (2-6 s) |
| establishing wide | 90-180 frames (3-6 s) |
| action beat | 15-45 frames (0.5-1.5 s) |
| emotional hold | up to 240 frames (8 s) if something moves (eyes, breath, light) |
A static shot over 8 s with nothing moving is a defect (`video_report.py` flags static seconds).

## Pacing check
- Hook in the first 3 s (house rule in `AGENTS.md`).
- Average shot length 2-4 s for action, 3-6 s for drama. Plot ASL per scene; a flat ASL across a
  whole film means no rhythm.
- End each scene on a question or a turn, not on a fade to nothing.

## Director's review of a cut
Run `video-analysis` for technical defects, then watch at full speed once with sound, writing notes
as `mm:ss - category - note`. Only then score with `visual-quality-control`.
