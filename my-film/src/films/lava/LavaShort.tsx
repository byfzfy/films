import React from "react";
import { AbsoluteFill, Sequence, interpolate, spring, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/google-fonts/Bangers";
import { DURATION, FPS, LAVA, PILLARS, Pillar, SPLASHES, TOP, crackAmt, lavaY, pillarDrop, pillarShake, surfaceY } from "./course";
import { CHARS, CharId, INK, StickDefs, Stickman, skeleton } from "../discipline/rig";
import { HEART, ORDER, heartAt, poseAt } from "./actors";
import { CAPTIONS, COUNTDOWN, Cam, DIALOGUE, END_F, HITS, SFX, meterAt, shotAt, statusAt } from "./timeline";

const { fontFamily } = loadFont();
export const LAVA_FRAMES = DURATION;
export const LAVA_FPS = FPS;

const CREAM = "#fffaf0";
const YELLOW = "#ffe14a";
const ICE = "#8fe3ff";
const ORANGE = "#ff8a2a";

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
  let sx = 0;
  let sy = 0;
  let punch = 0;
  for (const h of HITS) {
    const t = f - h.f;
    if (t < 0 || t > 14) continue;
    const a = h.power * 16 * Math.exp(-t / 3.5);
    sx += (hash(f * 1.3 + h.f) - 0.5) * 2 * a;
    sy += (hash(f * 2.1 + h.f + 9) - 0.5) * 2 * a;
    if (t < 9) punch += h.power * 0.05 * Math.exp(-t / 2.5);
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
const Rich: React.FC<{ text: string; px: number; hi?: string }> = ({ text, px, hi = YELLOW }) => (
  <span>
    {text.split("*").map((p, i) => (
      <span key={i} style={outline(px, i % 2 === 1 ? hi : CREAM)}>
        {p}
      </span>
    ))}
  </span>
);

// ---------------------------------------------------------------------------------------
// background: a volcanic cave, lit only by the lava below
const Cave: React.FC<{ f: number; cam: Cam }> = ({ f, cam }) => {
  const k = 0.6 + cam.s * 0.2;
  const ox = -cam.x * 0.15 * k;
  const oy = -(cam.y - 950) * 0.2 * k;
  const layer = (par: number, base: number, amp: number, col: string, seed: number, up = false) => {
    const pts: string[] = [];
    const off = ox * par;
    for (let i = -2; i <= 26; i++) {
      const x = i * 60 + (off % 60);
      const id = i - Math.floor(off / 60);
      const h = amp * (0.45 + hash(id * 1.7 + seed) * 0.55);
      pts.push(`${x},${base + oy * par + (up ? -h : h)}`);
    }
    return up ? (
      <polygon points={`-200,1920 ${pts.join(" ")} 1300,1920`} fill={col} />
    ) : (
      <polygon points={`-200,-10 ${pts.join(" ")} 1300,-10`} fill={col} />
    );
  };
  return (
    <g>
      <rect x={0} y={0} width={1080} height={1920} fill="url(#caveSky)" />
      {/* distant lava falls */}
      {[0, 1, 2].map((i) => {
        const x = ((ox * 0.3 + i * 420) % 1400) - 160;
        return (
          <g key={i}>
            <rect x={x} y={300 + oy * 0.3} width={34} height={1100} fill="url(#fall)" opacity={0.55} />
            <ellipse cx={x + 17} cy={1300 + oy * 0.3} rx={140} ry={60} fill="url(#lavaGlow)" opacity={0.5} style={{ mixBlendMode: "screen" }} />
          </g>
        );
      })}
      {layer(0.25, 1180, 260, "#2a0f1e", 3, true)}
      {layer(0.45, 1300, 220, "#1c0a16", 7, true)}
      {/* stalactites */}
      {layer(0.35, 120, 200, "#180812", 11)}
      {layer(0.6, 40, 150, "#0e050c", 17)}
      {/* rim light on the lower rock from the lava */}
      <rect x={0} y={1050} width={1080} height={870} fill="url(#heatUp)" style={{ mixBlendMode: "screen" }} />
      {/* embers */}
      {Array.from({ length: 46 }).map((_, i) => {
        const sp = 1.2 + hash(i * 3.3) * 2.4;
        const y = 1900 - ((f * sp + hash(i) * 1900) % 1900);
        const x = (hash(i * 7.1) * 1200 + ox * (0.4 + hash(i) * 0.6) + Math.sin(f * 0.05 + i) * 20) % 1200;
        const r = 2 + hash(i * 1.3) * 4;
        return <circle key={i} cx={x < 0 ? x + 1200 : x} cy={y} r={r} fill={i % 3 ? "#ffb347" : "#ff6a2a"} opacity={0.75 * (y / 1900)} />;
      })}
    </g>
  );
};

// ---------------------------------------------------------------------------------------
// world pieces
const PillarG: React.FC<{ p: Pillar; f: number }> = ({ p, f }) => {
  const dy = pillarDrop(p, f);
  const dx = pillarShake(p, f);
  const [x0, x1] = [p.x[0] + dx, p.x[1] + dx];
  const w = x1 - x0;
  const y = TOP + dy;
  const crack = crackAmt(p, f);
  const gold = p.kind === "gold";
  const exit = p.kind === "exit";
  const fill = gold ? "url(#goldRock)" : exit ? "url(#exitRock)" : "url(#rock)";
  return (
    <g>
      <rect x={x0 + 10} y={y + 30} width={w - 20} height={900} fill={gold ? "#7a5a12" : "#2b1a2e"} stroke={INK} strokeWidth={7} />
      <rect x={x0 + 10} y={y + 30} width={w - 20} height={900} fill="url(#pillarShade)" />
      <rect x={x0} y={y} width={w} height={46} rx={10} fill={fill} stroke={INK} strokeWidth={7} />
      <rect x={x0 + 10} y={y + 6} width={w - 20} height={7} rx={3} fill="#fff" opacity={gold ? 0.55 : 0.18} />
      {/* rock specks */}
      {Array.from({ length: Math.floor(w / 50) }).map((_, i) => (
        <circle key={i} cx={x0 + 25 + i * 50 + hash(i + w) * 12} cy={y + 30 + hash(i * 3 + w) * 10} r={4} fill={INK} opacity={0.4} />
      ))}
      {/* glowing cracks */}
      {crack > 0 && (
        <g opacity={clamp(crack * 1.4, 0, 1)}>
          <path
            d={`M ${x0 + w * 0.3} ${y} l 14 26 l -10 30 l 18 40 l -8 60 M ${x0 + w * 0.68} ${y} l -12 22 l 16 34 l -14 46 M ${x0 + w * 0.3 + 14} ${y + 26} l 30 8`}
            stroke={INK}
            strokeWidth={13}
            fill="none"
            strokeLinejoin="round"
          />
          <path
            d={`M ${x0 + w * 0.3} ${y} l 14 26 l -10 30 l 18 40 l -8 60 M ${x0 + w * 0.68} ${y} l -12 22 l 16 34 l -14 46 M ${x0 + w * 0.3 + 14} ${y + 26} l 30 8`}
            stroke={ORANGE}
            strokeWidth={6}
            fill="none"
            strokeLinejoin="round"
          />
          <ellipse cx={x0 + w / 2} cy={y + 50} rx={w * 0.7} ry={80} fill="url(#lavaGlow)" opacity={0.3 + 0.3 * Math.sin(f * 0.5)} style={{ mixBlendMode: "screen" }} />
        </g>
      )}
      {gold && (
        <g>
          <ellipse cx={x0 + w / 2} cy={y - 10} rx={w * 0.8} ry={70} fill="url(#goldGlow)" style={{ mixBlendMode: "screen" }} />
          <rect x={x0 + w / 2 - 56} y={y + 70} width={112} height={50} rx={10} fill="#1a1008" stroke="#ffd24a" strokeWidth={5} />
          <text x={x0 + w / 2} y={y + 108} textAnchor="middle" fontFamily={fontFamily} fontSize={40} fill="#ffd24a">
            VIP
          </text>
          {[0, 1, 2, 3].map((i) => {
            const t = (f * 0.05 + i * 0.25) % 1;
            return <path key={i} transform={`translate(${x0 + 20 + hash(i * 5) * (w - 40)} ${y - 20 - t * 60}) scale(${Math.sin(t * Math.PI)})`} d="M 0 -10 L 3 -3 L 10 0 L 3 3 L 0 10 L -3 3 L -10 0 L -3 -3 Z" fill="#fff6c0" />;
          })}
        </g>
      )}
      {p.kind === "start" && (
        <text x={-130} y={y + 120} textAnchor="middle" fontFamily={fontFamily} fontSize={60} fill={ORANGE} stroke={INK} strokeWidth={5} paintOrder="stroke">
          START
        </text>
      )}
    </g>
  );
};

const ExitDoor: React.FC<{ f: number }> = ({ f }) => {
  const open = f >= 990;
  const g = open ? 1 : 0.55 + 0.15 * Math.sin(f * 0.2);
  return (
    <g>
      <ellipse cx={3330} cy={TOP - 140} rx={260} ry={220} fill="url(#exitGlow)" opacity={g} style={{ mixBlendMode: "screen" }} />
      <rect x={3250} y={TOP - 280} width={160} height={280} rx={16} fill={open ? "#b8ffcf" : "#1a3a26"} stroke={INK} strokeWidth={9} />
      <rect x={3268} y={TOP - 262} width={124} height={262} rx={10} fill={open ? "#e8fff0" : "#0e2418"} />
      <rect x={3230} y={TOP - 360} width={200} height={66} rx={12} fill="#0b1a12" stroke={INK} strokeWidth={7} />
      <text x={3330} y={TOP - 312} textAnchor="middle" fontFamily={fontFamily} fontSize={52} fill="#5dff8f">
        EXIT
      </text>
    </g>
  );
};

const Lava: React.FC<{ f: number; cam: Cam }> = ({ f, cam }) => {
  const half = 540 / cam.s + 80;
  const x0 = cam.x - half;
  const x1 = cam.x + half;
  const pts: string[] = [];
  for (let x = x0; x <= x1; x += 24) pts.push(`${x.toFixed(0)},${lavaY(x, f).toFixed(1)}`);
  return (
    <g>
      <rect x={x0} y={LAVA - 260} width={x1 - x0} height={300} fill="url(#lavaHaze)" style={{ mixBlendMode: "screen" }} />
      <polygon points={`${x0},${LAVA + 1200} ${pts.join(" ")} ${x1},${LAVA + 1200}`} fill="url(#lava)" />
      <polyline points={pts.join(" ")} fill="none" stroke={INK} strokeWidth={8} />
      <polyline points={pts.join(" ")} fill="none" stroke="#ffe08a" strokeWidth={5} />
      {/* crust plates drifting */}
      {Array.from({ length: 26 }).map((_, i) => {
        const x = x0 + ((hash(i * 2.3) * (x1 - x0) + f * (0.6 + hash(i) * 0.8)) % (x1 - x0));
        const y = lavaY(x, f) + 24 + hash(i * 5.1) * 120;
        return <ellipse key={i} cx={x} cy={y} rx={30 + hash(i) * 40} ry={8 + hash(i * 3) * 6} fill="#7a1a0a" opacity={0.55} />;
      })}
      {/* bubbles */}
      {Array.from({ length: 14 }).map((_, i) => {
        const per = 40 + Math.floor(hash(i) * 40);
        const t = ((f + hash(i * 9) * per) % per) / per;
        const x = x0 + hash(i * 4.4 + Math.floor((f + hash(i * 9) * per) / per)) * (x1 - x0);
        const y = lavaY(x, f);
        return t < 0.8 ? (
          <circle key={i} cx={x} cy={y + 4 - t * 10} r={6 + t * 18} fill="#ffb347" stroke={INK} strokeWidth={4} opacity={1 - t} />
        ) : (
          <circle key={i} cx={x} cy={y - 10} r={26} fill="none" stroke="#ffd27a" strokeWidth={4} opacity={(1 - t) * 4} />
        );
      })}
      {/* splashes */}
      {SPLASHES.map((s, si) => {
        const t = f - s.f;
        if (t < 0 || t > 40) return null;
        return (
          <g key={si}>
            {Array.from({ length: 14 }).map((_, i) => {
              const a = -Math.PI / 2 + (hash(i + si * 20) - 0.5) * 2.2;
              const v = 14 + hash(i * 3 + si) * 12;
              const x = s.x + Math.cos(a) * v * t;
              const y = LAVA - 10 + Math.sin(a) * v * t + 0.9 * t * t;
              return <circle key={i} cx={x} cy={y} r={9 + hash(i) * 8} fill={i % 2 ? "#ffb347" : ORANGE} stroke={INK} strokeWidth={4} />;
            })}
            {[0, 1, 2].map((i) => (
              <circle key={`s${i}`} cx={s.x + (i - 1) * 50} cy={LAVA - 40 - t * 5 - i * 20} r={30 + t * 3} fill="#e8d8e8" opacity={0.5 * (1 - t / 40)} stroke={INK} strokeWidth={3} />
            ))}
          </g>
        );
      })}
    </g>
  );
};

const Drone: React.FC<{ f: number }> = ({ f }) => {
  if (f < 700 || f > 880) return null;
  const inT = clamp((f - 700) / 30, 0, 1);
  const x = 2440 + Math.sin(f * 0.05) * 60 + (1 - smooth(inT)) * 500;
  const y = 760 + Math.sin(f * 0.11) * 12;
  const r = Math.sin(f * 1.7) * 26;
  return (
    <g>
      <line x1={x - 50} y1={y - 22} x2={x + 50} y2={y - 22} stroke={INK} strokeWidth={6} />
      <ellipse cx={x - 50} cy={y - 26} rx={Math.abs(r) + 4} ry={4} fill="#cfd6f0" opacity={0.8} />
      <ellipse cx={x + 50} cy={y - 26} rx={Math.abs(r) + 4} ry={4} fill="#cfd6f0" opacity={0.8} />
      <rect x={x - 30} y={y - 20} width={60} height={34} rx={10} fill="#3a3550" stroke={INK} strokeWidth={6} />
      <circle cx={x - 8} cy={y} r={10} fill="#0d0a16" stroke="#9aa3c8" strokeWidth={3} />
      <circle cx={x + 18} cy={y - 8} r={5} fill={Math.floor(f / 8) % 2 ? "#ff3b4a" : "#5a1018"} />
      <text x={x + 40} y={y - 30} fontFamily={fontFamily} fontSize={22} fill="#ff6a6a">
        REC
      </text>
    </g>
  );
};

const NameTag: React.FC<{ id: CharId; x: number; y: number; s: number; f: number }> = ({ id, x, y, s, f }) => {
  const ch = CHARS[id];
  const px = 34 / Math.max(0.75, s);
  const w = (ch.name.length * 17.5 + 28) / Math.max(0.75, s);
  const out = statusAt(id, f).s === "OUT";
  if (out) return null;
  return (
    <g>
      <rect x={x - w / 2} y={y - px * 1.05} width={w} height={px * 1.3} rx={8} fill="#0d0a16" stroke={ch.main} strokeWidth={4} />
      <text x={x} y={y} textAnchor="middle" fontFamily={fontFamily} fontSize={px} fill={ch.main} letterSpacing={1}>
        {ch.name}
      </text>
    </g>
  );
};

const AdaptBadge: React.FC<{ x: number; y: number; s: number; f: number }> = ({ x, y, s, f }) => {
  const v = meterAt(f);
  const col = v >= 100 ? "#5dff8f" : v >= 60 ? ICE : v >= 25 ? "#ffe14a" : "#ff9a3d";
  const k = 1 / Math.max(0.55, Math.min(s, 1.6));
  const r = 26 * k;
  const pulse = 1 + 0.06 * Math.sin(f * 0.3) + (v >= 100 ? 0.12 * Math.max(0, 1 - (f - 990) / 15) : 0);
  const iy = y - r - 4 * k;
  return (
    <g>
      <circle cx={x} cy={iy} r={r * 2.4} fill={col} opacity={0.16} />
      <g transform={`translate(${x} ${iy}) scale(${pulse}) rotate(${f * (v >= 100 ? 3 : 6)})`}>
        {Array.from({ length: 8 }).map((_, i) => (
          <line key={i} x1={0} y1={0} x2={Math.cos((i * Math.PI) / 4) * r * 1.25} y2={Math.sin((i * Math.PI) / 4) * r * 1.25} stroke={col} strokeWidth={5 * k} strokeLinecap="round" />
        ))}
        <circle r={r} fill="none" stroke={INK} strokeWidth={11 * k} />
        <circle r={r} fill="none" stroke={col} strokeWidth={5.5 * k} />
        <circle r={r * 0.32} fill={col} stroke={INK} strokeWidth={3 * k} />
      </g>
      <text x={x} y={iy - r * 1.55} textAnchor="middle" fontFamily={fontFamily} fontSize={30 * k} fill={CREAM} stroke={INK} strokeWidth={7 * k} paintOrder="stroke fill" letterSpacing={4 * k}>
        ADAPTATION
      </text>
    </g>
  );
};

// ---------------------------------------------------------------------------------------
// HUD
const Scoreboard: React.FC<{ f: number }> = ({ f }) => {
  const ids: CharId[] = ["talent", "lust", "anger", "ego", "discipline"];
  const alive = ids.filter((id) => statusAt(id, f).s !== "OUT").length;
  return (
    <div style={{ position: "absolute", left: 34, top: 96, width: 404, padding: "14px 18px 12px", borderRadius: 18, background: "rgba(16,6,10,0.86)", border: "4px solid #6a2a1a", boxShadow: "0 8px 30px rgba(0,0,0,0.6)" }}>
      <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", fontFamily, fontSize: 32, color: CREAM, letterSpacing: 1 }}>
        <span style={{ color: ORANGE }}>SURVIVORS</span>
        <span style={{ color: alive === 1 ? "#5dff8f" : YELLOW }}>{alive}/5</span>
      </div>
      {ids.map((id) => {
        const { s, since } = statusAt(id, f);
        const pop = since > 0 ? spring({ frame: f - since, fps: FPS, config: { damping: 9, stiffness: 180 } }) : 1;
        const sc = since > 0 && f - since < 20 ? 0.6 + pop * 0.4 + Math.sin(clamp((f - since) / 20, 0, 1) * Math.PI) * 0.25 : 1;
        const pill = s === "OUT" ? "#ff3b4a" : s === "WIN" ? "#3ddc7a" : "#3a2420";
        const ch = CHARS[id];
        return (
          <div key={id} style={{ display: "flex", alignItems: "center", marginTop: 8, opacity: s === "OUT" ? 0.6 : 1 }}>
            <div style={{ width: 22, height: 22, borderRadius: 11, background: ch.main, border: `4px solid ${INK}`, boxShadow: `0 0 12px ${ch.glow}` }} />
            <div style={{ fontFamily, fontSize: 34, color: id === "discipline" ? ICE : CREAM, marginLeft: 12, flex: 1, letterSpacing: 1, textDecoration: s === "OUT" ? "line-through" : "none" }}>{ch.name}</div>
            <div style={{ fontFamily, fontSize: 28, color: s === "RUN" ? "#c8a090" : INK, background: pill, borderRadius: 10, padding: "2px 12px", minWidth: 60, textAlign: "center", transform: `scale(${sc})` }}>{s === "RUN" ? "SAFE" : s}</div>
          </div>
        );
      })}
    </div>
  );
};

const Meter: React.FC<{ f: number }> = ({ f }) => {
  const keys = [0, 376, 670, 990];
  const vals = [0, 25, 60, 100];
  let shown = 0;
  let since = -999;
  for (let i = 0; i < keys.length; i++) if (f >= keys[i]) {
    since = keys[i];
    const prev = i > 0 ? vals[i - 1] : 0;
    const t = vals[i] === 100 ? 1 : clamp((f - keys[i]) / 8, 0, 1);
    shown = prev + (vals[i] - prev) * smooth(t);
  }
  const pop = since > 0 && f - since < 20 ? 1 + Math.sin(clamp((f - since) / 15, 0, 1) * Math.PI) * 0.22 : 1;
  const full = shown >= 100;
  return (
    <div style={{ position: "absolute", left: 462, top: 96, width: 478, height: 132, padding: "12px 18px", borderRadius: 18, background: "rgba(16,6,10,0.86)", border: `4px solid ${full ? "#3ddc7a" : "#2a6c8a"}`, boxShadow: `0 0 ${full ? 40 : 18}px ${full ? "#3ddc7a" : "rgba(111,216,255,0.35)"}` }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-end" }}>
        <span style={{ fontFamily, fontSize: 36, color: ICE, letterSpacing: 2 }}>ADAPTATION</span>
        <span style={{ ...outline(62, full ? "#5dff8f" : CREAM), display: "inline-block", transform: `scale(${pop})`, transformOrigin: "right bottom" }}>{Math.round(shown)}%</span>
      </div>
      <div style={{ marginTop: 8, height: 30, borderRadius: 15, background: "#1a1430", border: `4px solid ${INK}`, overflow: "hidden" }}>
        <div style={{ width: `${shown}%`, height: "100%", background: full ? "linear-gradient(90deg,#3ddc7a,#b8ffcf)" : "linear-gradient(90deg,#3a9fd0,#e4f9ff)" }} />
      </div>
    </div>
  );
};

// ---------------------------------------------------------------------------------------
export const LavaShort: React.FC = () => {
  const f = useCurrentFrame();
  const cam = camAt(f);
  const tr = `translate(540 960) scale(${cam.s}) translate(${-cam.x} ${-cam.y})`;
  const hudOn = f >= 90;
  const showTags = cam.s < 1.2 && f >= 90 && f < END_F;
  const poses = ORDER.map((id) => ({ id, pose: poseAt(id, f) }));
  const get = (id: CharId) => poses.find((p) => p.id === id)!.pose;

  let flash = 0;
  for (const h of HITS) {
    const t = f - h.f;
    if (t >= 0 && t < 3) flash = Math.max(flash, (1 - t / 3) * Math.min(1, h.power) * 0.5);
  }
  const lines = HITS.find((h) => h.lines && f - h.f >= 0 && f - h.f < 8);
  const cap = CAPTIONS.find((c) => f >= c.f0 && f < c.f1);
  const cd = [...COUNTDOWN].reverse().find((c) => f >= c.f && f < c.f + (c.t === "GO!" ? 22 : 15));

  return (
    <AbsoluteFill style={{ backgroundColor: "#07040a" }}>
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <defs>
          <StickDefs />
          {(Object.keys(CHARS) as CharId[]).map((id) => (
            <radialGradient key={id} id={`glow-${id}`}>
              <stop offset="0%" stopColor={CHARS[id].glow} stopOpacity={0.5} />
              <stop offset="100%" stopColor={CHARS[id].glow} stopOpacity={0} />
            </radialGradient>
          ))}
          <linearGradient id="caveSky" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#07030a" />
            <stop offset="55%" stopColor="#1e0a1c" />
            <stop offset="100%" stopColor="#4a1410" />
          </linearGradient>
          <linearGradient id="fall" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#ff8a2a" stopOpacity={0} />
            <stop offset="30%" stopColor="#ff8a2a" />
            <stop offset="100%" stopColor="#ff4a1a" />
          </linearGradient>
          <linearGradient id="heatUp" x1="0" y1="1" x2="0" y2="0">
            <stop offset="0%" stopColor="#ff5a1a" stopOpacity={0.45} />
            <stop offset="100%" stopColor="#ff5a1a" stopOpacity={0} />
          </linearGradient>
          <radialGradient id="lavaGlow">
            <stop offset="0%" stopColor="#ff9a3a" stopOpacity={0.8} />
            <stop offset="100%" stopColor="#ff9a3a" stopOpacity={0} />
          </radialGradient>
          <radialGradient id="goldGlow">
            <stop offset="0%" stopColor="#ffe27a" stopOpacity={0.6} />
            <stop offset="100%" stopColor="#ffe27a" stopOpacity={0} />
          </radialGradient>
          <radialGradient id="exitGlow">
            <stop offset="0%" stopColor="#5dff8f" stopOpacity={0.6} />
            <stop offset="100%" stopColor="#5dff8f" stopOpacity={0} />
          </radialGradient>
          <linearGradient id="rock" x1="0" y1="0" x2="0.3" y2="1">
            <stop offset="0%" stopColor="#7a5a6a" />
            <stop offset="100%" stopColor="#3a2434" />
          </linearGradient>
          <linearGradient id="goldRock" x1="0" y1="0" x2="0.3" y2="1">
            <stop offset="0%" stopColor="#fff0a0" />
            <stop offset="50%" stopColor="#ffc72a" />
            <stop offset="100%" stopColor="#a8700a" />
          </linearGradient>
          <linearGradient id="exitRock" x1="0" y1="0" x2="0.3" y2="1">
            <stop offset="0%" stopColor="#5a7a6a" />
            <stop offset="100%" stopColor="#24342c" />
          </linearGradient>
          <linearGradient id="pillarShade" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#000" stopOpacity={0} />
            <stop offset="60%" stopColor="#ff5a1a" stopOpacity={0.25} />
            <stop offset="100%" stopColor="#ff8a2a" stopOpacity={0.5} />
          </linearGradient>
          <linearGradient id="lava" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#ffd060" />
            <stop offset="6%" stopColor="#ff8a2a" />
            <stop offset="40%" stopColor="#e0401a" />
            <stop offset="100%" stopColor="#5a0e08" />
          </linearGradient>
          <linearGradient id="lavaHaze" x1="0" y1="1" x2="0" y2="0">
            <stop offset="0%" stopColor="#ff7a2a" stopOpacity={0.55} />
            <stop offset="100%" stopColor="#ff7a2a" stopOpacity={0} />
          </linearGradient>
          <radialGradient id="vig" cx="0.5" cy="0.48" r="0.75">
            <stop offset="55%" stopColor="#000" stopOpacity={0} />
            <stop offset="100%" stopColor="#000" stopOpacity={0.72} />
          </radialGradient>
        </defs>

        <Cave f={f} cam={cam} />

        <g transform={tr}>
          {PILLARS.map((p) => (
            <PillarG key={p.id} p={p} f={f} />
          ))}
          <ExitDoor f={f} />
          <Drone f={f} />

          {/* Lust's heart */}
          {f >= HEART.from && f < HEART.to && (
            <g opacity={f > 495 ? 1 - (f - 495) / 25 : clamp((f - HEART.from) / 8, 0, 1)}>
              <circle cx={heartAt(f)[0]} cy={heartAt(f)[1]} r={70} fill="url(#glow-lust)" />
              <path transform={`translate(${heartAt(f)[0]} ${heartAt(f)[1]}) scale(${1.15 + Math.sin(f * 0.5) * 0.08})`} d="M 0 26 C -40 -2 -24 -38 0 -18 C 24 -38 40 -2 0 26 Z" fill="#ff4f8f" stroke={INK} strokeWidth={6} />
            </g>
          )}

          {/* characters */}
          {poses.map(({ id, pose }) => {
            if (pose.hip[1] > LAVA + 260) return null;
            const gy = surfaceY(pose.hip[0], f);
            const hgt = gy === null ? 999 : Math.max(0, gy - Math.max(pose.feet[0][1], pose.feet[1][1]));
            const k = Math.max(0.3, 1 - hgt / 300);
            return (
              <g key={id}>
                {gy !== null && gy < LAVA && <ellipse cx={pose.hip[0]} cy={gy + 3} rx={48 * k} ry={9 * k} fill="#000" opacity={0.4 * k} />}
                <Stickman id={id} pose={pose} frame={f} glow={id === "discipline" ? 1.3 : 0.9} />
                {/* warm under-light from the lava */}
                <ellipse cx={pose.hip[0]} cy={pose.hip[1] + 60} rx={70} ry={90} fill="url(#lavaGlow)" opacity={0.22} style={{ mixBlendMode: "screen" }} />
              </g>
            );
          })}

          {/* Talent's Zzz */}
          {f >= 190 && f < 335 &&
            [0, 1, 2].map((i) => {
              const t = ((f + i * 14) % 42) / 42;
              const h = skeleton(get("talent")).head;
              return (
                <text key={i} x={h[0] + 20 + t * 50} y={h[1] - 30 - t * 90} fontFamily={fontFamily} fontSize={34 + t * 20} fill="#dcc4ff" stroke={INK} strokeWidth={5} paintOrder="stroke" opacity={1 - t}>
                  Z
                </text>
              );
            })}
          {/* Anger's steam */}
          {f >= 500 && f < 640 &&
            [0, 1].map((i) => {
              const t = ((f + i * 10) % 20) / 20;
              const h = skeleton(get("anger")).head;
              return <circle key={i} cx={h[0] + (i ? 20 : -20) + t * (i ? 24 : -24)} cy={h[1] - 40 - t * 50} r={10 + t * 14} fill="#f2e8ff" opacity={0.7 * (1 - t)} stroke={INK} strokeWidth={3} />;
            })}
          {/* Ego toasted: soot and smoke */}
          {f >= 1040 &&
            (() => {
              const h = skeleton(get("ego")).head;
              return (
                <g>
                  <circle cx={h[0] - 12} cy={h[1] + 6} r={9} fill={INK} opacity={0.55} />
                  <circle cx={h[0] + 14} cy={h[1] - 10} r={7} fill={INK} opacity={0.5} />
                  {[0, 1, 2].map((i) => {
                    const t = ((f + i * 9) % 27) / 27;
                    return <circle key={i} cx={h[0] + (i - 1) * 16 + Math.sin(t * 6 + i) * 8} cy={h[1] - 60 - t * 70} r={10 + t * 16} fill="#4a4050" opacity={0.6 * (1 - t)} />;
                  })}
                </g>
              );
            })()}

          <Lava f={f} cam={cam} />

          {/* confetti at the exit */}
          {f >= 990 &&
            Array.from({ length: 50 }).map((_, i) => {
              const t = f - 990;
              const x = 3200 + (hash(i) - 0.5) * 900 + Math.sin(t * 0.1 + i) * 30;
              const y = 420 + ((t * (6 + hash(i + 7) * 8) + hash(i + 3) * 600) % 800);
              const c = ["#5dff8f", "#8fe3ff", "#ffe14a", "#ff4fa0", "#b07cff"][i % 5];
              return <rect key={i} x={x} y={y} width={14} height={8} fill={c} transform={`rotate(${t * 12 + i * 40} ${x} ${y})`} />;
            })}

          {showTags &&
            poses.map(({ id, pose }) => {
              if (id === "discipline") return null;
              const h = skeleton(pose).head;
              return <NameTag key={id} id={id} x={h[0]} y={h[1] - 62 - (id === "ego" ? 22 : 0)} s={cam.s} f={f} />;
            })}
          {(() => {
            const h = skeleton(get("discipline")).head;
            return <AdaptBadge x={h[0]} y={h[1] - 48} s={cam.s} f={f} />;
          })()}
        </g>

        <rect x={0} y={0} width={1080} height={1920} fill="url(#vig)" />

        {lines && (
          <g opacity={1 - (f - lines.f) / 8}>
            {Array.from({ length: 28 }).map((_, i) => {
              const a = (i / 28) * Math.PI * 2 + hash(i + lines.f) * 0.2;
              const r0 = 330 + hash(i * 3) * 120;
              return <line key={i} x1={540 + Math.cos(a) * r0} y1={900 + Math.sin(a) * r0} x2={540 + Math.cos(a) * 1300} y2={900 + Math.sin(a) * 1300} stroke={CREAM} strokeWidth={6 + hash(i) * 8} opacity={0.8} />;
            })}
          </g>
        )}
      </svg>

      {hudOn && f < END_F && <Scoreboard f={f} />}
      {hudOn && f < END_F && <Meter f={f} />}

      {/* hook title */}
      {f < 45 && (
        <div style={{ position: "absolute", top: 230, left: 30, width: 920, textAlign: "center", transform: `scale(${0.5 + 0.5 * spring({ frame: f - 2, fps: FPS, config: { damping: 10, stiffness: 200 } })}) rotate(-3deg)` }}>
          <div style={outline(120)}>THE FLOOR IS</div>
          <div style={{ ...outline(250, ORANGE), marginTop: 4 }}>LAVA</div>
          <div style={{ ...outline(70, YELLOW), marginTop: 14 }}>ONLY ONE SURVIVES</div>
        </div>
      )}
      {/* countdown */}
      {cd && (
        <div style={{ position: "absolute", top: 470, left: 40, width: 900, textAlign: "center", transform: `scale(${1.6 - 0.6 * spring({ frame: f - cd.f, fps: FPS, config: { damping: 9, stiffness: 240 } })})` }}>
          <span style={outline(cd.t === "GO!" ? 300 : 360, cd.t === "GO!" ? "#5dff8f" : CREAM)}>{cd.t}</span>
        </div>
      )}

      {/* captions */}
      {cap && (
        <div
          style={{
            position: "absolute",
            top: 262,
            left: 40,
            width: 900,
            textAlign: "center",
            transform: `scale(${interpolate(f - cap.f0, [0, 2, 4], [0.75, 1.1, 1], { extrapolateRight: "clamp" })})`,
            opacity: interpolate(f, [cap.f1 - 4, cap.f1], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
          }}
        >
          <Rich text={cap.text} px={118} />
        </div>
      )}

      {/* spoken line subtitles, coloured by speaker */}
      {(() => {
        const d = DIALOGUE.find((x) => f >= x.at - 3 && f < x.at + x.frames + 6);
        if (!d || d.id === "narrator") return null;
        const col = d.id === "discipline" ? ICE : CHARS[d.id].main;
        return (
          <div
            style={{
              position: "absolute",
              top: 1330,
              left: 50,
              width: 880,
              textAlign: "center",
              transform: `scale(${interpolate(f - d.at + 3, [0, 2, 4], [0.8, 1.06, 1], { extrapolateRight: "clamp" })})`,
              opacity: interpolate(f, [d.at + d.frames + 3, d.at + d.frames + 6], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
            }}
          >
            <span style={outline(74, col)}>{d.text.toUpperCase()}</span>
          </div>
        );
      })()}

      {/* end card: the comment question */}
      {f >= END_F && (
        <div style={{ position: "absolute", top: 250, left: 30, width: 920, textAlign: "center" }}>
          {["WHICH ONE", "ARE YOU?"].map((w, i) => {
            const st = END_F + 8 + i * 6;
            if (f < st) return null;
            const p = spring({ frame: f - st, fps: FPS, config: { damping: 10, stiffness: 200 } });
            return (
              <div key={w} style={{ ...outline(i ? 170 : 140, i ? YELLOW : CREAM), transform: `scale(${0.4 + p * 0.6})`, marginTop: i ? 10 : 0 }}>
                {w}
              </div>
            );
          })}
          <div style={{ display: "flex", flexWrap: "wrap", justifyContent: "center", gap: 18, marginTop: 40 }}>
            {(["talent", "lust", "anger", "ego", "discipline"] as CharId[]).map((id, i) => {
              const st = END_F + 22 + i * 4;
              if (f < st) return null;
              const p = spring({ frame: f - st, fps: FPS, config: { damping: 9, stiffness: 220 } });
              return (
                <div key={id} style={{ ...outline(64, CHARS[id].main), transform: `scale(${p})`, padding: "4px 18px", borderRadius: 14, background: "rgba(10,6,14,0.8)", border: `4px solid ${CHARS[id].main}` }}>
                  {CHARS[id].name}
                </div>
              );
            })}
          </div>
          {f >= END_F + 46 && <div style={{ ...outline(60, CREAM), marginTop: 36, opacity: clamp((f - END_F - 46) / 6, 0, 1) }}>TELL ME IN THE COMMENTS</div>}
        </div>
      )}

      {flash > 0 && <AbsoluteFill style={{ backgroundColor: "#fff", opacity: flash }} />}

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
