/** Building blocks of the engine: rounded boxes, balls and rods collected into few meshes, and the materials with their drawn-in patterns (bricks, planks, grain). The Three.js twin of Mesh and stuff() in studio/blender/blocky/people.py. No picture files are used. */
import * as THREE from "three";
import { clamp, lin, mix, PI, V3 } from "./math";

export type M4 = THREE.Matrix4;
export const TR = (x: number, y: number, z: number) => new THREE.Matrix4().makeTranslation(x, y, z);
export const RX = (a: number) => new THREE.Matrix4().makeRotationX(a), RY = (a: number) => new THREE.Matrix4().makeRotationY(a), RZ = (a: number) => new THREE.Matrix4().makeRotationZ(a);
export const SC = (x: number, y = x, z = x) => new THREE.Matrix4().makeScale(x, y, z);
export const mul = (...m: M4[]) => m.reduce((a, b) => a.multiply(b), new THREE.Matrix4());

// ------------------------------------------------------------------ surfaces
/** rough, metal, pattern (see PAT), size of the pattern in metres, grain strength, grain size, glow */
type Stuff = { r: number; m?: number; pat?: number; ps?: number; g?: number; gs?: number; e?: number; sheen?: number; side?: boolean; wet?: number };
export const STUFF = {
  skin: { r: 0.5 }, cloth: { r: 0.88, g: 0.13, gs: 6, sheen: 0.3 }, hair: { r: 0.46, g: 0.16, gs: 9 }, plastic: { r: 0.32 }, metal: { r: 0.28, m: 0.85 }, face: { r: 0.45, e: 1 }, glow: { r: 0.5, e: 2.4 }, soft: { r: 0.9 },
  paint: { r: 0.8, g: 0.05, gs: 2.2 }, wood: { r: 0.52, pat: 2, ps: 0.16, g: 0.12, gs: 7 }, desk: { r: 0.42, pat: 6, ps: 0.05, g: 0.08, gs: 3 }, brick: { r: 0.86, pat: 1, ps: 0.11, g: 0.16, gs: 5 }, siding: { r: 0.72, pat: 3, ps: 0.2, g: 0.04, gs: 3 }, roof: { r: 0.8, pat: 4, ps: 0.24, g: 0.2, gs: 5 }, tile: { r: 0.5, pat: 5, ps: 0.6, g: 0.07, gs: 2, wet: 0.7 }, slab: { r: 0.85, pat: 5, ps: 1.1, g: 0.12, gs: 7, wet: 1 },
  asphalt: { r: 0.9, g: 0.22, gs: 26, wet: 1 }, grass: { r: 0.95, g: 0.34, gs: 3.4, pat: 7, wet: 0.2 }, leaf: { r: 0.85, g: 0.3, gs: 4.5 }, stone: { r: 0.8, g: 0.2, gs: 8, wet: 0.6 }, glass: { r: 0.08, m: 0.2 },
} satisfies Record<string, Stuff>;
export type Kind = keyof typeof STUFF;
/** shared by every material: rim light and rain. The engine sets them for each look */
export const LIGHT = { uRim: { value: new THREE.Color(0, 0, 0) }, uWet: { value: 0 } };
const NOISE = /* glsl */ `
varying vec3 vO; varying vec3 vN0;
float h31(vec3 p){ p = fract(p * .1031); p += dot(p, p.zyx + 31.32); return fract((p.x + p.y) * p.z); }
float vn(vec3 p){ vec3 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z); }
float fbm(vec3 p){ return vn(p)*.55 + vn(p*2.7+7.)*.3 + vn(p*7.1+3.)*.15; }
float line_(float x, float w){ float d = abs(fract(x)-.5), a = fwidth(x); return 1. - smoothstep(.5-w-a, .5-w+a*.5, d) ; }
// xy = colour factor and joint depth (1 = flat surface, 0 = in the joint)
vec2 pattern(int k, vec3 p, vec3 n, float s){
  vec3 a = abs(n); vec2 q = a.z > .6 ? p.xy : a.x > a.y ? p.yz : p.xz; q /= s; float fade = 1. - smoothstep(.25, .9, max(fwidth(q.x), fwidth(q.y)));
  if (k == 1) { float r = floor(q.y); vec2 b = vec2(q.x*.42 + .5*mod(r,2.), q.y); float j = line_(b.x,.035)*line_(b.y,.075); return mix(vec2(.93,1.), vec2(mix(.62, .82+.36*h31(vec3(floor(b),1.)), j), j), fade); }
  if (k == 2) { vec2 b = vec2(q.y, q.x*.09 + h31(vec3(floor(q.y),2.,1.))*7.); float j = line_(b.x,.02)*line_(b.y,.004); return mix(vec2(.96,1.), vec2(mix(.5, .84+.3*h31(vec3(floor(b),3.)), j) * (.9+.2*vn(vec3(q.x*.9, q.y*9., 1.))), j), fade); }
  if (k == 3) { float f = fract(q.y); return mix(vec2(.95,1.), vec2(mix(.62, .92+.1*f, smoothstep(0.,.1,f)), smoothstep(0.,.12,f)), fade); }
  if (k == 4) { float r = floor(q.y); vec2 b = vec2(q.x*.8 + .5*mod(r,2.), q.y); float f = fract(b.y); return mix(vec2(.9,1.), vec2((.78+.4*h31(vec3(floor(b),5.)))*mix(.55,1.,smoothstep(0.,.16,f))*mix(.7,1.,line_(b.x,.04)), f), fade); }
  if (k == 5) { float j = line_(q.x,.014)*line_(q.y,.014); return mix(vec2(1.,1.), vec2(mix(.66, .95+.1*h31(vec3(floor(q),4.)), j), j), fade); }
  if (k == 6) { return vec2(mix(1., .88+.2*vn(vec3(q.x*.25, q.y*2.6, p.z)), fade), 1.); }
  if (k == 7) { return vec2(.86+.3*vn(vec3(p.xy*22., 1.))*fade + .14*vn(vec3(p.xy*.5,2.)), 1.); }
  return vec2(1.);
}`;
/** adds pattern, grain, relief, rim light and rain to a standard material. Everything is worked out from the place on the object, so no texture is needed */
const dress = (m: THREE.MeshStandardMaterial, k: Kind, inst: boolean) => {
  const s: Stuff = STUFF[k], f = (x: number) => x.toFixed(4), ground = (s.wet ?? 0) > 0;
  m.onBeforeCompile = (sh) => {
    sh.uniforms.uRim = LIGHT.uRim; sh.uniforms.uWet = LIGHT.uWet;
    sh.vertexShader = sh.vertexShader.replace("#include <common>", "#include <common>\nvarying vec3 vO; varying vec3 vN0;").replace("#include <begin_vertex>", `#include <begin_vertex>\nvO = position${inst ? " + vec3(float(gl_InstanceID % 97) * 3.1)" : ""}; vN0 = normal;`);
    sh.fragmentShader = sh.fragmentShader.replace("#include <common>", `#include <common>\nuniform vec3 uRim; uniform float uWet;${NOISE}`)
      .replace("#include <color_fragment>", `#include <color_fragment>\nvec2 pt = pattern(${s.pat ?? 0}, vO, vN0, ${f(s.ps ?? 1)}); float gr = ${s.g ? `fbm(vO * ${f(s.gs ?? 4)})` : ".5"}; diffuseColor.rgb *= pt.x * (1. + ${f((s.g ?? 0) * 2)} * (gr - .5));${ground ? ` float pud = uWet * ${f(s.wet ?? 0)} * smoothstep(.5, .62, fbm(vO * vec3(.55,.55,0.) + 11.)); diffuseColor.rgb *= 1. - .42 * uWet * ${f(s.wet ?? 0)};` : ""}`)
      .replace("#include <roughnessmap_fragment>", `#include <roughnessmap_fragment>\nroughnessFactor = clamp(roughnessFactor * (.92 + .16 * gr), .04, 1.);${ground ? ` roughnessFactor = mix(roughnessFactor, .42, uWet * ${f(s.wet ?? 0)}); roughnessFactor = mix(roughnessFactor, .05, pud);` : ""}`)
      .replace("#include <normal_fragment_maps>", `#include <normal_fragment_maps>\n${s.pat || (s.g ?? 0) > 0.1 ? `{ float hh = pt.y * ${s.pat && s.pat < 6 ? ".006" : "0."} + gr * ${f((s.g ?? 0) * 0.022)}${ground ? " * (1. - pud)" : ""}; vec3 sx = dFdx(-vViewPosition), sy = dFdy(-vViewPosition), r1 = cross(sy, normal), r2 = cross(normal, sx); float dt = dot(sx, r1); vec3 gg = sign(dt) * (dFdx(hh) * r1 + dFdy(hh) * r2); normal = normalize(abs(dt) * normal - gg * clamp(6. / length(vViewPosition), 0., 1.)); }` : ""}`)
      .replace("#include <emissivemap_fragment>", s.e ? `totalEmissiveRadiance += vColor.rgb * ${k === "face" ? "vColor.a" : f(s.e)};` : "")
      .replace("#include <opaque_fragment>", `outgoingLight += uRim * diffuseColor.rgb * pow(1. - saturate(dot(normal, normalize(vViewPosition))), 3.);\n#include <opaque_fragment>`);
  };
  m.customProgramCacheKey = () => `bk-${k}-${inst ? 1 : 0}`;
};
const MATS: Record<string, THREE.MeshStandardMaterial> = {};
export const stuff = (k: Kind, inst = false) => (MATS[k + inst] ??= (() => { const s: Stuff = STUFF[k], o = { vertexColors: true, roughness: s.r, metalness: s.m ?? 0, side: THREE.FrontSide, shadowSide: THREE.FrontSide as THREE.Side }, m = s.sheen ? new THREE.MeshPhysicalMaterial({ ...o, sheen: s.sheen, sheenRoughness: 0.6, sheenColor: new THREE.Color(0.8, 0.85, 1) }) : new THREE.MeshStandardMaterial(o); dress(m, k, inst); return m; })());

// ------------------------------------------------------------------ shapes: points, normals and faces
export type Geo = { P: V3[]; N: V3[]; F: number[][] };
export type Warp = (x: number, y: number, z: number) => V3;
/** rounded box with exact normals: half sizes h, edge radius r, n steps round an edge */
export const rbox = (h: V3, rr: number, n = 3): Geo => {
  const r = Math.min(rr, ...h) * 0.999, key = new Map<string, number>(), P: V3[] = [], N: V3[] = [], F: number[][] = [], T = Array.from({ length: n }, (_, i) => Math.tan(((PI / 4) * (i + 1)) / n)), line = (k: number) => { const a = h[k] - r, q = [a, ...T.map((t) => a + r * t)]; return [...q.map((x) => -x).reverse(), ...q]; };
  for (let ax = 0; ax < 3; ax++) {
    const u = (ax + 1) % 3, v = (ax + 2) % 3, U = line(u), V = line(v);
    for (const sg of [1, -1]) {
      const G_ = U.map((a) => V.map((b) => {
        const c: V3 = [0, 0, 0]; c[ax] = sg * h[ax]; c[u] = a; c[v] = b; const i = c.map((x, k) => clamp(x, -(h[k] - r), h[k] - r)), d = c.map((x, k) => x - i[k]), L = Math.hypot(...d) || 1, nn = d.map((x) => x / L) as V3, p = i.map((x, k) => x + nn[k] * r) as V3, id = p.map((x) => x.toFixed(5)).join();
        if (!key.has(id)) { key.set(id, P.length); P.push(p); N.push(nn); } return key.get(id) as number;
      }));
      for (let i = 0; i < U.length - 1; i++) for (let j = 0; j < V.length - 1; j++) { const f = [G_[i][j], G_[i + 1][j], G_[i + 1][j + 1], G_[i][j + 1]], g = (sg > 0 ? f : [...f].reverse()).filter((q, k, a) => q !== a[(k + a.length - 1) % a.length]); if (new Set(g).size > 2) F.push(g); }
    }
  }
  return { P, N, F };
};
/** plain box with sharp edges, for big things far away */
export const sbox = (h: V3): Geo => { const P: V3[] = [], N: V3[] = [], F: number[][] = []; for (let ax = 0; ax < 3; ax++) for (const sg of [1, -1]) { const u = (ax + 1) % 3, v = (ax + 2) % 3, i = P.length; for (const [a, b] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { const c: V3 = [0, 0, 0], d: V3 = [0, 0, 0]; c[ax] = sg * h[ax]; c[u] = a * h[u]; c[v] = b * h[v]; d[ax] = sg; P.push(c); N.push(d); } F.push(sg > 0 ? [i, i + 1, i + 2, i + 3] : [i + 3, i + 2, i + 1, i]); } return { P, N, F }; };

type Bucket = { p: number[]; n: number[]; c: number[]; i: number[] };
export type BoxOpt = { r?: number; rot?: M4; warp?: Warp; n?: number };
/** collects shapes into one mesh for every kind of surface; the colour sits in the points */
export class Kit {
  b: Partial<Record<Kind, Bucket>> = {}; m: M4 = new THREE.Matrix4();
  add(g: Geo, col: string | V3, kind: Kind = "cloth", at?: M4, warp?: Warp) {
    const b = (this.b[kind] ??= { p: [], n: [], c: [], i: [] }), M = at ? this.m.clone().multiply(at) : this.m, e = M.elements, nm = new THREE.Matrix3().getNormalMatrix(M).elements, i0 = b.p.length / 3, c = typeof col === "string" ? lin(col) : col, flip = M.determinant() < 0;
    g.P.forEach((q, j) => { const [x, y, z] = warp ? warp(...q) : q, n = g.N[j]; b.p.push(e[0] * x + e[4] * y + e[8] * z + e[12], e[1] * x + e[5] * y + e[9] * z + e[13], e[2] * x + e[6] * y + e[10] * z + e[14]); const a = [0, 1, 2].map((k) => nm[k] * n[0] + nm[k + 3] * n[1] + nm[k + 6] * n[2]), L = Math.hypot(...a) || 1; b.n.push(a[0] / L, a[1] / L, a[2] / L); b.c.push(c[0], c[1], c[2]); });
    for (const f of g.F) for (let k = 1; k < f.length - 1; k++) b.i.push(i0 + f[0], i0 + f[flip ? k + 1 : k], i0 + f[flip ? k : k + 1]);
    return this;
  }
  /** full size, middle point, colour */
  box(s: V3, at: V3, col: string | V3, kind: Kind = "cloth", o: BoxOpt = {}) { const r = o.r ?? 0.02, h = s.map((x) => x / 2) as V3; return this.add(r > 0 ? rbox(h, r, o.n ?? 3) : sbox(h), col, kind, o.rot ? TR(...at).multiply(o.rot) : TR(...at), o.warp); }
  ball(r: number, at: V3, col: string | V3, kind: Kind = "plastic", sca: V3 = [1, 1, 1], nu = 18, nv = 11) { const P: V3[] = [], N: V3[] = [], F: number[][] = []; for (let i = 0; i <= nv; i++) for (let j = 0; j < nu; j++) { const a = (PI * i) / nv, b = (2 * PI * j) / nu, d = [Math.sin(a) * Math.cos(b), Math.sin(a) * Math.sin(b), Math.cos(a)], q = d.map((x, k) => x / sca[k]), L = Math.hypot(...q); P.push(d.map((x, k) => x * r * sca[k]) as V3); N.push(q.map((x) => x / L) as V3); if (i < nv) F.push([i * nu + j, (i + 1) * nu + j, (i + 1) * nu + ((j + 1) % nu), i * nu + ((j + 1) % nu)]); } return this.add({ P, N, F }, col, kind, TR(...at)); }
  rod(a: V3, b: V3, r: number, col: string | V3, kind: Kind = "plastic", r2 = r, nu = 14) {
    const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b), L = A.distanceTo(B), q = new THREE.Matrix4().makeRotationFromQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 0, 1), B.clone().sub(A).normalize())), P: V3[] = [], N: V3[] = [], D = Array.from({ length: nu }, (_, j) => [Math.cos((2 * PI * j) / nu), Math.sin((2 * PI * j) / nu)]), sl = (r - r2) / Math.max(L, 1e-4);
    for (const [z, R] of [[0, r], [L, r2]]) for (const d of D) { P.push([d[0] * R, d[1] * R, z]); N.push([d[0], d[1], sl]); } for (const [z, R, up] of [[0, r, -1], [L, r2, 1]]) for (const d of D) { P.push([d[0] * R, d[1] * R, z]); N.push([0, 0, up]); }
    const ix = [...Array(nu).keys()]; return this.add({ P, N, F: [...ix.map((j) => [j, (j + 1) % nu, nu + ((j + 1) % nu), nu + j]), ix.map((j) => 2 * nu + j).reverse(), ix.map((j) => 3 * nu + j)] }, col, kind, TR(...a).multiply(q));
  }
  /** a flat shape: corner points in order, seen from the side where they run anticlockwise */
  flat(pts: V3[], col: string | V3, kind: Kind = "paint") { const a = new THREE.Vector3(...pts[0]), n = new THREE.Vector3(...pts[1]).sub(a).cross(new THREE.Vector3(...pts[2]).sub(a)).normalize(); return this.add({ P: pts, N: pts.map(() => [n.x, n.y, n.z] as V3), F: [pts.map((_, i) => i)] }, col, kind); }
  /** a roof or wedge: an outline in x and z (anticlockwise as the viewer sees it) pulled along y */
  prism(o: [number, number][], y0: number, y1: number, col: string, kind: Kind = "paint") { const n = o.length; o.forEach(([x, z], i) => { const [u, v] = o[(i + 1) % n]; this.flat([[x, y1, z], [u, y1, v], [u, y0, v], [x, y0, z]], col, kind); }); this.flat(o.map(([x, z]) => [x, y0, z] as V3), col, kind); return this.flat(o.map(([x, z]) => [x, y1, z] as V3).reverse(), col, kind); }
  geometries(): [Kind, THREE.BufferGeometry][] { return (Object.entries(this.b) as [Kind, Bucket][]).map(([k, b]) => { const g = new THREE.BufferGeometry(); g.setAttribute("position", new THREE.Float32BufferAttribute(b.p, 3)); g.setAttribute("normal", new THREE.Float32BufferAttribute(b.n, 3)); g.setAttribute("color", new THREE.Float32BufferAttribute(b.c, 3)); g.setIndex(b.i); return [k, g]; }); }
  make(shadow = true): THREE.Group { const o = new THREE.Group(); for (const [k, g] of this.geometries()) { const m = new THREE.Mesh(g, stuff(k)); m.castShadow = shadow && k !== "glow"; m.receiveShadow = true; o.add(m); } return o; }
}
/** a drawing on a flat plate (boards, signs, screens): draw(context, width, height) */
export const plate = (w: number, h: number, px: number, draw: (g: CanvasRenderingContext2D, W: number, H: number) => void, o: { glow?: number; rough?: number; clear?: boolean } = {}) => {
  const c = document.createElement("canvas"); c.width = Math.round(w * px); c.height = Math.round(h * px); draw(c.getContext("2d") as CanvasRenderingContext2D, c.width, c.height); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: t, roughness: o.rough ?? 0.8, transparent: !!o.clear, ...(o.glow ? { emissive: 0xffffff, emissiveMap: t, emissiveIntensity: o.glow } : {}) })); m.receiveShadow = true; m.rotation.x = PI / 2; const q = new THREE.Group(); q.add(m); return q; // stands upright and faces the viewer (-y)
};
/** a soft light patch or beam: brightest in the middle, added to the picture. Not touched by light, shadow or the contact-shadow pass */
export const beam = (col: string, k: number, soft: string) => new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: { c: { value: new THREE.Color(col).multiplyScalar(k) } }, vertexShader: "varying vec2 u; void main(){ u = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.); }", fragmentShader: `uniform vec3 c; varying vec2 u; void main(){ float a = ${soft}; gl_FragColor = vec4(c * max(0., a), 1.); }` });
export { clamp, mix };
