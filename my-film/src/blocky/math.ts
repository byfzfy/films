/** Small numbers toolbox of the block engine. Same helpers and names as studio/blender (toonrig.py, cinema.py). Nothing here remembers anything: same input, same output. */
export type V3 = [number, number, number];
export const PI = Math.PI;
export const clamp = (x: number, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const mix = (a: number, b: number, t: number) => a + (b - a) * t;
export const mix3 = (a: V3, b: V3, t: number): V3 => [mix(a[0], b[0], t), mix(a[1], b[1], t), mix(a[2], b[2], t)];
export const ss = (x: number) => { const t = clamp(x); return t * t * (3 - 2 * t); };
export const norm = (a: number) => ((((a + PI) % (2 * PI)) + 2 * PI) % (2 * PI)) - PI;
export const dist = (a: number[], b: number[]) => Math.hypot(...a.map((x, i) => x - b[i]));
export const add = (a: V3, b: V3, k = 1): V3 => [a[0] + b[0] * k, a[1] + b[1] * k, a[2] + b[2] * k];
/** 0..1 -> 0..1: speeds up over the first part a, even speed, slows down over the last part b (cinema.py glide) */
export const glide = (x: number, a = 0.35, b = 0.45) => {
  const u = clamp(x), F = (q: number) => q ** 3 - q ** 4 / 2;
  let d = a ? a * F(Math.min(u / a, 1)) : 0;
  d += clamp(u - a, 0, 1 - a - b);
  if (b && u > 1 - b) d += b * (0.5 - F((1 - u) / b));
  return d / (1 - (a + b) / 2);
};
/** seeded random numbers (mulberry32, public domain) */
export const rng = (seed: number) => { let s = seed >>> 0; return () => { s = (s + 0x6d2b79f5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; };
/** a word -> a number, for seeds */
export const seedOf = (s: string) => { let h = 2166136261; for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 16777619); return h >>> 0; };
/** weights of a soft spring over the last moments: the answer of a mass on a spring (speed w, damping z < 1) to what happened n steps of 1/60 s ago.
 *  Films that step a spring forward need every earlier frame; these weights give the same follow-through at any time, also half frames, in any order. */
export const springWeights = (w: number, z: number, n: number) => { const q = w * Math.sqrt(1 - z * z), k = Array.from({ length: n }, (_, j) => { const t = (j + 0.5) / 60; return Math.exp(-z * w * t) * Math.sin(q * t); }), s = k.reduce((a, b) => a + b, 0); return k.map((x) => x / s); };
/** sRGB "#rrggbb" -> linear, and a darker or lighter copy */
export const lin = (h: string): V3 => [1, 3, 5].map((i) => { const c = parseInt(h.slice(i, i + 2), 16) / 255; return c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4; }) as V3;
export const shade = (h: string, k: number) => "#" + [1, 3, 5].map((i) => clamp(Math.round(parseInt(h.slice(i, i + 2), 16) * k), 0, 255).toString(16).padStart(2, "0")).join("");
