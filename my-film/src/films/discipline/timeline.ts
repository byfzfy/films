// DISCIPLINE ADAPTS: every timed event, in global frames (60 fps). Beat grid from course.ts.
import { CharId } from "./rig";
import { LAND_F, REVERSE_F, bar, beat } from "./course";

export type Cam = { x: number; y: number; s: number };
export type Shot = { f0: number; f1: number; a: Cam; b?: Cam; follow?: CharId; name: string };

// World point (x, y) lands on screen (540, 960); s = zoom.
export const SHOTS: Shot[] = [
  { name: "cold open: one-hand catch", f0: 0, f1: 118, a: { x: 1090, y: 1010, s: 2.0 }, b: { x: 1115, y: 1060, s: 2.25 } },
  { name: "freeze ADAPTATION 0%", f0: 118, f1: 222, a: { x: 1115, y: 1060, s: 2.25 }, b: { x: 1120, y: 1070, s: 2.4 } },
  { name: "wide: buzzer, all five start, Talent clears, Discipline too early", f0: 222, f1: 500, a: { x: 600, y: 795, s: 0.92 } },
  { name: "cut-in: Discipline dazed", f0: 500, f1: 610, a: { x: 430, y: 905, s: 2.25 }, b: { x: 435, y: 895, s: 2.45 } },
  { name: "medium: gets up, studies the swing", f0: 610, f1: 720, a: { x: 610, y: 860, s: 1.3 } },
  { name: "wide: watch swing 1", f0: 720, f1: 850, a: { x: 780, y: 842, s: 1.2 } },
  { name: "close: eyes track swing 2", f0: 850, f1: 940, a: { x: 450, y: 830, s: 2.6 } },
  { name: "wide: waits, slips through on swing 3 (25%)", f0: 940, f1: 1080, a: { x: 800, y: 835, s: 1.15 } },
  { name: "wide: Lust and the heart", f0: 1080, f1: 1140, a: { x: 1940, y: 870, s: 1.08 } },
  { name: "close: Lust reaches", f0: 1140, f1: 1182, a: { x: 2110, y: 900, s: 1.9 } },
  { name: "wide: Lust drops into the net", f0: 1182, f1: 1320, a: { x: 1980, y: 880, s: 1.0 } },
  { name: "wide: Talent strolls, Anger stomps, Talent launched", f0: 1320, f1: 1470, a: { x: 2790, y: 880, s: 1.06 } },
  { name: "close: Anger forcing it", f0: 1470, f1: 1560, a: { x: 2590, y: 880, s: 2.0 } },
  { name: "wide: Discipline on the rocking board", f0: 1560, f1: 1745, a: { x: 2880, y: 900, s: 1.2 } },
  { name: "cut-in: plants, bends knees", f0: 1745, f1: 1815, a: { x: 2970, y: 940, s: 2.0 }, follow: "discipline" },
  { name: "wide: rides the tilt (60%), Anger falls", f0: 1815, f1: 1994, a: { x: 2800, y: 900, s: 1.12 }, b: { x: 2830, y: 900, s: 1.2 } },
  { name: "drop: Ego leads, bows", f0: 1994, f1: 2080, a: { x: 3720, y: 900, s: 1.55 }, b: { x: 3730, y: 910, s: 1.7 } },
  { name: "wide final stage: the wheel reverses", f0: 2080, f1: 2330, a: { x: 4060, y: 791, s: 0.574 } },
  { name: "close: Discipline tracks the pad", f0: 2330, f1: 2440, a: { x: 3240, y: 860, s: 2.3 } },
  { name: "wheel close: the window", f0: 2440, f1: 2590, a: { x: 4580, y: 1010, s: 1.15 } },
  { name: "wide: Ego jumps too soon", f0: 2590, f1: 2760, a: { x: 4060, y: 791, s: 0.574 } },
  { name: "ONE WIDE: duck, ride, wait, jump, 100%", f0: 2760, f1: 3360, a: { x: 3800, y: 848, s: 0.66 }, b: { x: 4300, y: 830, s: 0.7 } },
  { name: "Ego reaction", f0: 3360, f1: 3460, a: { x: 4440, y: 1220, s: 2.5 }, b: { x: 4430, y: 1215, s: 2.7 } },
  { name: "Discipline at the finish", f0: 3460, f1: 3600, a: { x: 4700, y: 760, s: 1.45 }, b: { x: 4700, y: 750, s: 1.52 } },
];

export const shotAt = (f: number) => SHOTS.find((s) => f >= s.f0 && f < s.f1) ?? SHOTS[SHOTS.length - 1];

/** Story frame: the cold open freezes on the catch. */
export const storyFrame = (f: number) => (f >= 118 && f < 222 ? 118 : f);

// ADAPTATION meter keys (value reached at frame)
export const METER: { f: number; v: number }[] = [
  { f: 0, v: 0 },
  { f: beat(38), v: 25 }, // 1052 lands after the third swing
  { f: bar(17), v: 60 }, // 1883 riding the tilt
  { f: Math.round(LAND_F), v: 100 }, // 3212 both feet on the pad
];
export const meterAt = (f: number) => {
  let v = 0;
  for (const k of METER) if (f >= k.f) v = k.v;
  return v;
};

// Scoreboard: status changes
export type Status = "RUN" | "NET" | "1ST" | "WIN";
export const STATUS: { f: number; id: CharId; s: Status }[] = [
  { f: 350, id: "talent", s: "1ST" },
  { f: 1218, id: "lust", s: "NET" },
  { f: 1500, id: "talent", s: "NET" },
  { f: 1500, id: "ego", s: "1ST" },
  { f: 1945, id: "anger", s: "NET" },
  { f: 2725, id: "ego", s: "NET" },
  { f: 2725, id: "discipline", s: "1ST" },
  { f: Math.round(LAND_F), id: "discipline", s: "WIN" },
];
export const statusAt = (id: CharId, f: number): { s: Status; since: number } => {
  let s: Status = "RUN";
  let since = -999;
  for (const e of STATUS) if (e.id === id && f >= e.f) {
    s = e.s;
    since = e.f;
  }
  return { s, since };
};

// Captions: 1 to 3 words, middle-upper band, keyword in yellow (wrapped in *stars*).
export const CAPTIONS: { f0: number; f1: number; text: string }[] = [
  { f0: 448, f1: 540, text: "TOO *EARLY!*" },
  { f0: 735, f1: 850, text: "*WATCH.*" },
  { f0: 862, f1: 940, text: "WATCH *AGAIN.*" },
  { f0: 948, f1: 1000, text: "*WAIT...*" },
  { f0: 1000, f1: 1050, text: "*NOW.*" },
  { f0: 1100, f1: 1180, text: "*DISTRACTED.*" },
  { f0: 1448, f1: 1530, text: "TALENT *LAUNCHED!*" },
  { f0: 1693, f1: 1745, text: "*WHOA!*" },
  { f0: 1748, f1: 1815, text: "PLANT. *BEND.*" },
  { f0: 1820, f1: 1890, text: "*RIDE IT.*" },
  { f0: 2000, f1: 2075, text: "EGO *LEADS.*" },
  { f0: Math.round(REVERSE_F), f1: 2200, text: "IT *REVERSED!*" },
  { f0: 2336, f1: 2440, text: "TRACK *ONE TURN.*" },
  { f0: 2530, f1: 2590, text: "THE *WINDOW.*" },
  { f0: 2660, f1: 2740, text: "TOO *SOON!*" },
  { f0: 2862, f1: 2905, text: "*DUCK.*" },
  { f0: 2945, f1: 3040, text: "*RIDE.*" },
  { f0: 3128, f1: 3168, text: "*WAIT...*" },
  { f0: 3170, f1: 3212, text: "*JUMP!*" },
];

// Big hits: white flash + shake + speed lines
export const HITS: { f: number; power: number; lines?: boolean }[] = [
  { f: bar(2), power: 0.6 }, // 222 buzzer
  { f: beat(16), power: 1, lines: true }, // 443 Discipline hit by the swing
  { f: 1218, power: 0.35 },
  { f: beat(52), power: 0.8, lines: true }, // 1440 stomp launches Talent
  { f: beat(61), power: 0.6 }, // 1689
  { f: bar(18), power: 0.7 }, // 1994 drop
  { f: Math.round(REVERSE_F), power: 0.45 },
  { f: beat(96), power: 1, lines: true }, // 2658 Ego slams the rim
  { f: 2725, power: 0.35 },
  { f: Math.round(LAND_F), power: 0.8, lines: true }, // 3212 100%
];

// Sound: frame, file, volume. All sounds synthesised by scripts/make-sfx*.mjs.
export const SFX: { at: number; file: string; volume: number }[] = [
  { at: 2, file: "whoosh", volume: 0.5 },
  { at: 16, file: "thud", volume: 0.9 },
  { at: 16, file: "impact", volume: 0.5 },
  { at: 118, file: "glitch", volume: 0.55 },
  { at: 124, file: "sting", volume: 0.5 },
  { at: bar(2) - 2, file: "buzz", volume: 0.85 },
  { at: bar(2), file: "horn", volume: 0.45 },
  { at: bar(2) + 6, file: "cheer", volume: 0.4 },
  { at: 332, file: "whoosh", volume: 0.45 },
  { at: 350, file: "dash", volume: 0.4 },
  { at: 382, file: "step", volume: 0.5 },
  { at: 392, file: "step", volume: 0.5 },
  { at: 425, file: "dash", volume: 0.45 },
  { at: beat(16) - 1, file: "impact", volume: 1.0 },
  { at: beat(16), file: "whoosh", volume: 0.5 },
  { at: 462, file: "thud", volume: 0.8 },
  { at: 554, file: "whoosh", volume: 0.4 },
  { at: 606, file: "step", volume: 0.45 },
  { at: 775, file: "whoosh", volume: 0.5 },
  { at: 886, file: "whoosh", volume: 0.55 },
  { at: 997, file: "whoosh", volume: 0.55 },
  { at: 1000, file: "dash", volume: 0.5 },
  { at: 1052, file: "step", volume: 0.6 },
  { at: 1052, file: "ding", volume: 0.6 },
  { at: 1096, file: "bubble", volume: 0.45 },
  { at: 1182, file: "whoosh", volume: 0.4 },
  { at: 1218, file: "thud", volume: 0.6 },
  { at: 1222, file: "pop", volume: 0.5 },
  { at: beat(52), file: "impact", volume: 0.95 },
  { at: beat(52) + 2, file: "crack", volume: 0.5 },
  { at: beat(52) + 4, file: "whoosh", volume: 0.5 },
  { at: beat(53), file: "thud", volume: 0.5 },
  { at: beat(54), file: "thud", volume: 0.5 },
  { at: beat(55), file: "thud", volume: 0.5 },
  { at: beat(56), file: "thud", volume: 0.5 },
  { at: 1500, file: "thud", volume: 0.55 },
  { at: beat(61), file: "impact", volume: 0.8 },
  { at: beat(62), file: "thud", volume: 0.5 },
  { at: beat(63), file: "step", volume: 0.7 },
  { at: beat(63), file: "thud", volume: 0.45 },
  { at: beat(64), file: "thud", volume: 0.45 },
  { at: beat(65), file: "thud", volume: 0.45 },
  { at: beat(66), file: "thud", volume: 0.45 },
  { at: beat(67), file: "impact", volume: 0.7 },
  { at: bar(17), file: "ding", volume: 0.65 },
  { at: 1945, file: "thud", volume: 0.55 },
  { at: bar(18), file: "cheer", volume: 0.55 },
  { at: bar(18), file: "impact", volume: 0.5 },
  { at: Math.round(REVERSE_F) - 2, file: "glitch", volume: 0.6 },
  { at: Math.round(REVERSE_F), file: "beep", volume: 0.5 },
  { at: 2326, file: "tick", volume: 0.5 },
  { at: 2547, file: "ding", volume: 0.55 },
  { at: 2547, file: "notif", volume: 0.35 },
  { at: 2612, file: "dash", volume: 0.5 },
  { at: beat(96) - 1, file: "impact", volume: 1.0 },
  { at: beat(96) + 4, file: "slide", volume: 0.6 },
  { at: 2725, file: "thud", volume: 0.6 },
  { at: 2880, file: "whoosh", volume: 0.6 },
  { at: 2940, file: "step", volume: 0.5 },
  { at: 3060, file: "step", volume: 0.5 },
  { at: 3170, file: "dash", volume: 0.6 },
  { at: Math.round(LAND_F) - 1, file: "impact", volume: 1.0 },
  { at: Math.round(LAND_F), file: "ding", volume: 0.75 },
  { at: Math.round(LAND_F) + 4, file: "cheer", volume: 0.7 },
  { at: 3360, file: "tock", volume: 0.5 },
  { at: 3460, file: "pop", volume: 0.5 },
  { at: 3470, file: "sting", volume: 0.5 },
];

export const END_TEXT_F = 3478;

// Spoken lines (Kokoro, scripts/make-cast.py, cast.json). Subtitles coloured by speaker.
export const DIALOGUE: { at: number; frames: number; id: CharId; file: string; text: string }[] = [
  { at: 280, frames: 125, id: "talent", file: "dis-talent-easy", text: "Too easy. Keep up." },
  { at: 572, frames: 70, id: "discipline", file: "dis-disc-again", text: "Fine. Again." },
  { at: 652, frames: 70, id: "discipline", file: "dis-disc-watch", text: "Watch it first." },
  { at: 1100, frames: 70, id: "lust", file: "dis-lust-heart", text: "Ooh! A heart!" },
  { at: 1478, frames: 80, id: "anger", file: "dis-anger-move", text: "Move, you stupid board!" },
  { at: 2008, frames: 114, id: "ego", file: "dis-ego-camera", text: "Is the camera on me? Get my good side!" },
  { at: 2370, frames: 74, id: "ego", file: "dis-ego-mine", text: "Relax. This one's mine." },
  { at: 2540, frames: 83, id: "discipline", file: "dis-disc-window", text: "There. That's the window." },
  { at: 3378, frames: 86, id: "ego", file: "dis-ego-who", text: "No way. How did that work?" },
];
export const voiceActive = (f: number) => DIALOGUE.some((d) => f >= d.at - 4 && f < d.at + d.frames + 4);
