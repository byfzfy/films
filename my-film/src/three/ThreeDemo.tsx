import { ThreeCanvas } from "@remotion/three";
import { EffectComposer, Bloom, Vignette } from "@react-three/postprocessing";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import * as THREE from "three";
import { CameraRig, CamKey } from "./camera";
import { CitySkyline, Ground, StairSet } from "./env";
import { Burst } from "./fx";
import { useBakedPhysics } from "./physics";
import { makeAura, useToonMaterial } from "./shaders";
import { useMemo } from "react";
import { PostFX } from "./PostFX";

export const THREE_DEMO_FRAMES = 150;
const KEYS: CamKey[] = [
  { f: 0, pos: [-2, 2.4, 9], look: [3, 2, 0], fov: 38 },
  { f: 60, pos: [3, 3.2, 8], look: [6, 3.2, 0], fov: 34 },
  { f: 110, pos: [9, 4.2, 5.5], look: [10, 4.4, 0], fov: 30 },
  { f: 150, pos: [12, 5.2, 7], look: [11, 5.5, 0], fov: 42 },
];
const SHAKES = [{ f: 60, amp: 0.25, dur: 10 }];

const Hero: React.FC = () => {
  const f = useCurrentFrame();
  const m = useToonMaterial("#f2f2f6", "#7fb2ff");
  const aura = useMemo(() => makeAura("#8b5cff"), []);
  aura.uniforms.uT.value = f;
  const x = 1 + Math.min(f, 110) * 0.09, h = x * 0.5;
  const bob = Math.abs(Math.sin(f * 0.42)) * 0.05;
  return (
    <group position={[x, h + 0.05 + bob, 0]} rotation={[0, 0, -0.08]}>
      <mesh castShadow material={m}><capsuleGeometry args={[0.28, 0.7, 6, 16]} /></mesh>
      <mesh position={[0.02, 0.78, 0]} material={m}><sphereGeometry args={[0.3, 24, 18]} /></mesh>
      <mesh position={[0, 0.2, 0]} material={aura} scale={1.25}><capsuleGeometry args={[0.28, 0.7, 6, 16]} /></mesh>
    </group>
  );
};

const Balls: React.FC = () => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  const specs = useMemo(() => [
    { id: "floor", kind: "box" as const, size: [60, 1, 6] as [number, number, number], pos: [10, -0.5, 0] as [number, number, number], fixed: true },
    ...Array.from({ length: 6 }, (_, i) => ({ id: "b" + i, kind: "ball" as const, size: [0.35, 0, 0] as [number, number, number], pos: [6 + i * 0.5, 6 + i * 0.9, (i % 3) * 0.4 - 0.4] as [number, number, number], restitution: 0.55 })),
  ], []);
  const data = useBakedPhysics("balls", specs, THREE_DEMO_FRAMES, fps);
  if (!data) return null;
  return <>{Array.from({ length: 6 }, (_, i) => { const p = data["b" + i][Math.min(f, THREE_DEMO_FRAMES - 1)]; return (
    <mesh key={i} position={p.p} castShadow><sphereGeometry args={[0.35, 20, 16]} /><meshStandardMaterial color="#ff8a2a" emissive="#ff5a00" emissiveIntensity={0.8} roughness={0.4} /></mesh>); })}</>;
};

export const ThreeDemo: React.FC<{ fx?: boolean | "own" | "bloom" | "bloomplain" | "vignette"; physics?: boolean }> = ({ fx = "own", physics = true }) => {
  const { width, height } = useVideoConfig();
  return (
    <AbsoluteFill style={{ background: "#07060e" }}>
      <ThreeCanvas width={width} height={height} shadows camera={{ fov: 38, position: [0, 2, 9], near: 0.1, far: 200 }} gl={{ antialias: true, preserveDrawingBuffer: true, toneMapping: THREE.ACESFilmicToneMapping }}>
        <color attach="background" args={["#1a1030"]} />
        <fog attach="fog" args={["#2a1a48", 14, 70]} />
        <hemisphereLight args={["#6a5ad8", "#1a1420", 0.9]} />
        <directionalLight position={[-6, 10, 6]} intensity={1.6} color="#b8a4ff" castShadow shadow-mapSize={[1024, 1024]} />
        <pointLight position={[4, 5, 3]} intensity={60} color="#ff8a3a" distance={20} />
        <CameraRig keys={KEYS} shakes={SHAKES} />
        <CitySkyline />
        <Ground />
        <StairSet />
        <Hero />
        {physics ? <Balls /> : null}
        <Burst at={[7, 4, 0]} startFrame={60} count={50} color="#ffd9a0" />
        {fx === "own" ? <PostFX /> : null}
        {fx === "vignette" ? (
          <EffectComposer multisampling={0} frameBufferType={THREE.UnsignedByteType}><Vignette eskil={false} offset={0.2} darkness={0.8} /></EffectComposer>
        ) : fx === "bloomplain" ? (
          <EffectComposer multisampling={0} frameBufferType={THREE.UnsignedByteType}><Bloom intensity={0.9} luminanceThreshold={0.8} /></EffectComposer>
        ) : fx === "bloom" ? (
          <EffectComposer multisampling={0}><Bloom intensity={0.9} luminanceThreshold={0.8} mipmapBlur /></EffectComposer>
        ) : fx ? (
          <EffectComposer multisampling={0}>
            <Bloom intensity={0.9} luminanceThreshold={0.8} mipmapBlur />
            <Vignette eskil={false} offset={0.2} darkness={0.8} />
          </EffectComposer>
        ) : null}
      </ThreeCanvas>
    </AbsoluteFill>
  );
};
