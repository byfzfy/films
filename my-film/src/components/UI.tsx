import React, { createContext, useContext } from "react";
import { interpolate, spring, useVideoConfig } from "remotion";
import { BAR, COLORS, FONT, H, W } from "./theme";

export type Theme = { font: string; text: string; accent: string; titleText: string; titleBg: string; scale: number; /** No glow or shadow at all (pixel films). */ flat?: boolean };
export const ThemeCtx = createContext<Theme>({ font: FONT, text: COLORS.white, accent: COLORS.accent, titleText: COLORS.white, titleBg: "#000", scale: 1 });
const useTheme = () => useContext(ThemeCtx);

export const Letterbox: React.FC = () => (
  <>
    <div style={{ position: "absolute", left: 0, top: 0, width: W, height: BAR, background: "#000" }} />
    <div style={{ position: "absolute", left: 0, bottom: 0, width: W, height: BAR, background: "#000" }} />
  </>
);

export const DayCounter: React.FC<{ frame: number; day: number | string; changedAt?: number }> = ({ frame, day, changedAt = -100 }) => {
  const th = useTheme();
  const { fps } = useVideoConfig();
  const local = frame - changedAt;
  const pop = local >= 0 && local < 20 ? 1 + 0.35 * spring({ frame: local, fps, config: { damping: 6, stiffness: 220 }, durationInFrames: 20 }) * Math.max(0, 1 - local / 20) : 1;
  return (
    <div
      style={{
        position: "absolute",
        left: 70,
        top: 84,
        fontFamily: th.font,
        fontWeight: 700,
        fontSize: 34 * th.scale,
        letterSpacing: 3,
        color: th.text,
        opacity: 0.85,
        transform: `scale(${pop})`,
        transformOrigin: "left center",
      }}
    >
      DAY {typeof day === "number" ? day.toLocaleString("en-US") : day}
    </div>
  );
};

/** Narrator: small, white, top centre, 8 words max, fades in and out. */
export const Narrator: React.FC<{ frame: number; from: number; to: number; text: string }> = ({ frame, from, to, text }) => {
  const th = useTheme();
  const opacity = interpolate(frame, [from, from + 10, to - 10, to], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  if (opacity <= 0) return null;
  return (
    <div
      style={{
        position: "absolute",
        left: 0,
        width: W,
        top: 86,
        textAlign: "center",
        fontFamily: th.font,
        fontWeight: 700,
        fontSize: 34 * th.scale,
        color: th.text,
        opacity,
      }}
    >
      {text}
    </div>
  );
};

/** Lines from the shadow, shown in the accent colour beside it. */
export const ShadowLine: React.FC<{ frame: number; from: number; to: number; text: string; x: number; y: number; px?: number }> = ({ frame, from, to, text, x, y, px }) => {
  const th = useTheme();
  const opacity = interpolate(frame, [from, from + 8, to - 8, to], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  if (opacity <= 0) return null;
  const drift = interpolate(frame, [from, to], [0, 18]);
  return (
    <div
      style={{
        position: "absolute",
        left: x + drift,
        top: y,
        fontFamily: th.font,
        fontWeight: 700,
        fontSize: px ?? 64 * th.scale,
        color: th.accent,
        textShadow: th.flat ? undefined : `0 0 18px ${th.accent}, 0 0 44px ${th.accent}88`,
        opacity,
      }}
    >
      {text}
    </div>
  );
};

export const RepPop: React.FC<{ frame: number; at: number; text: string; x: number; y: number }> = ({ frame, at, text, x, y }) => {
  const th = useTheme();
  const { fps } = useVideoConfig();
  const local = frame - at;
  if (local < 0 || local > 28) return null;
  const s = spring({ frame: local, fps, config: { damping: 8, stiffness: 240 } });
  const opacity = interpolate(local, [0, 2, 20, 28], [0, 1, 1, 0]);
  return (
    <div
      style={{
        position: "absolute",
        left: x - 150,
        width: 300,
        textAlign: "center",
        top: y - interpolate(local, [0, 28], [0, 40]),
        fontFamily: th.font,
        fontWeight: 700,
        fontSize: 150 * th.scale,
        color: th.text,
        opacity,
        transform: `scale(${s})`,
        textShadow: th.flat ? undefined : "0 0 24px rgba(255,255,255,0.35)",
      }}
    >
      {text}
    </div>
  );
};

export const Flash: React.FC<{ frame: number; at: number; len?: number }> = ({ frame, at, len = 5 }) => {
  const local = frame - at;
  if (local < 0 || local > len) return null;
  const opacity = interpolate(local, [0, 1, len], [0, 0.85, 0]);
  return <div style={{ position: "absolute", inset: 0, background: "#fff", opacity }} />;
};

export const SpeedLines: React.FC<{ frame: number; at: number; cx: number; cy: number }> = ({ frame, at, cx, cy }) => {
  const local = frame - at;
  if (local < 0 || local > 8) return null;
  const opacity = interpolate(local, [0, 8], [0.9, 0]);
  const lines = Array.from({ length: 34 }, (_, i) => {
    const r = (n: number) => Math.abs(Math.sin(i * 12.9898 + n * 78.233) * 43758.5453) % 1;
    const angle = (i / 34) * Math.PI * 2 + r(1) * 0.1;
    const r1 = 260 + r(2) * 220 + local * 40;
    const r2 = r1 + 500 + r(3) * 500;
    return { x1: cx + Math.cos(angle) * r1, y1: cy + Math.sin(angle) * r1, x2: cx + Math.cos(angle) * r2, y2: cy + Math.sin(angle) * r2, w: 3 + r(4) * 7 };
  });
  return (
    <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
      {lines.map((l, i) => (
        <line key={i} x1={l.x1} y1={l.y1} x2={l.x2} y2={l.y2} stroke="#fff" strokeWidth={l.w} strokeLinecap="round" opacity={opacity} />
      ))}
    </svg>
  );
};

/** Title card: one word types on, wavy accent underline, one white line, one accent line, fade to black. */
export const TitleCard: React.FC<{
  frame: number;
  word: string;
  whiteLine: string;
  accentLine: string;
  typeStart?: number;
  typeEvery?: number;
  fadeOutFrom: number;
  length: number;
}> = ({ frame, word, whiteLine, accentLine, typeStart = 4, typeEvery = 9, fadeOutFrom, length }) => {
  const th = useTheme();
  const typed = Math.max(0, Math.min(word.length, Math.floor((frame - typeStart) / typeEvery) + 1));
  const underlineStart = typeStart + word.length * typeEvery + 2;
  const draw = interpolate(frame, [underlineStart, underlineStart + 20], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const whiteStart = underlineStart + 14;
  const accentStart = whiteStart + 14;
  const fadeIn = (start: number) => interpolate(frame, [start, start + 12], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const fadeOut = interpolate(frame, [fadeOutFrom, length - 1], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });

  const phase = frame * 0.35;
  const wave = (() => {
    const pts: string[] = [];
    const n = 60;
    for (let i = 0; i <= n; i++) {
      const px = (i / n) * 1000;
      const py = 12 + Math.sin((i / n) * Math.PI * 6 - phase) * 7;
      pts.push(`${i === 0 ? "M" : "L"} ${px.toFixed(1)} ${py.toFixed(1)}`);
    }
    return pts.join(" ");
  })();

  return (
    <div style={{ position: "absolute", inset: 0, background: th.titleBg }}>
      <div style={{ position: "absolute", left: 0, width: W, top: 250, textAlign: "center" }}>
        <div style={{ display: "inline-block", position: "relative", fontFamily: th.font, fontWeight: 700, fontSize: 230 * th.scale, letterSpacing: 16, color: th.titleText, lineHeight: 1 }}>
          {word.split("").map((c, i) => (
            <span key={i} style={{ opacity: i < typed ? 1 : 0 }}>
              {c}
            </span>
          ))}
          <svg viewBox="0 0 1000 24" preserveAspectRatio="none" style={{ position: "absolute", left: 0, bottom: -26, width: "100%", height: 24, overflow: "visible" }}>
            <path
              d={wave}
              fill="none"
              stroke={th.accent}
              strokeWidth={8}
              strokeLinecap="round"
              pathLength={1}
              strokeDasharray={1}
              strokeDashoffset={1 - draw}
              style={th.flat ? undefined : { filter: `drop-shadow(0 0 10px ${th.accent})` }}
            />
          </svg>
        </div>
      </div>
      <div style={{ position: "absolute", left: 0, width: W, top: 590, textAlign: "center", fontFamily: th.font, fontWeight: 700, fontSize: 54 * th.scale, color: th.titleText, opacity: fadeIn(whiteStart) }}>{whiteLine}</div>
      <div
        style={{
          position: "absolute",
          left: 0,
          width: W,
          top: 670,
          textAlign: "center",
          fontFamily: th.font,
          fontWeight: 700,
          fontSize: 46 * th.scale,
          color: th.accent,
          textShadow: th.flat ? undefined : `0 0 16px ${th.accent}99`,
          opacity: fadeIn(accentStart),
        }}
      >
        {accentLine}
      </div>
      <div style={{ position: "absolute", inset: 0, background: "#000", opacity: fadeOut }} />
    </div>
  );
};
