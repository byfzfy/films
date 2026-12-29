import React from "react";
import { AbsoluteFill, interpolate, Easing, useCurrentFrame, staticFile, Sequence } from "remotion";
import { Audio } from "@remotion/media";
import { T, ToonDefs, Glow, FloorPool, Stars, Tree } from "../far/toon";
import VIS from "./visemes.json";

/**
 * STYLE C — professional 2D. "The One Who Stayed" (same 18 s scene as the Blender prototypes A/B/D).
 * Same beats and cut frames as studio/blender/scene_stayed.py: cuts at 0, 92, 185, 290, 392;
 * Eggchan walks in 95-150, sits by 176; bread handoff 412; lines at 192 / 300 / 425.
 * Fan-made characters, synthetic voices, everything drawn in code.
 */
export const STAYED_FRAMES = 540;

type Key = { frame: number; viseme: string };
const visAt = (keys: Key[], f: number) => {
  let v = "rest";
  for (const k of keys) {
    if (k.frame - 1 <= f) v = k.viseme;
    else break;
  }
  return v;
};

const GROUND = 820;
const FIRE_X = 960;
const W_X = 770;
const E_SIT = 1160;

const k = (f: number, pts: [number, number][], ease = true) =>
  interpolate(f, pts.map((p) => p[0]), pts.map((p) => p[1]), {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: ease ? Easing.inOut(Easing.cubic) : undefined,
  });

/** mouth shapes per viseme (centre 0,0) */
const Mouth: React.FC<{ v: string; w: number; smile: number }> = ({ v, w, smile }) => {
  const s = w / 30;
  const ink = T.ink;
  if (v === "rest" || v === "MBP") {
    const c = -smile * 7;
    return <path d={`M ${-14 * s} ${c * s} Q 0 ${(6 * smile + (v === "MBP" ? 0 : 1)) * s} ${14 * s} ${c * s}`} fill="none" stroke={ink} strokeWidth={4.5 * s} strokeLinecap="round" />;
  }
  const shapes: Record<string, [number, number]> = { AI: [13, 12], E: [14, 6], O: [8, 10], U: [6, 7], FV: [12, 4], L: [11, 9] };
  const [rx, ry] = shapes[v] ?? [12, 8];
  return (
    <g>
      <ellipse rx={rx * s} ry={ry * s} fill="#4a1420" stroke={ink} strokeWidth={4 * s} />
      {(v === "AI" || v === "L" || v === "E") && <ellipse cy={ry * 0.5 * s} rx={rx * 0.55 * s} ry={ry * 0.35 * s} fill="#e0607a" />}
      {v === "FV" && <rect x={-rx * 0.6 * s} y={-ry * s} width={rx * 1.2 * s} height={3 * s} fill="#fff" />}
    </g>
  );
};

/* ---------------------------------------------------------------- Wemmbu */
const Wemmbu: React.FC<{ f: number; x: number; y: number; vis: string; brow: number; smile: number; look: number; holdBread: boolean; armReach: number; blink: boolean; headTilt: number }> = ({ f, x, y, vis, brow, smile, look, holdBread, armReach, blink, headTilt }) => {
  const breathe = Math.sin(f * 0.09) * 2.5;
  const ink = T.ink;
  return (
    <g transform={`translate(${x} ${y})`} stroke={ink} strokeWidth={6} strokeLinejoin="round" strokeLinecap="round">
      {/* legs (sitting, knees toward fire) */}
      <path d="M -30 -10 L 30 -14 L 62 -8 L 70 0 L 60 6 L 20 2 L -34 6 Z" fill="#2a2440" />
      <rect x={58} y={-12} width={30} height={22} rx={8} fill="#1c1828" />
      {/* body */}
      <g transform={`translate(0 ${-breathe})`}>
        <path d="M -48 -12 C -54 -70 -44 -128 0 -134 C 44 -128 52 -70 46 -12 Z" fill="url(#gWemTop)" />
        <path d="M -30 -118 C -10 -100 14 -100 34 -118" fill="none" stroke="#9a7ae8" strokeWidth={4} opacity={0.7} />
        {/* rim light from fire (right side) */}
        <path d="M 40 -110 C 50 -80 50 -40 46 -14" fill="none" stroke="#ffb15a" strokeWidth={5} opacity={0.8} />
        {/* back arm */}
        <path d={`M -34 -112 Q -50 -60 ${-12 + armReach * 0.2} -44`} fill="none" stroke={ink} strokeWidth={26} />
        <path d={`M -34 -112 Q -50 -60 ${-12 + armReach * 0.2} -44`} fill="none" stroke="#5a32b0" strokeWidth={15} />
        {/* front arm reaching */}
        <path d={`M 30 -112 Q ${50 + armReach * 0.3} -70 ${44 + armReach} ${-60 - armReach * 0.25}`} fill="none" stroke={ink} strokeWidth={26} />
        <path d={`M 30 -112 Q ${50 + armReach * 0.3} -70 ${44 + armReach} ${-60 - armReach * 0.25}`} fill="none" stroke="#7a4ce0" strokeWidth={15} />
        <circle cx={46 + armReach} cy={-60 - armReach * 0.25} r={11} fill="#f1c9a5" />
        {holdBread && <Bread x={52 + armReach} y={-66 - armReach * 0.25} r={-15} />}
        {/* scarf */}
        <path d="M -40 -128 C -10 -116 18 -116 42 -128 L 42 -110 C 14 -100 -12 -100 -40 -110 Z" fill="url(#gGold)" />
        <path d={`M -28 -112 C -36 -90 -42 -70 ${-46 + Math.sin(f * 0.11) * 4} -56 L ${-30 + Math.sin(f * 0.11) * 4} -56 C -26 -76 -18 -96 -12 -110 Z`} fill="#d99a22" />
        {/* head */}
        <g transform={`translate(4 -186) rotate(${headTilt})`}>
          <path d="M -50 0 C -52 -50 -24 -64 2 -64 C 32 -64 54 -46 52 0 C 52 40 30 56 2 56 C -28 56 -50 40 -50 0 Z" fill="url(#gSkin)" />
          {/* fire rim on face */}
          <path d="M 46 -24 C 54 0 50 30 34 46" fill="none" stroke="#ffc07a" strokeWidth={5} opacity={0.75} />
          {/* hair */}
          <path d="M -54 -2 C -60 -50 -30 -78 6 -76 C 40 -76 62 -54 56 -14 C 44 -36 30 -40 18 -30 C 14 -48 -6 -50 -18 -38 C -26 -52 -40 -44 -44 -26 Z" fill="#3a2416" />
          <path d="M 4 -76 L 20 -98 L 24 -72 Z" fill="#3a2416" />
          {/* eyes */}
          {[-16, 22].map((ex, i) => (
            <g key={i} transform={`translate(${ex} -2)`}>
              {blink ? (
                <path d="M -11 2 Q 0 7 11 2" fill="none" strokeWidth={4.5} />
              ) : (
                <>
                  <ellipse rx={12} ry={15} fill="#fff" strokeWidth={4} />
                  <circle cx={look * 5} cy={2} r={7} fill={ink} stroke="none" />
                  <circle cx={look * 5 + 2.5} cy={-1.5} r={2.4} fill="#fff" stroke="none" />
                </>
              )}
              {/* brows: brow>0 worried (inner up) */}
              <path d={`M -12 ${-22 + (i === 0 ? brow * 4 : -brow * 4)} L 12 ${-22 + (i === 0 ? -brow * 4 : brow * 4)}`} fill="none" strokeWidth={5} />
            </g>
          ))}
          <g transform="translate(4 30)">
            <Mouth v={vis} w={30} smile={smile} />
          </g>
          <ellipse cx={-30} cy={20} rx={8} ry={4} fill="#ff8a8a" stroke="none" opacity={0.35 + smile * 0.3} />
          <ellipse cx={38} cy={20} rx={8} ry={4} fill="#ff8a8a" stroke="none" opacity={0.35 + smile * 0.3} />
        </g>
      </g>
    </g>
  );
};

/* ---------------------------------------------------------------- Eggchan */
const Eggchan: React.FC<{ f: number; x: number; y: number; vis: string; smile: number; look: number; walk: number; sit: number; holdBread: boolean; armReach: number; blink: boolean; brow: number }> = ({ f, x, y, vis, smile, look, walk, sit, holdBread, armReach, blink, brow }) => {
  const ink = T.ink;
  const step = Math.sin(walk);
  const bob = Math.abs(Math.cos(walk)) * 8 * (1 - sit);
  const breathe = Math.sin(f * 0.08 + 1) * 2 * sit;
  const legA = step * 22 * (1 - sit);
  const legB = -step * 22 * (1 - sit);
  const bodyY = -bob - breathe - (1 - sit) * 46;
  return (
    <g transform={`translate(${x} ${y})`} stroke={ink} strokeWidth={6} strokeLinejoin="round" strokeLinecap="round">
      {/* legs: walking vs sitting (feet forward toward the fire = screen left) */}
      {sit < 0.5 ? (
        <>
          <path d={`M -14 ${bodyY - 6} L ${-14 + legA} -6`} strokeWidth={18} />
          <path d={`M 18 ${bodyY - 6} L ${18 + legB} -6`} strokeWidth={18} />
          <path d={`M -14 ${bodyY - 6} L ${-14 + legA} -6`} stroke="#e8dcc0" strokeWidth={9} />
          <path d={`M 18 ${bodyY - 6} L ${18 + legB} -6`} stroke="#e8dcc0" strokeWidth={9} />
          <ellipse cx={-20 + legA} cy={-4} rx={14} ry={7} fill="#c9b48e" />
          <ellipse cx={12 + legB} cy={-4} rx={14} ry={7} fill="#c9b48e" />
        </>
      ) : (
        <>
          <path d="M -4 -14 L -52 -10" strokeWidth={20} />
          <path d="M -4 -14 L -52 -10" stroke="#e8dcc0" strokeWidth={11} />
          <ellipse cx={-58} cy={-8} rx={13} ry={8} fill="#c9b48e" />
        </>
      )}
      <g transform={`translate(0 ${bodyY})`}>
        {/* egg body */}
        <path d="M 0 -210 C 58 -210 82 -120 80 -70 C 78 -20 44 0 0 0 C -44 0 -78 -20 -80 -70 C -82 -120 -58 -210 0 -210 Z" fill="url(#gEgg)" />
        {/* rim from fire (left side) */}
        <path d="M -70 -140 C -82 -100 -82 -50 -60 -18" fill="none" stroke="#ffb860" strokeWidth={6} opacity={0.85} />
        <ellipse cx={22} cy={-150} rx={14} ry={26} fill="#fff" stroke="none" opacity={0.35} />
        {/* the one eye, on top-front */}
        <g transform="translate(-6 -168)">
          {blink ? (
            <path d="M -22 4 Q 0 12 22 4" fill="none" strokeWidth={5} />
          ) : (
            <>
              <ellipse rx={24} ry={26} fill="#fff" strokeWidth={5} />
              <circle cx={look * 8} cy={3} r={12} fill={ink} stroke="none" />
              <circle cx={look * 8 + 4} cy={-2} r={4} fill="#fff" stroke="none" />
            </>
          )}
          <path d={`M -20 ${-36 + brow * 4} Q 0 ${-42 - brow * 2} 20 ${-36 + brow * 4}`} fill="none" strokeWidth={5} />
        </g>
        <g transform="translate(-10 -104)">
          <Mouth v={vis} w={32} smile={smile} />
        </g>
        <ellipse cx={-48} cy={-110} rx={10} ry={5} fill="#ff9a8a" stroke="none" opacity={0.3 + smile * 0.3} />
        {/* arms */}
        <path d={`M 66 -90 Q 86 ${-60 + step * 8} 80 ${-40 + step * 10}`} fill="none" strokeWidth={18} />
        <path d={`M 66 -90 Q 86 ${-60 + step * 8} 80 ${-40 + step * 10}`} fill="none" stroke="#efe2c4" strokeWidth={9} />
        <path d={`M -66 -90 Q ${-90 - armReach * 0.3} ${-70 - armReach * 0.2} ${-80 - armReach} ${-50 - armReach * 0.3 - step * 10}`} fill="none" strokeWidth={18} />
        <path d={`M -66 -90 Q ${-90 - armReach * 0.3} ${-70 - armReach * 0.2} ${-80 - armReach} ${-50 - armReach * 0.3 - step * 10}`} fill="none" stroke="#efe2c4" strokeWidth={9} />
        {holdBread && <Bread x={-92 - armReach} y={-58 - armReach * 0.3} r={10} />}
      </g>
    </g>
  );
};

const Bread: React.FC<{ x: number; y: number; r: number }> = ({ x, y, r }) => (
  <g transform={`translate(${x} ${y}) rotate(${r})`} strokeWidth={5}>
    <path d="M -26 8 C -28 -12 -12 -18 0 -18 C 14 -18 28 -12 26 8 Z" fill="#d98a3a" />
    <path d="M -14 -8 L -8 -14 M 0 -8 L 6 -14 M 12 -6 L 16 -11" stroke="#a85a1c" strokeWidth={3.5} />
  </g>
);

/* ---------------------------------------------------------------- campfire */
const Campfire: React.FC<{ f: number }> = ({ f }) => {
  const fl = 0.5 + 0.5 * Math.sin(f * 0.47) * Math.sin(f * 0.19 + 1);
  const h = 120 + fl * 30;
  const x = FIRE_X;
  const y = GROUND;
  return (
    <g>
      {/* logs */}
      <g stroke={T.ink} strokeWidth={6}>
        <rect x={x - 80} y={y - 26} width={160} height={26} rx={12} fill="#6a3e1c" transform={`rotate(-12 ${x} ${y})`} />
        <rect x={x - 80} y={y - 26} width={160} height={26} rx={12} fill="#7a4b22" transform={`rotate(12 ${x} ${y})`} />
        {[...Array(7)].map((_, i) => (
          <ellipse key={i} cx={x - 105 + i * 35} cy={y + 4} rx={18} ry={11} fill="#5a5560" />
        ))}
      </g>
      <path d={`M ${x - 52} ${y - 18} C ${x - 70} ${y - h * 0.55}, ${x - 20} ${y - h * 0.75}, ${x + Math.sin(f * 0.3) * 8} ${y - h} C ${x + 22} ${y - h * 0.7}, ${x + 70} ${y - h * 0.5}, ${x + 52} ${y - 18} Z`} fill="#ff8a2a" stroke={T.ink} strokeWidth={6} strokeLinejoin="round" />
      <path d={`M ${x - 30} ${y - 20} C ${x - 38} ${y - h * 0.4}, ${x - 8} ${y - h * 0.55}, ${x + Math.sin(f * 0.4) * 5} ${y - h * 0.68} C ${x + 12} ${y - h * 0.5}, ${x + 38} ${y - h * 0.38}, ${x + 30} ${y - 20} Z`} fill={T.flame} />
      <ellipse cx={x} cy={y - 34} rx={14} ry={22} fill={T.flameHot} />
      {/* sparks */}
      {[...Array(10)].map((_, i) => {
        const t = ((f * 1.3 + i * 23) % 70) / 70;
        return <circle key={i} cx={x + Math.sin(i * 7 + f * 0.05) * 40 * t + (i - 5) * 6} cy={y - 60 - t * 280} r={3.5 * (1 - t)} fill="#ffd27a" opacity={1 - t} />;
      })}
    </g>
  );
};

/* ---------------------------------------------------------------- world */
const World: React.FC<{ f: number }> = ({ f }) => {
  const fl = 0.5 + 0.5 * Math.sin(f * 0.47) * Math.sin(f * 0.19 + 1);
  const wv = visAt(VIS.wemmbu as Key[], f);
  const ev = visAt(VIS.eggchan as Key[], f);
  // Eggchan walk-in 95-150 from the right, sits by 176
  const ex = k(f, [[95, 1950], [150, E_SIT + 40], [176, E_SIT]]);
  const walking = f >= 95 && f < 152;
  const walkPhase = walking ? (f - 95) * 0.42 : 0;
  const sit = k(f, [[150, 0], [176, 1]]);
  // bread handoff 400-420: Wemmbu holds it out, Eggchan takes it at 412
  const wReach = k(f, [[398, 0], [410, 60], [420, 20]]);
  const eReach = k(f, [[400, 0], [412, 40], [424, 0]]);
  const breadW = f < 412;
  // Wemmbu acting
  const wBrow = k(f, [[0, 0.9], [150, 1], [190, 1.2], [300, 0.9], [380, 0.2], [430, -0.2]]);
  const wSmile = k(f, [[0, -0.6], [180, -0.7], [330, -0.3], [400, 0.4], [440, 0.9]]);
  const wLook = f < 100 ? -0.2 : f < 160 ? 0.8 : f < 290 ? 0.6 : 0.8;
  const wTilt = k(f, [[0, 6], [150, 4], [200, -3], [300, -6], [430, 2]]);
  const eSmile = k(f, [[150, 0.2], [290, 0.5], [380, 0.8], [440, 1]]);
  const blinkW = [60, 222, 360, 470].some((b) => f >= b && f < b + 4);
  const blinkE = [180, 340, 455].some((b) => f >= b && f < b + 4);

  return (
    <g>
      {/* sky */}
      <rect x={-400} y={-400} width={2720} height={1900} fill="url(#gNight)" />
      <Stars frame={f} seed={4} count={70} w={1920} h={560} />
      <circle cx={1500} cy={170} r={56} fill="#e8ecff" stroke={T.ink} strokeWidth={6} />
      <circle cx={1480} cy={160} r={12} fill="#cfd6f4" />
      <Glow cx={1500} cy={170} r={260} kind="moon" opacity={0.8} />
      {/* hills */}
      <path d="M -400 640 C 200 520 500 600 900 560 C 1300 520 1600 600 2320 540 L 2320 900 L -400 900 Z" fill="#1d1a3a" stroke={T.ink} strokeWidth={6} />
      <path d="M -400 700 C 100 640 600 690 1000 660 C 1400 630 1800 690 2320 650 L 2320 900 L -400 900 Z" fill="#192a2a" stroke={T.ink} strokeWidth={6} />
      <path d="M -400 700 C 100 640 600 690 1000 660 C 1400 630 1800 690 2320 650" fill="none" stroke="#6a7ad0" strokeWidth={3} opacity={0.5} />
      <Tree x={220} y={760} s={1.15} leaf="#1f4a2c" leafLight="#2f6a3c" />
      <Tree x={1690} y={770} s={1.25} leaf="#1f4a2c" leafLight="#2f6a3c" />
      <Tree x={420} y={740} s={0.8} leaf="#183c26" leafLight="#25553a" />
      <Tree x={1480} y={745} s={0.75} leaf="#183c26" leafLight="#25553a" />
      {/* ground */}
      <rect x={-400} y={GROUND - 10} width={2720} height={700} fill="url(#gGround)" stroke={T.ink} strokeWidth={6} />
      {[...Array(40)].map((_, i) => (
        <path key={i} d={`M ${-300 + i * 63} ${GROUND - 8} l 6 -16 l 6 16`} fill="none" stroke="#2e6a38" strokeWidth={4} />
      ))}
      <Glow cx={FIRE_X} cy={GROUND - 80} r={620 + fl * 40} kind="warm" opacity={0.9} />
      <FloorPool cx={FIRE_X} y={GROUND + 6} w={520} amount={1} />
      {/* sitting log */}
      <rect x={W_X - 90} y={GROUND - 34} width={170} height={36} rx={16} fill="#5e3a1c" stroke={T.ink} strokeWidth={6} />
      <rect x={E_SIT - 70} y={GROUND - 34} width={150} height={36} rx={16} fill="#5e3a1c" stroke={T.ink} strokeWidth={6} />
      <Wemmbu f={f} x={W_X} y={GROUND - 32} vis={wv} brow={wBrow} smile={wSmile} look={wLook} holdBread={breadW} armReach={wReach} blink={blinkW} headTilt={wTilt} />
      <g transform={`translate(${ex} 0) scale(-1 1) translate(${-ex} 0)`}>{/* faces left */}</g>
      <Eggchan f={f} x={ex} y={GROUND - (sit > 0.5 ? 32 : 0)} vis={ev} smile={eSmile} look={-0.6} walk={walkPhase} sit={sit} holdBread={!breadW} armReach={eReach} blink={blinkE} brow={k(f, [[290, 0], [330, 0.6], [440, 0.8]])} />
      {/* r2: flickering firelight that actually lands on the characters (Gemini: "flat stickers") */}
      <ellipse cx={FIRE_X} cy={GROUND - 140} rx={430} ry={300} fill="url(#glowWarm)" opacity={0.28 + fl * 0.12} style={{ mixBlendMode: "screen" }} />
      <Campfire f={f} />
    </g>
  );
};

/* ---------------------------------------------------------------- camera */
type Cam = { x: number; y: number; z: number };
const shotCam = (f: number): Cam => {
  if (f < 92) return { x: 960 + k(f, [[0, -40], [92, 20]], false), y: 600, z: 1.0 + f * 0.0006 }; // wide, slow push
  if (f < 185) return { x: 1080, y: 640, z: 1.35 }; // two-shot: friend enters from right
  if (f < 290) return { x: W_X + 30, y: GROUND - 230, z: 2.6 + (f - 185) * 0.0018 }; // MCU Wemmbu, slow push
  if (f < 392) return { x: E_SIT - 70, y: GROUND - 250, z: 2.3 + (f - 290) * 0.0015 }; // MCU Eggchan
  return { x: 965, y: 650, z: k(f, [[392, 1.7], [540, 1.5]], false) }; // two-shot, gentle pull out
};

export const StayedC: React.FC = () => {
  const f = useCurrentFrame();
  const c = shotCam(f);
  const fade = k(f, [[0, 0], [14, 1], [516, 1], [540, 0]], false);
  return (
    <AbsoluteFill style={{ backgroundColor: "#05040a" }}>
      <svg viewBox="0 0 1920 1080" width="100%" height="100%">
        <ToonDefs />
        <defs>
          <linearGradient id="gNight" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#070a22" />
            <stop offset="70%" stopColor="#1a1440" />
          </linearGradient>
          <linearGradient id="gGround" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#2c5a30" />
            <stop offset="12%" stopColor="#3e2a18" />
            <stop offset="100%" stopColor="#1a1008" />
          </linearGradient>
          <linearGradient id="gWemTop" x1="0" y1="0" x2="0.5" y2="1">
            <stop offset="0%" stopColor="#8a5ae8" />
            <stop offset="100%" stopColor="#4a2aa0" />
          </linearGradient>
          <linearGradient id="gGold" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#ffd060" />
            <stop offset="100%" stopColor="#d08a18" />
          </linearGradient>
          <linearGradient id="gSkin" x1="1" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#ffd8b0" />
            <stop offset="100%" stopColor="#d9a47c" />
          </linearGradient>
          <linearGradient id="gEgg" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stopColor="#fff6dc" />
            <stop offset="100%" stopColor="#cdb98e" />
          </linearGradient>
        </defs>
        <g transform={`translate(960 540) scale(${c.z}) translate(${-c.x} ${-c.y})`}>
          <World f={f} />
        </g>
        <rect width={1920} height={1080} fill="url(#vignette)" />
        <rect width={1920} height={60} fill="#000" />
        <rect y={1020} width={1920} height={60} fill="#000" />
        <rect width={1920} height={1080} fill="#000" opacity={1 - fade} />
      </svg>
      <Sequence from={0} layout="none">
        <Audio src={staticFile("stayed/master.wav")} />
      </Sequence>
    </AbsoluteFill>
  );
};
