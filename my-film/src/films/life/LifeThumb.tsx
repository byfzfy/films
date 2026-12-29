import React from "react";
import { AbsoluteFill } from "remotion";
import { loadFont } from "@remotion/google-fonts/Bangers";
import { Folk, BabyFolk, INK } from "./folk";
import { ToonDefs, Glow, Stars } from "../far/toon";
import { rnd } from "../far/art";

loadFont();

/** 1280x720 thumbnail: the format's "AGE 0 vs the legend" split, in our own art. */
export const LifeThumb: React.FC<{ variant?: number }> = ({ variant = 0 }) => {
  const word = ["NO TALENT", "ZERO GIFTS", "5 A.M."][variant] ?? "NO TALENT";
  return (
    <AbsoluteFill style={{ background: "#07060e" }}>
      <svg width={1280} height={720} viewBox="0 0 1280 720">
        <ToonDefs />
        {/* left: the nursery at night */}
        <rect x={0} y={0} width={560} height={720} fill="#22305a" />
        {Array.from({ length: 30 }, (_, i) => (
          <path key={i} transform={`translate(${rnd(i * 2.3) * 560} ${rnd(i * 4.1) * 720}) scale(0.6)`} d="M 0 -14 L 4 -4 L 14 0 L 4 4 L 0 14 L -4 4 L -14 0 L -4 -4 Z" fill="#3a4a80" />
        ))}
        <Glow cx={280} cy={420} r={380} kind="warm" opacity={0.55} />
        <g stroke={INK} strokeWidth={7}>
          {Array.from({ length: 7 }, (_, i) => <rect key={i} x={70 + i * 72} y={470} width={16} height={250} fill="#d8a870" />)}
          <rect x={50} y={460} width={480} height={26} rx={8} fill="#e8b880" />
        </g>
        <BabyFolk who="you" x={290} y={430} k={2.9} t={7} cry />
        {/* right: the stadium */}
        <path d="M 560 0 L 1280 0 L 1280 720 L 500 720 Z" fill="#0c0a22" />
        <g clipPath="url(#rightHalf)">
          <Stars frame={3} seed={4} count={20} w={1280} h={260} />
          {Array.from({ length: 160 }, (_, i) => (
            <circle key={i} cx={560 + rnd(i * 1.3) * 720} cy={200 + rnd(i * 2.9) * 260} r={8} fill={["#3a2a6a", "#2a3a6a", "#4a2a5a"][i % 3]} />
          ))}
          <Glow cx={1180} cy={60} r={520} kind="moon" opacity={0.9} />
          <Glow cx={900} cy={430} r={420} kind="sun" opacity={0.55} />
        </g>
        <defs>
          <clipPath id="rightHalf">
            <path d="M 560 0 L 1280 0 L 1280 720 L 500 720 Z" />
          </clipPath>
        </defs>
        <g transform="translate(900 1060) scale(2.15) translate(-900 -720)">
          <Folk who="you" age="young" act="stand" x={900} y={720} f={-1} mood="smirk" t={4} seed={2} athletic number="4" />
        </g>
        {/* gold medal */}
        <g transform="translate(930 640)">
          <path d="M -30 -90 L 0 0 L 30 -90" stroke="#d83a3a" strokeWidth={14} fill="none" />
          <circle cx={0} cy={18} r={36} fill="#ffcf3a" stroke={INK} strokeWidth={7} />
          <text x={0} y={32} textAnchor="middle" fontFamily="Bangers" fontSize={40} fill="#a87a10">1</text>
        </g>
        {/* split line */}
        <path d="M 560 0 L 500 720" stroke={INK} strokeWidth={16} />
        <path d="M 560 0 L 500 720" stroke="#fffaf0" strokeWidth={6} />
        <rect x={0} y={0} width={1280} height={720} fill="url(#vignette)" />
      </svg>
      <div style={{ position: "absolute", left: 30, top: 18, fontFamily: "Bangers", fontSize: 108, color: "#fffaf0", WebkitTextStroke: `14px ${INK}`, paintOrder: "stroke fill", textShadow: "0 8px 0 rgba(0,0,0,0.6)" }}>AGE 0</div>
      <div style={{ position: "absolute", right: 34, top: 22, textAlign: "right", fontFamily: "Bangers", fontSize: 104, lineHeight: 0.92, color: "#ffe14a", WebkitTextStroke: `14px ${INK}`, paintOrder: "stroke fill", textShadow: "0 8px 0 rgba(0,0,0,0.6)" }}>
        {word}
      </div>
    </AbsoluteFill>
  );
};
