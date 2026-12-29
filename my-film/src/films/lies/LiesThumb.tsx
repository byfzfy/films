import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { loadFont } from "@remotion/google-fonts/Bangers";

const { fontFamily } = loadFont();
const t = (w: number): React.CSSProperties => ({ fontFamily, WebkitTextStroke: `${w}px #0d0a16`, paintOrder: "stroke fill", lineHeight: 0.95, textShadow: "0 9px 0 rgba(0,0,0,0.5)" });

/** 1280x720: the same boy in the same sweater at 12 and at 83. One idea: 1 lie = 1 year. */
export const LiesThumb: React.FC = () => (
  <AbsoluteFill style={{ background: "#ffc02e", overflow: "hidden" }}>
    <svg width={1280} height={720} style={{ position: "absolute" }}>
      <defs>
        <radialGradient id="a" cx="22%" cy="45%" r="75%"><stop offset="0%" stopColor="#fff0a0" /><stop offset="100%" stopColor="#ffa51f" /></radialGradient>
        <radialGradient id="b" cx="80%" cy="40%" r="75%"><stop offset="0%" stopColor="#6fb8ff" /><stop offset="100%" stopColor="#24389a" /></radialGradient>
      </defs>
      <rect width={1280} height={720} fill="url(#a)" />
      <path d="M700 0 L1280 0 L1280 720 L560 720 Z" fill="url(#b)" />
      <path d="M700 0 L560 720" stroke="#fffaf0" strokeWidth={12} />
    </svg>
    <Img src={staticFile("life/lies-thumb.png")} style={{ position: "absolute", left: 0, top: 0, width: 1280, height: 720, filter: "saturate(1.12) contrast(1.05) drop-shadow(0 14px 0 rgba(0,0,0,0.28))" }} />
    <div style={{ position: "absolute", left: 0, right: 0, bottom: 14, textAlign: "center", transform: "rotate(-2deg)" }}>
      <span style={{ ...t(28), fontSize: 176, color: "#ffffff" }}>1 LIE </span>
      <span style={{ ...t(28), fontSize: 176, color: "#ffe14a" }}>= +1 YEAR</span>
    </div>
  </AbsoluteFill>
);
