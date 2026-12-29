/** Deterministic helpers: every value is a pure function of (seed, frame). Never use Math.random in a 3D scene. */
export const mulberry32 = (seed: number) => () => {
  seed |= 0; seed = (seed + 0x6d2b79f5) | 0;
  let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
};
export const smooth = (t: number) => { const c = Math.min(1, Math.max(0, t)); return c * c * (3 - 2 * c); };
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
/** 1-D value noise, smooth and deterministic (camera shake, wobble). */
export const noise1 = (x: number, seed = 1) => {
  const i = Math.floor(x), f = x - i;
  const h = (n: number) => mulberry32(n * 7919 + seed * 104729)();
  return lerp(h(i), h(i + 1), smooth(f)) * 2 - 1;
};
