// THE ICE IS CRACKING: every timed event, in global frames (30 fps). GO downbeat = 90, beat = 15.
import { CharId } from "./rig";

export type Cam = { x: number; y: number; s: number };
export type Shot = { f0: number; f1: number; a: Cam; b?: Cam; name: string };

export const SHOTS: Shot[] = [
  { name: "hook: five on the ledge above the lava", f0: 0, f1: 90, a: { x: -120, y: 900, s: 1.2 }, b: { x: -110, y: 920, s: 1.38 } },
  { name: "GO: everybody jumps", f0: 90, f1: 180, a: { x: 240, y: 920, s: 0.98 }, b: { x: 720, y: 920, s: 1.0 } },
  { name: "Greed chips at the gold", f0: 180, f1: 262, a: { x: 900, y: 930, s: 1.55 }, b: { x: 905, y: 935, s: 1.7 } },
  { name: "Discipline watches the crack", f0: 262, f1: 330, a: { x: 690, y: 920, s: 1.1 }, b: { x: 700, y: 925, s: 1.2 } },
  { name: "P2 sinks with Greed", f0: 330, f1: 395, a: { x: 860, y: 1010, s: 1.25 }, b: { x: 860, y: 1040, s: 1.35 } },
  { name: "Fear trembles", f0: 395, f1: 446, a: { x: 1320, y: 920, s: 1.4 }, b: { x: 1330, y: 915, s: 1.5 } },
  { name: "Fear falls", f0: 446, f1: 515, a: { x: 1340, y: 1000, s: 1.05 } },
  { name: "Impatience bounces", f0: 515, f1: 605, a: { x: 1570, y: 920, s: 1.5 }, b: { x: 1575, y: 925, s: 1.7 } },
  { name: "P4 crumbles", f0: 605, f1: 690, a: { x: 1490, y: 990, s: 0.95 } },
  { name: "Ego on the gold pillar", f0: 690, f1: 740, a: { x: 2120, y: 940, s: 1.0 } },
  { name: "Ego poses for the drone", f0: 740, f1: 830, a: { x: 2280, y: 880, s: 1.6 }, b: { x: 2285, y: 875, s: 1.75 } },
  { name: "Discipline reads the bobbing pillar", f0: 830, f1: 865, a: { x: 1960, y: 900, s: 1.7 } },
  { name: "the gold pillar sinks", f0: 865, f1: 925, a: { x: 2160, y: 990, s: 0.95 } },
  { name: "ONE WIDE: wait, jump, jump", f0: 925, f1: 1000, a: { x: 2250, y: 930, s: 0.82 }, b: { x: 2720, y: 925, s: 0.86 } },
  { name: "Discipline at the exit", f0: 1000, f1: 1040, a: { x: 3150, y: 900, s: 1.35 }, b: { x: 3170, y: 895, s: 1.45 } },
  { name: "Ego pops out of the lava", f0: 1040, f1: 1088, a: { x: 2270, y: 1110, s: 1.9 }, b: { x: 2270, y: 1105, s: 2.0 } },
  { name: "end card wide", f0: 1088, f1: 1150, a: { x: 2700, y: 880, s: 0.72 }, b: { x: 2750, y: 870, s: 0.76 } },
];
export const shotAt = (f: number) => SHOTS.find((s) => f >= s.f0 && f < s.f1) ?? SHOTS[SHOTS.length - 1];

// ADAPTATION meter keys (value reached at frame)
export const METER: { f: number; v: number }[] = [
  { f: 0, v: 0 },
  { f: 376, v: 25 }, // saw P2 crack then sink
  { f: 670, v: 60 }, // saw P4 go the same way
  { f: 990, v: 100 }, // lands on the exit
];
export const meterAt = (f: number) => {
  let v = 0;
  for (const k of METER) if (f >= k.f) v = k.v;
  return v;
};

export type Status = "RUN" | "OUT" | "WIN";
export const STATUS: { f: number; id: CharId; s: Status }[] = [
  { f: 372, id: "greed", s: "OUT" },
  { f: 498, id: "fear", s: "OUT" },
  { f: 668, id: "rush", s: "OUT" },
  { f: 908, id: "ego", s: "OUT" },
  { f: 990, id: "discipline", s: "WIN" },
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

// Captions: top band, keyword in yellow (*stars*)
export const CAPTIONS: { f0: number; f1: number; text: string; px?: number }[] = [
  { f0: 345, f1: 395, text: "TOO *GREEDY.*" },
  { f0: 470, f1: 515, text: "*FROZE* UP." },
  { f0: 640, f1: 690, text: "TOO *IMPATIENT.*", px: 104 },
  { f0: 880, f1: 925, text: "SHOWING *OFF.*" },
  { f0: 1000, f1: 1040, text: "*PATIENCE* WINS." },
];
export const COUNTDOWN: { f: number; t: string }[] = [
  { f: 45, t: "3" },
  { f: 60, t: "2" },
  { f: 75, t: "1" },
  { f: 90, t: "GO!" },
];
export const END_F = 1088;

export const HITS: { f: number; power: number; lines?: boolean }[] = [
  { f: 90, power: 0.7, lines: true },
  { f: 330, power: 0.5 },
  { f: 498, power: 0.5 },
  { f: 625, power: 0.85, lines: true },
  { f: 865, power: 0.85, lines: true },
  { f: 990, power: 0.8, lines: true },
  { f: 1040, power: 0.3 },
];

// Spoken lines (Kokoro, scripts/make-cast.py, cast.json). Subtitles coloured by speaker.
export const DIALOGUE: { at: number; frames: number; id: CharId | "narrator"; file: string; text: string }[] = [
  { at: 4, frames: 42, id: "ego", file: "ice-ego-easy", text: "Ice? Please. Too easy." },
  { at: 192, frames: 56, id: "greed", file: "ice-greed-mine", text: "Gold! It's all mine!" },
  { at: 270, frames: 68, id: "discipline", file: "ice-disc-cracks", text: "It cracks first. Then it sinks." },
  { at: 398, frames: 40, id: "fear", file: "ice-fear-slip", text: "What if I slip?" },
  { at: 536, frames: 48, id: "rush", file: "ice-rush-move", text: "Come on! Hurry up! Move!" },
  { at: 742, frames: 51, id: "ego", file: "ice-ego-camera", text: "Is that a camera? Get my good side!" },
  { at: 888, frames: 45, id: "discipline", file: "ice-disc-now", text: "Not yet. Now." },
  { at: 1050, frames: 47, id: "ego", file: "ice-ego-who", text: "Wait. How did HE know that?" },
  { at: 1098, frames: 48, id: "narrator", file: "ice-narr-which", text: "Which one are you?" },
];

// Sound: all synthesised by scripts/make-sfx*.mjs (public/sfx).
export const SFX: { at: number; file: string; volume: number }[] = [
  { at: 0, file: "rumble", volume: 0.5 },
  { at: 8, file: "bubble", volume: 0.5 },
  { at: 36, file: "bubble", volume: 0.45 },
  { at: 45, file: "beep", volume: 0.6 },
  { at: 60, file: "beep", volume: 0.6 },
  { at: 75, file: "beep", volume: 0.6 },
  { at: 90, file: "horn", volume: 0.8 },
  { at: 90, file: "whoosh", volume: 0.5 },
  { at: 104, file: "whoosh", volume: 0.35 },
  { at: 124, file: "step", volume: 0.5 },
  { at: 140, file: "step", volume: 0.45 },
  { at: 285, file: "crack", volume: 0.55 },
  { at: 184, file: "tick", volume: 0.35 },
  { at: 199, file: "tick", volume: 0.35 },
  { at: 214, file: "tick", volume: 0.35 },
  { at: 229, file: "tick", volume: 0.35 },
  { at: 244, file: "tick", volume: 0.35 },
  { at: 259, file: "tick", volume: 0.35 },
  { at: 274, file: "tick", volume: 0.35 },
  { at: 289, file: "tick", volume: 0.35 },
  { at: 304, file: "tick", volume: 0.35 },
  { at: 319, file: "tick", volume: 0.35 },
  { at: 330, file: "crack", volume: 0.7 },
  { at: 330, file: "rumble", volume: 0.6 },
  { at: 372, file: "wave", volume: 0.6 },
  { at: 374, file: "bubble", volume: 0.6 },
  { at: 388, file: "whoosh", volume: 0.4 },
  { at: 410, file: "step", volume: 0.5 },
  { at: 446, file: "whoosh", volume: 0.45 },
  { at: 498, file: "wave", volume: 0.65 },
  { at: 500, file: "bubble", volume: 0.6 },
  { at: 525, file: "thud", volume: 0.7 },
  { at: 540, file: "thud", volume: 0.7 },
  { at: 555, file: "thud", volume: 0.75 },
  { at: 570, file: "thud", volume: 0.8 },
  { at: 585, file: "thud", volume: 0.85 },
  { at: 600, file: "thud", volume: 0.9 },
  { at: 600, file: "crack", volume: 0.6 },
  { at: 625, file: "crack", volume: 0.9 },
  { at: 625, file: "rumble", volume: 0.7 },
  { at: 668, file: "wave", volume: 0.65 },
  { at: 671, file: "whoosh", volume: 0.4 },
  { at: 693, file: "step", volume: 0.5 },
  { at: 715, file: "drone", volume: 0.3 },
  { at: 820, file: "crack", volume: 0.5 },
  { at: 865, file: "crack", volume: 0.9 },
  { at: 865, file: "rumble", volume: 0.7 },
  { at: 908, file: "wave", volume: 0.65 },
  { at: 931, file: "whoosh", volume: 0.45 },
  { at: 951, file: "step", volume: 0.6 },
  { at: 966, file: "whoosh", volume: 0.45 },
  { at: 990, file: "impact", volume: 0.7 },
  { at: 990, file: "ding", volume: 0.55 },
  { at: 996, file: "cheer", volume: 0.45 },
  { at: 1040, file: "bubble", volume: 0.6 },
  { at: 1042, file: "pop", volume: 0.5 },
  { at: 1088, file: "sting", volume: 0.45 },
];
