import React from "react";
import { OffthreadVideo, Sequence, staticFile, useVideoConfig } from "remotion";
import { PerspectiveCamera, Quaternion, Vector3 } from "three";
import { camAt, useFrames, useTick } from "./tick";

/** A transparent clip from EffectCraft, pinned to a point of the Blender world. at and ticks count 1/30 s; p = Blender point, size = width in pixels at 4 m distance. */
export const FxClip: React.FC<{ src: string; at: number; ticks: number; p: [number, number, number]; cam: number[][]; size?: number }> = ({ src, at, ticks, p, cam, size = 1080 }) => {
  const t = useTick(), fr = useFrames(), { width, height } = useVideoConfig();
  if (t < at || t >= at + ticks) return null;
  const c = camAt(cam, t), k = new PerspectiveCamera(c[7], width / height, 0.01, 200);
  k.position.set(c[0], c[1], c[2]); k.quaternion.copy(new Quaternion(c[3], c[4], c[5], c[6])); k.updateMatrixWorld(); k.updateProjectionMatrix();
  const w = new Vector3(p[0], p[2], -p[1]), d = w.distanceTo(k.position), q = w.project(k), s = (size * 4) / d;
  return (
    <Sequence from={fr(at)} durationInFrames={fr(ticks)} layout="none">
      <OffthreadVideo src={staticFile(src)} transparent muted style={{ position: "absolute", left: ((q.x + 1) / 2) * width - s / 2, top: ((1 - q.y) / 2) * height - s / 2, width: s, height: s, mixBlendMode: "screen" }} />
    </Sequence>
  );
};
