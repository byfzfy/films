export const FPS = 30;
export const TOTAL = 1500;
export const DROP = 1040;
export const BEAT = 13.987;
export const beatF = (n: number) => Math.round(5 + n * BEAT);
export type LaneId = "mot" | "mad" | "obs" | "dis";
export const ORDER: LaneId[] = ["mot", "mad", "obs", "dis"];
export const HP = 44;

export type Hit = { f: number; dmg: number; tool: "pick" | "fist" };
const range = (a: number, b: number, st = 1) => Array.from({ length: Math.floor((b - a) / st) + 1 }, (_, i) => a + i * st);

const motBeats = [0, 2, 4, 6, 8, 10, 12, 15, 18, 22, 26];
const madPick = range(0, 13);
const madFist = range(0, 49).map((i) => 17 + i * 0.5);
const obsBeats = range(0, 64);
const disBeats = [...range(0, 72, 2), ...range(75, 81)];
export const HITS: Record<LaneId, Hit[]> = {
  mot: motBeats.map((n) => ({ f: beatF(n), dmg: 1, tool: "pick" as const })),
  mad: [...madPick.map((n) => ({ f: beatF(n), dmg: 0.9, tool: "pick" as const })), ...madFist.map((n) => ({ f: beatF(n), dmg: 0.34, tool: "fist" as const }))],
  obs: obsBeats.map((n) => ({ f: beatF(n), dmg: 0.65, tool: "pick" as const })),
  dis: disBeats.map((n) => ({ f: beatF(n), dmg: 1, tool: "pick" as const })),
};
export const damageAt = (id: LaneId, f: number) => HITS[id].filter((h) => h.f + 4 <= f).reduce((a, h) => a + h.dmg, 0);
export const wallProgress = (id: LaneId, f: number) => Math.min(1, damageAt(id, f) / HP);
export const BREAK_F = (() => { let a = 0; for (const h of HITS.dis) { a += h.dmg; if (a >= HP) return h.f + 4; } return 1200; })();
export const MOT_QUIT = beatF(30);       // sits down
export const MAD_HAMMER = HITS.mad[13].f; // pickaxe head snaps off on this hit
export const FIST_START = beatF(17);
export const MAD_LAST = HITS.mad[HITS.mad.length - 1].f;
export const MAD_KO = beatF(44);
export const OBS_FALL = beatF(66);
export const END_CARD = 1330;

export type Bub = { id: LaneId; f0: number; f1: number; t: string; v?: string };
export const BUBBLES: Bub[] = [
  { id: "mad", f0: 8, f1: 70, t: "SMASH IT ALL!", v: "mad-smash" },
  { id: "mot", f0: 60, f1: 120, t: "THIS IS EASY!", v: "mot-easy" },
  { id: "obs", f0: 118, f1: 175, t: "NO SLEEP.", v: "obs-sleep" },
  { id: "dis", f0: 170, f1: 250, t: "ONE HIT AT A TIME.", v: "dis-onehit" },
  { id: "mad", f0: 226, f1: 300, t: "NO PICKAXE? FINE!", v: "mad-fine" },
  { id: "obs", f0: 305, f1: 370, t: "NOTHING ELSE MATTERS.", v: "obs-wall" },
  { id: "mot", f0: 378, f1: 430, t: "IT'S TOO THICK.", v: "mot-thick" },
  { id: "mad", f0: 445, f1: 510, t: "IS THAT ALL YOU GOT?", v: "mad-laugh" },
  { id: "mot", f0: 520, f1: 590, t: "MAYBE TOMORROW.", v: "mot-tomorrow" },
  { id: "mad", f0: 592, f1: 660, t: "OOH. PRETTY STARS.", v: "mad-stars" },
  { id: "dis", f0: 668, f1: 715, t: "AGAIN.", v: "dis-again" },
  { id: "obs", f0: 760, f1: 820, t: "SO CLOSE!", v: "obs-close" },
  { id: "dis", f0: 860, f1: 915, t: "STILL HERE.", v: "dis-still" },
  { id: "obs", f0: 936, f1: 1000, t: "NO. NOT NOW.", v: "obs-no" },
  { id: "dis", f0: 1185, f1: 1270, t: "ONE HIT AT A TIME.", v: "dis-told" },
];
/** voice lines without a bubble (card / end card) */
export const VO_EXTRA: { f: number; v: string }[] = [{ f: 1044, v: "dis-more" }, { f: 1338, v: "nar-which" }];
export const STATUS: { id: LaneId; f: number; t: string; c: string }[] = [
  { id: "mot", f: MOT_QUIT, t: "QUIT AT 25%", c: "#ffc117" },
  { id: "mad", f: MAD_KO, t: "KNOCKED OUT", c: "#a0e920" },
  { id: "obs", f: OBS_FALL, t: "ONE HIT SHORT", c: "#fc3436" },
  { id: "dis", f: BREAK_F, t: "BROKE THROUGH", c: "#317bff" },
];
