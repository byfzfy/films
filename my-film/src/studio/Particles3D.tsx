import React, { useLayoutEffect, useMemo } from "react";
import { AbsoluteFill, useVideoConfig } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { camAt, useTick } from "./tick";

/** Three.js light and particle layer on top of Blender pictures. The camera comes frame by frame from the Blender render (camera.json: x, y, z, quaternion, vertical field of view), so sparks and dust sit in the same space.
 *  Blender coordinates (x right, y away, z up) go in; everything is a pure function of the frame. */
export type Cam = number[][];
export type Burst = { f: number; p: [number, number, number]; kind: "slam" | "snap" | "catch" | "suck" | "rise" | "touch" | "lamp" };
export type Air = "embers" | "dust" | "motes" | "none";
const h = (n: number) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
type P = [number, number, number, number, number, number, number]; // x y z size r g b (Blender space)
const KIND: Record<Burst["kind"], { n: number; life: number; c: [number, number, number]; v: number; g: number; s: number }> = {
  slam: { n: 46, life: 22, c: [0.95, 0.82, 0.6], v: 2.6, g: -4.5, s: 0.05 }, snap: { n: 60, life: 24, c: [0.35, 0.75, 1], v: 2.2, g: -1.2, s: 0.045 }, catch: { n: 54, life: 26, c: [0.5, 0.8, 1], v: 2.4, g: -1.5, s: 0.05 },
  suck: { n: 70, life: 44, c: [1, 0.3, 0.42], v: 1.5, g: 0, s: 0.05 }, rise: { n: 80, life: 40, c: [1, 0.26, 0.4], v: 1.2, g: 1.6, s: 0.055 }, touch: { n: 34, life: 26, c: [0.45, 0.8, 1], v: 0.9, g: 0.6, s: 0.045 }, lamp: { n: 22, life: 26, c: [1, 0.7, 0.3], v: 0.9, g: 0.9, s: 0.035 },
};
const collect = (f: number, air: Air, c: number[], bursts: Burst[]): P[] => {
  const o: P[] = [], cx = c[0], cy = -c[2], t = f / 30;
  if (air !== "none") {
    const N = air === "embers" ? 90 : air === "dust" ? 46 : 38;
    for (let i = 0; i < N; i++) {
      const a = h(i), b = h(i + 91), d = h(i + 173), sp = air === "embers" ? 0.5 + d * 0.9 : 0.06 + d * 0.1, H = air === "embers" ? 4.2 : 3.4;
      const z = (((b * H + t * sp) % H) + H) % H, x = cx + (a - 0.5) * 6 + 0.25 * Math.sin(t * (0.7 + d) + i), y = cy + 1.6 + d * 6.5, fl = 0.55 + 0.45 * Math.sin(t * (3 + 5 * a) + i * 2), edge = Math.min(1, z / 0.4, (H - z) / 0.7);
      if (air === "embers") o.push([x, y, z, 0.018 + 0.022 * a, 1 * fl * edge, (0.35 + 0.25 * b) * fl * edge, 0.08 * edge]);
      else if (air === "dust") o.push([x, y, z, 0.014 + 0.014 * a, 0.3 * edge * fl, 0.27 * edge * fl, 0.19 * edge * fl]);
      else o.push([x, y, z, 0.014 + 0.014 * a, 0.5 * edge * fl, 0.34 * edge * fl, 0.14 * edge * fl]);
    }
  }
  bursts.forEach((q, j) => {
    const k = KIND[q.kind], u = f - q.f; if (u < 0 || u > k.life) return;
    for (let i = 0; i < k.n; i++) {
      const s0 = i * 7 + j * 131, a = h(s0) * Math.PI * 2, e = h(s0 + 1), sp = k.v * (0.35 + 0.9 * h(s0 + 2)), L = k.life * (0.55 + 0.45 * h(s0 + 3)); if (u > L) continue;
      const v = u / 30, w = 1 - u / L; let x: number, y: number, z: number;
      if (q.kind === "suck") { const r = sp * w * w; x = q.p[0] + Math.cos(a + u * 0.12) * r; y = q.p[1] + Math.sin(a + u * 0.12) * r * 0.5; z = q.p[2] + e * 2.6 * w; }
      else { const dr = 1 - Math.exp(-2.6 * v); x = q.p[0] + (Math.cos(a) * sp * dr) / 1.6; y = q.p[1] + (Math.sin(a) * sp * dr) / 3; z = Math.max(0.02, q.p[2] + (e * sp * dr) / 1.3 + 0.5 * k.g * v * v); }
      o.push([x, y, z, k.s * (0.5 + 0.8 * h(s0 + 4)) * (0.4 + 0.6 * w), k.c[0] * w, k.c[1] * w, k.c[2] * w]);
    }
  });
  return o;
};
const VS = "attribute float size; attribute vec3 tint; varying vec3 vC; uniform float px; void main(){ vC = tint; vec4 m = modelViewMatrix * vec4(position, 1.); gl_Position = projectionMatrix * m; gl_PointSize = clamp(size * px / max(.2, -m.z), 0., 90.); }";
const FS = "varying vec3 vC; void main(){ float d = length(gl_PointCoord - .5) * 2.; float a = exp(-d * d * 7.) + .35 * exp(-d * d * 2.2) * (1. - smoothstep(.7, 1., d)); gl_FragColor = vec4(vC * a * 1.5, 1.); }";
const Scene: React.FC<{ cam: Cam; air: Air; bursts: Burst[] }> = ({ cam, air, bursts }) => {
  const f = useTick(); const { height } = useVideoConfig(); const camera = useThree((s) => s.camera) as THREE.PerspectiveCamera;
  const c = camAt(cam, f);
  const mat = useMemo(() => new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: FS, uniforms: { px: { value: 1 } }, blending: THREE.AdditiveBlending, depthTest: false, depthWrite: false, transparent: true }), []);
  useLayoutEffect(() => { camera.position.set(c[0], c[1], c[2]); camera.quaternion.set(c[3], c[4], c[5], c[6]); camera.fov = c[7]; camera.near = 0.05; camera.far = 100; camera.updateProjectionMatrix(); camera.updateMatrixWorld(); });
  mat.uniforms.px.value = height / (2 * Math.tan((c[7] * Math.PI) / 360)) * 2.2;
  const geo = useMemo(() => { const P = collect(f, air, c, bursts), g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(P.flatMap((p) => [p[0], p[2], -p[1]]), 3)); g.setAttribute("size", new THREE.Float32BufferAttribute(P.map((p) => p[3]), 1)); g.setAttribute("tint", new THREE.Float32BufferAttribute(P.flatMap((p) => [p[4], p[5], p[6]]), 3)); return g; }, [f, air, c, bursts]);
  return <points geometry={geo} material={mat} frustumCulled={false} />;
};
export const Particles3D: React.FC<{ cam: Cam; air: Air; bursts: Burst[] }> = (p) => {
  const { width, height } = useVideoConfig();
  return <AbsoluteFill style={{ mixBlendMode: "screen" }}><ThreeCanvas width={width} height={height} gl={{ alpha: false, antialias: false }} flat linear><color attach="background" args={["#000000"]} /><Scene {...p} /></ThreeCanvas></AbsoluteFill>;
};
