---
name: remotion-threejs
description: "Use to put a Three.js scene inside a Remotion composition and render it fast and safely: ThreeCanvas setup, camera driver, post chain, GL flags, concurrency and RAM numbers measured on this PC."
---
# Remotion + Three.js
- Packages (npm `--legacy-peer-deps`): three ^0.187, @react-three/fiber ^9.8, drei ^10.7, @react-three/rapier ^2.2, postprocessing (unused), `@remotion/three` pinned **4.0.549** like the other remotion packages.
- `<ThreeCanvas width height shadows camera gl={{antialias:true}}>`; drive the camera in a component with `useLayoutEffect` (set position, lookAt, fov, aspect, `updateProjectionMatrix`).
- Render flags: `--gl=angle` (GPU/D3D11) is ~2.5x faster than `swangle` (software). Measured (40 frames at 1080x1920, incl. start-up): concurrency 1 = 28 s, 2 = 18 s, 3 = 15 s. Use `--concurrency=2` by default on this 32 GB PC (free RAM is often only a few GB because of other apps), 3 when RAM allows. One render at a time.
- Output heavy files to `D:/studio/renders`. Check stills first: `npx remotion still <id> out/x.png --frame=N --gl=angle`.
- Audio: `<Audio>` from `@remotion/media` inside `<Sequence from layout="none">` as in other films.
- `delayRender` is needed for GLB loading (drei does it) and for baked physics.
