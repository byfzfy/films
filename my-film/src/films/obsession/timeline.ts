/** OBSESSION DOESN'T SLEEP: every timed event, in global frames (30 fps). See SHOTLIST.md. */
export const FPS = 30;
export const TOTAL = 1800;
export const BEAT = 15.57; // reference track, 115.6 BPM, cue starts on a beat (source 73.206 s)
export const bf = (n: number) => Math.round(n * BEAT);

export type Atmo = "dusk" | "night" | "storm" | "dawn";
export type Cam = { cx: number; cy: number; z: number };
export type Shot = { from: number; to: number; a: Cam; b: Cam; atmo: Atmo; drain: [number, number]; free?: boolean };

// World: ground at y=1500. Motivation plot x=280, Discipline x=990, Obsession x=1740 (figure x; tower is +200).
export const GROUND = 1500;
export const X = { mot: 280, disc: 990, obs: 1740 };
export const TOWER_DX = 200;

export const SHOTS: Shot[] = [
  { from: 0, to: bf(8), a: { cx: 1830, cy: 1240, z: 1.45 }, b: { cx: 1820, cy: 1220, z: 1.75 }, atmo: "dusk", drain: [1, 1] },
  { from: bf(8), to: bf(20), a: { cx: 1070, cy: 1120, z: 0.55 }, b: { cx: 1070, cy: 1130, z: 0.58 }, atmo: "dusk", drain: [1, 1] },
  { from: bf(20), to: bf(30), a: { cx: 1060, cy: 1240, z: 1.3 }, b: { cx: 1040, cy: 1250, z: 1.42 }, atmo: "dusk", drain: [1, 1] },
  { from: bf(30), to: bf(40), a: { cx: 1850, cy: 1150, z: 1.15 }, b: { cx: 1840, cy: 1170, z: 1.32 }, atmo: "night", drain: [1, 1] },
  { from: bf(40), to: bf(44), a: { cx: 300, cy: 1250, z: 1.35 }, b: { cx: 260, cy: 1250, z: 1.4 }, atmo: "night", drain: [0.9, 0.9] },
  { from: bf(44), to: bf(48), a: { cx: 1230, cy: 930, z: 0.55 }, b: { cx: 1250, cy: 910, z: 0.58 }, atmo: "night", drain: [0.8, 0.8] },
  { from: bf(48), to: bf(60), a: { cx: 1640, cy: 1230, z: 1.0 }, b: { cx: 1680, cy: 1220, z: 1.12 }, atmo: "night", drain: [0.95, 0.3] },
  { from: bf(60), to: bf(64), a: { cx: 1745, cy: 1195, z: 2.5 }, b: { cx: 1745, cy: 1195, z: 2.7 }, atmo: "night", drain: [0.3, 0.3], free: true },
  { from: bf(64), to: bf(68), a: { cx: 1820, cy: 1150, z: 1.2 }, b: { cx: 1820, cy: 1150, z: 1.25 }, atmo: "storm", drain: [0.3, 0.3] },
  { from: bf(68), to: bf(78), a: { cx: 990, cy: 1150, z: 1.0 }, b: { cx: 975, cy: 1170, z: 1.15 }, atmo: "dawn", drain: [1, 1] },
  { from: bf(78), to: bf(88), a: { cx: 1800, cy: 1230, z: 1.15 }, b: { cx: 1760, cy: 1300, z: 1.32 }, atmo: "storm", drain: [0.3, 0.3] },
  { from: bf(88), to: bf(98), a: { cx: 1380, cy: 1200, z: 0.78 }, b: { cx: 1400, cy: 1210, z: 0.84 }, atmo: "night", drain: [0.35, 0.5] },
  { from: bf(98), to: bf(98) + 40, a: { cx: 1400, cy: 1110, z: 0.72 }, b: { cx: 1460, cy: -420, z: 0.62 }, atmo: "dawn", drain: [0.8, 1], free: true },
  { from: bf(98) + 40, to: bf(108), a: { cx: 1460, cy: -420, z: 0.62 }, b: { cx: 1460, cy: -470, z: 0.66 }, atmo: "dawn", drain: [1, 1], free: true },
];
export const TITLE_AT = bf(108); // 1648
export const COLLAPSE = bf(78); // 1190, on the music's drop-out
export const BLANKET = { walkTo: [bf(88), bf(88) + 52], lay: [bf(88) + 52, bf(88) + 88], walkBack: [bf(88) + 98, bf(98)] };
export const OVERTAKE = [bf(98) + 18, bf(98) + 58];
/** "N DAYS LATER" cards (2 beats each) right before each big time jump. */
export const CARDS = [
  { from: bf(38), to: bf(40), n: 15, tag: "Motivation runs out." },
  { from: bf(58), to: bf(60), n: 40, tag: "Still no rest." },
  { from: bf(76), to: bf(78), n: 10, tag: "No sleep. No stop." },
];

/** Day as a continuous number (display uses floor). Linear between keys. */
const DAY_KEYS: [number, number][] = [
  [0, 1], [bf(8), 1.6], [bf(20), 3.9], [bf(30), 5], [bf(38) - 1, 5.9], [bf(38), 20], [bf(44) - 1, 20], [bf(44), 50], [bf(48) - 1, 52],
  [bf(48), 55], [bf(57), 60], [bf(58) - 1, 60], [bf(58), 100], [bf(60) - 1, 100], [bf(60), 100], [bf(64) - 1, 104], [bf(64), 150], [bf(68) - 1, 155],
  [bf(68), 160], [bf(75), 190], [bf(76) - 1, 190], [bf(76), 200], [OVERTAKE[0], 200], [OVERTAKE[1], 201], [TOTAL, 205],
];
export const dayAt = (f: number) => {
  for (let i = 0; i < DAY_KEYS.length - 1; i++) {
    const [f0, d0] = DAY_KEYS[i];
    const [f1, d1] = DAY_KEYS[i + 1];
    if (f >= f0 && f < f1) return d0 + ((d1 - d0) * (f - f0)) / (f1 - f0);
  }
  return DAY_KEYS[DAY_KEYS.length - 1][1];
};

export const counts = (d: number) => ({
  mot: Math.round(d < 20 ? 45 * d : 900),
  obs: Math.round(7340 * (1 - (1 - Math.min(d, 200) / 200) ** 2)),
  disc: Math.round(36.53 * d),
});

export type Line = { from: number; to: number; text: string; voice: string; who?: "obs" | "disc" | "mot" };
export const NARRATOR: Line[] = [
  { from: 8, to: bf(8) - 4, text: "Obsession never stopped.", voice: "obs-n-0" },
  { from: bf(8) + 10, to: bf(20) - 5, text: "Three builders. One race to the sky.", voice: "obs-n-1" },
  { from: bf(20) + 10, to: bf(30) - 4, text: "Discipline worked. Then rested.", voice: "obs-n-2" },
  { from: bf(48) + 28, to: bf(58) - 6, text: "Everything else went dark.", voice: "obs-n-3" },
  { from: bf(68) + 8, to: bf(76) - 4, text: "Discipline? Same pace. Every day.", voice: "obs-n-4" },
  { from: bf(98) + 8, to: bf(108) - 8, text: "Only one was still standing.", voice: "obs-n-5" },
];
export const CHAR_LINES: Line[] = [
  { from: bf(30) + 24, to: bf(38) - 4, text: "HAH! SLEEP IS FOR THE WEAK!", voice: "obs-o-sleep", who: "obs" },
  { from: bf(40) + 2, to: bf(44) + 8, text: "MEH... TOMORROW.", voice: "obs-m-tomorrow", who: "mot" },
  { from: BLANKET.lay[1] - 4, to: bf(98) - 2, text: "REST. I'LL KEEP BUILDING.", voice: "obs-d-rest", who: "disc" },
];

type Sfx = { at: number; file: string; volume: number; dir?: string };
export const buildSfx = (): Sfx[] => {
  const s: Sfx[] = [];
  // brick slams in the frantic close shots (period 12, slam at half cycle)
  for (let f = 6; f < bf(8); f += 12) s.push({ at: f, file: "thud", volume: 0.32 });
  for (let f = bf(30) + 6; f < bf(38); f += 12) s.push({ at: f, file: "thud", volume: 0.22 });
  // day jumps at cuts
  for (const n of [40, 44, 48, 60, 64, 68, 78]) s.push({ at: bf(n), file: "tick", volume: 0.5 });
  for (const n of [38, 58, 76]) s.push({ at: bf(n), file: "whoosh", volume: 0.45 });
  for (let f = bf(68) + 15; f < bf(78); f += 15) s.push({ at: f, file: "tick", volume: 0.18 });
  s.push({ at: bf(40) + 20, file: "thud", volume: 0.4 }); // Motivation drops the brick
  s.push({ at: bf(40) + 34, file: "whoosh", volume: 0.3 });
  s.push({ at: bf(44), file: "rumble", volume: 0.35 });
  s.push({ at: bf(64), file: "glitch", volume: 0.25 });
  // collapse
  s.push({ at: COLLAPSE + 14, file: "impact", volume: 1.0 });
  s.push({ at: COLLAPSE + 16, file: "thud", volume: 0.7 });
  s.push({ at: COLLAPSE + 13, file: "crack", volume: 0.6 });
  s.push({ at: COLLAPSE + 20, file: "glitch", volume: 0.4 });
  s.push({ at: COLLAPSE + 48, file: "heartbeat", volume: 0.65 });
  s.push({ at: COLLAPSE + 92, file: "heartbeat", volume: 0.45 });
  // blanket
  s.push({ at: BLANKET.lay[0] + 6, file: "page", volume: 0.5 });
  // overtake
  s.push({ at: OVERTAKE[0] + 38, file: "ding", volume: 0.55 });
  s.push({ at: OVERTAKE[0] + 38, file: "pop", volume: 0.5 });
  // title
  s.push({ at: TITLE_AT, file: "sting", volume: 0.6 });
  for (let i = 0; i < 4; i++) s.push({ at: TITLE_AT + 8 + i * 7, file: "tick", volume: 0.4 });
  // voices: 8 frames after the subtitle appears
  for (const l of [...NARRATOR, ...CHAR_LINES]) s.push({ at: l.from + 8, file: l.voice, volume: 0.9, dir: "voice" });
  return s;
};
