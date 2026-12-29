import React from "react";
import { Easing } from "remotion";

/**
 * Illustrated cartoon people for the life film, in the 2D comic look of the format (our own designs):
 * big round skin-toned heads with real faces (eye whites, irises, brows, nose, mouth), hair shapes, clothes,
 * thick dark outlines, flat colour with one soft shade. Kids are chibi (huge heads) and grow into adult proportions.
 * Poses come from a small joint rig (two-bone IK) so arms and legs bend naturally.
 */

export const INK = "#14101c";
type V = [number, number];

// ---------------------------------------------------------------- cast design
type Style = {
  skin: string;
  hair: string;
  hairStyle: "neat" | "messy" | "bun" | "short" | "long" | "crop" | "tuft";
  top: string;
  topDark: string;
  topKind: "hoodie" | "jacket" | "shirt" | "coat" | "track" | "blouse";
  pants: string;
  shoe: string;
  eye: string;
  beard?: boolean;
  glasses?: boolean;
};
export const CAST: Record<string, Style> = {
  you: { skin: "#f0bf94", hair: "#3a2416", hairStyle: "neat", top: "#2f6fe0", topDark: "#1d47a0", topKind: "hoodie", pants: "#2a2f45", shoe: "#f4f4f4", eye: "#5a3a22" },
  twin: { skin: "#f0bf94", hair: "#3a2416", hairStyle: "messy", top: "#8a4fe0", topDark: "#5a2ea8", topKind: "jacket", pants: "#3a3250", shoe: "#ffcf3a", eye: "#5a3a22" },
  mom: { skin: "#f2c4a0", hair: "#7a3a22", hairStyle: "bun", top: "#e8875a", topDark: "#b05a34", topKind: "blouse", pants: "#4a3a5a", shoe: "#3a2a2a", eye: "#4a6a3a" },
  dad: { skin: "#e8b48a", hair: "#2a1a12", hairStyle: "short", top: "#3f8a6a", topDark: "#2a5e48", topKind: "shirt", pants: "#2e3446", shoe: "#2a1e18", eye: "#4a3020", beard: true },
  doc: { skin: "#8a5a3c", hair: "#1a1210", hairStyle: "bun", top: "#f4f6fa", topDark: "#c4ccd8", topKind: "coat", pants: "#3a5a7a", shoe: "#22202a", eye: "#2a1a10", glasses: true },
  coach: { skin: "#c68a5e", hair: "#1e1a1a", hairStyle: "crop", top: "#d84a2a", topDark: "#9a2a16", topKind: "track", pants: "#2a2a3a", shoe: "#f4f4f4", eye: "#2a1a10", beard: true },
  scout: { skin: "#e8c0a0", hair: "#9aa0aa", hairStyle: "short", top: "#3a4458", topDark: "#262e3e", topKind: "jacket", pants: "#22283a", shoe: "#16141c", eye: "#3a4a6a", glasses: true },
  maya: { skin: "#d8a27a", hair: "#16101a", hairStyle: "long", top: "#e85a9a", topDark: "#a83068", topKind: "blouse", pants: "#2a2a4a", shoe: "#f4f4f4", eye: "#3a2010" },
  teacher: { skin: "#a86e48", hair: "#2a1a12", hairStyle: "bun", top: "#e8b83a", topDark: "#a88018", topKind: "blouse", pants: "#3a3a4a", shoe: "#2a1a12", eye: "#2a1a10", glasses: true },
  rival: { skin: "#6e4630", hair: "#120c0a", hairStyle: "crop", top: "#2ec46a", topDark: "#1a8a44", topKind: "track", pants: "#1a2a20", shoe: "#ffcf3a", eye: "#2a1a10" },
  kidA: { skin: "#c8906a", hair: "#2a1a10", hairStyle: "tuft", top: "#ffcf3a", topDark: "#c09010", topKind: "shirt", pants: "#2a3a6a", shoe: "#f4f4f4", eye: "#2a1a10" },
  kidB: { skin: "#f4d0b4", hair: "#d89a3a", hairStyle: "messy", top: "#3ac8b0", topDark: "#1a8a78", topKind: "shirt", pants: "#4a2a3a", shoe: "#f4f4f4", eye: "#3a6a8a" },
};

/** Proportions per age: body scale, head radius (px, before body scale), leg/spine factors. */
const AGE: Record<string, { k: number; head: number; leg: number; spine: number; arm: number; chibi: number }> = {
  toddler: { k: 0.62, head: 84, leg: 0.55, spine: 0.6, arm: 0.6, chibi: 1 },
  kid: { k: 0.8, head: 78, leg: 0.7, spine: 0.72, arm: 0.72, chibi: 1 },
  teen: { k: 1.0, head: 58, leg: 0.92, spine: 0.92, arm: 0.92, chibi: 0.6 },
  young: { k: 1.12, head: 52, leg: 1, spine: 1, arm: 1, chibi: 0.35 },
  adult: { k: 1.12, head: 52, leg: 1, spine: 1, arm: 1, chibi: 0.3 },
  old: { k: 1.06, head: 52, leg: 0.95, spine: 0.95, arm: 0.95, chibi: 0.3 },
};
export const ageK = (age: string) => (AGE[age] ?? AGE.young).k;
/** Height of the top of the head above the feet, in final pixels (standing). */
export const headTop = (age: string) => {
  const a = AGE[age] ?? AGE.young;
  return (124 * a.leg + 92 * a.spine + 14 + a.head * 2) * a.k;
};

// ---------------------------------------------------------------- moods
type Face = { brow: number; mouth: string; eyes: string; sweat?: boolean; tears?: boolean; blush?: boolean };
const MOOD: Record<string, Face> = {
  calm: { brow: 0, mouth: "flat", eyes: "open" },
  happy: { brow: 0.3, mouth: "smile", eyes: "open", blush: true },
  smile: { brow: 0.3, mouth: "smile", eyes: "open" },
  grin: { brow: 0.4, mouth: "grin", eyes: "happy", blush: true },
  smirk: { brow: -0.4, mouth: "smirk", eyes: "lid" },
  sad: { brow: 1, mouth: "frown", eyes: "open" },
  cry: { brow: 1.3, mouth: "wobble", eyes: "shut", tears: true },
  grit: { brow: -1, mouth: "teeth", eyes: "lid", sweat: true },
  focus: { brow: -0.7, mouth: "flat", eyes: "lid" },
  shock: { brow: 1.3, mouth: "o", eyes: "wide", sweat: true },
  angry: { brow: -1.5, mouth: "shout", eyes: "open" },
  tired: { brow: 0.8, mouth: "flat", eyes: "lid", sweat: true },
  sleep: { brow: 0, mouth: "flat", eyes: "shut" },
};

// ---------------------------------------------------------------- joints
type Pose = { hip: V; lean: number; tilt: number; feet: [V, V]; hands: [V, V]; look: number; squash?: number };
const ik = (root: V, target: V, a: number, b: number, bend: V): { mid: V; end: V } => {
  const dx = target[0] - root[0];
  const dy = target[1] - root[1];
  let d = Math.hypot(dx, dy);
  if (d < 1e-3) d = 1e-3;
  const reach = a + b - 0.5;
  const dd = Math.min(d, reach);
  const ux = dx / d, uy = dy / d;
  const end: V = [root[0] + ux * dd, root[1] + uy * dd];
  const cosA = Math.max(-1, Math.min(1, (a * a + dd * dd - b * b) / (2 * a * dd)));
  const sinA = Math.sqrt(1 - cosA * cosA);
  const c1: V = [ux * cosA - uy * sinA, ux * sinA + uy * cosA];
  const c2: V = [ux * cosA + uy * sinA, -ux * sinA + uy * cosA];
  const pick = c1[0] * bend[0] + c1[1] * bend[1] >= c2[0] * bend[0] + c2[1] * bend[1] ? c1 : c2;
  return { mid: [root[0] + pick[0] * a, root[1] + pick[1] * a], end };
};

/** Poses in "adult units" (leg 124, spine 92), feet on y = 0, facing f. Scaled per age afterwards. */
export const poseOf = (act: string, f: number, t: number, seed: number): Pose => {
  const br = Math.sin(t * 0.08 + seed) * 2;
  const base: Pose = { hip: [0, -122 + br * 0.4], lean: 0.02, tilt: 0, feet: [[-14 * f, 0], [16 * f, 0]], hands: [[-30 * f, -62 + br], [30 * f, -60 + br]], look: 0.3 };
  const s = (sp: number) => Math.sin(t * sp + seed);
  switch (act) {
    case "walk": {
      const w = s(0.2);
      return { ...base, hip: [0, -120 - Math.abs(Math.cos(t * 0.2 + seed)) * 4], lean: 0.06, feet: [[-f * 30 * w, -Math.max(0, w) * 12], [f * 30 * w, -Math.max(0, -w) * 12]], hands: [[f * 26 * w, -58], [-f * 26 * w, -58]] };
    }
    case "run": {
      const w = s(0.42);
      const c = Math.cos(t * 0.42 + seed);
      return { ...base, hip: [0, -116 - Math.abs(c) * 12], lean: 0.34, feet: [[-f * 54 * w + f * 10, -Math.max(0, w) * 40], [f * 54 * w + f * 10, -Math.max(0, -w) * 40]], hands: [[f * (44 * w + 34), -90 - w * 18], [f * (-44 * w + 34), -90 + w * 18]] };
    }
    case "crouch":
      return { ...base, hip: [-f * 12, -86], lean: 1.15, feet: [[-f * 70, 0], [f * 30, 0]], hands: [[f * 84, 0], [f * 96, 0]], look: 0.6 };
    case "sit":
      return { ...base, hip: [0, -70 + br * 0.3], feet: [[f * 40, 0], [f * 62, 0]], hands: [[f * 40, -78], [f * 56, -76]] };
    case "kneel":
      return { ...base, hip: [0, -74], lean: 0.12, feet: [[-f * 46, 0], [f * 40, 0]], hands: [[f * 50, -96], [f * 70, -92]] };
    case "fall": {
      const k = (Math.sin(t * 0.16 + seed) + 1) / 2;
      return { ...base, hip: [0, -122 + 80 * k], lean: -0.2 - 0.9 * k, feet: [[-f * 22, 0], [f * (22 + 46 * k), -34 * k]], hands: [[-f * 60, -120 + 50 * k], [f * 60, -130 + 50 * k]], squash: 1 - 0.06 * k };
    }
    case "cheer": {
      const j = Math.abs(Math.sin(t * 0.22 + seed)) * 18;
      return { ...base, hip: [0, -124 - j], feet: [[-18 * f, -j], [20 * f, -j]], hands: [[-f * 54, -252 - j], [f * 54, -256 - j]] };
    }
    case "slump":
      return { ...base, hip: [0, -116], lean: 0.36, tilt: 0.35, hands: [[-f * 10, -40], [f * 16, -38]], look: 0.9 };
    case "point":
      return { ...base, hands: [[-30 * f, -62 + br], [f * 118, -178]] };
    case "shock":
      return { ...base, lean: -0.08, hands: [[-f * 40, -200], [f * 44, -204]] };
    case "angry": {
      const sh = Math.sin(t * 1.3) * 3;
      return { ...base, hip: [sh, -120], lean: 0.16, hands: [[-f * 40 + sh, -90], [f * 46 + sh, -92]] };
    }
    case "climb": {
      const w = s(0.25);
      return { ...base, hip: [0, -170 - w * 10], feet: [[-f * 10, -46 + w * 20], [f * 24, -70 - w * 20]], hands: [[f * 12, -300 + w * 20], [f * 34, -320 - w * 20]] };
    }
    case "lift": {
      const up = (Math.sin(t * 0.15 + seed) + 1) / 2;
      return { ...base, feet: [[-32 * f, 0], [34 * f, 0]], hands: [[-f * 50, -190 - up * 70], [f * 50, -190 - up * 70]] };
    }
    case "hug":
      return { ...base, lean: 0.14, hands: [[f * 70, -150], [f * 86, -140]] };
    case "dive":
      return { ...base, hip: [f * 12, -112], lean: 0.95, feet: [[-f * 80, -12], [f * 34, 0]], hands: [[-f * 70, -110], [-f * 50, -130]], look: 1 };
    default:
      return base;
  }
};

// ---------------------------------------------------------------- drawing helpers
const Limb: React.FC<{ pts: V[]; w: number; color: string; dark?: string }> = ({ pts, w, color }) => {
  const d = `M ${pts.map((p) => `${p[0].toFixed(1)} ${p[1].toFixed(1)}`).join(" L ")}`;
  return (
    <>
      <path d={d} stroke={INK} strokeWidth={w + 11} fill="none" strokeLinecap="round" strokeLinejoin="round" />
      <path d={d} stroke={color} strokeWidth={w} fill="none" strokeLinecap="round" strokeLinejoin="round" />
    </>
  );
};

const shade = (hex: string, k: number) => {
  const n = parseInt(hex.slice(1), 16);
  const r = Math.max(0, Math.min(255, Math.round(((n >> 16) & 255) * k)));
  const g = Math.max(0, Math.min(255, Math.round(((n >> 8) & 255) * k)));
  const b = Math.max(0, Math.min(255, Math.round((n & 255) * k)));
  return `#${((r << 16) | (g << 8) | b).toString(16).padStart(6, "0")}`;
};

/** Head at (0,0), radius R, facing f. 3/4 view: features shifted toward f. */
export const Head: React.FC<{ st: Style; R: number; f: number; face: Face; chibi: number; t: number; old?: boolean; band?: boolean; look?: number; seed?: number; talk?: number }> = ({ st, R, f, face, chibi, t, old, band, look = 0.3, seed = 0, talk = 0 }) => {
  const hair = old ? "#d8d8e0" : st.hair;
  const fx = f * R * 0.16; // face shift
  const eyeY = R * 0.12;
  const eyeGap = R * (0.36 + chibi * 0.04);
  const ew = R * (0.15 + chibi * 0.07);
  const eh = R * (0.19 + chibi * 0.09);
  // eased blink, a different rhythm per person
  const cyc = 84 + Math.floor(Math.abs(Math.sin(seed * 12.9898) * 43758.5453) % 60);
  const ph = (t + Math.floor(seed * 53)) % cyc;
  const lid = ph < 8 ? Math.sin((Math.PI * ph) / 8) : 0;
  const openEyes = face.eyes === "open" || face.eyes === "wide" || face.eyes === "lid";
  const eyes = lid > 0.82 && openEyes ? "shut" : face.eyes;
  const lx = look * f * ew * 0.35;
  const eyeEls = [-1, 1].map((side) => {
    const ex = fx + side * eyeGap;
    const k = `e${side}`;
    if (eyes === "shut" || eyes === "happy") {
      const up = eyes === "happy" ? -1 : 1;
      return <path key={k} d={`M ${ex - ew} ${eyeY} Q ${ex} ${eyeY + up * eh * 0.7} ${ex + ew} ${eyeY}`} stroke={INK} strokeWidth={R * 0.07} fill="none" strokeLinecap="round" />;
    }
    const wide = eyes === "wide" ? 1.18 : 1;
    return (
      <g key={k}>
        <ellipse cx={ex} cy={eyeY} rx={ew * wide} ry={eh * wide} fill="#fffdf6" stroke={INK} strokeWidth={R * 0.05} />
        <circle cx={ex + lx} cy={eyeY + eh * 0.08} r={ew * (eyes === "wide" ? 0.5 : 0.72)} fill={st.eye} />
        <circle cx={ex + lx} cy={eyeY + eh * 0.08} r={ew * (eyes === "wide" ? 0.26 : 0.4)} fill={INK} />
        <circle cx={ex + lx - ew * 0.25} cy={eyeY - eh * 0.25} r={ew * 0.22} fill="#fff" />
        {lid > 0.05 && lid <= 0.82 && openEyes && (
          <g>
            <path d={`M ${ex - ew * 1.2} ${eyeY - eh * 1.25} L ${ex + ew * 1.2} ${eyeY - eh * 1.25} L ${ex + ew * 1.2} ${eyeY - eh + eh * 2.1 * lid} L ${ex - ew * 1.2} ${eyeY - eh + eh * 2.1 * lid} Z`} fill={st.skin} />
            <path d={`M ${ex - ew * 1.05} ${eyeY - eh + eh * 2.1 * lid} L ${ex + ew * 1.05} ${eyeY - eh + eh * 2.1 * lid}`} stroke={INK} strokeWidth={R * 0.06} strokeLinecap="round" />
          </g>
        )}
        {eyes === "lid" && <path d={`M ${ex - ew * 1.15} ${eyeY - eh * 1.15} L ${ex + ew * 1.15} ${eyeY - eh * 1.15} L ${ex + ew * 1.15} ${eyeY - eh * 0.15} Q ${ex} ${eyeY - eh * 0.35} ${ex - ew * 1.15} ${eyeY - eh * 0.15} Z`} fill={st.skin} stroke="none" />}
        {eyes === "lid" && <path d={`M ${ex - ew * 1.05} ${eyeY - eh * 0.15} Q ${ex} ${eyeY - eh * 0.35} ${ex + ew * 1.05} ${eyeY - eh * 0.15}`} stroke={INK} strokeWidth={R * 0.06} fill="none" strokeLinecap="round" />}
      </g>
    );
  });
  const by = eyeY - eh - R * 0.12;
  const brows = [-1, 1].map((side) => {
    const ex = fx + side * eyeGap;
    const inner = ex - side * ew * 0.9;
    const outer = ex + side * ew * 1.1;
    return <path key={`b${side}`} d={`M ${outer} ${by + face.brow * R * 0.03} L ${inner} ${by - face.brow * R * 0.08}`} stroke={old ? "#bbb" : hair} strokeWidth={R * 0.1} strokeLinecap="round" />;
  });
  const mx = fx + f * R * 0.04;
  const my = R * 0.58;
  const mw = R * 0.2;
  let mouth: React.ReactNode;
  switch (face.mouth) {
    case "smile": mouth = <path d={`M ${mx - mw} ${my - 2} Q ${mx} ${my + mw * 0.8} ${mx + mw} ${my - 2}`} stroke={INK} strokeWidth={R * 0.06} fill="none" strokeLinecap="round" />; break;
    case "grin": mouth = <path d={`M ${mx - mw * 1.2} ${my - 4} Q ${mx} ${my + mw * 1.5} ${mx + mw * 1.2} ${my - 4} Z`} fill="#7a2a2a" stroke={INK} strokeWidth={R * 0.05} strokeLinejoin="round" />; break;
    case "smirk": mouth = <path d={`M ${mx - mw} ${my + 2} Q ${mx + mw * 0.2} ${my + 5} ${mx + f * mw * 1.1} ${my - 6}`} stroke={INK} strokeWidth={R * 0.06} fill="none" strokeLinecap="round" />; break;
    case "frown": mouth = <path d={`M ${mx - mw} ${my + 5} Q ${mx} ${my - mw * 0.5} ${mx + mw} ${my + 5}`} stroke={INK} strokeWidth={R * 0.06} fill="none" strokeLinecap="round" />; break;
    case "wobble": mouth = <path d={`M ${mx - mw} ${my + 4} q ${mw * 0.5} -6 ${mw} 0 q ${mw * 0.5} 6 ${mw} 0`} stroke={INK} strokeWidth={R * 0.06} fill="none" strokeLinecap="round" />; break;
    case "teeth": mouth = <g><rect x={mx - mw} y={my - mw * 0.35} width={mw * 2} height={mw * 0.8} rx={4} fill="#fffdf6" stroke={INK} strokeWidth={R * 0.05} /><path d={`M ${mx - mw} ${my + mw * 0.05} L ${mx + mw} ${my + mw * 0.05}`} stroke={INK} strokeWidth={R * 0.03} /></g>; break;
    case "o": mouth = <ellipse cx={mx} cy={my + 3} rx={mw * 0.5} ry={mw * 0.7} fill="#7a2a2a" stroke={INK} strokeWidth={R * 0.05} />; break;
    case "shout": mouth = <path d={`M ${mx - mw} ${my - 6} L ${mx + mw} ${my - 6} Q ${mx + mw * 0.7} ${my + mw * 1.2} ${mx} ${my + mw * 1.2} Q ${mx - mw * 0.7} ${my + mw * 1.2} ${mx - mw} ${my - 6} Z`} fill="#7a2a2a" stroke={INK} strokeWidth={R * 0.05} />; break;
    default: mouth = <path d={`M ${mx - mw * 0.8} ${my} L ${mx + mw * 0.8} ${my}`} stroke={INK} strokeWidth={R * 0.06} strokeLinecap="round" />;
  }
  // lip-sync: the mouth opens with the voice's loudness
  if (talk > 0.07) {
    const o = Math.min(1, talk);
    const happy = face.mouth === "smile" || face.mouth === "grin";
    mouth = happy
      ? <path d={`M ${mx - mw * 1.1} ${my - 3} Q ${mx} ${my - 1} ${mx + mw * 1.1} ${my - 3} Q ${mx + mw * 0.8} ${my + mw * (0.4 + 1.1 * o)} ${mx} ${my + mw * (0.45 + 1.1 * o)} Q ${mx - mw * 0.8} ${my + mw * (0.4 + 1.1 * o)} ${mx - mw * 1.1} ${my - 3} Z`} fill="#6a2028" stroke={INK} strokeWidth={R * 0.05} strokeLinejoin="round" />
      : <g>
          <ellipse cx={mx} cy={my + mw * 0.35 * o} rx={mw * (0.62 + 0.25 * o)} ry={mw * (0.16 + 0.7 * o)} fill="#6a2028" stroke={INK} strokeWidth={R * 0.05} />
          {o > 0.45 && <ellipse cx={mx} cy={my + mw * (0.35 * o + 0.4 * o)} rx={mw * 0.4} ry={mw * 0.22 * o} fill="#d86a78" />}
        </g>;
  }
  // hair: back part (behind head) and cap (on top)
  const back =
    st.hairStyle === "long" ? <path d={`M ${-R * 1.0} ${-R * 0.2} Q ${-R * 1.25} ${R * 1.2} ${-R * 0.7} ${R * 1.6} L ${R * 0.7} ${R * 1.6} Q ${R * 1.25} ${R * 1.2} ${R * 1.0} ${-R * 0.2} Z`} fill={hair} stroke={INK} strokeWidth={R * 0.07} strokeLinejoin="round" /> :
    st.hairStyle === "bun" ? <circle cx={-f * R * 0.55} cy={-R * 0.95} r={R * 0.38} fill={hair} stroke={INK} strokeWidth={R * 0.07} /> : null;
  const capTop = -R * 1.08;
  let cap: React.ReactNode;
  const sw = R * 0.07;
  switch (st.hairStyle) {
    case "messy": {
      const tufts = Array.from({ length: 7 }, (_, i) => {
        const a = Math.PI * (1.05 + (i / 6) * 0.9);
        const r2 = R * (1.28 + (i % 2) * 0.14);
        return `${(Math.cos(a) * r2 + f * R * 0.08).toFixed(1)} ${(Math.sin(a) * r2 - R * 0.02).toFixed(1)} ${(Math.cos(a + 0.12) * R * 0.95).toFixed(1)} ${(Math.sin(a + 0.12) * R * 0.95).toFixed(1)}`;
      });
      cap = <path d={`M ${-R * 1.02} ${R * 0.05} L ${tufts.map((p) => p.split(" ").slice(0, 2).join(" ") + " L " + p.split(" ").slice(2).join(" ")).join(" L ")} L ${R * 1.02} ${R * 0.05} Q ${R * 0.9} ${-R * 0.35} ${f * R * 0.3} ${-R * 0.42} Q ${-R * 0.5} ${-R * 0.3} ${-R * 1.02} ${R * 0.05} Z`} fill={hair} stroke={INK} strokeWidth={sw} strokeLinejoin="round" />;
      break;
    }
    case "tuft":
      cap = (
        <g>
          <path d={`M ${-R * 1.0} ${-R * 0.05} Q ${-R * 0.9} ${capTop} 0 ${capTop} Q ${R * 0.9} ${capTop} ${R * 1.0} ${-R * 0.05} Q ${R * 0.4} ${-R * 0.5} ${-R * 1.0} ${-R * 0.05} Z`} fill={hair} stroke={INK} strokeWidth={sw} strokeLinejoin="round" />
          <path d={`M 0 ${capTop + 4} q ${f * R * 0.3} ${-R * 0.45} ${f * R * 0.5} ${-R * 0.2}`} stroke={INK} strokeWidth={sw * 1.1} fill="none" strokeLinecap="round" />
        </g>
      );
      break;
    case "crop":
      cap = <path d={`M ${-R * 0.98} ${-R * 0.15} Q ${-R * 0.9} ${-R * 1.02} 0 ${-R * 1.04} Q ${R * 0.9} ${-R * 1.02} ${R * 0.98} ${-R * 0.15} Q ${R * 0.5} ${-R * 0.62} ${-R * 0.98} ${-R * 0.15} Z`} fill={hair} stroke={INK} strokeWidth={sw} strokeLinejoin="round" />;
      break;
    case "short":
      cap = old && st.hair !== "#9aa0aa"
        ? <path d={`M ${-R * 1.0} ${R * 0.1} Q ${-R * 1.02} ${-R * 0.6} ${-R * 0.6} ${-R * 0.7} M ${R * 1.0} ${R * 0.1} Q ${R * 1.02} ${-R * 0.6} ${R * 0.6} ${-R * 0.7}`} stroke={hair} strokeWidth={R * 0.22} fill="none" strokeLinecap="round" />
        : <path d={`M ${-R * 1.02} ${R * 0.05} Q ${-R * 1.05} ${-R * 1.12} ${f * R * 0.1} ${-R * 1.1} Q ${R * 1.05} ${-R * 1.1} ${R * 1.02} ${R * 0.05} Q ${R * 0.85} ${-R * 0.45} ${-f * R * 0.2} ${-R * 0.5} Q ${-R * 0.8} ${-R * 0.42} ${-R * 1.02} ${R * 0.05} Z`} fill={hair} stroke={INK} strokeWidth={sw} strokeLinejoin="round" />;
      break;
    case "bun":
    case "long":
      cap = <path d={`M ${-R * 1.04} ${R * 0.25} Q ${-R * 1.1} ${-R * 1.15} ${f * R * 0.15} ${-R * 1.1} Q ${R * 1.1} ${-R * 1.1} ${R * 1.04} ${R * 0.25} Q ${R * 0.95} ${-R * 0.4} ${f * R * 0.45} ${-R * 0.55} Q ${-f * R * 0.2} ${-R * 0.35} ${-R * 1.04} ${R * 0.25} Z`} fill={hair} stroke={INK} strokeWidth={sw} strokeLinejoin="round" />;
      break;
    default: // neat side part, sweeping toward the face
      cap = <path d={`M ${-R * 1.03} ${R * 0.1} Q ${-R * 1.08} ${-R * 1.14} ${-f * R * 0.05} ${-R * 1.12} Q ${R * 1.08} ${-R * 1.1} ${R * 1.03} ${R * 0.0} Q ${f * R * 0.85} ${-R * 0.25} ${f * R * 0.55} ${-R * 0.62} Q ${-f * R * 0.1} ${-R * 0.35} ${-f * R * 0.45} ${-R * 0.5} Q ${-R * 0.8} ${-R * 0.35} ${-R * 1.03} ${R * 0.1} Z`} fill={hair} stroke={INK} strokeWidth={sw} strokeLinejoin="round" />;
  }
  const sweatOn = face.sweat && (t % 90) < 70;
  return (
    <g>
      {back}
      {/* ear */}
      <ellipse cx={-f * R * 0.92} cy={R * 0.15} rx={R * 0.2} ry={R * 0.26} fill={st.skin} stroke={INK} strokeWidth={R * 0.07} />
      {/* head + one soft shade */}
      <ellipse cx={0} cy={0} rx={R} ry={R * (1.02 - chibi * 0.04)} fill={st.skin} stroke={INK} strokeWidth={R * 0.075} />
      <path d={`M ${-f * R * 0.95} ${R * 0.1} Q ${-f * R * 0.8} ${R * 0.85} ${-f * R * 0.05} ${R * 0.98} Q ${-f * R * 0.62} ${R * 0.55} ${-f * R * 0.95} ${R * 0.1} Z`} fill={shade(st.skin, 0.86)} />
      {st.beard && <path d={`M ${-R * 0.75} ${R * 0.35} Q ${fx} ${R * 1.25} ${R * 0.75} ${R * 0.35} Q ${fx} ${R * 0.85} ${-R * 0.75} ${R * 0.35} Z`} fill={shade(st.hair, 1.4)} opacity={0.55} />}
      {old && [0, 1].map((i) => <path key={i} d={`M ${fx - R * 0.35} ${-R * (0.45 + i * 0.12)} q ${R * 0.35} -6 ${R * 0.7} 0`} stroke={shade(st.skin, 0.7)} strokeWidth={R * 0.035} fill="none" />)}
      {(face.blush || chibi > 0.9) && [-1, 1].map((s) => <ellipse key={s} cx={fx + s * eyeGap * 1.15} cy={R * 0.46} rx={R * 0.15} ry={R * 0.08} fill="#ff7a8a" opacity={0.45} />)}
      {eyeEls}
      {st.glasses && [-1, 1].map((s) => <circle key={s} cx={fx + s * eyeGap} cy={eyeY} r={ew * 1.55} fill="none" stroke={INK} strokeWidth={R * 0.05} />)}
      {brows}
      <path d={`M ${fx + f * R * 0.1} ${R * 0.26} q ${f * R * 0.14} ${R * 0.1} 0 ${R * 0.16}`} stroke={shade(st.skin, 0.6)} strokeWidth={R * 0.05} fill="none" strokeLinecap="round" />
      {mouth}
      {cap}
      {band && (
        <g>
          <path d={`M ${-R * 1.02} ${-R * 0.42} Q 0 ${-R * 0.62} ${R * 1.02} ${-R * 0.42}`} stroke={INK} strokeWidth={R * 0.3} fill="none" strokeLinecap="round" />
          <path d={`M ${-R * 1.0} ${-R * 0.42} Q 0 ${-R * 0.62} ${R * 1.0} ${-R * 0.42}`} stroke="#eaf6ff" strokeWidth={R * 0.18} fill="none" strokeLinecap="round" />
          {[[INK, R * 0.2], ["#eaf6ff", R * 0.09]].map(([c, w], i) => {
            const s1 = Math.sin(t * 0.23) * 5 + Math.sin(t * 0.61) * 2, s2 = Math.sin(t * 0.23 - 0.9) * 8 + Math.sin(t * 0.61 - 1.2) * 3; // the tail lags behind its root
            return <path key={i} d={`M ${-f * R * 0.98} ${-R * 0.42} q ${-f * R * 0.4} ${R * 0.1 + s1} ${-f * R * 0.78} ${R * 0.06 + s2}`} stroke={c as string} strokeWidth={w as number} fill="none" strokeLinecap="round" />;
          })}
        </g>
      )}
      {sweatOn && <path transform={`translate(${f * R * 0.95} ${-R * 0.3})`} d={`M 0 0 q ${R * 0.12} ${R * 0.2} 0 ${R * 0.28} q ${-R * 0.12} ${-R * 0.08} 0 ${-R * 0.28} Z`} fill="#9ad8ff" stroke={INK} strokeWidth={R * 0.04} />}
      {face.tears && [-1, 1].map((s) => <path key={s} d={`M ${fx + s * eyeGap} ${eyeY + eh * 0.6} q ${s * 4} ${R * 0.25 + (t % 24)} ${s * 2} ${R * 0.45 + (t % 24)}`} stroke="#8fd3ff" strokeWidth={R * 0.08} fill="none" strokeLinecap="round" opacity={0.85} />)}
    </g>
  );
};

// ---------------------------------------------------------------- a full person
export type FolkProps = { who: string; age: string; act: string; x: number; y: number; f: number; mood: string; t: number; seed: number; athletic?: boolean; number?: string; talk?: number };

export const Folk: React.FC<FolkProps> = ({ who, age, act, x, y, f, mood, t, seed, athletic, number, talk = 0 }) => {
  const st = CAST[who] ?? CAST.you;
  const A = AGE[age] ?? AGE.young;
  const face = MOOD[mood] ?? MOOD.calm;
  const lying = act === "lie" || act === "sleep";
  const p = poseOf(lying ? "stand" : act, f, t, seed);
  if (age === "old" && !lying) p.lean += 0.12;
  // follow-through: hands and head trail the body by a few frames
  const p2 = poseOf(lying ? "stand" : act, f, t - 3, seed);
  const mixH = (i: number): V => [p.hands[i][0] * 0.62 + p2.hands[i][0] * 0.38, p.hands[i][1] * 0.62 + p2.hands[i][1] * 0.38];
  p.hands = [mixH(0), mixH(1)];
  const headLag = (p2.hip[1] - p.hip[1]) * 0.5;
  // idle life: weight shift and a slow head drift; a nod while speaking
  if (!lying && ["stand", "point", "shock", "hug", "angry", "slump", "calm", "cry"].includes(act)) {
    p.hip = [p.hip[0] + Math.sin(t * 0.026 + seed) * 3, p.hip[1]];
    p.tilt += Math.sin(t * 0.019 + seed * 2) * 0.035;
  }
  p.tilt += talk * 0.06 * Math.sin(t * 0.42);
  // scale the adult-unit pose to this age's limb lengths
  const LEG = 62 * A.leg, SP = 92 * A.spine, UA = 52 * A.arm, FA = 50 * A.arm;
  const hip: V = [p.hip[0], p.hip[1] * (A.leg * 0.95 + 0.05)];
  const sx = Math.sin(p.lean) * f, cy = Math.cos(p.lean);
  const neck: V = [hip[0] + sx * SP, hip[1] - cy * SP];
  const ht = p.lean + p.tilt;
  const R = A.head;
  const head: V = [neck[0] + Math.sin(ht) * f * (R * 0.9 + 8), neck[1] - Math.cos(ht) * (R * 0.9 + 8) + headLag];
  const shoulder: V = [neck[0] - sx * 10, neck[1] + cy * 10];
  const scaleHand = (h: V): V => [h[0] * A.arm, h[1] * (A.leg * 0.5 + A.spine * 0.5)];
  const scaleFoot = (h: V): V => [h[0] * A.leg, h[1] * A.leg];
  const legs = p.feet.map((ft) => ik(hip, scaleFoot(ft), LEG, LEG, [f, 0.1]));
  const arms = p.hands.map((h) => ik(shoulder, scaleHand(h), UA, FA, [-f * 0.5, 0.9]));
  const shoW = 40 * A.spine + 8, hipW = 31 * A.spine + 6;
  const perp: V = [cy, sx]; // perpendicular to the spine (screen right when upright)
  const torso = `M ${shoulder[0] - perp[0] * shoW} ${shoulder[1] - perp[1] * shoW - 4}
    Q ${shoulder[0]} ${shoulder[1] - 14} ${shoulder[0] + perp[0] * shoW} ${shoulder[1] + perp[1] * shoW - 4}
    L ${hip[0] + perp[0] * hipW} ${hip[1] + perp[1] * hipW + 10}
    Q ${hip[0]} ${hip[1] + 16} ${hip[0] - perp[0] * hipW} ${hip[1] - perp[1] * hipW + 10} Z`;
  const top = athletic ? (who === "twin" ? "#8a4fe0" : who === "you" ? "#2f6fe0" : st.top) : st.top;
  const topDark = shade(top, 0.72);
  const sleeve = athletic ? st.skin : top;
  const pants = athletic ? "#1c1c28" : st.pants;
  const legW = 30 * A.leg + 4, armW = 23 * A.arm + 4;
  const [lb, lf] = legs;
  const [ab, af] = arms;
  const shoe = (lg: { end: V }, front: boolean) => (
    <ellipse cx={lg.end[0] + f * 10} cy={lg.end[1] - 4} rx={20 * A.leg + 6} ry={11 * A.leg + 3} fill={front ? st.shoe : shade(st.shoe, 0.8)} stroke={INK} strokeWidth={6} />
  );
  const hand = (a: { end: V }) => <circle cx={a.end[0]} cy={a.end[1]} r={armW * 0.62} fill={st.skin} stroke={INK} strokeWidth={6} />;
  const sq = p.squash ?? 1;
  const k = A.k;
  const tr = lying
    ? `translate(${x} ${y}) rotate(${-90 * f}) scale(${k})`
    : `translate(${x} ${y}) scale(${k * (1 + (1 - sq) * 0.6)} ${k * sq})`;
  return (
    <g transform={tr}>
      {/* ground shadow */}
      {!lying && <ellipse cx={0} cy={4} rx={70 * A.leg + 20} ry={12} fill="#000" opacity={0.3} />}
      {/* back arm + back leg */}
      <Limb pts={[shoulder, ab.mid, ab.end]} w={armW} color={shade(sleeve, 0.8)} />
      {hand(ab)}
      <Limb pts={[hip, lb.mid, lb.end]} w={legW} color={shade(pants, 0.8)} />
      {shoe(lb, false)}
      <Limb pts={[hip, lf.mid, lf.end]} w={legW} color={pants} />
      {shoe(lf, true)}
      {/* neck + torso */}
      <Limb pts={[shoulder, neck]} w={16 * A.spine + 4} color={st.skin} />
      <path d={torso} fill={top} stroke={INK} strokeWidth={7} strokeLinejoin="round" />
      <path d={`M ${hip[0] - perp[0] * hipW * 0.9} ${hip[1] - perp[1] * hipW * 0.9 + 8} Q ${shoulder[0] - perp[0] * shoW * 0.5} ${(shoulder[1] + hip[1]) / 2} ${shoulder[0] - perp[0] * shoW * 0.95} ${shoulder[1] - perp[1] * shoW * 0.95}`} stroke={topDark} strokeWidth={14 * A.spine} fill="none" opacity={0.7} strokeLinecap="round" />
      {!athletic && st.topKind === "hoodie" && (
        <g>
          <path d={`M ${neck[0] - perp[0] * 22} ${neck[1] + 12} Q ${neck[0] - f * 26} ${neck[1] - 4} ${neck[0] + perp[0] * 22} ${neck[1] + 12}`} stroke={topDark} strokeWidth={12} fill="none" strokeLinecap="round" />
          <path d={`M ${neck[0] - 6} ${neck[1] + 16} l -2 ${26 * A.spine} M ${neck[0] + 8} ${neck[1] + 16} l 2 ${26 * A.spine}`} stroke="#eaf6ff" strokeWidth={4} strokeLinecap="round" />
          <path d={`M ${hip[0] - 20} ${hip[1] - 28 * A.spine} L ${hip[0] + 20} ${hip[1] - 28 * A.spine}`} stroke={topDark} strokeWidth={5} strokeLinecap="round" />
        </g>
      )}
      {!athletic && st.topKind === "jacket" && (
        <g>
          <path d={`M ${neck[0]} ${neck[1] + 12} L ${hip[0] + sx * 4} ${hip[1] + 10}`} stroke={INK} strokeWidth={4} />
          <path d={`M ${neck[0] - 4} ${neck[1] + 10} L ${neck[0] + 10} ${neck[1] + 44 * A.spine} L ${neck[0] + 22} ${neck[1] + 10} Z`} fill="#f4f0ff" stroke={INK} strokeWidth={4} />
        </g>
      )}
      {!athletic && st.topKind === "coat" && <path d={`M ${neck[0] - 10} ${neck[1] + 10} L ${neck[0]} ${neck[1] + 40} L ${neck[0] + 12} ${neck[1] + 10}`} fill="#7ab0e0" stroke={INK} strokeWidth={4} />}
      {!athletic && st.topKind === "track" && <path d={`M ${shoulder[0] - perp[0] * shoW * 0.7} ${shoulder[1]} L ${hip[0] - perp[0] * hipW * 0.7} ${hip[1] + 8} M ${shoulder[0] + perp[0] * shoW * 0.7} ${shoulder[1]} L ${hip[0] + perp[0] * hipW * 0.7} ${hip[1] + 8}`} stroke="#fff" strokeWidth={5} opacity={0.8} />}
      {athletic && number && (
        <g transform={`translate(${(shoulder[0] + hip[0]) / 2} ${(shoulder[1] + hip[1]) / 2}) rotate(${(p.lean * f * 180) / Math.PI})`}>
          <rect x={-22} y={-20} width={44} height={36} rx={4} fill="#fffdf6" stroke={INK} strokeWidth={4} />
          <text x={0} y={11} textAnchor="middle" fontFamily="Bangers" fontSize={30} fill={INK}>{number}</text>
        </g>
      )}
      {/* head */}
      <g transform={`translate(${head[0]} ${head[1]}) rotate(${(p.tilt * f * 180) / Math.PI * 0.6})`}>
        <Head st={st} R={R} f={f} face={face} chibi={A.chibi} t={t} old={age === "old"} band={who === "you" && age !== "toddler"} look={p.look} seed={seed} talk={talk} />
      </g>
      {/* front arm on top */}
      <Limb pts={[shoulder, af.mid, af.end]} w={armW} color={sleeve} />
      {hand(af)}
      {age === "old" && !lying && ["stand", "walk", "sit"].includes(act) && <path d={`M ${af.end[0]} ${af.end[1]} L ${af.end[0] + f * 8} 0`} stroke="#6a4020" strokeWidth={9} strokeLinecap="round" />}
      {who === "coach" && <circle cx={neck[0] + f * 6} cy={neck[1] + 40} r={8} fill="#d8dce8" stroke={INK} strokeWidth={3} />}
    </g>
  );
};

/** A baby: big head peeking out of a blanket bundle. */
export const BabyFolk: React.FC<{ who: string; x: number; y: number; k: number; t: number; cry: boolean }> = ({ who, x, y, k, t, cry }) => {
  const st = CAST[who] ?? CAST.you;
  const wob = Math.sin(t * (cry ? 0.6 : 0.08)) * (cry ? 3 : 1.5);
  const face: Face = cry ? { brow: 1.5, mouth: "wobble", eyes: "wide", tears: true, blush: true } : { brow: 0.2, mouth: "smile", eyes: "shut", blush: true };
  return (
    <g transform={`translate(${x} ${y}) scale(${k}) rotate(${wob})`}>
      <path d="M -60 -4 Q -66 70 0 80 Q 66 70 60 -4 Q 0 -24 -60 -4 Z" fill={who === "twin" ? "#d8c8f4" : "#c8dcf8"} stroke={INK} strokeWidth={7} strokeLinejoin="round" />
      <path d="M -52 18 Q 0 36 52 18" stroke={INK} strokeOpacity={0.25} strokeWidth={5} fill="none" />
      <g transform="translate(0 -30)">
        <Head st={{ ...st, hairStyle: "tuft" }} R={46} f={1} face={face} chibi={1} t={t} />
      </g>
    </g>
  );
};

export const easeIO = (v: number) => Easing.inOut(Easing.cubic)(Math.max(0, Math.min(1, v)));
