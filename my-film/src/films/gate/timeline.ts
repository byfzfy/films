import { noise1, smooth } from "../../three/rng";
import words from "./words.json";

export const FPS = 30;
export const TOTAL = 1800;
export const DROP = 1040; // music drop (34.66 s of the 60 s cut of FAVELA)
export const RISE = 0.5;
export const STEPS = 90;

// ---- narration: start frame of each clip (public/voice/gate-<id>.wav), durations from words.json
export const VO: { id: string; f: number; echo?: boolean }[] = [
  { id: "n0", f: 5 }, { id: "n1", f: 177 }, { id: "e0", f: 279, echo: true }, { id: "n2", f: 321 }, { id: "n3", f: 462 },
  { id: "e1", f: 606, echo: true }, { id: "n4", f: 630 }, { id: "n5", f: 774 }, { id: "n6", f: 885 }, { id: "n7", f: 1034 },
  { id: "n8", f: 1170 }, { id: "n9", f: 1338 }, { id: "n10", f: 1488 },
];
type W = { w: string; s: number; e: number };
const WORDS = words as unknown as Record<string, { dur: number; words: W[] }>;
const KEY = new Set(["shadow", "light", "burned", "brighter", "flickered", "stairs", "whispered", "thousand", "crawling", "sunrise", "flame", "taller", "waited", "rest", "up"]);
export type Cap = { f0: number; f1: number; text: string[]; key: boolean[]; echo: boolean };
export const CAPS: Cap[] = (() => {
  const out: Cap[] = [];
  for (const v of VO) {
    const ws = WORDS[v.id].words;
    for (let i = 0; i < ws.length; ) {
      const n = v.echo ? ws.length : ws[i].w.length > 6 || (ws[i + 1]?.w.length ?? 9) > 6 ? 1 : 2;
      const chunk = ws.slice(i, i + n);
      const f0 = v.f + Math.round(chunk[0].s * FPS), last = i + n >= ws.length;
      const nextS = ws[i + n] ? v.f + Math.round(ws[i + n].s * FPS) : v.f + Math.round(chunk[chunk.length - 1].e * FPS) + 8;
      out.push({ f0, f1: Math.max(f0 + 6, last ? nextS : nextS), text: chunk.map((c) => c.w.replace(/[.,]/g, "")), key: chunk.map((c) => KEY.has(c.w.toLowerCase().replace(/[^a-z]/g, ""))), echo: !!v.echo });
      i += n;
    }
  }
  return out;
})();

// ---- Ember path along the stairs
const PATH: [number, number][] = [[0, 2], [150, 13], [300, 22], [440, 29], [560, 34], [660, 37], [760, 38.2], [1034, 38.2], [1050, 38.2], [1330, 73.2], [1480, 80], [1800, 80]];
export const emberX = (f: number) => {
  for (let i = 0; i < PATH.length - 1; i++) { const [f0, x0] = PATH[i], [f1, x1] = PATH[i + 1]; if (f <= f1) return x0 + (x1 - x0) * ((f - f0) / (f1 - f0)); }
  return PATH[PATH.length - 1][1];
};
export const speedAt = (f: number) => (emberX(f + 1) - emberX(f - 1)) / 2;
export const surface = (x: number) => { const k = Math.max(0, Math.floor(x)); return RISE * (k + 1); };
export const bodyZ = (x: number) => { const k = Math.max(0, Math.floor(x)), fr = x - k; return RISE * (k + 1) + (k < STEPS - 1 ? RISE * smooth((fr - 0.6) / 0.4) : 0); };

export type Clip = "idle" | "run" | "climb" | "tired" | "jump" | "shock" | "doubt" | "victory" | "loom";
export type Seg = { from: number; clip: Clip; loop?: boolean; speed?: number; blend?: number };
export const EMBER_SEGS: Seg[] = [
  { from: 0, clip: "climb", speed: 1 }, { from: 150, clip: "climb", speed: 0.72 }, { from: 300, clip: "climb", speed: 0.6 },
  { from: 440, clip: "tired", speed: 1 }, { from: 560, clip: "tired", speed: 0.75 }, { from: 660, clip: "tired", speed: 0.3 },
  { from: 760, clip: "doubt", speed: 1, blend: 14 }, { from: 1030, clip: "shock", loop: false, blend: 3 }, { from: 1052, clip: "run", speed: 1.0, blend: 8 },
  { from: 1330, clip: "climb", speed: 0.5, blend: 14 }, { from: 1482, clip: "victory", speed: 0.8, blend: 14 },
];
export const ECHO_SEGS: Seg[] = [{ from: 0, clip: "loom", speed: 1 }];
/** Ember faces +x; turns to face the shadow (-x) between shock and the run. */
export const emberYaw = (f: number) => { const t = smooth((f - 1034) / 8) - smooth((f - 1052) / 10); return -0.55 * (1 - t) + (Math.PI + 0.55) * t; };

// ---- Echo
export const echoScale = (f: number) => {
  if (f < DROP) return 1.25 + 1.2 * smooth(f / 1000);
  if (f < DROP + 160) return 2.45 - 1.4 * smooth((f - DROP) / 160);
  return 1.05 - 0.78 * smooth((f - DROP - 160) / 300);
};
export const echoX = (f: number) => (f < DROP ? emberX(f) - (2.6 + 0.9 * echoScale(f)) : f < DROP + 200 ? 38.2 - 3.2 - 0.9 * echoScale(f) : emberX(f) - 1.3);
export const echoOpacity = (f: number) => (f < DROP + 120 ? 1 : 1 - 0.3 * smooth((f - DROP - 120) / 300));

// ---- light + story values
export const lantern = (f: number) => {
  let v = 70 + 12 * noise1(f * 0.3, 4);
  if (f > 740 && f < 1034) { const d = smooth((f - 740) / 200); v = (70 - 55 * d) + 40 * noise1(f * 0.9, 5) * (0.4 + d) + (noise1(f * 2.3, 9) > 0.55 ? -40 : 0); v = Math.max(3, v); }
  if (f >= 1034 && f < DROP) v = 2;
  if (f >= DROP) v = 120 + 220 * Math.exp(-(f - DROP) / 14) + 60 * smooth((f - DROP) / 120);
  return v;
};
export const dawn = (f: number) => smooth((f - 1300) / 260); // 0 night .. 1 sunrise
export const progress = (f: number) => Math.min(1, Math.max(0, (emberX(f) - 2) / 78));
export const stepCount = (f: number) => Math.round(progress(f) * 1000);

// ---- camera
type Anchor = "ember" | "echo" | "mid";
type V3 = [number, number, number];
export type Shot = { f0: number; a: Anchor; p0: V3; p1: V3; l0: V3; l1: V3; fov0: number; fov1?: number; shake?: number };
export const SHOTS: Shot[] = [
  { f0: 0, a: "mid", p0: [4, 1.6, 11], p1: [3, 1.8, 10], l0: [-0.5, 1.0, 0], l1: [-0.3, 1.2, 0], fov0: 50 },
  { f0: 90, a: "ember", p0: [2.5, 0.8, 7], p1: [3.6, 1.0, 6.4], l0: [0.9, 0.5, 0], l1: [1.0, 0.6, 0], fov0: 40 },
  { f0: 177, a: "echo", p0: [2.6, 0.2, 8.5], p1: [3.2, 0.5, 7.6], l0: [0, 0.2, 0], l1: [0, 0.4, 0], fov0: 46 },
  { f0: 279, a: "ember", p0: [-1.8, 1.6, 9.5], p1: [0.5, 1.8, 9], l0: [1.5, 0.7, 0], l1: [1.8, 0.7, 0], fov0: 42 },
  { f0: 420, a: "ember", p0: [3.5, 3.8, 7.5], p1: [1.5, 3.2, 7], l0: [-0.3, 0.3, 0], l1: [-0.2, 0.3, 0], fov0: 46 },
  { f0: 530, a: "ember", p0: [-1.6, -0.5, 7.2], p1: [-0.6, -0.2, 6.6], l0: [0.6, 1.4, 0], l1: [0.6, 1.5, 0], fov0: 50 },
  { f0: 630, a: "ember", p0: [2.8, 0.7, 7.2], p1: [2.2, 0.8, 6.6], l0: [0.2, 0.7, 0], l1: [0.3, 0.7, 0], fov0: 36 },
  { f0: 750, a: "ember", p0: [2.0, 1.0, 6.0], p1: [1.6, 1.0, 5.2], l0: [0.2, 0.9, 0], l1: [0.2, 0.9, 0], fov0: 34 },
  { f0: 885, a: "ember", p0: [-1.8, 0.4, 8], p1: [-1.2, 0.6, 7], l0: [-0.2, 2.2, 0], l1: [-0.2, 2.6, 0], fov0: 58, fov1: 62 },
  { f0: 1034, a: "ember", p0: [-2.0, 0.6, 4.8], p1: [-1.5, 0.7, 4.3], l0: [0, 1.0, 0], l1: [0, 1.05, 0], fov0: 40, shake: 0.35 },
  { f0: 1075, a: "ember", p0: [3.5, 0.3, 6.5], p1: [2.8, 0.5, 5.6], l0: [-0.4, 1.0, 0], l1: [-0.4, 1.0, 0], fov0: 44 },
  { f0: 1130, a: "ember", p0: [-1.5, 1.2, 7], p1: [2.5, 1.4, 7.5], l0: [2, 1.0, 0], l1: [2.2, 1.0, 0], fov0: 40 },
  { f0: 1200, a: "ember", p0: [-3, 4.5, 7], p1: [-1, 4.0, 7.5], l0: [1.5, 0.3, 0], l1: [1.8, 0.3, 0], fov0: 44 },
  { f0: 1250, a: "ember", p0: [1.5, 0.3, 4.4], p1: [3, 0.4, 4.0], l0: [1.5, 0.6, 0], l1: [2.0, 0.6, 0], fov0: 34 },
  { f0: 1310, a: "ember", p0: [5, 1.4, 7], p1: [3.8, 1.4, 6.4], l0: [-0.5, 1.0, 0], l1: [-0.3, 1.0, 0], fov0: 40 },
  { f0: 1380, a: "ember", p0: [-3, 0.8, 6.5], p1: [-1.8, 1.0, 5.8], l0: [4, 2.0, 0], l1: [4, 2.4, 0], fov0: 48 },
  { f0: 1488, a: "ember", p0: [2.2, 1.0, 7], p1: [2.6, 1.2, 6.4], l0: [0, 0.8, 0], l1: [0, 0.9, 0], fov0: 38 },
  { f0: 1560, a: "ember", p0: [3, 1.2, 6.5], p1: [9, 4.0, 17], l0: [0, 0.9, 0], l1: [0, 2.4, 0], fov0: 40, fov1: 54 },
];
export const camAt = (f: number, ex: number, ez: number, kx: number, kz: number) => {
  let i = 0; while (i + 1 < SHOTS.length && f >= SHOTS[i + 1].f0) i++;
  const s = SHOTS[i], end = SHOTS[i + 1]?.f0 ?? TOTAL;
  const t = smooth((f - s.f0) / Math.max(1, end - s.f0));
  const A = s.a === "ember" ? [ex, ez] : s.a === "echo" ? [kx, kz + 1.1 * echoScale(f)] : [(ex + kx) / 2, (ez + kz) / 2 + 0.6];
  const L = (a: V3, b: V3, k: number): V3 => [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k];
  const p = L(s.p0, s.p1, t), l = L(s.l0, s.l1, t);
  let sx = 0, sy = 0;
  const sh = s.shake ?? 0;
  const age = f - s.f0;
  const amp = (sh ? sh * Math.exp(-age / 12) : 0) + (f >= DROP && f < DROP + 20 ? 0.45 * Math.exp(-(f - DROP) / 7) : 0) + 0.012;
  sx = noise1(f * 1.3, 11) * amp; sy = noise1(f * 1.7, 12) * amp;
  return { pos: [A[0] + p[0] + sx, A[1] + p[1] + sy, p[2]] as V3, look: [A[0] + l[0], A[1] + l[1], l[2]] as V3, fov: s.fov0 + ((s.fov1 ?? s.fov0) - s.fov0) * t, cutFrame: s.f0 };
};
export const isCut = (f: number) => SHOTS.some((s) => s.f0 === f);
export const FLASH = (f: number) => (f >= DROP && f < DROP + 6 ? 1 - (f - DROP) / 6 : 0);
