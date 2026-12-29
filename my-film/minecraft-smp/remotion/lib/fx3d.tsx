import { useLayoutEffect, useMemo, useRef } from "react";
import * as THREE from "three";
import { useCurrentFrame } from "remotion";
import { mulberry32, noise1 } from "../../../src/three/rng";

/** Flickering torch / lantern: point light + glowing block. Light only comes from objects (studio rule). */
export const Torch: React.FC<{ at: [number, number, number]; color?: string; intensity?: number; dist?: number; seed?: number; shadow?: boolean }> = ({ at, color = "#ff9a3a", intensity = 6, dist = 9, seed = 1, shadow = false }) => {
  const f = useCurrentFrame();
  const k = 0.85 + noise1(f * 0.35, seed) * 0.1 + noise1(f * 1.3, seed + 9) * 0.05;
  return (
    <group position={at}>
      <mesh><boxGeometry args={[0.14, 0.5, 0.14]} /><meshStandardMaterial color="#5a3d22" /></mesh>
      <mesh position={[0, 0.3, 0]}><boxGeometry args={[0.16, 0.16, 0.16]} /><meshBasicMaterial color={color} toneMapped={false} /></mesh>
      <pointLight position={[0, 0.4, 0.2]} color={color} intensity={intensity * k} distance={dist} decay={1.6} castShadow={shadow} shadow-mapSize={[512, 512]} />
    </group>
  );
};

/** Volumetric-looking light shaft (additive cone), e.g. moonlight through bars or a searchlight. */
export const LightShaft: React.FC<{ from: [number, number, number]; to: [number, number, number]; radius?: number; color?: string; strength?: number }> = ({ from, to, radius = 1.2, color = "#9ab8ff", strength = 0.18 }) => {
  const { pos, quat, len } = useMemo(() => {
    const a = new THREE.Vector3(...from), b = new THREE.Vector3(...to);
    const d = b.clone().sub(a);
    const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, -1, 0), d.clone().normalize());
    return { pos: a.clone().add(d.clone().multiplyScalar(0.5)), quat: q, len: d.length() };
  }, [from, to]);
  const mat = useMemo(() => new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
    uniforms: { c: { value: new THREE.Color(color) }, s: { value: strength } },
    vertexShader: `varying vec2 vUv; varying vec3 vN; varying vec3 vV; void main(){ vUv=uv; vec4 mv=modelViewMatrix*vec4(position,1.); vN=normalize(normalMatrix*normal); vV=normalize(-mv.xyz); gl_Position=projectionMatrix*mv; }`,
    fragmentShader: `uniform vec3 c; uniform float s; varying vec2 vUv; varying vec3 vN; varying vec3 vV; void main(){ float e = pow(abs(dot(vN,vV)),1.5); float a = s*e*smoothstep(0.,.35,vUv.y)*smoothstep(1.,.6,vUv.y); gl_FragColor=vec4(c*a,a); }`,
  }), [color, strength]);
  return <mesh position={pos} quaternion={quat} material={mat}><cylinderGeometry args={[radius * 0.25, radius, len, 24, 1, true]} /></mesh>;
};

/** Floating dust motes in a beam / room. Closed-form drift, no state. */
export const Dust: React.FC<{ center: [number, number, number]; size?: [number, number, number]; count?: number; color?: string; seed?: number }> = ({ center, size = [8, 4, 8], count = 160, color = "#ffe2b0", seed = 2 }) => {
  const f = useCurrentFrame();
  const ref = useRef<THREE.InstancedMesh>(null);
  const spec = useMemo(() => { const r = mulberry32(seed); return Array.from({ length: count }, () => [r(), r(), r(), r()]); }, [count, seed]);
  useLayoutEffect(() => {
    const m = ref.current; if (!m) return; const o = new THREE.Object3D();
    spec.forEach(([a, b, c, d], i) => {
      const t = f / 30;
      o.position.set(center[0] + (a - 0.5) * size[0] + noise1(t * 0.3 + i, 3) * 0.3, center[1] + (((b + t * 0.02 * (0.5 + d)) % 1) - 0.5) * size[1], center[2] + (c - 0.5) * size[2] + noise1(t * 0.25 + i, 5) * 0.3);
      o.scale.setScalar(0.004 + d * 0.008); o.updateMatrix(); m.setMatrixAt(i, o.matrix);
    });
    m.instanceMatrix.needsUpdate = true;
  }, [f, spec, center, size]);
  return <instancedMesh ref={ref} args={[undefined, undefined, count]} frustumCulled={false}><boxGeometry /><meshBasicMaterial color={color} toneMapped={false} transparent opacity={0.45} /></instancedMesh>;
};

/** Rising smoke puffs (instanced soft cubes, grow + fade). */
export const Smoke: React.FC<{ at: [number, number, number]; startFrame: number; count?: number; life?: number; spread?: number; rise?: number; color?: string; seed?: number; size?: number }> = ({ at, startFrame, count = 40, life = 90, spread = 1.5, rise = 3, color = "#3a3540", seed = 4, size = 1 }) => {
  const f = useCurrentFrame();
  const ref = useRef<THREE.InstancedMesh>(null);
  const spec = useMemo(() => { const r = mulberry32(seed); return Array.from({ length: count }, () => ({ a: r() * 6.28, d: r() * spread, delay: r() * life * 0.5, s: 0.6 + r() * 0.8, rot: r() * 3 })); }, [count, spread, life, seed]);
  useLayoutEffect(() => {
    const m = ref.current; if (!m) return; const o = new THREE.Object3D();
    spec.forEach((p, i) => {
      const k = (f - startFrame - p.delay) / life;
      const alive = k > 0 && k < 1;
      const e = 1 - (1 - Math.max(0, k)) ** 2;
      o.position.set(at[0] + Math.cos(p.a) * p.d * (0.4 + e), at[1] + e * rise * p.s, at[2] + Math.sin(p.a) * p.d * (0.4 + e) * 0.6);
      o.rotation.set(p.rot + k, p.rot * 0.5 + k * 0.7, 0);
      o.scale.setScalar(alive ? size * p.s * (0.3 + e * 1.2) * (1 - k ** 3) : 0);
      o.updateMatrix(); m.setMatrixAt(i, o.matrix);
    });
    m.instanceMatrix.needsUpdate = true;
  }, [f, spec, at, startFrame, life, rise, size]);
  return <instancedMesh ref={ref} args={[undefined, undefined, count]} frustumCulled={false}><boxGeometry /><meshStandardMaterial color={color} roughness={1} transparent opacity={0.75} depthWrite={false} /></instancedMesh>;
};

/**
 * Explosion: 2-frame white flash light, expanding fireball cubes, block debris (pass kinds/colours), then smoke.
 * Keep the camera shake and the impact sound on the same `at` frame (see SFX list).
 */
export const Explosion: React.FC<{ at: [number, number, number]; frame0: number; scale?: number; debrisColor?: string; seed?: number }> = ({ at, frame0, scale = 1, debrisColor = "#6e6c72", seed = 11 }) => {
  const f = useCurrentFrame();
  const t = f - frame0;
  const ref = useRef<THREE.InstancedMesh>(null);
  const deb = useRef<THREE.InstancedMesh>(null);
  const N = 36, D = 50;
  const spec = useMemo(() => { const r = mulberry32(seed); return { fire: Array.from({ length: N }, () => new THREE.Vector3(r() - 0.5, r() * 0.8, r() - 0.5).normalize().multiplyScalar(0.5 + r())), debris: Array.from({ length: D }, () => ({ v: new THREE.Vector3((r() - 0.5) * 14, 5 + r() * 9, (r() - 0.5) * 14), s: 0.25 + r() * 0.35, rot: r() * 10 })) }; }, [seed]);
  useLayoutEffect(() => {
    const o = new THREE.Object3D();
    const m = ref.current, d = deb.current; if (!m || !d) return;
    const k = t / 24;
    spec.fire.forEach((v, i) => {
      const e = 1 - (1 - Math.min(1, Math.max(0, k))) ** 3;
      o.position.set(at[0] + v.x * e * 3 * scale, at[1] + v.y * e * 3 * scale, at[2] + v.z * e * 3 * scale);
      o.rotation.set(i, i * 2, 0);
      o.scale.setScalar(t >= 0 && k < 1 ? (1.4 - k) * scale * (0.6 + (i % 3) * 0.2) : 0);
      o.updateMatrix(); m.setMatrixAt(i, o.matrix);
    });
    const s = t / 30;
    spec.debris.forEach((p, i) => {
      const y = at[1] + p.v.y * s - 0.5 * 22 * s * s;
      o.position.set(at[0] + p.v.x * s * scale, Math.max(at[1] - 0.5, y), at[2] + p.v.z * s * scale);
      o.rotation.set(p.rot * s * (y > at[1] - 0.5 ? 1 : 0), p.rot * s * 0.6, 0);
      o.scale.setScalar(t >= 0 && t < 120 ? p.s * scale : 0);
      o.updateMatrix(); d.setMatrixAt(i, o.matrix);
    });
    m.instanceMatrix.needsUpdate = true; d.instanceMatrix.needsUpdate = true;
  }, [t, spec, at, scale]);
  const flash = t >= 0 && t < 6 ? (1 - t / 6) * 400 * scale : t >= 0 && t < 40 ? (1 - t / 40) * 40 * scale : 0;
  const fireCol = new THREE.Color().setHSL(0.07 - Math.min(1, Math.max(0, t / 24)) * 0.06, 1, 0.55 - Math.min(0.4, Math.max(0, t / 60)));
  return (
    <group>
      <pointLight position={[at[0], at[1] + 1.5, at[2]]} color="#ffb060" intensity={flash} distance={40 * scale} decay={1.4} />
      <instancedMesh ref={ref} args={[undefined, undefined, N]} frustumCulled={false}><boxGeometry /><meshBasicMaterial color={fireCol} toneMapped={false} /></instancedMesh>
      <instancedMesh ref={deb} args={[undefined, undefined, D]} castShadow frustumCulled={false}><boxGeometry /><meshStandardMaterial color={debrisColor} roughness={0.9} /></instancedMesh>
      <Smoke at={at} startFrame={frame0 + 6} count={46} life={120} spread={2.5 * scale} rise={6 * scale} size={1.6 * scale} seed={seed + 1} />
    </group>
  );
};

/** Searchlight sweeping from a tower: spot light + visible shaft, angle is a pure function of the frame. */
export const Searchlight: React.FC<{ at: [number, number, number]; sweep?: number; speed?: number; phase?: number; target?: (a: number) => [number, number, number] }> = ({ at, sweep = 0.9, speed = 0.02, phase = 0, target }) => {
  const f = useCurrentFrame();
  const a = Math.sin(f * speed + phase) * sweep;
  const tgt: [number, number, number] = target ? target(a) : [at[0] + Math.sin(a) * 18, 0, at[2] + Math.cos(a) * 18];
  const obj = useMemo(() => new THREE.Object3D(), []);
  obj.position.set(...tgt); obj.updateMatrixWorld();
  return (
    <group>
      <spotLight position={at} target={obj} angle={0.16} penumbra={0.5} intensity={260} distance={60} decay={1.2} color="#e8f0ff" castShadow shadow-mapSize={[1024, 1024]} />
      <primitive object={obj} />
      <LightShaft from={at} to={tgt} radius={2.6} color="#cfe0ff" strength={0.12} />
    </group>
  );
};
