import React from "react";
import { AbsoluteFill, Sequence, interpolate, spring, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/google-fonts/Bangers";
import { Skin, SkinFigure } from "../../components/SkinFigure";
import { DayCounter, Flash, Letterbox, Narrator, ShadowLine, SpeedLines, Theme, ThemeCtx, TitleCard } from "../../components/UI";
import { rnd } from "./art";
import { Backpack, FarTowers, FloorPool, Glow, Ground, Heart, Hills, Moon, Stars, Sun, T, ToonDefs, Torch, Tree } from "./toon";
import { Atmo, FarState, getState } from "./state";
import { BIG_NUMBERS, DONATIONS, HITS, HIT_EDGE, NARRATOR, SHADOW_LINES, TITLE_AT, TOTAL, TRAIL, buildSfx } from "./timeline";

const { fontFamily } = loadFont();

/** Cartoon look: Bangers lettering, warm cream-white text, violet accent. */
const theme: Theme = { font: fontFamily, text: "#fffaf0", accent: "#9b73ff", titleText: "#ffffff", titleBg: "#07060e", scale: 1.3 };

const emberSkin: Skin = {
  fill: "url(#gEmber)",
  stroke: T.ink,
  strokeW: 8,
  limb: "#f0a032",
  limbW: 17,
  limbEdge: T.ink,
  limbEdgeW: 10,
  shade: "#b8701a",
  ink: "#2a1a08",
  eyes: "dot",
  band: "#e04848",
};
const echoSkin: Skin = { fill: "#07070f", stroke: "#8b5cff", strokeW: 7, limb: "#07070f", limbW: 17, limbEdge: "#8b5cff", limbEdgeW: 9, ink: "#000", eyes: "slit", slit: "#efe6ff", band: "#000", glow: "#8b5cff" };

/** Voices (made in code by scripts/make-voice.mjs): narrator reads the top line, Echo reads his own. */
const NARRATOR_AT = NARRATOR.map((n) => n.from + 12);
const ECHO_VOICE = SHADOW_LINES.map((l) => ({ at: l.from + 6, file: l.text.startsWith("NOBODY") ? "far-e-nobody" : "far-e-turn" }));
type Sfx = { at: number; file: string; volume?: number; dir?: string };
const SFX: Sfx[] = [
  ...(buildSfx() as Sfx[]),
  ...NARRATOR_AT.map((at, i) => ({ at, file: `far-n-${i}`, volume: 0.8, dir: "voice" })),
  ...ECHO_VOICE.map((v) => ({ at: v.at, file: v.file, volume: 0.75, dir: "voice" })),
];

const FLOOR = 800;

const ATMO: Record<Atmo, { top: string; mid: string; low: string; far: string; near: string; rim: string }> = {
  night: { top: "#050818", mid: "#0f1442", low: "#1e1a5a", far: "#121038", near: "#1a1650", rim: "#4a50b0" },
  dawn: { top: "#10163e", mid: "#3a2468", low: "#c85a3a", far: "#2a1a4e", near: "#3a2058", rim: "#ff9a6a" },
  dusk: { top: "#0c0e36", mid: "#3a1a58", low: "#a83a4a", far: "#24123e", near: "#321650", rim: "#e87a6a" },
  storm: { top: "#04050c", mid: "#0a0e20", low: "#141a34", far: "#0c1024", near: "#121832", rim: "#3a4a8a" },
  far: { top: "#0c0a30", mid: "#2a1664", low: "#6a2a8a", far: "#241058", near: "#341a70", rim: "#b080ff" },
};

const Sky: React.FC<{ a: (typeof ATMO)[Atmo]; scroll: number; storm: boolean }> = ({ a, scroll, storm }) => (
  <g>
    <defs>
      <linearGradient id="skyG" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stopColor={a.top} />
        <stop offset="62%" stopColor={a.mid} />
        <stop offset="100%" stopColor={a.low} />
      </linearGradient>
    </defs>
    <rect x={-200} y={-200} width={2320} height={1500} fill="url(#skyG)" />
    {storm &&
      Array.from({ length: 7 }, (_, i) => {
        const x = ((i * 520 - scroll * 0.15) % 2400) - 300;
        return (
          <g key={i} opacity={0.9}>
            <ellipse cx={x + 160} cy={150 + (i % 3) * 70} rx={260} ry={46} fill="#161c3a" />
            <ellipse cx={x + 90} cy={170 + (i % 3) * 70} rx={170} ry={40} fill="#1c2446" />
          </g>
        );
      })}
  </g>
);

const Weather: React.FC<{ s: FarState }> = ({ s }) => {
  if (s.weather === "none" || s.wAmt <= 0) return null;
  const n = Math.floor((s.weather === "rain" ? 110 : 70) * s.wAmt);
  const f = s.frame;
  return (
    <g>
      {Array.from({ length: n }, (_, i) => {
        if (s.weather === "rain") {
          const x = (((rnd(i * 1.3) * 2100 - f * 9) % 2100) + 2100) % 2100 - 100;
          const y = ((rnd(i * 2.7) * 1200 + f * 44) % 1200) - 60;
          return <line key={i} x1={x} y1={y} x2={x - 10} y2={y + 34} stroke="#9fb4ff" strokeWidth={3} strokeLinecap="round" opacity={0.65} />;
        }
        const x = rnd(i * 1.9) * 1960 + Math.sin(f * 0.05 + i) * 30;
        const y = ((rnd(i * 3.1) * 1200 + f * 6 * (0.6 + rnd(i))) % 1200) - 60;
        return <circle key={i} cx={x} cy={y} r={3 + rnd(i) * 3} fill="#f2f6ff" opacity={0.9} />;
      })}
    </g>
  );
};

/** Bars of colour that jump around the screen: the picture tearing. */
const GlitchBars: React.FC<{ frame: number; amt: number }> = ({ frame, amt }) => {
  if (amt <= 0.1) return null;
  const t = Math.floor(frame / 3);
  const n = Math.floor(amt * 9);
  return (
    <g>
      {Array.from({ length: n }, (_, i) => {
        const y = 80 + rnd(t * 3.3 + i * 5.1) * 880;
        const w = 160 + rnd(t * 1.7 + i * 2.3) * 760;
        const x = rnd(t * 2.9 + i * 7.7) * 1900 - 100;
        const h = 8 + Math.floor(rnd(t + i * 4.4) * 3) * 8;
        const c = i % 3 === 0 ? "#8B5CFF" : i % 3 === 1 ? "#ffffff" : "#000000";
        return <rect key={i} x={x} y={y} width={w} height={h} fill={c} opacity={c === "#ffffff" ? 0.55 : 0.85} />;
      })}
    </g>
  );
};

/** Echo breaks into shards that fly outward. */
const Shatter: React.FC<{ frame: number; at: number; x: number; y: number }> = ({ frame, at, x, y }) => {
  const t = frame - at;
  if (t < 0 || t > 55) return null;
  return (
    <g strokeLinejoin="round">
      {Array.from({ length: 60 }, (_, i) => {
        const a = rnd(i * 1.7) * Math.PI * 2;
        const v = 5 + rnd(i * 2.9) * 20;
        const px = x + Math.cos(a) * v * t * 0.9;
        const py = y + Math.sin(a) * v * t * 0.9 + 0.5 * 0.9 * t * t;
        const sz = 10 + rnd(i * 4.1) * 26;
        const c = i % 4 === 0 ? "#e6dcff" : i % 4 === 1 ? "#07070f" : "#8B5CFF";
        if (t > 40 && rnd(i + t) < (t - 40) / 15) return null;
        return <polygon key={i} points={`0,${-sz} ${sz * 0.8},${sz * 0.6} ${-sz * 0.7},${sz * 0.5}`} transform={`translate(${px} ${py}) rotate(${t * (i % 2 ? 12 : -9) + i * 30})`} fill={c} stroke={c === "#07070f" ? "#8B5CFF" : "#0d0a16"} strokeWidth={4} />;
      })}
    </g>
  );
};

const Donations: React.FC<{ s: FarState }> = ({ s }) => (
  <g>
    {DONATIONS.map((d, i) => {
      const t = s.frame - d.at;
      if (t < 0 || t > 40) return null;
      const y = 620 - t * 3;
      const o = interpolate(t, [0, 3, 30, 40], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
      const k = spring({ frame: t, fps: 30, config: { damping: 8, stiffness: 240 } });
      return (
        <g key={i} opacity={o} transform={`translate(${d.x} ${y}) scale(${k}) translate(${-d.x} ${-y})`}>
          {i % 2 === 0 ? <Heart x={d.x - 14} y={y - 24} k={1.2} /> : <circle cx={d.x} cy={y - 6} r={20} fill="#ffcf6a" stroke={T.ink} strokeWidth={5} />}
        </g>
      );
    })}
  </g>
);

const WorldLayers: React.FC<{ s: FarState }> = ({ s }) => {
  const { frame, scroll } = s;
  const a = ATMO[s.atmo];
  const treeSeed = Math.floor((scroll * 0.8) / 700);
  return (
    <g>
      <Sky a={a} scroll={scroll} storm={s.atmo === "storm"} />
      {s.atmo !== "storm" && <Stars frame={frame} seed={4} count={46} h={500} />}
      {s.moon && <Moon x={s.moon.x - scroll * 0.02} y={s.moon.y} k={s.moon.s} />}
      {s.sun && <Sun x={s.sun.x} y={s.sun.y} r={s.sun.r} />}
      <Hills y={FLOOR} scroll={scroll * 0.12} color={a.far} rim={a.rim} minH={90} maxH={300} seed={2} />
      <Hills y={FLOOR} scroll={scroll * 0.3} color={a.near} rim={a.rim} minH={50} maxH={210} seed={7} />
      {s.trees &&
        Array.from({ length: 5 }, (_, i) => {
          const idx = treeSeed + i - 1;
          const x = idx * 700 + Math.floor(rnd(idx * 1.9) * 280) - scroll * 0.8;
          return <Tree key={idx} x={x} y={FLOOR} s={0.9 + rnd(idx) * 0.5} leaf={s.atmo === "storm" ? "#1c4a2c" : "#2c7a3a"} leafLight={s.atmo === "storm" ? "#2c6a3c" : "#4aa856"} />;
        })}
      {s.rise > 0 && <FarTowers x0={s.towerScreenX} x1={s.towerScreenX + 1000} baseY={FLOOR} minH={360 * s.rise} maxH={760 * s.rise} seed={11} colW={120} frame={frame} glitch={s.glitch} lit={1} />}
      {s.towersLeft > 0 && <FarTowers x0={-80} x1={560} baseY={FLOOR} minH={200 * s.towersLeft} maxH={520 * s.towersLeft} seed={21} colW={120} frame={frame} glitch={s.glitch} lit={1} />}
      <Ground y={FLOOR} scroll={scroll} tint={s.farGround ? 1 : 0} glitch={s.glitch} frame={frame} snow={s.snow} />
      {s.torches.map((t, i) => (
        <Torch key={i} x={t.wx - scroll} y={FLOOR} frame={frame} light={t.light} seed={i * 3} />
      ))}
      {s.id.startsWith("F") &&
        TRAIL.map((t, i) => {
          const k = spring({ frame: frame - t.at, fps: 30, config: { damping: 10, stiffness: 160 } });
          if (frame < t.at) return null;
          return (
            <g key={i} transform={`translate(${t.x} ${FLOOR}) scale(${t.s * k}) translate(${-t.x} ${-FLOOR})`}>
              <Torch x={t.x} y={FLOOR} frame={frame} seed={i * 2} />
            </g>
          );
        })}
      {s.id === "B4" && <FloorPool cx={s.ex} y={FLOOR + 2} w={300} amount={0.6} />}
    </g>
  );
};

const Characters: React.FC<{ s: FarState }> = ({ s }) => {
  const { frame } = s;
  return (
    <g>
      {s.echoScale > 0.01 && (
        <g transform={`translate(${s.echoGlitchDx} 0)`}>
          <Glow cx={s.echoX} cy={FLOOR - 300 * s.echoScale} r={430 * s.echoScale} kind="violet" />
          <SkinFigure kind="echo" skin={echoSkin} x={s.echoX} y={FLOOR} scale={s.echoScale} sy={1.25} frame={frame} armL={14} armR={14} lean={-2} breath={0.7} legSpread={34} />
        </g>
      )}
      {/* soft contact shadow under Ember */}
      <ellipse cx={s.ex} cy={FLOOR + 6} rx={70} ry={10} fill="#000" opacity={0.35} />
      <g transform={`translate(${s.ex} ${s.ey}) rotate(${s.lean}) scale(${s.sx} ${s.sy})`}>
        {s.pack > 0 && (
          <g transform={`translate(-60 -180) scale(${s.pack}) translate(60 180)`}>
            <Backpack x={0} y={0} patched={s.patched} />
          </g>
        )}
        <SkinFigure kind="ember" skin={emberSkin} x={0} y={0} frame={frame} armL={s.armL} armR={s.armR} brow={s.brow} mouth={s.mouth} look={s.look} legSpread={s.legSpread} breath={1 + s.walk} />
      </g>
    </g>
  );
};

const BigNumber: React.FC<{ frame: number; at: number; text: string; x: number; y: number }> = ({ frame, at, text, x, y }) => {
  const t = frame - at;
  if (t < 0 || t > 40) return null;
  const k = spring({ frame: t, fps: 30, config: { damping: 8, stiffness: 240 } });
  const o = interpolate(t, [0, 2, 28, 40], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <div style={{ position: "absolute", left: x - 400, width: 800, top: y - interpolate(t, [0, 40], [0, 30]), textAlign: "center", fontFamily, fontSize: 170, color: "#fff", opacity: o, transform: `scale(${k})`, WebkitTextStroke: "8px #0d0a16", paintOrder: "stroke fill", textShadow: "0 8px 0 #0d0a16" }}>
      {text}
    </div>
  );
};

const DonationText: React.FC<{ frame: number }> = ({ frame }) => (
  <>
    {DONATIONS.map((d, i) => {
      const t = frame - d.at;
      if (t < 0 || t > 40) return null;
      const o = interpolate(t, [0, 3, 30, 40], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
      const k = spring({ frame: t, fps: 30, config: { damping: 8, stiffness: 240 } });
      return (
        <div key={i} style={{ position: "absolute", left: d.x - 120, width: 240, top: 620 - t * 3 - 84, textAlign: "center", fontFamily, fontSize: 40, color: "#fff", opacity: o, transform: `scale(${k})`, WebkitTextStroke: "4px #0d0a16", paintOrder: "stroke fill" }}>
          {d.text}
        </div>
      );
    })}
  </>
);

/** FAR in the cartoon look: thick outlines, soft gradient light, richer backgrounds, narrator and Echo voices. */
export const FarToonFilm: React.FC = () => {
  const frame = useCurrentFrame();
  const s = getState(Math.min(frame, TITLE_AT - 1));
  const c = s.cam;
  const camT = `translate(${c.ox + s.shx} ${c.oy + s.shy}) scale(${c.zoom}) translate(${-c.cx} ${-c.cy})`;
  const fadeOut = interpolate(frame, [4105, 4139], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const intro = interpolate(frame, [0, 8], [1, 0], { extrapolateRight: "clamp" });
  return (
    <ThemeCtx.Provider value={theme}>
      <AbsoluteFill style={{ background: "#000" }}>
        {frame < TITLE_AT && (
          <AbsoluteFill>
            <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
              <ToonDefs />
              <g transform={camT}>
                <WorldLayers s={s} />
                <Characters s={s} />
                <Donations s={s} />
                <Weather s={s} />
                <Shatter frame={frame} at={HIT_EDGE} x={680} y={480} />
              </g>
              <GlitchBars frame={frame} amt={s.glitch > 0.2 ? s.glitch : 0} />
              <rect width={1920} height={1080} fill="url(#vignette)" />
            </svg>
            <DayCounter frame={frame} day={s.dayText} changedAt={s.dayAt} />
            {NARRATOR.map((n, i) => (
              <Narrator key={i} frame={frame} from={n.from} to={n.to} text={n.text} />
            ))}
            {SHADOW_LINES.map((l, i) => (
              <ShadowLine key={i} frame={frame} from={l.from} to={l.to} text={l.text} x={l.x} y={l.y} px={44} />
            ))}
            {BIG_NUMBERS.map((b, i) => (
              <BigNumber key={i} frame={frame} at={b.at} text={b.text} x={b.x} y={b.y} />
            ))}
            <DonationText frame={frame} />
            {HITS.map((h) => (
              <React.Fragment key={h}>
                <SpeedLines frame={frame} at={h} cx={900} cy={600} />
                <Flash frame={frame} at={h} len={4} />
              </React.Fragment>
            ))}
            <div style={{ position: "absolute", inset: 0, background: "#000", opacity: Math.max(fadeOut, intro) }} />
          </AbsoluteFill>
        )}
        <Sequence from={TITLE_AT}>
          <TitleCard frame={frame - TITLE_AT} word="FAR" whiteLine="He never turned back." accentLine="Keep walking." fadeOutFrom={300} length={TOTAL - TITLE_AT} />
        </Sequence>
        <Letterbox />
        {SFX.map((sfx, i) => (
          <Sequence key={i} from={sfx.at} layout="none">
            <Audio src={staticFile(`${sfx.dir ?? "sfx"}/${sfx.file}.wav`)} volume={sfx.volume ?? 0.6} />
          </Sequence>
        ))}
      </AbsoluteFill>
    </ThemeCtx.Provider>
  );
};
