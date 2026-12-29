import { useMemo } from "react";
import * as THREE from "three";
import { blockTexture, faceTexture, type Face } from "./textures";

/**
 * ORIGINAL blocky character (8-unit head grid, 1.8 m tall). Not a Minecraft skin: colours and face are data.
 * Faces +Z. All motion comes in through `pose`, which callers compute from the frame (walkPose / runPose / custom).
 */
export type Pose = {
  legL?: number; legR?: number; armL?: number; armR?: number; // x rotations (rad), + = forward
  armLz?: number; armRz?: number; // sideways raise
  headYaw?: number; headPitch?: number; lean?: number; bob?: number; crouch?: number;
};
export type Look = {
  shirt: string; pants: string; shoes?: string; face: Face;
  helmet?: "iron" | "gold" | "none"; chest?: "iron" | "gold" | "none"; visor?: string; // glowing visor colour (guards)
  cape?: string; prisonStripes?: boolean;
};

const mat = (c: string, extra: Partial<THREE.MeshStandardMaterialParameters> = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: 0.85, ...extra });

export const walkPose = (frame: number, cycle = 12, amp = 0.55, phase = 0): Pose => {
  const t = ((frame + phase) / cycle) * Math.PI * 2;
  const s = Math.sin(t);
  return { legL: s * amp, legR: -s * amp, armL: -s * amp * 0.7, armR: s * amp * 0.7, bob: Math.abs(Math.cos(t)) * 0.05, lean: 0.03 };
};
export const runPose = (frame: number, cycle = 8, phase = 0): Pose => {
  const t = ((frame + phase) / cycle) * Math.PI * 2;
  const s = Math.sin(t);
  return { legL: s * 0.95, legR: -s * 0.95, armL: -s * 0.9, armR: s * 0.9, armLz: 0.15, armRz: 0.15, bob: Math.abs(Math.cos(t)) * 0.12, lean: 0.22 };
};
export const idlePose = (frame: number, seed = 0): Pose => ({
  armL: Math.sin(frame / 40 + seed) * 0.04, armR: -Math.sin(frame / 40 + seed) * 0.04, bob: Math.sin(frame / 25 + seed) * 0.008, headYaw: Math.sin(frame / 90 + seed) * 0.08,
});
export const mix = (a: Pose, b: Pose, t: number): Pose => {
  const k = Math.min(1, Math.max(0, t));
  const out: Pose = {};
  const keys = new Set([...Object.keys(a), ...Object.keys(b)]) as Set<keyof Pose>;
  keys.forEach((key) => { out[key] = (a[key] ?? 0) * (1 - k) + (b[key] ?? 0) * k; });
  return out;
};

export const Blocky: React.FC<{ look: Look; pose?: Pose; position?: [number, number, number]; rotY?: number; scale?: number; castShadow?: boolean }> = ({
  look, pose = {}, position = [0, 0, 0], rotY = 0, scale = 1, castShadow = true,
}) => {
  const M = useMemo(() => {
    const skin = look.face.skin;
    const faceMat = new THREE.MeshStandardMaterial({ map: faceTexture(look.face), roughness: 0.8 });
    const side = mat(skin), hair = mat(look.face.hair);
    // box faces order: +x, -x, +y, -y, +z (front), -z
    const head = [side, side, hair, side, faceMat, hair];
    const shirt = look.prisonStripes
      ? new THREE.MeshStandardMaterial({ map: stripes(look.shirt), roughness: 0.85 })
      : mat(look.shirt);
    const iron = new THREE.MeshStandardMaterial({ map: blockTexture(look.helmet === "gold" || look.chest === "gold" ? "gold" : "iron"), roughness: 0.4, metalness: 0.6 });
    return { head, shirt, pants: mat(look.pants), shoes: mat(look.shoes ?? "#2a2a30"), skin: side, iron, visor: look.visor ? new THREE.MeshStandardMaterial({ color: look.visor, emissive: look.visor, emissiveIntensity: 3, toneMapped: false }) : null, cape: look.cape ? mat(look.cape, { side: THREE.DoubleSide }) : null };
  }, [look]);
  const p = { legL: 0, legR: 0, armL: 0, armR: 0, armLz: 0, armRz: 0, headYaw: 0, headPitch: 0, lean: 0, bob: 0, crouch: 0, ...pose };
  const u = 1 / 8 * 0.45; // 1 skin pixel in world units (head = 8px = 0.45 m)
  const legH = 12 * u, bodyH = 12 * u;
  const hipY = legH - p.crouch * 0.15 + p.bob;
  return (
    <group position={position} rotation={[0, rotY, 0]} scale={scale}>
      <group position={[0, hipY, 0]}>
        {/* legs: pivot at the hip */}
        {[-1, 1].map((sd) => (
          <group key={sd} position={[sd * 2 * u, 0, 0]} rotation={[sd < 0 ? -p.legL : -p.legR, 0, 0]}>
            <mesh position={[0, -legH / 2 + 1.5 * u, 0]} material={M.pants} castShadow={castShadow}><boxGeometry args={[4 * u, legH - 3 * u, 4 * u]} /></mesh>
            <mesh position={[0, -legH + 1.5 * u, 0]} material={M.shoes} castShadow={castShadow}><boxGeometry args={[4.05 * u, 3 * u, 4.05 * u]} /></mesh>
          </group>
        ))}
        {/* torso leans from the hip */}
        <group rotation={[p.lean, 0, 0]}>
          <mesh position={[0, bodyH / 2, 0]} material={M.shirt} castShadow={castShadow}><boxGeometry args={[8 * u, bodyH, 4 * u]} /></mesh>
          {look.chest && look.chest !== "none" && (
            <mesh position={[0, bodyH * 0.55, 0]} material={M.iron} castShadow={castShadow}><boxGeometry args={[8.8 * u, bodyH * 0.8, 4.8 * u]} /></mesh>
          )}
          {M.cape && (
            <mesh position={[0, bodyH * 0.45, -2.6 * u]} rotation={[0.12 + Math.abs(p.legL) * 0.3, 0, 0]} material={M.cape}><boxGeometry args={[8 * u, bodyH * 1.2, 0.6 * u]} /></mesh>
          )}
          {/* arms: pivot at the shoulder */}
          {[-1, 1].map((sd) => (
            <group key={sd} position={[sd * 6 * u, bodyH - 2 * u, 0]} rotation={[sd < 0 ? -p.armL : -p.armR, 0, sd * (sd < 0 ? p.armLz : p.armRz)]}>
              <mesh position={[0, -4 * u, 0]} material={M.shirt} castShadow={castShadow}><boxGeometry args={[4 * u, 8 * u, 4 * u]} /></mesh>
              <mesh position={[0, -10 * u, 0]} material={M.skin} castShadow={castShadow}><boxGeometry args={[3.9 * u, 4 * u, 3.9 * u]} /></mesh>
            </group>
          ))}
          {/* head: pivot at the neck, lags the body via headYaw */}
          <group position={[0, bodyH, 0]} rotation={[p.headPitch, p.headYaw, 0]}>
            <mesh position={[0, 4 * u, 0]} material={M.head} castShadow={castShadow}><boxGeometry args={[8 * u, 8 * u, 8 * u]} /></mesh>
            {look.helmet && look.helmet !== "none" && (
              <mesh position={[0, 5.2 * u, -0.2 * u]} material={M.iron} castShadow={castShadow}><boxGeometry args={[9 * u, 6.4 * u, 8.8 * u]} /></mesh>
            )}
            {M.visor && <mesh position={[0, 4 * u, 4.55 * u]} material={M.visor}><boxGeometry args={[7 * u, 1.1 * u, 0.3 * u]} /></mesh>}
          </group>
        </group>
      </group>
    </group>
  );
};

const stripeCache = new Map<string, THREE.DataTexture>();
const stripes = (c: string) => {
  const hit = stripeCache.get(c); if (hit) return hit;
  const col = new THREE.Color(c);
  const d = new Uint8Array(8 * 8 * 4);
  for (let y = 0; y < 8; y++) for (let x = 0; x < 8; x++) {
    const i = (y * 8 + x) * 4, on = Math.floor(y / 2) % 2 === 0;
    const k = on ? 1 : 0.28;
    d[i] = col.r * 255 * k; d[i + 1] = col.g * 255 * k; d[i + 2] = col.b * 255 * k; d[i + 3] = 255;
  }
  const t = new THREE.DataTexture(d, 8, 8); t.magFilter = THREE.NearestFilter; t.minFilter = THREE.NearestFilter; t.colorSpace = THREE.SRGBColorSpace; t.needsUpdate = true;
  stripeCache.set(c, t); return t;
};

/** Ready-made cast for the prison episode (original designs). */
export const CAST = {
  hero: { shirt: "#d98a2b", pants: "#3b3f58", face: { skin: "#d9a77a", eye: "#3a6fd8", hair: "#3a2516", brow: "flat", mouth: "line" }, prisonStripes: true } as Look,
  ally: { shirt: "#5aa36a", pants: "#2e3346", face: { skin: "#b88660", eye: "#2f8a4a", hair: "#151018", brow: "flat", mouth: "smile" }, prisonStripes: true } as Look,
  guard: { shirt: "#2b2f3a", pants: "#1c1f28", face: { skin: "#c49a74", eye: "#222", hair: "#111", brow: "angry" }, helmet: "iron", chest: "iron", visor: "#ff3030" } as Look,
  warden: { shirt: "#3a1830", pants: "#17121c", face: { skin: "#a9805e", eye: "#c8a030", hair: "#d8d8e0", brow: "angry", mouth: "frown" }, chest: "gold", cape: "#6a1020" } as Look,
  soldier: { shirt: "#5a2a2a", pants: "#2a1818", face: { skin: "#c49a74", eye: "#222", hair: "#222", brow: "angry" }, helmet: "iron", chest: "iron", visor: "#ffb020" } as Look,
};

/** World position of a hand (approx. palm) for props: side +1 = the +X-local arm (armR), -1 = armL. */
export const handPos = (pos: [number, number, number], rotY: number, side: 1 | -1, arm: number, crouch = 0, lean = 0): [number, number, number] => {
  const u = (1 / 8) * 0.45;
  const hipY = 12 * u - crouch * 0.15;
  const sy = hipY + 12 * u - 2 * u, L = 10.5 * u;
  const a = arm + lean;
  const lx = side * 6 * u, ly = sy - L * Math.cos(a), lz = L * Math.sin(a) + Math.sin(lean) * sy * 0.5;
  const c = Math.cos(rotY), s2 = Math.sin(rotY);
  return [pos[0] + lx * c + lz * s2, pos[1] + ly, pos[2] - lx * s2 + lz * c];
};
