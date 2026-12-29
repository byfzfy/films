import React from "react";
import { AbsoluteFill } from "remotion";
import { loadFont } from "@remotion/google-fonts/Bangers";

const { fontFamily } = loadFont();

/** Thick ink outline + hard drop shadow, readable at phone size. */
export const thumbStroke = (px: number): React.CSSProperties => ({
  WebkitTextStroke: `${px}px #0d0a16`,
  paintOrder: "stroke fill",
  textShadow: `0 ${Math.round(px * 0.7)}px 0 #0d0a16, 0 0 40px rgba(0,0,0,0.75)`,
});

export type ThumbLine = { text: string; size: number; color?: string };

/**
 * Thumbnail text block in the channel style (Bangers, cream-white, one yellow/red hit word).
 * `y` is the top of the block in px. Shorts covers keep text out of the bottom 22% (YouTube UI);
 * long-form keeps it out of the bottom-right corner (timestamp).
 */
export const ThumbText: React.FC<{ lines: ThumbLine[]; y: number; align?: "center" | "left"; x?: number }> = ({
  lines,
  y,
  align = "center",
  x = 40,
}) => (
  <div style={{ position: "absolute", left: x, right: 40, top: y, textAlign: align, fontFamily, lineHeight: 0.95 }}>
    {lines.map((l, i) => (
      <div key={i} style={{ fontSize: l.size, color: l.color ?? "#fffaf0", ...thumbStroke(Math.max(8, Math.round(l.size / 14))) }}>
        {l.text}
      </div>
    ))}
  </div>
);

/** Darkens the text side of the frame so the words pop; `from` is where the shade starts (0-100 %). */
export const ThumbShade: React.FC<{ dir?: "top" | "bottom" | "left"; from?: number; strength?: number }> = ({
  dir = "bottom",
  from = 50,
  strength = 0.75,
}) => {
  const angle = dir === "bottom" ? "180deg" : dir === "top" ? "0deg" : "270deg";
  return <AbsoluteFill style={{ background: `linear-gradient(${angle}, rgba(0,0,0,0) ${from}%, rgba(0,0,0,${strength}) 100%)` }} />;
};

/** Still punch-in on a real film frame: scale around a focal point. */
export const ThumbPunch: React.FC<{ scale?: number; ox?: number; oy?: number; children: React.ReactNode }> = ({
  scale = 1,
  ox = 50,
  oy = 50,
  children,
}) => <AbsoluteFill style={{ transform: `scale(${scale})`, transformOrigin: `${ox}% ${oy}%` }}>{children}</AbsoluteFill>;
