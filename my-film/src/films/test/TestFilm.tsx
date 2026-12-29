import React from "react";
import { AbsoluteFill, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Audio } from "@remotion/media";
import { Figure } from "../../components/Figure";
import { DayCounter, Flash, Letterbox, Narrator, RepPop, ShadowLine, SpeedLines, TitleCard } from "../../components/UI";
import { COLORS, FLOOR_Y, H, W } from "../../components/theme";

/** 10-second test film: 300 frames at 30 fps. */
export const TEST_FILM_FRAMES = 300;

export const TITLE_AT = 208;
export const HIT_AT = 197;
export const JUMP_STARTS = [76, 98, 120];
export const BIG_JUMP = 176;

// Every sound is made in code by scripts/make-sfx.mjs.
export const SFX: { at: number; file: string; volume: number }[] = [
  { at: 8, file: "lamp-click", volume: 0.6 },
  ...JUMP_STARTS.flatMap((s) => [
    { at: s + 21, file: "thud", volume: 0.7 },
    { at: s + 23, file: "pop", volume: 0.5 },
  ]),
  { at: 150, file: "ding", volume: 0.45 },
  { at: 150, file: "whoosh", volume: 0.6 },
  { at: 152, file: "drone", volume: 0.5 },
  { at: BIG_JUMP + 21, file: "impact", volume: 1 },
  { at: TITLE_AT, file: "sting", volume: 0.55 },
  ...[212, 221, 230, 239].map((at) => ({ at, file: "tick", volume: 0.5 })),
];

/** Squash and stretch for one jump: anticipation, flight, landing wobble. */
export const jump = (frame: number, start: number, height: number) => {
  const t = frame - start;
  if (t < 0) return null;
  if (t < 5) {
    const s = t / 5;
    return { y: 0, sx: 1 + 0.16 * s, sy: 1 - 0.22 * s, arms: 8 - 25 * s };
  }
  if (t < 21) {
    const u = (t - 5) / 16;
    const k = Math.sin(Math.PI * u);
    return { y: -4 * height * u * (1 - u), sx: 1 - 0.07 * k, sy: 1 + 0.14 * k, arms: -17 + 170 * k };
  }
  if (t < 30) {
    const s = (t - 21) / 9;
    const k = Math.exp(-s * 3.5) * Math.cos(s * 7);
    return { y: 0, sx: 1 + 0.18 * k, sy: 1 - 0.25 * k, arms: 8 - 25 * k };
  }
  return null;
};

const Wobble: React.FC<{ frame: number }> = ({ frame }) => (
  <filter id="wobble" x="-10%" y="-10%" width="120%" height="120%">
    <feTurbulence type="fractalNoise" baseFrequency="0.015" numOctaves={2} seed={Math.floor(frame / 5) % 9} result="n" />
    <feDisplacementMap in="SourceGraphic" in2="n" scale={5} />
  </filter>
);

const Scene: React.FC<{ frame: number }> = ({ frame }) => {
  const { fps } = useVideoConfig();

  // Lamp: clicks on at frame 8, flickers, then settles.
  const lampBase = frame < 8 ? 0 : interpolate(frame, [8, 18], [0.5, 1], { extrapolateRight: "clamp" });
  const flicker = frame < 8 ? 0 : 1 - (frame < 40 ? 0.18 : 0.04) * Math.abs(Math.sin(frame * 1.9));
  const lamp = lampBase * flicker;
  const lampX = 1400;

  // Echo (the shadow) grows from DAY 2, shrinks when he fights back.
  const echoIn = spring({ frame: frame - 150, fps, config: { damping: 14, stiffness: 60 } });
  const echoOut = interpolate(frame, [HIT_AT, HIT_AT + 8], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const echoScale = frame < 150 ? 0 : (0.2 + 1.15 * echoIn) * echoOut;

  // Ember state.
  const day2 = frame >= 150;
  const ex = 760;
  let ey = FLOOR_Y;
  let sx = 1;
  let sy = 1;
  let arms = 8;
  let brow = frame < 60 ? 0.3 : -0.5;
  let mouth = 0.1;
  let lean = 0;
  let breath = 1;
  let look = 0.3;

  for (const s of JUMP_STARTS) {
    const j = jump(frame, s, 130);
    if (j) {
      ey = FLOOR_Y + j.y;
      sx = j.sx;
      sy = j.sy;
      arms = j.arms;
      brow = -0.7;
      mouth = -0.2;
    }
  }
  if (day2) {
    brow = 0.9;
    mouth = -0.7;
    lean = 5;
    breath = 2.2;
    arms = 6;
    sy = 0.97;
    look = 0.6;
    const j = jump(frame, BIG_JUMP, 160);
    if (j) {
      ey = FLOOR_Y + j.y;
      sx = j.sx;
      sy = j.sy;
      arms = j.arms;
      lean = 0;
      brow = -1;
      mouth = -0.4;
    }
    if (frame >= HIT_AT + 9) {
      brow = -0.8;
      mouth = 0.3;
      lean = 0;
      sy = 1;
      arms = 14;
      breath = 1.4;
    }
  }

  // Slow push-in on the emotional moment, shake on the big hit.
  const push = interpolate(frame, [150, HIT_AT], [1, 1.07], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const shakeT = frame - HIT_AT;
  const shake = shakeT >= 0 && shakeT < 9 ? (1 - shakeT / 9) * 12 : 0;
  const shx = Math.sin(frame * 7.1) * shake;
  const shy = Math.cos(frame * 9.3) * shake;

  const intro = interpolate(frame, [0, 12], [0, 1], { extrapolateRight: "clamp" });

  return (
    <AbsoluteFill style={{ opacity: intro }}>
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        <defs>
          <Wobble frame={frame} />
          <radialGradient id="lampGlow">
            <stop offset="0%" stopColor={COLORS.lamp} stopOpacity={0.55} />
            <stop offset="35%" stopColor={COLORS.lamp} stopOpacity={0.18} />
            <stop offset="100%" stopColor={COLORS.lamp} stopOpacity={0} />
          </radialGradient>
          <radialGradient id="moonGlow">
            <stop offset="0%" stopColor={COLORS.moon} stopOpacity={0.35} />
            <stop offset="100%" stopColor={COLORS.moon} stopOpacity={0} />
          </radialGradient>
          <radialGradient id="echoGlow">
            <stop offset="0%" stopColor={COLORS.accent} stopOpacity={0.35} />
            <stop offset="100%" stopColor={COLORS.accent} stopOpacity={0} />
          </radialGradient>
          <linearGradient id="wall" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#090b12" />
            <stop offset="100%" stopColor="#050509" />
          </linearGradient>
        </defs>

        <rect width={W} height={H} fill="url(#wall)" />

        <g transform={`translate(${shx} ${shy}) translate(960 560) scale(${push}) translate(-960 -560)`}>
          {/* moon window */}
          <circle cx={380} cy={430} r={330} fill="url(#moonGlow)" style={{ mixBlendMode: "screen" }} />
          <g filter="url(#wobble)">
            <rect x={270} y={300} width={220} height={260} fill="#0b1020" stroke={COLORS.outline} strokeWidth={3} />
            <line x1={380} y1={300} x2={380} y2={560} stroke={COLORS.outline} strokeWidth={3} />
            <line x1={270} y1={430} x2={490} y2={430} stroke={COLORS.outline} strokeWidth={3} />
            <circle cx={430} cy={358} r={26} fill={COLORS.moon} opacity={0.9} />
          </g>

          {/* floor */}
          <rect x={0} y={FLOOR_Y} width={W} height={H - FLOOR_Y} fill="#040408" />
          <ellipse cx={lampX} cy={FLOOR_Y + 6} rx={420} ry={46} fill={COLORS.lamp} opacity={0.22 * lamp} style={{ mixBlendMode: "screen" }} />
          <line x1={0} y1={FLOOR_Y} x2={W} y2={FLOOR_Y} stroke={COLORS.floor} strokeWidth={2} filter="url(#wobble)" />

          {/* echo's glow sits behind everything else */}
          {echoScale > 0 && <circle cx={1060} cy={FLOOR_Y - 300} r={520 * echoScale} fill="url(#echoGlow)" style={{ mixBlendMode: "screen" }} />}

          {/* lamp */}
          <circle cx={lampX} cy={560} r={560} fill="url(#lampGlow)" opacity={lamp} style={{ mixBlendMode: "screen" }} />
          <g filter="url(#wobble)" stroke={COLORS.outline} strokeWidth={3}>
            <line x1={lampX} y1={FLOOR_Y} x2={lampX} y2={540} />
            <ellipse cx={lampX} cy={FLOOR_Y - 4} rx={46} ry={9} fill="#14130f" />
            <polygon points={`${lampX - 62},540 ${lampX + 62},540 ${lampX + 38},455 ${lampX - 38},455`} fill="#1d1b16" />
            <ellipse cx={lampX} cy={545} rx={34} ry={9} fill={COLORS.lamp} opacity={0.4 + 0.6 * lamp} stroke="none" />
          </g>

          {/* dumbbell */}
          <g filter="url(#wobble)" stroke={COLORS.outline} strokeWidth={3} fill="#15151a">
            <rect x={490} y={FLOOR_Y - 54} width={22} height={54} rx={4} />
            <rect x={590} y={FLOOR_Y - 54} width={22} height={54} rx={4} />
            <rect x={512} y={FLOOR_Y - 32} width={78} height={10} />
          </g>

          {/* echo, then ember in front */}
          {echoScale > 0.001 && (
            <Figure variant="echo" x={1060} y={FLOOR_Y} scale={echoScale} sy={1.25} frame={frame} armL={14} armR={14} lean={-2} breath={0.7} legSpread={34} />
          )}
          <Figure x={ex} y={ey} sx={sx} sy={sy} armL={arms} armR={arms} brow={brow} mouth={mouth} lean={lean} breath={breath} look={look} headband={day2} frame={frame} />
        </g>
      </svg>

      {/* soft vignette */}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(0,0,0,0.65) 100%)" }} />

      <DayCounter frame={frame} day={day2 ? 2 : 1} changedAt={150} />
      <Narrator frame={frame} from={20} to={82} text="Day one. He starts small." />
      <Narrator frame={frame} from={152} to={198} text="But the voice wakes up too." />
      {JUMP_STARTS.map((s, i) => (
        <RepPop key={s} frame={frame} at={s + 21} text={String(i + 1)} x={ex + 190} y={380} />
      ))}
      <ShadowLine frame={frame} from={166} to={196} text="Quit." x={1250} y={300} />
      <SpeedLines frame={frame} at={HIT_AT} cx={760} cy={600} />
      <Flash frame={frame} at={HIT_AT} />
    </AbsoluteFill>
  );
};

export const TestFilm: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ background: COLORS.bg }}>
      {frame < TITLE_AT && <Scene frame={frame} />}
      <Sequence from={TITLE_AT}>
        <TitleCard frame={frame - TITLE_AT} word="RISE" whiteLine="Start anyway." accentLine="Day two." fadeOutFrom={80} length={TEST_FILM_FRAMES - TITLE_AT} />
      </Sequence>
      <Letterbox />
      {SFX.map((s, i) => (
        <Sequence key={i} from={s.at} layout="none">
          <Audio src={staticFile(`sfx/${s.file}.wav`)} volume={s.volume} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
