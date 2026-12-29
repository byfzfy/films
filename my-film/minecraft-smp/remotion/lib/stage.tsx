import { ThreeCanvas } from "@remotion/three";
import { useMemo } from "react";
import * as THREE from "three";
import { useVideoConfig } from "remotion";
import { CameraRig, type CamKey, type Shake } from "../../../src/three/camera";
import { MCPost, type Grade } from "./MCPost";
import { World } from "./world";

/** One shot = one Stage: canvas + camera rig + post. Lights and sets go in children. */
export const Stage: React.FC<{ keys: CamKey[]; shakes?: Shake[]; bg?: string; fog?: [string, number, number]; post?: React.ComponentProps<typeof MCPost>; grade?: Grade; children: React.ReactNode }> = ({
  keys, shakes, bg = "#05060c", fog, post = {}, grade, children,
}) => {
  const { width, height } = useVideoConfig();
  return (
    <ThreeCanvas width={width} height={height} shadows camera={{ fov: 40, position: [0, 3, 10], near: 0.1, far: 400 }} gl={{ antialias: true, preserveDrawingBuffer: true }}>
      <color attach="background" args={[bg]} />
      {fog && <fog attach="fog" args={fog} />}
      <CameraRig keys={keys} shakes={shakes} />
      {children}
      <MCPost {...post} grade={grade ?? post.grade} />
    </ThreeCanvas>
  );
};

/** Gradient sky dome (+ optional sun/moon disc). top/horizon colours, sun direction. Unlit, so it never needs lights. */
export const Sky: React.FC<{ top: string; horizon: string; bottom?: string; sunDir?: [number, number, number]; sunColor?: string; sunSize?: number; stars?: number }> = ({
  top, horizon, bottom = "#05050a", sunDir, sunColor = "#ffd890", sunSize = 0.03, stars = 0,
}) => {
  const mat = useMemo(() => new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, fog: false,
    uniforms: { t: { value: new THREE.Color(top) }, h: { value: new THREE.Color(horizon) }, b: { value: new THREE.Color(bottom) }, sd: { value: new THREE.Vector3(...(sunDir ?? [0, -1, 0])).normalize() }, sc: { value: new THREE.Color(sunColor) }, ss: { value: sunDir ? sunSize : 0 }, st: { value: stars } },
    vertexShader: `varying vec3 vD; void main(){ vD = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
    fragmentShader: `uniform vec3 t; uniform vec3 h; uniform vec3 b; uniform vec3 sd; uniform vec3 sc; uniform float ss; uniform float st; varying vec3 vD;
      float hs(vec3 p){ return fract(sin(dot(p, vec3(12.9898,78.233,37.719)))*43758.5453); }
      void main(){ float y = vD.y; vec3 c = y > 0. ? mix(h, t, pow(y, .55)) : mix(h, b, pow(-y, .4));
        float d = dot(vD, sd); c += sc * (smoothstep(1.-ss, 1.-ss*.6, d)*3. + pow(max(d,0.), 24.)*.6 + pow(max(d,0.),4.)*.15);
        vec3 q = floor(vD*300.); float s = step(1.-st*.004, hs(q)) * smoothstep(0.05,.3,y); c += vec3(s);
        gl_FragColor = vec4(c,1.); }`,
  }), [top, horizon, bottom, sunDir, sunColor, sunSize, stars]);
  return <mesh material={mat} scale={300}><sphereGeometry args={[1, 48, 24]} /></mesh>;
};

/* ---------------- Sets (deterministic worlds) ---------------- */

/**
 * Prison cell block. Corridor runs along +X (z -3..1, walk surface y = 1). Cells on +Z side behind bars at z = 2.
 * Cell i spans x = 5i+1 .. 5i+4, z = 3..7. Doors (bars, x = 5i+1..5i+4) are NOT in the world: draw <CellDoor> so they can move.
 */
export const buildPrison = (cells = 8) => {
  const w = new World();
  const L = cells * 5;
  w.box(-6, 0, -5, L + 6, 0, 9, "deepslate").sprinkle("deepslate", "cobble", 0.18, 4);
  w.box(-6, 1, -5, L + 6, 6, -5, "brick"); // south wall
  w.box(-6, 6, -5, L + 6, 6, 9, "deepslate"); // ceiling
  w.box(-6, 1, -5, -6, 5, 9, "brick"); w.box(L + 6, 1, -5, L + 6, 5, 9, "brick");
  for (let i = 0; i <= cells; i++) w.box(i * 5, 1, 2, i * 5, 5, 8, "brick"); // cell side walls
  w.box(0, 1, 8, L, 5, 8, "brick"); // back wall
  w.box(0, 5, 2, L, 5, 2, "brick"); // lintel over bars
  for (let i = 0; i < cells; i++) {
    w.box(i * 5 + 2, 3, 8, i * 5 + 3, 3, 8, "bars"); // tiny window
    w.set(i * 5 + 1, 1, 6, "planks"); w.set(i * 5 + 1, 1, 7, "planks"); // bed
  }
  w.sprinkle("brick", "stone", 0.06, 9).sprinkle("brick", "deepslate", 0.08, 11);
  return w;
};
export const CELL_CENTER = (i: number): [number, number, number] => [i * 5 + 2.5, 1, 5];

/** Long corridor for chases, with side pillars that pass the camera (parallax) and an iron gate at the end. */
export const buildCorridor = (len = 70) => {
  const w = new World();
  w.box(-4, 0, -4, len, 0, 4, "deepslate").sprinkle("deepslate", "cobble", 0.2, 6);
  w.box(-4, 1, -4, len, 5, -4, "brick"); w.box(-4, 1, 4, len, 5, 4, "brick");
  w.box(-4, 6, -4, len, 6, 4, "deepslate");
  for (let x = 0; x < len; x += 6) { w.box(x, 1, -3, x, 5, -3, "stone"); w.box(x, 1, 3, x, 5, 3, "stone"); w.box(x, 5, -3, x, 5, 3, "stone"); }
  w.sprinkle("brick", "deepslate", 0.1, 3);
  return w;
};

/** Ridge + valley for the army reveal: ridge along x at z = 0, valley floor y = 0 beyond (z < -6). */
export const buildValley = () => {
  const w = new World();
  w.terrain(-60, -90, 60, -6, -2, 2, 21, "grass", "dirt", "stone");
  w.terrain(-60, -5, 60, 14, 3, 2, 22, "grass", "dirt", "stone");
  // mountains behind the valley
  w.terrain(-70, -130, 70, -91, 10, 14, 23, "stone", "stone", "stone", 16);
  // fortress wall across the back of the valley with towers
  w.box(-40, -2, -84, 40, 9, -82, "brick").sprinkle("brick", "stone", 0.1, 5);
  for (let x = -40; x <= 40; x += 2) w.set(x, 10, -83, "brick");
  for (const x of [-40, -20, 0, 20, 40]) w.box(x - 2, -2, -86, x + 2, 15, -80, "deepslate");
  w.box(-4, -1, -82, 4, 6, -82, null); w.box(-4, -1, -82, 4, 6, -82, "bars");
  return w;
};

/** Dawn hill: grassy hilltop in front, the prison (dark block) far in the valley. */
export const buildDawnHill = () => {
  const w = new World();
  w.terrain(-40, -10, 40, 12, 2, 2, 31, "grass", "dirt", "stone");
  w.terrain(-90, -120, 90, -11, -12, 6, 32, "grass", "dirt", "stone");
  // the prison far away
  w.box(-14, -12, -80, 14, 4, -64, "deepslate");
  for (const [x, z] of [[-14, -80], [14, -80], [-14, -64], [14, -64]]) w.box(x - 1, -12, z - 1, x + 1, 12, z + 1, "brick");
  w.box(-1, 4, -73, 1, 18, -71, "brick"); // central watch tower
  return w;
};
