import React from "react";
import { AbsoluteFill, Sequence, interpolate, interpolateColors, spring, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { ECHO_OUTFIT, EMBER_CHARRED, EMBER_OUTFIT, Outfit, PIP_OUTFIT, ToonFigure } from "../../components/ToonFigure";

const EMBER_BANDAGED: Outfit = { ...EMBER_OUTFIT, bandage: true };
import { Flash, Letterbox, SpeedLines, Theme, ThemeCtx, TitleCard } from "../../components/UI";
import { rnd } from "../far/art";
import { Glow, Ground, Hills, Moon, Stars, Sun, T, ToonDefs } from "../far/toon";
import { Ball, Bench, Bolt, Car, Caption, Dust, EchoLine, FLOOR, Manhole, ROAD, Road, Shards, Smoke, StoneBlock, StreetLamp, Tag, YELLOW, clamp, fontFamily } from "./props";
import { B1, B2, B3, BENCH_X, BLOCK_X, BOLT_LAMP, C1, C2, D, E1, F1, F2, G1, H1, HOLE_X, LAMP2_X, MONTAGE, MSTEP, SAVE_X, Scene, TITLE_AT, TOTAL, getScene } from "./scene";

export const AGAIN_FRAMES = TOTAL;

const theme: Theme = { font: fontFamily, text: "#fffaf0", accent: "#9b73ff", titleText: "#ffffff", titleBg: "#07060e", scale: 1.3 };


// ---------- timeline: deaths, hits, effects ----------
const mStart = (k: number) => D + k * MSTEP;
const montageHits = MONTAGE.map((m, k) => ({ k, kind: m.kind, at: mStart(k) + (m.kind === "block" ? 44 : m.kind === "bolt" ? 40 : m.kind === "car" ? 38 : 36) }));
const HITS = [14, 70, B1 + 270, C2 + 140, ...montageHits.filter((h) => h.kind !== "hole").map((h) => h.at), F1 + 112, F1 + 205, F1 + 385, G1 + 125, G1 + 215];
const BIG_HITS = [14, 70, B1 + 270, C2 + 140, ...montageHits.filter((h) => h.kind !== "hole").map((h) => h.at), F1 + 385];
const RESETS = [30, 60, B3, C2, ...MONTAGE.map((_, k) => mStart(k)), E1, F1, G1];
const BOLTS = [
  { at: 70, x: LAMP2_X - 80, y: FLOOR - 300 },
  { at: C2 + 140, x: 1180, y: FLOOR - 300 },
  ...montageHits.filter((h) => h.kind === "bolt").map((h) => ({ at: h.at, x: 1260, y: FLOOR - 300 })),
  { at: F1 + 205, ...BOLT_LAMP },
  { at: G1 + 215, ...BOLT_LAMP },
];
const AMBER_SHARDS = [
  { at: 14, x: BLOCK_X, y: FLOOR - 120 },
  { at: B1 + 270, x: BLOCK_X, y: FLOOR - 120 },
  ...montageHits.filter((h) => h.kind === "block").map((h) => ({ at: h.at, x: BLOCK_X, y: FLOOR - 120 })),
  ...montageHits.filter((h) => h.kind === "car").map((h) => ({ at: h.at, x: 1230, y: ROAD - 150 })),
];
const DUST = [C1 + 120, C2 + 55, F1 + 112, G1 + 125];

// ---------- sound ----------
type Sfx = { at: number; file: string; volume: number; dir?: string };
const S = (at: number, file: string, volume = 0.6): Sfx => ({ at, file, volume });
const V = (at: number, file: string, volume = 1): Sfx => ({ at, file, volume, dir: "voice" });
const steps = (from: number, to: number, every: number, vol = 0.18) => Array.from({ length: Math.floor((to - from) / every) }, (_, i) => S(from + i * every, "step", vol));
const SFX: Sfx[] = [
  // A1
  S(2, "whoosh", 0.5), S(14, "impact", 0.9), S(15, "shatter", 0.5), S(30, "glitch", 0.5), S(32, "slide", 0.5), S(37, "whoosh", 0.6), S(60, "glitch", 0.5), S(70, "zap", 0.9), S(70, "crack", 0.8),
  S(90, "glitch", 0.7), S(92, "portal", 0.5), S(100, "pop", 0.6),
  V(4, "ag-n-0"), V(96, "ag-n-1"),
  // B1 calm walk and first death
  S(B1 + 2, "lamp-click", 0.4), ...steps(B1 + 14, B1 + 255, 22),
  S(B1 + 252, "whoosh", 0.6), S(B1 + 270, "impact", 1), S(B1 + 271, "shatter", 0.6),
  // B2 void
  S(B2 + 4, "drone", 0.5), S(B2 + 10, "heartbeat", 0.6), V(B2 + 22, "ag-e-again1"),
  // B3 wake
  S(B3, "glitch", 0.5), S(B3 + 1, "restore", 0.5), V(B3 + 14, "ag-h-what"),
  // C1
  ...steps(C1 + 4, C1 + 95, 22), S(C1 + 102, "whoosh", 0.5), S(C1 + 120, "impact", 0.8), S(C1 + 120, "rumble", 0.4), V(C1 + 128, "ag-h-missed"),
  S(C1 + 150, "dash", 0.5), S(C1 + 172, "thud", 0.5), ...steps(C1 + 176, C1 + 198, 11), S(C1 + 194, "slide", 0.5), S(C1 + 199, "whoosh", 0.6),
  // C2
  S(C2, "restore", 0.5), S(C2 + 38, "whoosh", 0.4), S(C2 + 55, "impact", 0.7), S(C2 + 60, "dash", 0.5), S(C2 + 80, "thud", 0.5), S(C2 + 84, "slide", 0.4), S(C2 + 92, "dash", 0.5), S(C2 + 108, "thud", 0.5),
  V(C2 + 112, "ag-h-yes"), S(C2 + 140, "zap", 0.9), S(C2 + 140, "crack", 0.8), S(C2 + 158, "drone", 0.45), V(C2 + 160, "ag-e-again2"),
  // D montage
  ...MONTAGE.flatMap((m, k): Sfx[] => {
    const s0 = mStart(k);
    const base = [S(s0, "restore", 0.4), S(s0 + 1, "pop", 0.5)];
    if (m.kind === "block") return [...base, S(s0 + 30, "whoosh", 0.5), S(s0 + 44, "impact", 0.9), S(s0 + 45, "shatter", 0.4)];
    if (m.kind === "hole") return [...base, S(s0 + 30, "slide", 0.5), S(s0 + 36, "whoosh", 0.6)];
    if (m.kind === "bolt") return [...base, S(s0 + 40, "zap", 0.9), S(s0 + 40, "crack", 0.7)];
    return [...base, S(s0 + 18, "car-pass", 0.7), S(s0 + 24, "horn", 0.5), S(s0 + 30, "screech", 0.5), S(s0 + 38, "impact", 0.9)];
  }),
  V(D + 20, "ag-n-2"), V(D + 220, "ag-n-3"), V(D + 345, "ag-h-ugh"), V(D + 420, "ag-e-cantwin"),
  // E1 low point
  S(E1, "restore", 0.4), S(E1 + 12, "drone", 0.55), S(E1 + 70, "heartbeat", 0.4), V(E1 + 20, "ag-n-4"), V(E1 + 150, "ag-e-stop"), V(E1 + 250, "ag-h-why"), S(E1 + 400, "grow", 0.4),
  // F1 loop 48
  S(F1, "restore", 0.5), V(F1 + 10, "ag-h-ok"), ...steps(F1 + 42, F1 + 100, 20), S(F1 + 96, "whoosh", 0.5), S(F1 + 112, "impact", 0.8), S(F1 + 118, "dash", 0.5), S(F1 + 140, "thud", 0.5),
  V(F1 + 120, "ag-n-5"), S(F1 + 160, "slide", 0.4), S(F1 + 172, "dash", 0.5), S(F1 + 190, "thud", 0.5), S(F1 + 205, "zap", 0.9), S(F1 + 205, "crack", 0.7), S(F1 + 214, "ding", 0.5),
  V(F1 + 230, "ag-h-easy"), S(F1 + 200, "pop", 0.3), S(F1 + 214, "pop", 0.25),
  S(F1 + 262, "drone", 0.55), S(F1 + 270, "heartbeat", 0.6), V(F1 + 300, "ag-h-what2"), S(F1 + 290, "beep", 0.4), S(F1 + 320, "beep", 0.4), S(F1 + 350, "beep", 0.4), S(F1 + 380, "beep", 0.4),
  V(F1 + 345, "ag-h-no"), S(F1 + 352, "horn", 0.6), S(F1 + 352, "car-pass", 0.8), S(F1 + 368, "screech", 0.6), S(F1 + 385, "impact", 1),
  // F2 void
  S(F2 + 30, "heartbeat", 0.5), S(F2 + 40, "drone", 0.5), V(F2 + 60, "ag-e-notyou"), V(F2 + 140, "ag-h-never"), S(F2 + 230, "grow", 0.5),
  // G1 loop 49
  S(G1, "restore", 0.6), S(G1 + 1, "pop", 0.5),
  ...Array.from({ length: 13 }, (_, i) => S(G1 + 10 + i * 30, "beep", 0.22)),
  ...steps(G1 + 52, G1 + 108, 14, 0.2), S(G1 + 108, "whoosh", 0.5), S(G1 + 125, "impact", 0.8), S(G1 + 130, "dash", 0.5), S(G1 + 152, "thud", 0.5), S(G1 + 162, "slide", 0.4), S(G1 + 175, "dash", 0.5), S(G1 + 192, "thud", 0.5),
  S(G1 + 215, "zap", 0.9), S(G1 + 215, "crack", 0.7), ...steps(G1 + 222, G1 + 262, 13, 0.2), S(G1 + 230, "pop", 0.3), S(G1 + 244, "pop", 0.25),
  V(G1 + 330, "ag-h-look"), S(G1 + 352, "dash", 0.5), S(G1 + 362, "horn", 0.7), S(G1 + 358, "car-pass", 0.9), S(G1 + 366, "thud", 0.4), S(G1 + 374, "dash", 0.6), S(G1 + 390, "thud", 0.5), S(G1 + 391, "pop", 0.7),
  S(G1 + 400, "ding", 0.55), S(G1 + 404, "ding", 0.4), V(G1 + 415, "ag-h-gotcha"), V(G1 + 450, "ag-k-thanks"), S(G1 + 480, "restore", 0.5), V(G1 + 500, "ag-e-finally"), S(G1 + 640, "birds", 0.3),
  // H1 dawn
  S(H1 + 20, "birds", 0.45), S(H1 + 200, "birds", 0.4), S(H1 + 380, "birds", 0.35), V(H1 + 100, "ag-n-6"), ...steps(H1 + 172, H1 + 520, 22, 0.14),
  // title
  S(TITLE_AT, "sting", 0.55), ...[0, 1, 2, 3, 4].map((i) => S(TITLE_AT + 4 + i * 9, "tick", 0.5)),
];

// ---------- captions ----------
const CAPTIONS: { from: number; to: number; before: string; hl: string; after: string; size?: number }[] = [
  { from: 4, to: 88, before: "He has died ", hl: "47", after: " times." },
  { from: 96, to: 148, before: "It started with ", hl: "one", after: " night." },
  { from: B3 + 12, to: B3 + 80, before: "What... was ", hl: "that", after: "?" },
  { from: C1 + 126, to: C1 + 160, before: "Ha! ", hl: "Missed", after: " me!" },
  { from: C2 + 110, to: C2 + 140, before: "Yes! I ", hl: "did", after: " it!" },
  { from: D + 18, to: D + 100, before: "Every death, he ", hl: "learned", after: "." },
  { from: D + 218, to: D + 300, before: "Every death, it ", hl: "grew", after: "." },
  { from: D + 343, to: D + 375, before: "Ugh. ", hl: "Again", after: "." },
  { from: E1 + 18, to: E1 + 120, before: "", hl: "47", after: " deaths. Still no way out." },
  { from: E1 + 248, to: E1 + 310, before: "Why won't it ", hl: "end", after: "?" },
  { from: F1 + 8, to: F1 + 60, before: "Okay. Not ", hl: "this", after: " time." },
  { from: F1 + 118, to: F1 + 195, before: "But he ", hl: "remembers", after: " every death.", size: 76 },
  { from: F1 + 228, to: F1 + 262, before: "Ha! ", hl: "Easy", after: "." },
  { from: F1 + 298, to: F1 + 330, before: "Wait... ", hl: "what?", after: "" },
  { from: F1 + 343, to: F1 + 384, before: "No, no, ", hl: "no!", after: "" },
  { from: F2 + 138, to: F2 + 210, before: "It was never about ", hl: "me", after: "." },
  { from: G1 + 328, to: G1 + 362, before: "Hey! ", hl: "Look out!", after: "" },
  { from: G1 + 413, to: G1 + 445, before: "", hl: "Gotcha", after: "." },
  { from: G1 + 448, to: G1 + 490, before: "Thank you, ", hl: "mister", after: "!" },
  { from: H1 + 98, to: H1 + 230, before: "Some loops end when you stop saving ", hl: "yourself", after: ".", size: 72 },
];
const ECHO_LINES = [
  { from: B2 + 20, to: B2 + 70, text: "AGAIN.", x: 960, y: 700 },
  { from: C2 + 158, to: C2 + 178, text: "AGAIN.", x: 420, y: 330 },
  { from: D + 418, to: D + 470, text: "YOU CAN'T WIN.", x: 640, y: 300 },
  { from: E1 + 148, to: E1 + 200, text: "JUST STOP.", x: 520, y: 240 },
  { from: F2 + 58, to: F2 + 110, text: "NOT YOU.", x: 960, y: 700 },
  { from: G1 + 498, to: G1 + 540, text: "FINALLY.", x: 760, y: 300 },
];

// ---------- drawing ----------
const NIGHT = ["#050818", "#151a4a", "#2a1e5a"];
const DAWN = ["#2a2a6a", "#c86a6a", "#ffb070"];

const LoopCounter: React.FC<{ frame: number; loop: number | string; at: number }> = ({ frame, loop, at }) => {
  const k = spring({ frame: frame - at, fps: 30, config: { damping: 6, stiffness: 320 } });
  return (
    <div style={{ position: "absolute", left: 70, top: 84, fontFamily, fontSize: 60, color: "#fffaf0", transform: `scale(${1 + 0.5 * (1 - k)})`, transformOrigin: "left center", WebkitTextStroke: "6px #0d0a16", paintOrder: "stroke fill" }}>
      {typeof loop === "number" ? (
        <>
          LOOP <span style={{ color: YELLOW }}>{loop}</span>
        </>
      ) : (
        <span style={{ color: YELLOW }}>{loop}</span>
      )}
    </div>
  );
};

const World: React.FC<{ s: Scene; frame: number }> = ({ s, frame }) => {
  const e = s.ember;
  const p = s.pip;
  const sky = [0, 1, 2].map((i) => interpolateColors(s.dawn, [0, 1], [NIGHT[i], DAWN[i]]));
  const sunY = interpolate(s.dawn, [0.3, 1], [900, 420], clamp);
  const legs = (w: number, speed: number) => ({
    legL: w ? Math.sin(frame * speed) * 22 : 0,
    legR: w ? -Math.sin(frame * speed) * 22 : 0,
    liftL: w ? Math.max(0, Math.cos(frame * speed)) * 12 : 0,
    liftR: w ? Math.max(0, -Math.cos(frame * speed)) * 12 : 0,
  });
  const pipFig = (
    <g transform={`translate(${p.x} ${p.y}) scale(${p.s})`}>
      <ToonFigure outfit={PIP_OUTFIT} x={0} y={0} frame={frame + 40} armL={p.armL} armR={p.armR} brow={p.brow} mouth={p.mouth} look={p.look} breath={1.6} {...legs(p.walk, 0.6)} />
    </g>
  );
  return (
    <g>
      <defs>
        <linearGradient id="agSky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={sky[0]} />
          <stop offset="65%" stopColor={sky[1]} />
          <stop offset="100%" stopColor={sky[2]} />
        </linearGradient>
        <linearGradient id="gPip" x1="0" y1="0" x2="0.4" y2="1">
          <stop offset="0%" stopColor="#6ae6d2" />
          <stop offset="100%" stopColor="#2aa892" />
        </linearGradient>
        <clipPath id="agAbove">
          <rect x={-800} y={-800} width={3600} height={FLOOR + 800} />
        </clipPath>
      </defs>
      <rect x={-400} y={-400} width={2800} height={1900} fill="url(#agSky)" />
      <g opacity={1 - s.dawn}>
        <Stars frame={frame} seed={8} count={60} h={520} />
        <Moon x={1560} y={220} k={1} />
      </g>
      {s.dawn > 0.3 && <Sun x={1500} y={sunY} r={70} />}
      <Hills y={FLOOR} scroll={0} color={interpolateColors(s.dawn, [0, 1], ["#141240", "#4a2a5a"])} rim={interpolateColors(s.dawn, [0, 1], ["#4a50b0", "#ffb080"])} minH={120} maxH={320} seed={3} />
      {Array.from({ length: 13 }, (_, i) => {
        const w = 120 + rnd(i * 2.2) * 80;
        const h = 160 + rnd(i * 3.3) * 220;
        const x = i * 190 - 200;
        return (
          <g key={i}>
            <rect x={x} y={FLOOR - h} width={w} height={h} fill={interpolateColors(s.dawn, [0, 1], ["#1c1850", "#3a2a5a"])} stroke={T.ink} strokeWidth={5} />
            {Array.from({ length: 6 }, (_, j) => (rnd(i * 7 + j) > 0.55 ? <rect key={j} x={x + 18 + (j % 2) * (w / 2 - 6)} y={FLOOR - h + 24 + Math.floor(j / 2) * 46} width={22} height={24} rx={3} fill="#ffcf6a" opacity={0.85 * (1 - s.dawn * 0.7)} /> : null))}
          </g>
        );
      })}
      <StreetLamp x={SAVE_X} frame={frame} light={1 - s.dawn * 0.6} save={s.save} />
      <StreetLamp x={LAMP2_X} frame={frame} light={s.lampLight * (1 - s.dawn * 0.6)} />
      <Ground y={FLOOR} scroll={0} />
      <Road />
      <Manhole x={HOLE_X} open={s.holeOpen} />

      {s.echo.show && (
        <g opacity={s.echo.opacity}>
          <Glow cx={s.echo.x} cy={FLOOR - 300 * s.echo.scale} r={460 * s.echo.scale} kind="violet" />
          <g clipPath="url(#agAbove)">
            <ToonFigure outfit={ECHO_OUTFIT} x={s.echo.x} y={s.echo.y} scale={s.echo.scale} sy={1.25} frame={frame} armL={22} armR={s.echo.armR} lean={4} breath={0.7} legSpread={34} />
          </g>
        </g>
      )}

      {s.blockShadow > 0 && s.blockY !== null && s.blockY < FLOOR && <ellipse cx={BLOCK_X} cy={FLOOR + 8} rx={130 * s.blockShadow} ry={16 * s.blockShadow} fill="#000" opacity={0.5 * s.blockShadow} />}

      {p.show && p.sit && pipFig}
      <Bench x={BENCH_X} />
      {s.ball.show && <Ball x={s.ball.x} y={s.ball.y} flat={s.ball.flat} rot={s.ball.rot} />}
      {p.show && !p.sit && pipFig}

      {e.show && (
        <g clipPath={e.clip ? "url(#agAbove)" : undefined}>
          {!e.clip && <ellipse cx={e.x} cy={e.y > FLOOR + 50 ? ROAD + 6 : FLOOR + 6} rx={70} ry={10} fill="#000" opacity={0.35} />}
          <g transform={`translate(${e.x} ${e.y - (e.walk ? Math.abs(Math.sin(frame * (e.walk > 0.6 ? 0.75 : 0.5))) * 9 : 0)}) rotate(${e.rot + (e.walk > 0.6 ? 6 : 0)}) scale(${e.sx} ${e.sy})`}>
            <ToonFigure outfit={e.char ? EMBER_CHARRED : e.band ? EMBER_BANDAGED : EMBER_OUTFIT} x={0} y={0} frame={frame} armL={e.armL - (e.walk ? Math.sin(frame * (e.walk > 0.6 ? 0.75 : 0.5)) * 26 : 0)} armR={e.armR + (e.walk ? Math.sin(frame * (e.walk > 0.6 ? 0.75 : 0.5)) * 26 : 0)} brow={e.brow} mouth={e.mouth} look={e.look} breath={1.4} {...legs(e.walk, e.walk > 0.6 ? 0.75 : 0.5)} />
            {(e.brow >= 1 || e.char) && <path d="M 80 -380 C 72 -360, 68 -346, 80 -338 C 92 -346, 88 -360, 80 -380 Z" fill="#9fd8ff" stroke={T.ink} strokeWidth={4} transform={`translate(0 ${(frame % 20) * 1.5})`} />}
          </g>
        </g>
      )}
      {s.blockY !== null && <StoneBlock x={BLOCK_X} y={s.blockY} />}
      {s.car !== null && s.car > -600 && <Car x={s.car} frame={frame} />}

      {BOLTS.map((b) => (
        <Bolt key={b.at} frame={frame} at={b.at} x={b.x} y={b.y} />
      ))}
      {AMBER_SHARDS.map((a) => (
        <Shards key={a.at} frame={frame} at={a.at} x={a.x} y={a.y} />
      ))}
      <Shards frame={frame} at={F1 + 205} x={BOLT_LAMP.x} y={BOLT_LAMP.y} dark />
      <Shards frame={frame} at={G1 + 215} x={BOLT_LAMP.x} y={BOLT_LAMP.y} dark />
      {BOLTS.filter((b) => b.y > 400).map((b) => (
        <Smoke key={`s${b.at}`} frame={frame} at={b.at + 2} x={b.x} y={b.y} />
      ))}
      {DUST.map((d) => (
        <Dust key={d} frame={frame} at={d} x={BLOCK_X} />
      ))}

      {s.tags.map((t, i) => {
        const tx = t.who === "ember" ? e.x : p.x;
        const ty = t.who === "ember" ? e.y - 450 : p.y - 330;
        return <Tag key={i} x={tx + (s.tags.length > 1 && t.who === "pip" ? 90 : 0)} y={ty} text={t.text} pulse={1 - Math.min(1, (frame - t.at) / 8)} good={t.good} s={t.who === "pip" ? 0.85 : 1} />;
      })}
    </g>
  );
};

/** Black void scenes: rewind to loop 1, Echo's first word, and "not you". */
const Void: React.FC<{ kind: Scene["voidKind"]; frame: number }> = ({ kind, frame }) => {
  if (!kind) return null;
  const bars = (n: number, seed = 0) =>
    Array.from({ length: n }, (_, i) => {
      const t = Math.floor(frame / 2) + seed;
      return <rect key={i} x={rnd(t * 2.1 + i) * 1800 - 100} y={80 + rnd(t * 3.7 + i * 5) * 900} width={200 + rnd(t + i) * 700} height={10 + (i % 3) * 8} fill={i % 2 ? "#8B5CFF" : "#ffffff"} opacity={0.45} />;
    });
  if (kind === "rewind") {
    const l = frame - 90;
    const k = spring({ frame: l - 8, fps: 30, config: { damping: 6, stiffness: 300 } });
    return (
      <AbsoluteFill style={{ background: "#05030c" }}>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
          <ToonDefs />
          <Glow cx={960} cy={560} r={700} kind="violet" />
          {bars(10)}
          {/* rewinding clock */}
          <g transform="translate(960 640)" stroke="#efe6ff" strokeWidth={8} strokeLinecap="round" fill="none" opacity={0.5}>
            <circle r={120} />
            <line x1={0} y1={0} x2={0} y2={-90} transform={`rotate(${-l * 40})`} />
            <line x1={0} y1={0} x2={60} y2={0} transform={`rotate(${-l * 6})`} />
          </g>
        </svg>
        <div style={{ position: "absolute", top: 380, width: "100%", textAlign: "center", fontFamily, fontSize: 200, color: "#fff", WebkitTextStroke: "12px #0d0a16", paintOrder: "stroke fill", textShadow: "0 10px 0 #0d0a16", opacity: l >= 8 ? 1 : 0, transform: `scale(${1 + 0.4 * (1 - k)})` }}>
          LOOP <span style={{ color: YELLOW }}>1</span>
        </div>
      </AbsoluteFill>
    );
  }
  if (kind === "first") {
    const l = frame - B2;
    const o = interpolate(l, [6, 24], [0, 1], clamp);
    return (
      <AbsoluteFill style={{ background: "#04030a" }}>
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
          <ToonDefs />
          <g opacity={o}>
            <Glow cx={960} cy={480} r={520} kind="violet" />
            <ToonFigure outfit={ECHO_OUTFIT} x={960} y={720} scale={0.8} sy={1.25} frame={frame} armL={14} armR={14} breath={0.7} legSpread={30} />
          </g>
          {l < 8 && bars(6, 3)}
        </svg>
      </AbsoluteFill>
    );
  }
  // not you
  const l = frame - F2;
  const white = interpolate(l, [0, 20], [1, 0], clamp);
  const eyes = interpolate(l, [40, 56, 120, 140], [0, 1, 1, 0], clamp);
  const ember = interpolate(l, [130, 160], [0, 1], clamp);
  const stand = interpolate(l, [220, 250], [0, 1], clamp);
  return (
    <AbsoluteFill style={{ background: "#04030a" }}>
      <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
        <ToonDefs />
        <g opacity={eyes}>
          <Glow cx={960} cy={480} r={700} kind="violet" />
          <rect x={700} y={430} width={200} height={34} rx={17} fill="#efe6ff" transform="rotate(9 800 447)" />
          <rect x={1020} y={430} width={200} height={34} rx={17} fill="#efe6ff" transform="rotate(-9 1120 447)" />
        </g>
        <g opacity={ember}>
          <Glow cx={960} cy={820} r={360} kind="warm" opacity={0.7} />
          <g transform={`translate(960 ${900 - 60 * (1 - stand)}) scale(0.8 ${0.8 * (1 - 0.12 * (1 - stand))})`}>
            <ToonFigure outfit={EMBER_BANDAGED} x={0} y={0} frame={frame} armL={30} armR={30} brow={stand > 0.5 ? -0.6 : 0.9} mouth={stand > 0.5 ? -0.2 : -0.6} look={stand > 0.5 ? 0.6 : 0} breath={1.2} />
          </g>
        </g>
      </svg>
      <div style={{ position: "absolute", inset: 0, background: "#fff", opacity: white }} />
    </AbsoluteFill>
  );
};

export const AgainFilm: React.FC = () => {
  const frame = useCurrentFrame();
  const s = getScene(Math.min(frame, TITLE_AT - 1));
  const lastHit = HITS.filter((h) => h <= frame).pop() ?? -100;
  const big = BIG_HITS.includes(lastHit);
  const sh = Math.max(0, 1 - (frame - lastHit) / 10) * (big ? 18 : 8);
  const shx = Math.sin(frame * 2.7) * sh;
  const shy = Math.cos(frame * 3.1) * sh;
  const c = s.cam;
  const camT = `translate(${960 + shx} ${560 + shy}) scale(${c.zoom}) translate(${-c.fx} ${-c.fy})`;
  const fadeOut = interpolate(frame, [4100, 4139], [0, 1], clamp);
  const fadeIn = interpolate(frame, [0, 4], [1, 0], clamp);
  return (
    <ThemeCtx.Provider value={theme}>
      <AbsoluteFill style={{ background: "#000" }}>
        {frame < TITLE_AT && (
          <AbsoluteFill>
            <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
              <ToonDefs />
              <g transform={camT}>
                <World s={s} frame={frame} />
              </g>
              <rect width={1920} height={1080} fill="url(#vignette)" />
            </svg>
            <Void kind={s.voidKind} frame={frame} />
            {!s.voidKind && <LoopCounter frame={frame} loop={s.loop} at={s.loopAt} />}
            {CAPTIONS.map((cp, i) => (
              <Caption key={i} frame={frame} {...cp} />
            ))}
            {ECHO_LINES.map((l, i) => (
              <EchoLine key={i} frame={frame} {...l} />
            ))}
            {BIG_HITS.map((h) => (
              <React.Fragment key={h}>
                <SpeedLines frame={frame} at={h} cx={960} cy={560} />
                <Flash frame={frame} at={h} len={3} />
              </React.Fragment>
            ))}
            {RESETS.map((r) => (
              <Flash key={`r${r}`} frame={frame} at={r} len={2} />
            ))}
            <div style={{ position: "absolute", inset: 0, background: "#000", opacity: Math.max(fadeIn, fadeOut) }} />
          </AbsoluteFill>
        )}
        <Sequence from={TITLE_AT}>
          <TitleCard frame={frame - TITLE_AT} word="AGAIN" whiteLine="Die. Remember. Try again." accentLine="Save someone else." fadeOutFrom={300} length={TOTAL - TITLE_AT} />
        </Sequence>
        <Letterbox />
        {SFX.map((x, i) => (
          <Sequence key={i} from={x.at} layout="none">
            <Audio src={staticFile(`${x.dir ?? "sfx"}/${x.file}.wav`)} volume={x.volume} />
          </Sequence>
        ))}
      </AbsoluteFill>
    </ThemeCtx.Provider>
  );
};
