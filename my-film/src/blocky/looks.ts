/** Light, sky and colour of a scene. One look per shot; all values are our own. */
import * as THREE from "three";
import { V3 } from "./math";
import { LOOKS } from "./names";

export type LookP = {
  /** sky from top to horizon, the glow round the sun, how many clouds (0..1), their colours, stars */
  sky: { top: string; mid: string; low: string; glow: string; gk: number; clouds: number; cl: string; cd: string; stars?: number };
  /** where the sun or main light comes from (x right, y away, z up) */
  sun: { from: V3; col: string; k: number; soft: number }; hemi: { up: string; down: string; k: number }; /** weak light from the camera, so a face never drowns in the dark */ fill: [string, number]; env: number;
  fog: [string, number]; rim: [string, number]; exp: number; bloom: [number, number, number]; ao: number;
  grade: { sat: number; con: number; lift: V3; gain: V3; vig: number };
  /** lamps, lit windows and rain on the ground: 0..1 */
  lamp: number; wet: number;
};
export const looks: Record<(typeof LOOKS)[number], LookP> = {
  class: { sky: { top: "#5fa8e8", mid: "#a9d6f5", low: "#e8f4ff", glow: "#fff2cc", gk: 0.5, clouds: 0.4, cl: "#ffffff", cd: "#b9cde0" }, sun: { from: [-0.86, -0.22, 0.6], col: "#ffe2b0", k: 5.2, soft: 3 }, hemi: { up: "#e6ecff", down: "#c8ab8c", k: 1.7 }, fill: ["#fff0dc", 0.75], env: 0.4, fog: ["#e6dcc8", 0.004], rim: ["#bcd8ff", 0.5], exp: 0.92, bloom: [0.16, 0.6, 1.5], ao: 0.9, grade: { sat: 1.06, con: 1.04, lift: [0.004, 0.004, 0.012], gain: [1.02, 1, 0.97], vig: 0.28 }, lamp: 0.55, wet: 0 },
  day: { sky: { top: "#2f86e0", mid: "#7cc0f4", low: "#d9f0ff", glow: "#fff4d0", gk: 0.6, clouds: 0.5, cl: "#ffffff", cd: "#a9c2dc" }, sun: { from: [-0.55, -0.62, 0.72], col: "#fff0d2", k: 3.6, soft: 2.5 }, hemi: { up: "#b8dcff", down: "#8a9a62", k: 1.0 }, fill: ["#ffffff", 0.5], env: 0.45, fog: ["#c3e2f8", 0.0085], rim: ["#d6ecff", 0.55], exp: 0.92, bloom: [0.16, 0.6, 1.4], ao: 0.95, grade: { sat: 1.14, con: 1.08, lift: [0, 0.002, 0.01], gain: [1.01, 1, 0.99], vig: 0.26 }, lamp: 0, wet: 0 },
  gold: { sky: { top: "#3d4f9a", mid: "#e58f6b", low: "#ffd08a", glow: "#ffcf7a", gk: 1.5, clouds: 0.55, cl: "#ffc79a", cd: "#8a5f8c" }, sun: { from: [-0.8, -0.42, 0.34], col: "#ffb066", k: 4.4, soft: 3 }, hemi: { up: "#9a9ad8", down: "#7a5a4a", k: 0.95 }, fill: ["#ffd9b8", 0.6], env: 0.4, fog: ["#eba981", 0.012], rim: ["#ffb87a", 0.9], exp: 0.95, bloom: [0.26, 0.7, 1.3], ao: 0.95, grade: { sat: 1.12, con: 1.08, lift: [0.012, 0.004, 0.02], gain: [1.03, 0.99, 0.95], vig: 0.36 }, lamp: 0.7, wet: 0 },
  rain: { sky: { top: "#1e2a44", mid: "#3a4c6e", low: "#6c7f9c", glow: "#8fa4c4", gk: 0.15, clouds: 0.85, cl: "#5a6b8a", cd: "#232f48" }, sun: { from: [-0.35, -0.6, 0.9], col: "#a9c2ee", k: 1.25, soft: 6 }, hemi: { up: "#7d97c8", down: "#38404e", k: 1.2 }, fill: ["#a9c0e8", 0.8], env: 0.75, fog: ["#4d5f80", 0.03], rim: ["#a8c8ff", 1.1], exp: 1.08, bloom: [0.36, 0.7, 1.15], ao: 0.85, grade: { sat: 1.08, con: 1.12, lift: [0.004, 0.01, 0.026], gain: [0.98, 1, 1.05], vig: 0.46 }, lamp: 1, wet: 1 },
  night: { sky: { top: "#070b22", mid: "#152050", low: "#33407c", glow: "#7f9af0", gk: 0.3, clouds: 0.3, cl: "#2c3a6c", cd: "#0c1230", stars: 1 }, sun: { from: [0.5, -0.45, 0.8], col: "#8fb0ff", k: 1.3, soft: 3 }, hemi: { up: "#4a62b4", down: "#1c2036", k: 0.9 }, fill: ["#9db4f0", 0.6], env: 0.45, fog: ["#1c2858", 0.02], rim: ["#86a8ff", 1.2], exp: 1.05, bloom: [0.42, 0.75, 1.1], ao: 0.85, grade: { sat: 1.1, con: 1.12, lift: [0.004, 0.006, 0.022], gain: [0.98, 1, 1.05], vig: 0.5 }, lamp: 1, wet: 0 },
  arena: { sky: { top: "#05040f", mid: "#0b0a22", low: "#17123a", glow: "#3a2f8a", gk: 0, clouds: 0, cl: "#000000", cd: "#000000" }, sun: { from: [-0.42, -0.62, 1.0], col: "#ffe6c4", k: 3.3, soft: 2.5 }, hemi: { up: "#5a5cd0", down: "#4a1f58", k: 0.8 }, fill: ["#ffe9d8", 0.6], env: 0.35, fog: ["#140f38", 0.02], rim: ["#8f9bff", 1.5], exp: 1.0, bloom: [0.34, 0.7, 1.3], ao: 0.8, grade: { sat: 1.12, con: 1.12, lift: [0.006, 0.002, 0.02], gain: [1.01, 0.99, 1.03], vig: 0.5 }, lamp: 1, wet: 0 },
};

/** the sky: colours from top to horizon, a sun glow, soft clouds that drift slowly, stars */
export const makeSky = () => {
  const c = () => ({ value: new THREE.Color() }), u = { top: c(), mid: c(), low: c(), glow: c(), cl: c(), cd: c(), gk: { value: 0 }, clouds: { value: 0 }, stars: { value: 0 }, sun: { value: new THREE.Vector3(0, 0, 1) }, t: { value: 0 } };
  const m = new THREE.Mesh(new THREE.SphereGeometry(400, 48, 32), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, uniforms: u, vertexShader: "varying vec3 d; void main(){ d = position; vec4 p = projectionMatrix * vec4(mat3(modelViewMatrix) * position, 1.); gl_Position = p.xyww; }", fragmentShader: /* glsl */ `
    uniform vec3 top, mid, low, glow, cl, cd, sun; uniform float gk, clouds, stars, t; varying vec3 d;
    float h(vec2 p){ vec3 q = fract(vec3(p.xyx) * .1031); q += dot(q, q.yzx + 33.33); return fract((q.x + q.y) * q.z); }
    float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(h(i), h(i+vec2(1,0)), f.x), mix(h(i+vec2(0,1)), h(i+vec2(1,1)), f.x), f.y); }
    float fb(vec2 p){ float a = 0., k = .5; for (int i = 0; i < 5; i++) { a += k * n(p); p = p * 2.03 + 17.; k *= .5; } return a; }
    void main(){ vec3 v = normalize(d); float z = max(v.z, 0.); vec3 c = mix(low, mid, smoothstep(0., .22, z)); c = mix(c, top, smoothstep(.12, .75, z)); float s = max(dot(v, normalize(sun)), 0.); c += glow * gk * (pow(s, 6.) * .22 + pow(s, 60.) * .5);
      if (stars > 0.) { vec2 q = v.xy / (v.z + .35) * 60.; float a = h(floor(q)); c += stars * smoothstep(.985, 1., a) * smoothstep(.45, .05, length(fract(q) - .5)) * (.6 + .4 * sin(t * 2. + a * 900.)) * smoothstep(.02, .2, v.z); }
      if (clouds > 0. && v.z > .01) { vec2 q = v.xy / (v.z + .16) * .95 + vec2(t * .008, 0.); float a = fb(q * 1.6), k = smoothstep(.72 - clouds * .42, .82 - clouds * .30, a) * smoothstep(.01, .14, v.z), b = fb(q * 1.6 + normalize(sun).xy * .16); c = mix(c, mix(cd, cl, clamp(.62 + (a - b) * 3.2, 0., 1.)), k * .92); }
      gl_FragColor = vec4(c, 1.); }` }));
  m.frustumCulled = false; m.renderOrder = -10;
  return { mesh: m, set: (l: LookP) => { const s = l.sky; for (const k of ["top", "mid", "low", "glow", "cl", "cd"] as const) u[k].value.set(s[k]); u.gk.value = s.gk; u.clouds.value = s.clouds; u.stars.value = s.stars ?? 0; u.sun.value.set(...l.sun.from); }, time: (t: number) => { u.t.value = t; } };
};
