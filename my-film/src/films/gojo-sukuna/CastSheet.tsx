// Character design sheet for approval (identity sheet, not final line quality):
// bust portrait + full-body pose + black silhouette + 3 expressions + palette + identity notes.
// Animated (192 frames): blink, eye darts and hair/coat sway prove the drawings are rigged, not static images.
import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame } from "remotion";
import { loadFont } from "@remotion/google-fonts/Bangers";
import { AnimeHead, CharDef, Expr, NEUTRAL } from "./AnimeHead";
import { CastBody } from "./CastBody";
import { KAI, RENJI } from "./cast";

const { fontFamily } = loadFont();
export const SHEET_W = 2400;
export const SHEET_H = 1350;

const NOTES: Record<string, { name: string; role: string; lines: string[] }> = {
  kai: { name: "KAI", role: "THE TIDE", lines: ["Calm and precise; never wastes a move.", "Dark teal hair, long side fringe, small braid.", "Charcoal mandarin-collar long coat, tall boots.",
    "Bandaged right forearm hides glowing sigils.", "Power: bends the rain into rings, walls, blades.", "Reveal: tears off the bandage, eyes ignite teal."] },
  renji: { name: "RENJI", role: "THE INK BLADE", lines: ["Restless and theatrical; grins at danger.", "Wine-red high ponytail, long side bangs.", "Black suit, one-sleeved crimson haori, wraps.",
    "Thin scar across the nose bridge; gold eyes.", "Power: a calligraphy brush-staff that cuts in ink.", "Every stroke leaves crimson glyphs that burst."] },
};

const Panel: React.FC<{ c: CharDef; x: number; e: Expr }> = ({ c, x, e }) => {
  const n = NOTES[c.id];
  const exprs: [string, Expr][] = [
    ["CALM", { ...NEUTRAL, sway: e.sway, blink: e.blink }],
    ["FIERCE", { ...NEUTRAL, brow: 1, mouth: -0.6, glow: 1, blink: 0.32, lookX: -0.7, sway: e.sway }],
    ["GRIN", { ...NEUTRAL, brow: -0.5, mouth: 1, open: 0.7, blink: 0.4, sway: e.sway }],
  ];
  return (
    <g transform={`translate(${x} 0)`}>
      <rect x={20} y={20} width={1160} height={1310} rx={24} fill="#141222" stroke="#2c2840" strokeWidth={3} />
      <text x={60} y={118} fontFamily={fontFamily} fontSize={96} fill="#fffaf0" stroke="#07060e" strokeWidth={6} paintOrder="stroke fill">{n.name}</text>
      <text x={60 + n.name.length * 52 + 30} y={112} fontFamily={fontFamily} fontSize={44} fill={c.iris[2]}>{n.role}</text>
      {/* bust */}
      <rect x={40} y={150} width={560} height={860} rx={18} fill="url(#bg)" />
      <svg x={40} y={150} width={560} height={860} viewBox="200 160 640 983">
        <AnimeHead c={c} e={e} inst={`b${c.id}`} />
      </svg>
      {/* notes under the bust */}
      {n.lines.map((l, i) => (
        <text key={i} x={56} y={1056 + i * 42} fontFamily="Segoe UI, Arial" fontSize={26} fill="#d8d4ea">{l}</text>
      ))}
      {/* full body */}
      <rect x={616} y={150} width={268} height={1160} rx={18} fill="url(#bg)" />
      <svg x={616} y={180} width={268} height={1110} viewBox="0 0 300 1000" overflow="visible">
        <CastBody c={c} e={e} inst={`f${c.id}`} />
      </svg>
      {/* expressions */}
      {exprs.map(([label, ex], i) => (
        <g key={label}>
          <svg x={900} y={150 + i * 262} width={260} height={246} viewBox="300 300 440 416">
            <rect x={0} y={0} width={1000} height={1000} fill="#1c1930" />
            <AnimeHead c={c} e={ex} inst={`x${i}${c.id}`} />
          </svg>
          <rect x={900} y={150 + i * 262} width={260} height={246} rx={12} fill="none" stroke="#2c2840" strokeWidth={3} />
          <text x={912} y={384 + i * 262} fontFamily={fontFamily} fontSize={30} fill="#fffaf0" stroke="#07060e" strokeWidth={4} paintOrder="stroke fill">{label}</text>
        </g>
      ))}
      {/* palette */}
      <g transform="translate(900 940)">
        {[...c.hair, c.iris[0], c.iris[1]].map((col, i) => (
          <rect key={i} x={i * 52} y={0} width={46} height={46} rx={8} fill={col} stroke="#000" strokeWidth={2} />
        ))}
      </g>
      {/* silhouette read test */}
      <rect x={900} y={1004} width={260} height={306} rx={12} fill="#c9c4d8" />
      <svg x={960} y={1010} width={140} height={296} viewBox="0 0 300 1000" overflow="visible">
        <CastBody c={c} e={e} inst={`s${c.id}`} silhouette />
      </svg>
      <text x={912} y={1300} fontFamily={fontFamily} fontSize={24} fill="#07060e">SILHOUETTE</text>
    </g>
  );
};

export const CastSheet: React.FC = () => {
  const f = useCurrentFrame();
  const blinkPhase = f % 72;
  const blink = blinkPhase < 6 ? Math.sin((blinkPhase / 6) * Math.PI) : 0;
  const e: Expr = { ...NEUTRAL, blink, lookX: interpolate(f % 96, [0, 40, 48, 88, 96], [0, 0, -0.7, -0.7, 0]), sway: f / 9 };
  return (
    <AbsoluteFill style={{ background: "#07060e" }}>
      <svg width={SHEET_W} height={SHEET_H}>
        <defs>
          <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#2a2a4a" />
            <stop offset="1" stopColor="#0d0c18" />
          </linearGradient>
          <filter id="sil"><feFlood floodColor="#07060e" /><feComposite in2="SourceAlpha" operator="in" /></filter>
        </defs>
        <Panel c={KAI} x={0} e={e} />
        <Panel c={RENJI} x={1200} e={{ ...e, sway: e.sway + 1.3 }} />
      </svg>
    </AbsoluteFill>
  );
};
