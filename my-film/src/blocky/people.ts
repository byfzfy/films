/** The block people for Three.js: the same design, sizes and look dictionary as studio/blender/blocky/people.py (our own: chunky heads with a small block nose, bent elbows and knees, hands with a thumb and fingers, hair of thick locks). No face, clothing, rig or logo of Roblox.
 *  person(look) -> { root, set(body) }.  Axes of a person: x forward, y to their left, z up, metres for size 1. */
import * as THREE from "three";
import { Body, Pose } from "./act";
import { Form, formOf } from "./form";
import { Kit, Kind, M4, mul, rbox, RX, RY, RZ, SC, stuff, TR } from "./kit";
import { clamp, lin, mix, PI, rng, shade, ss, V3 } from "./math";
import { HAIRS, HATS } from "./names";
import type { Actor, Look } from "./plan";

const HX = 0.245, HY = 0.285, HZ = 0.27, HR = 0.105; // half size of the head and how round its edges are
/** x of the front of the head at (y, z) */
const surf = (y: number, z: number) => { const a = Math.max(0, Math.abs(y) - (HY - HR)), b = Math.max(0, Math.abs(z) - (HZ - HR)); return HX - HR + Math.sqrt(Math.max(0, HR * HR - a * a - b * b)); };

// ------------------------------------------------------------------ hair and hats. n: steps of the round edges (1 for the crowd)
const both = [1, -1] as const, range = (n: number) => [...Array(n).keys()];
export const hair = (g: Kit, st: (typeof HAIRS)[number], c: string, n = 3) => {
  const d = shade(c, 0.82), l = shade(c, 1.16), three = [c, l, d], B = (s: V3, at: V3, col: string, r: number, rot?: M4) => g.box(s, at, col, "hair", { r, rot, n });
  /** a thick lock that gets narrower toward its end */
  const lock = (col: string, at: V3, s: V3, rot: V3 = [0, 0, 0], r = 0.035, tip = 0.55, down = true) => g.box(s, at, col, "hair", { r: Math.min(r, Math.min(...s) * 0.48), rot: mul(RZ(rot[2]), RY(rot[1]), RX(rot[0])), n, warp: (x, y, z) => { const k = mix(1, tip, clamp(down ? 0.5 - z / s[2] : 0.5 + z / s[2]) ** 1.4); return [x * k, y * k, z]; } });
  /** the hair that covers the top, the back and the sides */
  const cap = (low = -0.16, side = -0.02, top = 0.075) => { B([0.53, 0.62, 0.2], [-0.012, 0, HZ - 0.1 + top], c, 0.075); const hb = HZ + top - low, hs = HZ + 0.02 - side; B([0.16, 0.61, hb], [-HX + 0.015, 0, low + hb / 2], c, 0.06); both.forEach((sy) => B([0.27, 0.075, hs], [-0.1, sy * (HY + 0.002), side + hs / 2], c, 0.03)); };
  const ALL: Record<(typeof HAIRS)[number], () => void> = {
    bald: () => undefined,
    buzz: () => { B([0.505, 0.585, 0.13], [-0.008, 0, HZ - 0.045], c, 0.06); B([0.1, 0.575, 0.34], [-HX + 0.035, 0, 0.12], c, 0.045); },
    crop: () => { cap(-0.08, 0.04); range(5).forEach((i) => lock(i % 2 ? l : c, [0.235, -0.21 + i * 0.105, 0.245 + 0.012 * (i % 2)], [0.085, 0.125, 0.13], [0.1 * (i - 2), -0.25, 0])); },
    swoop: () => { cap(-0.13, -0.02); lock(c, [0.215, -0.135, 0.262], [0.13, 0.34, 0.16], [0.32, -0.3, 0], 0.05, 0.8); lock(l, [0.225, 0.11, 0.285], [0.13, 0.3, 0.15], [0.1, -0.2, 0], 0.05, 0.75); lock(d, [0.23, 0.245, 0.19], [0.09, 0.12, 0.22], [-0.12, -0.1, 0]); lock(l, [0.02, 0.1, 0.375], [0.34, 0.28, 0.12], [0.18, 0.1, 0], 0.05, 0.8, false); },
    spikes: () => { cap(-0.1, 0.02, 0.05); const R = rng(5), U = (a: number, b: number) => a + (b - a) * R(); for (const x of [0.2, 0.06, -0.09, -0.23]) for (const y of [-0.21, -0.07, 0.07, 0.21]) lock(three[Math.floor(R() * 3)], [x, y, 0.36 + U(0, 0.03)], [0.15, 0.15, 0.19], [-y * 1.5 + U(-0.2, 0.2), 0.15 + x * 1.4 + U(-0.2, 0.2), U(0, 1)], 0.03, 0.15, false); range(5).forEach((i) => lock(i % 2 ? l : c, [0.245, -0.2 + i * 0.1, 0.225], [0.07, 0.12, 0.15], [0.15 * (i - 2), -0.2, 0], 0.03, 0.3)); },
    messy: () => { cap(-0.15, -0.05); const R = rng(11), U = (a: number, b: number) => a + (b - a) * R(); range(22).forEach((i) => { const a = U(-PI, PI), e = U(0.35, 1.3), x = Math.cos(a) * Math.cos(e) * 0.27, y = Math.sin(a) * Math.cos(e) * 0.3; lock(three[i % 3], [x, y, 0.13 + 0.24 * Math.sin(e)], [0.16, 0.17, 0.15], [-y * 2.2 + U(-0.4, 0.4), x * 2 + U(-0.3, 0.3), a], 0.045, 0.5, false); }); range(5).forEach((i) => lock(i % 2 ? c : l, [0.25, -0.21 + i * 0.105, 0.205 + 0.02 * (i % 2)], [0.08, 0.13, 0.19], [0.22 * (i - 2), -0.15, 0], 0.03, 0.35)); },
    curls: () => { const R = rng(3); range(46).forEach((i) => { const a = i * 2.399, e = Math.asin(1 - ((i + 0.5) / 46) * 1.25), x = Math.cos(a) * Math.cos(e), y = Math.sin(a) * Math.cos(e), z = Math.sin(e), r = 0.092 + 0.02 * R(); if (!(x > 0.62 && z < 0.42)) g.ball(r, [x * 0.27 - 0.02, y * 0.3, 0.1 + z * 0.3], three[i % 3], "hair", [1, 1, 1], n > 1 ? 12 : 7, n > 1 ? 7 : 5); }); },
    bob: () => { cap(-0.24, -0.24); both.forEach((sy) => B([0.36, 0.085, 0.5], [-0.05, sy * (HY + 0.012), 0.03], c, 0.038)); range(5).forEach((i) => lock(i % 2 ? l : c, [0.248, -0.215 + i * 0.108, 0.215], [0.07, 0.13, 0.17], [0, -0.12, 0], 0.03, 0.8)); },
    long: () => { cap(-0.52, -0.3); both.forEach((sy) => lock(l, [0.13, sy * (HY + 0.002), -0.02], [0.13, 0.09, 0.56], [sy * 0.04, 0, 0], 0.035, 0.5)); range(3).forEach((i) => lock([c, l, c][i], [0.235, [-0.17, 0.02, 0.19][i], 0.235], [0.09, 0.22, 0.15], [[0.34, 0.16, -0.3][i], -0.2, 0], 0.04, 0.6)); range(5).forEach((i) => lock(i % 2 ? c : d, [-0.27, -0.2 + i * 0.1, -0.38], [0.1, 0.12, 0.36], [0, 0.06, 0], 0.035, 0.45)); },
    ponytail: () => { front(); B([0.09, 0.13, 0.13], [-0.32, 0, 0.2], "#e2483c", 0.035); lock(c, [-0.42, 0, 0.03], [0.17, 0.2, 0.46], [0, 0.32, 0], 0.06, 0.45); lock(l, [-0.45, 0.02, 0.05], [0.1, 0.12, 0.34], [0, 0.38, 0], 0.04, 0.4); },
    braids: () => { front(); both.forEach((sy) => { range(5).forEach((i) => B([0.115 - 0.008 * i, 0.12 - 0.008 * i, 0.115], [-0.1, sy * (0.335 + 0.012 * i), 0.05 - 0.105 * i], i % 2 ? l : c, 0.045, RX(i % 2 ? -0.25 : 0.25))); B([0.08, 0.09, 0.05], [-0.1, sy * 0.392, -0.47], "#ffcf3f", 0.02); }); },
    buns: () => { front(); both.forEach((sy) => { g.ball(0.125, [-0.05, sy * 0.22, 0.4], c, "hair"); B([0.17, 0.17, 0.05], [-0.05, sy * 0.2, 0.335], "#ff6fa8", 0.02, RX(-sy * 0.35)); }); },
    flat: () => { cap(-0.08, 0.02, 0.05); B([0.5, 0.58, 0.19], [-0.005, 0, 0.395], c, 0.05); },
    side: () => { cap(-0.12, -0.02); lock(l, [0.215, 0.075, 0.268], [0.13, 0.44, 0.13], [-0.22, -0.25, 0], 0.05, 0.85); lock(c, [0.225, -0.235, 0.215], [0.09, 0.13, 0.18], [0.12, -0.1, 0]); B([0.44, 0.3, 0.08], [-0.02, 0.11, 0.365], l, 0.035, RX(-0.1)); },
    grey: () => { B([0.12, 0.6, 0.3], [-HX + 0.015, 0, 0.03], c, 0.05); both.forEach((sy) => B([0.22, 0.075, 0.24], [-0.1, sy * HY, 0.04], c, 0.03)); },
    mohawk: () => { B([0.505, 0.585, 0.1], [-0.008, 0, HZ - 0.05], d, 0.05); range(5).forEach((i) => lock(i % 2 ? l : c, [0.19 - i * 0.105, 0, 0.375 - 0.01 * i * i], [0.14, 0.11, 0.24], [0, 0.25 - i * 0.22, 0], 0.03, 0.35, false)); },
  };
  const front = () => { cap(-0.05, 0.02); range(4).forEach((i) => lock(i % 2 ? l : c, [0.24, -0.2 + i * 0.135, 0.235], [0.08, 0.16, 0.13], [[-0.3, -0.12, 0.12, 0.3][i], -0.22, 0], 0.035, 0.55)); };
  ALL[st]();
};
const hat = (g: Kit, k: (typeof HATS)[number] | "glasses" | "headset", c: string, t: string) => {
  const d = shade(c, 0.78), B = (s: V3, at: V3, col: string, kind: Kind, r: number, rot?: M4) => g.box(s, at, col, kind, { r, rot });
  const ALL: Record<typeof k, () => void> = {
    cap: () => { B([0.555, 0.635, 0.17], [-0.012, 0, 0.305], c, "cloth", 0.075); B([0.24, 0.46, 0.035], [0.325, 0, 0.245], d, "cloth", 0.016, RY(0.12)); g.ball(0.028, [-0.01, 0, 0.395], t, "cloth"); },
    beanie: () => { B([0.575, 0.655, 0.24], [-0.012, 0, 0.315], c, "cloth", 0.11); B([0.595, 0.675, 0.105], [-0.012, 0, 0.2], d, "cloth", 0.04); g.ball(0.075, [-0.01, 0, 0.47], t, "cloth"); },
    band: () => void B([0.545, 0.625, 0.075], [-0.012, 0, 0.165], c, "cloth", 0.03),
    crown: () => { B([0.44, 0.5, 0.1], [-0.01, 0, 0.345], c, "metal", 0.02); range(6).forEach((i) => { const a = (i * PI) / 3; B([0.075, 0.075, 0.14], [0.18 * Math.cos(a) - 0.01, 0.215 * Math.sin(a), 0.42], c, "metal", 0.012, mul(RZ(a), RX(PI / 4))); }); },
    helmet: () => { B([0.6, 0.68, 0.34], [-0.03, 0, 0.26], c, "plastic", 0.13); B([0.1, 0.69, 0.06], [0.255, 0, 0.13], d, "plastic", 0.025); },
    chef: () => { B([0.5, 0.57, 0.12], [-0.01, 0, 0.32], t, "cloth", 0.04); g.ball(0.3, [-0.01, 0, 0.48], t, "cloth", [1, 1.1, 0.55]); },
    glasses: () => { both.forEach((sy) => { for (const [z, e] of [[0.088, 0.083], [-0.078, -0.083]]) { B([0.022, 0.17, 0.022], [HX + 0.035, sy * 0.118, z], c, "plastic", 0.009); B([0.022, 0.022, 0.17], [HX + 0.035, sy * 0.118 + e, 0.005], c, "plastic", 0.009); } B([0.26, 0.02, 0.025], [0.15, sy * (HY + 0.015), 0.03], c, "plastic", 0.008); }); B([0.02, 0.07, 0.02], [HX + 0.035, 0, 0.03], c, "plastic", 0.008); },
    headset: () => { B([0.06, 0.67, 0.05], [-0.02, 0, 0.35], c, "plastic", 0.02); both.forEach((sy) => { B([0.17, 0.075, 0.19], [-0.02, sy * 0.325, 0], c, "plastic", 0.035); B([0.06, 0.05, 0.3], [-0.02, sy * 0.335, 0.2], c, "plastic", 0.02); }); },
  };
  ALL[k]();
};

// ------------------------------------------------------------------ body
export const DEFAULT: Look = { skin: "#e9b48a", hair: "swoop", hairc: "#5a3420", eyes: "#3b7dd8", top: "#3f8fd0", trim: "#f4f1ea", pants: "#39405e", shoe: "#f2f0ea", sole: "#d8483c", wear: [], hat: null, build: "kid" };
export const PARTS = ["hips", "chest", "head", ...["L", "R"].flatMap((s) => ["arm1", "arm2", "palm", "fing", "index", "thumb", "leg1", "leg2", "shoe"].map((p) => p + s))] as string[];

/** clothes and things that sit on the chest. z runs from 0 (hips) to .5 (neck) */
const dressUp = (g: Kit, K: Look, W: number) => {
  const has = (w: string) => K.wear.includes(w), { top, trim: tr } = K, f = 0.147, col = (k: string, d: string) => (K[k] as string | undefined) ?? d, B = (s: V3, at: V3, c: string, r: number, rot?: M4, kind: Kind = "cloth", warp?: (x: number, y: number, z: number) => V3) => g.box(s, at, c, kind, { r, rot, warp });
  if (has("hoodie")) { B([0.2, 0.4 * W, 0.13], [-0.1, 0, 0.47], shade(top, 0.9), 0.055); B([0.13, 0.34 * W, 0.07], [0.085, 0, 0.475], shade(top, 0.9), 0.03); B([0.03, 0.3 * W, 0.12], [f - 0.004, 0, 0.11], shade(top, 0.88), 0.014); both.forEach((s) => B([0.014, 0.014, 0.13], [f + 0.012, s * 0.055, 0.38], tr, 0.006)); }
  if (has("stripe")) B([0.296, 0.482 * W, 0.085], [0, 0, 0.29], tr, 0.02);
  if (has("stripes")) [0.13, 0.24, 0.35].forEach((z) => B([0.296, 0.478 * W, 0.045], [0, 0, z], tr, 0.016));
  if (has("jacket")) { const j = col("jacket", "#7a3b2e"); both.forEach((s) => { B([0.05, 0.165 * W, 0.49], [f - 0.012, s * 0.15 * W, 0.245], j, 0.022); B([0.05, 0.1, 0.13], [f + 0.004, s * 0.115 * W, 0.435], shade(j, 1.2), 0.02, RX(s * 0.5)); }); B([0.24, 0.495 * W, 0.47], [-0.035, 0, 0.245], j, 0.05); }
  if (has("suit")) { both.forEach((s) => { B([0.05, 0.17 * W, 0.5], [f - 0.012, s * 0.152 * W, 0.25], top, 0.02); B([0.03, 0.075, 0.22], [f + 0.016, s * 0.1, 0.37], shade(top, 1.25), 0.012, RX(s * 0.3)); }); B([0.02, 0.16, 0.3], [f - 0.003, 0, 0.33], "#ffffff", 0.008); B([0.022, 0.055, 0.25], [f + 0.008, 0, 0.32], col("tie", "#c8323c"), 0.01); }
  if (has("emblem")) B([0.024, 0.15, 0.15], [f + 0.002, 0, 0.3], tr, 0.02, RX(PI / 4), "plastic");
  if (has("number")) both.forEach((s) => B([0.022, 0.035, 0.17], [f + 0.002, s * 0.05, 0.28], tr, 0.008));
  if (has("apron")) { const a = col("apron", "#fff3dc"); B([0.022, 0.32 * W, 0.46], [f + 0.004, 0, 0.17], a, 0.01); B([0.024, 0.17, 0.09], [f + 0.014, 0, 0.13], shade(a, 0.86), 0.01); }
  if (has("coat")) { const a = col("coat", "#f4f6fa"); B([0.31, 0.5 * W, 0.74], [-0.004, 0, 0.115], a, 0.045, undefined, "cloth", (x, y, z) => [x * mix(1.12, 1, z / 0.74 + 0.5), y * mix(1.08, 1, z / 0.74 + 0.5), z]); B([0.02, 0.012, 0.7], [0.158, 0, 0.12], shade(a, 0.7), 0.005); both.forEach((s) => B([0.02, 0.1, 0.1], [0.164, s * 0.13, 0.03], shade(a, 0.9), 0.01)); }
  if (has("vest")) { both.forEach((s) => B([0.05, 0.16 * W, 0.44], [f - 0.008, s * 0.145 * W, 0.25], tr, 0.02)); B([0.22, 0.485 * W, 0.44], [-0.045, 0, 0.25], tr, 0.04); }
  if (has("scarf")) { const a = col("scarf", "#e2483c"); B([0.32, 0.38, 0.12], [0, 0, 0.505], a, 0.05); B([0.05, 0.11, 0.26], [f + 0.02, 0.09, 0.36], shade(a, 0.9), 0.02, RX(0.1)); }
  if (has("backpack")) { const a = col("backpack", "#e07b39"), b = shade(a, 0.72); B([0.2, 0.36, 0.42], [-0.245, 0, 0.25], a, 0.06); B([0.09, 0.27, 0.19], [-0.355, 0, 0.16], shade(a, 0.82), 0.035); both.forEach((s) => { B([0.315, 0.055, 0.05], [0, s * 0.15 * W, 0.475], b, 0.018); B([0.024, 0.055, 0.34], [f + 0.004, s * 0.15 * W, 0.31], b, 0.01); }); }
  if (has("cape")) B([0.035, 0.5 * W, 0.92], [-0.185, 0, 0.03], col("cape", "#7a2fc0"), 0.015, RY(0.1), "cloth", (x, y, z) => [x, y * mix(1.25, 0.92, z / 0.92 + 0.5), z]);
  if (has("badge")) B([0.02, 0.07, 0.08], [f + 0.006, 0.13, 0.37], "#ffd24a", 0.012, undefined, "metal");
};
/** every stiff piece of a body, by name. n: steps of the round edges */
export const bodyParts = (look: Actor, n = 3): Record<string, Kit> => {
  const K = { ...DEFAULT, ...look } as Look, { hs: _hs, wd: W, lb } = formOf(K.build), A = 0.15 * lb, q = 0.185 * Math.min(lb, 1.12), has = (w: string) => K.wear.includes(w), long = !has("short sleeves"), short = has("shorts") || has("skirt"), { skin: sk, top, trim: tr, pants: pa } = K, P: Record<string, Kit> = {}; void _hs;
  const piece = (name: string, f: (B: (s: V3, at: V3, c: string, kind: Kind, r: number, o?: { rot?: M4; warp?: (x: number, y: number, z: number) => V3 }) => void, g: Kit) => void) => { const g = (P[name] = new Kit()); f((s, at, c, kind, r, o) => void g.box(s, at, c, kind, { r, n, ...o }), g); };
  piece("chest", (B, g) => { B([0.285, 0.47 * W, 0.5], [0, 0, 0.25], top, "cloth", 0.055, { warp: (x, y, z) => [x * mix(0.94, 1.03, z / 0.5 + 0.5), y * mix(0.9, 1.04, z / 0.5 + 0.5), z] }); B([0.15, 0.17, 0.09], [0, 0, 0.515], sk, "skin", 0.03); dressUp(g, K, W); });
  piece("hips", (B) => { B([0.275, 0.435 * W, 0.17], [0, 0, -0.035], pa, "cloth", 0.05); if (has("belt")) { B([0.292, 0.452 * W, 0.055], [0, 0, 0.045], "#5a3a26", "cloth", 0.018); B([0.02, 0.075, 0.065], [0.147, 0, 0.045], "#e8c050", "metal", 0.01); } if (has("skirt")) B([0.4, 0.56 * W, 0.3], [0, 0, -0.13], (K.skirt as string) ?? tr, "cloth", 0.06, { warp: (x, y, z) => [x * mix(1.18, 0.78, z / 0.3 + 0.5), y * mix(1.14, 0.84, z / 0.3 + 0.5), z] }); });
  ["L", "R"].forEach((sd, i) => {
    const sy = 1 - 2 * i, hc = (K.glove as string) ?? sk, hk: Kind = K.glove ? "cloth" : "skin", sh = K.shoe;
    piece("arm1" + sd, (B) => { B([A * 1.12, A * 1.1, 0.36], [0, 0, -0.135], top, "cloth", 0.048); if (!long) B([A * 0.9, A * 0.9, 0.2], [0, 0, -0.24], sk, "skin", 0.035); if (has("stripe sleeves")) B([A * 1.15, A * 1.13, 0.05], [0, 0, -0.2], tr, "cloth", 0.02); });
    piece("arm2" + sd, (B) => { B([A * 0.98, A * 0.98, 0.32], [0, 0, -0.135], long ? top : sk, long ? "cloth" : "skin", 0.042); if (long) B([A * 1.08, A * 1.08, 0.06], [0, 0, -0.27], has("cuffs") || has("hoodie") ? tr : shade(top, 0.86), "cloth", 0.022); if (has("watch") && !i) { B([A * 1.06, A * 1.06, 0.05], [0, 0, -0.265], "#22242c", "plastic", 0.015); B([0.07, 0.03, 0.07], [0, sy * A * 0.52, -0.265], "#7fe3ff", "glow", 0.01); } });
    piece("palm" + sd, (B) => B([0.118, 0.078, 0.115], [0, 0, -0.045], hc, hk, 0.032)); piece("fing" + sd, (B) => B([0.08, 0.07, 0.092], [0, 0, -0.036], hc, hk, 0.029)); piece("index" + sd, (B) => B([0.04, 0.066, 0.096], [0, 0, -0.038], hc, hk, 0.0195)); piece("thumb" + sd, (B) => B([0.044, 0.052, 0.088], [0, 0, -0.032], hc, hk, 0.021));
    piece("leg1" + sd, (B) => { B([q * 1.08, q * 1.02, 0.47], [0, 0, -0.185], pa, "cloth", 0.05); if (short) B([q * 0.92, q * 0.88, 0.4], [0, 0, -0.3], sk, "skin", 0.04); });
    piece("leg2" + sd, (B) => { B([q * 0.98, q * 0.95, 0.43], [0, 0, -0.175], short ? sk : pa, short ? "skin" : "cloth", 0.045); if (short) B([q * 1.03, q, 0.13], [0, 0, -0.33], "#f4f1ea", "cloth", 0.03); else B([q * 1.06, q * 1.03, 0.06], [0, 0, -0.335], shade(pa, 0.82), "cloth", 0.022); });
    piece("shoe" + sd, (B) => { B([0.31, 0.175, 0.125], [0.045, 0, 0.01], sh, "plastic", 0.055, { warp: (x, y, z) => [x, y, z - Math.max(0, x) * Math.max(0, z) * 2.2] }); B([0.312, 0.18, 0.05], [0.045, 0, -0.05], K.sole, "plastic", 0.02); if (n > 1) range(3).forEach((j) => B([0.022, 0.1, 0.012], [0.085 + 0.042 * j, 0, 0.062 - 0.018 * j], lin(sh).reduce((a, b) => a + b, 0) < 1.2 ? "#ffffff" : shade(sh, 0.6), "cloth", 0.006, { rot: RY(0.25) })); });
  });
  piece("head", (B, g) => {
    g.add(rbox([HX, HY, HZ], HR, n + 2), sk, "skin"); both.forEach((sy) => B([0.085, 0.055, 0.125], [-0.01, sy * (HY + 0.012), -0.02], sk, "skin", 0.026)); B([0.06, 0.066, 0.062], [HX + 0.012, 0, -0.052], shade(sk, 0.97), "skin", 0.027);
    const covered = ["beanie", "helmet", "chef", "cap"].includes(K.hat ?? ""), H = covered && !["long", "bob", "braids", "ponytail", "bald"].includes(K.hair) ? "buzz" : K.hair; hair(g, H as (typeof HAIRS)[number], K.hairc, n);
    if (has("beard")) { B([0.12, 0.52, 0.17], [HX - 0.035, 0, -0.215], K.hairc, "hair", 0.05); both.forEach((sy) => B([0.3, 0.06, 0.2], [0.05, sy * HY, -0.15], K.hairc, "hair", 0.028)); }
    if (K.hat) hat(g, K.hat as (typeof HATS)[number], (K.hatc as string) ?? "#e2483c", (K.hatt as string) ?? "#ffffff"); (["glasses", "headset"] as const).forEach((w) => has(w) && hat(g, w, (K[w] as string) ?? "#23242e", "#ffffff"));
    if (has("earrings")) both.forEach((sy) => g.ball(0.022, [-0.01, sy * (HY + 0.045), -0.095], "#ffd24a", "metal", [1, 1, 1], 10, 6));
  });
  return P;
};

// ------------------------------------------------------------------ from a pose to the place of every piece
const X = () => new THREE.Vector3(), Y1 = new THREE.Vector3(0, 1, 0);
/** the middle joint and the end of a limb with two parts */
const ik = (a: THREE.Vector3, t: THREE.Vector3, l1: number, l2: number, bend: THREE.Vector3): [THREE.Vector3, THREE.Vector3] => { const d = t.clone().sub(a), L = clamp(d.length(), 0.05, (l1 + l2) * 0.999), u = d.normalize(), x = (l1 * l1 - l2 * l2 + L * L) / (2 * L), h = Math.sqrt(Math.max(0, l1 * l1 - x * x)), v = bend.clone().addScaledVector(u, -bend.dot(u)); if (v.length() < 1e-4) v.set(0, 0, 1); return [a.clone().addScaledVector(u, x).addScaledVector(v.normalize(), h), a.clone().addScaledVector(u, L)]; };
/** matrix of a limb piece: its top at a, -z toward b, y as near as possible to lat */
const limbm = (a: THREE.Vector3, b: THREE.Vector3, lat: THREE.Vector3): M4 => { const z = a.clone().sub(b).normalize(), y = lat.clone().addScaledVector(z, -lat.dot(z)); if (y.length() < 1e-4) y.set(0, 1, 0); y.normalize(); return new THREE.Matrix4().makeBasis(y.clone().cross(z), y, z).setPosition(a); };
const at3 = (m: M4, x: number, y: number, z: number) => X().set(x, y, z).applyMatrix4(m);
/** the matrix of every piece in the world (x right, y away, z up). tick only moves the breath */
export const solve = (b: Pick<Body, "x" | "y" | "z" | "k" | "fa"> & { p: Pose }, F: Form, sec = 0): Record<string, M4> => {
  const p = b.p, O: Record<string, M4> = {}, S = mul(TR(b.x, b.y, b.z + 0.022), RZ(b.fa), SC(b.k)), lean = p.lean + F.lean, up = X().set(Math.sin(lean), Math.sin(p.side), Math.cos(lean)).normalize(), hip = X().set(...p.hip), br = Math.sin(sec * 2.5), fw = X().set(Math.cos(lean), 0, -Math.sin(lean)); fw.addScaledVector(up, -fw.dot(up)).normalize();
  const base = new THREE.Matrix4().makeBasis(fw, up.clone().cross(fw), up), part = new THREE.Matrix4().makeRotationFromQuaternion(new THREE.Quaternion().slerp(new THREE.Quaternion().setFromRotationMatrix(base), 0.55)), H = base.clone().setPosition(hip), CH = mul(H, RZ(p.tw)), neck = at3(H, 0, 0, 0.5), T = TR(hip.x, hip.y, hip.z);
  O.hips = mul(S, T, part, RZ(-p.tw * 0.5)); O.chest = mul(S, CH, SC(1 + 0.014 * br, 1 + 0.008 * br, 1 + 0.006 * br));
  ["L", "R"].forEach((sd, i) => {
    const sy = 1 - 2 * i, la = X().set(hip.x, hip.y + sy * F.lgy, hip.z - 0.03), f = X().set(...p.feet[i]); f.z += 0.1; const [kn, e] = ik(la, f, 0.42, 0.4, X().set(1, sy * 0.12, 0.1)), lat = X().set(-Math.sin(p.fy[i] * 0.5), Math.cos(p.fy[i] * 0.5), 0);
    O["leg1" + sd] = mul(S, limbm(la, kn, lat)); O["leg2" + sd] = mul(S, limbm(kn, e, lat)); O["shoe" + sd] = mul(S, TR(e.x, e.y, e.z - 0.018), RZ(p.fy[i]), RY(p.toe[i]));
    const a = at3(CH, 0, sy * F.shy, 0.435), eb = p.el[i], pole = X().set(eb[0], sy * eb[1], eb[2]), t = X().set(...p.hands[i]), near = clamp((Math.abs(t.y) - 0.1) * 12) * clamp((1.3 - t.z) * 10) * clamp((0.25 - t.x) * 10); if (sy * t.y > 0) t.y = sy * mix(sy * t.y, Math.max(sy * t.y, F.shy + 0.012), near); // a hanging hand stays outside the hip of a wide body
    const [el, e2] = ik(a, t, 0.3, 0.29, pole), n = e2.clone().sub(a).cross(pole); if (n.length() > 1e-4) n.normalize(); else n.copy(Y1); if (n.y < -0.2) n.negate(); O["arm1" + sd] = mul(S, limbm(a, el, n)); const L2 = limbm(el, e2, n); O["arm2" + sd] = mul(S, L2);
    const M = mul(S, L2, TR(0, 0, -0.3), RZ(sy * 0.25)), [cf, ci, ct] = p.curl[i]; O["palm" + sd] = M; O["fing" + sd] = mul(M, TR(-0.022, 0, -0.092), RX(-sy * cf)); O["index" + sd] = mul(M, TR(0.04, 0, -0.092), RX(-sy * ci)); O["thumb" + sd] = mul(M, TR(0.062, -sy * 0.012, -0.035), RY(-0.75 + ct * 0.35), RX(-sy * ct * 0.8));
  });
  O.head = mul(S, TR(neck.x, neck.y, neck.z), part, RZ(p.yaw), RY(p.nod), RX(p.tilt * 0.8), TR(0.018, 0, 0.045 + HZ * F.hs), SC(F.hs)); return O;
};

// ------------------------------------------------------------------ the face: drawn fresh for every picture, on the surface of the head (people.py face)
type Col = [number, number, number, number?];
export class Face {
  P: number[] = []; N: number[] = []; C: number[] = []; I: number[] = []; geo = new THREE.BufferGeometry();
  private at: Record<string, THREE.BufferAttribute> = {};
  constructor(max = 1600) { for (const [k, n] of [["position", 3], ["normal", 3], ["color", 4]] as const) { const a = new THREE.BufferAttribute(new Float32Array(max * n), n); a.setUsage(THREE.DynamicDrawUsage); this.geo.setAttribute(k, a); this.at[k] = a; } this.at.index = new THREE.BufferAttribute(new Uint16Array(max * 6), 1); this.at.index.setUsage(THREE.DynamicDrawUsage); this.geo.setIndex(this.at.index); }
  private put(y: number, z: number, d: number, c: Col) { this.P.push(surf(y, z) + d, y, z); const s = Math.sign(y) * Math.min(1, Math.abs(y) / HY) ** 3 * 0.6, L = Math.hypot(1, s); this.N.push(1 / L, s / L, 0); this.C.push(c[0], c[1], c[2], c[3] ?? 0.04); return this.P.length / 3 - 1; }
  private band(A: number[][], B: number[][], d: number, c: Col, rows = 1) { const b = this.P.length / 3, n = A.length; for (let q = 0; q <= rows; q++) A.forEach((a, j) => this.put(mix(a[0], B[j][0], q / rows), mix(a[1], B[j][1], q / rows), d, c)); for (let q = 0; q < rows; q++) for (let j = 0; j < n - 1; j++) { const i = b + q * n + j; this.quad(i, i + 1, i + n + 1, i + n); } }
  private tri(a: number, b: number, c: number) { const y = (i: number) => this.P[i * 3 + 1], z = (i: number) => this.P[i * 3 + 2], s = (y(b) - y(a)) * (z(c) - z(a)) - (z(b) - z(a)) * (y(c) - y(a)); if (s > 0) this.I.push(a, b, c); else this.I.push(a, c, b); } // always faces outward
  private quad(a: number, b: number, c: number, d: number) { this.tri(a, b, c); this.tri(a, c, d); }
  private disc(y: number, z: number, ry: number, rz: number, d: number, c: Col, c2: Col = c, n = 20, fit?: (y: number, z: number) => number[], rings = 1) { const F = fit ?? ((a: number, b: number) => [a, b]), o = F(y, z), b = this.put(o[0], o[1], d, c); for (let r = 1; r <= rings; r++) for (let j = 0; j < n; j++) { const e = r / rings, q = F(y + ry * e * Math.cos((2 * PI * j) / n), z + rz * e * Math.sin((2 * PI * j) / n)); this.put(q[0], q[1], d, c.map((v, i) => mix(v ?? 0.04, c2[i] ?? v ?? 0.04, e)) as Col); } for (let j = 0; j < n; j++) { const j1 = (j + 1) % n; this.tri(b, b + 1 + j, b + 1 + j1); for (let r = 1; r < rings; r++) { const p = b + 1 + (r - 1) * n; this.quad(p + j, p + n + j, p + n + j1, p + j1); } } }
  draw(p: Pose, K: Look, sec: number) {
    this.P = []; this.N = []; this.C = []; this.I = []; const sk = lin(K.skin), SK = (k: number): Col => [sk[0] * k, sk[1] * k, sk[2] * k], skin: Col = [...sk], { brow: br, wide, smile } = p, op = p.open, heavy = p.lid, ink: Col = lin("#1c1420"), es = (K.eye as number | undefined) ?? 1, red = lin("#ff5a5a"), U15 = range(15).map((j) => -Math.cos((PI * j) / 14)), N = 15, U = range(N + 1).map((j) => -Math.cos((PI * j) / N));
    for (const sg of [-1, 1]) { const k = 0.28 + 0.22 * Math.max(0, smile) + 0.5 * p.blush; this.disc(sg * 0.172, -0.112, 0.046, 0.032, 0.0012, sk.map((a, i) => mix(a, red[i], k)) as Col, skin, 24, undefined, 4); }
    for (const sg of [-1, 1]) {
      const y0 = sg * 0.122, z0 = 0.012, w = 0.066 * es * clamp(wide, 0.9, 1.12), h = 0.082 * es * clamp(wide, 0.72, 1.3), inn = -sg, lid = clamp(Math.max(heavy, wide < 0.9 ? 1 - wide / 0.9 : 0, br < 0 ? 0.24 * clamp(-br) : 0, 0.05)), low = 0.22 * clamp(smile) + 0.12 * clamp(-br) + 0.1 * heavy;
      const top = (u: number) => h * (1 - Math.abs(u) ** 3.2) ** (1 / 2.6), cut = (u: number) => h * (1 - 2 * lid) + h * u * inn * (0.22 * Math.max(0, br) * clamp((1.35 - wide) * 5) - 0.6 * clamp(-br)), LO = U.map((u) => Math.max(-top(u), -h * (1 - 2 * low))), HI = U.map((u, i) => Math.max(Math.min(top(u), Math.max(cut(u), -h * 0.92)), LO[i])), E = (L: number[], e = 1, dz = 0) => U.map((u, i) => [y0 + u * w * e, z0 + L[i] + dz]);
      if (lid > 0.7) { const m = (u: number) => z0 - h * 0.25 + (smile > 0.4 ? h * 0.3 : -h * 0.16) * (1 - u * u); this.band(U.map((u) => [y0 + u * w * 1.05, m(u) + 0.008]), U.map((u) => [y0 + u * w * 1.05, m(u) - 0.008 * (1 - 0.5 * u * u)]), 0.004, ink); }
      else {
        this.band(E(HI, 1.08, 0.01), E(LO), 0.0018, SK(0.5)); this.band(E(HI), E(LO), 0.003, [0.8, 0.81, 0.84, 0.06]);
        const fit = (y: number, z: number) => { const u = clamp((y - y0) / w, -0.985, 0.985); let j = 0; while (j < N - 1 && U[j + 1] < u) j++; const t = clamp((u - U[j]) / Math.max(U[j + 1] - U[j], 1e-5)); return [y0 + u * w, clamp(z, z0 + mix(LO[j], LO[j + 1], t), z0 + mix(HI[j], HI[j + 1], t))]; };
        const iy = y0 + p.lx * w * 0.42 - sg * 0.004, iz = z0 + p.lz * h * 0.4 - 0.002, e = lin(K.eyes), r = 0.043 * es * mix(1, 0.84, clamp((wide - 1.05) * 4));
        this.disc(iy, iz, r, r * 1.12, 0.0042, e.map((q) => q * 0.8) as Col, e.map((q) => q * 0.42) as Col, 34, fit); this.disc(iy, iz, r * 0.56, r * 0.64, 0.0052, [0.008, 0.007, 0.012], undefined, 34, fit); this.disc(iy + 0.014, iz + 0.02, 0.0125, 0.014, 0.0062, [1, 1, 1, 0.8], undefined, 20, fit); this.disc(iy - 0.013, iz - 0.018, 0.006, 0.007, 0.0062, [0.8, 0.85, 0.95, 0.3], undefined, 10, fit);
        this.band(E(HI, 1.1, 0.013), E(HI, 1.04, -0.001), 0.0066, ink); // lash line
      }
      // brow: a thick bar. up in the middle = worried, down in the middle = angry
      const by = y0 + sg * 0.004, bz = z0 + 0.118 + 0.03 * Math.max(0, br) + 0.055 * clamp(wide - 1, -0.2, 0.35) - 0.034 * clamp(-br, 0, 1.4) - 0.05 * Math.min(heavy, 0.6) * 0.8 + 0.012 * clamp(smile) - p.one * 0.03 * sg, sl = inn * (0.5 * clamp(br, 0, 1.4) - 0.62 * clamp(-br, 0, 1.4)), T = range(7).map((j) => (j / 6) * 2 - 1), c = lin(shade((K.browc as string) ?? K.hairc, 0.72)), mid = (u: number) => [by + u * 0.068, bz + u * 0.068 * Math.sin(sl) + 0.01 * (1 - u * u)], th = (u: number) => 0.0165 * (1 - (u * sg > 0 ? 0.35 : 0) * u * u);
      this.band(T.map((u) => [mid(u)[0], mid(u)[1] + th(u)]), T.map((u) => [mid(u)[0], mid(u)[1] - th(u)]), 0.01, c);
    }
    // mouth
    const rd = clamp(p.round), mw = 0.08 * p.mw * mix(1, 0.56, rd) * (1 + 0.22 * clamp(smile) - 0.12 * clamp(-smile)), mz = -0.15 - 0.012 * clamp(op), cv = 0.034 * smile * mix(1, 0.3, clamp(op)) + 0.012 * smile, cur = (u: number) => mz + cv * (Math.abs(u) ** 1.8 - 0.45);
    if (op < 0.06) { this.band(U15.map((u) => [u * mw, cur(u) + 0.0085 * (1 - 0.55 * u * u)]), U15.map((u) => [u * mw, cur(u) - 0.0085 * (1 - 0.55 * u * u)]), 0.003, SK(0.16)); this.disc(0, mz - cv * 0.45 - 0.03, 0.03, 0.007, 0.0014, SK(0.8), skin, 14); }
    else {
      const H = 0.088 * clamp(op, 0, 1.25) * mix(1, 1.08, rd), hi = (u: number) => cur(u) + H * 0.3 * (1 - Math.abs(u) ** 2.5) ** 0.6, dn = (u: number) => Math.max(cur(u) - H * 0.8 * (1 - Math.abs(u) ** mix(2.6, 2, rd)) ** 0.55, -HZ + 0.035), A = U15.map((u) => [u * mw, hi(u)]), B = U15.map((u) => [u * mw, dn(u)]), rim = 0.009;
      this.band(A.map(([y, z]) => [y * 1.1, z + rim]), B.map(([y, z]) => [y * 1.1, z - rim]), 0.0022, SK(0.32), 7); this.band(A, B, 0.0034, [0.05, 0.006, 0.012], 7);
      const fit = (y: number, z: number) => { const yy = clamp(y, -mw * 0.96, mw * 0.96); return [yy, Math.max(z, dn(clamp(yy / mw, -0.96, 0.96)) + 0.003)]; }; this.disc(0, Math.min(dn(0) + H * 0.12, mz), mw * 0.56, H * 0.36, 0.005, [0.62, 0.12, 0.13], [0.5, 0.07, 0.09], 24, fit, 4);
      const tq = Math.min(0.024, H * 0.3) * clamp((op - 0.16) * 8) * clamp((0.75 - rd) * 5) * clamp(p.teeth); if (tq > 0.001) this.band(U15.map((u) => [u * mw * 0.86, hi(u * 0.86) - 0.001]), U15.map((u) => [u * mw * 0.84, hi(u * 0.86) - tq * (1 - u ** 6)]), 0.0062, [0.84, 0.84, 0.81, 0.08], 2);
    }
    if (p.tear) for (const sg of [-1, 1]) { const t = (sec * 0.55 + (sg > 0 ? 0.5 : 0)) % 1; this.disc(sg * 0.15, -0.075 - 0.16 * t, 0.015, 0.022 * (1 - 0.3 * t), 0.01, [0.55, 0.8, 1], [0.3, 0.55, 0.9], 14); this.band([-0.01, 0.01].map((e) => [sg * 0.15 + e, -0.06]), [-0.008, 0.008].map((e) => [sg * 0.15 + e, -0.075 - 0.16 * t]), 0.006, [0.5, 0.72, 0.95]); }
    if (p.sweat) { const t = (sec * 0.45) % 1; this.disc(0.215, 0.15 - 0.1 * t, 0.014, 0.022, 0.01, [0.6, 0.85, 1], [0.35, 0.6, 0.95], 14); }
    for (const [k, v] of [["position", this.P], ["normal", this.N], ["color", this.C], ["index", this.I]] as const) { const a = this.at[k]; if (v.length > a.array.length) throw new Error(`the face has more points than expected (${k} ${v.length})`); (a.array as Float32Array).set(v); a.needsUpdate = true; }
    this.geo.setDrawRange(0, this.I.length); return this;
  }
}

export type Person = { root: THREE.Group; set: (b: Body) => void; form: Form };
export const person = (look: Actor): Person => {
  const K = { ...DEFAULT, ...look } as Look, form = formOf(K.build), root = new THREE.Group(), P = bodyParts(K), O: Record<string, THREE.Group> = {}, face = new Face(), fm = new THREE.Mesh(face.geo, stuff("face")); fm.frustumCulled = false; fm.receiveShadow = true; fm.matrixAutoUpdate = false;
  for (const k of PARTS) { const g = P[k].make(); g.matrixAutoUpdate = false; g.traverse((q) => { q.frustumCulled = false; }); O[k] = g; root.add(g); } root.add(fm);
  return { root, form, set: (b) => { const M = solve(b, form, b.t); for (const k of PARTS) { O[k].matrix.copy(M[k]); O[k].matrixWorldNeedsUpdate = true; } fm.matrix.copy(M.head); fm.matrixWorldNeedsUpdate = true; face.draw(b.p, K, b.t); } };
};
export { ss };
