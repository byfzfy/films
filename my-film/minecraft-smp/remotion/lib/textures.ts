import * as THREE from "three";
import { mulberry32 } from "../../../src/three/rng";

/**
 * Procedural 16x16 pixel textures for an ORIGINAL blocky look (no Mojang textures are used or copied).
 * Every texture is a pure function of (kind, seed): same input -> same pixels, every render.
 */
export type BlockKind =
  | "stone" | "cobble" | "brick" | "deepslate" | "iron" | "bars" | "grass" | "dirt" | "planks" | "log"
  | "obsidian" | "lava" | "water" | "glass" | "snow" | "leaves" | "sand" | "gold" | "concrete" | "redstone" | "path";

type Painter = (x: number, y: number, r: () => number) => [number, number, number];
const hex = (h: string): [number, number, number] => {
  const n = parseInt(h.slice(1), 16);
  return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
};
const shade = (c: [number, number, number], k: number): [number, number, number] => [c[0] * k, c[1] * k, c[2] * k];
const pick = (r: () => number, cols: string[]) => hex(cols[Math.floor(r() * cols.length)]);

const P: Record<BlockKind, Painter> = {
  stone: (_x, _y, r) => shade(pick(r, ["#6e6c72", "#77757b", "#66646a", "#7d7b80"]), 0.92 + r() * 0.12),
  cobble: (x, y, r) => {
    const edge = (x * 7 + y * 3) % 5 === 0 || (x + y * 5) % 7 === 0;
    return shade(pick(r, ["#5d5b62", "#6b6970", "#77757c"]), edge ? 0.62 : 0.95 + r() * 0.1);
  },
  brick: (x, y, r) => {
    const mortar = y % 4 === 3 || (x + (Math.floor(y / 4) % 2) * 4) % 8 === 7;
    return mortar ? hex("#3c3a40") : shade(pick(r, ["#55525a", "#5e5b64", "#4f4c55"]), 0.9 + r() * 0.15);
  },
  deepslate: (_x, y, r) => shade(pick(r, ["#2f2e36", "#35343c", "#2a2930"]), (y % 3 === 0 ? 0.85 : 1) * (0.9 + r() * 0.15)),
  iron: (x, y, r) => shade(hex("#b9bcc4"), (x === 0 || y === 0 ? 1.15 : x === 15 || y === 15 ? 0.7 : 1) * (0.94 + r() * 0.08)),
  bars: (x, y) => (x % 5 === 2 || y === 1 || y === 14 ? hex("#8e929b") : [0, 0, 0]),
  grass: (x, y, r) => (y < 3 + ((x * 5) % 3) ? shade(pick(r, ["#4f7a35", "#5a8a3c", "#46702f"]), 0.9 + r() * 0.15) : shade(pick(r, ["#6b4a32", "#5d402b", "#765238"]), 0.9 + r() * 0.15)),
  dirt: (_x, _y, r) => shade(pick(r, ["#6b4a32", "#5d402b", "#765238", "#53392a"]), 0.9 + r() * 0.15),
  planks: (x, y, r) => shade(pick(r, ["#8a6a42", "#7e603b", "#94724a"]), (y % 4 === 3 ? 0.62 : 1) * ((x + Math.floor(y / 4) * 6) % 16 === 0 ? 0.7 : 1) * (0.95 + r() * 0.08)),
  log: (x, _y, r) => shade(pick(r, ["#4c3826", "#55402b", "#433121"]), (x % 4 === 0 ? 0.75 : 1) * (0.92 + r() * 0.1)),
  obsidian: (_x, _y, r) => (r() > 0.93 ? hex("#4a2c6e") : shade(pick(r, ["#140f1f", "#1b1428", "#100c18"]), 0.9 + r() * 0.2)),
  lava: (x, y, r) => shade(pick(r, ["#ff7a1a", "#ff9a2a", "#e85a10", "#ffb040"]), 0.85 + 0.15 * Math.sin(x * 0.9 + y * 0.6) + r() * 0.1),
  water: (_x, y, r) => shade(pick(r, ["#2a4fa0", "#2e58b0", "#25479a"]), 0.9 + (y % 5 === 0 ? 0.15 : 0) + r() * 0.08),
  glass: (x, y) => (x === 0 || y === 0 || x === 15 || y === 15 ? hex("#cfe4ee") : x === y + 3 && x < 8 ? hex("#ffffff") : [40, 60, 70]),
  snow: (_x, _y, r) => shade(hex("#e8eef4"), 0.95 + r() * 0.06),
  leaves: (_x, _y, r) => (r() > 0.82 ? [0, 0, 0] : shade(pick(r, ["#2f5a24", "#386a2a", "#284d1f"]), 0.85 + r() * 0.2)),
  sand: (_x, _y, r) => shade(pick(r, ["#cdb98a", "#d6c393", "#c4af80"]), 0.95 + r() * 0.06),
  gold: (x, y, r) => shade(hex("#e8b830"), (x === 0 || y === 0 ? 1.15 : x === 15 || y === 15 ? 0.7 : 1) * (0.92 + r() * 0.1)),
  concrete: (_x, _y, r) => shade(hex("#8a8d92"), 0.97 + r() * 0.04),
  redstone: (_x, _y, r) => (r() > 0.6 ? hex("#ff2a2a") : hex("#5a1010")),
  path: (_x, _y, r) => shade(pick(r, ["#8d7a52", "#7f6d48", "#96835a"]), 0.92 + r() * 0.1),
};

const cache = new Map<string, THREE.DataTexture>();
export const blockTexture = (kind: BlockKind, seed = 1): THREE.DataTexture => {
  const key = kind + seed;
  const hit = cache.get(key);
  if (hit) return hit;
  const r = mulberry32(seed * 977 + kind.length * 131 + kind.charCodeAt(0));
  const data = new Uint8Array(16 * 16 * 4);
  for (let y = 0; y < 16; y++)
    for (let x = 0; x < 16; x++) {
      const c = P[kind](x, y, r);
      const i = (y * 16 + x) * 4;
      const transparent = (kind === "bars" || kind === "leaves" || kind === "glass") && c[0] + c[1] + c[2] === 0;
      data[i] = Math.min(255, c[0]); data[i + 1] = Math.min(255, c[1]); data[i + 2] = Math.min(255, c[2]);
      data[i + 3] = transparent ? 0 : kind === "glass" && c[0] < 60 ? 60 : 255;
    }
  const t = new THREE.DataTexture(data, 16, 16, THREE.RGBAFormat);
  t.magFilter = THREE.NearestFilter; t.minFilter = THREE.NearestFilter;
  t.colorSpace = THREE.SRGBColorSpace; t.flipY = true; t.needsUpdate = true;
  cache.set(key, t);
  return t;
};

export const isCutout = (k: BlockKind) => k === "bars" || k === "leaves" || k === "glass";
export const emissiveOf = (k: BlockKind) => (k === "lava" ? 1.6 : k === "redstone" ? 0.8 : 0);

/** A 8x8 face texture for an original character: skin, eyes, brows, mouth. Expression is data, not an image file. */
export type Face = { skin: string; eye: string; hair: string; brow?: "flat" | "angry" | "worried"; mouth?: "line" | "open" | "smile" | "frown" };
export const faceTexture = (f: Face): THREE.DataTexture => {
  const key = "face" + JSON.stringify(f);
  const hit = cache.get(key);
  if (hit) return hit;
  const s = hex(f.skin), e = hex(f.eye), h = hex(f.hair), w: [number, number, number] = [235, 235, 240], dark = shade(s, 0.55);
  const g: [number, number, number][] = Array.from({ length: 64 }, (_, i) => (Math.floor(i / 8) < 2 ? h : s));
  const set = (x: number, y: number, c: [number, number, number]) => { g[y * 8 + x] = c; };
  // eyes (row 4): white + iris
  set(1, 4, w); set(2, 4, e); set(5, 4, e); set(6, 4, w);
  // brows (row 3)
  const b = f.brow ?? "flat";
  if (b === "flat") { set(1, 3, h); set(2, 3, h); set(5, 3, h); set(6, 3, h); }
  if (b === "angry") { set(2, 3, h); set(3, 3, h); set(4, 3, h); set(5, 3, h); }
  if (b === "worried") { set(1, 3, h); set(6, 3, h); set(2, 2, h); set(5, 2, h); }
  const m = f.mouth ?? "line";
  if (m === "line") { set(3, 6, dark); set(4, 6, dark); }
  if (m === "open") { set(3, 6, [40, 20, 20]); set(4, 6, [40, 20, 20]); set(3, 7, [40, 20, 20]); set(4, 7, [40, 20, 20]); }
  if (m === "smile") { set(2, 6, dark); set(3, 7, dark); set(4, 7, dark); set(5, 6, dark); }
  if (m === "frown") { set(2, 7, dark); set(3, 6, dark); set(4, 6, dark); set(5, 7, dark); }
  const data = new Uint8Array(64 * 4);
  g.forEach((c, i) => { data[i * 4] = c[0]; data[i * 4 + 1] = c[1]; data[i * 4 + 2] = c[2]; data[i * 4 + 3] = 255; });
  // DataTexture rows start at the bottom; flip so row 0 is the top of the face
  const flipped = new Uint8Array(64 * 4);
  for (let y = 0; y < 8; y++) flipped.set(data.subarray((7 - y) * 32, (8 - y) * 32), y * 32);
  const t = new THREE.DataTexture(flipped, 8, 8, THREE.RGBAFormat);
  t.magFilter = THREE.NearestFilter; t.minFilter = THREE.NearestFilter; t.colorSpace = THREE.SRGBColorSpace; t.needsUpdate = true;
  cache.set(key, t);
  return t;
};
