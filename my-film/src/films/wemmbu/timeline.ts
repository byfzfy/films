import { interpolate } from "remotion";

/** WEMMBU: THE LAST HOPE. 5400 frames = 3:00 at 30 fps. Every frame number in this file is a GLOBAL frame number. */
export const FPS = 30;
export const TOTAL = 5400;
export const TITLE_AT = 5040;

export type Shot = { id: string; from: number; to: number; montage?: boolean };

const S = (id: string, from: number, to: number, montage = false): Shot => ({ id, from, to, montage });

export const SHOTS: Shot[] = [
  // CH1 The One Who Never Left
  S("1.1", 0, 150),
  S("1.2", 150, 270),
  S("1.3a", 270, 300, true),
  S("1.3b", 300, 330, true),
  S("1.3c", 330, 360, true),
  S("1.4", 360, 480),
  S("1.5", 480, 570),
  // CH2 The Fall of the Overworld
  S("2.1", 570, 720),
  S("2.2", 720, 840),
  S("2.3a", 840, 870, true),
  S("2.3b", 870, 900, true),
  S("2.4", 900, 1020),
  S("2.5", 1020, 1070),
  // CH3 Joining Halastair
  S("3.1", 1070, 1170),
  S("3.2", 1170, 1270),
  S("3.3", 1270, 1390),
  S("3.4", 1390, 1480),
  S("3.5a", 1480, 1510, true),
  S("3.5b", 1510, 1540, true),
  S("3.6", 1540, 1630),
  // CH4 The Birth of the Eternal Forge
  S("4.1", 1630, 1750),
  S("4.2", 1750, 1810),
  S("4.3a", 1810, 1840, true),
  S("4.3b", 1840, 1870, true),
  S("4.3c", 1870, 1900, true),
  S("4.4", 1900, 2020),
  // CH5 One Against an Army
  S("5.1", 2020, 2150),
  S("5.2", 2150, 2250),
  S("5.3a", 2250, 2280, true),
  S("5.3b", 2280, 2310, true),
  S("5.4", 2310, 2430),
  S("5.5", 2430, 2490),
  S("5.6a", 2490, 2520, true),
  S("5.6b", 2520, 2550, true),
  S("5.7", 2550, 2670),
  // CH6 The Return of NULL
  S("6.1", 2670, 2790),
  S("6.2a", 2790, 2820, true),
  S("6.2b", 2820, 2850, true),
  S("6.3", 2850, 2970),
  S("6.4", 2970, 3070),
  // CH7 Wemmbu vs. SpokeIsHere
  S("7.1", 3070, 3190),
  S("7.2", 3190, 3280),
  S("7.3a", 3280, 3310, true),
  S("7.3b", 3310, 3340, true),
  S("7.4", 3340, 3460),
  S("7.5", 3460, 3550),
  S("7.6", 3550, 3610),
  S("7.7", 3610, 3670),
  // CH8 The Forge's True Power
  S("8.1", 3670, 3790),
  S("8.2", 3790, 3880),
  S("8.3", 3880, 4000),
  S("8.4", 4000, 4080),
  S("8.5", 4080, 4170),
  // CH9 The Final Totem Pop
  S("9.1", 4170, 4230),
  S("9.2", 4230, 4320),
  S("9.3", 4320, 4350),
  S("9.4", 4350, 4440),
  // CH10 Everything That Matters
  S("10.1", 4440, 4530),
  S("10.2a", 4530, 4560, true),
  S("10.2b", 4560, 4590, true),
  S("10.3", 4590, 4690),
  S("10.4", 4690, 4760),
  S("10.5", 4760, 4840),
  S("10.6", 4840, 5040),
];

export const shotAt = (f: number): Shot => SHOTS.find((s) => f >= s.from && f < s.to) ?? SHOTS[SHOTS.length - 1];

/** Chapter starts, for documentation and the thumbnail tool. */
export const CHAPTERS = [0, 570, 1070, 1630, 2020, 2670, 3070, 3670, 4170, 4440];

/** Big hits: speed lines, 2-4 frame white flash, camera shake and the impact sound. */
export const HITS = [1770, 2450, 3250, 3520, 3940, 4200, 4290];
export const FLASHES: Record<number, number> = { 1770: 4, 2450: 4, 3250: 3, 3520: 4, 3940: 4, 4200: 3, 4290: 4, 4320: 3 };

export const clampI = (f: number, input: number[], output: number[]) => interpolate(f, input, output, { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
export const lerpKeys = (f: number, keys: [number, number][]) =>
  clampI(
    f,
    keys.map((k) => k[0]),
    keys.map((k) => k[1]),
  );

/** LV counter: Wemmbu's power. Pops on every change. */
export const LV: [number, number][] = [
  [0, 1],
  [150, 1],
  [380, 2],
  [410, 3],
  [440, 4],
  [1770, 5],
  [1860, 6],
  [2450, 7],
  [2500, 8],
  [3340, 5],
  [3940, 9],
  [4000, 99],
];
export const lvAt = (f: number) => {
  const k = [...LV].reverse().find((d) => f >= d[0]);
  return k ? k[1] : 1;
};
export const lvChangedAt = (f: number) => {
  const k = [...LV].reverse().find((d) => f >= d[0]);
  return k ? k[0] : 0;
};

/** Echo = Wemmbu's FEAR FOR EGGCHAN. Scale follows how much danger Eggchan is in (max 1.4 so the head stays under the top bar). */
export const FEAR: [number, number][] = [
  [0, 0],
  [560, 0],
  [600, 0.5],
  [1000, 0.7],
  [1065, 0.8],
  [1100, 0.45],
  [1640, 0.3],
  [2020, 0.2],
  [2660, 0.2],
  [2700, 0.8],
  [3070, 0.9],
  [3340, 1.0],
  [3460, 1.1],
  [3520, 1.4],
  [3940, 1.4],
  [4000, 0.6],
  [4040, 0.3],
  [4080, 0],
];
export const fearAt = (f: number) => lerpKeys(f, FEAR);

/** Narrator lines: 8 words maximum, one at a time, top centre, white. Voice lines are also shown here. */
export type TextLine = { from: number; to: number; text: string };
export const NARRATOR: TextLine[] = [
  { from: 80, to: 135, text: "Here. Take it." },
  { from: 392, to: 478, text: "When everyone turned against me, you stayed." },
  { from: 1400, to: 1488, text: "The Forge can become anything you want." },
  { from: 1494, to: 1580, text: "What is it that you truly desire?" },
  { from: 1592, to: 1630, text: "I need power to protect what's left." },
  { from: 1914, to: 2018, text: "Power is shaped by purpose. Never forget yours." },
  { from: 2172, to: 2220, text: "Who... is that?" },
  { from: 3500, to: 3532, text: "Wemmbu!" },
  { from: 3628, to: 3668, text: "Not him." },
  { from: 3690, to: 3794, text: "The Forge can become anything you want." },
  { from: 4092, to: 4166, text: "Go! I've got the bridge!" },
  { from: 4782, to: 4820, text: "Bread?" },
  { from: 4852, to: 4950, text: "I became powerful enough to save the Overworld." },
  { from: 4952, to: 5036, text: "But Eggchan was my reason to save it." },
];

/** Shadow lines (violet, beside Echo). */
export const SHADOW_LINES: { from: number; to: number; text: string; x: number; y: number }[] = [{ from: 3380, to: 3452, text: "You can't save them.", x: 320, y: 190 }];

/** Spoken lines: frame, file in public/voice/ (without .wav), volume. */
export const VOICE: { at: number; file: string; volume?: number }[] = [
  { at: 80, file: "e-here" },
  { at: 390, file: "w-stayed" },
  { at: 1398, file: "h-forge1" },
  { at: 1492, file: "h-desire" },
  { at: 1590, file: "w-need" },
  { at: 1912, file: "h-warning" },
  { at: 2170, file: "c-who" },
  { at: 3380, file: "echo-cant" },
  { at: 3498, file: "e-wemmbu" },
  { at: 3626, file: "w-nothim" },
  { at: 3688, file: "h-forge2", volume: 0.7 },
  { at: 4090, file: "e-go" },
  { at: 4780, file: "e-bread" },
  { at: 4850, file: "w-became" },
  { at: 4950, file: "w-reason" },
];
