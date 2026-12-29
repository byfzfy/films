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

// Shorts cover, 1080x1920, built on a real frame of the film (the 100% landing).
export const DisciplineThumb: React.FC<{ variant?: number }> = ({ variant = 0 }) => (
  <AbsoluteFill style={{ backgroundColor: "#07060e" }}>
    <Img src={staticFile("discipline/thumb-base.png")} style={{ width: 1080, height: 1920, objectFit: "cover" }} />
    <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(7,6,14,0.85) 0%, rgba(7,6,14,0) 38%, rgba(7,6,14,0) 70%, rgba(7,6,14,0.7) 100%)" }} />
    <div style={{ position: "absolute", top: 250, width: 1080, textAlign: "center" }}>
      {variant === 0 ? (
        <>
          <div style={txt(190, "#8fe3ff")}>DISCIPLINE</div>
          <div style={{ ...txt(130, "#fffaf0"), marginTop: 10 }}>VS</div>
          <div style={{ ...txt(190, "#ffcf3f"), marginTop: 10 }}>EGO</div>
        </>
      ) : (
        <>
          <div style={txt(170, "#fffaf0")}>SAME COURSE.</div>
          <div style={{ ...txt(170, "#ffe14a"), marginTop: 14 }}>BETTER TIMING.</div>
        </>
      )}
    </div>
  </AbsoluteFill>
);
