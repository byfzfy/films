// Animation engine for Wall-Short: every pose is a pure function of a (fractional) frame f.
import { DIM, Pose, Vec, skeleton } from "./rig";
import { BREAK_F, FIST_START, HITS, LaneId, MAD_HAMMER, MAD_KO, MAD_LAST, MOT_QUIT, OBS_FALL } from "./timeline";

export const G = 345, WALLX = 690, FACE_X = WALLX - 20, SCALE = 1.2;
export const clamp = (v: number, a: number, b: number) => Math.min(b, Math.max(a, v));
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const ease = (t: number) => { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); };
export const easeIn = (t: number) => clamp(t, 0, 1) ** 2.2;
export const easeOut = (t: number) => 1 - (1 - clamp(t, 0, 1)) ** 2.4;
export const hash = (n: number) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

export const shoulderOf = (hip: Vec, lean: number): Vec => { const s = Math.sin(lean), c = Math.cos(lean); return [hip[0] + s * DIM.spine - s * 6, hip[1] - c * DIM.spine + c * 6]; };

/** previous and next hit around f (frames), with indices */
export const around = (id: LaneId, f: number) => {
  const hs = HITS[id];
  let pi = -1;
  for (let i = 0; i < hs.length; i++) { if (hs[i].f <= f) pi = i; else break; }
  const prev = pi >= 0 ? hs[pi] : null, next = hs[pi + 1] ?? null;
  return { prev, next, pi, ni: pi + 1, since: prev ? f - prev.f : 999, lead: next ? next.f - f : 999, gap: prev && next ? next.f - prev.f : 40 };
};

// ---- pickaxe swing ---------------------------------------------------------------------
const READY = 0.62, WIND = -2.55, IMPACT = 0.1, STRIKE = 4, HOLD = 2;
const settle = (s: number) => {
  if (s < HOLD) return IMPACT; // hit-stop
  const t = s - HOLD;
  const bounce = -0.42 * Math.sin(clamp(t / 7, 0, 1) * Math.PI) * Math.exp(-t / 9); // tool kicks back off the wall
  return lerp(IMPACT, READY, ease(t / 14)) + bounce;
};
export type Swing = { th: number; lean: number; dip: number; shift: number; squash: number; striking: boolean };
export const swing = (id: LaneId, f: number, tired = 0): Swing => {
  const a = around(id, f);
  const gap = a.prev && a.next ? a.next.f - a.prev.f : 60;
  const wd = Math.max(STRIKE + 3, Math.min(20 + tired * 10, gap - 5));
  const s = a.since;
  if (a.next && a.lead <= STRIKE) {
    const k = 1 - a.lead / STRIKE;
    return { th: lerp(WIND, IMPACT, easeIn(k)), lean: lerp(-0.14, 0.46, easeIn(k)), dip: 0, shift: 10 * k, squash: 1, striking: true };
  }
  if (a.next && a.lead <= wd) {
    const k = (wd - a.lead) / (wd - STRIKE);
    const st = settle(a.prev ? a.next.f - wd - a.prev.f : 99);
    const kk = ease(k) ** 0.8;
    return { th: lerp(st, WIND, kk), lean: lerp(0.12, -0.14, kk), dip: -4 * kk, shift: -6 * kk, squash: 1 + 0.03 * kk, striking: false };
  }
  const th = settle(s);
  const recoil = s < 40 ? Math.exp(-Math.max(0, s - HOLD) / 6) : 0;
  return { th, lean: lerp(0.12, 0.46, recoil) + 0.06 * Math.sin(clamp(s / 10, 0, 1) * Math.PI) * recoil, dip: 16 * recoil, shift: 10 * recoil, squash: 1 - 0.08 * Math.exp(-Math.max(0, s) / 4), striking: false };
};

// ---- Madness punches -------------------------------------------------------------------
export type Punch = { hands: [Vec, Vec]; hip: Vec; lean: number; hitHand: 0 | 1; ext: number; target: Vec };
export const MAD_X = 545;
export const punch = (f: number, breath: number): Punch => {
  const a = around("mad", f);
  const ni = Math.max(a.ni, 14);
  const hand = (ni % 2) as 0 | 1;
  const gap = a.gap;
  const wd = Math.min(5, gap - 2);
  let ext = 0;
  if (a.next && a.next.tool === "fist" && a.lead <= wd) ext = easeIn(1 - a.lead / wd) * (a.lead <= 2 ? 1 : 0.85);
  else if (a.prev && a.prev.tool === "fist") ext = a.since < 1.5 ? 1 : Math.exp(-(a.since - 1.5) / 2.2);
  const j = hash(ni * 7.7);
  const target: Vec = [FACE_X - 4, G - 150 + (j - 0.5) * 36];
  const lunge = 22 * ext;
  const hip: Vec = [MAD_X + lunge - 10, G - 104 + breath + 6 * ext];
  const lean = 0.18 + 0.22 * ext;
  const sh = shoulderOf(hip, lean);
  const chamber: Vec = [sh[0] - 22, sh[1] + 30];
  const guard: Vec = [sh[0] + 28, sh[1] + 16];
  const hit: Vec = [lerp(chamber[0], target[0], ext), lerp(chamber[1], target[1], ext)];
  const prevHand = 1 - hand;
  const backK = a.prev && a.prev.tool === "fist" ? Math.exp(-a.since / 2.5) : 0;
  const other: Vec = [lerp(guard[0], target[0], backK * 0.4), lerp(guard[1], target[1], backK * 0.4)];
  const hands: [Vec, Vec] = hand === 0 ? [hit, other] : [other, hit];
  void prevHand;
  return { hands, hip, lean, hitHand: hand, ext, target };
};

// ---- state per lane --------------------------------------------------------------------
export type Prop = { kind: "pick" | "handle" | "head"; a: Vec; b: Vec };
export type Frame = { pose: Pose; props: Prop[]; glow: number; fists: boolean; stars: number; sweat: number; dust: Vec | null; trail: boolean };
export const X0 = 455;

const walk = (f: number, x: number, speed: number, breath: number) => {
  const ph = f * speed;
  const st = 34;
  const fb: Vec = [x - st / 2 + Math.sin(ph) * 18, G - Math.max(0, Math.cos(ph)) * 12];
  const ff: Vec = [x + st / 2 - Math.sin(ph) * 18, G - Math.max(0, -Math.cos(ph)) * 12];
  return { feet: [fb, ff] as [Vec, Vec], hip: [x, G - 108 + breath - Math.abs(Math.sin(ph)) * 4] as Vec };
};

export const frameOf = (id: LaneId, f: number): Frame => {
  const breath = Math.sin(f * 0.09 + id.length) * 1.8;
  const out: Frame = { pose: null as unknown as Pose, props: [], glow: 1, fists: false, stars: 0, sweat: 0, dust: null, trail: false };
  const feet0: [Vec, Vec] = [[X0 - 36, G], [X0 + 32, G]];

  if (id === "mot" && f >= MOT_QUIT) {
    const t = ease((f - MOT_QUIT) / 18);
    const sigh = Math.sin(f * 0.06) * 3;
    out.pose = { hip: [X0 - 24, G - lerp(108, 34, t) + sigh * 0.5], face: 1, lean: lerp(0.1, -0.32, t), tilt: 0.4 * t, feet: [[X0 + 16, G], [X0 + 66, G]], hands: [[X0 + 2, G - 40 + sigh], [X0 + 52, G - 60 + sigh]], expr: { brow: 0.9, mouth: "frown", eyes: "closed" } };
    out.glow = lerp(1, 0.2, t);
    out.props.push({ kind: "pick", a: [X0 - 80, G - 6], b: [X0 + 30, G - 10] });
    out.dust = f - MOT_QUIT < 14 ? [X0 - 20, G] : null;
    return out;
  }
  if (id === "mad") {
    if (f >= MAD_KO) {
      const t = ease((f - MAD_KO) / 14);
      out.pose = { hip: [MAD_X - 40 - 30 * t, G - lerp(104, 16, t)], face: 1, lean: lerp(0.1, -1.52, t), feet: [[MAD_X + 20, G], [MAD_X + 46, G - 4]], hands: [[MAD_X - 150, G - 8], [MAD_X - 128, G - 24]], expr: { brow: 0.4, mouth: "o", eyes: "x" } };
      out.glow = lerp(1, 0.25, t); out.stars = 1; out.dust = f - MAD_KO > 10 && f - MAD_KO < 26 ? [MAD_X - 80, G] : null;
      out.props.push({ kind: "handle", a: [150, G - 6], b: [260, G - 14] });
      return out;
    }
    if (f >= MAD_HAMMER) {
      const s = f - MAD_HAMMER;
      // thrown handle lies behind him after s=18
      const thrown = s >= 12;
      if (thrown) {
        const k = clamp((s - 12) / 16, 0, 1);
        const hx = lerp(X0 + 30, 205, k), hy = lerp(G - 230, G - 10, k) - Math.sin(k * Math.PI) * 120;
        const ang = k * 9 + 0.2;
        out.props.push({ kind: "handle", a: [hx - Math.cos(ang) * 55, hy - Math.sin(ang) * 10], b: [hx + Math.cos(ang) * 55, hy + Math.sin(ang) * 10] });
      }
      if (f >= MAD_LAST + 3) {
        // dizzy: sways, stars circle
        const t = f - MAD_LAST;
        const sway = Math.sin(t * 0.32) * 0.22;
        const hip: Vec = [MAD_X - 14 + Math.sin(t * 0.32) * 14, G - 104 + breath];
        out.pose = { hip, face: 1, lean: sway, tilt: -sway * 1.6, feet: [[MAD_X - 44, G], [MAD_X + 24, G]], hands: [[hip[0] - 60, hip[1] + 30 + Math.sin(t * 0.3) * 20], [hip[0] + 60, hip[1] + 20 - Math.sin(t * 0.3) * 20]], expr: { brow: 0.6, mouth: "o", eyes: "wide" }, look: [Math.cos(t * 0.5), Math.sin(t * 0.5)] };
        out.stars = 1;
        return out;
      }
      if (f >= FIST_START - 6) {
        const p = punch(f, breath);
        const crazy = hash(Math.floor(f / 7)) > 0.5;
        out.pose = { hip: p.hip, face: 1, lean: p.lean, feet: [[MAD_X - 46, G], [MAD_X + 30, G]], hands: p.hands, expr: { brow: -0.9, mouth: crazy ? "grin" : "shout", eyes: "wide" }, look: [0.8, -0.1], squash: 1 - 0.05 * p.ext };
        out.fists = true; out.sweat = 0.3;
        return out;
      }
      if (s < 12) {
        // stares at the broken handle
        const k = ease(s / 6);
        const hip: Vec = [X0, G - 108 + breath];
        const sh = shoulderOf(hip, 0.05);
        const h1: Vec = [sh[0] + 40, sh[1] - 30 * k + 10], h2: Vec = [sh[0] + 62, sh[1] - 40 * k];
        out.pose = { hip, face: 1, lean: 0.05, tilt: -0.15, feet: feet0, hands: [h1, h2], expr: { brow: 0.8, mouth: "o", eyes: "wide" }, look: [0.6, -0.6] };
        out.props.push({ kind: "handle", a: [h1[0] - 30, h1[1] + 22], b: [h2[0] + 26, h2[1] - 26] });
        return out;
      }
      if (s < 18) {
        // throw: arm whips back
        const k = ease((s - 12) / 6);
        const hip: Vec = [X0, G - 108 + breath];
        const sh = shoulderOf(hip, -0.1 * k);
        out.pose = { hip, face: 1, lean: -0.1 * k, feet: feet0, hands: [[sh[0] - 70 * k, sh[1] - 50 * k], [sh[0] + 30, sh[1] + 30]], expr: { brow: -0.8, mouth: "grin", eyes: "wide" } };
        return out;
      }
      // walks up to the wall, grinning, cracking knuckles
      const k = ease((f - MAD_HAMMER - 18) / Math.max(1, FIST_START - 6 - MAD_HAMMER - 18));
      const x = lerp(X0, MAD_X - 8, k);
      const w = walk(f, x, 0.55, breath);
      const sh = shoulderOf(w.hip, 0.15);
      out.pose = { hip: w.hip, face: 1, lean: 0.15, feet: k >= 1 ? [[MAD_X - 46, G], [MAD_X + 30, G]] : w.feet, hands: [[sh[0] + 30, sh[1] + 34], [sh[0] + 36, sh[1] + 30]], expr: { brow: -0.9, mouth: "grin", eyes: "wide" } };
      out.fists = true;
      return out;
    }
  }
  if (id === "obs" && f >= OBS_FALL) {
    const t = ease((f - OBS_FALL) / 16);
    const crawl = f >= BREAK_F ? clamp((f - BREAK_F) / 90, 0, 1) * 60 : 0;
    const wob = f >= BREAK_F ? Math.sin(f * 0.22) * 12 : Math.sin(f * 0.08) * 2;
    const x = X0 - 6 + crawl;
    out.pose = { hip: [x, G - lerp(108, 44, t)], face: 1, lean: lerp(0.3, 1.25, t), feet: [[x - 40, G], [x - 64, G]], hands: [[x + 84 + wob, G - 2], [x + 116 - wob, G - 4]], expr: { brow: 1, mouth: "grit", eyes: "dot" }, look: [0.8, -0.4] };
    out.glow = 0.5; out.sweat = 1; out.dust = f - OBS_FALL > 6 && f - OBS_FALL < 22 ? [X0 + 40, G] : null;
    out.props.push({ kind: "pick", a: [X0 + 110, G - 6], b: [X0 + 230, G - 12] });
    return out;
  }
  if (id === "dis" && f >= BREAK_F + 6) {
    const t = f - BREAK_F - 6;
    const step = clamp(t / 50, 0, 1);
    const x = X0 + ease(step) * 70;
    const jump = Math.max(0, Math.sin(t * 0.17)) * 26 * clamp(t / 20, 0, 1);
    const hip: Vec = [x, G - 108 - jump];
    out.pose = { hip, face: 1, lean: 0.04, feet: [[x - 30, G - jump * 0.7], [x + 30, G - jump * 0.3]], hands: [[x - 44, G - 330 - jump], [x + 48, G - 338 - jump]], expr: { brow: -0.5, mouth: "grin", eyes: "focus" }, squash: 1 + (jump > 0 ? 0.04 : -0.05) };
    out.glow = 1.8;
    out.props.push({ kind: "pick", a: [x - 44, G - 330 - jump], b: [x - 44 + 30, G - 330 - jump - 150] });
    return out;
  }
  // ---- pickaxe swing (all lanes until their story turn)
  const tired = id === "mot" ? clamp((f - 120) / 220, 0, 1) : id === "obs" ? clamp((f - 450) / 450, 0, 1) : 0;
  const sw = swing(id, f, tired);
  const hip: Vec = [X0 + sw.shift, G - 108 + sw.dip + breath + tired * 6];
  const lean = sw.lean + tired * 0.12;
  const sh = shoulderOf(hip, lean);
  const r = 44;
  const g1: Vec = [sh[0] + Math.cos(sw.th) * r, sh[1] + Math.sin(sw.th) * r];
  const g2: Vec = [sh[0] + Math.cos(sw.th) * (r + 26), sh[1] + Math.sin(sw.th) * (r + 26)];
  const headD = r + 26 + 98;
  const head: Vec = [sh[0] + Math.cos(sw.th) * headD, sh[1] + Math.sin(sw.th) * headD];
  const a = around(id, f);
  const mouth = id === "mot" ? (tired > 0.55 ? "frown" : tired > 0.25 ? "flat" : "grin") : id === "mad" ? "grin" : id === "obs" ? (a.since < 6 ? "shout" : "grit") : "flat";
  const eyes = id === "mad" ? "wide" : id === "dis" ? "focus" : id === "mot" && tired > 0.7 ? "closed" : "dot";
  const brow = id === "mot" ? tired * 1.0 - 0.2 : id === "mad" ? -0.8 : id === "obs" ? -1 : -0.45;
  out.pose = { hip, face: 1, lean, feet: [[X0 - 38 + sw.shift * 0.2, G], [X0 + 34 + sw.shift * 0.6, G]], hands: [g1, g2], expr: { brow, mouth, eyes } as Pose["expr"], look: [0.7, sw.striking ? 0.3 : -0.2], squash: sw.squash };
  out.props.push({ kind: "pick", a: [sh[0] + Math.cos(sw.th) * (r - 16), sh[1] + Math.sin(sw.th) * (r - 16)], b: head });
  out.trail = sw.striking || a.since < 3;
  out.sweat = id === "obs" ? 0.4 + tired * 0.6 : id === "mot" ? tired : 0;
  out.glow = id === "dis" ? 1.1 : 1 - tired * 0.4;
  return out;
};

export const fistsOf = (pose: Pose) => skeleton(pose).arms.map((a) => a.end) as Vec[];
