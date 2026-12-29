import type { CamKey } from "../../../src/three/camera";
import { noise1 } from "../../../src/three/rng";

type V3 = [number, number, number];
/**
 * Camera move presets -> CamKey[] for <CameraRig> (src/three/camera.tsx). All in world units, frames are local.
 * Rules from the lab: one motivated move per shot; ease in/out (CameraRig smooths); hold 8-12 frames at the end.
 */
export const orbitReveal = (center: V3, radius: number, height: number, a0: number, a1: number, f0: number, f1: number, fov = 35, steps = 6): CamKey[] =>
  Array.from({ length: steps + 1 }, (_, i) => {
    const k = i / steps, a = a0 + (a1 - a0) * k;
    return { f: f0 + (f1 - f0) * k, pos: [center[0] + Math.sin(a) * radius, center[1] + height, center[2] + Math.cos(a) * radius] as V3, look: center, fov };
  });
/** Crane up: starts low behind an obstacle, rises and tilts down to reveal. */
export const craneUp = (base: V3, look0: V3, look1: V3, rise: number, f0: number, f1: number, fov0 = 40, fov1 = 32): CamKey[] => [
  { f: f0, pos: base, look: look0, fov: fov0 },
  { f: f0 + (f1 - f0) * 0.55, pos: [base[0], base[1] + rise * 0.7, base[2] - 1], look: [(look0[0] + look1[0]) / 2, (look0[1] + look1[1]) / 2, (look0[2] + look1[2]) / 2], fov: (fov0 + fov1) / 2 },
  { f: f1, pos: [base[0], base[1] + rise, base[2] - 2], look: look1, fov: fov1 },
];
/** Dolly push-in toward a subject (emotional beat). Narrow the fov a little for a subtle zoom-dolly. */
export const pushIn = (from: V3, to: V3, look: V3, f0: number, f1: number, fov0 = 40, fov1 = 34): CamKey[] => [
  { f: f0, pos: from, look, fov: fov0 }, { f: f1, pos: to, look, fov: fov1 },
];
/** Low tracking shot: camera rides beside/behind a mover at knee height. path(frame) gives the subject. */
export const lowTrack = (path: (f: number) => V3, offset: V3, f0: number, f1: number, every = 10, fov = 50, lead = 2): CamKey[] => {
  const out: CamKey[] = [];
  for (let f = f0; f <= f1; f += every) {
    const p = path(f), q = path(f + lead * 10);
    out.push({ f, pos: [p[0] + offset[0], p[1] + offset[1], p[2] + offset[2]], look: [q[0], q[1] + 1, q[2]], fov });
  }
  return out;
};
/** Handheld noise added to any camera sample (call in a wrapper): small, low-frequency, deterministic. */
export const handheld = (frame: number, amp = 0.05, seed = 3): V3 => [noise1(frame * 0.045, seed) * amp, noise1(frame * 0.05, seed + 1) * amp * 0.7, noise1(frame * 0.04, seed + 2) * amp * 0.5];
export const withHandheld = (keys: CamKey[], amp = 0.05, seed = 3): CamKey[] =>
  keys.map((k) => { const h = handheld(k.f, amp, seed); return { ...k, pos: [k.pos[0] + h[0], k.pos[1] + h[1], k.pos[2] + h[2]] as V3 }; });
/** Static locked shot (most shots should be this). */
export const locked = (pos: V3, look: V3, f0: number, f1: number, fov = 40): CamKey[] => [{ f: f0, pos, look, fov }, { f: f1, pos, look, fov }];
