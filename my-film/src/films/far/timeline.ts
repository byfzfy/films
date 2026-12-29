import { interpolate } from "remotion";

/** FAR: 4500 frames = 2:30 at 30 fps. Every frame number in this file is a GLOBAL frame number. */
export const FPS = 30;
export const TOTAL = 4500;
export const TITLE_AT = 4140;

export type ShotId =
  | "A1" | "A2" | "A3" | "A4a" | "A4b" | "A4c"
  | "B1" | "B2a" | "B2b" | "B2c" | "B3" | "B4"
  | "C1a" | "C1b" | "C1c" | "C2" | "C3" | "C4"
  | "D1a" | "D1b" | "D1c" | "D2" | "D3" | "D4"
  | "E1" | "E2" | "E3" | "E4"
  | "F1" | "F2" | "F3" | "F4";

export type Shot = { id: ShotId; from: number; to: number; montage?: boolean };

export const SHOTS: Shot[] = [
  { id: "A1", from: 0, to: 150 },
  { id: "A2", from: 150, to: 330 },
  { id: "A3", from: 330, to: 510 },
  { id: "A4a", from: 510, to: 540, montage: true },
  { id: "A4b", from: 540, to: 570, montage: true },
  { id: "A4c", from: 570, to: 600, montage: true },
  { id: "B1", from: 600, to: 840 },
  { id: "B2a", from: 840, to: 870, montage: true },
  { id: "B2b", from: 870, to: 900, montage: true },
  { id: "B2c", from: 900, to: 930, montage: true },
  { id: "B3", from: 930, to: 1170 },
  { id: "B4", from: 1170, to: 1350 },
  { id: "C1a", from: 1350, to: 1380, montage: true },
  { id: "C1b", from: 1380, to: 1410, montage: true },
  { id: "C1c", from: 1410, to: 1440, montage: true },
  { id: "C2", from: 1440, to: 1680 },
  { id: "C3", from: 1680, to: 1830 },
  { id: "C4", from: 1830, to: 2070 },
  { id: "D1a", from: 2070, to: 2100, montage: true },
  { id: "D1b", from: 2100, to: 2130, montage: true },
  { id: "D1c", from: 2130, to: 2160, montage: true },
  { id: "D2", from: 2160, to: 2400 },
  { id: "D3", from: 2400, to: 2640 },
  { id: "D4", from: 2640, to: 2760 },
  { id: "E1", from: 2760, to: 2880 },
  { id: "E2", from: 2880, to: 3000 },
  { id: "E3", from: 3000, to: 3120 },
  { id: "E4", from: 3120, to: 3300 },
  { id: "F1", from: 3300, to: 3540 },
  { id: "F2", from: 3540, to: 3780 },
  { id: "F3", from: 3780, to: 4020 },
  { id: "F4", from: 4020, to: 4140 },
];

export const shotAt = (f: number): Shot => SHOTS.find((s) => f >= s.from && f < s.to) ?? SHOTS[SHOTS.length - 1];

export const HIT_LOW = 1770; // Ember collapses, Echo slams in
export const HIT_EDGE = 3090; // the last step into the Far Lands, Echo shatters
export const HITS = [HIT_LOW, HIT_EDGE];

const clampI = (f: number, input: number[], output: number[]) => interpolate(f, input, output, { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
export const lerpKeys = (f: number, keys: [number, number][]) =>
  clampI(
    f,
    keys.map((k) => k[0]),
    keys.map((k) => k[1]),
  );

/** How fast the world slides past, in pixels per frame. */
export const speedAt = (f: number): number => {
  if (f < 150) return 0;
  if (f < 330) return clampI(f, [150, 250], [0, 6]);
  if (f < 510) return 6;
  if (f < 600) return 14;
  if (f < 840) return 6;
  if (f < 930) return 12;
  if (f < 1350) return 6;
  if (f < 1440) return 14;
  if (f < 1680) return clampI(f, [1440, 1680], [6, 2.5]);
  if (f < 1830) return clampI(f, [1680, 1740], [2.5, 0]);
  if (f < 2010) return 0;
  if (f < 2070) return clampI(f, [2010, 2070], [0, 5]);
  if (f < 2160) return 22;
  if (f < 2640) return 6;
  if (f < 2760) return clampI(f, [2640, 2760], [6, 3]);
  if (f < 2880) return 0;
  if (f < HIT_EDGE) return 2.2;
  return 0;
};

/** Total scroll distance and walk-cycle phase at every frame, so feet and ground always agree. */
export const SCROLL = new Float32Array(TOTAL + 2);
export const PHASE = new Float32Array(TOTAL + 2);
for (let f = 0; f <= TOTAL; f++) {
  const v = speedAt(f);
  SCROLL[f + 1] = SCROLL[f] + v;
  PHASE[f + 1] = PHASE[f] + Math.min(v * 0.05, 0.6);
}

/** World x of the left edge of the Far Lands wall: it sits at screen x=1060 on the frame of the last step. */
export const TOWER_X = SCROLL[HIT_EDGE] + 1060;
export const SPAWN_TORCH_X = 1180;
export const PLANT_AT = 1990;
export const PLANT_TORCH_X = SCROLL[PLANT_AT] + 1100;

/** DAY counter keyframes. */
export const DAYS: [number, number][] = [
  [0, 1], [300, 2], [510, 30], [540, 120], [570, 365], [840, 700], [870, 850], [900, 1000], [1170, 1100],
  [1350, 1400], [1380, 1700], [1410, 2000], [1680, 2600], [2070, 3000], [2100, 3650], [2130, 4300], [2160, 4500],
  [2400, 4900], [2640, 5200], [2760, 5300], [3120, 5330],
];
export const dayAt = (f: number) => [...DAYS].reverse().find((d) => f >= d[0])?.[1] ?? 1;
export const dayChangedAt = (f: number) => [...DAYS].reverse().find((d) => f >= d[0])?.[0] ?? 0;

/** Echo's size is the hero's DOUBT. It follows the story, not random numbers. Max 1.4 so its head stays under the top bar. */
export const DOUBT: [number, number][] = [
  [420, 0.6], [600, 0.7], [840, 0.8], [930, 0.95], [1170, 1.05], [1440, 1.3], [1680, 1.4], [1830, 1.4],
  [2070, 0.9], [2160, 0.7], [2400, 0.7], [2520, 0.9], [2640, 0.95], [2760, 1.4], [HIT_EDGE, 1.4],
];

/** Narrator lines: 8 words maximum, one at a time, top centre. */
export const NARRATOR: { from: number; to: number; text: string }[] = [
  { from: 20, to: 130, text: "MARCH 2011." },
  { from: 170, to: 290, text: "ONE DIRECTION. NO TURNING." },
  { from: 620, to: 810, text: "ONE YEAR. STILL WALKING." },
  { from: 960, to: 1150, text: "1,000 DAYS. NO FINISH LINE." },
  { from: 1190, to: 1340, text: "STRANGERS GAVE. HE KEPT WALKING." },
  { from: 1930, to: 2050, text: "ONE MORE BLOCK." },
  { from: 2180, to: 2380, text: "TEN YEARS GONE." },
  { from: 2430, to: 2620, text: "THE WORLD STARTS TO BREAK." },
  { from: 2895, to: 2995, text: "THE FAR LANDS." },
  { from: 3320, to: 3430, text: "MARCH 2011 TO OCTOBER 4, 2025." },
  { from: 3440, to: 3530, text: "14.5 YEARS." },
  { from: 3560, to: 3650, text: "GUINNESS WORLD RECORD." },
  { from: 3660, to: 3770, text: "RAISED FOR CHARITY." },
  { from: 3800, to: 4000, text: "TRUE STORY. KURT J MAC." },
];

/** Echo's lines, in violet, beside the shadow, smaller than the narrator. Positions are screen pixels. */
export const SHADOW_LINES: { from: number; to: number; text: string; x: number; y: number }[] = [
  { from: 400, to: 480, text: "TURN BACK.", x: 548, y: 548 },
  { from: 1000, to: 1100, text: "TURN BACK.", x: 560, y: 410 },
  { from: 1500, to: 1630, text: "NOBODY'S WATCHING.", x: 600, y: 200 },
  { from: 1695, to: 1765, text: "TURN BACK.", x: 620, y: 200 },
  { from: 2450, to: 2530, text: "TURN BACK.", x: 565, y: 445 },
  { from: 2700, to: 2750, text: "TURN BACK.", x: 580, y: 370 },
  { from: 2790, to: 2870, text: "TURN BACK.", x: 920, y: 235 },
];

/** Big count pops. */
export const BIG_NUMBERS: { at: number; text: string; x: number; y: number }[] = [
  { at: 570, text: "365", x: 1380, y: 300 },
  { at: 3120, text: "5,330", x: 960, y: 260 },
];

/** Strangers' donations (B4): small pops that float up. */
export const DONATIONS: { at: number; text: string; x: number }[] = [
  { at: 1195, text: "+$5", x: 1100 },
  { at: 1225, text: "+$20", x: 1260 },
  { at: 1255, text: "+$10", x: 1000 },
  { at: 1272, text: "+$50", x: 1340 },
  { at: 1290, text: "+$5", x: 1160 },
  { at: 1305, text: "+$100", x: 1280 },
];

/** Little torches left behind him on the long road (F2): screen x, size, pop-in frame. */
export const TRAIL: { x: number; s: number; at: number }[] = [
  { x: 640, s: 1, at: 3565 },
  { x: 440, s: 0.8, at: 3590 },
  { x: 290, s: 0.62, at: 3615 },
  { x: 170, s: 0.46, at: 3640 },
  { x: 80, s: 0.32, at: 3665 },
];

// ---------------- Sounds ----------------
export type Sfx = { at: number; file: string; volume: number };

const inMontage = (f: number) => SHOTS.some((s) => s.montage && f >= s.from && f < s.to);

export const buildSfx = (): Sfx[] => {
  const out: Sfx[] = [];
  const add = (at: number, file: string, volume: number) => out.push({ at, file, volume });

  add(8, "lamp-click", 0.5);
  // one footstep per full stride, not in the montage cuts
  let lastStep = -100;
  for (let f = 150; f < HIT_EDGE; f++) {
    if (inMontage(f) || speedAt(f) < 0.8) continue;
    if (Math.floor(PHASE[f] / (Math.PI * 2)) > Math.floor(PHASE[f - 1] / (Math.PI * 2)) && f - lastStep > 8) {
      add(f, "step", 0.22);
      lastStep = f;
    }
  }
  // Echo's drone sits under every scene where the shadow is present
  for (let f = 346; f < HIT_EDGE; f += 50) {
    const doubt = lerpKeys(f, DOUBT);
    if (inMontage(f) || (f >= 1830 && f < 1900)) continue;
    add(f, "drone", Math.min(0.55, 0.14 + 0.3 * doubt));
  }
  // day counter changes
  for (const [at] of DAYS) if (at > 0) add(at, "ding", at === 3120 ? 0.5 : 0.3);
  add(300, "pop", 0.55); // backpack pops on
  // montage cuts
  for (const s of SHOTS) if (s.montage) add(s.from, "whoosh", 0.35);
  // C3: collapse and the big hit
  add(1738, "thud", 0.45);
  add(1764, "thud", 0.6);
  add(HIT_LOW, "impact", 1);
  add(HIT_LOW, "thud", 0.8);
  // C4: stands up, plants the torch
  add(1900, "pop", 0.4);
  add(PLANT_AT, "lamp-click", 0.6);
  add(PLANT_AT + 2, "pop", 0.45);
  // donations
  for (const d of DONATIONS) {
    add(d.at, "pop", 0.4);
    add(d.at + 2, "ding", 0.25);
  }
  // the world starts to break
  for (const g of [2455, 2565]) add(g, "glitch", 0.3);
  for (const g of [2642, 2690, 2730]) add(g, "glitch", 0.45);
  for (const h of [2655, 2700, 2745]) add(h, "heartbeat", 0.45);
  for (const h of [2762, 2818]) add(h, "heartbeat", 0.8);
  add(2880, "glitch", 0.5);
  add(3084, "glitch", 0.6);
  add(HIT_EDGE, "impact", 1);
  add(HIT_EDGE, "thud", 0.9);
  add(HIT_EDGE + 2, "shatter", 0.8);
  // calm facts
  for (const at of [3330, 3560, 3810]) add(at, "ding", 0.25);
  // title card
  add(TITLE_AT, "sting", 0.55);
  [4, 13, 22].forEach((d) => add(TITLE_AT + d, "tick", 0.5));
  return out.sort((a, b) => a.at - b.at);
};
