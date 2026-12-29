import React from "react";
import { AbsoluteFill, Sequence, interpolate, spring, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/google-fonts/Bangers";
import {
  BOARDS,
  DURATION,
  FPS,
  LAND_F,
  NET_Y,
  P1,
  P2,
  PLATFORMS,
  REVERSE_F,
  STAGE_LINE,
  TOP,
  WHEEL,
  p1Bob,
  p2Bob,
  surfaceY,
  wheelAngle,
  wheelSpinDir,
} from "./course";
import { CHARS, CharId, INK, StickDefs, Stickman, skeleton } from "./rig";
import { HEART, ORDER, netDip, poseAt } from "./actors";
import { CAPTIONS, Cam, DIALOGUE, END_TEXT_F, HITS, SFX, meterAt, shotAt, statusAt, storyFrame, voiceActive } from "./timeline";

const { fontFamily } = loadFont();
export const DISCIPLINE_FRAMES = DURATION;
export const DISCIPLINE_FPS = FPS;

const CREAM = "#fffaf0";
const YELLOW = "#ffe14a";
const ICE = "#8fe3ff";

const clamp = (v: number, a: number, b: number) => Math.max(a, Math.min(b, v));
const smooth = (t: number) => t * t * (3 - 2 * t);
const hash = (n: number) => {
  const s = Math.sin(n * 127.1 + 311.7) * 43758.5453;
  return s - Math.floor(s);
};

// ---------------------------------------------------------------------------------------
// camera
const camAt = (f: number): Cam => {
  const sh = shotAt(f);
  let c: Cam = sh.a;
  if (sh.b) {
    const t = smooth(clamp((f - sh.f0) / (sh.f1 - sh.f0), 0, 1));
    c = { x: sh.a.x + (sh.b.x - sh.a.x) * t, y: sh.a.y + (sh.b.y - sh.a.y) * t, s: sh.a.s + (sh.b.s - sh.a.s) * t };
  }
  if (sh.follow) {
    const p = poseAt(sh.follow, f);
    c = { ...c, x: c.x * 0.3 + p.hip[0] * 0.7 };
  }
  // shake from hits
  let sx = 0;
  let sy = 0;
  for (const h of HITS) {
    const t = f - h.f;
    if (t < 0 || t > 24) continue;
    const a = h.power * 16 * Math.exp(-t / 6);
    sx += (hash(f * 1.3 + h.f) - 0.5) * 2 * a;
    sy += (hash(f * 2.1 + h.f + 9) - 0.5) * 2 * a;
  }
  // punch-in on hits
  let punch = 0;
  for (const h of HITS) {
    const t = f - h.f;
    if (t >= 0 && t < 18) punch += h.power * 0.05 * Math.exp(-t / 5);
  }
  return { x: c.x + sx / c.s, y: c.y + sy / c.s, s: c.s * (1 + punch) };
};

// ---------------------------------------------------------------------------------------
// text
const outline = (px: number, color = CREAM): React.CSSProperties => ({
  fontFamily,
  color,
  fontSize: px,
  lineHeight: 1,
  WebkitTextStroke: `${Math.max(6, px * 0.09)}px ${INK}`,
  paintOrder: "stroke fill",
  textShadow: `0 ${px * 0.06}px 0 ${INK}, 0 ${px * 0.1}px ${px * 0.25}px rgba(0,0,0,0.6)`,
  letterSpacing: px * 0.02,
});

const Rich: React.FC<{ text: string; px: number; hi?: string }> = ({ text, px, hi = YELLOW }) => {
  const parts = text.split("*");
  return (
    <span>
      {parts.map((p, i) => (
        <span key={i} style={outline(px, i % 2 === 1 ? hi : CREAM)}>
          {p}
        </span>
      ))}
    </span>
  );
};

// ---------------------------------------------------------------------------------------
// background: arena stands, truss, sweeping spotlights (screen space, parallax)
const Arena: React.FC<{ f: number; cam: Cam }> = ({ f, cam }) => {
  const k = 0.55 + cam.s * 0.25;
  const ox = -cam.x * 0.18 * k;
  const oy = -(cam.y - 1000) * 0.25 * k;
  const rows = 7;
  const crowd: React.ReactNode[] = [];
  for (let r = 0; r < rows; r++) {
    const y = 560 + r * 66 * k + oy;
    const step = 46 * k;
    const shift = ((ox * (0.6 + r * 0.08)) % step) - step;
    for (let i = 0; i < 1300 / step + 2; i++) {
      const x = shift + i * step;
      const id = r * 1000 + i + Math.floor((ox * (0.6 + r * 0.08)) / step) * -1;
      const bobY = Math.sin(f * 0.15 + id) * (f > 1994 ? 4 : 1.5) * k;
      crowd.push(<circle key={`c${r}-${i}`} cx={x} cy={y + bobY} r={15 * k} fill={r % 2 ? "#1b1236" : "#21163f"} />);
      crowd.push(<rect key={`b${r}-${i}`} x={x - 19 * k} y={y + 12 * k + bobY} width={38 * k} height={44 * k} rx={14 * k} fill={r % 2 ? "#170f2e" : "#1c1338"} />);
      const tw = hash(id * 3.7 + Math.floor(f / 9));
      if (tw > 0.965) crowd.push(<circle key={`p${r}-${i}`} cx={x + 6 * k} cy={y - 4 * k + bobY} r={4 * k} fill="#fffbe6" opacity={0.9} />);
    }
  }
  // spotlights
  const beams = [
    { x: 120, c: "#9a5cff", sp: 0.011, ph: 0 },
    { x: 420, c: "#6fd8ff", sp: 0.009, ph: 2 },
    { x: 700, c: "#ff4fa0", sp: 0.013, ph: 4 },
    { x: 980, c: "#ffc36a", sp: 0.01, ph: 1 },
  ];
  let flash = 0;
  for (const h of HITS) {
    const t = f - h.f;
    if (t >= 0 && t < 30) flash += h.power * Math.exp(-t / 8);
  }
  return (
    <g>
      <rect x={0} y={0} width={1080} height={1920} fill="url(#sky)" />
      {/* back wall panels */}
      {Array.from({ length: 9 }).map((_, i) => {
        const step = 300 * k;
        const x = ((ox * 0.5) % step) - step + i * step;
        return <rect key={`w${i}`} x={x} y={150 + oy * 0.5} width={step - 16} height={360 * k} rx={10} fill="#140d2a" stroke="#2a1d52" strokeWidth={3} />;
      })}
      {/* jumbotron */}
      <g transform={`translate(${540 + ox * 0.35} ${300 + oy * 0.4}) scale(${k})`}>
        <rect x={-260} y={-110} width={520} height={220} rx={18} fill="#0b0818" stroke="#3b2a72" strokeWidth={8} />
        <rect x={-244} y={-94} width={488} height={188} rx={10} fill="#120c2a" />
        <text x={0} y={-22} textAnchor="middle" fontFamily={fontFamily} fontSize={58} fill="#6fd8ff" opacity={0.75}>
          OBSTACLE
        </text>
        <text x={0} y={46} textAnchor="middle" fontFamily={fontFamily} fontSize={58} fill="#ff4fa0" opacity={0.75}>
          SHOWDOWN
        </text>
        {Array.from({ length: 12 }).map((_, i) => (
          <rect key={i} x={-244} y={-94 + i * 16} width={488} height={3} fill="#000" opacity={0.25} />
        ))}
      </g>
      {crowd}
      {/* truss */}
      <rect x={-20} y={84} width={1120} height={26} fill="#1a1430" stroke={INK} strokeWidth={4} />
      {Array.from({ length: 24 }).map((_, i) => {
        const x = ((ox * 0.8) % 50) - 50 + i * 50;
        return <path key={`t${i}`} d={`M ${x} 86 L ${x + 25} 108 L ${x + 50} 86`} stroke="#2d2350" strokeWidth={4} fill="none" />;
      })}
      {beams.map((b, i) => {
        const a = Math.sin(f * b.sp + b.ph) * 0.55 + (i - 1.5) * 0.12;
        const L = 2300;
        const w = 0.13;
        const p1 = [b.x + Math.sin(a - w) * L, 100 + Math.cos(a - w) * L];
        const p2 = [b.x + Math.sin(a + w) * L, 100 + Math.cos(a + w) * L];
        return (
          <g key={`s${i}`} style={{ mixBlendMode: "screen" }}>
            <polygon points={`${b.x},100 ${p1[0]},${p1[1]} ${p2[0]},${p2[1]}`} fill={`url(#beam${i})`} opacity={0.36 + flash * 0.3} />
            <circle cx={b.x} cy={100} r={20} fill={b.c} stroke={INK} strokeWidth={5} />
            <circle cx={b.x} cy={100} r={60} fill={`url(#glowc${i})`} />
          </g>
        );
      })}
    </g>
  );
};

// ---------------------------------------------------------------------------------------
// the course (world space)
const Platform: React.FC<{ x0: number; x1: number; edge?: string }> = ({ x0, x1, edge = "#6fd8ff" }) => (
  <g>
    <rect x={x0 + 26} y={TOP + 40} width={Math.max(0, x1 - x0 - 52)} height={900} fill="url(#pillar)" />
    <rect x={x0} y={TOP} width={x1 - x0} height={56} rx={8} fill="url(#deck)" stroke={INK} strokeWidth={7} />
    <rect x={x0 + 8} y={TOP + 6} width={x1 - x0 - 16} height={7} rx={3} fill="#ffffff" opacity={0.25} />
    <rect x={x0 + 4} y={TOP + 44} width={x1 - x0 - 8} height={6} fill={edge} opacity={0.85} />
    {Array.from({ length: Math.max(0, Math.floor((x1 - x0) / 90)) }).map((_, i) => (
      <circle key={i} cx={x0 + 45 + i * 90} cy={TOP + 28} r={5} fill="#0d0a16" opacity={0.6} />
    ))}
  </g>
);

const Pendulum: React.FC<{ pivot: [number, number]; bob: [number, number]; r: number; stripe: string }> = ({ pivot, bob, r, stripe }) => (
  <g>
    <rect x={pivot[0] - 70} y={pivot[1] - 30} width={140} height={30} rx={6} fill="#2a2148" stroke={INK} strokeWidth={6} />
    <line x1={pivot[0]} y1={-400} x2={pivot[0]} y2={pivot[1] - 30} stroke="#2a2148" strokeWidth={22} />
    <line x1={pivot[0]} y1={pivot[1]} x2={bob[0]} y2={bob[1]} stroke={INK} strokeWidth={18} strokeLinecap="round" />
    <line x1={pivot[0]} y1={pivot[1]} x2={bob[0]} y2={bob[1]} stroke="#9aa3c8" strokeWidth={8} strokeLinecap="round" strokeDasharray="14 8" />
    <circle cx={pivot[0]} cy={pivot[1]} r={14} fill="#c9cfe8" stroke={INK} strokeWidth={6} />
    <circle cx={bob[0]} cy={bob[1]} r={r * 1.9} fill="url(#glowRed)" style={{ mixBlendMode: "screen" }} />
    <circle cx={bob[0]} cy={bob[1]} r={r} fill="url(#bobFill)" stroke={INK} strokeWidth={8} />
    <path d={`M ${bob[0] - r * 0.92} ${bob[1] - r * 0.3} L ${bob[0] + r * 0.92} ${bob[1] - r * 0.3} M ${bob[0] - r * 0.92} ${bob[1] + r * 0.3} L ${bob[0] + r * 0.92} ${bob[1] + r * 0.3}`} stroke={stripe} strokeWidth={r * 0.22} />
    <circle cx={bob[0] - r * 0.35} cy={bob[1] - r * 0.4} r={r * 0.18} fill="#ffffff" opacity={0.55} />
  </g>
);

const BoardG: React.FC<{ b: (typeof BOARDS)[number]; f: number }> = ({ b, f }) => {
  const deg = (b.tilt(f) * 180) / Math.PI;
  return (
    <g>
      <rect x={b.px - 18} y={TOP + 70} width={36} height={900} fill="url(#pillar)" />
      <path d={`M ${b.px} ${TOP + 18} L ${b.px - 46} ${TOP + 96} L ${b.px + 46} ${TOP + 96} Z`} fill="#3a2f63" stroke={INK} strokeWidth={7} strokeLinejoin="round" />
      <g transform={`rotate(${deg} ${b.px} ${TOP})`}>
        <rect x={b.x[0]} y={TOP} width={b.x[1] - b.x[0]} height={28} rx={8} fill="url(#plank)" stroke={INK} strokeWidth={7} />
        <rect x={b.x[0] + 10} y={TOP + 5} width={b.x[1] - b.x[0] - 20} height={5} rx={2} fill="#fff" opacity={0.3} />
        {[0.18, 0.5, 0.82].map((u) => (
          <rect key={u} x={b.x[0] + (b.x[1] - b.x[0]) * u - 6} y={TOP + 4} width={12} height={20} fill="#ffd36a" opacity={0.75} />
        ))}
      </g>
      <circle cx={b.px} cy={TOP + 12} r={11} fill="#c9cfe8" stroke={INK} strokeWidth={5} />
    </g>
  );
};

const Wheel: React.FC<{ f: number }> = ({ f }) => {
  const a = wheelAngle(f);
  const deg = (a * 180) / Math.PI;
  const dir = wheelSpinDir(f);
  const sinceRev = f - REVERSE_F;
  const revFlash = sinceRev >= 0 && sinceRev < 90 ? (Math.floor(sinceRev / 6) % 2 === 0 ? 1 : 0.35) : 0;
  const { cx, cy, r, pad } = WHEEL;
  const arc = (rr: number, a0: number, a1: number) =>
    `M ${cx + rr * Math.cos(a0)} ${cy + rr * Math.sin(a0)} A ${rr} ${rr} 0 0 1 ${cx + rr * Math.cos(a1)} ${cy + rr * Math.sin(a1)}`;
  const landed = f >= LAND_F;
  return (
    <g>
      <rect x={cx - 26} y={cy} width={52} height={800} fill="url(#pillar)" />
      <circle cx={cx} cy={cy} r={r + 60} fill="url(#glowGreen)" opacity={landed ? 0.9 : 0.35} style={{ mixBlendMode: "screen" }} />
      <circle cx={cx} cy={cy} r={r} fill="url(#drum)" stroke={INK} strokeWidth={9} />
      <g transform={`rotate(${deg} ${cx} ${cy})`}>
        {Array.from({ length: 8 }).map((_, i) => {
          const q = (i / 8) * Math.PI * 2;
          return <line key={i} x1={cx} y1={cy} x2={cx + Math.cos(q) * (r - 24)} y2={cy + Math.sin(q) * (r - 24)} stroke="#2a2148" strokeWidth={12} />;
        })}
        <circle cx={cx} cy={cy} r={r - 10} fill="none" stroke="#ff3b4a" strokeWidth={18} strokeDasharray="34 30" />
      </g>
      {/* the landing pad */}
      <path d={arc(r - 2, a - pad, a + pad)} stroke={INK} strokeWidth={34} fill="none" strokeLinecap="round" />
      <path d={arc(r - 2, a - pad, a + pad)} stroke="#5dff8f" strokeWidth={20} fill="none" strokeLinecap="round" />
      <circle cx={cx + Math.cos(a) * r} cy={cy + Math.sin(a) * r} r={70} fill="url(#glowGreen)" style={{ mixBlendMode: "screen" }} />
      {/* hub: shows spin direction */}
      <circle cx={cx} cy={cy} r={58} fill="#1a1430" stroke={INK} strokeWidth={7} />
      {dir !== 0 && (
        <g transform={`translate(${cx} ${cy}) scale(${dir} 1)`}>
          <path d="M -34 8 A 34 34 0 1 1 18 30" stroke={revFlash ? "#ff4fa0" : "#6fd8ff"} strokeWidth={9} fill="none" strokeLinecap="round" />
          <path d="M 4 22 L 26 38 L 28 12 Z" fill={revFlash ? "#ff4fa0" : "#6fd8ff"} />
        </g>
      )}
      {dir === 0 && <text x={cx} y={cy + 16} textAnchor="middle" fontFamily={fontFamily} fontSize={44} fill="#5dff8f">OK</text>}
      {revFlash > 0 && (
        <g opacity={revFlash}>
          <rect x={cx - 150} y={cy - r - 175} width={300} height={78} rx={14} fill="#2a0c22" stroke="#ff4fa0" strokeWidth={7} />
          <text x={cx} y={cy - r - 118} textAnchor="middle" fontFamily={fontFamily} fontSize={56} fill="#ff79b8">
            REVERSE!
          </text>
        </g>
      )}
    </g>
  );
};

const FinishArch: React.FC<{ f: number }> = ({ f }) => {
  const lit = f >= LAND_F;
  const blink = lit && Math.floor((f - LAND_F) / 8) % 2 === 0;
  return (
    <g>
      <rect x={4452} y={600} width={26} height={420} fill="#2a2148" stroke={INK} strokeWidth={6} />
      <rect x={4922} y={600} width={26} height={420} fill="#2a2148" stroke={INK} strokeWidth={6} />
      <rect x={4430} y={560} width={540} height={86} rx={12} fill="#140d2a" stroke={INK} strokeWidth={8} />
      {Array.from({ length: 27 }).map((_, i) => (
        <rect key={i} x={4440 + i * 19.3} y={634} width={19.3} height={10} fill={i % 2 ? "#fffaf0" : INK} />
      ))}
      <text x={4700} y={624} textAnchor="middle" fontFamily={fontFamily} fontSize={64} fill={lit ? (blink ? "#5dff8f" : "#fffaf0") : "#6fd8ff"}>
        FINISH
      </text>
      {lit && <ellipse cx={4700} cy={600} rx={360} ry={120} fill="url(#glowGreen)" style={{ mixBlendMode: "screen" }} />}
    </g>
  );
};

const Net: React.FC<{ f: number }> = ({ f }) => {
  const xs: number[] = [];
  for (let x = 640; x <= 5100; x += 24) xs.push(x);
  const top = xs.map((x) => `${x},${(NET_Y + netDip(x, f)).toFixed(1)}`).join(" ");
  const bot = xs.map((x) => `${x},${(NET_Y + 46 + netDip(x, f) * 0.8).toFixed(1)}`).join(" ");
  return (
    <g>
      <polyline points={bot} fill="none" stroke="#3b2f66" strokeWidth={6} />
      {xs.map((x, i) =>
        i % 2 === 0 ? (
          <line key={x} x1={x} y1={NET_Y + netDip(x, f)} x2={x + 24} y2={NET_Y + 46 + netDip(x + 24, f) * 0.8} stroke="#3b2f66" strokeWidth={3} />
        ) : (
          <line key={x} x1={x} y1={NET_Y + 46 + netDip(x, f) * 0.8} x2={x + 24} y2={NET_Y + netDip(x + 24, f)} stroke="#3b2f66" strokeWidth={3} />
        ),
      )}
      <polyline points={top} fill="none" stroke={INK} strokeWidth={12} />
      <polyline points={top} fill="none" stroke="#c9b6ff" strokeWidth={5} />
    </g>
  );
};

const NameTag: React.FC<{ id: CharId; x: number; y: number; s: number; f: number }> = ({ id, x, y, s, f }) => {
  const ch = CHARS[id];
  const px = 34 / s;
  const w = (ch.name.length * 17.5 + 28) / s;
  const st = statusAt(id, f).s;
  const color = st === "NET" ? "#ff5a5a" : ch.main;
  return (
    <g opacity={st === "NET" ? 0.7 : 1}>
      <rect x={x - w / 2} y={y - px * 1.05} width={w} height={px * 1.3} rx={8 / s} fill="#0d0a16" stroke={color} strokeWidth={4 / s} />
      <text x={x} y={y} textAnchor="middle" fontFamily={fontFamily} fontSize={px} fill={color} letterSpacing={1 / s}>
        {ch.name}
      </text>
    </g>
  );
};

// Floating "ADAPTATION" badge over Discipline (always visible). The wheel spins and shifts colour with the meter.
const AdaptBadge: React.FC<{ x: number; y: number; s: number; f: number }> = ({ x, y, s, f }) => {
  const v = meterAt(f);
  const col = v >= 100 ? "#5dff8f" : v >= 60 ? ICE : v >= 25 ? "#ffe14a" : "#ff9a3d";
  const k = 1 / Math.max(0.55, Math.min(s, 1.6));
  const r = 26 * k;
  const pulse = 1 + 0.06 * Math.sin(f * 0.15) + (v >= 100 ? 0.12 * Math.max(0, 1 - (f - 3212) / 30) : 0);
  const iy = y - r - 4 * k;
  return (
    <g>
      <circle cx={x} cy={iy} r={r * 2.4} fill={col} opacity={0.16} />
      <g transform={`translate(${x} ${iy}) scale(${pulse}) rotate(${f * (v >= 100 ? 1.5 : 3)})`}>
        {Array.from({ length: 8 }).map((_, i) => (
          <line key={i} x1={0} y1={0} x2={Math.cos((i * Math.PI) / 4) * r * 1.25} y2={Math.sin((i * Math.PI) / 4) * r * 1.25} stroke={col} strokeWidth={5 * k} strokeLinecap="round" />
        ))}
        <circle r={r} fill="none" stroke={INK} strokeWidth={11 * k} />
        <circle r={r} fill="none" stroke={col} strokeWidth={5.5 * k} />
        <circle r={r * 0.32} fill={col} stroke={INK} strokeWidth={3 * k} />
      </g>
      <text x={x} y={iy - r * 1.55} textAnchor="middle" fontFamily={fontFamily} fontSize={30 * k} fill="#fffaf0" stroke={INK} strokeWidth={7 * k} paintOrder="stroke fill" letterSpacing={4 * k}>
        ADAPTATION
      </text>
    </g>
  );
};

// ---------------------------------------------------------------------------------------
// HUD
const Scoreboard: React.FC<{ f: number }> = ({ f }) => {
  const ids: CharId[] = ["talent", "lust", "anger", "ego", "discipline"];
  const secs = Math.max(0, (f - 222) / FPS);
  const time = `00:${Math.floor(secs).toString().padStart(2, "0")}.${Math.floor((secs % 1) * 10)}`;
  return (
    <div style={{ position: "absolute", left: 34, top: 96, width: 404, padding: "14px 18px 12px", borderRadius: 18, background: "rgba(10,8,22,0.86)", border: "4px solid #3b2a72", boxShadow: "0 8px 30px rgba(0,0,0,0.6)" }}>
      <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", fontFamily, fontSize: 32, color: CREAM, letterSpacing: 1 }}>
        <span>
          <span style={{ color: Math.floor(f / 30) % 2 ? "#ff3b4a" : "#7a1a22" }}>●</span> LIVE
        </span>
        <span style={{ color: ICE }}>{time}</span>
      </div>
      {ids.map((id) => {
        const { s, since } = statusAt(id, f);
        const pop = since > 0 ? spring({ frame: f - since, fps: FPS, config: { damping: 9, stiffness: 180 } }) : 1;
        const sc = since > 0 && f - since < 40 ? 0.6 + pop * 0.4 + Math.sin(clamp((f - since) / 40, 0, 1) * Math.PI) * 0.25 : 1;
        const pill = s === "NET" ? "#ff3b4a" : s === "1ST" ? "#ffc020" : s === "WIN" ? "#3ddc7a" : "#2c2450";
        const ch = CHARS[id];
        return (
          <div key={id} style={{ display: "flex", alignItems: "center", marginTop: 8, opacity: s === "NET" ? 0.6 : 1 }}>
            <div style={{ width: 22, height: 22, borderRadius: 11, background: ch.main, border: `4px solid ${INK}`, boxShadow: `0 0 12px ${ch.glow}` }} />
            <div style={{ fontFamily, fontSize: 34, color: id === "discipline" ? ICE : CREAM, marginLeft: 12, flex: 1, letterSpacing: 1, textDecoration: s === "NET" ? "line-through" : "none" }}>{ch.name}</div>
            <div style={{ fontFamily, fontSize: 28, color: s === "RUN" ? "#9a90c8" : INK, background: pill, borderRadius: 10, padding: "2px 12px", minWidth: 60, textAlign: "center", transform: `scale(${sc})` }}>{s}</div>
          </div>
        );
      })}
    </div>
  );
};

const Meter: React.FC<{ f: number }> = ({ f }) => {
  const v = meterAt(f);
  // animate the count from the previous value
  const keys = [0, 1052, 1883, Math.round(LAND_F)];
  const vals = [0, 25, 60, 100];
  let shown = 0;
  let since = -999;
  for (let i = 0; i < keys.length; i++) if (f >= keys[i]) {
    since = keys[i];
    const prev = i > 0 ? vals[i - 1] : 0;
    const t = vals[i] === 100 ? 1 : clamp((f - keys[i]) / 12, 0, 1);
    shown = prev + (vals[i] - prev) * smooth(t);
  }
  const pop = since > 0 && f - since < 40 ? 1 + Math.sin(clamp((f - since) / 30, 0, 1) * Math.PI) * 0.22 : 1;
  const full = v >= 100;
  return (
    <div style={{ position: "absolute", left: 462, top: 96, width: 478, height: 132, padding: "12px 18px", borderRadius: 18, background: "rgba(10,8,22,0.86)", border: `4px solid ${full ? "#3ddc7a" : "#2a6c8a"}`, boxShadow: `0 0 ${full ? 40 : 18}px ${full ? "#3ddc7a" : "rgba(111,216,255,0.35)"}` }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-end" }}>
        <span style={{ fontFamily, fontSize: 36, color: ICE, letterSpacing: 2 }}>ADAPTATION</span>
        <span style={{ ...outline(62, full ? "#5dff8f" : CREAM), display: "inline-block", transform: `scale(${pop})`, transformOrigin: "right bottom" }}>{Math.round(shown)}%</span>
      </div>
      <div style={{ marginTop: 8, height: 30, borderRadius: 15, background: "#1a1430", border: `4px solid ${INK}`, overflow: "hidden" }}>
        <div style={{ width: `${shown}%`, height: "100%", background: full ? "linear-gradient(90deg,#3ddc7a,#b8ffcf)" : "linear-gradient(90deg,#3a9fd0,#e4f9ff)", boxShadow: "inset 0 -6px 0 rgba(0,0,0,0.2)" }} />
      </div>
    </div>
  );
};

// ---------------------------------------------------------------------------------------
export const DisciplineShort: React.FC<{ noMusic?: boolean }> = ({ noMusic = false }) => {
  const frame = useCurrentFrame();
  const f = storyFrame(frame);
  const obsF = frame < 222 ? f + 55 : f; // cold open: the swing sits out of the way
  const cam = camAt(frame);
  const tr = `translate(540 960) scale(${cam.s}) translate(${-cam.x} ${-cam.y})`;
  const frozen = frame >= 118 && frame < 222;
  const hudOn = frame >= 222;
  const showTags = cam.s < 1.25 && frame >= 222;

  const poses = ORDER.map((id) => ({ id, pose: poseAt(id, f) }));
  const disc = poses.find((p) => p.id === "discipline")!.pose;
  const dSk = skeleton(disc);

  // flash
  let flash = 0;
  for (const h of HITS) {
    const t = frame - h.f;
    if (t >= 0 && t < 4) flash = Math.max(flash, (1 - t / 4) * Math.min(1, h.power) * 0.5);
  }
  const lines = HITS.find((h) => h.lines && frame - h.f >= 0 && frame - h.f < 14);

  const cap = CAPTIONS.find((c) => frame >= c.f0 && frame < c.f1);
  const showWindow = (frame >= 2500 && frame < 2600) || (frame >= 3128 && frame < 3212);
  const egoPose = poses.find((p) => p.id === "ego")!.pose;

  return (
    <AbsoluteFill style={{ backgroundColor: "#07060e" }}>
      <AbsoluteFill style={{ filter: frozen ? "saturate(0.2) contrast(1.15) brightness(0.85)" : undefined }}>
        <svg width={1080} height={1920} viewBox="0 0 1080 1920">
          <defs>
            <StickDefs />
            {(Object.keys(CHARS) as CharId[]).map((id) => (
              <radialGradient key={id} id={`glow-${id}`}>
                <stop offset="0%" stopColor={CHARS[id].glow} stopOpacity={0.5} />
                <stop offset="100%" stopColor={CHARS[id].glow} stopOpacity={0} />
              </radialGradient>
            ))}
            <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor="#05040e" />
              <stop offset="45%" stopColor="#140b2c" />
              <stop offset="100%" stopColor="#0a0716" />
            </linearGradient>
            {["#9a5cff", "#6fd8ff", "#ff4fa0", "#ffc36a"].map((c, i) => (
              <React.Fragment key={c}>
                <linearGradient id={`beam${i}`} x1="0" y1="0" x2="0" y2="1">
                  <stop offset="0%" stopColor={c} stopOpacity={0.7} />
                  <stop offset="100%" stopColor={c} stopOpacity={0} />
                </linearGradient>
                <radialGradient id={`glowc${i}`}>
                  <stop offset="0%" stopColor={c} stopOpacity={0.8} />
                  <stop offset="100%" stopColor={c} stopOpacity={0} />
                </radialGradient>
              </React.Fragment>
            ))}
            <linearGradient id="deck" x1="0" y1="0" x2="0.3" y2="1">
              <stop offset="0%" stopColor="#5a4a9a" />
              <stop offset="100%" stopColor="#2a2052" />
            </linearGradient>
            <linearGradient id="pillar" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor="#221a40" />
              <stop offset="100%" stopColor="#07060e" />
            </linearGradient>
            <linearGradient id="plank" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor="#c98a4a" />
              <stop offset="100%" stopColor="#7a4b22" />
            </linearGradient>
            <radialGradient id="bobFill" cx="0.35" cy="0.3" r="0.8">
              <stop offset="0%" stopColor="#ff9a8a" />
              <stop offset="50%" stopColor="#e8343a" />
              <stop offset="100%" stopColor="#8a141c" />
            </radialGradient>
            <radialGradient id="drum" cx="0.35" cy="0.3" r="0.8">
              <stop offset="0%" stopColor="#4a3c86" />
              <stop offset="100%" stopColor="#1a1336" />
            </radialGradient>
            <radialGradient id="glowRed">
              <stop offset="0%" stopColor="#ff4a3d" stopOpacity={0.45} />
              <stop offset="100%" stopColor="#ff4a3d" stopOpacity={0} />
            </radialGradient>
            <radialGradient id="glowGreen">
              <stop offset="0%" stopColor="#5dff8f" stopOpacity={0.55} />
              <stop offset="100%" stopColor="#5dff8f" stopOpacity={0} />
            </radialGradient>
            <radialGradient id="glowWhite">
              <stop offset="0%" stopColor="#fff6dc" stopOpacity={0.6} />
              <stop offset="100%" stopColor="#fff6dc" stopOpacity={0} />
            </radialGradient>
            <linearGradient id="pit" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor="#120c26" />
              <stop offset="100%" stopColor="#030208" />
            </linearGradient>
            <radialGradient id="vig" cx="0.5" cy="0.48" r="0.75">
              <stop offset="55%" stopColor="#000" stopOpacity={0} />
              <stop offset="100%" stopColor="#000" stopOpacity={0.72} />
            </radialGradient>
            <linearGradient id="spotEgo" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor="#fff6dc" stopOpacity={0} />
              <stop offset="100%" stopColor="#fff6dc" stopOpacity={0.42} />
            </linearGradient>
          </defs>

          <Arena f={frame} cam={cam} />

          <g transform={tr}>
            {/* pit */}
            <rect x={640} y={TOP + 30} width={4700} height={1400} fill="url(#pit)" opacity={0.92} />
            {/* foam pit under the net */}
            {Array.from({ length: 150 }).map((_, i) => {
              const x = 660 + hash(i * 1.7) * 4440;
              const y = 1470 + hash(i * 2.3) * 120;
              const sz = 46 + hash(i * 3.1) * 34;
              const c = ["#2a1d52", "#1d3550", "#3d1d45", "#203a3a"][i % 4];
              return <rect key={`fm${i}`} x={x} y={y} width={sz} height={sz} rx={10} fill={c} stroke={INK} strokeWidth={5} transform={`rotate(${(hash(i) - 0.5) * 40} ${x + sz / 2} ${y + sz / 2})`} />;
            })}
            <Net f={f} />
            {/* start gate */}
            <g>
              <rect x={20} y={640} width={22} height={360} fill="#2a2148" stroke={INK} strokeWidth={6} />
              <rect x={-10} y={600} width={84} height={60} rx={10} fill="#1a1430" stroke={INK} strokeWidth={6} />
              <circle cx={32} cy={630} r={20} fill={frame >= 222 && frame < 300 ? "#5dff8f" : "#ff3b4a"} stroke={INK} strokeWidth={5} />
              <circle cx={32} cy={630} r={90} fill={frame >= 222 && frame < 300 ? "url(#glowGreen)" : "url(#glowRed)"} style={{ mixBlendMode: "screen" }} />
              <text x={300} y={700} textAnchor="middle" fontFamily={fontFamily} fontSize={70} fill="#6fd8ff" opacity={0.85} stroke={INK} strokeWidth={4} paintOrder="stroke">
                START
              </text>
            </g>
            {PLATFORMS.map((p) => (
              <Platform key={p.id} x0={p.x[0]} x1={p.x[1]} edge={p.id === "C" || p.id === "E" ? "#ff4fa0" : "#6fd8ff"} />
            ))}
            {/* final stage line */}
            <g>
              {Array.from({ length: 6 }).map((_, i) => (
                <rect key={i} x={STAGE_LINE + i * 0} y={TOP - 4 + i * 0} width={18} height={10} fill={i % 2 ? INK : YELLOW} transform={`translate(${i * 18 - 54} 0)`} />
              ))}
              <text x={STAGE_LINE + 140} y={TOP + 38} textAnchor="middle" fontFamily={fontFamily} fontSize={30} fill={YELLOW}>
                FINAL STAGE
              </text>
            </g>
            {BOARDS.map((b) => (
              <BoardG key={b.id} b={b} f={f} />
            ))}
            <Wheel f={f} />
            <FinishArch f={f} />
            <Pendulum pivot={[P1.px, P1.py]} bob={p1Bob(obsF)} r={P1.r} stripe="#fffaf0" />
            <Pendulum pivot={[P2.px, P2.py]} bob={p2Bob(f)} r={P2.r} stripe={YELLOW} />

            {/* Lust's floating heart */}
            {f >= HEART.from && f < HEART.to && (
              <g opacity={f > 1270 ? 1 - (f - 1270) / 50 : 1}>
                <circle cx={HEART.at(f)[0]} cy={HEART.at(f)[1]} r={70} fill="url(#glowc2)" />
                <path
                  transform={`translate(${HEART.at(f)[0]} ${HEART.at(f)[1]}) scale(${1.1 + Math.sin(f * 0.25) * 0.08})`}
                  d="M 0 26 C -40 -2 -24 -38 0 -18 C 24 -38 40 -2 0 26 Z"
                  fill="#ff4f8f"
                  stroke={INK}
                  strokeWidth={6}
                />
              </g>
            )}

            {/* landing window guide */}
            {showWindow && (
              <g opacity={0.6 + Math.sin(frame * 0.4) * 0.35}>
                <path
                  d={`M ${WHEEL.cx + (WHEEL.r + 36) * Math.cos(-Math.PI / 2 - 0.42)} ${WHEEL.cy + (WHEEL.r + 36) * Math.sin(-Math.PI / 2 - 0.42)} A ${WHEEL.r + 36} ${WHEEL.r + 36} 0 0 1 ${WHEEL.cx + (WHEEL.r + 36) * Math.cos(-Math.PI / 2 + 0.42)} ${WHEEL.cy + (WHEEL.r + 36) * Math.sin(-Math.PI / 2 + 0.42)}`}
                  stroke="#5dff8f"
                  strokeWidth={10}
                  strokeDasharray="18 12"
                  fill="none"
                />
                <path d={`M 4420 ${TOP - 112} Q 4560 ${TOP - 340} ${WHEEL.cx} ${WHEEL.cy - WHEEL.r - 112}`} stroke="#5dff8f" strokeWidth={6} strokeDasharray="4 16" strokeLinecap="round" fill="none" />
              </g>
            )}

            {/* spotlight on Ego during the bow */}
            {frame >= 1994 && frame < 2330 && (
              <polygon
                points={`${egoPose.hip[0] - 60},-200 ${egoPose.hip[0] + 60},-200 ${egoPose.hip[0] + 200},${TOP + 10} ${egoPose.hip[0] - 200},${TOP + 10}`}
                fill="url(#spotEgo)"
                style={{ mixBlendMode: "screen" }}
              />
            )}

            {/* characters */}
            {poses.map(({ id, pose }) => (
              <g key={id}>
                {(() => {
                  const gy = surfaceY(pose.hip[0], f);
                  if (gy === null) return null;
                  const hgt = Math.max(0, gy - Math.max(pose.feet[0][1], pose.feet[1][1]));
                  const k = Math.max(0.3, 1 - hgt / 300);
                  return <ellipse cx={pose.hip[0]} cy={gy + 3} rx={48 * k} ry={9 * k} fill="#000" opacity={0.4 * k} />;
                })()}
                <Stickman id={id} pose={pose} frame={f} glow={id === "discipline" ? 1.3 : 0.9} />
              </g>
            ))}

            {/* effects */}
            {f >= 462 && f < 560 &&
              [0, 1, 2].map((i) => {
                const a = f * 0.18 + (i * Math.PI * 2) / 3;
                return (
                  <path
                    key={i}
                    transform={`translate(${dSk.head[0] + Math.cos(a) * 46} ${dSk.head[1] - 40 + Math.sin(a) * 12})`}
                    d="M 0 -12 L 4 -4 L 12 -3 L 6 3 L 8 12 L 0 7 L -8 12 L -6 3 L -12 -3 L -4 -4 Z"
                    fill={YELLOW}
                    stroke={INK}
                    strokeWidth={3}
                  />
                );
              })}
            {frame < 118 && frame > 20 && (
              <path transform={`translate(${dSk.head[0] - 34} ${dSk.head[1] - 18 + ((frame * 1.5) % 30)})`} d="M 0 -10 Q 7 2 0 8 Q -7 2 0 -10 Z" fill="#bfefff" stroke={INK} strokeWidth={3} />
            )}
            {(() => {
              const a = poses.find((p) => p.id === "anger")!.pose;
              if (f < 1420 || f > 1900) return null;
              const h = skeleton(a).head;
              return [0, 1].map((i) => {
                const t = ((f + i * 20) % 40) / 40;
                return <circle key={i} cx={h[0] + (i ? 20 : -20) + t * (i ? 20 : -20)} cy={h[1] - 40 - t * 50} r={10 + t * 14} fill="#f2e8ff" opacity={0.7 * (1 - t)} stroke={INK} strokeWidth={3} />;
              });
            })()}
            {/* confetti at the finish */}
            {frame >= LAND_F &&
              Array.from({ length: 60 }).map((_, i) => {
                const t = frame - LAND_F;
                const x = WHEEL.cx + (hash(i) - 0.5) * 900 + Math.sin(t * 0.05 + i) * 30;
                const y = 520 + ((t * (3 + hash(i + 7) * 4) + hash(i + 3) * 600) % 900);
                const c = ["#5dff8f", "#8fe3ff", "#ffe14a", "#ff4fa0", "#b07cff"][i % 5];
                return <rect key={i} x={x} y={y} width={14} height={8} fill={c} transform={`rotate(${t * 6 + i * 40} ${x} ${y})`} />;
              })}

            {/* name tags */}
            {showTags &&
              poses.map(({ id, pose }) => {
                if (id === "discipline") return null;
                const h = skeleton(pose).head;
                return <NameTag key={id} id={id} x={h[0]} y={h[1] - 62 - (id === "ego" ? 22 : 0)} s={cam.s} f={f} />;
              })}
            {poses
              .filter(({ id }) => id === "discipline")
              .map(({ pose }) => {
                const h = skeleton(pose).head;
                return <AdaptBadge key="adapt" x={h[0]} y={h[1] - 48} s={cam.s} f={f} />;
              })}
          </g>

          {/* foreground crowd silhouettes in wide shots */}
          {cam.s < 1.25 &&
            Array.from({ length: 18 }).map((_, i) => {
              const step = 80;
              const x = ((-cam.x * cam.s * 1.15) % step) - step + i * step;
              const y = 1830 + Math.sin(frame * 0.12 + i) * (frame > 1994 ? 6 : 2);
              return (
                <g key={i}>
                  <circle cx={x} cy={y} r={34} fill="#05040b" />
                  <rect x={x - 46} y={y + 26} width={92} height={120} rx={30} fill="#05040b" />
                </g>
              );
            })}

          <rect x={0} y={0} width={1080} height={1920} fill="url(#vig)" />

          {lines && (
            <g opacity={1 - (frame - lines.f) / 14}>
              {Array.from({ length: 28 }).map((_, i) => {
                const a = (i / 28) * Math.PI * 2 + hash(i + lines.f) * 0.2;
                const r0 = 330 + hash(i * 3) * 120;
                return <line key={i} x1={540 + Math.cos(a) * r0} y1={900 + Math.sin(a) * r0} x2={540 + Math.cos(a) * 1300} y2={900 + Math.sin(a) * 1300} stroke={CREAM} strokeWidth={6 + hash(i) * 8} opacity={0.8} />;
              })}
            </g>
          )}
        </svg>
      </AbsoluteFill>

      {hudOn && <Scoreboard f={frame} />}
      {hudOn && <Meter f={frame} />}

      {/* captions */}
      {cap && (
        <div
          style={{
            position: "absolute",
            top: 262,
            left: 40,
            width: 900,
            textAlign: "center",
            transform: `scale(${interpolate(frame - cap.f0, [0, 3, 6], [0.75, 1.1, 1], { extrapolateRight: "clamp" })})`,
            opacity: interpolate(frame, [cap.f1 - 5, cap.f1], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
          }}
        >
          <Rich text={cap.text} px={118} />
        </div>
      )}

      {/* spoken line subtitle, coloured by speaker */}
      {(() => {
        const d = DIALOGUE.find((x) => frame >= x.at - 6 && frame < x.at + x.frames + 12);
        if (!d) return null;
        const col = d.id === "discipline" ? ICE : CHARS[d.id].main;
        return (
          <div
            style={{
              position: "absolute",
              top: 1330,
              left: 50,
              width: 880,
              textAlign: "center",
              transform: `scale(${interpolate(frame - d.at + 6, [0, 4, 8], [0.8, 1.06, 1], { extrapolateRight: "clamp" })})`,
              opacity: interpolate(frame, [d.at + d.frames + 6, d.at + d.frames + 12], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
            }}
          >
            <span style={outline(74, col)}>{d.text.toUpperCase()}</span>
          </div>
        );
      })()}

      {/* cold open freeze stamp */}
      {frozen && (
        <div style={{ position: "absolute", top: 330, left: 40, width: 900, textAlign: "center", transform: `scale(${1.6 - 0.6 * spring({ frame: frame - 118, fps: FPS, config: { damping: 11, stiffness: 220 } })}) rotate(-4deg)` }}>
          <div style={outline(96)}>ADAPTATION</div>
          <div style={{ ...outline(250, ICE), marginTop: 6 }}>0%</div>
        </div>
      )}

      {/* ending */}
      {frame >= END_TEXT_F && (
        <div style={{ position: "absolute", top: 290, left: 40, width: 900, textAlign: "center" }}>
          {[["SAME", "COURSE."], ["BETTER", "TIMING."]].map((line, li) => (
            <div key={li} style={{ marginTop: li ? 18 : 0 }}>
              {line.map((w, wi) => {
                const i = li * 2 + wi;
                const st = END_TEXT_F + i * 9;
                if (frame < st) return null;
                const p = spring({ frame: frame - st, fps: FPS, config: { damping: 10, stiffness: 200 } });
                return (
                  <span key={w} style={{ display: "inline-block", margin: "0 14px", transform: `scale(${0.4 + p * 0.6})`, ...outline(li ? 150 : 128, li ? YELLOW : CREAM) }}>
                    {w}
                  </span>
                );
              })}
            </div>
          ))}
        </div>
      )}

      {flash > 0 && <AbsoluteFill style={{ backgroundColor: "#fff", opacity: flash }} />}

      {/* sound */}
      {!noMusic && <Audio src={staticFile("music/discipline_montagem_cue.wav")} volume={(f) => (voiceActive(f) ? 0.42 : 0.9)} />}
      {DIALOGUE.map((d) => (
        <Sequence key={d.file} from={d.at} layout="none">
          <Audio src={staticFile(`voice/${d.file}.wav`)} volume={0.95} />
        </Sequence>
      ))}
      {SFX.map((s, i) => (
        <Sequence key={i} from={s.at} layout="none">
          <Audio src={staticFile(`sfx/${s.file}.wav`)} volume={s.volume} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};

