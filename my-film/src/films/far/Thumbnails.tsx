import React from "react";
import { AbsoluteFill } from "remotion";
import { loadFont } from "@remotion/google-fonts/PressStart2P";
import { SkinFigure } from "../../components/SkinFigure";
import { Defs, echoSkin, emberSkin } from "../styles/PixelFilm";
import { Backpack, FarTowers, Ground, PAL, Rings, Stars, Torch } from "./art";

const { fontFamily } = loadFont();

export const THUMB_W = 1280;
export const THUMB_H = 720;

/** Thumbnails are drawn on the same 1920x1080 stage as the film, then fitted into 1280x720 and pixelated like everything else. */
const Frame: React.FC<{ children: React.ReactNode; text: React.ReactNode }> = ({ children, text }) => (
  <AbsoluteFill style={{ background: "#000" }}>
    <Defs />
    <AbsoluteFill style={{ filter: "url(#pixelate)" }}>
      <svg width={THUMB_W} height={THUMB_H} viewBox="0 0 1920 1080" shapeRendering="crispEdges" style={{ position: "absolute", inset: 0 }}>
        <rect width={1920} height={1080} fill={PAL.sky} />
        {children}
      </svg>
      {text}
    </AbsoluteFill>
  </AbsoluteFill>
);

/** Big pixel text with a flat black outline (no shadow, no glow). */
const Word: React.FC<{ children: string; left: number; top: number; size: number; color?: string; width?: number; align?: "left" | "center" | "right" }> = ({
  children,
  left,
  top,
  size,
  color = "#ffffff",
  width,
  align = "left",
}) => (
  <div
    style={{
      position: "absolute",
      left,
      top,
      width,
      textAlign: align,
      fontFamily,
      fontSize: size,
      lineHeight: 1,
      color,
      WebkitTextStroke: `${size / 4}px #000`,
      paintOrder: "stroke fill",
      letterSpacing: 4,
      whiteSpace: "nowrap",
    }}
  >
    {children}
  </div>
);

const FRAME = 24;

/** Thumbnail 1: "FAR". Ember walks toward the glitching wall of the Far Lands, Echo looms behind him. */
export const ThumbFar: React.FC = () => (
  <Frame
    text={<Word left={640} top={500} size={176}>FAR</Word>}
  >
    <Stars frame={FRAME} seed={4} count={26} h={560} />
    <Rings cx={1500} cy={780} radii={[620, 460, 320, 200, 110]} color={PAL.sun} />
    <FarTowers colW={120} x0={1040} x1={1920} baseY={800} minH={360} maxH={760} seed={11} frame={FRAME} glitch={0.45} lit={1} />
    <Ground y={800} scroll={0} frozen />
    <Rings cx={340} cy={520} radii={[400, 270]} color={PAL.violet} />
    <SkinFigure kind="echo" skin={echoSkin} x={330} y={800} scale={1.4} sy={1.25} frame={FRAME} armL={14} armR={14} lean={-2} breath={0.7} legSpread={34} />
    <Backpack x={800} y={800} scale={1.25} />
    <SkinFigure kind="ember" skin={emberSkin} x={800} y={800} scale={1.25} frame={FRAME} armL={34} armR={-6} brow={-0.7} mouth={-0.2} lean={4} look={0.7} legSpread={44} />
  </Frame>
);

/** Thumbnail 2: "14.5 YEARS". One tiny walker, a trail of torches behind him, Echo waiting ahead. */
export const ThumbYears: React.FC = () => (
  <Frame
    text={
      <>
        <Word left={64} top={536} size={112}>14.5 YEARS</Word>
      </>
    }
  >
    <Stars frame={FRAME} seed={9} count={34} h={560} />
    <Rings cx={1580} cy={460} radii={[420, 290]} color={PAL.violet} />
    <Ground y={800} scroll={0} frozen />
    {[110, 470, 830].map((x, i) => (
      <Torch key={x} x={x} y={800} frame={FRAME} seed={i * 2} />
    ))}
        <SkinFigure kind="echo" skin={echoSkin} x={1580} y={800} scale={1.4} sy={1.25} frame={FRAME} armL={14} armR={14} lean={-3} breath={0.7} legSpread={34} />
    <Backpack x={1210} y={800} scale={1.1} patched />
    <SkinFigure kind="ember" skin={emberSkin} x={1210} y={800} scale={1.1} frame={FRAME} armL={30} armR={-4} brow={-0.4} mouth={0} lean={5} look={0.7} legSpread={42} />
  </Frame>
);

/** Thumbnail 3: "TURN BACK?" A big worried Ember faces Echo with the Far Lands cracking behind them. */
export const ThumbTurn: React.FC = () => (
  <Frame
    text={<Word left={56} top={56} size={96} color={PAL.violet}>TURN BACK?</Word>}
  >
    <Stars frame={FRAME} seed={2} count={20} h={400} />
    <Rings cx={960} cy={800} radii={[700, 500, 330, 190]} color={PAL.sun} />
    <FarTowers colW={120} x0={0} x1={1920} baseY={820} minH={240} maxH={520} seed={5} frame={FRAME} glitch={0.7} lit={0} />
    <Ground y={900} scroll={0} frozen />
    <Rings cx={1520} cy={540} radii={[460, 320]} color={PAL.violet} />
    <SkinFigure kind="echo" skin={echoSkin} x={1520} y={900} scale={1.4} sy={1.25} frame={FRAME} armL={18} armR={18} lean={-3} breath={0.7} legSpread={36} />
    <Backpack x={620} y={1060} scale={1.5} />
    <SkinFigure kind="ember" skin={emberSkin} x={620} y={1060} scale={1.5} frame={FRAME} armL={10} armR={10} brow={0.95} mouth={-0.6} lean={2} look={0.9} legSpread={34} />
  </Frame>
);
