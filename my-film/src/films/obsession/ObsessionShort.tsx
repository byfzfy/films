import React from "react";
import { AbsoluteFill, Easing, Sequence, getInputProps, interpolate, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/google-fonts/Bangers";
import { loadFont as loadAnton } from "@remotion/google-fonts/Anton";
import { Skin, SkinFigure, SkinFigureProps } from "../../components/SkinFigure";
import { rnd } from "../far/art";
import MOUTH from "./mouth.json";
import { FloorPool, Glow, Ground, Hills, Moon, Stars, Sun, T, ToonDefs } from "../far/toon";
import {
  Atmo, BLANKET, CARDS, CHAR_LINES, COLLAPSE, Cam, GROUND, NARRATOR, OVERTAKE, SHOTS, TITLE_AT, TOTAL, TOWER_DX, X, bf, buildSfx, counts, dayAt,
} from "./timeline";

export const OBSESSION_FRAMES = TOTAL;
const { fontFamily } = loadFont();
const { fontFamily: NUM } = loadAnton();
const W = 1080;
const H = 1920;
const CREAM = "#fffaf0";
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

type Who = "obs" | "disc" | "mot";
const COL: Record<Who, { name: string; main: string; light: string; dark: string; glow: string }> = {
  obs: { name: "OBSESSION", main: "#ff4a4a", light: "#ffb0a0", dark: "#8a1420", glow: "#ff3a3a" },
  disc: { name: "DISCIPLINE", main: "#4a9cff", light: "#bfe0ff", dark: "#1e4a9a", glow: "#4aa8ff" },
  mot: { name: "MOTIVATION", main: "#4fd45e", light: "#c4ffb8", dark: "#1e6a30", glow: "#5aff7a" },
};

const skin = (w: Who, glow = true): Skin => ({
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
  glow: glow ? COL[w].glow : undefined,
});

const ATMO: Record<Atmo, { top: string; mid: string; low: string; far: string; near: string; rim: string }> = {
  dusk: { top: "#0c0e36", mid: "#3a1a58", low: "#a83a4a", far: "#24123e", near: "#321650", rim: "#e87a6a" },
  night: { top: "#050818", mid: "#0f1442", low: "#1e1a5a", far: "#121038", near: "#1a1650", rim: "#4a50b0" },
  storm: { top: "#04050c", mid: "#0a0e20", low: "#141a34", far: "#0c1024", near: "#121832", rim: "#3a4a8a" },
  dawn: { top: "#10163e", mid: "#3a2468", low: "#c85a3a", far: "#2a1a4e", near: "#3a2058", rim: "#ff9a6a" },
};

const ease = Easing.inOut(Easing.cubic);
const shotAt = (f: number) => SHOTS.find((s) => f >= s.from && f < s.to) ?? SHOTS[SHOTS.length - 1];
const camAt = (f: number): Cam & { drain: number; atmo: Atmo } => {
  const s = shotAt(f);
  const k = ease(Math.min(1, Math.max(0, (f - s.from) / (s.to - s.from))));
  const z = s.a.z + (s.b.z - s.a.z) * k;
  return { cx: s.a.cx + (s.b.cx - s.a.cx) * k, cy: s.free ? s.a.cy + (s.b.cy - s.a.cy) * k : GROUND - 490 / z, z, drain: s.drain[0] + (s.drain[1] - s.drain[0]) * k, atmo: s.atmo };
};

/* ---------- character acting ---------- */

/** Lift a brick overhead and slam it onto the tower: arm angle, squash, and whether the brick is in hand. */
const work = (f: number, period: number, phase = 0) => {
  const p = (((f + phase) % period) + period) % period / period;
  const up = p < 0.45 ? interpolate(p, [0, 0.45], [20, 168]) : p < 0.55 ? interpolate(p, [0.45, 0.55], [168, 95]) : interpolate(p, [0.55, 1], [95, 20]);
  const sy = p > 0.45 && p < 0.62 ? 0.9 : p > 0.62 && p < 0.72 ? 1.04 : 1;
  return { armR: up, armL: up * 0.85, sy, sx: 2 - sy, hold: p < 0.5 };
};
const walk = (f: number, speed = 0.45) => ({ legL: 30 + Math.sin(f * speed) * 26, legR: 30 - Math.sin(f * speed) * 26, liftL: Math.max(0, Math.sin(f * speed)) * 18, liftR: Math.max(0, -Math.sin(f * speed)) * 18, armL: 12 - Math.sin(f * speed) * 22, armR: 12 + Math.sin(f * speed) * 22, lean: 8 });

const Brick: React.FC<{ w: Who; k?: number }> = ({ w, k = 1 }) => (
  <g transform={`scale(${k})`}>
    <rect x={-30} y={-16} width={60} height={30} rx={5} fill={COL[w].main} stroke={T.ink} strokeWidth={5} />
    <rect x={-24} y={-11} width={36} height={6} rx={3} fill={COL[w].light} opacity={0.8} />
  </g>
);

type Fig = { props: Omit<SkinFigureProps, "frame" | "kind" | "skin">; opacity: number; skinGlow: boolean; sweat?: number; flip?: boolean; clipGround?: boolean };

const obsFig = (f: number): Fig => {
  const x = X.obs;
  if (f >= COLLAPSE) {
    const t = f - COLLAPSE;
    const fall = interpolate(t, [0, 14], [0, 1], { ...clamp, easing: Easing.in(Easing.quad) });
    const bounce = t > 14 && t < 22 ? Math.sin(((t - 14) / 8) * Math.PI) * 10 : 0;
    return {
      props: { x: x - fall * 20, y: GROUND - fall * 44 - bounce, lean: -88 * fall, armL: interpolate(fall, [0, 1], [168, 12]), armR: interpolate(fall, [0, 1], [168, 16]), brow: 0.6, mouth: -0.3, eyeOpen: t < 10 ? 0.6 : 0, legSpread: 18, breath: 0.4 },
      opacity: 1,
      skinGlow: false,
      clipGround: true,
    };
  }
  const late = f >= bf(64);
  const w = work(f, late ? 16 : 12);
  const jitter = late ? (rnd(f * 0.7) - 0.5) * 6 : 0;
  const eye = late ? (rnd(Math.floor(f / 5)) > 0.7 ? 0.5 : 1.1) : 1.25;
  return {
    props: { x: x + jitter, y: GROUND, armL: w.armL, armR: w.armR, sx: w.sx, sy: w.sy, brow: late ? -0.4 : -0.9, mouth: f < bf(48) ? 0.7 : -0.6, eyeOpen: eye, look: 0.6, legSpread: 36, breath: 2.2, holdR: w.hold ? <Brick w="obs" /> : undefined },
    opacity: 1,
    skinGlow: true,
    sweat: f >= bf(60) ? 1 : 0,
  };
};

const discFig = (f: number): Fig => {
  const base = X.disc;
  const [w0, w1] = BLANKET.walkTo;
  const [l0, l1] = BLANKET.lay;
  const [b0, b1] = BLANKET.walkBack;
  const blanketX = X.obs - 530;
  if (f >= w0 && f < b1) {
    if (f < w1) {
      const x = interpolate(f, [w0, w1], [base, blanketX], { easing: Easing.inOut(Easing.sin) });
      return { props: { x, y: GROUND, ...walk(f), look: 1, brow: 0.3, mouth: -0.1, holdR: <g transform="rotate(-20)"><rect x={-30} y={-22} width={60} height={34} rx={8} fill="#2f6fd6" stroke={T.ink} strokeWidth={5} /></g> }, opacity: 1, skinGlow: true };
    }
    if (f < b0) {
      const k = interpolate(f, [l0, l0 + 14, l1 - 6, l1], [0, 1, 1, 0], clamp);
      return { props: { x: blanketX, y: GROUND, lean: 22 * k, armL: 60 + 50 * k, armR: 60 + 60 * k, brow: 0.5, mouth: 0.2, look: 1, legSpread: 40 }, opacity: 1, skinGlow: true };
    }
    const x = interpolate(f, [b0, b1], [blanketX, base], { easing: Easing.inOut(Easing.sin) });
    return { props: { x, y: GROUND, ...walk(f), look: 1, mouth: 0.25 }, opacity: 1, skinGlow: true, flip: true };
  }
  // shot 3: works, then sits to rest by the lamp
  if (f >= bf(20) + 70 && f < bf(30) + 40) {
    const sit = interpolate(f, [bf(20) + 70, bf(20) + 86], [0, 1], clamp);
    return { props: { x: base - 40 * sit, y: GROUND, sy: 1 - 0.18 * sit, legSpread: 30 + 34 * sit, armL: 14, armR: 14, eyeOpen: f > bf(20) + 100 ? 0 : 1, mouth: 0.3, brow: 0.2, breath: 0.6 }, opacity: 1, skinGlow: true };
  }
  const cyc = (f % 45) / 45;
  const w = cyc < 0.66 ? work(f % 45, 30) : { armR: 16, armL: 14, sy: 1, sx: 1, hold: false };
  return { props: { x: base, y: GROUND, armL: w.armL, armR: w.armR, sx: w.sx, sy: w.sy, brow: 0.05, mouth: 0.35, look: 0.5, breath: 0.9, holdR: w.hold ? <Brick w="disc" /> : undefined }, opacity: 1, skinGlow: true };
};

const motFig = (f: number): Fig => {
  const base = X.mot;
  const q = bf(40);
  if (f < q) {
    const w = work(f, 10);
    return { props: { x: base, y: GROUND, armL: w.armL, armR: w.armR, sx: w.sx, sy: w.sy, mouth: 1, brow: 0.4, look: 0.5, breath: 1.6, holdR: w.hold ? <Brick w="mot" /> : undefined }, opacity: 1, skinGlow: true };
  }
  const t = f - q;
  if (t < 30) {
    return { props: { x: base, y: GROUND, armL: 70, armR: t < 16 ? 40 : 75, mouth: -0.5, brow: 0.6, eyeOpen: 0.6, look: -0.6, holdR: t < 16 ? <Brick w="mot" /> : undefined }, opacity: 1, skinGlow: true };
  }
  const x = base - (t - 30) * 9;
  return { props: { x, y: GROUND, ...walk(f), look: 1, mouth: -0.3, brow: 0.5 }, opacity: interpolate(t, [30, 60], [1, 0], clamp), skinGlow: false, flip: true };
};

/* ---------- world pieces ---------- */

const ROW = 46;
const MAXH = 2300;
const Tower: React.FC<{ x: number; who: Who; count: number; dim?: number; frame: number; wobble?: number; crown?: number }> = ({ x, who, count, dim = 0, frame, wobble = 0, crown = 0 }) => {
  const h = Math.sqrt(count / 7340) * MAXH;
  const rows = Math.max(1, Math.floor(h / ROW));
  const c = COL[who];
  const els: React.ReactNode[] = [];
  for (let i = 0; i < rows; i++) {
    const y = GROUND - (i + 1) * ROW;
    const sway = wobble ? Math.sin(frame * 0.6 + i * 0.3) * wobble * (i / rows) * 10 : 0;
    const segs = i % 2 === 0 ? [[-76, 0], [0, 76]] : [[-76, -38], [-38, 38], [38, 76]];
    const top = i >= rows - 3;
    for (const [a, b] of segs) {
      els.push(
        <g key={`${i}_${a}`} transform={`translate(${x + sway} 0)`}>
          <rect x={a + 2} y={y + 2} width={b - a - 4} height={ROW - 4} rx={6} fill={top ? c.light : c.main} stroke={T.ink} strokeWidth={5} />
          <rect x={a + 8} y={y + 7} width={Math.max(6, (b - a) * 0.5)} height={6} rx={3} fill="#fff" opacity={0.35} />
        </g>,
      );
    }
  }
  const topY = GROUND - rows * ROW;
  return (
    <g style={{ filter: dim ? `saturate(${1 - dim}) brightness(${1 - dim * 0.55})` : undefined }}>
      <ellipse cx={x} cy={topY} rx={300} ry={300} fill={`url(#glow_${who})`} opacity={(1 - dim) * 0.9} style={{ mixBlendMode: "screen" }} />
      {els}
      {crown > 0 && (
        <g transform={`translate(${x} ${topY - ROW / 2}) scale(${crown})`}>
          <ellipse rx={160} ry={160} fill={`url(#glow_${who})`} style={{ mixBlendMode: "screen" }} />
          <rect x={-38} y={-ROW / 2 + 2} width={76} height={ROW - 4} rx={6} fill="#fff" stroke={T.ink} strokeWidth={5} />
        </g>
      )}
      <ellipse cx={x} cy={GROUND + 4} rx={170} ry={26} fill={`url(#glow_${who})`} opacity={(1 - dim) * 0.8} style={{ mixBlendMode: "screen" }} />
    </g>
  );
};

const Lamp: React.FC<{ x: number; light: number; frame: number }> = ({ x, light, frame }) => {
  const fl = light * (0.93 + 0.07 * Math.sin(frame * 0.4));
  return (
    <g>
      <Glow cx={x} cy={GROUND - 330} r={320} kind="warm" opacity={fl} />
      <FloorPool cx={x} y={GROUND} w={260} amount={fl} />
      <rect x={x - 9} y={GROUND - 320} width={18} height={320} rx={6} fill="#2a2030" stroke={T.ink} strokeWidth={6} />
      <path d={`M ${x - 34} ${GROUND - 318} L ${x + 34} ${GROUND - 318} L ${x + 22} ${GROUND - 360} L ${x - 22} ${GROUND - 360} Z`} fill="#3a2a40" stroke={T.ink} strokeWidth={6} strokeLinejoin="round" />
      <circle cx={x} cy={GROUND - 306} r={15} fill={fl > 0.15 ? "#ffd36a" : "#4a3a3a"} stroke={T.ink} strokeWidth={5} opacity={0.4 + 0.6 * Math.min(1, fl * 1.4)} />
    </g>
  );
};

const Blanket: React.FC<{ k: number }> = ({ k }) => {
  if (k <= 0) return null;
  const x = X.obs - 20;
  const y = GROUND - 8;
  return (
    <g transform={`translate(${x} ${y}) scale(1 ${k})`}>
      <path d="M -250 0 C -256 -96, -200 -132, -120 -126 C -40 -122, 40 -138, 96 -110 C 140 -88, 146 -40, 140 0 Z" fill="#2f6fd6" stroke={T.ink} strokeWidth={7} strokeLinejoin="round" />
      <path d="M -210 -60 C -150 -80, -60 -72, 40 -84" fill="none" stroke="#7ab8ff" strokeWidth={7} strokeLinecap="round" opacity={0.7} />
      <path d="M -170 -30 L -170 -6 M -60 -40 L -60 -6 M 50 -50 L 50 -6" stroke="#1e4a9a" strokeWidth={5} opacity={0.6} />
    </g>
  );
};

/* ---------- screen-space UI ---------- */

const outline = (px: number, col = T.ink): React.CSSProperties => ({ WebkitTextStroke: `${px}px ${col}`, paintOrder: "stroke fill", textShadow: `0 ${px}px 0 ${col}, 0 0 24px rgba(0,0,0,0.6)` });

const Tag: React.FC<{ x: number; y: number; who: Who; count: number; frozen?: boolean; quit?: boolean; frame: number; k: number }> = ({ x, y, who, count, frozen, quit, frame, k }) => {
  const c = COL[who];
  const blink = frozen && Math.floor(frame / 8) % 2 === 0;
  const border = quit ? "#6a6470" : frozen ? (blink ? "#ff2a2a" : "#5a1a1a") : c.main;
  const s = 0.75 + 0.35 * Math.min(1.2, k);
  return (
    <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%, -100%) scale(${s})`, transformOrigin: "50% 100%", textAlign: "center", fontFamily, lineHeight: 1 }}>
      <div style={{ padding: "8px 18px 6px", borderRadius: 14, border: `4px solid ${border}`, background: "rgba(8,6,16,0.82)", boxShadow: quit ? "none" : `0 0 18px ${border}, inset 0 0 12px ${border}55` }}>
        <div style={{ fontSize: 24, letterSpacing: 2, color: quit ? "#8a8494" : c.light }}>{quit ? `${c.name} · QUIT` : c.name}</div>
        <div style={{ fontFamily: NUM, fontSize: 46, marginTop: 2, color: quit ? "#8a8494" : frozen ? "#ff8a8a" : CREAM }}>{count.toLocaleString("en-US")}</div>
      </div>
    </div>
  );
};

const NarratorText: React.FC<{ frame: number; l: { from: number; to: number; text: string } }> = ({ frame, l }) => {
  const o = interpolate(frame, [l.from, l.from + 8, l.to - 8, l.to], [0, 1, 1, 0], clamp);
  if (o <= 0) return null;
  return <div style={{ position: "absolute", left: 60, width: W - 120, top: 250, textAlign: "center", opacity: o }}><span style={{ fontFamily, fontSize: 64, color: CREAM, padding: "4px 22px", borderRadius: 18, background: "rgba(5,4,12,0.78)", ...outline(8) }}>{l.text}</span></div>;
};

const CharText: React.FC<{ frame: number; l: { from: number; to: number; text: string }; x: number; y: number; col: string }> = ({ frame, l, x, y, col }) => {
  const o = interpolate(frame, [l.from, l.from + 6, l.to - 6, l.to], [0, 1, 1, 0], clamp);
  if (o <= 0) return null;
  const pop = interpolate(frame, [l.from, l.from + 6, l.from + 10], [0.7, 1.12, 1], clamp);
  return (
    <div style={{ position: "absolute", left: Math.min(W - 520, Math.max(40, x - 240)), width: 480, top: y, textAlign: "center", fontFamily, fontSize: 56, color: col, opacity: o, transform: `scale(${pop})`, ...outline(7) }}>
      <span style={{ padding: "4px 18px", borderRadius: 16, background: "rgba(5,4,12,0.8)" }}>{l.text}</span>
    </div>
  );
};

const DayText: React.FC<{ frame: number; day: number; changedAt: number }> = ({ frame, day, changedAt }) => {
  const t = frame - changedAt;
  const pop = t >= 0 && t < 16 ? 1 + 0.4 * Math.sin((t / 16) * Math.PI) * (1 - t / 16) : 1;
  return <div style={{ position: "absolute", left: 0, width: W, top: 78, textAlign: "center", fontFamily, fontSize: 132, letterSpacing: 4, color: CREAM, transform: `scale(${pop})`, transformOrigin: "50% 50%", ...outline(10) }}>DAY <span style={{ fontFamily: NUM }}>{day.toLocaleString("en-US")}</span></div>;
};

const BigScore: React.FC<{ frame: number }> = ({ frame }) => {
  const f0 = OVERTAKE[0] - 10;
  if (frame < f0 || frame >= TITLE_AT) return null;
  const o = interpolate(frame, [f0, f0 + 10, TITLE_AT - 10, TITLE_AT], [0, 1, 1, 0], clamp);
  const c = counts(dayAt(frame));
  const passed = c.disc > c.obs;
  const pop = passed ? interpolate(frame, [OVERTAKE[0] + 38, OVERTAKE[0] + 44, OVERTAKE[0] + 52], [1, 1.25, 1.08], clamp) : 1;
  return (
    <div style={{ position: "absolute", left: 0, width: W, top: 360, textAlign: "center", fontFamily, opacity: o, lineHeight: 1.05 }}>
      <div style={{ fontSize: 66, color: "#c86a6a", ...outline(7) }}>OBSESSION <span style={{ fontFamily: NUM }}>{c.obs.toLocaleString("en-US")}</span></div>
      <div style={{ fontSize: 96, color: passed ? "#bfe0ff" : CREAM, transform: `scale(${pop})`, ...outline(9) }}>DISCIPLINE <span style={{ fontFamily: NUM }}>{c.disc.toLocaleString("en-US")}</span></div>
    </div>
  );
};

const DaysLater: React.FC<{ frame: number }> = ({ frame }) => {
  const c = CARDS.find((k) => frame >= k.from && frame < k.to);
  if (!c) return null;
  const t = frame - c.from;
  const len = c.to - c.from;
  const o = t < len ? 1 : 0;
  const pop = interpolate(t, [0, 5, 9], [0.6, 1.12, 1], clamp);
  return (
    <AbsoluteFill style={{ background: "#07060e", opacity: o, justifyContent: "center", alignItems: "center", textAlign: "center", fontFamily }}>
      <div style={{ transform: `scale(${pop})`, lineHeight: 0.95 }}>
        <div style={{ fontFamily: NUM, fontSize: 300, color: "#fff", ...outline(10) }}>{c.n}</div>
        <div style={{ fontSize: 96, letterSpacing: 6, color: CREAM }}>DAYS LATER</div>
        <div style={{ fontSize: 50, marginTop: 26, color: "#ff6a6a", textShadow: "0 0 18px #ff3a3a" }}>{c.tag}</div>
      </div>
    </AbsoluteFill>
  );
};

const Title: React.FC<{ frame: number }> = ({ frame }) => {
  const t = frame - TITLE_AT;
  if (t < 0) return null;
  const word = "PACE";
  const typed = Math.max(0, Math.min(word.length, Math.floor((t - 8) / 7) + 1));
  const ul = interpolate(t, [8 + word.length * 7, 8 + word.length * 7 + 16], [0, 1], clamp);
  const l1 = interpolate(t, [50, 62], [0, 1], clamp);
  const l2 = interpolate(t, [66, 78], [0, 1], clamp);
  const out = interpolate(t, [92, 117], [0, 1], clamp);
  const wave = Array.from({ length: 61 }, (_, i) => `${i ? "L" : "M"} ${(i / 60) * 1000} ${12 + Math.sin((i / 60) * Math.PI * 6 - t * 0.35) * 7}`).join(" ");
  return (
    <AbsoluteFill style={{ background: "#07060e" }}>
      <div style={{ position: "absolute", top: 640, width: W, textAlign: "center" }}>
        <div style={{ display: "inline-block", position: "relative", fontFamily, fontSize: 300, letterSpacing: 14, color: "#fff", lineHeight: 1 }}>
          {word.split("").map((ch, i) => (
            <span key={i} style={{ opacity: i < typed ? 1 : 0 }}>{ch}</span>
          ))}
          <svg viewBox="0 0 1000 24" preserveAspectRatio="none" style={{ position: "absolute", left: 0, bottom: -30, width: "100%", height: 26, overflow: "visible" }}>
            <path d={wave} fill="none" stroke="#9b73ff" strokeWidth={8} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - ul} style={{ filter: "drop-shadow(0 0 10px #9b73ff)" }} />
          </svg>
        </div>
      </div>
      <div style={{ position: "absolute", top: 1040, width: W, textAlign: "center", fontFamily, fontSize: 72, color: "#fff", opacity: l1 }}>Obsession burns bright.</div>
      <div style={{ position: "absolute", top: 1130, width: W, textAlign: "center", fontFamily, fontSize: 64, color: "#9fd4ff", opacity: l2, textShadow: "0 0 16px #4aa8ff" }}>Discipline burns long.</div>
      <AbsoluteFill style={{ background: "#000", opacity: out }} />
    </AbsoluteFill>
  );
};

/* ---------- film ---------- */

const SFX = buildSfx();
/** Lip sync: mouth opening 0..1 per frame, from each character line's voice envelope (mouth.json). */
const mouthOpen = (who: Who, f: number) => {
  const l = CHAR_LINES.find((c) => c.who === who && f >= c.from + 8 && f < c.from + 8 + ((MOUTH as Record<string, number[]>)[c.voice]?.length ?? 0));
  return l ? (MOUTH as Record<string, number[]>)[l.voice][f - l.from - 8] ?? 0 : 0;
};
/** Reference song only in the private preview: render with --props='{"noMusic":true}' for the upload stem (song added in the YouTube Shorts editor). */
const MUSIC = !(getInputProps() as { noMusic?: boolean }).noMusic;
const VOICE_SPANS = SFX.filter((s) => s.dir === "voice").map((s) => s.at);

export const Scene: React.FC<{ f: number }> = ({ f }) => {
  const cam = camAt(f);
  const shakeT = f - COLLAPSE - 14;
  const shake = shakeT >= 0 && shakeT < 16 ? (1 - shakeT / 16) * 22 : 0;
  const sx = shake ? (rnd(f * 1.3) - 0.5) * 2 * shake : 0;
  const sy = shake ? (rnd(f * 2.1) - 0.5) * 2 * shake : 0;
  const z = cam.z;
  const tf = `translate(${540 + sx} ${960 + sy}) scale(${z}) translate(${-cam.cx} ${-cam.cy})`;
  const proj = (wx: number, wy: number) => ({ x: 540 + (wx - cam.cx) * z + sx, y: 960 + (wy - cam.cy) * z + sy });
  const a = ATMO[cam.atmo];
  const day = dayAt(f);
  const c = counts(day);
  const groundY = proj(0, GROUND).y;

  let changedAt = -100;
  for (let k = f; k > f - 20 && k > 0; k--) if (Math.floor(dayAt(k)) !== Math.floor(dayAt(k - 1))) { changedAt = k; break; }

  const obs = obsFig(f);
  const disc = discFig(f);
  const mot = motFig(f);
  const obsGlow = f >= COLLAPSE ? interpolate(f, [COLLAPSE, COLLAPSE + 40], [1, 0.12], clamp) : f >= bf(64) ? 0.7 + 0.3 * (rnd(Math.floor(f / 3)) > 0.4 ? 1 : 0.2) : interpolate(f, [0, bf(60)], [0.75, 1.25], clamp);
  const lampObs = f < bf(48) + 30 ? 1 : interpolate(f, [bf(48) + 30, bf(48) + 150], [1, 0.05], clamp);
  const lampDisc = f >= bf(20) + 60 && f < bf(30) ? 1 : 0.55;
  const blanketK = interpolate(f, [BLANKET.lay[0] + 4, BLANKET.lay[0] + 24], [0, 1], clamp);
  const sunUp = cam.atmo === "dawn";

  const figure = (who: Who, fg: Fig) =>
    fg.opacity > 0 && (
      <g opacity={fg.opacity}>
        <g clipPath={fg.clipGround ? "url(#aboveGround)" : undefined}>
          <g transform={fg.flip ? `translate(${2 * fg.props.x} 0) scale(-1 1)` : undefined}>
            <SkinFigure
              kind="ember"
              skin={skin(who, fg.skinGlow)}
              frame={f}
              {...fg.props}
              headExtra={
                mouthOpen(who, f) > 0.05 ? (
                  <ellipse cx={(fg.props.look ?? 0) * 8} cy={-254} rx={13 + 7 * mouthOpen(who, f)} ry={3 + 16 * mouthOpen(who, f)} fill="#2a0a10" stroke={T.ink} strokeWidth={4} />
                ) : undefined
              }
            />
          </g>
        </g>
        {fg.sweat ? (
          <g transform={`translate(${fg.props.x + 70} ${GROUND - 360 + ((f * 3) % 40)})`} opacity={1 - ((f * 3) % 40) / 40}>
            <path d="M 0 -18 C 10 -4, 12 8, 0 12 C -12 8, -10 -4, 0 -18 Z" fill="#bfe8ff" stroke={T.ink} strokeWidth={4} />
          </g>
        ) : null}
      </g>
    );

  const tagFor = (who: Who, fg: Fig, count: number, extra: { frozen?: boolean; quit?: boolean } = {}) => {
    if (fg.opacity <= 0.05 && !extra.quit) return null;
    if (who === "obs" && (f >= BLANKET.walkTo[0] || (f >= COLLAPSE && f < COLLAPSE + 24))) return null;
    if (f >= OVERTAKE[0] - 10) return null;
    const down = who === "obs" && f >= COLLAPSE;
    const fx = down ? X.obs - 120 : fg.props.x;
    const p = proj(fx, GROUND - (down ? 230 : 430));
    if (p.x < 30 || p.x > W - 30 || p.y < 150 || p.y > H - 200) return null;
    return <Tag key={who} x={Math.min(W - 170, Math.max(170, p.x))} y={p.y} who={who} count={count} frame={f} k={z} {...extra} />;
  };

  return (
    <AbsoluteFill>
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        <ToonDefs />
        <defs>
          <clipPath id="aboveGround" clipPathUnits="userSpaceOnUse">
            <rect x={-3000} y={-4000} width={9000} height={4000 + GROUND - 2} />
          </clipPath>
          <linearGradient id="skyO" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor={a.top} />
            <stop offset="60%" stopColor={a.mid} />
            <stop offset="100%" stopColor={a.low} />
          </linearGradient>
          {(Object.keys(COL) as Who[]).map((w) => (
            <React.Fragment key={w}>
              <linearGradient id={`g_${w}`} x1="0" y1="0" x2="0.4" y2="1">
                <stop offset="0%" stopColor={COL[w].light} />
                <stop offset="45%" stopColor={COL[w].main} />
                <stop offset="100%" stopColor={COL[w].dark} />
              </linearGradient>
              <radialGradient id={`glow_${w}`}>
                <stop offset="0%" stopColor={COL[w].glow} stopOpacity={0.7} />
                <stop offset="40%" stopColor={COL[w].glow} stopOpacity={0.25} />
                <stop offset="100%" stopColor={COL[w].glow} stopOpacity={0} />
              </radialGradient>
            </React.Fragment>
          ))}
        </defs>

        {/* background (drains of colour as Obsession takes over) */}
        <g style={{ filter: cam.drain < 0.99 ? `saturate(${cam.drain}) brightness(${0.4 + 0.6 * cam.drain})` : undefined }}>
          <rect x={0} y={0} width={W} height={H} fill="url(#skyO)" />
          {cam.atmo !== "dawn" && <Stars frame={f} seed={7} count={60} w={W} h={H * 0.6} />}
          {cam.atmo === "night" && <Moon x={820} y={330} k={1.3} />}
          {sunUp && <Sun x={300} y={groundY - 210 - interpolate(f, [bf(68), bf(78)], [0, 90], clamp)} r={70} />}
          <Hills y={groundY + 4} scroll={cam.cx * 0.18 * z} color={a.far} rim={a.rim} minH={220} maxH={420} seed={3} w={W} />
          <Hills y={groundY + 4} scroll={cam.cx * 0.4 * z + 300} color={a.near} rim={a.rim} minH={90} maxH={210} seed={9} w={W} />
          <g transform={tf}>
            <g transform="translate(-1400 0)">
              <Ground y={GROUND} scroll={0} w={5200} h={GROUND + 1500} />
            </g>
          </g>
        </g>

        {/* world */}
        <g transform={tf}>
          <Lamp x={X.disc - 270} light={lampDisc} frame={f} />
          <Lamp x={X.obs - 260} light={lampObs} frame={f} />
          <Tower x={X.mot + TOWER_DX} who="mot" count={c.mot} dim={f >= bf(40) + 30 ? 0.65 : 0} frame={f} />
          <Tower x={X.disc + TOWER_DX} who="disc" count={c.disc} frame={f} crown={interpolate(f, [OVERTAKE[0] + 38, OVERTAKE[0] + 44, OVERTAKE[0] + 50], [0, 1.25, 1], clamp)} />
          <Tower x={X.obs + TOWER_DX} who="obs" count={c.obs} dim={f >= COLLAPSE ? interpolate(f, [COLLAPSE, COLLAPSE + 30], [0, 0.6], clamp) : 0} frame={f} wobble={f >= bf(64) && f < COLLAPSE ? 1 : 0} />
          <Glow cx={obs.props.x} cy={GROUND - 220} r={460} kind="warm" opacity={0} />
          <ellipse cx={X.obs} cy={GROUND - 200} rx={520} ry={520} fill="url(#glow_obs)" opacity={obsGlow * 0.85} style={{ mixBlendMode: "screen" }} />
          <ellipse cx={X.disc} cy={GROUND - 200} rx={380} ry={380} fill="url(#glow_disc)" opacity={0.5} style={{ mixBlendMode: "screen" }} />
          {figure("mot", mot)}
          {figure("disc", disc)}
          {f >= COLLAPSE && f < COLLAPSE + 30 && (
            <g transform={`translate(${X.obs + 60 + (f - COLLAPSE) * 3} ${Math.min(GROUND - 16, GROUND - 400 + ((f - COLLAPSE) ** 2) * 2.2)}) rotate(${(f - COLLAPSE) * 18})`}>
              <Brick w="obs" k={1.2} />
            </g>
          )}
          {figure("obs", obs)}
          <Blanket k={blanketK} />
        </g>

        <rect x={0} y={0} width={W} height={H} fill="url(#vignette)" />
      </svg>

      {/* floating tags */}
      {tagFor("mot", mot, c.mot, { quit: f >= bf(40) + 30 })}
      {tagFor("disc", disc, c.disc)}
      {tagFor("obs", obs, c.obs, { frozen: f >= COLLAPSE + 14 })}

      {/* collapse flash */}
      {f >= COLLAPSE + 14 && f < COLLAPSE + 18 && <AbsoluteFill style={{ background: "#fff", opacity: 0.9 }} />}

      {NARRATOR.map((l, i) => <NarratorText key={i} frame={f} l={l} />)}
      {CHAR_LINES.map((l, i) => {
        const fg = l.who === "obs" ? obs : l.who === "disc" ? disc : mot;
        const p = proj(fg.props.x, GROUND - 640);
        return <CharText key={i} frame={f} l={l} x={p.x} y={Math.max(330, p.y - 120)} col={COL[l.who ?? "obs"].light} />;
      })}
      <BigScore frame={f} />
      <DaysLater frame={f} />
      {!CARDS.some((k) => f >= k.from && f < k.to) && <DayText frame={f} day={Math.floor(day)} changedAt={changedAt} />}
    </AbsoluteFill>
  );
};

export const ObsessionShort: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      {f < TITLE_AT ? <Scene f={f} /> : <Title frame={f} />}
      <div style={{ position: "absolute", left: 0, top: 0, width: W, height: 60, background: "#000" }} />
      <div style={{ position: "absolute", left: 0, bottom: 0, width: W, height: 60, background: "#000" }} />
      {MUSIC && <Audio
        src={staticFile("music/ref_ya_ne_schastliv_cue.wav")}
        volume={(fr) => (fr >= COLLAPSE + 10 && fr < bf(98) ? 0.14 : fr >= bf(98) && fr < bf(98) + 20 ? 0.14 + ((fr - bf(98)) / 20) * 0.86 : VOICE_SPANS.some((v) => fr >= v - 4 && fr < v + 80) ? 0.55 : 1.0)}
      />}
      {/* ambience bed per shot: night drone, dawn birds */}
      {SHOTS.map((sh, i) => (
        <Sequence key={`amb${i}`} from={sh.from} durationInFrames={sh.to - sh.from} layout="none">
          <Audio src={staticFile(sh.atmo === "dawn" ? "sfx/birds.wav" : "sfx/drone.wav")} loop volume={sh.atmo === "dawn" ? 0.16 : sh.atmo === "storm" ? 0.16 : 0.1} />
        </Sequence>
      ))}
      {SFX.map((s, i) => (
        <Sequence key={i} from={s.at} layout="none">
          <Audio src={staticFile(`${s.dir ?? "sfx"}/${s.file}.wav`)} volume={s.volume} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
