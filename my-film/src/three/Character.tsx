import { useGLTF } from "@react-three/drei";
import { useMemo } from "react";
import * as THREE from "three";
import { clone } from "three/examples/jsm/utils/SkeletonUtils.js";
import { staticFile, useCurrentFrame, useVideoConfig } from "remotion";

export const CHAR_URL = { ember: staticFile("models/ember.glb"), echo: staticFile("models/echo.glb") };
export type Clip = "idle" | "run" | "climb" | "tired" | "jump" | "shock" | "doubt" | "victory" | "loom";
export type Seg = { from: number; clip: Clip; loop?: boolean; speed?: number; blend?: number };

/**
 * Blender-made GLB character (jointed, rigid parts) driven ONLY by the Remotion frame.
 * `segs` is a list of clip segments by start frame; the active clip crossfades over `blend` frames.
 * Optional `joints` overrides let code add procedural acting (head look, brow squeeze) on top.
 */
export const Character: React.FC<{ who: "ember" | "echo"; segs: Seg[]; position?: [number, number, number]; rotationY?: number; scale?: number | [number, number, number]; opacity?: number; lantern?: number; lanternColor?: string }> = ({
  who, segs, position = [0, 0, 0], rotationY = 0, scale = 1, opacity = 1, lantern = 0, lanternColor = "#ffb040",
}) => {
  const gltf = useGLTF(CHAR_URL[who]);
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const root = useMemo(() => clone(gltf.scene), [gltf.scene]);
  const mixer = useMemo(() => new THREE.AnimationMixer(root), [root]);
  const actions = useMemo(() => Object.fromEntries(gltf.animations.map((c) => [c.name, mixer.clipAction(c)])), [gltf.animations, mixer]);
  useMemo(() => {
    root.traverse((o) => { const m = o as THREE.Mesh; if (m.isMesh) { m.castShadow = true; m.frustumCulled = false; } });
  }, [root]);
  const sorted = useMemo(() => [...segs].sort((a, b) => a.from - b.from), [segs]);
  let i = 0; while (i + 1 < sorted.length && frame >= sorted[i + 1].from) i++;
  const cur = sorted[i], prev = i > 0 ? sorted[i - 1] : null;
  const blend = cur.blend ?? 6;
  const w = prev ? Math.min(1, (frame - cur.from) / blend) : 1;
  Object.values(actions).forEach((a) => { a.enabled = false; a.setEffectiveWeight(0); });
  const run = (s: Seg, weight: number) => {
    const a = actions[s.clip]; if (!a || weight <= 0) return;
    a.enabled = true; a.setLoop(s.loop === false ? THREE.LoopOnce : THREE.LoopRepeat, Infinity); a.clampWhenFinished = true;
    a.play(); a.setEffectiveWeight(weight); a.time = Math.max(0, ((frame - s.from) / fps) * (s.speed ?? 1));
    if (s.loop === false) a.time = Math.min(a.time, a.getClip().duration - 1 / fps);
  };
  if (prev) run({ ...prev, from: prev.from }, 1 - w);
  run(cur, w);
  mixer.update(0);
  const light = useMemo(() => {
    const n = root.getObjectByName("lantern"); if (!n) return null;
    const l = new THREE.PointLight(lanternColor, 0, 14, 1.6); l.position.set(0.12, 0, -0.34); n.add(l); return l;
  }, [root, lanternColor]);
  if (light) light.intensity = lantern;
  useMemo(() => {
    root.traverse((o) => { const m = o as THREE.Mesh; if (m.isMesh) { const ms = Array.isArray(m.material) ? m.material : [m.material]; ms.forEach((mm) => { mm.transparent = opacity < 1; mm.opacity = opacity; mm.depthWrite = opacity >= 1; }); } });
  }, [root, opacity]);
  return <primitive object={root} position={position} rotation={[0, rotationY, 0]} scale={scale} />;
};
Object.values(CHAR_URL).forEach((u) => useGLTF.preload(u));
