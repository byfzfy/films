import { useMemo, useRef } from "react";
import * as THREE from "three";
import { useCurrentFrame } from "remotion";
import { Character } from "../../three/Character";
import { Burst } from "../../three/fx";
import { mulberry32, smooth } from "../../three/rng";
import { DROP, ECHO_SEGS, EMBER_SEGS, RISE, STEPS, bodyZ, dawn, echoOpacity, echoScale, echoX, emberX, emberYaw, lantern, surface } from "./timeline";

const Stairs: React.FC = () => {
  const r = useMemo(() => mulberry32(3), []);
  const items = useMemo(() => Array.from({ length: STEPS }, (_, i) => ({ i, tone: 0.82 + r() * 0.3 })), [r]);
  return (
    <group>
      {items.map(({ i, tone }) => (
        <group key={i}>
          <mesh position={[i + 0.5, (RISE * (i + 1)) / 2, 0]} castShadow receiveShadow>
            <boxGeometry args={[1, RISE * (i + 1), 3]} />
            <meshStandardMaterial color={new THREE.Color("#7a6f68").multiplyScalar(tone)} roughness={0.92} />
          </mesh>
          <mesh position={[i + 0.05, RISE * (i + 1) + 0.014, 0]}>
            <boxGeometry args={[0.07, 0.03, 2.9]} />
            <meshStandardMaterial color="#ff9a30" emissive="#ff7a10" emissiveIntensity={2.6} toneMapped={false} />
          </mesh>
          {i % 2 === 0 ? (
            <group position={[i + 0.5, RISE * (i + 1), 1.38]}>
              <mesh position={[0, 0.45, 0]} castShadow><boxGeometry args={[0.09, 0.9, 0.09]} /><meshStandardMaterial color="#2b2430" roughness={0.6} metalness={0.4} /></mesh>
              <mesh position={[0, 0.92, 0]}><sphereGeometry args={[0.07, 10, 8]} /><meshStandardMaterial color="#c9a45a" metalness={0.7} roughness={0.3} /></mesh>
            </group>
          ) : null}
        </group>
      ))}
      <mesh position={[STEPS / 2, RISE * (STEPS / 2) + 0.95, 1.38]} rotation={[0, 0, Math.atan2(RISE * STEPS, STEPS)]}>
        <boxGeometry args={[Math.hypot(STEPS, RISE * STEPS), 0.06, 0.07]} />
        <meshStandardMaterial color="#2b2430" metalness={0.5} roughness={0.5} />
      </mesh>
    </group>
  );
};

const Tower: React.FC = () => {
  const spec = useMemo(() => {
    const r = mulberry32(11);
    return Array.from({ length: 130 }, () => ({ x: -6 + r() * 84, y: r() * 52 + 1, w: 0.5 + r() * 0.8, warm: r() > 0.4, on: r() > 0.3 }));
  }, []);
  return (
    <group>
      <mesh position={[34, 24, -3.2]} receiveShadow><boxGeometry args={[100, 70, 0.6]} /><meshStandardMaterial color="#1a1426" roughness={0.95} /></mesh>
      {Array.from({ length: 22 }, (_, k) => (
        <mesh key={k} position={[-4 + k * 4, 24, -2.6]} castShadow><boxGeometry args={[0.7, 70, 0.9]} /><meshStandardMaterial color="#231a33" roughness={0.9} /></mesh>
      ))}
      {spec.filter((s) => s.on).map((s, i) => (
        <mesh key={i} position={[s.x, s.y, -2.62]}>
          <boxGeometry args={[s.w, s.w * 1.7, 0.05]} />
          <meshStandardMaterial color={s.warm ? "#ffb347" : "#6aa6ff"} emissive={s.warm ? "#ff8a1a" : "#3a7bff"} emissiveIntensity={1.6} toneMapped={false} />
        </mesh>
      ))}
    </group>
  );
};

const Motes: React.FC<{ cx: number; cy: number }> = ({ cx, cy }) => {
  const f = useCurrentFrame();
  const ref = useRef<THREE.InstancedMesh>(null);
  const base = useMemo(() => { const r = mulberry32(21); return Array.from({ length: 90 }, () => ({ x: (r() - 0.5) * 16, y: (r() - 0.3) * 7, z: (r() - 0.5) * 8, p: r() * 9, s: 0.02 + r() * 0.035 })); }, []);
  useMemo(() => null, []);
  const o = new THREE.Object3D();
  if (ref.current) {
    base.forEach((b, i) => { o.position.set(cx + b.x + Math.sin(f * 0.02 + b.p) * 0.4, cy + b.y + ((f * 0.01 + b.p) % 3) * 0.4, b.z + Math.cos(f * 0.017 + b.p) * 0.3); o.scale.setScalar(b.s); o.updateMatrix(); ref.current!.setMatrixAt(i, o.matrix); });
    ref.current.instanceMatrix.needsUpdate = true;
  }
  return (<instancedMesh ref={ref} args={[undefined, undefined, 90]} frustumCulled={false}><sphereGeometry args={[1, 6, 5]} /><meshBasicMaterial color="#ffd9a0" toneMapped={false} /></instancedMesh>);
};

export const GateWorld: React.FC = () => {
  const f = useCurrentFrame();
  const ex = emberX(f), ez = bodyZ(ex);
  const es = echoScale(f), kx = echoX(f), kz = bodyZ(kx);
  const d = dawn(f);
  const skyCol = new THREE.Color("#0c0818").lerp(new THREE.Color("#ff9a58"), d);
  const fogCol = new THREE.Color("#1a1030").lerp(new THREE.Color("#e8905a"), d * 0.9);
  const lan = lantern(f);
  const target = useMemo(() => new THREE.Object3D(), []);
  target.position.set(ex, ez, 0);
  const echoPulse = f < DROP ? 40 + 40 * es : 20;
  const sunY = 12 + 38 * smooth((f - 1300) / 300);
  return (
    <>
      <color attach="background" args={[skyCol.getStyle()]} />
      <fog attach="fog" args={[fogCol.getStyle(), 9, 46]} />
      <hemisphereLight args={[new THREE.Color("#4a3c9a").lerp(new THREE.Color("#ffc890"), d).getStyle(), "#1a1018", 0.9 + 0.7 * d]} />
      <primitive object={target} />
      <directionalLight position={[ex - 5, ez + 11, 7]} target={target} intensity={1.0 + 1.4 * d} color={new THREE.Color("#8ea6ff").lerp(new THREE.Color("#ffd2a0"), d).getStyle()} castShadow shadow-mapSize={[1024, 1024]} shadow-camera-left={-12} shadow-camera-right={12} shadow-camera-top={12} shadow-camera-bottom={-12} shadow-camera-near={1} shadow-camera-far={40} shadow-bias={-0.0005} />
      <pointLight position={[kx, kz + 3.2 * es, 2.5]} intensity={echoPulse * (1 + 3 * (f < DROP ? 1 : 0))} color="#8b5cff" distance={16} decay={1.5} />
      <Tower />
      <Stairs />
      <mesh position={[ex, -3, -40]}>
        <planeGeometry args={[240, 160]} />
        <meshBasicMaterial color={skyCol.getStyle()} />
      </mesh>
      <mesh position={[78, sunY, -36]}><circleGeometry args={[9, 40]} /><meshBasicMaterial color="#ffe0a0" toneMapped={false} transparent opacity={smooth((f - 1320) / 120)} /></mesh>
      <Motes cx={ex} cy={ez} />
      <Character who="ember" segs={EMBER_SEGS} position={[ex, ez, 0.1]} rotationY={emberYaw(f)} scale={1.0} lantern={lan} />
      <Character who="echo" segs={ECHO_SEGS} position={[kx, kz, -0.2]} rotationY={-0.35} scale={es} opacity={echoOpacity(f)} />
      <Burst at={[ex, ez + 1, 0.3]} startFrame={DROP} count={60} speed={6} life={36} size={0.045} color="#ffd48a" emissive={3} gravity={-4} up={3} seed={5} />
      <Burst at={[ex, ez + 0.1, 0.3]} startFrame={DROP + 2} count={24} speed={5} life={30} size={0.06} color="#8b5cff" emissive={3} gravity={-2} up={1} seed={8} />
      <Burst at={[ex - 0.5, surface(ex), 0.4]} startFrame={1052} count={26} speed={3} life={28} size={0.09} color="#b8a898" emissive={0.3} gravity={-9} up={1.4} seed={13} />
    </>
  );
};
