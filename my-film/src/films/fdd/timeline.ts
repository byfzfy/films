/** FOCUS vs DISTRACTION vs DISCIPLINE: every timed event, in global frames (30 fps, 1800 frames = 60 s).
 * Music: NCS "Blade Fury" (VØJ & ATSMXN), source 38.246 s -> 98.246 s. 120 BPM measured: a beat is exactly 15 frames,
 * a bar 60 frames. Kicks sit on frame 60k (+0.6). Sections: drop-1 tail 0-300, break 300-420, mid 420-900,
 * low build 900-1380, drop-2 1380-1800. See SHOTLIST.md and beatmap.json. */
export const FPS = 30;
export const TOTAL = 1800;
export const BEAT = 15;
export const BAR = 60;
export const b = (n: number) => n * BEAT;

export type Who = "focus" | "disc" | "dist";
export const ORDER: Who[] = ["focus", "disc", "dist"];
/** Lanes (world space = screen space at the wide shot): top y of each 480 px lane. */
export const LANE_Y: Record<Who, number> = { focus: 420, disc: 900, dist: 1380 };
export const LANE_H = 480;
export const FIG_X = 300;

/** Story sections (the DAY label). */
export const SECTIONS = [
  { from: 90, to: 420, day: 1 },
  { from: 420, to: 720, day: 5 },
  { from: 720, to: 1050, day: 10 },
  { from: 1050, to: 1380, day: 20 },
  { from: 1380, to: 1680, day: 30 },
];
export const DROP = 1380;
export const DONE = 1620; // Discipline hits 100, on a downbeat
export const FOCUS_STOP = 1530; // Focus stalls at 94
export const DIST_STOP = 1500; // Distraction reaches 58
export const PHONE_AWAY = 1262;
export const NOTIF = 255;
export const ENDING = 1680;
export const REWIND = 1764;

export type Cam = { cx: number; cy: number; z: number };
/** Wide: the three lanes fill screen y ~380-1530, keeping the bottom 22% clear of the YouTube UI. */
export const wz = (k: number): Cam => ({ cx: 540, cy: 1145, z: 0.8 * k });
export const WIDE: Cam = wz(1);
/** Close on a lane: the desk sits at screen y ~1180 so the header keeps its room. */
export const close = (w: Who, z: number, cx = 470, ly = 250): Cam => ({ cx: w === "dist" && cx === 470 ? 430 : cx, cy: LANE_Y[w] + ly - 160 / z, z });
const TWO = (z: number): Cam => ({ cx: 540, cy: 900 - 150 / z, z });

export type Shot = { from: number; to: number; a: Cam; b: Cam; spot?: Who | "two"; dark?: number };
export const SHOTS: Shot[] = [
  { from: 0, to: 90, a: WIDE, b: wz(1.03) },
  { from: 90, to: 150, a: WIDE, b: wz(1.02) },
  { from: 150, to: 240, a: close("focus", 1.85), b: close("focus", 2.05), spot: "focus" },
  { from: 240, to: 300, a: close("dist", 1.85), b: close("dist", 2.0), spot: "dist" },
  { from: 300, to: 360, a: close("dist", 2.3, 380, 210), b: close("dist", 2.55, 370, 205), spot: "dist", dark: 0.35 },
  { from: 360, to: 420, a: close("disc", 1.85), b: close("disc", 1.95), spot: "disc" },
  { from: 420, to: 480, a: WIDE, b: wz(1.02) },
  { from: 480, to: 600, a: close("focus", 1.8), b: close("focus", 2.1), spot: "focus" },
  { from: 600, to: 690, a: close("dist", 1.9), b: close("dist", 2.1), spot: "dist" },
  { from: 690, to: 720, a: WIDE, b: WIDE },
  { from: 720, to: 780, a: WIDE, b: wz(1.02) },
  { from: 780, to: 870, a: close("focus", 2.0), b: close("focus", 2.45, 420, 230), spot: "focus", dark: 0.15 },
  { from: 870, to: 960, a: close("disc", 1.9), b: close("disc", 2.05), spot: "disc" },
  { from: 960, to: 1050, a: close("dist", 1.9), b: close("dist", 2.0), spot: "dist" },
  { from: 1050, to: 1110, a: WIDE, b: wz(1.03), dark: 0.3 },
  { from: 1110, to: 1230, a: TWO(1.14), b: TWO(1.3), spot: "two", dark: 0.3 },
  { from: 1230, to: 1320, a: close("dist", 1.8), b: close("dist", 2.25), spot: "dist", dark: 0.3 },
  { from: 1320, to: 1350, a: close("focus", 2.7, 330, 160), b: close("focus", 2.85, 330, 160), spot: "focus", dark: 0.45 },
  { from: 1350, to: 1380, a: close("disc", 2.7, 330, 160), b: close("disc", 2.95, 330, 160), spot: "disc", dark: 0.45 },
  { from: 1380, to: 1440, a: wz(1.08), b: WIDE },
  { from: 1440, to: 1500, a: close("dist", 2.0), b: close("dist", 2.15), spot: "dist" },
  { from: 1500, to: 1560, a: close("focus", 2.0), b: close("focus", 2.25), spot: "focus" },
  { from: 1560, to: 1620, a: TWO(1.2), b: TWO(1.32), spot: "two" },
  { from: 1620, to: 1680, a: wz(1.06), b: WIDE },
  { from: 1680, to: REWIND, a: close("disc", 1.55, 410, 250), b: close("disc", 1.75, 410, 250), spot: "disc", dark: 0.2 },
  { from: REWIND, to: TOTAL, a: close("disc", 1.75, 410, 250), b: WIDE },
];

/** Task counts: piecewise linear keys, displayed on a half-beat grid so every completion lands on the music. */
const KEYS: Record<Who, [number, number][]> = {
  focus: [[0, 0], [96, 0], [420, 10], [720, 32], [1050, 42], [1230, 50], [1380, 64], [FOCUS_STOP, 94], [TOTAL, 94]],
  disc: [[0, 0], [96, 0], [420, 4], [720, 15], [880, 22], [945, 22], [1050, 33], [1380, 67], [DONE, 100], [TOTAL, 100]],
  dist: [[0, 0], [96, 0], [240, 1], [420, 1], [720, 3], [1050, 8], [PHONE_AWAY, 9], [1380, 22], [DIST_STOP, 58], [TOTAL, 58]],
};
const raw = (w: Who, f: number) => {
  const k = KEYS[w];
  for (let i = 0; i < k.length - 1; i++) {
    const [f0, v0] = k[i];
    const [f1, v1] = k[i + 1];
    if (f >= f0 && f <= f1) return v0 + ((v1 - v0) * (f - f0)) / (f1 - f0);
  }
  return k[k.length - 1][1];
};
const HALF = BEAT / 2;
export const countAt = (w: Who, f: number) => {
  if (f >= REWIND) {
    // rewind to zero for a seamless replay loop
    const end = Math.floor(raw(w, REWIND - 1));
    const k = Math.min(1, (f - REWIND) / (TOTAL - 8 - REWIND));
    return Math.max(0, Math.round(end * (1 - k)));
  }
  const q = Math.floor(f / HALF) * HALF;
  return Math.floor(raw(w, q) + 1e-6);
};
/** Frame of the last completion for a character at or before f (for pop / burst timing). */
export const lastDone = (w: Who, f: number) => {
  if (f >= REWIND) return -999;
  const n = countAt(w, f);
  let k = f;
  while (k > 0 && countAt(w, k - 1) === n && f - k < 40) k--;
  return countAt(w, k - 1) !== n ? k : -999;
};

export type Line = { id: string; from: number; text: string; key?: string };
/** Narrator lines: `from` = the voice start frame. Captions follow the word timings in words.json. */
export const LINES: Line[] = [
  { id: "fdd-n-00", from: 6, text: "Thirty days. One hundred tasks. Who wins?", key: "wins" },
  { id: "fdd-n-01", from: 160, text: "Focus went all in on day one.", key: "all" },
  { id: "fdd-n-02", from: 266, text: "Distraction? One buzz. That's all it took.", key: "buzz" },
  { id: "fdd-n-03", from: 364, text: "Discipline started slow. On purpose.", key: "purpose" },
  { id: "fdd-n-04", from: 490, text: "By day five, Focus was flying.", key: "flying" },
  { id: "fdd-n-05", from: 608, text: "Distraction was playing. Not working.", key: "playing" },
  { id: "fdd-n-06", from: 788, text: "Day ten. The sprint started to hurt.", key: "hurt" },
  { id: "fdd-n-07", from: 876, text: "Discipline took breaks. Short ones.", key: "breaks" },
  { id: "fdd-n-08", from: 966, text: "Distraction tried everything. Except finishing.", key: "finishing" },
  { id: "fdd-n-09", from: 1120, text: "Day twenty. Discipline caught up.", key: "caught" },
  { id: "fdd-n-10", from: 1236, text: "Distraction finally put the phone away.", key: "away" },
  { id: "fdd-n-11", from: 1406, text: "Day thirty.", key: "thirty" },
  { id: "fdd-n-12", from: 1508, text: "Focus burned out at ninety four.", key: "burned" },
  { id: "fdd-n-13", from: 1574, text: "Discipline never missed a day.", key: "never" },
  { id: "fdd-n-14", from: 1690, text: "Consistency beats distraction.", key: "beats" },
];

export type Sfx = { at: number; file: string; volume: number; dir?: string };
export const buildSfx = (voiceLen: Record<string, number>): Sfx[] => {
  const s: Sfx[] = [];
  // hook: text slams on beats, lanes light up on the off-beats
  for (const f of [0, 30, 60]) s.push({ at: f, file: "thud", volume: 0.55 });
  for (const f of [15, 30, 45]) s.push({ at: f, file: "lamp-click", volume: 0.5 });
  // day slams
  for (const sec of SECTIONS) {
    if (sec.from > 10) s.push({ at: sec.from - 8, file: "whoosh", volume: 0.45 });
    s.push({ at: sec.from, file: sec.day === 30 ? "impact" : "thud", volume: sec.day === 30 ? 1.0 : 0.6 });
  }
  // completions: one sound per change, quieter for lanes off camera
  const snd: Record<Who, string> = { focus: "pop", disc: "tick", dist: "bubble" };
  for (const w of ORDER) {
    for (let f = 1; f < REWIND; f++) {
      if (countAt(w, f) !== countAt(w, f - 1)) {
        const sh = SHOTS.find((x) => f >= x.from && f < x.to);
        const on = !sh?.spot || sh.spot === w || (sh.spot === "two" && w !== "dist");
        if (on) s.push({ at: f, file: snd[w], volume: sh?.spot ? 0.42 : 0.24 });
      }
    }
  }
  // Distraction's phone
  s.push({ at: NOTIF, file: "buzz", volume: 0.6 });
  s.push({ at: NOTIF + 2, file: "notif", volume: 0.55 });
  for (const f of [615, 645, 675]) s.push({ at: f, file: "zap", volume: 0.18 }); // game blips
  for (const f of [975, 990, 1005, 1020, 1035]) s.push({ at: f, file: "swipe", volume: 0.3 }); // switching apps
  s.push({ at: PHONE_AWAY, file: "slide", volume: 0.28 });
  s.push({ at: PHONE_AWAY + 10, file: "thud", volume: 0.18 });
  // Discipline's break timer and Focus's yawn slump
  s.push({ at: 900, file: "ding", volume: 0.35 });
  s.push({ at: 945, file: "tick", volume: 0.4 });
  s.push({ at: 840, file: "thud", volume: 0.25 });
  // drop-2 montage
  s.push({ at: DROP + 2, file: "rumble", volume: 0.25 });
  s.push({ at: FOCUS_STOP + 3, file: "thud", volume: 0.6 });
  s.push({ at: 1577, file: "whoosh", volume: 0.5 });
  s.push({ at: DONE, file: "impact", volume: 0.7 });
  s.push({ at: DONE, file: "ding", volume: 0.7 });
  s.push({ at: DONE + 26, file: "cheer", volume: 0.4 });
  // ending + replay rewind
  s.push({ at: ENDING, file: "sting", volume: 0.5 });
  s.push({ at: REWIND, file: "glitch", volume: 0.4 });
  s.push({ at: REWIND + 4, file: "swipe", volume: 0.45 });
  // voices
  for (const l of LINES) if (voiceLen[l.id]) s.push({ at: l.from, file: l.id, volume: 1.0, dir: "voice" });
  return s;
};
