import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/google-fonts/Bangers";
import { AbsoluteFill, Sequence, interpolate, staticFile, useCurrentFrame } from "remotion";
import { CHARS, INK, Pose, StickDefs, Stickman, Vec } from "../wall/rig";
import { D, FINISH, G, MAD_LAUNCH, OBS_ROLL, P0, R, RISE, SIM, SX0, SX1, progAt, slopeY } from "./sim";
import { BUBBLES, DROP, END_CARD, LaneId, MAD_JUMP, MAD_LAND, MAD_RUNUP, MAD_SLAMS, MOT_BACK, MOT_QUIT, OBS_FALL, ORDER, PUSHES, TOTAL, VO_EXTRA, beatF } from "./timeline";

const { fontFamily } = loadFont();
/** false = delivery without music (ChatGPT adds the phonk) */
export const BOULDER_MUSIC = false;
export const BOULDER_FPS = 60;
export const BOULDER_FRAMES = TOTAL * 2;
const W = 1080, H = 1920;
const ROW0 = 300, PITCH = 372;
const CS = 0.95; // character scale
const TXT: React.CSSProperties = { fontFamily, color: "#fffaf0", WebkitTextStroke: "9px #0d0a16", paintOrder: "stroke fill", textShadow: "0 7px 0 rgba(0,0,0,.55)", textAlign: "center", letterSpacing: 2 };

const clamp = (v: number, a: number, b: number) => Math.min(b, Math.max(a, v));
const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
const ease = (t: number) => { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); };
const easeIn = (t: number) => clamp(t, 0, 1) ** 2.2;
const hash = (n: number) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

// ---- boulder -----------------------------------------------------------------------------
const FIN_X = 935;
const boulderOf = (id: LaneId, f: number) => {
  let x = P0 + progAt(id, f);
  let roll = x - P0;
  if (id === "dis" && FINISH > 0 && f >= FINISH) {
    const k = ease((f - FINISH) / 40);
    x = lerp(P0 + D, FIN_X, k);
    roll = x - P0;
  }
  const y = slopeY(x) - R - 2;
  return { x, y, rot: (roll / R) * (180 / Math.PI) };
};
const lastFailF: Record<LaneId, number> = { mot: MOT_QUIT, mad: MAD_LAND, obs: OBS_ROLL, dis: -1 };
const MAD_FLY_F = MAD_LAUNCH + 2;
const FAILS = [{ f: MOT_QUIT + 10, id: "mot" as LaneId }, { f: MAD_LAND + 14, id: "mad" as LaneId }, { f: OBS_ROLL, id: "obs" as LaneId }];
const MAD_LAND_X = 380;

const Boulder: React.FC<{ id: LaneId; f: number }> = ({ id, f }) => {
  const b = boulderOf(id, f);
  const col = CHARS[id].main;
  return (
    <g>
      <ellipse cx={b.x + 6} cy={slopeY(b.x) + 2} rx={R * 0.95} ry={9} fill="#000" opacity={0.5} />
      <g transform={`translate(${b.x} ${b.y}) rotate(${b.rot})`}>
        <circle r={R + 10} fill={col} opacity={0.08} />
        <circle r={R} fill="url(#rock)" stroke={INK} strokeWidth={7} />
        <path d={`M ${-R * 0.55} ${-R * 0.2} L ${-R * 0.1} ${R * 0.05} L ${R * 0.05} ${R * 0.45} M ${-R * 0.1} ${R * 0.05} L ${R * 0.4} ${-R * 0.15}`} stroke={INK} strokeWidth={4} fill="none" strokeLinecap="round" opacity={0.7} />
        <circle cx={R * 0.38} cy={R * 0.38} r={7} fill="#3a3046" stroke={INK} strokeWidth={3} />
        <circle cx={-R * 0.42} cy={R * 0.42} r={5} fill="#3a3046" stroke={INK} strokeWidth={3} />
      </g>
      <path d={`M ${b.x - R * 0.6} ${b.y - R * 0.55} A ${R * 0.8} ${R * 0.8} 0 0 1 ${b.x + R * 0.15} ${b.y - R * 0.82}`} stroke="#ffffff" strokeOpacity={0.35} strokeWidth={6} fill="none" strokeLinecap="round" />
    </g>
  );
};

// ---- character poses ----------------------------------------------------------------------
type CharState = { pose: Pose; base: Vec; rot?: number; hidden?: boolean; glow: number; sweat: number; stars: Vec | null; dust: Vec | null; inFront?: boolean };

const toU = (base: Vec, w: Vec): Vec => [base[0] + (w[0] - base[0]) / CS, base[1] + (w[1] - base[1]) / CS];
const mk = (base: Vec, hipW: Vec, lean: number, feetW: [Vec, Vec], handsW: [Vec, Vec], expr: Pose["expr"], extra: Partial<Pose> = {}): Pose => ({
  hip: toU(base, hipW), face: 1, lean, feet: [toU(base, feetW[0]), toU(base, feetW[1])], hands: [toU(base, handsW[0]), toU(base, handsW[1])], expr, ...extra,
});

const lastPush = (id: LaneId, f: number) => { let l = -999, n = 9999; for (const p of PUSHES[id]) { if (p.f <= f) l = p.f; else { n = p.f; break; } } return { since: f - l, lead: n - f }; };

const walkFeet = (hx: number, dist: number, moving: number, back = -40, front = 8): [Vec, Vec] => {
  const ph = dist / 19;
  const bx = hx + back + Math.sin(ph) * 16 * moving, fx = hx + front - Math.sin(ph) * 16 * moving;
  return [[bx, slopeY(bx) - Math.max(0, Math.cos(ph)) * 9 * moving], [fx, slopeY(fx) - Math.max(0, -Math.cos(ph)) * 9 * moving]];
};

const pushPose = (id: LaneId, f: number, tired: number, expr: Pose["expr"]): CharState => {
  const b = boulderOf(id, f);
  const v = progAt(id, f) - progAt(id, f - 1);
  const lp = lastPush(id, f);
  const kick = lp.since < 10 ? Math.exp(-lp.since / 4) : 0;
  const wind = lp.lead < 5 ? (1 - lp.lead / 5) : 0;
  const lunge = 10 * kick - 6 * wind;
  const hx = b.x - R - 96 + lunge;
  const hy = slopeY(hx) - 80 + 6 * tired + 5 * kick;
  const moving = clamp(Math.abs(v) / 1.2, 0, 1);
  const feet = walkFeet(hx, b.x - P0, moving);
  const base: Vec = [(feet[0][0] + feet[1][0]) / 2, Math.max(feet[0][1], feet[1][1])];
  const breath = Math.sin(f * 0.15) * 2;
  const hands: [Vec, Vec] = [[b.x - R * 0.97, b.y - 6 + breath], [b.x - R * 0.88, b.y + 20 + breath]];
  return { pose: mk(base, [hx, hy], 0.72 + 0.12 * kick + 0.08 * tired, feet, hands, expr, { look: [0.8, -0.2], squash: 1 - 0.05 * kick }), base, glow: 1 + 0.6 * kick, sweat: tired, stars: null, dust: null };
};

const standPose = (hx: number, f: number, expr: Pose["expr"], lean = 0.05, hands?: [Vec, Vec], face: 1 | -1 = 1): CharState => {
  const feet: [Vec, Vec] = [[hx - 22, slopeY(hx - 22)], [hx + 22, slopeY(hx + 22)]];
  const base: Vec = [hx, Math.max(feet[0][1], feet[1][1])];
  const hy = slopeY(hx) - 92 + Math.sin(f * 0.12) * 1.5;
  const sh: Vec = [hx + Math.sin(lean) * 68 * face, hy - 62];
  const hw: [Vec, Vec] = hands ?? [[sh[0] - 26, sh[1] + 62], [sh[0] + 26, sh[1] + 62]];
  return { pose: { ...mk(base, [hx, hy], lean, feet, hw, expr), face }, base, glow: 1, sweat: 0, stars: null, dust: null };
};

const runPose = (hx: number, f: number, face: 1 | -1, expr: Pose["expr"], speed = 0.55, armsUp = false): CharState => {
  const ph = f * speed;
  const hy = slopeY(hx) - 86 - Math.abs(Math.sin(ph)) * 8;
  const fb: Vec = [hx - face * 20 + Math.sin(ph) * 30, 0], ff: Vec = [hx + face * 14 - Math.sin(ph) * 30, 0];
  fb[1] = slopeY(fb[0]) - Math.max(0, Math.cos(ph)) * 18; ff[1] = slopeY(ff[0]) - Math.max(0, -Math.cos(ph)) * 18;
  const base: Vec = [hx, slopeY(hx)];
  const sh: Vec = [hx + face * 30, hy - 62];
  const hands: [Vec, Vec] = armsUp ? [[sh[0] - 30 + Math.sin(ph * 1.3) * 14, sh[1] - 60], [sh[0] + 30 - Math.sin(ph * 1.3) * 14, sh[1] - 64]] : [[sh[0] - face * 50 * Math.sin(ph), sh[1] + 40], [sh[0] + face * 50 * Math.sin(ph), sh[1] + 40]];
  return { pose: { ...mk(base, [hx, hy], 0.35, [fb, ff], hands, expr), face }, base, glow: 1, sweat: 0.5, stars: null, dust: null };
};

const motState = (f: number): CharState => {
  const tired = clamp((f - beatF(13)) / (MOT_QUIT - beatF(13)), 0, 1);
  if (f < MOT_QUIT) return pushPose("mot", f, tired, { brow: tired - 0.3, mouth: tired > 0.6 ? "frown" : tired > 0.3 ? "flat" : "grin", eyes: tired > 0.8 ? "closed" : "dot" });
  const t = f - MOT_QUIT;
  const x0 = boulderOf("mot", MOT_QUIT).x - R - 96;
  if (t < 9) return { ...standPose(x0, f, { brow: 0.9, mouth: "o", eyes: "wide" }, -0.08), sweat: 1 };
  if (f < MOT_BACK) {
    const hx = x0 - (t - 9) * 10.5;
    if (hx < -160) return { ...standPose(-300, f, { brow: 1, mouth: "shout", eyes: "wide" }), hidden: true };
    return runPose(hx, f, -1, { brow: 1, mouth: "shout", eyes: "wide" }, 0.62, true);
  }
  const tb = f - MOT_BACK;
  if (tb < 70) { const hx = lerp(-70, 66, ease(tb / 70)); return { ...runPose(hx, f, 1, { brow: 0.8, mouth: "frown", eyes: "dot" }, 0.3), glow: 0.6 }; }
  // sits next to the boulder, back at the start
  const k = ease((tb - 70) / 14);
  const sigh = Math.sin(f * 0.06) * 2;
  const hx = 60;
  const base: Vec = [hx + 20, G];
  const hip: Vec = [hx, G - lerp(92, 26, k) + sigh * 0.4];
  return { pose: mk(base, hip, lerp(0.1, -0.2, k), [[hx + 46, G], [hx + 76, G]], [[hx + 40, G - 36 + sigh], [hx + 70, G - 50 + sigh]], { brow: 0.9, mouth: "frown", eyes: "closed" }, { tilt: 0.4 * k }), base, glow: lerp(0.6, 0.25, k), sweat: 0, stars: null, dust: null };
};

const madState = (f: number): CharState => {
  const crazy: Pose["expr"] = { brow: -0.9, mouth: hash(Math.floor(f / 8)) > 0.5 ? "grin" : "shout", eyes: "wide" };
  if (f >= MAD_LAND) {
    // head first in the ground, legs kicking
    const t = f - MAD_LAND;
    const fall = clamp(t / 12, 0, 1);
    const hipY = lerp(-260, G - 84, easeIn(fall));
    const wig = t > 12 ? Math.sin(t * 0.5) * 18 * Math.exp(-(t - 12) / 160) : 0;
    const hx = MAD_LAND_X;
    const base: Vec = [hx, hipY];
    const pose = mk(base, [hx, hipY], 0, [[hx - 22 + wig, hipY + 92], [hx + 22 - wig, hipY + 92]], [[hx - 52, hipY - 30], [hx + 52, hipY - 36]], { brow: 0.6, mouth: "o", eyes: "x" });
    return { pose, base, rot: 180, glow: lerp(1, 0.4, clamp((t - 12) / 40, 0, 1)), sweat: 0, stars: t > 12 ? [hx, hipY - 100] : null, dust: t > 10 && t < 34 ? [hx, G] : null };
  }
  if (f >= MAD_LAUNCH) {
    const t = f - MAD_LAUNCH;
    const b = boulderOf("mad", MAD_LAUNCH);
    const hx = b.x + 3 * t, hipY = b.y - R - 80 - 26 * t + 0.55 * t * t;
    const st = standPose(hx, f, { brow: 0.7, mouth: "shout", eyes: "wide" }, 0, [[hx - 70, hipY - 80], [hx + 70, hipY - 90]]);
    const base: Vec = [hx, hipY + 92];
    const pose = mk(base, [hx, hipY], 0, [[hx - 40, hipY + 70], [hx + 40, hipY + 76]], [[hx - 70, hipY - 80], [hx + 70, hipY - 90]], st.pose.expr);
    return { pose, base: [hx, hipY], rot: t * 22, glow: 1.4, sweat: 0, stars: null, dust: null, hidden: hipY < -200 };
  }
  if (f >= MAD_JUMP) {
    const t = f - MAD_JUMP;
    const b = boulderOf("mad", f);
    const topY = b.y - R;
    if (t < 12) {
      const k = ease(t / 12);
      const b0 = boulderOf("mad", MAD_JUMP);
      const hx = lerp(b0.x - R - 96, b.x, k), hy = lerp(slopeY(b0.x - R - 96) - 80, topY - 88, k) - Math.sin(k * Math.PI) * 70;
      const base: Vec = [hx, hy + 88];
      return { pose: mk(base, [hx, hy], 0.2, [[hx - 30, hy + 70], [hx + 20, hy + 60]], [[hx - 40, hy - 120], [hx + 40, hy - 124]], crazy), base, glow: 1.3, sweat: 0, stars: null, dust: null };
    }
    // running on top as it rolls back down
    const ph = b.rot * 0.05;
    const hx = b.x, hy = topY - 86 - Math.abs(Math.sin(ph)) * 6;
    const fb: Vec = [hx - 18 + Math.sin(ph) * 26, topY - Math.max(0, Math.cos(ph)) * 14], ff: Vec = [hx + 12 - Math.sin(ph) * 26, topY - Math.max(0, -Math.cos(ph)) * 14];
    const base: Vec = [hx, topY];
    return { pose: mk(base, [hx, hy], 0.3, [fb, ff], [[hx - 60, hy - 90], [hx + 66, hy - 96]], { brow: 0.3, mouth: "grin", eyes: "wide" }), base, glow: 1.3, sweat: 0.4, stars: null, dust: null };
  }
  const slam = MAD_SLAMS.find((s) => f >= s - MAD_RUNUP && f < s);
  if (slam) {
    const t = f - (slam - MAD_RUNUP);
    const b = boulderOf("mad", f);
    const gap = t < 22 ? 150 * ease(t / 22) : 150 * (1 - easeIn((t - 22) / 18));
    const hx = b.x - R - 96 - gap;
    if (t < 22) return { ...runPose(hx, -f, 1, { brow: -0.6, mouth: "grin", eyes: "wide" }, 0.35), glow: 1.1 };
    return { ...runPose(hx, f, 1, crazy, 0.9), glow: 1.4 };
  }
  return pushPose("mad", f, 0, crazy);
};

const OBS_X = () => boulderOf("obs", OBS_FALL).x - R - 96;
const obsState = (f: number): CharState => {
  const tired = clamp((f - 420) / 500, 0, 1);
  if (f < OBS_FALL) {
    const lp = lastPush("obs", f);
    return pushPose("obs", f, tired, { brow: -1, mouth: lp.since < 6 ? "shout" : "grit", eyes: "dot" });
  }
  const t = f - OBS_FALL;
  const k = ease(t / 16);
  const x = OBS_X();
  const gy = slopeY(x);
  const b = boulderOf("obs", f);
  const over = Math.abs(b.x - (x + 50)) < R + 30 && f < OBS_ROLL + 40;
  const flat = OBS_ROLL > 0 && f >= OBS_ROLL - 6 ? (over ? 0.32 : 0.55) : 1;
  const base: Vec = [x + 30, gy + 4];
  const pose = mk(base, [x, gy - lerp(82, 30, k)], lerp(0.75, 1.3, k), [[x - 46, slopeY(x - 46)], [x - 70, slopeY(x - 70)]], [[x + 84, slopeY(x + 84) - 2], [x + 110, slopeY(x + 110) - 4]], { brow: 1, mouth: flat < 1 ? "o" : "grit", eyes: flat < 1 ? "x" : "closed" }, { squash: flat });
  return { pose, base, glow: lerp(1, 0.35, k), sweat: flat < 1 ? 0 : 1, stars: flat < 1 && f > OBS_ROLL + 20 ? [x + 60, gy - 40] : null, dust: t > 8 && t < 24 ? [x + 40, gy] : null, inFront: false };
};

const disState = (f: number): CharState => {
  if (FINISH > 0 && f >= FINISH + 4) {
    const t = f - FINISH - 4;
    const hx = lerp(P0 + D - R - 96, 800, ease(t / 50));
    if (t < 50) return { ...runPose(hx, f, 1, { brow: -0.3, mouth: "grin", eyes: "focus" }, 0.4), glow: 1.6 };
    const j = Math.max(0, Math.sin((t - 50) * 0.2)) * 28;
    const hy = slopeY(hx) - 92 - j;
    const base: Vec = [hx, slopeY(hx) - j * 0.6];
    return { pose: mk(base, [hx, hy], 0.02, [[hx - 24, slopeY(hx) - j * 0.7], [hx + 24, slopeY(hx) - j * 0.4]], [[hx - 60, hy - 120], [hx + 64, hy - 126]], { brow: -0.4, mouth: "grin", eyes: "focus" }, { squash: j > 0 ? 1.04 : 0.95 }), base, glow: 1.9, sweat: 0, stars: null, dust: null };
  }
  const st = pushPose("dis", f, 0, { brow: -0.45, mouth: "flat", eyes: "focus" });
  // kick the wedge in after each push
  const w = SIM.dis.wedges.find((q) => f >= q.f - 5 && f < q.f + 5);
  if (w) {
    const k = Math.sin(clamp((f - (w.f - 5)) / 10, 0, 1) * Math.PI);
    const b = boulderOf("dis", f);
    const tgt: Vec = [b.x - R * 0.82, slopeY(b.x - R * 0.82) - 4];
    const ft = st.pose.feet[1];
    const tu = toU(st.base, tgt);
    st.pose.feet = [st.pose.feet[0], [lerp(ft[0], tu[0], k), lerp(ft[1], tu[1], k) - 10 * k]];
  }
  st.glow = 1.15 + (st.glow - 1);
  return st;
};
const stateOf = (id: LaneId, f: number): CharState => (id === "mot" ? motState(f) : id === "mad" ? madState(f) : id === "obs" ? obsState(f) : disState(f));

// ---- scenery ----------------------------------------------------------------------------
const Hill: React.FC<{ id: LaneId }> = ({ id }) => {
  const col = CHARS[id].main;
  return (
    <g>
      {Array.from({ length: 5 }, (_, i) => <path key={i} d={`M ${i * 260 - 80} ${G - 120} L ${i * 260 + 40 + hash(i + id.length) * 60} ${G - 210 - hash(i * 3) * 50} L ${i * 260 + 190} ${G - 120} Z`} fill="#141024" opacity={0.9} />)}
      <path d={`M -20 ${G} L ${SX0} ${G} L ${SX1} ${G - RISE} L ${W + 20} ${G - RISE} L ${W + 20} ${PITCH} L -20 ${PITCH} Z`} fill="url(#hill)" stroke={INK} strokeWidth={6} />
      <path d={`M -20 ${G} L ${SX0} ${G} L ${SX1} ${G - RISE} L ${W + 20} ${G - RISE}`} stroke={col} strokeWidth={3} fill="none" opacity={0.6} style={{ filter: `drop-shadow(0 0 6px ${col})` }} />
      {Array.from({ length: 14 }, (_, i) => { const x = 40 + i * 75 + hash(i * 9) * 30; return <rect key={i} x={x} y={slopeY(x) + 14 + hash(i) * 14} width={14 + hash(i + 2) * 12} height={8} rx={3} fill="#2c2440" stroke={INK} strokeWidth={2.5} />; })}
    </g>
  );
};

const Summit: React.FC<{ id: LaneId; f: number }> = ({ id, f }) => {
  const won = id === "dis" && FINISH > 0 && f >= FINISH + 30;
  const k = won ? ease((f - FINISH - 30) / 18) : 0;
  const fx = 1010, fy = G - RISE;
  const top = fy - lerp(120, 190, k);
  const col = won ? "#ffd84a" : "#3a3150";
  return (
    <g>
      <ellipse cx={FIN_X} cy={fy + 2} rx={70} ry={10} fill={won ? "#ffd84a" : CHARS[id].main} opacity={won ? 0.8 : 0.18} />
      <path d={`M ${fx} ${fy} L ${fx} ${top}`} stroke={INK} strokeWidth={9} strokeLinecap="round" />
      <path d={`M ${fx} ${fy} L ${fx} ${top}`} stroke="#c9b9a0" strokeWidth={4} strokeLinecap="round" />
      <path d={`M ${fx} ${top} L ${fx - 62} ${top + 18 + Math.sin(f * 0.3) * 4} L ${fx} ${top + 38} Z`} fill={col} stroke={INK} strokeWidth={4} strokeLinejoin="round" />
      {won && <ellipse cx={fx - 30} cy={top + 20} rx={120} ry={80} fill="#ffd84a" opacity={0.25 * k} style={{ mixBlendMode: "screen" }} />}
    </g>
  );
};

const Wedges: React.FC<{ f: number }> = ({ f }) => {
  const ws = SIM.dis.wedges.filter((w) => w.f <= f);
  if (!ws.length) return null;
  const last = ws[ws.length - 1];
  const wx = (p: number) => P0 + p - R * 0.82;
  const x1 = wx(last.p);
  const pop = clamp((f - last.f) / 5, 0, 1);
  const hide = FINISH > 0 && f >= FINISH + 4;
  return (
    <g>
      <path d={`M ${wx(0)} ${slopeY(wx(0)) - 1} L ${x1} ${slopeY(x1) - 1}`} stroke="#317bff" strokeWidth={5} strokeLinecap="round" style={{ filter: "drop-shadow(0 0 8px #317bff)" }} opacity={0.85} />
      {ws.map((w, i) => (i % 2 === 0 ? <circle key={i} cx={wx(w.p)} cy={slopeY(wx(w.p)) - 1} r={3.5} fill="#b8d4ff" /> : null))}
      {!hide && (
        <g transform={`translate(${x1} ${slopeY(x1)}) rotate(${-8}) scale(${0.6 + 0.4 * pop})`}>
          <path d="M -18 0 L 14 0 L 14 -22 Z" fill="#5d6f99" stroke={INK} strokeWidth={4} strokeLinejoin="round" />
          <path d="M -18 0 L 14 0 L 14 -22 Z" fill="#317bff" opacity={0.6 * (1 - pop) + 0.15} />
        </g>
      )}
    </g>
  );
};

const Burst: React.FC<{ at: Vec; age: number; color: string; n?: number; seed: number; big?: boolean }> = ({ at, age, color, n = 14, seed, big }) => {
  if (age < 0 || age > 26) return null;
  return (
    <g>
      {age < 7 && <circle cx={at[0]} cy={at[1]} r={(big ? 40 : 24) + age * (big ? 14 : 8)} fill="none" stroke="#fffaf0" strokeWidth={6 * (1 - age / 7)} />}
      {Array.from({ length: n }, (_, i) => {
        const a = (i / n) * Math.PI * 2 + hash(seed + i) * 0.5;
        const sp = (big ? 9 : 6) + hash(seed + i * 3) * 6;
        const x = at[0] + Math.cos(a) * sp * age, y = at[1] + Math.sin(a) * sp * age + 0.3 * age * age;
        const s = (big ? 10 : 7) * (1 - age / 26);
        return <rect key={i} x={x - s} y={y - s} width={s * 2} height={s * 2} fill={i % 3 ? color : "#fffaf0"} stroke={INK} strokeWidth={2} transform={`rotate(${age * 20 + i * 30} ${x} ${y})`} style={{ filter: `drop-shadow(0 0 6px ${color})` }} />;
      })}
    </g>
  );
};

const Dust: React.FC<{ at: Vec | null; f: number; seed: number }> = ({ at, f, seed }) => {
  if (!at) return null;
  return <g>{Array.from({ length: 7 }, (_, i) => { const t = (f * 0.7 + i * 3) % 18; const x = at[0] + (hash(seed + i) - 0.5) * 120 + (i % 2 ? 1 : -1) * t * 3; return <circle key={i} cx={x} cy={at[1] - t * 1.6} r={8 + t * 1.2} fill="#9b8fb0" opacity={0.28 * (1 - t / 18)} />; })}</g>;
};
const Stars: React.FC<{ at: Vec; f: number }> = ({ at, f }) => (
  <g>{Array.from({ length: 3 }, (_, i) => { const a = f * 0.18 + (i * Math.PI * 2) / 3; const x = at[0] + Math.cos(a) * 40, y = at[1] + Math.sin(a) * 11; return <polygon key={i} points={Array.from({ length: 10 }, (_, k) => { const aa = (k / 10) * Math.PI * 2 - Math.PI / 2; const rr = k % 2 ? 5 : 12; return `${x + Math.cos(aa) * rr},${y + Math.sin(aa) * rr}`; }).join(" ")} fill="#ffe14a" stroke={INK} strokeWidth={3} />; })}</g>
);
const Sweat: React.FC<{ head: Vec; f: number; amt: number }> = ({ head, f, amt }) => {
  if (amt <= 0.05) return null;
  return <g>{Array.from({ length: 2 }, (_, i) => { const t = (f * 0.9 + i * 11) % 22; return <path key={i} d={`M ${head[0] - 26 - i * 8} ${head[1] - 16 + t * 2} q -6 9 0 12 q 6 -3 0 -12 Z`} fill="#bfe6ff" stroke={INK} strokeWidth={2.5} opacity={amt * (1 - t / 22)} />; })}</g>;
};
const Confetti: React.FC<{ f: number }> = ({ f }) => {
  if (FINISH < 0 || f < FINISH + 30) return null;
  const a = f - FINISH - 30;
  const cols = ["#ffd84a", "#317bff", "#fffaf0", "#b8d4ff"];
  return <g>{Array.from({ length: 40 }, (_, i) => { const t = (a + i * 7) % 90; const x = 700 + hash(i) * 380 + Math.sin(t * 0.1 + i) * 20; const y = -10 + t * 4.2 * (0.6 + hash(i + 4) * 0.6); return <rect key={i} x={x} y={y} width={10} height={6} fill={cols[i % 4]} transform={`rotate(${t * 12 + i * 40} ${x} ${y})`} opacity={a < 10 ? a / 10 : 1} />; })}</g>;
};

const headW = (st: CharState): Vec => {
  const p = st.pose;
  const s = Math.sin(p.lean) * p.face;
  const neck: Vec = [p.hip[0] + s * 80, p.hip[1] - Math.cos(p.lean) * 80];
  const ht = p.lean + (p.tilt ?? 0);
  const hu: Vec = [neck[0] + Math.sin(ht) * p.face * 36, neck[1] - Math.cos(ht) * 36];
  const w: Vec = [st.base[0] + (hu[0] - st.base[0]) * CS, st.base[1] + (hu[1] - st.base[1]) * CS];
  if (st.rot) { const r = (st.rot * Math.PI) / 180, hx = st.base[0], hy = st.base[1]; const dx = w[0] - hx, dy = w[1] - hy; return [hx + dx * Math.cos(r) - dy * Math.sin(r), hy + dx * Math.sin(r) + dy * Math.cos(r)]; }
  return w;
};

const STATUS: { id: LaneId; f: number; t: string; c: string }[] = [
  { id: "mot", f: MOT_QUIT + 12, t: "RAN AWAY", c: "#ffc117" },
  { id: "mad", f: MAD_LAND + 14, t: "HEAD FIRST", c: "#a0e920" },
  { id: "obs", f: OBS_ROLL, t: "FLATTENED AT 89%", c: "#fc3436" },
  { id: "dis", f: FINISH > 0 ? FINISH + 30 : 9999, t: "MADE IT!", c: "#317bff" },
];

const Bubble: React.FC<{ x: number; y: number; text: string; color: string; age: number }> = ({ x, y, text, color, age }) => {
  const s = clamp(age / 4, 0, 1);
  const w = text.length * 22 + 44;
  return (
    <g transform={`translate(${x} ${y}) scale(${0.7 + 0.3 * ease(s) + (s < 1 ? 0 : 0.03 * Math.exp(-(age - 4) / 4))})`} opacity={s}>
      <rect x={-w / 2} y={-40} width={w} height={60} rx={16} fill="#fffaf0" stroke={INK} strokeWidth={5} />
      <path d="M -10 18 L 0 36 L 12 18 Z" fill="#fffaf0" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
      <rect x={-w / 2 + 3} y={12} width={w - 6} height={5} fill="#fffaf0" />
      <text textAnchor="middle" y={6} fontFamily={fontFamily} fontSize={38} fill={color} stroke={INK} strokeWidth={0.6} letterSpacing={1}>{text}</text>
    </g>
  );
};

const bubbleTimes = (id: LaneId, f: number) => BUBBLES.map((b) => (b.t === "I'M FLYING!" ? { ...b, f0: MAD_FLY_F, f1: MAD_FLY_F + 50 } : b)).find((b) => b.id === id && f >= b.f0 && f < b.f1);

const Lane: React.FC<{ id: LaneId; i: number; f: number }> = ({ id, i, f }) => {
  const ch = CHARS[id];
  const st = stateOf(id, f);
  const y = ROW0 + i * PITCH;
  const fail = FAILS.find((q) => q.id === id && f >= q.f && f < q.f + 14);
  const jolt = fail ? Math.sin(f * 3.1) * 10 * (1 - (f - fail.f) / 14) : 0;
  const bub = bubbleTimes(id, f);
  const stt = STATUS.find((s) => s.id === id && f >= s.f);
  const prog = id === "dis" && FINISH > 0 && f >= FINISH ? 1 : progAt(id, f) / D;
  const head = headW(st);
  const b = boulderOf(id, f);
  const rot = st.rot ? ` rotate(${st.rot} ${st.base[0]} ${st.base[1]})` : "";
  const charEl = st.hidden ? null : (
    <g transform={`${rot.trim()} translate(${st.base[0]} ${st.base[1]}) scale(${CS}) translate(${-st.base[0]} ${-st.base[1]})`}>
      <Stickman id={id} pose={st.pose} frame={f} glow={st.glow} />
    </g>
  );
  const boulderFront = id === "obs" && f >= OBS_FALL;
  // impact bursts
  const pushes = PUSHES[id].filter((p) => f >= p.f && f - p.f < 26 && (id !== "obs" || p.f < OBS_FALL));
  return (
    <g transform={`translate(${jolt} ${y})`}>
      <clipPath id={`clip-${id}`}><rect x={-20} y={0} width={W + 40} height={PITCH - 6} /></clipPath>
      <g clipPath={`url(#clip-${id})`}>
        <rect x={-20} y={0} width={W + 40} height={PITCH - 6} fill="url(#lane)" />
        {Array.from({ length: 18 }, (_, k) => <circle key={k} cx={hash(k + i * 40) * W} cy={10 + hash(k * 3 + i) * 150} r={1.4 + hash(k) * 1.6} fill="#fffaf0" opacity={0.3 + 0.4 * Math.abs(Math.sin(f * 0.05 + k))} />)}
        <ellipse cx={b.x - 80} cy={b.y} rx={300} ry={150} fill={ch.glow} opacity={0.08 * st.glow} style={{ mixBlendMode: "screen" }} />
        <Hill id={id} />
        <Summit id={id} f={f} />
        {id === "dis" && <Wedges f={f} />}
        {boulderFront ? charEl : <Boulder id={id} f={f} />}
        {boulderFront ? <Boulder id={id} f={f} /> : charEl}
        {id === "mad" && f >= MAD_LAND && <path d={`M ${MAD_LAND_X - 60} ${G + 2} Q ${MAD_LAND_X} ${G - 26} ${MAD_LAND_X + 60} ${G + 2} Z`} fill="#3a3046" stroke={INK} strokeWidth={5} />}
        {st.stars && <Stars at={st.stars} f={f} />}
        {!st.hidden && <Sweat head={head} f={f} amt={st.sweat} />}
        <Dust at={st.dust} f={f} seed={i * 31} />
        {pushes.map((p) => <Burst key={p.f} at={[b.x - R * 0.9, b.y]} age={f - p.f} color={ch.main} n={id === "mad" ? 16 : 6} seed={p.f} big={id === "mad"} />)}
        {FAILS.filter((q) => q.id === id).map((q) => <Burst key={`fail${q.f}`} at={id === "mad" ? [MAD_LAND_X, G - 10] : id === "obs" ? [OBS_X() + 40, slopeY(OBS_X()) - 30] : [b.x, b.y]} age={f - q.f} color={ch.main} n={22} seed={q.f * 3} big />)}
        {id === "dis" && FINISH > 0 && <Burst at={[FIN_X, G - RISE - 30]} age={f - FINISH - 30} color="#ffd84a" n={26} seed={77} big />}
        {id === "dis" && <Confetti f={f} />}
      </g>
      <text x={34} y={58} fontFamily={fontFamily} fontSize={46} fill={ch.main} stroke={INK} strokeWidth={9} paintOrder="stroke" letterSpacing={2} style={{ filter: `drop-shadow(0 0 10px ${ch.main})` }}>● {ch.name}</text>
      <rect x={36} y={74} width={260} height={12} rx={6} fill="#14101f" stroke={INK} strokeWidth={3} />
      <rect x={38} y={76} width={Math.max(0, 256 * clamp(prog, 0, 1))} height={8} rx={4} fill={ch.main} />
      {stt && <g transform={`translate(590 60) scale(${0.6 + 0.4 * ease((f - stt.f) / 6) + 0.15 * Math.exp(-Math.max(0, f - stt.f - 6) / 5)})`} opacity={clamp((f - stt.f) / 4, 0, 1)}><text textAnchor="middle" fontFamily={fontFamily} fontSize={44} fill={stt.c} stroke={INK} strokeWidth={9} paintOrder="stroke" letterSpacing={2}>{stt.t}</text></g>}
      {bub && !st.hidden && <Bubble x={clamp(head[0] + 40, (bub.t.length * 22 + 44) / 2 + 12, 950 - (bub.t.length * 22 + 44) / 2)} y={clamp(head[1] - 62, 128, 250)} text={bub.t} color={ch.main} age={f - bub.f0} />}
      {bub && st.hidden && <Bubble x={300} y={140} text={bub.t} color={ch.main} age={f - bub.f0} />}
    </g>
  );
};

const Header: React.FC<{ f: number }> = ({ f }) => {
  const z = interpolate(f, [0, 10, 16], [1.22, 0.95, 1], { extrapolateRight: "clamp" });
  const topPop = interpolate(f, [10, 14, 20], [1, 1.35, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <div style={{ position: "absolute", left: 0, right: 0, top: 70, ...TXT, fontSize: 98, lineHeight: 1.0, transform: `scale(${z})`, opacity: interpolate(f, [0, 3, END_CARD - 20, END_CARD], [1, 1, 1, 0], { extrapolateRight: "clamp", extrapolateLeft: "clamp" }) }}>
      WHO GETS IT TO<br /><span style={{ color: "#ffe14a", display: "inline-block", transform: `scale(${topPop})` }}>THE TOP?</span>
    </div>
  );
};

const PowerCard: React.FC<{ f: number }> = ({ f }) => {
  const a = f - DROP;
  if (a < 0 || a > 40) return null;
  const s = interpolate(a, [0, 5, 10], [0.5, 1.12, 1], { extrapolateRight: "clamp" });
  const o = interpolate(a, [0, 2, 32, 40], [0, 1, 1, 0]);
  return (
    <AbsoluteFill style={{ background: "#03020a", opacity: o * 0.94, justifyContent: "center", alignItems: "center" }}>
      <div style={{ ...TXT, transform: `scale(${s})`, fontSize: 150, color: "#9cc2ff", WebkitTextStroke: "0px", textShadow: "0 0 60px #317bff, 0 0 20px #317bff, 0 0 4px #fff" }}>DISCIPLINE</div>
      <div style={{ ...TXT, transform: `scale(${s})`, fontSize: 92, marginTop: 10, color: "#fffaf0", WebkitTextStroke: "0px", textShadow: "0 0 30px #317bff" }}>LOCK IT IN</div>
    </AbsoluteFill>
  );
};

const EndCard: React.FC<{ f: number }> = ({ f }) => {
  if (f < END_CARD) return null;
  const a = f - END_CARD;
  const o = interpolate(a, [0, 10], [0, 1], { extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ background: `rgba(5,4,12,${0.72 * o})`, justifyContent: "center", alignItems: "center", opacity: o }}>
      <div style={{ ...TXT, fontSize: 130, lineHeight: 1.05, transform: `scale(${interpolate(a, [0, 8, 14], [0.7, 1.08, 1], { extrapolateRight: "clamp" })})` }}>WHICH ONE<br /><span style={{ color: "#ffe14a" }}>ARE YOU?</span></div>
      <div style={{ display: "flex", gap: 22, marginTop: 40, flexWrap: "wrap", justifyContent: "center", width: 900 }}>
        {ORDER.map((id) => <div key={id} style={{ ...TXT, fontSize: 52, color: CHARS[id].main, WebkitTextStroke: "7px #0d0a16", textShadow: `0 0 24px ${CHARS[id].main}` }}>{CHARS[id].name}</div>)}
      </div>
    </AbsoluteFill>
  );
};

// ---- sound --------------------------------------------------------------------------------
export const SFX: { f: number; file: string; vol: number }[] = (() => {
  const s: { f: number; file: string; vol: number }[] = [];
  s.push({ f: 1, file: "impact", vol: 0.9 }, { f: 2, file: "rumble", vol: 0.7 }, { f: 11, file: "crack", vol: 0.7 });
  PUSHES.dis.forEach((p) => s.push({ f: p.f, file: "thud", vol: p.f > DROP ? 0.6 : 0.3 }));
  SIM.dis.wedges.forEach((w, i) => s.push({ f: w.f, file: i === 0 || w.f > DROP ? "lock" : "tick", vol: i === 0 || w.f > DROP ? 0.55 : 0.22 }));
  PUSHES.obs.filter((_, i) => i % 4 === 2).forEach((p) => p.f < OBS_FALL && s.push({ f: p.f, file: "thud", vol: 0.18 }));
  MAD_SLAMS.forEach((f) => s.push({ f: f - 16, file: "dash", vol: 0.45 }, { f, file: "impact", vol: 0.75 }));
  s.push({ f: MAD_JUMP, file: "whoosh", vol: 0.5 }, { f: MAD_JUMP + 14, file: "rumble", vol: 0.5 }, { f: MAD_LAUNCH, file: "impact", vol: 0.8 }, { f: MAD_LAUNCH + 1, file: "whoosh", vol: 0.6 },
    { f: MAD_LAND - 6, file: "whoosh", vol: 0.5 }, { f: MAD_LAND + 12, file: "impact", vol: 1 }, { f: MAD_LAND + 13, file: "crack", vol: 0.6 });
  s.push({ f: MOT_QUIT + 2, file: "slide", vol: 0.5 }, { f: MOT_QUIT + 10, file: "rumble", vol: 0.7 }, { f: MOT_QUIT + 12, file: "impact", vol: 0.6 });
  s.push({ f: OBS_FALL, file: "thud", vol: 0.9 }, { f: OBS_FALL + 6, file: "rumble", vol: 0.6 }, { f: OBS_ROLL, file: "impact", vol: 1 }, { f: OBS_ROLL + 1, file: "crack", vol: 0.55 });
  s.push({ f: DROP - 2, file: "impact", vol: 1 }, { f: DROP, file: "sting", vol: 0.7 });
  if (FINISH > 0) s.push({ f: FINISH, file: "rumble", vol: 0.6 }, { f: FINISH + 30, file: "impact", vol: 0.9 }, { f: FINISH + 31, file: "ding", vol: 0.7 }, { f: FINISH + 34, file: "cheer", vol: 0.55 });
  s.push({ f: END_CARD, file: "swipe", vol: 0.5 });
  return s.filter((q) => q.f >= 0 && q.f < TOTAL).sort((a, b) => a.f - b.f);
})();
const VOICES = [...BUBBLES.filter((b) => b.v).map((b) => ({ f: (b.t === "I'M FLYING!" ? MAD_FLY_F : b.f0) + 4, v: b.v as string })), ...VO_EXTRA];
const voiceOn = (fr: number) => VOICES.some((v) => fr >= v.f - 3 && fr < v.f + 45);

export const BoulderShort: React.FC = () => {
  const f = useCurrentFrame() / 2;
  const fail = FAILS.find((q) => f >= q.f && f < q.f + 12);
  const shake = (f < 12 ? 12 * Math.exp(-f / 4) : 0) + (fail ? 9 * Math.exp(-(f - fail.f) / 4) : 0) + (f >= DROP && f < DROP + 10 ? 8 * Math.exp(-(f - DROP) / 4) : 0) + (FINISH > 0 && f >= FINISH + 30 && f < FINISH + 42 ? 12 * Math.exp(-(f - FINISH - 30) / 4) : 0);
  const sx = Math.sin(f * 7.3) * shake, sy = Math.cos(f * 9.1) * shake;
  const flash = Math.max(fail && f - fail.f < 3 ? 0.35 * (1 - (f - fail.f) / 3) : 0, FINISH > 0 && f >= FINISH + 30 && f < FINISH + 35 ? 0.6 * (1 - (f - FINISH - 30) / 5) : 0);
  return (
    <AbsoluteFill style={{ background: "#05040c" }}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", transform: `translate(${sx}px, ${sy}px)` }}>
        <defs>
          <StickDefs />
          {(Object.keys(CHARS) as (keyof typeof CHARS)[]).map((id) => (
            <radialGradient key={id} id={`glow-${id}`}><stop offset="0%" stopColor={CHARS[id].glow} stopOpacity={0.55} /><stop offset="100%" stopColor={CHARS[id].glow} stopOpacity={0} /></radialGradient>
          ))}
          <linearGradient id="lane" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#0b0916" /><stop offset="100%" stopColor="#1a1430" /></linearGradient>
          <linearGradient id="hill" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stopColor="#2a2240" /><stop offset="100%" stopColor="#0c0a18" /></linearGradient>
          <radialGradient id="rock" cx="0.35" cy="0.3" r="0.85"><stop offset="0%" stopColor="#9a90b0" /><stop offset="55%" stopColor="#5e5478" /><stop offset="100%" stopColor="#2c2540" /></radialGradient>
          <radialGradient id="vig" cx="0.5" cy="0.5" r="0.75"><stop offset="60%" stopColor="#000" stopOpacity={0} /><stop offset="100%" stopColor="#000" stopOpacity={0.7} /></radialGradient>
        </defs>
        <rect width={W} height={H} fill="#05040c" />
        {ORDER.map((id, i) => <Lane key={id} id={id} i={i} f={f} />)}
        {ORDER.slice(0, 3).map((_, i) => <rect key={i} x={0} y={ROW0 + (i + 1) * PITCH - 6} width={W} height={6} fill="#000" />)}
        <rect width={W} height={H} fill="url(#vig)" />
      </svg>
      <Header f={f} />
      <PowerCard f={f} />
      <EndCard f={f} />
      <div style={{ position: "absolute", inset: 0, background: "#fff", opacity: flash }} />
      {BOULDER_MUSIC && <Audio src={staticFile("music/gate_favela_cut.wav")} volume={(q) => { const fr = q / 2; const duck = voiceOn(fr) ? 0.3 : 1; return (fr >= TOTAL - 45 ? Math.max(0, (TOTAL - fr) / 45) : 1) * 0.85 * duck; }} />}
      {VOICES.map((v, i) => (<Sequence key={`v${i}`} from={Math.round(v.f * 2)} layout="none"><Audio src={staticFile(`voice/${v.v}.wav`)} volume={1} /></Sequence>))}
      {SFX.map((s, i) => (<Sequence key={i} from={Math.round(s.f * 2)} layout="none"><Audio src={staticFile(`sfx/${s.file}.wav`)} volume={s.vol} /></Sequence>))}
    </AbsoluteFill>
  );
};
void lastFailF;
