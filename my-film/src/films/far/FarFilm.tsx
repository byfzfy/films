import React from "react";
import { AbsoluteFill, Sequence, interpolate, spring, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/google-fonts/PressStart2P";
import { SkinFigure } from "../../components/SkinFigure";
import { DayCounter, Flash, Letterbox, Narrator, ShadowLine, SpeedLines, Theme, ThemeCtx, TitleCard } from "../../components/UI";
import { Defs, echoSkin, emberSkin } from "../styles/PixelFilm";
import { Backpack, FarTowers, FloorPool, Ground, Hills, PAL, Rings, Stars, Torch, Tree, rnd, snap } from "./art";
import { Atmo, FarState, getState } from "./state";
import { BIG_NUMBERS, DONATIONS, HITS, HIT_EDGE, NARRATOR, SHADOW_LINES, TITLE_AT, TOTAL, TRAIL, buildSfx } from "./timeline";

const { fontFamily } = loadFont();

const theme: Theme = { font: fontFamily, text: "#ffffff", accent: "#8b5cff", titleText: "#ffffff", titleBg: "#05050c", scale: 32 / 34, flat: true };

const SFX = buildSfx();
const FLOOR = 800;

const ATMO: Record<Atmo, { base: string; b1: string | null; b2: string | null }> = {
  night: { base: "#0a0b18", b1: null, b2: null },
  dawn: { base: "#10183c", b1: "#2c1c4c", b2: "#40203c" },
  dusk: { base: "#10103c", b1: "#2c1038", b2: "#401428" },
  storm: { base: "#06070f", b1: null, b2: null },
  far: { base: "#10103c", b1: "#2c1450", b2: "#401c50" },
};

const Sky: React.FC<{ s: FarState }> = ({ s }) => {
  const a = ATMO[s.atmo];
  return (
    <g>
      <rect x={-200} y={-200} width={2320} height={1500} fill={a.base} />
      {a.b1 && <rect x={-200} y={480} width={2320} height={140} fill={a.b1} />}
      {a.b2 && <rect x={-200} y={620} width={2320} height={180} fill={a.b2} />}
      {s.atmo === "storm" &&
        Array.from({ length: 9 }, (_, i) => {
          const x = ((i * 420 - s.scroll * 0.15) % 2200) - 200;
          return <rect key={i} x={snap(x)} y={120 + (i % 3) * 70} width={320 + (i % 4) * 80} height={48} fill="#10183c" />;
        })}
    </g>
  );
};

const Moon: React.FC<{ x: number; y: number; k: number }> = ({ x, y, k }) => (
  <g>
    <Rings cx={x} cy={y} radii={[300 * k, 200 * k, 120 * k]} color="#8090ff" />
    <rect x={x - 28 * k} y={y - 28 * k} width={56 * k} height={56 * k} fill="#dfe6ff" />
    <rect x={x - 12 * k} y={y - 8 * k} width={16 * k} height={16 * k} fill="#b9c6ff" />
    <rect x={x + 8 * k} y={y + 8 * k} width={12 * k} height={12 * k} fill="#b9c6ff" />
  </g>
);

const Sun: React.FC<{ x: number; y: number; r: number }> = ({ x, y, r }) => (
  <g>
    <Rings cx={x} cy={y} radii={[r * 8, r * 6, r * 4, r * 2.6, r * 1.7]} color={PAL.sun} />
    <circle cx={x} cy={y} r={r} fill={PAL.sunDisc} />
  </g>
);

const Weather: React.FC<{ s: FarState }> = ({ s }) => {
  if (s.weather === "none" || s.wAmt <= 0) return null;
  const n = Math.floor((s.weather === "rain" ? 90 : 60) * s.wAmt);
  const f = s.frame;
  return (
    <g>
      {Array.from({ length: n }, (_, i) => {
        if (s.weather === "rain") {
          const x = (((rnd(i * 1.3) * 2100 - f * 6) % 2100) + 2100) % 2100 - 100;
          const y = snap((rnd(i * 2.7) * 1200 + f * 40) % 1200) - 60;
          return <rect key={i} x={snap(x)} y={y} width={8} height={32} fill="#8090ff" opacity={0.7} />;
        }
        const x = snap(rnd(i * 1.9) * 1960 + Math.sin(f * 0.05 + i) * 30);
        const y = snap((rnd(i * 3.1) * 1200 + f * 6 * (0.6 + rnd(i))) % 1200) - 60;
        return <rect key={i} x={x} y={y} width={8} height={8} fill="#dfe6ff" opacity={0.85} />;
      })}
    </g>
  );
};

/** Flat bars that jump around the screen: the picture tearing. */
const GlitchBars: React.FC<{ frame: number; amt: number }> = ({ frame, amt }) => {
  if (amt <= 0.1) return null;
  const t = Math.floor(frame / 3);
  const n = Math.floor(amt * 9);
  return (
    <g>
      {Array.from({ length: n }, (_, i) => {
        const y = snap(80 + rnd(t * 3.3 + i * 5.1) * 880);
        const w = snap(160 + rnd(t * 1.7 + i * 2.3) * 760);
        const x = snap(rnd(t * 2.9 + i * 7.7) * 1900 - 100);
        const h = 8 + Math.floor(rnd(t + i * 4.4) * 3) * 8;
        const c = i % 3 === 0 ? PAL.violet : i % 3 === 1 ? "#ffffff" : "#000000";
        return <rect key={i} x={x} y={y} width={w} height={h} fill={c} opacity={c === "#ffffff" ? 0.55 : 0.85} />;
      })}
    </g>
  );
};

/** Echo breaks into flat squares that fly outward. */
const Shatter: React.FC<{ frame: number; at: number; x: number; y: number }> = ({ frame, at, x, y }) => {
  const t = frame - at;
  if (t < 0 || t > 55) return null;
  return (
    <g>
      {Array.from({ length: 70 }, (_, i) => {
        const a = rnd(i * 1.7) * Math.PI * 2;
        const v = 5 + rnd(i * 2.9) * 20;
        const px = x + Math.cos(a) * v * t * 0.9;
        const py = y + Math.sin(a) * v * t * 0.9 + 0.5 * 0.9 * t * t;
        const sz = 8 + Math.floor(rnd(i * 4.1) * 3) * 8;
        const c = i % 4 === 0 ? "#d9c8ff" : i % 4 === 1 ? "#000000" : PAL.violet;
        if (t > 40 && rnd(i + t) < (t - 40) / 15) return null;
        return <rect key={i} x={snap(px)} y={snap(py)} width={sz} height={sz} fill={c} stroke={c === "#000000" ? PAL.violet : undefined} strokeWidth={c === "#000000" ? 4 : 0} />;
      })}
    </g>
  );
};

const Heart: React.FC<{ x: number; y: number; k?: number }> = ({ x, y, k = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${k})`} fill="#ff5a7a">
    <rect x={0} y={0} width={8} height={8} />
    <rect x={16} y={0} width={8} height={8} />
    <rect x={-8} y={8} width={40} height={8} />
    <rect x={-8} y={16} width={40} height={8} />
    <rect x={0} y={24} width={24} height={8} />
    <rect x={8} y={32} width={8} height={8} />
  </g>
);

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
          {i % 2 === 0 ? <Heart x={d.x - 12} y={y - 20} /> : <rect x={d.x - 16} y={y - 20} width={32} height={32} fill="#ffcf6a" stroke="#1a0f05" strokeWidth={8} />}
        </g>
      );
    })}
  </g>
);

const WorldLayers: React.FC<{ s: FarState }> = ({ s }) => {
  const { frame, scroll } = s;
  const tint = s.farGround ? 1 : 0;
  const treeSeed = Math.floor(scroll * 0.8 / 700);
  return (
    <g>
      <Sky s={s} />
      {s.atmo !== "storm" && <Stars frame={frame} seed={4} count={36} h={520} />}
      {s.moon && <Moon x={s.moon.x - scroll * 0.02} y={s.moon.y} k={s.moon.s} />}
      {s.sun && <Sun x={s.sun.x} y={s.sun.y} r={s.sun.r} />}
      <Hills y={FLOOR} scroll={scroll * 0.12} color="#14102c" minH={80} maxH={280} seed={2} />
      <Hills y={FLOOR} scroll={scroll * 0.3} color="#2c1038" minH={40} maxH={200} seed={7} />
      {s.trees &&
        Array.from({ length: 5 }, (_, i) => {
          const idx = treeSeed + i - 1;
          const x = idx * 700 + Math.floor(rnd(idx * 1.9) * 280) - scroll * 0.8;
          return <Tree key={idx} x={snap(x)} y={FLOOR} s={0.9 + rnd(idx) * 0.5} color="#0a3c10" />;
        })}
      {s.rise > 0 && (
        <FarTowers x0={snap(s.towerScreenX)} x1={snap(s.towerScreenX) + 1000} baseY={FLOOR} minH={360 * s.rise} maxH={760 * s.rise} seed={11} colW={120} frame={frame} glitch={s.glitch} lit={1} />
      )}
      {s.towersLeft > 0 && <FarTowers x0={-80} x1={560} baseY={FLOOR} minH={200 * s.towersLeft} maxH={520 * s.towersLeft} seed={21} colW={120} frame={frame} glitch={s.glitch} lit={1} />}
      <Ground y={FLOOR} scroll={scroll} tint={tint} glitch={s.glitch} frame={frame} snow={s.snow} />
      {s.torches.map((t, i) => (
        <Torch key={i} x={snap(t.wx - scroll)} y={FLOOR} frame={frame} light={t.light} seed={i * 3} />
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
      {s.id === "B4" && <FloorPool cx={s.ex} y={FLOOR + 2} color={PAL.sun} w={260} amount={0.5} />}
    </g>
  );
};

const Characters: React.FC<{ s: FarState }> = ({ s }) => {
  const { frame } = s;
  const echoY = FLOOR;
  return (
    <g>
      {s.echoScale > 0.01 && (
        <g transform={`translate(${s.echoGlitchDx} 0)`}>
          <Rings cx={s.echoX} cy={echoY - 300 * s.echoScale} radii={[340 * s.echoScale, 220 * s.echoScale]} color={PAL.violet} />
          <SkinFigure kind="echo" skin={echoSkin} x={s.echoX} y={echoY} scale={s.echoScale} sy={1.25} frame={frame} armL={14} armR={14} lean={-2} breath={0.7} legSpread={34} />
        </g>
      )}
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
    <div
      style={{ position: "absolute", left: x - 400, width: 800, top: y - interpolate(t, [0, 40], [0, 30]), textAlign: "center", fontFamily, fontSize: 96, color: "#fff", opacity: o, transform: `scale(${k})` }}
    >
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
        <div key={i} style={{ position: "absolute", left: d.x - 100, width: 200, top: 620 - t * 3 - 72, textAlign: "center", fontFamily, fontSize: 24, color: "#fff", opacity: o, transform: `scale(${k})` }}>
          {d.text}
        </div>
      );
    })}
  </>
);

export const FarFilm: React.FC = () => {
  const frame = useCurrentFrame();
  const s = getState(Math.min(frame, TITLE_AT - 1));
  const c = s.cam;
  const camT = `translate(${c.ox + s.shx} ${c.oy + s.shy}) scale(${c.zoom}) translate(${-c.cx} ${-c.cy})`;
  const fadeOut = interpolate(frame, [4105, 4139], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const intro = interpolate(frame, [0, 8], [1, 0], { extrapolateRight: "clamp" });
  return (
    <ThemeCtx.Provider value={theme}>
      <AbsoluteFill style={{ background: "#000" }}>
        <Defs />
        <AbsoluteFill style={{ filter: "url(#pixelate)" }}>
          {frame < TITLE_AT && (
            <AbsoluteFill>
              <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }} shapeRendering="crispEdges">
                <g transform={camT}>
                  <WorldLayers s={s} />
                  <Characters s={s} />
                  <Donations s={s} />
                  <Weather s={s} />
                  <Shatter frame={frame} at={HIT_EDGE} x={680} y={480} />
                </g>
                <GlitchBars frame={frame} amt={s.glitch > 0.2 ? s.glitch : 0} />
              </svg>
              <DayCounter frame={frame} day={s.dayText} changedAt={s.dayAt} />
              {NARRATOR.map((n, i) => (
                <Narrator key={i} frame={frame} from={n.from} to={n.to} text={n.text} />
              ))}
              {SHADOW_LINES.map((l, i) => (
                <ShadowLine key={i} frame={frame} from={l.from} to={l.to} text={l.text} x={l.x} y={l.y} px={24} />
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
        </AbsoluteFill>
        <Letterbox />
        {SFX.map((sfx, i) => (
          <Sequence key={i} from={sfx.at} layout="none">
            <Audio src={staticFile(`sfx/${sfx.file}.wav`)} volume={sfx.volume} />
          </Sequence>
        ))}
      </AbsoluteFill>
    </ThemeCtx.Provider>
  );
};
