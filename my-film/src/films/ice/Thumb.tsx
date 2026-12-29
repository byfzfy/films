import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { loadFont } from "@remotion/google-fonts/Bangers";

const { fontFamily } = loadFont();
const INK = "#0d0a16";
const txt = (px: number, color: string): React.CSSProperties => ({
  fontFamily,
  fontSize: px,
  color,
  lineHeight: 0.95,
  WebkitTextStroke: `${px * 0.1}px ${INK}`,
  paintOrder: "stroke fill",
  textShadow: `0 ${px * 0.07}px 0 ${INK}, 0 0 ${px * 0.4}px rgba(0,0,0,0.7)`,
  letterSpacing: px * 0.02,
});

// Shorts cover, 1080x1920, on a real frame of the film.
export const IceThumb: React.FC<{ base: string; variant?: number }> = ({ base, variant = 0 }) => (
  <AbsoluteFill style={{ backgroundColor: "#050818" }}>
    <Img src={staticFile(base)} style={{ width: 1080, height: 1920, objectFit: "cover" }} />
    <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(5,8,24,0.9) 0%, rgba(5,8,24,0) 34%)" }} />
    <div style={{ position: "absolute", top: 120, width: 1080, textAlign: "center", transform: "rotate(-3deg)" }}>
      <div style={txt(140, "#fffaf0")}>THE ICE IS</div>
      <div style={{ ...txt(220, "#7fdcff"), marginTop: 4 }}>CRACKING</div>
      <div style={{ ...txt(110, "#ffe14a"), marginTop: 10 }}>{variant === 0 ? "WHO SURVIVES?" : "ONLY 1 SURVIVES"}</div>
    </div>
  </AbsoluteFill>
);
