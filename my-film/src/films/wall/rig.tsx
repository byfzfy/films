import React from "react";

// Stickman rig: hip-rooted, two-bone IK legs (knees bend forward, feet stay planted where the
// pose puts them) and two-bone IK arms. Thick ink outline under a coloured core, gradient head.

export type Vec = [number, number];
export type Mouth = "smile" | "grin" | "flat" | "o" | "frown" | "grit" | "smirk" | "shout";
export type Eyes = "dot" | "wide" | "closed" | "heart" | "x" | "focus";
export type Expr = { brow: number; mouth: Mouth; eyes: Eyes };
export type Pose = {
  hip: Vec;
  face: 1 | -1;
  lean: number; // spine angle from vertical, + = toward facing direction
  tilt?: number; // extra head tilt
  feet: [Vec, Vec]; // [back, front] world targets
  hands: [Vec, Vec]; // [back, front] world targets
  expr: Expr;
  look?: Vec; // pupil offset, -1..1
  squash?: number; // 1 = none, <1 squash, >1 stretch
};

export const DIM = { thigh: 60, shin: 60, spine: 80, neck: 36, head: 31, upper: 50, fore: 48 };
export const STAND_H = 112; // hip height above the feet when standing relaxed

export type CharId =
  | "mot" | "obs" | "mad" | "dis" | "ego" | "tal" | "fear" | "cou" | "ins" | "ovr"
  | "mom" | "dad" | "doc" | "coach" | "scout" | "maya" | "teacher" | "rival" | "kidA" | "kidB";
export const CHARS: Record<CharId, { name: string; main: string; light: string; dark: string; glow: string }> = {
  mom: { name: "MOM", main: "#FFA36C", light: "#ffe0c8", dark: "#b85a26", glow: "#ffa36c" },
  dad: { name: "DAD", main: "#C9A26B", light: "#f2e0c0", dark: "#7a5a2e", glow: "#c9a26b" },
  doc: { name: "DOCTOR", main: "#9EE7F0", light: "#e4fbff", dark: "#3f97a3", glow: "#9ee7f0" },
  coach: { name: "COACH", main: "#FF6B3D", light: "#ffc4ae", dark: "#a8341a", glow: "#ff6b3d" },
  scout: { name: "SCOUT", main: "#9AA4B8", light: "#e2e6ee", dark: "#565f72", glow: "#9aa4b8" },
  maya: { name: "MAYA", main: "#FF6FB5", light: "#ffd0e8", dark: "#b02a6e", glow: "#ff6fb5" },
  teacher: { name: "TEACHER", main: "#F2C14E", light: "#fff0c0", dark: "#a07818", glow: "#f2c14e" },
  rival: { name: "RIVAL", main: "#4ADE80", light: "#c8ffd8", dark: "#14883a", glow: "#4ade80" },
  kidA: { name: "KID", main: "#FFD84A", light: "#fff4b8", dark: "#a88a10", glow: "#ffd84a" },
  kidB: { name: "KID", main: "#7FE0CB", light: "#dafff6", dark: "#2f8a78", glow: "#7fe0cb" },
  ego: { name: "EGO", main: "#E4E8F2", light: "#ffffff", dark: "#8a90a6", glow: "#cfd6ff" },
  fear: { name: "FEAR", main: "#7FE0CB", light: "#dafff6", dark: "#2f8a78", glow: "#7fe0cb" },
  cou: { name: "COURAGE", main: "#FF8A1F", light: "#ffd2a6", dark: "#b84d00", glow: "#ff8a1f" },
  ins: { name: "INSTINCT", main: "#3EE6FF", light: "#c8f8ff", dark: "#0a8aa8", glow: "#3ee6ff" },
  ovr: { name: "OVERTHINKING", main: "#B8A6D9", light: "#ece4ff", dark: "#6b5a8e", glow: "#c7b6ee" },
  tal: { name: "TALENT", main: "#B07CFF", light: "#e2ccff", dark: "#6a3fc0", glow: "#b07cff" },
  mot: { name: "MOTIVATION", main: "#FFC117", light: "#fff0b0", dark: "#b88000", glow: "#ffc117" },
  obs: { name: "OBSESSION", main: "#FC3436", light: "#ffb0a8", dark: "#a01218", glow: "#fc3436" },
  mad: { name: "MADNESS", main: "#A0E920", light: "#e6ffb0", dark: "#5f9a08", glow: "#a0e920" },
  dis: { name: "DISCIPLINE", main: "#317BFF", light: "#b8d4ff", dark: "#1a45b8", glow: "#317bff" },
};

export const INK = "#0d0a16";

const add = (a: Vec, b: Vec): Vec => [a[0] + b[0], a[1] + b[1]];
const sub = (a: Vec, b: Vec): Vec => [a[0] - b[0], a[1] - b[1]];
const len = (a: Vec) => Math.hypot(a[0], a[1]);

/** Two-bone IK. `pref` is the direction the middle joint should bulge toward. */
export const ik = (root: Vec, target: Vec, a: number, b: number, pref: Vec): { mid: Vec; end: Vec } => {
  let d = sub(target, root);
  let dist = len(d);
  if (dist < 1e-3) d = [0, 1];
  dist = Math.max(1e-3, dist);
  const reach = a + b - 0.5;
  const end: Vec = dist > reach ? add(root, [(d[0] / dist) * reach, (d[1] / dist) * reach]) : target;
  const dd = Math.min(dist, reach);
  const ux = d[0] / dist;
  const uy = d[1] / dist;
  const cosA = Math.max(-1, Math.min(1, (a * a + dd * dd - b * b) / (2 * a * dd)));
  const sinA = Math.sqrt(1 - cosA * cosA);
  // two candidates: rotate u by +A or -A
  const c1: Vec = [ux * cosA - uy * sinA, ux * sinA + uy * cosA];
  const c2: Vec = [ux * cosA + uy * sinA, -ux * sinA + uy * cosA];
  const pick = c1[0] * pref[0] + c1[1] * pref[1] >= c2[0] * pref[0] + c2[1] * pref[1] ? c1 : c2;
  return { mid: add(root, [pick[0] * a, pick[1] * a]), end };
};

export const skeleton = (p: Pose) => {
  const s = Math.sin(p.lean) * p.face;
  const c = Math.cos(p.lean);
  const neck: Vec = [p.hip[0] + s * DIM.spine, p.hip[1] - c * DIM.spine];
  const ht = p.lean + (p.tilt ?? 0);
  const head: Vec = [neck[0] + Math.sin(ht) * p.face * DIM.neck, neck[1] - Math.cos(ht) * DIM.neck];
  const shoulder: Vec = [neck[0] - s * 6, neck[1] + c * 6];
  const legs = p.feet.map((ft) => ik(p.hip, ft, DIM.thigh, DIM.shin, [p.face, 0.15]));
  const arms = p.hands.map((h) => ik(shoulder, h, DIM.upper, DIM.fore, [-p.face * 0.6, 0.8]));
  return { neck, head, shoulder, legs, arms };
};

const Limb: React.FC<{ pts: Vec[]; color: string; w?: number }> = ({ pts, color, w = 1 }) => {
  const d = `M ${pts.map((q) => `${q[0].toFixed(1)} ${q[1].toFixed(1)}`).join(" L ")}`;
  return (
    <>
      <path d={d} stroke={INK} strokeWidth={20 * w} fill="none" strokeLinecap="round" strokeLinejoin="round" />
      <path d={d} stroke={color} strokeWidth={10.5 * w} fill="none" strokeLinecap="round" strokeLinejoin="round" />
    </>
  );
};

const Face: React.FC<{ p: Pose; head: Vec; id: CharId }> = ({ p, head, id }) => {
  const f = p.face;
  const look = p.look ?? [0, 0];
  const { eyes, brow, mouth } = p.expr;
  const ex = [head[0] + f * 3 + look[0] * 4, head[0] + f * 17 + look[0] * 4];
  const ey = head[1] - 4 + look[1] * 3;
  const pup: Vec = [look[0] * 3, look[1] * 3];
  const eyeEls = ex.map((x, i) => {
    const k = `e${i}`;
    if (eyes === "closed") return <path key={k} d={`M ${x - 6} ${ey} Q ${x} ${ey + 5} ${x + 6} ${ey}`} stroke={INK} strokeWidth={3.5} fill="none" strokeLinecap="round" />;
    if (eyes === "x")
      return (
        <path key={k} d={`M ${x - 5} ${ey - 5} L ${x + 5} ${ey + 5} M ${x + 5} ${ey - 5} L ${x - 5} ${ey + 5}`} stroke={INK} strokeWidth={3.5} strokeLinecap="round" />
      );
    if (eyes === "heart")
      return (
        <path key={k} transform={`translate(${x} ${ey - 1}) scale(0.3)`} d="M 0 18 C -26 -2 -16 -26 0 -12 C 16 -26 26 -2 0 18 Z" fill="#ff2f6d" stroke={INK} strokeWidth={6} />
      );
    if (eyes === "wide")
      return (
        <g key={k}>
          <circle cx={x} cy={ey} r={8} fill="#fffaf0" stroke={INK} strokeWidth={3} />
          <circle cx={x + pup[0] + f} cy={ey + pup[1]} r={3.6} fill={INK} />
        </g>
      );
    return (
      <g key={k}>
        <ellipse cx={x + pup[0] * 0.5} cy={ey + pup[1] * 0.5} rx={4.2} ry={eyes === "focus" ? 3.4 : 5.2} fill={INK} />
        {eyes === "focus" && <circle cx={x + pup[0] * 0.5 + 1.4} cy={ey - 1.6} r={1.3} fill="#e4f9ff" />}
      </g>
    );
  });
  // brows: brow < 0 = angry (inner end down), > 0 = worried (inner end up)
  const by = ey - 12;
  const browEls = ex.map((x, i) => {
    const inner = i === 0 ? x + f * 6 : x - f * 6;
    const outer = i === 0 ? x - f * 6 : x + f * 6;
    return (
      <path
        key={`b${i}`}
        d={`M ${outer} ${by + brow * 2.2} L ${inner} ${by - brow * 4.2}`}
        stroke={INK}
        strokeWidth={4}
        strokeLinecap="round"
      />
    );
  });
  const mx = head[0] + f * 13;
  const my = head[1] + 13;
  let m: React.ReactNode;
  switch (mouth) {
    case "smile":
      m = <path d={`M ${mx - 8} ${my - 2} Q ${mx} ${my + 6} ${mx + 8} ${my - 2}`} stroke={INK} strokeWidth={3.5} fill="none" strokeLinecap="round" />;
      break;
    case "grin":
      m = <path d={`M ${mx - 10} ${my - 3} Q ${mx} ${my + 11} ${mx + 10} ${my - 3} Z`} fill={INK} stroke={INK} strokeWidth={2} strokeLinejoin="round" />;
      break;
    case "o":
      m = <ellipse cx={mx} cy={my + 1} rx={4.5} ry={6} fill={INK} />;
      break;
    case "shout":
      m = <path d={`M ${mx - 9} ${my - 4} L ${mx + 9} ${my - 4} Q ${mx + 6} ${my + 10} ${mx} ${my + 10} Q ${mx - 6} ${my + 10} ${mx - 9} ${my - 4} Z`} fill={INK} />;
      break;
    case "frown":
      m = <path d={`M ${mx - 8} ${my + 3} Q ${mx} ${my - 4} ${mx + 8} ${my + 3}`} stroke={INK} strokeWidth={3.5} fill="none" strokeLinecap="round" />;
      break;
    case "grit":
      m = (
        <g>
          <rect x={mx - 9} y={my - 4} width={18} height={9} rx={2} fill="#fffaf0" stroke={INK} strokeWidth={3} />
          <path d={`M ${mx - 8} ${my + 0.5} L ${mx + 8} ${my + 0.5}`} stroke={INK} strokeWidth={1.6} />
        </g>
      );
      break;
    case "smirk":
      m = <path d={`M ${mx - 8} ${my + 1} Q ${mx + 2} ${my + 3} ${mx + 9} ${my - 5}`} stroke={INK} strokeWidth={3.5} fill="none" strokeLinecap="round" />;
      break;
    default:
      m = <path d={`M ${mx - 7} ${my} L ${mx + 7} ${my}`} stroke={INK} strokeWidth={3.5} strokeLinecap="round" />;
  }
  return (
    <g>
      {eyeEls}
      {eyes !== "x" && browEls}
      {m}
      {false && null}
    </g>
  );
};

export const StickDefs: React.FC = () => (
  <>
    {(Object.keys(CHARS) as CharId[]).map((id) => (
      <radialGradient key={id} id={`head-${id}`} cx="0.35" cy="0.3" r="0.8">
        <stop offset="0%" stopColor={CHARS[id].light} />
        <stop offset="45%" stopColor={CHARS[id].main} />
        <stop offset="100%" stopColor={CHARS[id].dark} />
      </radialGradient>
    ))}
  </>
);

export const Stickman: React.FC<{ id: CharId; pose: Pose; frame: number; glow?: number }> = ({ id, pose, frame, glow = 1 }) => {
  const ch = CHARS[id];
  const sk = skeleton(pose);
  const sq = pose.squash ?? 1;
  const base: Vec = [(pose.feet[0][0] + pose.feet[1][0]) / 2, Math.max(pose.feet[0][1], pose.feet[1][1])];
  const sx = 1 + (1 - sq) * 0.6;
  const tr = sq === 1 ? undefined : `translate(${base[0]} ${base[1]}) scale(${sx} ${sq}) translate(${-base[0]} ${-base[1]})`;
  const [legB, legF] = sk.legs;
  const [armB, armF] = sk.arms;
  const f = pose.face;
  const h = sk.head;
  // headband tails flutter behind Discipline
  const flutter = Math.sin(frame * 0.35) * 5;
  return (
    <g transform={tr}>
      <ellipse cx={h[0]} cy={(h[1] + pose.hip[1]) / 2} rx={95} ry={130} fill={`url(#glow-${id})`} opacity={0.55 * glow} style={{ mixBlendMode: "screen" }} />
      <Limb pts={[sk.shoulder, armB.mid, armB.end]} color={ch.dark} />
      <Limb pts={[pose.hip, legB.mid, legB.end]} color={ch.dark} />
      <Limb pts={[pose.hip, sk.neck]} color={ch.main} w={1.25} />
      <Limb pts={[pose.hip, legF.mid, legF.end]} color={ch.main} />
      {false && (
        <path
          d={`M ${h[0] - f * 26} ${h[1] - 14} q ${-f * 22} ${6 + flutter} ${-f * 44} ${2 + flutter * 1.6} M ${h[0] - f * 26} ${h[1] - 12} q ${-f * 18} ${14 - flutter} ${-f * 36} ${16 - flutter}`}
          stroke={INK}
          strokeWidth={9}
          fill="none"
          strokeLinecap="round"
        />
      )}
      {false && (
        <path
          d={`M ${h[0] - f * 26} ${h[1] - 14} q ${-f * 22} ${6 + flutter} ${-f * 44} ${2 + flutter * 1.6} M ${h[0] - f * 26} ${h[1] - 12} q ${-f * 18} ${14 - flutter} ${-f * 36} ${16 - flutter}`}
          stroke="#e4f9ff"
          strokeWidth={4}
          fill="none"
          strokeLinecap="round"
        />
      )}
      <circle cx={h[0]} cy={h[1]} r={DIM.head} fill={`url(#head-${id})`} stroke={INK} strokeWidth={6.5} />
      <path d={`M ${h[0] - 16} ${h[1] - 20} Q ${h[0] - 6} ${h[1] - 27} ${h[0] + 6} ${h[1] - 25}`} stroke="#ffffff" strokeOpacity={0.55} strokeWidth={4} fill="none" strokeLinecap="round" />
      {false && (
        <path d={`M ${h[0] - 29} ${h[1] - 13} Q ${h[0]} ${h[1] - 20} ${h[0] + 29} ${h[1] - 13}`} stroke={INK} strokeWidth={11} fill="none" strokeLinecap="round" />
      )}
      {false && (
        <path d={`M ${h[0] - 28} ${h[1] - 13} Q ${h[0]} ${h[1] - 20} ${h[0] + 28} ${h[1] - 13}`} stroke="#e4f9ff" strokeWidth={5} fill="none" strokeLinecap="round" />
      )}
      {false && (
        <path
          d={`M ${h[0] - 17} ${h[1] - 24} L ${h[0] - 19} ${h[1] - 46} L ${h[0] - 8} ${h[1] - 34} L ${h[0]} ${h[1] - 50} L ${h[0] + 8} ${h[1] - 34} L ${h[0] + 19} ${h[1] - 46} L ${h[0] + 17} ${h[1] - 24} Z`}
          fill="#ffe27a"
          stroke={INK}
          strokeWidth={5}
          strokeLinejoin="round"
        />
      )}
      <Face p={pose} head={h} id={id} />
      <Limb pts={[sk.shoulder, armF.mid, armF.end]} color={ch.main} />
    </g>
  );
};
