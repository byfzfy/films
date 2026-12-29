import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { loadFont } from "@remotion/google-fonts/Bangers";

const { fontFamily } = loadFont();
const INK = "#0d0a16";
const txt = (px: number, color: string): React.CSSProperties => ({
  fontFamily, fontSize: px, color, lineHeight: 0.95, WebkitTextStroke: `${px * 0.1}px ${INK}`, paintOrder: "stroke fill",
  textShadow: `0 ${px * 0.07}px 0 ${INK}, 0 0 ${px * 0.4}px rgba(0,0,0,0.7)`, letterSpacing: px * 0.02,
});
const LINES: [string, string, string][] = [["ONLY 1", "GETS IT", "TO THE TOP"], ["WHO GETS IT", "TO THE TOP?", ""], ["DON'T", "LET GO", "WHICH ARE YOU?"]];

// Shorts cover, 1080x1920, on a real frame of the film.
export const BoulderThumb: React.FC<{ base: string; variant?: number }> = ({ base, variant = 0 }) => {
  const [a, b, c] = LINES[variant];
  return (
    <AbsoluteFill style={{ backgroundColor: "#05040c" }}>
      <Img src={staticFile(base)} style={{ width: 1080, height: 1920, objectFit: "cover" }} />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(5,4,12,1) 0%, rgba(5,4,12,1) 16%, rgba(5,4,12,0) 26%)" }} />
      <div style={{ position: "absolute", top: 70, width: 1080, textAlign: "center", transform: "rotate(-3deg)" }}>
        <div style={txt(130, "#fffaf0")}>{a}</div>
        <div style={{ ...txt(190, "#ffe14a"), marginTop: 4 }}>{b}</div>
        <div style={{ ...txt(96, "#9cc2ff"), marginTop: 8 }}>{c}</div>
      </div>
    </AbsoluteFill>
  );
};
