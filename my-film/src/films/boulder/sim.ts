// Deterministic boulder physics, precomputed once per lane (pure function of the frame).
import { DROP, LaneId, MAD_JUMP, MAD_RUNUP, MAD_SLAMS, MOT_QUIT, OBS_FALL, ORDER, PUSHES, TOTAL, beatF } from "./timeline";

export const G = 345; // ground line in lane coords
export const R = 58; // boulder radius
export const SX0 = 110, SX1 = 820, RISE = 108; // slope
export const P0 = 205; // boulder contact x at p = 0
export const D = SX1 - 58 - P0; // p at the summit edge (557)
export const slopeY = (x: number) => (x <= SX0 ? G : x >= SX1 ? G - RISE : G - ((x - SX0) / (SX1 - SX0)) * RISE);
export const SLOPE_A = Math.atan2(RISE, SX1 - SX0);

const G0 = 0.24;
const clamp = (v: number, a: number, b: number) => Math.min(b, Math.max(a, v));

const holdOf = (id: LaneId, f: number) => {
  if (id === "dis") return 1;
  if (id === "obs") return f < OBS_FALL ? 1 : 0;
  if (id === "mot") return f < beatF(13) ? 1 : f < MOT_QUIT ? 1 - 0.5 * clamp((f - beatF(13)) / (MOT_QUIT - beatF(13)), 0, 1) : 0;
  // mad
  if (f >= MAD_JUMP) return 0;
  if (MAD_SLAMS.some((s) => f >= s - MAD_RUNUP && f < s)) return 0.35;
  return 0.9;
};

export type Sim = { p: Float32Array; wedges: { f: number; p: number }[]; finish: number; launch: number; rollover: number };

const simulate = (id: LaneId): Sim => {
  const N = TOTAL + 2;
  const p = new Float32Array(N);
  let x = 0, v = 0, wedge = 0;
  const wedges: { f: number; p: number }[] = [];
  const pend: number[] = [];
  let finish = -1, launch = -1;
  const pushes = PUSHES[id];
  for (let f = 0; f < N; f++) {
    for (const ps of pushes) if (ps.f === f) { v += ps.I * (id === "dis" && f > DROP ? 1.55 : 1); if (id === "dis") pend.push(f + 8); }
    const hold = holdOf(id, f);
    const free = hold < 0.3;
    v -= G0 * (1 - hold) * (free ? 1 : 1.6);
    if (id === "mad" && f >= MAD_JUMP) v -= 0.05; // running on top drives it back down
    v *= free ? 0.988 : 0.86;
    if (finish < 0) x += v;
    if (x < 0) {
      if (id === "mad" && f > MAD_JUMP && launch < 0) launch = f;
      x = 0; v = -v * 0.25; if (Math.abs(v) < 0.4) v = 0;
    }
    if (id === "dis") {
      if (x < wedge) { x = wedge; v = Math.max(0, v); }
      while (pend.length && pend[0] <= f) { pend.shift(); wedge = x; wedges.push({ f, p: x }); }
      if (x >= D && finish < 0) { finish = f; x = D; }
    } else x = Math.min(x, D - 8);
    p[f] = x;
  }
  // obsession: frame where the rolling boulder passes over the fallen hero
  let rollover = -1;
  if (id === "obs") { const pf = p[OBS_FALL]; for (let f = OBS_FALL; f < N; f++) if (p[f] < pf - 70) { rollover = f; break; } }
  return { p, wedges, finish, launch, rollover };
};

export const SIM: Record<LaneId, Sim> = Object.fromEntries(ORDER.map((id) => [id, simulate(id)])) as Record<LaneId, Sim>;
export const progAt = (id: LaneId, f: number) => {
  const a = SIM[id].p;
  const i = clamp(Math.floor(f), 0, a.length - 2);
  const t = clamp(f - i, 0, 1);
  return a[i] + (a[i + 1] - a[i]) * t;
};
export const FINISH = SIM.dis.finish;
export const MAD_LAUNCH = SIM.mad.launch;
export const OBS_ROLL = SIM.obs.rollover;
