import React from "react";
import { AbsoluteFill, Easing, Sequence, interpolate, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/google-fonts/Bangers";
import { loadFont as loadAnton } from "@remotion/google-fonts/Anton";
import { Skin, SkinFigure, SkinFigureProps } from "../../components/SkinFigure";
import { rnd } from "../far/art";
import { Glow, T, ToonDefs } from "../far/toon";
import WORDS from "./words.json";
import VLEN from "./voicelen.json";
import {
  Cam, DIST_STOP, DONE, DROP, ENDING, FIG_X, FOCUS_STOP, LANE_H, LANE_Y, LINES, NOTIF, ORDER, PHONE_AWAY, REWIND, SECTIONS, SHOTS, TOTAL, Who, buildSfx,
  countAt, lastDone,
} from "./timeline";

export const FDD_FRAMES = TOTAL;
const { fontFamily: BANG } = loadFont();
const { fontFamily: NUM } = loadAnton();
const W = 1080;
const H = 1920;
const CREAM = "#fffaf0";
const YEL = "#ffe14a";
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease = Easing.inOut(Easing.cubic);

export const COL: Record<Who, { name: string; main: string; light: string; dark: string; glow: string; wall: string }> = {
  focus: { name: "FOCUS", main: "#9b5cff", light: "#dcc8ff", dark: "#43198f", glow: "#a46bff", wall: "#1a0f36" },
  disc: { name: "DISCIPLINE", main: "#4a9cff", light: "#c4e2ff", dark: "#1e4a9a", glow: "#4aa8ff", wall: "#0b1a36" },
  dist: { name: "DISTRACTION", main: "#ff4a4a", light: "#ffb6a6", dark: "#8a1420", glow: "#ff3a3a", wall: "#2a0d16" },
};

const skin = (w: Who): Skin => ({
  fill: `url(#g_${w})`,
  stroke: T.ink,
  strokeW: 8,
  limb: COL[w].main,
  limbW: 17,
  limbEdge: T.ink,
  limbEdgeW: 10,
  shade: COL[w].dark,
  ink: "#0a0608",
  eyes: "dot",
  band: "#000",
  glow: COL[w].glow,
});

/* ---------------- timing helpers ---------------- */
const beatPulse = (f: number) => Math.exp(-(((f % 15) + 15) % 15) / 4);
const barPulse = (f: number) => Math.exp(-(((f % 60) + 60) % 60) / 7);
const heavy = (f: number) => f < 300 || (f >= DROP && f < ENDING);
const shotAt = (f: number) => SHOTS.find((s) => f >= s.from && f < s.to) ?? SHOTS[SHOTS.length - 1];
const lerpCam = (a: Cam, b: Cam, k: number): Cam => ({ cx: a.cx + (b.cx - a.cx) * k, cy: a.cy + (b.cy - a.cy) * k, z: a.z + (b.z - a.z) * k });
const camAt = (f: number) => {
  const s = shotAt(f);
  const k = ease(Math.min(1, Math.max(0, (f - s.from) / (s.to - s.from))));
  const c = lerpCam(s.a, s.b, k);
  // beat bump on the heavy parts: tiny zoom kick on every downbeat
  const bump = heavy(f) ? 1 + 0.018 * barPulse(f) + 0.006 * beatPulse(f) : 1;
  return { ...c, z: c.z * bump, shot: s };
};
const SHAKES: [number, number, number][] = [[DROP, 16, 26], [DONE, 14, 20], ...SECTIONS.filter((s) => s.from !== DROP).map((s) => [s.from, 8, 9] as [number, number, number]), [NOTIF, 6, 4]];
const shakeAt = (f: number) => {
  let a = 0;
  for (const [at, len, amp] of SHAKES) if (f >= at && f < at + len) a = Math.max(a, (1 - (f - at) / len) * amp);
  return a;
};

/* ---------------- props ---------------- */

const Phone: React.FC<{ lit?: number; landscape?: boolean; k?: number; red?: boolean }> = ({ lit = 1, landscape, k = 1, red }) => (
  <g transform={`scale(${k}) rotate(${landscape ? 90 : 0})`}>
    <rect x={-20} y={-34} width={40} height={68} rx={8} fill="#1a1622" stroke={T.ink} strokeWidth={5} />
    <rect x={-14} y={-27} width={28} height={52} rx={4} fill={red ? "#ff8a8a" : "#e6eeff"} opacity={0.25 + 0.75 * lit} />
    {lit > 0.3 && <rect x={-10} y={-22} width={20} height={6} rx={3} fill={red ? "#ff3a3a" : "#7aa8ff"} />}
  </g>
);
const Mug: React.FC = () => (
  <g>
    <rect x={-16} y={-30} width={32} height={34} rx={6} fill="#e8eefc" stroke={T.ink} strokeWidth={5} />
    <path d="M 16 -22 C 30 -22, 30 -4, 16 -6" fill="none" stroke={T.ink} strokeWidth={5} />
    <rect x={-10} y={-24} width={8} height={18} rx={4} fill="#fff" opacity={0.7} />
  </g>
);
const Can: React.FC<{ tilt?: number }> = ({ tilt = 0 }) => (
  <g transform={`rotate(${tilt})`}>
    <rect x={-9} y={-34} width={18} height={34} rx={4} fill="#7a4ae0" stroke={T.ink} strokeWidth={4} />
    <rect x={-5} y={-28} width={4} height={20} rx={2} fill="#e8dcff" opacity={0.7} />
  </g>
);

/** Monitor on the desk; the screen shows what the character is doing. */
type ScreenMode = "tasks" | "game" | "video" | "feed" | "off" | "done";
const Monitor: React.FC<{ w: Who; mode: ScreenMode; f: number; count: number; flick?: number }> = ({ w, mode, f, count, flick = 1 }) => {
  const c = COL[w];
  const x0 = 470;
  const y0 = 130;
  const sw = 240;
  const sh = 160;
  const rowsDone = count % 5;
  const glowK = (mode === "off" ? 0.15 : 0.85) * flick * (0.94 + 0.06 * Math.sin(f * 0.5));
  return (
    <g>
      <ellipse cx={x0 + sw / 2} cy={y0 + sh / 2} rx={330} ry={300} fill={`url(#glow_${w})`} opacity={glowK} style={{ mixBlendMode: "screen" }} />
      <rect x={x0 + sw / 2 - 14} y={y0 + sh} width={28} height={40} fill="#221c30" stroke={T.ink} strokeWidth={5} />
      <rect x={x0 + sw / 2 - 60} y={y0 + sh + 34} width={120} height={14} rx={6} fill="#2a2238" stroke={T.ink} strokeWidth={5} />
      <rect x={x0 - 12} y={y0 - 12} width={sw + 24} height={sh + 24} rx={14} fill="#1c1728" stroke={T.ink} strokeWidth={7} />
      <rect x={x0} y={y0} width={sw} height={sh} rx={6} fill={mode === "off" ? "#0c0a12" : c.dark} opacity={0.4 + 0.6 * flick} />
      <g opacity={flick}>
        {mode === "tasks" &&
          [0, 1, 2, 3, 4].map((i) => {
            const done = i < rowsDone;
            const y = y0 + 18 + i * 28;
            return (
              <g key={i}>
                <rect x={x0 + 16} y={y} width={18} height={18} rx={4} fill={done ? c.light : "none"} stroke={c.light} strokeWidth={3} />
                {done && <path d={`M ${x0 + 19} ${y + 9} L ${x0 + 24} ${y + 14} L ${x0 + 32} ${y + 3}`} stroke={c.dark} strokeWidth={4} fill="none" strokeLinecap="round" />}
                <rect x={x0 + 44} y={y + 5} width={done ? 120 : 150 - i * 14} height={8} rx={4} fill={c.light} opacity={done ? 0.35 : 0.8} />
              </g>
            );
          })}
        {mode === "done" && (
          <g>
            <circle cx={x0 + sw / 2} cy={y0 + sh / 2} r={52} fill={c.light} />
            <path d={`M ${x0 + sw / 2 - 26} ${y0 + sh / 2} L ${x0 + sw / 2 - 6} ${y0 + sh / 2 + 20} L ${x0 + sw / 2 + 28} ${y0 + sh / 2 - 22}`} stroke={c.dark} strokeWidth={12} fill="none" strokeLinecap="round" strokeLinejoin="round" />
          </g>
        )}
        {mode === "game" && (
          <g>
            {[0, 1, 2, 3, 4, 5].map((i) => (
              <rect key={i} x={x0 + 14 + i * 37} y={y0 + 20 + ((i * 37 + f * 3) % 60)} width={28} height={20} rx={4} fill={["#ffd84a", "#4aff8a", "#4ad8ff", "#ff6af0", "#ff9a3a", "#fff"][i]} />
            ))}
            <circle cx={x0 + sw / 2 + Math.sin(f * 0.3) * 90} cy={y0 + 120 - Math.abs(Math.sin(f * 0.22)) * 50} r={12} fill="#fff" />
            <rect x={x0 + sw / 2 - 30 + Math.sin(f * 0.3) * 80} y={y0 + 138} width={60} height={10} rx={5} fill="#4ad8ff" />
          </g>
        )}
        {mode === "video" && (
          <g>
            <path d={`M ${x0 + sw / 2 - 22} ${y0 + 50} L ${x0 + sw / 2 + 30} ${y0 + 80} L ${x0 + sw / 2 - 22} ${y0 + 110} Z`} fill="#fff" opacity={0.85} />
            <rect x={x0 + 14} y={y0 + 140} width={sw - 28} height={6} rx={3} fill="#fff" opacity={0.3} />
            <rect x={x0 + 14} y={y0 + 140} width={((f * 2) % (sw - 28))} height={6} rx={3} fill="#ff3a3a" />
          </g>
        )}
        {mode === "feed" &&
          [0, 1, 2, 3].map((i) => {
            const y = y0 + 8 + ((i * 50 - f * 6) % 200 + 200) % 200 - 30;
            return y > y0 - 10 && y < y0 + sh - 30 ? (
              <g key={i}>
                <rect x={x0 + 20} y={Math.max(y0 + 4, y)} width={sw - 40} height={36} rx={6} fill="#fff" opacity={0.18} />
                <circle cx={x0 + 40} cy={Math.max(y0 + 22, y + 18)} r={10} fill={["#ff6af0", "#ffd84a", "#4ad8ff", "#4aff8a"][i]} />
              </g>
            ) : null;
          })}
      </g>
      <rect x={x0 + 8} y={y0 + 6} width={sw * 0.5} height={6} rx={3} fill="#fff" opacity={0.12} />
    </g>
  );
};

/* ---------------- acting ---------------- */

type Act = {
  props: Omit<SkinFigureProps, "frame" | "kind" | "skin" | "x" | "y"> & { dx?: number; dy?: number };
  screen: ScreenMode;
  phone: "desk" | "hand" | "game" | "drawer" | "none";
  sweat?: number;
  breakTag?: number; // seconds left on Discipline's break timer
  yawn?: number;
  flick?: number;
};

const typing = (f: number, rate: number, amp: number, base = 58) => ({ armL: base + Math.sin(f * rate) * amp, armR: base + Math.sin(f * rate + 2.1) * amp });
/** typing whose key-hits land on the beat */
const beatTyping = (f: number, amp: number) => {
  const p = ((f % 15) + 15) % 15 / 15;
  const hit = Math.exp(-p * 5);
  return { armL: 56 + (f % 30 < 15 ? hit * amp : 0) + 3, armR: 56 + (f % 30 >= 15 ? hit * amp : 0) + 3, sy: 1 - hit * 0.02 };
};
const nod = (w: Who, f: number) => {
  const t = f - lastDone(w, f);
  return t >= 0 && t < 10 ? Math.sin((t / 10) * Math.PI) * 4 : 0;
};
/** Intro on the hook: each lane snaps alive on its beat. */
const introK = (w: Who, f: number) => {
  const at = { focus: 15, disc: 30, dist: 45 }[w];
  return interpolate(f, [at - 1, at + 4], [0, 1], clamp);
};

const focusAct = (f: number): Act => {
  const sweat = f >= 1050 && f < FOCUS_STOP + 40 ? 1 : 0;
  if (f < 96) {
    const k = introK("focus", f);
    const sq = f >= 15 && f < 25 ? Math.sin(((f - 15) / 10) * Math.PI) * 0.08 : 0;
    return { props: { armL: 20 + 38 * k, armR: 20 + 38 * k, brow: -0.7 * k, mouth: 0.1, look: 0.4 * k, sx: 1 + sq, sy: 1 - sq, eyeOpen: 0.6 + 0.7 * k }, screen: k > 0.5 ? "tasks" : "off", phone: "none" };
  }
  if (f < 420) return { props: { ...typing(f, 1.5, 9), lean: 4 + nod("focus", f), brow: -0.55, mouth: 0.25, look: 0.7, breath: 1.6 }, screen: "tasks", phone: "none" };
  if (f < 720) {
    // concentration, a reach for an energy can and a think pose
    if (f >= 540 && f < 568) {
      const k = interpolate(f, [540, 548, 560, 568], [0, 1, 1, 0], clamp);
      return { props: { armL: 58, armR: 58 + 92 * k, lean: 2, brow: -0.4, mouth: 0.1, look: 0.4, holdR: k > 0.4 ? <Can /> : undefined, holdRotR: -150 * k }, screen: "tasks", phone: "none" };
    }
    if (f >= 600 && f < 640) return { props: { armL: 40, armR: 150, lean: -3, brow: 0.3, mouth: -0.1, look: 0.2, eyeOpen: 1.1 }, screen: "tasks", phone: "none" };
    return { props: { ...typing(f, 1.7, 10), lean: 5 + nod("focus", f), brow: -0.85, mouth: 0.1, look: 0.7, breath: 1.8 }, screen: "tasks", phone: "none" };
  }
  if (f < 1050) {
    // losing concentration
    if (f >= 790 && f < 870) {
      const t = f - 790;
      if (t < 16) return { props: { ...typing(f, 0.6, 5), lean: 3, brow: 0.3, mouth: 0, look: 0.6, eyeOpen: 0.8 }, screen: "tasks", phone: "none", flick: 0.9 };
      if (t < 34) return { props: { armL: 30, armR: 158, lean: -4, brow: 0.6, mouth: -0.3, look: 0.3, eyeOpen: 0.2 }, screen: "tasks", phone: "none", yawn: Math.sin(((t - 16) / 18) * Math.PI) };
      if (t < 50) {
        const drop = interpolate(t, [34, 48], [0, 1], clamp);
        return { props: { armL: 40, armR: 40, lean: 14 * drop, brow: 0.7, mouth: -0.2, look: 0.4, eyeOpen: 1 - drop }, screen: "tasks", phone: "none", flick: 0.7 + 0.3 * rnd(f) };
      }
      if (t < 58) return { props: { armL: 70, armR: 70, lean: -3, brow: -0.2, mouth: -0.5, look: 0.9, eyeOpen: 1.5 }, screen: "tasks", phone: "none" };
      return { props: { ...typing(f, 0.8, 6), lean: 3, brow: 0.55, mouth: -0.3, look: 0.6, eyeOpen: 0.75 }, screen: "tasks", phone: "none", flick: 0.85 };
    }
    return { props: { ...typing(f, 1.0, 7), lean: 3 + nod("focus", f), brow: 0.3, mouth: -0.1, look: 0.6, eyeOpen: 0.85 }, screen: "tasks", phone: "none", flick: 0.9 };
  }
  if (f < DROP) {
    if (f >= 1320) return { props: { ...typing(f, 1.3, 6), lean: 4, brow: -0.3, mouth: -0.6, look: 0.1 + (rnd(Math.floor(f / 4)) - 0.5) * 0.3, eyeOpen: 1.5 }, screen: "tasks", phone: "none", sweat };
    const rub = f % 120 > 96;
    return {
      props: rub ? { armL: 36, armR: 160, lean: -2, brow: 0.7, mouth: -0.3, look: 0.3, eyeOpen: 0.2 } : { ...typing(f, 0.9, 6), lean: 3 + nod("focus", f), brow: 0.5, mouth: -0.25, look: 0.6, eyeOpen: 0.65 },
      screen: "tasks", phone: "none", sweat, flick: 0.8 + 0.2 * rnd(Math.floor(f / 3)),
    };
  }
  if (f < FOCUS_STOP) return { props: { ...beatTyping(f, 22), lean: 6 + nod("focus", f), brow: -0.9, mouth: -0.6, look: 0.6, eyeOpen: 1.2, breath: 2.4 }, screen: "tasks", phone: "none", sweat };
  // burnout: slump onto the desk, then a tired look up at the end
  const s = interpolate(f, [FOCUS_STOP, FOCUS_STOP + 10], [0, 1], { ...clamp, easing: Easing.in(Easing.quad) });
  const lift = interpolate(f, [1630, 1660], [0, 1], clamp);
  return {
    props: { armL: 58 - 20 * s, armR: 58 - 20 * s, lean: 26 * s * (1 - 0.6 * lift), brow: 0.8, mouth: -0.4 + 0.2 * lift, look: 0.3, eyeOpen: lift > 0.5 ? 0.5 : 0, breath: 0.5 },
    screen: f > FOCUS_STOP + 30 ? "off" : "tasks", phone: "none", flick: 1 - 0.8 * s, sweat: f < FOCUS_STOP + 40 ? 1 : 0,
  };
};

const discAct = (f: number): Act => {
  if (f < 96) {
    const k = introK("disc", f);
    const n = f >= 30 && f < 46 ? Math.sin(((f - 30) / 16) * Math.PI) * 5 : 0;
    return { props: { armL: 18 + 30 * k, armR: 18 + 30 * k, lean: n, brow: 0.1, mouth: 0.4 * k, look: 0.1, eyeOpen: 0.6 + 0.4 * k }, screen: k > 0.5 ? "tasks" : "off", phone: "none" };
  }
  if (f >= 380 && f < 412) {
    const k = interpolate(f, [380, 388, 404, 412], [0, 1, 1, 0], clamp);
    return { props: { armL: 56, armR: 56 + 88 * k, brow: 0.05, mouth: 0.3, look: 0.4, eyeOpen: k > 0.6 ? 0.2 : 1, holdR: k > 0.3 ? <Mug /> : undefined, holdRotR: -140 * k }, screen: "tasks", phone: "none" };
  }
  if (f < 880) return { props: { ...typing(f, 0.55, 7), lean: nod("disc", f), brow: 0.05, mouth: 0.3, look: 0.6, breath: 0.9 }, screen: "tasks", phone: "none" };
  if (f < 945) {
    // short break: stretch, rest with a visible timer, back to work on the ding
    const t = f - 880;
    if (t < 22) {
      const k = Math.sin((t / 22) * Math.PI);
      return { props: { armL: 60 + 110 * k, armR: 60 + 110 * k, lean: -5 * k, sy: 1 + 0.04 * k, brow: 0.3, mouth: 0.6, look: 0, eyeOpen: k > 0.4 ? 0 : 1 }, screen: "tasks", phone: "none" };
    }
    return { props: { armL: 16, armR: 16, lean: -6, brow: 0.2, mouth: 0.5, look: 0, eyeOpen: 0, breath: 0.5 }, screen: "tasks", phone: "none", breakTag: Math.max(0, Math.ceil(300 * (1 - (t - 22) / 43))) };
  }
  if (f < DROP) {
    if (f >= 1350) return { props: { ...typing(f, 0.6, 5), brow: -0.25, mouth: 0.15, look: 0.1, eyeOpen: 1.1 }, screen: "tasks", phone: "none" };
    return { props: { ...typing(f, 0.6, 7), lean: nod("disc", f), brow: -0.15, mouth: 0.25, look: 0.6, breath: 0.9 }, screen: "tasks", phone: "none" };
  }
  if (f < DONE) return { props: { ...beatTyping(f, 16), lean: nod("disc", f), brow: -0.2, mouth: 0.3, look: 0.6, breath: 1 }, screen: "tasks", phone: "none" };
  // 100/100: stands, arms up, then a calm proud smile
  const t = f - DONE;
  const up = interpolate(t, [0, 6, 40, 56], [0, 1, 1, 0.25], clamp);
  const sq = t < 8 ? Math.sin((t / 8) * Math.PI) * 0.1 : 0;
  return {
    props: { armL: 40 + 128 * up, armR: 40 + 128 * up, dy: -26 * up, sx: 1 + sq, sy: 1 - sq, brow: 0.25, mouth: 1, look: 0, eyeOpen: up > 0.6 ? 0 : 1, breath: 0.8 },
    screen: "done", phone: "none",
  };
};

const distAct = (f: number): Act => {
  if (f < 96) {
    const k = introK("dist", f);
    const wave = f >= 45 ? Math.sin((f - 45) * 0.6) * 18 : 0;
    return { props: { armL: 20 + 30 * k, armR: 20 + (130 + wave) * k, brow: 0.5 * k, mouth: 0.9 * k, look: -0.2, eyeOpen: 0.6 + 0.6 * k }, screen: k > 0.5 ? "tasks" : "off", phone: "desk" };
  }
  if (f < NOTIF) return { props: { ...typing(f, 0.7, 5), lean: -2, brow: 0.2, mouth: 0.3, look: 0.6, breath: 1.1 }, screen: "tasks", phone: "desk" };
  if (f < NOTIF + 12) return { props: { armL: 56, armR: 56, brow: 0.7, mouth: 0.3, look: -1, eyeOpen: 1.4 }, screen: "tasks", phone: "desk" };
  if (f < NOTIF + 22) {
    const k = interpolate(f, [NOTIF + 12, NOTIF + 22], [0, 1], clamp);
    return { props: { armL: 50 + 95 * k, armR: 40, brow: 0.6, mouth: 0.6, look: -0.8, eyeOpen: 1.3 }, screen: "tasks", phone: k > 0.3 ? "hand" : "desk" };
  }
  if (f < 600) {
    const laugh = f >= 300 && f < 420 ? Math.abs(Math.sin(f * 0.35)) * 6 : 0;
    return { props: { armL: 128, armR: 30, lean: -4, dy: -laugh, brow: 0.45, mouth: 0.9, look: -0.6, eyeOpen: 1.2, breath: 1.4 }, screen: f < 420 ? "tasks" : "video", phone: "hand" };
  }
  if (f < 720) {
    // gaming on the phone, sideways, bouncing on the blips
    const hop = [615, 645, 675].some((z) => f >= z && f < z + 8) ? 8 : 0;
    return { props: { armL: 120 + Math.sin(f * 1.3) * 6, armR: 120 + Math.sin(f * 1.3 + 1) * 6, lean: -6, dy: -hop, brow: 0.3, mouth: 1, look: 0, eyeOpen: 1.3, breath: 1.6 }, screen: "game", phone: "game" };
  }
  if (f < 960) return { props: { armL: 145, armR: 30, lean: -3, brow: 0.35, mouth: 0.6, look: -0.6, eyeOpen: 1 }, screen: "video", phone: "hand" };
  if (f < 1050) {
    // switching activity on every beat: work, phone, game, video...
    const i = Math.floor((f - 960) / 15);
    const mode = (["tasks", "feed", "tasks", "game", "tasks", "video"] as ScreenMode[])[i % 6];
    const shake = f > 1020 ? Math.sin(f * 1.2) * 6 : 0;
    const frus = interpolate(f, [990, 1040], [0, 1], clamp);
    if (i % 2 === 0) return { props: { ...typing(f, 1.4, 8), lean: shake, brow: -0.6 * frus + 0.2, mouth: -0.6 * frus, look: 0.6, eyeOpen: 1 }, screen: mode, phone: "desk" };
    return { props: { armL: 145, armR: 50, lean: shake, brow: 0.4 - frus, mouth: 0.4 - frus, look: -0.6, eyeOpen: 1.1 }, screen: mode, phone: "hand" };
  }
  if (f < PHONE_AWAY - 20) return { props: { armL: 140, armR: 25, lean: -2, brow: 0.7, mouth: -0.4, look: f % 90 < 45 ? -0.6 : 0.8, eyeOpen: 1 }, screen: "video", phone: "hand" };
  if (f < PHONE_AWAY + 12) {
    // a sigh, the phone goes into the drawer
    const k = interpolate(f, [PHONE_AWAY - 20, PHONE_AWAY - 4, PHONE_AWAY + 2, PHONE_AWAY + 12], [0, 0.2, 1, 1], clamp);
    return { props: { armL: 140 - 110 * k, armR: 25, lean: 4 * k, sy: 1 - 0.03 * Math.sin(k * Math.PI), brow: 0.6, mouth: -0.3, look: -0.8, eyeOpen: 0.6 }, screen: "tasks", phone: k < 0.95 ? "hand" : "drawer" };
  }
  if (f < PHONE_AWAY + 30) return { props: { armL: 100, armR: 100, lean: 0, brow: -0.6, mouth: 0.2, look: 0.2, eyeOpen: 1.2 }, screen: "tasks", phone: "drawer" };
  if (f < DROP) return { props: { ...typing(f, 1.1, 8), lean: 3 + nod("dist", f), brow: -0.6, mouth: 0, look: 0.6, breath: 1.4 }, screen: "tasks", phone: "drawer" };
  if (f < DIST_STOP) return { props: { ...beatTyping(f, 20), lean: 4 + nod("dist", f), brow: -0.8, mouth: -0.2, look: 0.6, breath: 2 }, screen: "tasks", phone: "drawer", sweat: 1 };
  if (f < DONE) {
    // proud of 58: lean back, fist pump on the beat
    const pump = Math.exp(-(((f - DIST_STOP) % 15) / 5));
    return { props: { armL: 30, armR: 140 + 25 * pump, lean: -4, brow: 0.3, mouth: 0.9, look: 0.3, eyeOpen: 1.2 }, screen: "tasks", phone: "drawer" };
  }
  // claps for Discipline
  const clap = Math.sin((f - DONE) * 0.9);
  return { props: { armL: 95 + 18 * clap, armR: 95 + 18 * clap, brow: 0.4, mouth: 0.8, look: 0, eyeOpen: 1.2 }, screen: "tasks", phone: "drawer" };
};

const ACT: Record<Who, (f: number) => Act> = { focus: focusAct, disc: discAct, dist: distAct };

/* ---------------- one lane ---------------- */

const DESK_TOP = 330;
const Lane: React.FC<{ w: Who; f: number; spot: number; z: number }> = ({ w, f, spot, z }) => {
  const c = COL[w];
  const a = ACT[w](f);
  const count = countAt(w, f);
  const ld = lastDone(w, f);
  const tDone = f - ld;
  const intro = introK(w, f);
  const figX = FIG_X + (a.props.dx ?? 0);
  const figY = 440 + (a.props.dy ?? 0);
  const dropLight = f >= DROP && f < ENDING ? 0.25 * beatPulse(f) : 0;
  const build = f >= 1050 && f < DROP ? 0.5 + 0.5 * Math.sin(f * 0.35) : 0;
  const progress = count / 100;
  const cpop = tDone >= 0 && tDone < 12 ? 1 + 0.28 * Math.sin((tDone / 12) * Math.PI) : 1;
  const final = w === "disc" && f >= DONE && f < REWIND;
  const bigT = f - DONE;
  const phoneLit = f >= NOTIF && f < NOTIF + 30 ? (Math.floor(f / 3) % 2 ? 1 : 0.4) : 0.6;
  const buzz = f >= NOTIF && f < NOTIF + 14 ? Math.sin(f * 3) * 4 : 0;
  const drawerOpen = w === "dist" ? interpolate(f, [PHONE_AWAY - 8, PHONE_AWAY - 2, PHONE_AWAY + 6, PHONE_AWAY + 12], [0, 1, 1, 0], clamp) : 0;
  const cans = f < 420 ? 1 : f < 720 ? 3 : f < 1050 ? 5 : f < DROP ? 7 : 9;
  const figProps = { ...a.props };
  delete figProps.dx;
  delete figProps.dy;

  return (
    <g>
      {/* wall */}
      <rect x={0} y={0} width={W} height={LANE_H} fill={`url(#wall_${w})`} />
      {[180, 400, 620, 840].map((x) => <rect key={x} x={x} y={0} width={3} height={300} fill="#ffffff" opacity={0.025} />)}
      <rect x={0} y={298} width={W} height={4} fill="#000" opacity={0.35} />
      {/* window with night sky */}
      <g>
        <rect x={50} y={46} width={130} height={140} rx={10} fill="url(#nightWin)" stroke={T.ink} strokeWidth={7} />
        {[0, 1, 2, 3].map((i) => (
          <circle key={i} cx={68 + rnd(i * 7 + w.length) * 96} cy={64 + rnd(i * 13 + w.length) * 70} r={2.4} fill="#fff" opacity={0.4 + 0.6 * Math.abs(Math.sin(f * 0.08 + i * 2))} />
        ))}
        {w === "disc" && <circle cx={146} cy={84} r={16} fill="#eef3ff" />}
        <line x1={115} y1={46} x2={115} y2={186} stroke={T.ink} strokeWidth={6} />
        <line x1={50} y1={116} x2={180} y2={116} stroke={T.ink} strokeWidth={6} />
        <Glow cx={115} cy={116} r={150} kind="moon" opacity={0.22} />
      </g>
      {/* chair back */}
      <rect x={figX - 70} y={210} width={140} height={150} rx={30} fill="#17131f" stroke={T.ink} strokeWidth={7} />

      {/* figure */}
      <g opacity={0.45 + 0.55 * Math.max(intro, f >= 96 ? 1 : 0)}>
        <SkinFigure
          kind="ember"
          skin={skin(w)}
          frame={f + (w === "disc" ? 40 : w === "dist" ? 80 : 0)}
          x={figX}
          y={figY}
          scale={0.92}
          legSpread={34}
          {...figProps}
          holdL={a.phone === "hand" ? <Phone lit={1} red={w === "dist"} /> : figProps.holdL}
          holdR={a.phone === "game" ? <Phone lit={1} landscape k={1.2} /> : figProps.holdR}
          headExtra={
            a.yawn && a.yawn > 0.05 ? <ellipse cx={(figProps.look ?? 0) * 8} cy={-252} rx={12} ry={6 + 18 * a.yawn} fill="#1a0a14" stroke={T.ink} strokeWidth={4} /> : undefined
          }
        />
        {a.sweat ? (
          <g transform={`translate(${figX + 62} ${figY - 330 + ((f * 3) % 40)})`} opacity={1 - ((f * 3) % 40) / 40}>
            <path d="M 0 -16 C 9 -4, 11 7, 0 11 C -11 7, -9 -4, 0 -16 Z" fill="#bfe8ff" stroke={T.ink} strokeWidth={4} />
          </g>
        ) : null}
        {/* phone light on the face */}
        {(a.phone === "hand" || a.phone === "game") && <ellipse cx={figX - 40} cy={figY - 270} rx={130} ry={130} fill="url(#glowPhone)" style={{ mixBlendMode: "screen" }} opacity={0.8} />}
      </g>

      {/* desk */}
      <Monitor w={w} mode={intro < 0.5 && f < 96 ? "off" : a.screen} f={f} count={count} flick={a.flick ?? 1} />
      <rect x={70} y={DESK_TOP} width={720} height={22} rx={8} fill="#3a2f4e" stroke={T.ink} strokeWidth={7} />
      <rect x={84} y={DESK_TOP + 4} width={420} height={5} rx={3} fill="#fff" opacity={0.12} />
      <rect x={90} y={DESK_TOP + 22} width={680} height={88} fill="#241d33" stroke={T.ink} strokeWidth={7} />
      <rect x={figX - 92} y={DESK_TOP - 12} width={184} height={14} rx={5} fill="#2a2238" stroke={T.ink} strokeWidth={5} />
      {w === "dist" && (
        <g>
          <rect x={150} y={DESK_TOP + 34 + drawerOpen * 10} width={190} height={56} rx={6} fill="#2e2540" stroke={T.ink} strokeWidth={6} transform={`translate(0 ${drawerOpen * 18})`} />
          <rect x={225} y={DESK_TOP + 56 + drawerOpen * 28} width={40} height={10} rx={5} fill="#5a4a70" />
        </g>
      )}
      {w === "focus" && Array.from({ length: cans }, (_, i) => <g key={i} transform={`translate(${128 + i * 19} ${DESK_TOP})`}><Can tilt={i % 4 === 3 ? 70 : 0} /></g>)}
      {w === "disc" && (
        <g>
          <g transform={`translate(226 ${DESK_TOP})`}>{f < 380 || f >= 412 ? <Mug /> : null}</g>
          <path d={`M 120 ${DESK_TOP} L 128 ${DESK_TOP - 90} L 168 ${DESK_TOP - 130}`} stroke="#2a2238" strokeWidth={12} fill="none" strokeLinecap="round" />
          <path d={`M 150 ${DESK_TOP - 150} L 196 ${DESK_TOP - 124} L 176 ${DESK_TOP - 104} Z`} fill="#3a3050" stroke={T.ink} strokeWidth={6} strokeLinejoin="round" />
          <Glow cx={186} cy={DESK_TOP - 60} r={170} kind="warm" opacity={0.6} />
          <Glow cx={186} cy={DESK_TOP} r={160} kind="warm" opacity={0.35} squash={0.18} />
        </g>
      )}
      {w === "dist" && a.phone === "desk" && (
        <g transform={`translate(${200 + buzz} ${DESK_TOP - 8}) rotate(90)`}>
          <Phone lit={phoneLit} red />
          {f >= NOTIF && f < NOTIF + 30 && <ellipse rx={90} ry={90} fill="url(#glowPhoneRed)" style={{ mixBlendMode: "screen" }} />}
        </g>
      )}
      {w === "dist" && f >= NOTIF && f < NOTIF + 26 && (
        <g transform={`translate(200 ${DESK_TOP - 70 - (f - NOTIF) * 1.5}) scale(${interpolate(f, [NOTIF, NOTIF + 5, NOTIF + 9], [0.3, 1.2, 1], clamp)})`} opacity={interpolate(f, [NOTIF + 18, NOTIF + 26], [1, 0], clamp)}>
          <rect x={-44} y={-26} width={88} height={44} rx={14} fill="#ff3a3a" stroke={T.ink} strokeWidth={5} />
          <text x={0} y={8} textAnchor="middle" fontFamily={BANG} fontSize={30} fill="#fff">PING!</text>
        </g>
      )}

      {/* completion burst from the screen */}
      {tDone >= 0 && tDone < 18 &&
        Array.from({ length: 9 }, (_, i) => {
          const ang = (i / 9) * Math.PI * 2 + rnd(ld + i) * 0.5;
          const d = 30 + tDone * 7;
          return <rect key={i} x={590 + Math.cos(ang) * d - 5} y={210 + Math.sin(ang) * d - 5} width={10} height={10} rx={2} fill={c.light} opacity={1 - tDone / 18} transform={`rotate(${tDone * 20} ${590 + Math.cos(ang) * d} ${210 + Math.sin(ang) * d})`} />;
        })}
      {tDone >= 0 && tDone < 18 && <ellipse cx={590} cy={210} rx={60 + tDone * 8} ry={60 + tDone * 8} fill="none" stroke={c.light} strokeWidth={5} opacity={(1 - tDone / 18) * 0.8} />}

      {/* break timer tag (Discipline) */}
      {a.breakTag !== undefined && (
        <g transform={`translate(${figX} 70)`}>
          <rect x={-104} y={-30} width={208} height={54} rx={12} fill="rgba(6,20,10,0.9)" stroke="#4aff7a" strokeWidth={4} style={{ filter: "drop-shadow(0 0 10px #4aff7a)" }} />
          <text x={0} y={10} textAnchor="middle" fontFamily={NUM} fontSize={32} fill="#bfffcc">BREAK {Math.floor(a.breakTag / 60)}:{String(a.breakTag % 60).padStart(2, "0")}</text>
        </g>
      )}

      {/* counter panel (hidden in closer shots, where MiniScore takes over) */}
      <g opacity={interpolate(z, [1.08, 1.16], [1, 0], clamp)}>
        <text x={1040} y={72} textAnchor="end" fontFamily={BANG} fontSize={54} fill={c.main} stroke={T.ink} strokeWidth={10} paintOrder="stroke" letterSpacing={2}>{c.name}</text>
        <g transform={`translate(1040 236) scale(${cpop * (final ? interpolate(bigT, [0, 6, 14], [1, 1.35, 1.12], clamp) : 1)})`}>
          <text x={0} y={0} textAnchor="end" fontFamily={NUM} fontSize={150} fill={final ? "#ffffff" : CREAM} stroke={T.ink} strokeWidth={12} paintOrder="stroke" style={final ? { filter: `drop-shadow(0 0 18px ${c.glow})` } : undefined}>
            {count}
            <tspan fontSize={54} fill={c.light}>/100</tspan>
          </text>
        </g>
        <text x={1040} y={280} textAnchor="end" fontFamily={BANG} fontSize={30} fill={c.light} opacity={0.8} letterSpacing={3}>{final ? "COMPLETE ✓" : "TASKS DONE"}</text>
        {tDone >= 0 && tDone < 22 && (
          <text x={590} y={110 - tDone * 3} textAnchor="middle" fontFamily={NUM} fontSize={52} fill={c.light} stroke={T.ink} strokeWidth={8} paintOrder="stroke" opacity={1 - tDone / 22}>+1</text>
        )}
      </g>

      {/* floor strip + progress bar */}
      <rect x={0} y={DESK_TOP + 110} width={W} height={LANE_H - DESK_TOP - 110} fill="#08070e" />
      <rect x={40} y={444} width={1000} height={26} rx={13} fill="#14111f" stroke={T.ink} strokeWidth={5} />
      <rect
        x={42} y={446} width={Math.max(0, 996 * progress)} height={22} rx={11} fill={`url(#bar_${w})`}
        style={{ filter: `drop-shadow(0 0 ${8 + (tDone >= 0 && tDone < 10 ? 14 : 0) + dropLight * 30}px ${c.glow})` }}
      />
      {[1, 2, 3, 4, 5, 6, 7, 8, 9].map((i) => <rect key={i} x={40 + i * 100} y={448} width={2} height={18} fill="#000" opacity={0.35} />)}

      {/* drop light pulse + Day 20 tension flicker */}
      {dropLight > 0.01 && <rect x={0} y={0} width={W} height={LANE_H} fill={c.glow} opacity={dropLight * 0.35} style={{ mixBlendMode: "screen" }} />}
      {build > 0 && <rect x={0} y={0} width={W} height={LANE_H} fill={w === "disc" ? "#2a6aff" : w === "focus" ? "#8a3aff" : "#ff2a2a"} opacity={0.05 * build} style={{ mixBlendMode: "screen" }} />}
      {/* 100/100: ring + confetti */}
      {final && bigT < 50 && (
        <g>
          <circle cx={900} cy={190} r={40 + bigT * 14} fill="none" stroke="#fff" strokeWidth={10 * (1 - bigT / 50)} opacity={1 - bigT / 50} />
          {Array.from({ length: 26 }, (_, i) => {
            const ang = rnd(i * 3.3) * Math.PI * 2;
            const v = 8 + rnd(i * 7.1) * 14;
            const x = 900 + Math.cos(ang) * v * bigT;
            const y = 190 + Math.sin(ang) * v * bigT + 0.25 * bigT * bigT;
            return <rect key={i} x={x} y={y} width={12} height={7} fill={["#fff", c.light, YEL, c.main][i % 4]} transform={`rotate(${bigT * 15 + i * 40} ${x} ${y})`} opacity={1 - bigT / 50} />;
          })}
        </g>
      )}
      {/* spotlight dim + divider */}
      {spot > 0 && <rect x={0} y={0} width={W} height={LANE_H} fill="#000" opacity={spot} />}
      <rect x={0} y={LANE_H - 4} width={W} height={4} fill={T.ink} />
      <rect x={0} y={0} width={W} height={2} fill={c.main} opacity={0.4} />
    </g>
  );
};

/* ---------------- screen-space overlays ---------------- */

const outline = (px: number, col = T.ink): React.CSSProperties => ({ WebkitTextStroke: `${px}px ${col}`, paintOrder: "stroke fill", textShadow: `0 ${Math.round(px * 0.8)}px 0 ${col}, 0 0 28px rgba(0,0,0,0.65)` });

const HookText: React.FC<{ f: number }> = ({ f }) => {
  if (f >= 96 && f < TOTAL) {
    if (f >= 96) return null;
  }
  const parts = [
    { at: 0, t: "30 DAYS.", col: CREAM, y: 96 },
    { at: 30, t: "100 TASKS.", col: CREAM, y: 214 },
    { at: 60, t: "WHO WINS?", col: YEL, y: 332 },
  ];
  const out = interpolate(f, [86, 96], [1, 0], clamp);
  return (
    <>
      {parts.map((p) => {
        if (f < p.at) return null;
        const t = f - p.at;
        const s = interpolate(t, [0, 4, 9], [1.7, 0.92, 1], clamp);
        return (
          <div key={p.t} style={{ position: "absolute", left: 0, width: W, top: p.y, textAlign: "center", fontFamily: NUM, fontSize: 118, letterSpacing: 4, color: p.col, opacity: interpolate(t, [0, 2], [0, 1], clamp) * out, transform: `scale(${s})`, ...outline(10) }}>{p.t}</div>
        );
      })}
    </>
  );
};

const DayLabel: React.FC<{ f: number }> = ({ f }) => {
  const sec = SECTIONS.find((s) => f >= s.from && f < s.to);
  if (!sec) return null;
  const t = f - sec.from;
  const s = interpolate(t, [0, 5, 12], [1.8, 0.9, 1], clamp);
  const isDrop = sec.day === 30;
  return (
    <div style={{ position: "absolute", left: 0, width: W, top: 70, textAlign: "center", fontFamily: BANG, fontSize: 132, letterSpacing: 6, color: isDrop ? YEL : CREAM, transform: `scale(${s})`, opacity: interpolate(t, [0, 2], [0, 1], clamp), ...outline(11) }}>
      DAY <span style={{ fontFamily: NUM }}>{sec.day}</span>
    </div>
  );
};

type Word = { w: string; s: number; e: number };
const wordsOf = (id: string, text: string): Word[] => {
  const ws = (WORDS as Record<string, Word[]>)[id];
  if (ws && ws.length) return ws;
  const parts = text.split(" ");
  const len = (VLEN as Record<string, number>)[id] ?? parts.length * 0.35;
  return parts.map((w, i) => ({ w, s: (i / parts.length) * len, e: ((i + 1) / parts.length) * len }));
};
/** 1-3 word chunks (break after punctuation), each word pops in on its spoken time; keyword in yellow. */
const chunksOf = (id: string, text: string) => {
  const timed = wordsOf(id, text);
  const words = text.split(" ");
  const out: { words: string[]; times: number[] }[] = [];
  let cur: { words: string[]; times: number[] } = { words: [], times: [] };
  words.forEach((w, i) => {
    cur.words.push(w);
    cur.times.push(timed[Math.min(i, timed.length - 1)].s);
    if (cur.words.length >= 3 || /[.,?!]$/.test(w) || i === words.length - 1) {
      out.push(cur);
      cur = { words: [], times: [] };
    }
  });
  return out;
};
const Captions: React.FC<{ f: number }> = ({ f }) => {
  const l = LINES.find((x) => {
    const len = (VLEN as Record<string, number>)[x.id] ?? 2;
    return f >= x.from - 3 && f < x.from + len * 30 + 10;
  });
  if (!l || l.id === "fdd-n-00" || l.id === "fdd-n-14") return null;
  const len = (VLEN as Record<string, number>)[l.id] ?? 2;
  const tSec = (f - l.from) / 30;
  const ch = chunksOf(l.id, l.text);
  let k = 0;
  for (let i = 0; i < ch.length; i++) if (tSec >= ch[i].times[0] - 0.1) k = i;
  const c = ch[k];
  const chars = c.words.join(" ").length;
  const size = Math.min(112, Math.floor(980 / (chars * 0.5)));
  const o = interpolate(f, [l.from + len * 30 + 2, l.from + len * 30 + 10], [1, 0], clamp);
  return (
    <div style={{ position: "absolute", left: 30, width: W - 60, top: 236, textAlign: "center", opacity: o, lineHeight: 1 }}>
      {c.words.map((w, i) => {
        const age = (tSec - c.times[i]) * 30;
        const shown = age >= -3 || i === 0;
        const pop = interpolate(age, [-3, 0, 4], [0.8, 1.1, 1], clamp);
        const isKey = l.key && w.toLowerCase().replace(/[^a-z]/g, "").startsWith(l.key);
        return (
          <span key={`${k}_${i}`} style={{ display: "inline-block", margin: "0 12px", fontFamily: BANG, fontSize: size, letterSpacing: 1, color: isKey ? YEL : CREAM, opacity: shown ? 1 : 0, transform: `scale(${pop})`, ...outline(10) }}>
            {w.toUpperCase()}
          </span>
        );
      })}
    </div>
  );
};

const MiniScore: React.FC<{ f: number; z: number }> = ({ f, z }) => {
  const o = interpolate(z, [1.08, 1.16], [0, 1], clamp) * (f >= ENDING ? 0 : 1);
  if (o <= 0) return null;
  return (
    <div style={{ position: "absolute", left: 40, right: 40, top: 372, display: "flex", justifyContent: "space-between", opacity: o }}>
      {ORDER.map((w) => {
        const c = COL[w];
        const n = countAt(w, f);
        const t = f - lastDone(w, f);
        const pop = t >= 0 && t < 10 ? 1 + 0.18 * Math.sin((t / 10) * Math.PI) : 1;
        return (
          <div key={w} style={{ width: 310, padding: "8px 0 6px", borderRadius: 18, border: `4px solid ${c.main}`, background: "rgba(6,5,12,0.85)", boxShadow: `0 0 18px ${c.glow}`, textAlign: "center", transform: `scale(${pop})` }}>
            <div style={{ fontFamily: BANG, fontSize: 30, letterSpacing: 2, color: c.light, lineHeight: 1 }}>{c.name}</div>
            <div style={{ fontFamily: NUM, fontSize: 56, color: CREAM, lineHeight: 1.05 }}>{n}<span style={{ fontSize: 28, color: c.light }}>/100</span></div>
          </div>
        );
      })}
    </div>
  );
};

const Ending: React.FC<{ f: number }> = ({ f }) => {
  if (f < ENDING) return null;
  const t = f - ENDING;
  const out = interpolate(f, [REWIND, REWIND + 10], [1, 0], clamp);
  const card = interpolate(t, [0, 6, 12], [0.4, 1.12, 1], clamp);
  const l1 = interpolate(t, [10, 16], [0, 1], clamp);
  const l2 = interpolate(t, [22, 28], [0, 1], clamp);
  return (
    <div style={{ position: "absolute", inset: 0, opacity: out }}>
      <div style={{ position: "absolute", left: 0, width: W, top: 90, textAlign: "center", lineHeight: 1 }}>
        <div style={{ fontFamily: BANG, fontSize: 116, color: YEL, opacity: l1, transform: `scale(${interpolate(t, [10, 14, 18], [1.5, 0.95, 1], clamp)})`, ...outline(11) }}>CONSISTENCY</div>
        <div style={{ fontFamily: BANG, fontSize: 92, color: CREAM, opacity: l2, transform: `scale(${interpolate(t, [22, 26, 30], [1.5, 0.95, 1], clamp)})`, ...outline(10) }}>BEATS DISTRACTION.</div>
      </div>
      <div style={{ position: "absolute", left: 0, width: W, top: 360, textAlign: "center", transform: `scale(${card})` }}>
        <div style={{ display: "inline-block", padding: "14px 56px 8px", borderRadius: 30, border: `6px solid ${COL.disc.main}`, background: "rgba(4,10,24,0.88)", boxShadow: `0 0 40px ${COL.disc.glow}, inset 0 0 24px ${COL.disc.glow}66` }}>
          <div style={{ fontFamily: BANG, fontSize: 44, letterSpacing: 4, color: COL.disc.light, lineHeight: 1 }}>DISCIPLINE · DAY 30</div>
          <div style={{ fontFamily: NUM, fontSize: 170, color: "#fff", lineHeight: 1.05, textShadow: `0 0 30px ${COL.disc.glow}` }}>100<span style={{ fontSize: 80, color: COL.disc.light }}>/100 ✓</span></div>
        </div>
      </div>
    </div>
  );
};

/* ---------------- film ---------------- */

const SFX = buildSfx(VLEN as Record<string, number>);
const VOICE = LINES.filter((l) => (VLEN as Record<string, number>)[l.id]).map((l) => [l.from, l.from + (VLEN as Record<string, number>)[l.id] * 30] as [number, number]);
const musicVol = (fr: number) => {
  // duck under the narrator (6-frame ramps); a lighter duck on the two hits
  let duck = 0;
  for (const [a, b] of VOICE) duck = Math.max(duck, interpolate(fr, [a - 6, a, b, b + 8], [0, 1, 1, 0], clamp));
  const depth = fr < 96 || (fr >= DROP && fr < DROP + 50) ? 0.78 : 0.74;
  return 1 - depth * duck;
};

export const Scene: React.FC<{ f: number; clean?: boolean }> = ({ f, clean }) => {
  const cam = camAt(f);
  const sh = shakeAt(f);
  const sx = sh ? (rnd(f * 1.3) - 0.5) * 2 * sh : 0;
  const sy = sh ? (rnd(f * 2.1) - 0.5) * 2 * sh : 0;
  const tf = `translate(${540 + sx} ${960 + sy}) scale(${cam.z}) translate(${-cam.cx} ${-cam.cy})`;
  const spotOf = (w: Who) => {
    const s = cam.shot.spot;
    if (!s) return 0;
    if (s === "two") return w === "dist" ? 0.65 : 0;
    return s === w ? 0 : 0.7;
  };
  const dark = cam.shot.dark ?? 0;
  const flash = f >= DROP && f < DROP + 3 ? 0.9 : f >= DONE && f < DONE + 3 ? 0.8 : SECTIONS.some((s) => s.from !== DROP && f >= s.from && f < s.from + 2) ? 0.4 : 0;
  const rew = f >= REWIND ? (f - REWIND) / (TOTAL - REWIND) : 0;

  return (
    <AbsoluteFill style={{ background: "#05040a" }}>
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        <ToonDefs />
        <defs>
          {ORDER.map((w) => (
            <React.Fragment key={w}>
              <linearGradient id={`g_${w}`} x1="0" y1="0" x2="0.4" y2="1">
                <stop offset="0%" stopColor={COL[w].light} />
                <stop offset="45%" stopColor={COL[w].main} />
                <stop offset="100%" stopColor={COL[w].dark} />
              </linearGradient>
              <radialGradient id={`glow_${w}`}>
                <stop offset="0%" stopColor={COL[w].glow} stopOpacity={0.55} />
                <stop offset="40%" stopColor={COL[w].glow} stopOpacity={0.2} />
                <stop offset="100%" stopColor={COL[w].glow} stopOpacity={0} />
              </radialGradient>
              <linearGradient id={`wall_${w}`} x1="0" y1="0" x2="0.3" y2="1">
                <stop offset="0%" stopColor="#07061a" />
                <stop offset="100%" stopColor={COL[w].wall} />
              </linearGradient>
              <linearGradient id={`bar_${w}`} x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stopColor={COL[w].light} />
                <stop offset="100%" stopColor={COL[w].main} />
              </linearGradient>
            </React.Fragment>
          ))}
          <linearGradient id="nightWin" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#0a1030" />
            <stop offset="100%" stopColor="#2a2060" />
          </linearGradient>
          <radialGradient id="glowPhone">
            <stop offset="0%" stopColor="#dfe8ff" stopOpacity={0.45} />
            <stop offset="100%" stopColor="#dfe8ff" stopOpacity={0} />
          </radialGradient>
          <radialGradient id="glowPhoneRed">
            <stop offset="0%" stopColor="#ff4a4a" stopOpacity={0.7} />
            <stop offset="100%" stopColor="#ff4a4a" stopOpacity={0} />
          </radialGradient>
          {ORDER.map((w) => (
            <clipPath key={w} id={`lane_${w}`} clipPathUnits="userSpaceOnUse">
              <rect x={0} y={0} width={W} height={LANE_H} />
            </clipPath>
          ))}
        </defs>
        <g transform={tf}>
          <rect x={-2000} y={-2000} width={5080} height={5920} fill="#05040a" />
          {ORDER.map((w) => (
            <g key={w} transform={`translate(0 ${LANE_Y[w]})`} clipPath={`url(#lane_${w})`}>
              <Lane w={w} f={f} spot={spotOf(w)} z={cam.z} />
            </g>
          ))}
          {/* dust motes */}
          {Array.from({ length: 36 }, (_, i) => {
            const x = rnd(i * 3.7) * W;
            const y = 420 + ((rnd(i * 9.1) * 1440 - f * (0.3 + rnd(i) * 0.6)) % 1440 + 1440) % 1440;
            return <circle key={i} cx={x + Math.sin(f * 0.03 + i) * 12} cy={y} r={1.5 + rnd(i * 5.5) * 2} fill="#fff" opacity={0.08 + 0.1 * rnd(i * 2.2)} />;
          })}
        </g>
        <rect x={0} y={0} width={W} height={H} fill="url(#vignette)" />
        {/* header shade so text reads */}
        <rect x={0} y={0} width={W} height={460} fill="url(#headShade)" />
        <defs>
          <linearGradient id="headShade" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#05040a" stopOpacity={0.92} />
            <stop offset="70%" stopColor="#05040a" stopOpacity={0.55} />
            <stop offset="100%" stopColor="#05040a" stopOpacity={0} />
          </linearGradient>
        </defs>
      </svg>
      {dark > 0 && <AbsoluteFill style={{ background: "#000", opacity: dark * 0.6 }} />}
      {rew > 0 && (
        <AbsoluteFill style={{ opacity: Math.sin(rew * Math.PI) * 0.8 }}>
          {Array.from({ length: 7 }, (_, i) => (
            <div key={i} style={{ position: "absolute", left: 0, width: W, top: ((rnd(i + Math.floor(f / 2)) * H) | 0), height: 8 + rnd(i * 3) * 30, background: i % 2 ? "rgba(255,255,255,0.25)" : "rgba(155,92,255,0.35)" }} />
          ))}
          <div style={{ position: "absolute", top: 900, width: W, textAlign: "center", fontFamily: NUM, fontSize: 110, color: "#fff", ...outline(8) }}>◀◀</div>
        </AbsoluteFill>
      )}

      {!clean && (
        <>
          <HookText f={f} />
          {f < ENDING && <DayLabel f={f} />}
          <Captions f={f} />
          <MiniScore f={f} z={cam.z} />
          <Ending f={f} />
        </>
      )}
      {flash > 0 && <AbsoluteFill style={{ background: "#fff", opacity: flash }} />}
    </AbsoluteFill>
  );
};

export const FddShort: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <Scene f={f} />
      <Audio src={staticFile("music/blade_fury_fdd_cue.wav")} volume={musicVol} />
      {SFX.map((s, i) => (
        <Sequence key={i} from={s.at} layout="none">
          <Audio src={staticFile(`${s.dir ?? "sfx"}/${s.file}.wav`)} volume={s.volume} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
