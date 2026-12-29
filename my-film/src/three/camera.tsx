import { useThree } from "@react-three/fiber";
import { useLayoutEffect } from "react";
import * as THREE from "three";
import { useCurrentFrame, useVideoConfig } from "remotion";
import { noise1, smooth } from "./rng";

export type CamKey = { f: number; pos: [number, number, number]; look: [number, number, number]; fov?: number; roll?: number };
export type Shake = { f: number; amp: number; dur: number }; // frame, amplitude (world units), length

/** Catmull-Rom camera path through keyframes + deterministic hit shake. Pure function of the frame. */
export const sampleCamera = (keys: CamKey[], frame: number, shakes: Shake[] = []) => {
  const ks = [...keys].sort((a, b) => a.f - b.f);
  let i = 0; while (i < ks.length - 2 && frame > ks[i + 1].f) i++;
  const a = ks[i], b = ks[Math.min(i + 1, ks.length - 1)];
  const t = b.f === a.f ? 0 : smooth((frame - a.f) / (b.f - a.f));
  const p0 = ks[Math.max(i - 1, 0)], p3 = ks[Math.min(i + 2, ks.length - 1)];
  const cr = (sel: (k: CamKey) => THREE.Vector3) => {
    const c = new THREE.CatmullRomCurve3([sel(p0), sel(a), sel(b), sel(p3)], false, "catmullrom", 0.5);
    return c.getPoint(0.333333 + t * 0.333334);
  };
  const pos = cr((k) => new THREE.Vector3(...k.pos));
  const look = cr((k) => new THREE.Vector3(...k.look));
  const fov = THREE.MathUtils.lerp(a.fov ?? 40, b.fov ?? a.fov ?? 40, t);
  const roll = THREE.MathUtils.lerp(a.roll ?? 0, b.roll ?? 0, t);
  for (const s of shakes) {
    if (frame >= s.f && frame < s.f + s.dur) {
      const k = (1 - (frame - s.f) / s.dur) ** 2 * s.amp;
      pos.x += noise1(frame * 1.7, 1) * k; pos.y += noise1(frame * 1.9, 2) * k; look.y += noise1(frame * 2.3, 3) * k * 0.5;
    }
  }
  return { pos, look, fov, roll };
};

export const CameraRig: React.FC<{ keys: CamKey[]; shakes?: Shake[] }> = ({ keys, shakes }) => {
  const frame = useCurrentFrame();
  const { width, height } = useVideoConfig();
  const camera = useThree((s) => s.camera) as THREE.PerspectiveCamera;
  useLayoutEffect(() => {
    const c = sampleCamera(keys, frame, shakes);
    camera.position.copy(c.pos);
    camera.up.set(Math.sin(c.roll), Math.cos(c.roll), 0);
    camera.lookAt(c.look);
    camera.fov = c.fov; camera.aspect = width / height;
    camera.updateProjectionMatrix();
  }, [frame, keys, shakes, camera, width, height]);
  return null;
};
