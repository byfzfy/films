import { useLayoutEffect, useMemo, useRef } from "react";
import * as THREE from "three";
import { mulberry32 } from "../../../src/three/rng";
import { blockTexture, emissiveOf, isCutout, type BlockKind } from "./textures";
import type { World } from "./world";

/**
 * Renders a World as one InstancedMesh per block kind (fast: thousands of blocks in a few draw calls).
 * Per-instance brightness varies +-6% (seeded) so walls never look like repeated wallpaper.
 * `reveal` (0..1) builds the world bottom-up for "construction" shots; `revealFrom` sets the origin.
 */
export const Voxels: React.FC<{ world: World; seed?: number; reveal?: number; castShadow?: boolean; hide?: (b: { x: number; y: number; z: number }) => boolean }> = ({
  world, seed = 5, reveal = 1, castShadow = true, hide,
}) => {
  const groups = useMemo(() => {
    const g = new Map<BlockKind, { x: number; y: number; z: number }[]>();
    for (const b of world.visible()) {
      if (hide?.(b)) continue;
      if (!g.has(b.k)) g.set(b.k, []);
      g.get(b.k)!.push(b);
    }
    return [...g.entries()];
  }, [world, hide]);
  const ys = useMemo(() => {
    let lo = Infinity, hi = -Infinity;
    for (const [, l] of groups) for (const b of l) { lo = Math.min(lo, b.y); hi = Math.max(hi, b.y); }
    return { lo, hi };
  }, [groups]);
  return (
    <group>
      {groups.map(([k, list]) => (
        <KindMesh key={k} kind={k} list={list} seed={seed} reveal={reveal} lo={ys.lo} hi={ys.hi} castShadow={castShadow} />
      ))}
    </group>
  );
};

const geo = new THREE.BoxGeometry(1, 1, 1);

const KindMesh: React.FC<{ kind: BlockKind; list: { x: number; y: number; z: number }[]; seed: number; reveal: number; lo: number; hi: number; castShadow: boolean }> = ({
  kind, list, seed, reveal, lo, hi, castShadow,
}) => {
  const ref = useRef<THREE.InstancedMesh>(null);
  const mat = useMemo(() => {
    const tex = blockTexture(kind, seed);
    const em = emissiveOf(kind);
    return new THREE.MeshStandardMaterial({
      map: tex, roughness: kind === "iron" || kind === "gold" ? 0.45 : 0.92, metalness: kind === "iron" || kind === "gold" ? 0.5 : 0,
      transparent: kind === "glass" || kind === "water", opacity: kind === "water" ? 0.8 : 1,
      alphaTest: isCutout(kind) && kind !== "glass" ? 0.5 : 0, side: isCutout(kind) ? THREE.DoubleSide : THREE.FrontSide,
      emissive: em ? new THREE.Color("#ffffff") : new THREE.Color("#000000"), emissiveMap: em ? tex : null, emissiveIntensity: em,
    });
  }, [kind, seed]);
  useLayoutEffect(() => {
    const m = ref.current; if (!m) return;
    const r = mulberry32(seed + kind.length * 17);
    const o = new THREE.Object3D(), c = new THREE.Color();
    const cut = lo + (hi - lo + 1) * reveal;
    list.forEach((b, i) => {
      const shown = b.y < cut;
      const pop = shown ? Math.min(1, (cut - b.y) * 1.5) : 0; // last row pops in with a quick scale
      o.position.set(b.x + 0.5, b.y + 0.5 - (1 - pop) * 0.4, b.z + 0.5);
      o.scale.setScalar(pop);
      o.updateMatrix(); m.setMatrixAt(i, o.matrix);
      const v = 0.94 + r() * 0.12; c.setRGB(v, v, v); m.setColorAt(i, c);
    });
    m.instanceMatrix.needsUpdate = true;
    if (m.instanceColor) m.instanceColor.needsUpdate = true;
  }, [list, seed, kind, reveal, lo, hi]);
  return <instancedMesh ref={ref} args={[geo, mat, list.length]} castShadow={castShadow && !isCutout(kind)} receiveShadow frustumCulled={false} />;
};
