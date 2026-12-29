import { useMemo } from "react";
import * as THREE from "three";
import { blockTexture } from "../lib/textures";
import { Torch, LightShaft, Dust } from "../lib/fx3d";
import { buildPrison } from "../lib/stage";
import { Voxels } from "../lib/Voxels";

export const PRISON = buildPrison(8);

/** Night prison lighting: cold moon fill through windows, warm torches in the corridor (light only from objects). */
export const PrisonLights: React.FC<{ shafts?: number[]; torchX?: number[]; dust?: boolean; lantern?: number[] }> = ({ lantern = [2.5, 17.5], shafts = [0, 1], torchX = [-2, 5.5, 12.5, 19.5, 26.5, 33.5], dust = true }) => (
  <group>
    <hemisphereLight args={["#3a4a78", "#0a0810", 0.35]} />
    <directionalLight position={[10, 14, 30]} intensity={0.35} color="#8fa8ff" castShadow shadow-mapSize={[2048, 2048]} shadow-camera-left={-30} shadow-camera-right={30} shadow-camera-top={20} shadow-camera-bottom={-20} />
    {torchX.map((x, i) => <Torch key={i} at={[x, 3.2, -4.4]} seed={i + 1} intensity={30} dist={12} />)}
    {lantern.map((x, i) => <Torch key={"l" + i} at={[x, 4.4, -0.6]} seed={i + 20} intensity={22} dist={9} />)}
    {shafts.map((i) => (
      <group key={i}>
        <LightShaft from={[i * 5 + 2.9, 3.6, 8]} to={[i * 5 + 2.6, 1, 4.2]} radius={1.1} color="#a8c0ff" strength={0.2} />
        <SpotAt from={[i * 5 + 2.9, 3.6, 8.4]} to={[i * 5 + 2.6, 1, 4.2]} angle={0.35} intensity={18} distance={10} color="#a8c0ff" />
      </group>
    ))}
    {dust && <Dust center={[2.6, 2.3, 5]} size={[3, 2.5, 4]} count={90} color="#c8d8ff" />}
  </group>
);

export const PrisonSet: React.FC = () => <Voxels world={PRISON} />;

/** Sliding bar door of cell i. open 0..1 slides it into the wall (+X). */
export const CellDoor: React.FC<{ i: number; open?: number }> = ({ i, open = 0 }) => {
  const mat = useMemo(() => new THREE.MeshStandardMaterial({ map: blockTexture("bars"), alphaTest: 0.5, side: THREE.DoubleSide, roughness: 0.5, metalness: 0.6 }), []);
  return (
    <group position={[i * 5 + 1 + open * 3.6, 1, 2]}>
      {[0, 1, 2, 3].map((x) => [0, 1, 2, 3].map((y) => (
        <mesh key={`${x}${y}`} position={[x + 0.5, y + 0.5, 0.5]} material={mat}><boxGeometry args={[1, 1, 0.12]} /></mesh>
      )))}
      {/* lock box */}
      <mesh position={[3.7, 1.6, 0.5]} castShadow><boxGeometry args={[0.28, 0.36, 0.3]} /><meshStandardMaterial color="#3a3a42" metalness={0.7} roughness={0.4} /></mesh>
      <mesh position={[3.7, 1.62, 0.66]}><boxGeometry args={[0.08, 0.08, 0.02]} /><meshBasicMaterial color="#ffcc55" toneMapped={false} /></mesh>
    </group>
  );
};

/** The "banner key": a small banner on a pole (story prop). Held in hand or lying on the floor. */
export const BannerKey: React.FC<{ position?: [number, number, number]; rotation?: [number, number, number]; scale?: number; color?: string }> = ({ position = [0, 0, 0], rotation = [0, 0, 0], scale = 1, color = "#c8a030" }) => (
  <group position={position} rotation={rotation} scale={scale}>
    <mesh position={[0, 0.3, 0]}><boxGeometry args={[0.04, 0.6, 0.04]} /><meshStandardMaterial color="#5a3d22" /></mesh>
    <mesh position={[0.11, 0.46, 0]}><boxGeometry args={[0.2, 0.26, 0.015]} /><meshStandardMaterial color={color} emissive={color} emissiveIntensity={0.5} /></mesh>
    <mesh position={[0.11, 0.46, 0.009]}><boxGeometry args={[0.07, 0.07, 0.005]} /><meshBasicMaterial color="#20142a" /></mesh>
  </group>
);

/** Sitting pose helper (legs forward, hips down). */
export const SIT = { legL: 1.45, legR: 1.35, crouch: 3.0, armL: 0.5, armR: 0.4 };

/** Spot light aimed at a point (target added to the scene so its matrix updates). */
export const SpotAt: React.FC<{ from: [number, number, number]; to: [number, number, number]; angle?: number; intensity?: number; distance?: number; color?: string; shadow?: boolean }> = ({ from, to, angle = 0.4, intensity = 20, distance = 20, color = "#ffffff", shadow = false }) => {
  const tgt = useMemo(() => new THREE.Object3D(), []);
  tgt.position.set(...to);
  return (
    <group>
      <primitive object={tgt} />
      <spotLight position={from} target={tgt} angle={angle} penumbra={0.6} intensity={intensity} distance={distance} decay={1.3} color={color} castShadow={shadow} />
    </group>
  );
};
