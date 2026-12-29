---
name: remotion-editing
description: "Use when putting a film together in this Remotion project: composition, plate from Blender, captions, sparks, diagrams, fonts, stills, lint, render.json, render commands and the YouTube export. For where cuts go use shorts-editing; for Remotion API details use remotion-best-practices."
---

# Putting a film together in Remotion

## Purpose
Remotion adds captions, sparks, diagrams and sound on top of the Blender pictures, exactly on time, and only draws again what changed.

## When to use
When a film gets its `src/films/<film>/<Name>Short.tsx`, when captions or diagrams change, and for the final file.

## Techniques
- **Story time is a tick of 1/30 s, the video has 60 pictures a second.** Use `useTick()` from `src/studio/tick.ts` instead of `useCurrentFrame()` for anything tied to the story; it also returns halves.
- **Tall** 1080x1920, **wide** 1920x1080 (`"wide": true` in `render.json`), both 60 fps. No black bars.
- **One truth for times:** `film.json` (scenes, words, events), `camera.json` (camera path), both written by Blender. Never type a frame number that a word can give.
- **Same picture on every machine:** `random("seed")`, `interpolate`, `spring`. No `Math.random()`, no `Date.now()`, no CSS animation.
- **Layers from back to front:** plate, sparks, diagram, caption. A diagram and a caption never at the same time.
- **Diagrams** are drawn in SVG over the picture and follow the 3D scene through the camera path. One new part per sentence.

## How we do it
```tsx
import { Captions } from "../../studio/Captions"; import { Particles3D } from "../../studio/Particles3D"; import { Plate } from "../../studio/Plate"; import { useTick } from "../../studio/tick";
const Label: React.FC<{ from: number; to: number; text: string }> = ({ from, to, text }) => {
  const f = useTick(); if (f < from || f > to) return null;
  const e = interpolate(f, [from, from + 5], [0, 1], { extrapolateRight: "clamp", easing: Easing.out(Easing.back(1.6)) });
  return <div style={{ position: "absolute", left: 120, top: 320, fontFamily, fontSize: 84, color: "#fffaf0", WebkitTextStroke: "14px #17121f", paintOrder: "stroke fill", transform: `scale(${e})` }}>{text}</div>;
};
```
Commands:
```
npm run lint
python -X utf8 studio/render/render.py <film> preview          # 540x960, 30 pictures a second
python -X utf8 studio/render/render.py <film> production       # upload quality, 60 pictures a second
python -X utf8 studio/render/render.py <film> production --plan   # says what would be drawn, draws nothing
npx remotion still <Composition> out/check/x.png --frame=<N>   # one picture of the composition
```
`render.py` puts everything together: missing Blender pictures, captions and sparks only for changed scenes, joined without coding the video twice, sound last. A new sound mix needs only the last step.

## Examples from our films
- Whole composition in under 100 lines: `src/films/shadow2/Shadow2Short.tsx` (sparks at line 37, captions at line 46).
- Yellow key words chosen by hand: `src/films/strength/StrengthShort.tsx` (`KEYS`).
- Long wide film: `src/films/fallup/FallupFilm.tsx`, `src/films/fallup/render.json`.

## Common mistakes
- `useCurrentFrame()` for story times: everything runs twice as fast at 60 pictures a second.
- Editing `film.json` by hand: the next Blender run overwrites it.
- `EffectComposer` from `@react-three/postprocessing`: blank picture here. Use `src/three/PostFX.tsx`.
- Rendering while Blender renders or a voice model is loaded.
- `--scale=0.6667`: the height is not a whole number and the render stops. Use `0.5` or `0.6666666666666666`.

## Quality checks
1. `npm run lint` without a message.
2. Stills: first picture, one per caption style, every diagram, last picture.
3. `studio/editor/qc.py` on the finished file: size, 60 fps, frozen or black frames, spoken words against the script, caption width.
4. Watch the real file once from start to end.

## Sources
- `studio/render/render.py` (first lines explain every step) and `studio/render/BENCHMARK.md`
- Remotion skills in this project: `remotion-best-practices`, `remotion-render`

## Proven
- Only changed scenes are drawn; with nothing changed a render takes about 4 s (measured 2026-12-22).
- Drawing all 60 pictures instead of inventing half of them with RIFE (worst similarity 0.81, smeared hands).

## Experimental
- Diagrams that follow the 3D camera are used in one unfinished film (Strength).
