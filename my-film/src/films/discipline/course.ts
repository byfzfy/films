// DISCIPLINE ADAPTS: the obstacle course. Every obstacle is a pure function of the frame,
// so the timing the story depends on ("third swing", "rides the tilt", "the window") is exact.
// World units: y grows downward, every platform top sits on y = 1000.

export const FPS = 60;
export const DURATION = 3600; // 60 s

// Music grid: NCS "Montagem Toma", 130 BPM, cue cut on a bar line (see MUSIC_LICENSE.md).
export const BEAT = (60 / 130) * FPS; // 27.692 frames
export const BAR = BEAT * 4; // 110.77 frames
export const beat = (n: number) => Math.round(n * BEAT);
export const bar = (k: number) => Math.round(k * BAR);

export const TOP = 1000;
export const NET_Y = 1360;

export type Range = [number, number];
export const PLATFORMS: { id: string; x: Range }[] = [
  { id: "S", x: [-900, 640] },
  { id: "A", x: [1140, 1500] },
  { id: "B", x: [2230, 2440] },
  { id: "C", x: [3200, 3800] },
  { id: "E", x: [4280, 4440] },
  { id: "F", x: [4960, 5900] },
];
export const STAGE_LINE = 3222; // painted "FINAL STAGE" edge

// ---- swinging obstacle 1 (start gap) --------------------------------------------------
export const P1 = { px: 890, py: 400, L: 500, r: 62, A: 1.45 };
/** Bottom of the swing on every bar line; moving right on odd bars, left on even bars. */
export const p1Angle = (f: number) => P1.A * Math.sin(Math.PI * (f / BAR - 3));
export const p1Bob = (f: number): [number, number] => {
  const a = p1Angle(f);
  return [P1.px + P1.L * Math.sin(a), P1.py + P1.L * Math.cos(a)];
};

// ---- swinging obstacle 2 (low duck bar on the final stage) -----------------------------
export const P2 = { px: 3480, py: 500, L: 270, r: 42, A: 1.25 };
export const p2Angle = (f: number) => P2.A * Math.sin((Math.PI * (f - 2880)) / BAR);
export const p2Bob = (f: number): [number, number] => {
  const a = p2Angle(f);
  return [P2.px + P2.L * Math.sin(a), P2.py + P2.L * Math.cos(a)];
};

// ---- tilting boards -------------------------------------------------------------------
export type Board = { id: string; px: number; x: Range; tilt: (f: number) => number };

/** Board 2 rocks only when Anger stomps it: damped impulses (left end down = negative). */
export const STOMPS: { f: number; a: number }[] = [
  { f: beat(52), a: 0.42 }, // 1440 launches Talent
  { f: beat(53), a: 0.12 },
  { f: beat(54), a: 0.12 },
  { f: beat(55), a: 0.12 },
  { f: beat(56), a: 0.12 },
  { f: beat(61), a: 0.34 }, // 1689 nearly drops Discipline
  { f: beat(62), a: 0.16 },
  { f: beat(63), a: 0.16 },
  { f: beat(64), a: 0.16 },
  { f: beat(65), a: 0.16 },
  { f: beat(66), a: 0.16 },
  { f: beat(67), a: 0.3 }, // 1855 mega stomp, Anger loses it
];
const t2Tilt = (f: number) => {
  let a = 0;
  for (const s of STOMPS) {
    const t = f - s.f;
    if (t < 0) continue;
    a += -s.a * Math.exp(-t / 46) * Math.sin((2 * Math.PI * t) / (BEAT * 2));
  }
  return Math.max(-0.42, Math.min(0.42, a));
};

export const BOARDS: Board[] = [
  { id: "T1", px: 1830, x: [1530, 2130], tilt: (f) => 0.13 * Math.sin((Math.PI * f) / BAR) },
  { id: "T2", px: 2790, x: [2470, 3110], tilt: t2Tilt },
  { id: "T3", px: 4040, x: [3840, 4240], tilt: (f) => 0.15 * Math.sin((Math.PI * (f - 2940)) / BAR) },
];
export const boardY = (b: Board, x: number, f: number) => TOP + (x - b.px) * Math.tan(b.tilt(f));

// ---- the rotating final platform (a drum with one landing pad) -------------------------
export const WHEEL = { cx: 4700, cy: 1180, r: 200, pad: 0.34 };
export const REVERSE_F = 19 * BAR; // 2104.6, while Ego bows
export const LAND_F = 29 * BAR; // 3212.3, Discipline lands: pad exactly on top
const W = Math.PI / BAR; // one turn every 2 bars
/** Screen angle of the pad centre (-PI/2 = on top). */
export const wheelAngle = (f: number) => {
  if (f < REVERSE_F) return -Math.PI / 2 + W * (f - REVERSE_F);
  if (f < LAND_F) return -Math.PI / 2 - W * (f - REVERSE_F);
  const t = f - LAND_F;
  return -Math.PI / 2 - 10 * Math.PI + 0.05 * Math.exp(-t / 12) * Math.sin(t * 0.45); // halts on top with a small settle
};
export const wheelSpinDir = (f: number) => (f < REVERSE_F ? 1 : f < LAND_F ? -1 : 0);
export const padPos = (f: number): [number, number] => {
  const a = wheelAngle(f);
  return [WHEEL.cx + WHEEL.r * Math.cos(a), WHEEL.cy + WHEEL.r * Math.sin(a)];
};

// ---- surfaces ---------------------------------------------------------------------------
/** Height of whatever a foot at x would stand on, or null over the pit. */
export const surfaceY = (x: number, f: number): number | null => {
  for (const p of PLATFORMS) if (x >= p.x[0] && x <= p.x[1]) return TOP;
  for (const b of BOARDS) if (x >= b.x[0] - 4 && x <= b.x[1] + 4) return boardY(b, x, f);
  const dx = x - WHEEL.cx;
  if (Math.abs(dx) < WHEEL.r * 0.75) return WHEEL.cy - Math.sqrt(WHEEL.r * WHEEL.r - dx * dx);
  return null;
};
/** Like surfaceY but always returns a height (pit edge falls back to the nearest top). */
export const groundAt = (x: number, f: number) => surfaceY(x, f) ?? TOP;
