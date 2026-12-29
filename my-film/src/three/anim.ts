import { useEffect, useMemo } from "react";
import * as THREE from "three";
import { useCurrentFrame, useVideoConfig } from "remotion";

/** Drive a GLB's AnimationMixer from the Remotion frame (no clock, no useFrame): fully deterministic. */
export const useMixerAt = (root: THREE.Object3D, clips: THREE.AnimationClip[], clipName: string, startFrame = 0, loop = true, speed = 1) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const mixer = useMemo(() => new THREE.AnimationMixer(root), [root]);
  const action = useMemo(() => {
    const clip = clips.find((c) => c.name === clipName) ?? clips[0];
    if (!clip) return null;
    const a = mixer.clipAction(clip);
    a.setLoop(loop ? THREE.LoopRepeat : THREE.LoopOnce, Infinity);
    a.clampWhenFinished = true; a.play();
    return a;
  }, [mixer, clips, clipName, loop]);
  useEffect(() => () => { mixer.stopAllAction(); }, [mixer]);
  if (action) { mixer.setTime(Math.max(0, ((frame - startFrame) / fps) * speed)); }
  return mixer;
};

/** Cross-fade between two clips by weight, still frame-driven. */
export const blendClips = (mixer: THREE.AnimationMixer, a: THREE.AnimationAction, b: THREE.AnimationAction, w: number) => {
  a.setEffectiveWeight(1 - w); b.setEffectiveWeight(w); mixer.update(0);
};
