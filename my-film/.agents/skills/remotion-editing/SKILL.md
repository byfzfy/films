---
name: remotion-editing
description: "Use when cutting, timing and assembling a film in this Remotion 4 project - sequences per shot from the shot list, transitions, J/L cuts, audio placement and volume keys, captions in the house style, drafts at 720p, stills for checks, lint, final render and the YouTube master export. For Remotion API details use the remotion-best-practices skills."
---

# Remotion editing (Remotion 4, React 19)

## Commands (project root)
```
npm run dev                                   # Studio preview at http://localhost:3000
npm run lint                                  # must pass before any render
npx remotion still <CompositionId> out/check/<name>.png --frame=<N>
npx remotion render <CompositionId> out/<name>-draft.mp4 --scale=0.6666666666666666 --concurrency=2   # 720p draft
npx remotion render <CompositionId> out/<name>.mp4 --concurrency=4                           # 1080p final
node scripts/yt-export.mjs out/<name>.mp4     # -> out/<name>-youtube.mp4, mastered -14 LUFS / -1.5 dBTP, 48 kHz
```
Draft scale must give integer sizes: `--scale=0.6667` FAILS (height 720.036); `0.6666666666666666` -> 1280x720 and `0.5` -> 960x540 (both tested 2026-12-13 on Far-Toon).
Start `--concurrency` at 2; raise to 4 only if RAM stays > 6 GB free (`resource-management`).
Never render Remotion while Blender is rendering or a TTS model is loaded.

## Composition rules (house, AGENTS.md)
1920x1080, 30 fps on every `<Composition>` in `src/Root.tsx`; 60 px letterbox drawn last; Bangers
titles; hook-story captions; reuse the art kit `src/films/far/toon.tsx` and rigs in `src/components/`.

## Assembly from the shot list
```tsx
{shots.map((s) => (
  <Sequence key={s.shot} from={s.start} durationInFrames={s.end - s.start} name={s.shot}>
    <ShotComponent id={s.shot} />
  </Sequence>
))}
```
Frame ranges come from the validated `shots.csv` (`storyboard-design`). Name sequences by shot id
so Studio's timeline matches the shot list.

## Cutting craft
- **Cut on action**: cut 2-3 frames into a movement; the motion hides the cut.
- **J-cut**: next shot's audio starts 6-15 frames before its picture (lead into a scene/speaker).
- **L-cut**: the speaker's audio continues over the listener's reaction shot.
- **Overlapping dialogue**: trim the first line's tail 2-4 frames.
- Transitions: hard cut is the default; dissolve (10-20 frames) = time passing; fade to black only at act ends; no novelty wipes.
- Do not leave a shot running past its information; ASL guide in `professional-film-director`.

## Audio placement
- `<Audio src={staticFile("voice/<id>.wav")} />` inside the shot's `<Sequence>`; offset with a nested Sequence `from`.
- Volume keys as a function: `volume={(f) => interpolate(f, [0, 8], [0, 1], {extrapolateRight: "clamp"})}` for 8-frame fade-ins; duck music to 0.35-0.5 under lines (`professional-sound-design`).
- Every edit point in ambience gets a 6-15 frame crossfade.

## Determinism
No `Math.random()`, `Date.now()` or CSS transitions/animations - use `random(seed)`, `useCurrentFrame()`, `interpolate`, `spring`. Otherwise frames differ between render threads.

## Checks after every render
1. `video-analysis` on the draft (frozen/black frames, static stretches, resolution/fps).
2. Stills at shot boundaries: `npx remotion still <id> out/check/cut_<N>.png --frame=<N>` for N = last frame of shot and first of the next.
3. After the final export, `audio_report.py out/<name>-youtube.mp4`: -14..-16 LUFS, <= -1 dBTP.
