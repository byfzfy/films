import { useLayoutEffect, useMemo, useRef } from "react";
import * as THREE from "three";
import { useCurrentFrame } from "remotion";
import { mulberry32 } from "./rng";

/** Seeded burst of instanced cubes (dust, sparks, debris, confetti). Position is a closed-form function of frame: no state. */
export const Burst: React.FC<{ at: [number, number, number]; startFrame: number; count?: number; speed?: number; life?: number; size?: number; color?: string; emissive?: number; gravity?: number; seed?: number; up?: number }> = ({
  at, startFrame, count = 40, speed = 4, life = 30, size = 0.08, color = "#ffffff", emissive = 2, gravity = -12, seed = 1, up = 2,
}) => {
  const frame = useCurrentFrame();
  const ref = useRef<THREE.InstancedMesh>(null);
  const spec = useMemo(() => {
    const r = mulberry32(seed + startFrame);
    return Array.from({ length: count }, () => {
      const a = r() * Math.PI * 2, s = (0.3 + r() * 0.7) * speed;
      return { v: new THREE.Vector3(Math.cos(a) * s, up * (0.3 + r()) + s * 0.3, Math.sin(a) * s * 0.5), s: size * (0.5 + r()), rot: r() * 9 };
    });
  }, [count, speed, size, seed, startFrame, up]);
  useLayoutEffect(() => {
    const m = ref.current; if (!m) return;
    const t = (frame - startFrame) / 30, k = (frame - startFrame) / life;
    const o = new THREE.Object3D();
    spec.forEach((p, i) => {
      const alive = k >= 0 && k <= 1;
      o.position.set(at[0] + p.v.x * t, at[1] + p.v.y * t + 0.5 * gravity * t * t, at[2] + p.v.z * t);
      o.rotation.set(t * p.rot, t * p.rot * 0.7, 0);
      const sc = alive ? p.s * (1 - k * k) : 0; o.scale.setScalar(sc); o.updateMatrix(); m.setMatrixAt(i, o.matrix);
    });
    m.instanceMatrix.needsUpdate = true;
  }, [frame, spec, at, startFrame, life, gravity]);
  return (
    <instancedMesh ref={ref} args={[undefined, undefined, count]} frustumCulled={false}>
      <boxGeometry args={[1, 1, 1]} />
      <meshStandardMaterial color={color} emissive={color} emissiveIntensity={emissive} toneMapped={false} />
    </instancedMesh>
  );
};
