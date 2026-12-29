---
name: shorts-editing
description: "Use for captions, HUD, end card and final assembly of a Short in Remotion: 1-3 word captions from Whisper timings with a yellow keyword, safe areas, HUD counter pop, loop end card."
---
# Editing in Remotion
- Captions: chunk words into 1-2 (long words alone), pop 0.7->1.12->1 over 6 frames, Bangers 124 px cream with 10 px ink stroke, keyword `#ffe14a`, position top 68%, left 40 / right 130 (safe areas). Echo whispers are violet, lower-case, left side, smaller.
- HUD: counter top-left (y 150) with a scale pop when it changes; fade out before the end card.
- End card at 1700-1799: darkened frame + the first narration line so the Short loops.
- One `timeline.ts` holds VO ids/frames, shots, path, light curves; one `GateShort.tsx` holds layers and SFX list.
