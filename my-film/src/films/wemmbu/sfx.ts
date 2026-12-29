import { HITS, TITLE_AT, VOICE } from "./timeline";

/** One list of every sound: frame, folder, file, volume. `fade` ramps the volume to 0 between two global frames. `len` cuts the sound after that many frames. */
export type Sfx = { at: number; file: string; volume?: number; dir?: "sfx" | "music" | "voice"; len?: number; fade?: [number, number] };

/** The totem pop is followed by 1 second of TOTAL SILENCE: everything that is still playing is cut here. */
export const SILENCE: [number, number] = [4320, 4350];

const steps = (from: number, to: number, every: number, volume = 0.25): Sfx[] => {
  const out: Sfx[] = [];
  for (let f = from; f < to; f += every) out.push({ at: f, file: "step", volume });
  return out;
};

export const buildSfx = (): Sfx[] => {
  const L: Sfx[] = [];
  const s = (at: number, file: string, volume = 0.5, extra: Partial<Sfx> = {}) => L.push({ at, file, volume, ...extra });
  const m = (at: number, file: string, volume = 0.4, extra: Partial<Sfx> = {}) => L.push({ at, file, volume, dir: "music", ...extra });

  // ---- music beds ----
  m(0, "theme-warm", 0.5);
  m(570, "corrupt", 0.32, { fade: [1040, 1160] });
  m(2020, "battle", 0.3, { fade: [2630, 2680] });
  m(2670, "corrupt", 0.3);
  m(3070, "battle", 0.3, { fade: [3690, 3780] });
  m(3600, "theme-minor", 0.4, { fade: [3740, 3790] });
  m(3780, "theme-swell", 0.55);
  m(4440, "theme-end", 0.5, { fade: [5200, 5400] });

  // ---- CH1 ----
  s(88, "bread", 0.4);
  L.push(...steps(170, 270, 9));
  s(285, "pop", 0.4);
  for (let i = 0; i < 6; i++) s(302 + i * 4, "tock", 0.4);
  L.push(...steps(332, 360, 6, 0.3));
  s(380, "ding", 0.4);
  s(410, "ding", 0.45);
  s(440, "ding", 0.5);
  s(452, "bread", 0.5);
  s(452, "notif", 0.3);
  s(500, "drone", 0.3);
  s(545, "thud", 0.4);
  // ---- CH2 ----
  s(720, "march", 0.5);
  s(810, "march", 0.5);
  s(845, "heartbeat", 0.5);
  s(870, "whoosh", 0.15);
  s(900, "rumble", 0.3);
  s(920, "null-pulse", 0.5);
  s(940, "glitch", 0.4);
  s(980, "null-pulse", 0.5);
  s(1054, "crack", 0.7);
  s(1060, "shatter", 0.3);
  // ---- CH3 ----
  L.push(...steps(1134, 1170, 10));
  L.push(...steps(1170, 1270, 10));
  s(1270, "forge-hum", 0.5);
  s(1390, "forge-hum", 0.4);
  L.push(...steps(1270, 1340, 10, 0.2));
  s(1480, "bread", 0.3);
  s(1510, "crack", 0.5);
  s(1512, "glitch", 0.45);
  s(1590, "zap", 0.4);
  s(1610, "zap", 0.4);
  s(1625, "zap", 0.4);
  // ---- CH4 ----
  s(1630, "forge-hum", 0.4);
  s(1640, "rumble", 0.45);
  s(1704, "forge-form", 0.7);
  [1650, 1680, 1700, 1720, 1740].forEach((f) => s(f, "zap", 0.35));
  s(1780, "whoosh", 0.4);
  s(1816, "wave", 0.6);
  s(1842, "barrier", 0.6);
  s(1854, "thud", 0.4);
  s(1870, "dash", 0.6);
  L.push(...steps(1976, 2020, 9));
  // ---- CH5 ----
  L.push(...steps(2030, 2150, 10, 0.3));
  s(2250, "march", 0.6);
  s(2250, "rumble", 0.3);
  s(2290, "wave", 0.5);
  s(2290, "zap", 0.35);
  s(2312, "elytra", 0.5);
  s(2387, "elytra", 0.45);
  s(2430, "whoosh", 0.5);
  s(2452, "shatter", 0.6);
  s(2452, "wave", 0.6);
  s(2492, "barrier", 0.5);
  for (let i = 0; i < 6; i++) s(2504 + i * 3, "tick", 0.5);
  s(2530, "crack", 0.6);
  s(2532, "grow", 0.5);
  s(2550, "cheer", 0.5);
  s(2610, "rumble", 0.55);
  s(2622, "drone", 0.5);
  // ---- CH6 ----
  s(2672, "portal", 0.5);
  s(2680, "rumble", 0.4);
  s(2706, "null-pulse", 0.6);
  L.push(...steps(2712, 2780, 14, 0.3));
  s(2790, "null-pulse", 0.5);
  s(2800, "glitch", 0.6);
  s(2812, "glitch", 0.5);
  s(2820, "glitch", 0.6);
  s(2820, "drone", 0.5);
  s(2850, "rumble", 0.6);
  s(2860, "portal", 0.5);
  s(2880, "crack", 0.5);
  s(2900, "glitch", 0.4);
  s(2930, "crack", 0.5);
  [2970, 3000, 3030].forEach((f) => s(f, "null-pulse", 0.7));
  s(2985, "zap", 0.3);
  s(3005, "zap", 0.3);
  s(3030, "heartbeat", 0.6);
  // ---- CH7 ----
  s(3070, "drone", 0.4);
  s(3100, "heartbeat", 0.5);
  s(3190, "forge-hum", 0.4);
  s(3200, "null-pulse", 0.5);
  s(3244, "clash", 0.9);
  s(3260, "zap", 0.4);
  s(3290, "whoosh", 0.5);
  s(3310, "thud", 0.4);
  s(3312, "whoosh", 0.5);
  s(3312, "portal", 0.4);
  s(3345, "null-pulse", 0.5);
  s(3350, "zap", 0.4);
  s(3396, "shatter", 0.8);
  s(3396, "impact", 0.7);
  s(3420, "thud", 0.5);
  L.push(...steps(3462, 3506, 6, 0.3));
  s(3520, "bubble", 0.8);
  s(3520, "zap", 0.6);
  s(3556, "thud", 0.5);
  L.push(...steps(3560, 3580, 6, 0.3));
  s(3615, "heartbeat", 0.6);
  [3630, 3640, 3650].forEach((f) => s(f, "pop", 0.4));
  // ---- CH8 ----
  s(3680, "null-pulse", 0.5);
  s(3800, "heartbeat", 0.4);
  s(3874, "forge-form", 0.6);
  s(3880, "forge-hum", 0.5);
  s(3935, "restore", 0.6);
  s(3942, "shatter", 0.7);
  s(3945, "wave", 0.8);
  s(3948, "crack", 0.5);
  s(4014, "thud", 0.5);
  s(4020, "barrier", 0.6);
  s(4040, "ding", 0.4);
  for (let i = 0; i < 7; i++) {
    s(4090 + i * 9, "pop", 0.4);
    s(4090 + i * 9, "tock", 0.35);
  }
  L.push(...steps(4156, 4170, 5, 0.35));
  // ---- CH9 ----
  L.push(...steps(4170, 4200, 5, 0.35));
  s(4180, "dash", 0.4);
  s(4202, "wave", 0.6);
  s(4200, "clash", 0.6);
  s(4240, "heartbeat", 0.7);
  s(4250, "null-pulse", 0.6);
  s(4260, "totem-pop", 1.0);
  s(4350, "restore", 0.5);
  s(4380, "grow", 0.4);
  // ---- CH10 ----
  for (let i = 0; i < 7; i++) s(4444 + i * 9, "grow", 0.4);
  for (let i = 0; i < 4; i++) s(4530 + i * 4, "grow", 0.4);
  s(4545, "cheer", 0.4);
  s(4560, "cheer", 0.5);
  s(4600, "cheer", 0.3);
  s(4656, "ding", 0.4);
  L.push(...steps(4694, 4760, 10, 0.25));
  s(4780, "bread", 0.5);
  s(4786, "pop", 0.5);
  s(4804, "bread", 0.4);
  // ---- title card ----
  s(TITLE_AT, "sting", 0.6);
  for (let i = 0; i < 6; i++) s(TITLE_AT + 4 + i * 9, "tick", 0.5);

  // hits (impact) that are not already covered by a bigger sound
  for (const h of HITS) if (![4290, 3250, 3520, 4200].includes(h)) s(h, "impact", 1.0);
  s(3250, "impact", 1.0);
  s(3520, "impact", 1.0);
  s(4200, "impact", 1.0);

  // ---- voices ----
  const loud: Record<string, number> = { "w-nothim": 0.35, "e-wemmbu": 0.9, "h-forge2": 0.4 };
  for (const v of VOICE) L.push({ at: v.at, file: v.file, dir: "voice", volume: loud[v.file] ?? v.volume ?? 0.85 });

  // the silence after the totem pop: cut anything that would still be playing
  return L.map((x) => (x.at >= 3780 && x.at < SILENCE[0] ? { ...x, len: Math.min(x.len ?? 99999, SILENCE[0] - x.at) } : x)).filter((x) => !(x.at >= SILENCE[0] && x.at < SILENCE[1]));
};
