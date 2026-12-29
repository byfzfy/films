// THE FLOOR IS LAVA: pillars over a lava lake. Every pillar is a pure function of the frame.
// World units: y grows downward. Pillar tops rest at TOP; lava surface at LAVA.
// Grid: 120 BPM at 30 fps = 15 frames a beat, 60 a bar. Frame 90 is the "GO" downbeat, so any
// 120 BPM phonk with its drop placed at 3.0 s lines up with every hop, crack and splash.

export const FPS = 30;
export const DURATION = 1150; // 38.3 s
export const BEAT = 15;
export const BAR = 60;
export const GO = 90;
export const beat = (n: number) => GO + n * BEAT;

export const TOP = 1000;
export const LAVA = 1190;

const clamp = (v: number, a: number, b: number) => Math.max(a, Math.min(b, v));
const smooth = (t: number) => t * t * (3 - 2 * t);

export type Kind = "start" | "stone" | "cracked" | "gold" | "bob" | "exit";
export type Pillar = {
  id: string;
  x: [number, number];
  kind: Kind;
  /** frame the pillar starts to sink (warning cracks glow for CRACK_LEAD frames before) */
  sink?: number;
};
export const CRACK_LEAD = 45;
export const SINK_DUR = 50;

export const PILLARS: Pillar[] = [
  { id: "S", x: [-520, 260], kind: "start" },
  { id: "P1", x: [420, 640], kind: "stone" },
  { id: "P2", x: [790, 990], kind: "cracked", sink: 330 },
  { id: "P3", x: [1130, 1330], kind: "stone" },
  { id: "P4", x: [1480, 1680], kind: "cracked", sink: 625 },
  { id: "P5", x: [1820, 2010], kind: "stone" },
  { id: "G", x: [2150, 2370], kind: "gold", sink: 865 },
  { id: "P6", x: [2500, 2660], kind: "bob" },
  { id: "EXIT", x: [2840, 3700], kind: "exit" },
];
export const pillar = (id: string) => PILLARS.find((p) => p.id === id)!;

/** The bobbing pillar is up during these windows (rises / sinks over 12 frames). */
export const BOB_UP: [number, number][] = [
  [580, 640],
  [700, 760],
  [820, 880],
  [940, 1000],
];
const bobDown = (f: number) => {
  let up = 0;
  for (const [a, b] of BOB_UP) {
    up = Math.max(up, smooth(clamp((f - a + 12) / 12, 0, 1)) * smooth(clamp((b - f) / 12, 0, 1)));
  }
  return (1 - up) * 260;
};

/** Anger's stomps shake P4 (and crack it). */
export const STOMPS: { f: number; a: number }[] = [
  { f: beat(29), a: 0.5 }, // 525
  { f: beat(30), a: 0.5 },
  { f: beat(31), a: 0.7 },
  { f: beat(32), a: 0.7 },
  { f: beat(33), a: 0.9 },
  { f: beat(34), a: 1 }, // 600
];

/** Extra vertical offset of a pillar's top at frame f (positive = lower). */
export const pillarDrop = (p: Pillar, f: number) => {
  if (p.kind === "bob") return bobDown(f);
  if (p.sink === undefined) return 0;
  const t = clamp((f - p.sink) / SINK_DUR, 0, 1);
  let shake = 0;
  if (f > p.sink - CRACK_LEAD && f < p.sink + SINK_DUR) shake = Math.sin(f * 2.3) * (f < p.sink ? 2.5 : 4);
  return t * t * 520 + shake;
};
/** Sideways shake for drawing. */
export const pillarShake = (p: Pillar, f: number) => {
  let s = 0;
  if (p.sink !== undefined && f > p.sink - CRACK_LEAD && f < p.sink + SINK_DUR) s += Math.sin(f * 3.1) * (f < p.sink ? 3 : 6);
  if (p.id === "P4") for (const st of STOMPS) {
    const d = f - st.f;
    if (d >= 0 && d < 10) s += Math.sin(d * 2.5) * 9 * st.a * Math.exp(-d / 4);
  }
  return s;
};
/** 0..1 how cracked a pillar looks. */
export const crackAmt = (p: Pillar, f: number) => {
  if (p.sink === undefined) return 0;
  if (p.id === "P4") {
    let c = 0;
    for (const st of STOMPS) if (f >= st.f) c += 0.15;
    return Math.min(1, c + clamp((f - (p.sink - CRACK_LEAD)) / CRACK_LEAD, 0, 1) * 0.3);
  }
  return clamp((f - (p.sink - CRACK_LEAD)) / CRACK_LEAD, 0, 1);
};

export const surfaceY = (x: number, f: number): number | null => {
  for (const p of PILLARS) if (x >= p.x[0] - 6 && x <= p.x[1] + 6) return TOP + pillarDrop(p, f);
  return null;
};
export const groundAt = (x: number, f: number) => surfaceY(x, f) ?? TOP;

/** Lava surface height at x (gentle waves, a swell when something falls in). */
export const SPLASHES: { x: number; f: number; big?: boolean }[] = [
  { x: 890, f: 372 }, // Talent rides P2 under
  { x: 1400, f: 498 }, // Lust
  { x: 1580, f: 668 }, // Anger rides P4 under
  { x: 2260, f: 908 }, // Ego rides the gold pillar under
];
export const lavaY = (x: number, f: number) => {
  let y = LAVA + Math.sin(x * 0.012 + f * 0.11) * 6 + Math.sin(x * 0.031 - f * 0.07) * 4;
  for (const s of SPLASHES) {
    const t = f - s.f;
    if (t < 0 || t > 50) continue;
    y -= 30 * Math.exp(-t / 14) * Math.cos(t * 0.35) * Math.exp(-((x - s.x) ** 2) / (2 * 110 ** 2));
  }
  return y;
};
