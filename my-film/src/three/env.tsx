import { useMemo } from "react";
import * as THREE from "three";
import { mulberry32 } from "./rng";

/** Procedural dusk city + concrete stair set (no downloaded assets). All geometry from a seed. */
export const StairSet: React.FC<{ steps?: number; rise?: number; glow?: string }> = ({ steps = 16, rise = 0.5, glow = "#ff7a1a" }) => {
  const parts = useMemo(() => Array.from({ length: steps }, (_, i) => i), [steps]);
  return (
    <group>
      {parts.map((i) => (
        <group key={i}>
          <mesh position={[i + 0.5, (rise * (i + 1)) / 2, 0]} castShadow receiveShadow>
            <boxGeometry args={[1, rise * (i + 1), 3]} />
            <meshStandardMaterial color="#6b6460" roughness={0.9} />
          </mesh>
          <mesh position={[i + 0.06, rise * (i + 1) + 0.012, 0]}>
            <boxGeometry args={[0.07, 0.03, 2.9]} />
            <meshStandardMaterial color={glow} emissive={glow} emissiveIntensity={3} toneMapped={false} />
          </mesh>
        </group>
      ))}
    </group>
  );
};

export const CitySkyline: React.FC<{ seed?: number; count?: number; z?: number; width?: number }> = ({ seed = 4, count = 40, z = -30, width = 120 }) => {
  const b = useMemo(() => {
    const r = mulberry32(seed);
    return Array.from({ length: count }, (_, i) => {
      const w = 2 + r() * 5, h = 6 + r() * 26;
      const wins = Array.from({ length: Math.floor(h * w * 0.5) }, () => ({ x: (r() - 0.5) * (w - 0.6), y: r() * (h - 1) + 0.5, on: r() > 0.45 }));
      return { x: (i / count - 0.5) * width, w, h, wins };
    });
  }, [seed, count, width]);
  return (
    <group position={[0, 0, z]}>
      {b.map((q, i) => (
        <group key={i} position={[q.x, 0, 0]}>
          <mesh position={[0, q.h / 2, 0]}><boxGeometry args={[q.w, q.h, 2]} /><meshStandardMaterial color="#120f22" roughness={1} /></mesh>
          {q.wins.filter((w) => w.on).slice(0, 40).map((w, j) => (
            <mesh key={j} position={[w.x, w.y, 1.02]}><planeGeometry args={[0.35, 0.5]} /><meshBasicMaterial color="#ffd27a" toneMapped={false} /></mesh>
          ))}
        </group>
      ))}
    </group>
  );
};

export const Ground: React.FC<{ size?: number; color?: string }> = ({ size = 200, color = "#14121c" }) => (
  <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.01, 0]} receiveShadow>
    <planeGeometry args={[size, size]} />
    <meshStandardMaterial color={color} roughness={0.55} metalness={0.1} />
  </mesh>
);
export const fogFor = (color = "#1a1230", near = 6, far = 60) => new THREE.Fog(color, near, far);
