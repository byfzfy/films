// Boulder-Short (trait battle #2): who gets the boulder to the top?
// Logical frames at 30 fps; the composition renders 60 fps (f = frame / 2), like Wall-Short.
export const FPS = 30;
export const TOTAL = 1500;
export const DROP = 1040;
export const BEAT = 13.987;
export const beatF = (n: number) => Math.round(5 + n * BEAT);
export type LaneId = "mot" | "mad" | "obs" | "dis";
export const ORDER: LaneId[] = ["mot", "mad", "obs", "dis"];

const range = (a: number, b: number, st = 1) => Array.from({ length: Math.floor((b - a) / st) + 1 }, (_, i) => a + i * st);

export type Push = { f: number; I: number };
// Motivation: fast and strong, then fading
const motBeats = [...range(0, 12), 14, 17, 20, 23, 26];
export const MOT_QUIT = beatF(30);
export const MOT_BACK = MOT_QUIT + 170; // walks back in and sits
// Madness: three run-up body slams, then rides the boulder
export const MAD_SLAMS = [beatF(3), beatF(9), beatF(15)];
export const MAD_RUNUP = 40;
export const MAD_JUMP = beatF(21);
export const MAD_LAND = beatF(32);
// Obsession: every single beat, never rests, collapses near the top
const obsBeats = range(0, 64);
export const OBS_FALL = beatF(66);
// Discipline: every other beat + a wedge after each push, then faster after the drop
const disBeats = [...range(0, 72, 2), ...range(75, 81)];

export const PUSHES: Record<LaneId, Push[]> = {
  mot: motBeats.map((n, i) => ({ f: beatF(n), I: i < 13 ? 2.3 : 1.5 })),
  mad: MAD_SLAMS.map((f, i) => ({ f, I: [11, 13, 19][i] })),
  obs: obsBeats.map((n) => ({ f: beatF(n), I: 1.43 * (1 - 0.42 * Math.min(1, Math.max(0, (n - 26) / 38))) })),
  dis: disBeats.map((n) => ({ f: beatF(n), I: 1.9 })),
};
export const END_CARD = 1330;

export type Bub = { id: LaneId; f0: number; f1: number; t: string; v?: string };
// v = voice file id in public/voice (prefix included)
export const BUBBLES: Bub[] = [
  { id: "mad", f0: 8, f1: 64, t: "OUTTA MY WAY!", v: "boulder-mad-way" },
  { id: "mot", f0: 62, f1: 116, t: "LET'S GO!", v: "boulder-mot-go" },
  { id: "obs", f0: 120, f1: 172, t: "DON'T STOP.", v: "boulder-obs-stop" },
  { id: "dis", f0: 175, f1: 228, t: "SMALL STEPS.", v: "boulder-dis-small" },
  { id: "mad", f0: 222, f1: 284, t: "TOO SLOW! WATCH THIS!", v: "boulder-mad-watch" },
  { id: "mot", f0: 372, f1: 424, t: "TOO HEAVY...", v: "boulder-mot-heavy" },
  { id: "mot", f0: MOT_QUIT + 4, f1: MOT_QUIT + 64, t: "NOPE NOPE NOPE!", v: "boulder-mot-nope" },
  { id: "mad", f0: 0, f1: 0, t: "I'M FLYING!", v: "boulder-mad-fly" }, // timed at launch, see BoulderShort
  { id: "dis", f0: 560, f1: 616, t: "LOCK IT IN.", v: "boulder-dis-lock" },
  { id: "obs", f0: 636, f1: 694, t: "KEEP PUSHING!", v: "boulder-obs-keep" },
  { id: "dis", f0: 700, f1: 748, t: "AGAIN.", v: "wall-dis-again" },
  { id: "obs", f0: 780, f1: 836, t: "ALMOST THERE!", v: "boulder-obs-almost" },
  { id: "dis", f0: 860, f1: 912, t: "STILL HERE.", v: "wall-dis-still" },
  { id: "obs", f0: OBS_FALL + 8, f1: OBS_FALL + 70, t: "NO. NOT NOW.", v: "wall-obs-no" },
  { id: "dis", f0: 1190, f1: 1280, t: "SMALL STEPS. EVERY DAY.", v: "boulder-dis-every" },
];
export const VO_EXTRA: { f: number; v: string }[] = [{ f: DROP + 4, v: "boulder-dis-lock" }, { f: 1338, v: "wall-nar-which" }];
