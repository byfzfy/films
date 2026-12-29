// Duel Short (hybrid 2.5D): Blender night-city plates + 2D anime VFX anchored to 3D points through the
// exported camera (camera.json), timed to the licensed NCS cue (beatmap.json, drop on frame 576).
// Character layers are NOT drawn yet: the character design is waiting for the director's approval.
import React from "react";
import { AbsoluteFill, Img, Sequence, interpolate, random, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import camData from "./camera.json";
import { CharacterLayer, StandInTag, STAGING } from "./staging";
import { Aura, Embers, Orb, Rings, Shards, Slash, SpeedLines } from "../../anime/vfx";

export const DUEL_FRAMES = 720;
const W = 1080;
const H = 1920;
type V3 = [number, number, number];
const HIT: V3 = [0, 31, 2];
const CRATER: V3 = [0, 40, 1.2];

// ---------------------------------------------------------------- camera projection (Blender -> screen)
const project = (f: number, p: V3) => {
  const c = (camData as { frames: { matrix: number[][]; lens: number; sensor_h: number }[] }).frames[Math.min(719, Math.max(0, f))];
  const m = c.matrix; // camera to world, rows
  const d = [p[0] - m[0][3], p[1] - m[1][3], p[2] - m[2][3]];
  // world -> camera = transpose of the rotation part
  const xc = m[0][0] * d[0] + m[1][0] * d[1] + m[2][0] * d[2];
  const yc = m[0][1] * d[0] + m[1][1] * d[1] + m[2][1] * d[2];
  const zc = m[0][2] * d[0] + m[1][2] * d[1] + m[2][2] * d[2];
  const k = (c.lens / (c.sensor_h / 2)) * (H / 2);
  const depth = -zc;
  return { x: W / 2 + (xc / depth) * k, y: H / 2 - (yc / depth) * k, depth, scale: k / Math.max(depth, 0.1) / 300 };
};

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const pulse = (f: number, at: number, len: number) => (f >= at && f < at + len ? 1 - (f - at) / len : 0);

// ---------------------------------------------------------------- plate (+ bloom)
const Plate: React.FC<{ f: number; filter?: string }> = ({ f, filter }) => {
  const pf = Math.min(718, Math.floor(f / 2) * 2);
  const src = staticFile(`duel/env/${String(pf).padStart(4, "0")}.png`);
  return (
    <AbsoluteFill style={{ filter }}>
      <Img src={src} style={{ width: W, height: H, objectFit: "cover" }} />
      <Img src={src} style={{ position: "absolute", inset: 0, width: W, height: H, filter: "blur(16px) brightness(1.5) saturate(1.3)", mixBlendMode: "screen", opacity: 0.5 }} />
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- rain with the "stillness field" time warp
const rainSpeed = (f: number) =>
  f < 223 ? 1 : f < 392 ? interpolate(f, [223, 245, 370, 392], [1, 0.05, 0.05, 1], clamp) : f >= 665 ? 0.6 : 1;
const RAIN_T: number[] = (() => {
  const t = [0];
  for (let i = 1; i < DUEL_FRAMES; i++) t.push(t[i - 1] + rainSpeed(i));
  return t;
})();
const DOF_SHOTS: [number, number][] = [[89, 132], [177, 222], [223, 392], [532, 575]];
const BLASTS = [199, 443, 576, 620];
const Rain: React.FC<{ f: number }> = ({ f }) => {
  const t = RAIN_T[f];
  const slow = rainSpeed(f) < 0.3;
  const dof = DOF_SHOTS.some(([a, b]) => f >= a && f <= b);
  const blast = BLASTS.reduce((m, a) => (f >= a && f < a + 16 ? Math.max(m, 1 - (f - a) / 16) : m), 0);
  return (
    <svg width={W} height={H} style={{ position: "absolute", inset: 0, filter: dof ? "blur(3px)" : undefined,
      transform: blast ? `scale(${1 + blast * 0.35})` : undefined, opacity: 1 - blast * 0.6 }}>
      {new Array(170).fill(0).map((_, i) => {
        const depth = 0.35 + random(`rd${i}`) * 0.65;
        const len = (slow ? 18 : 70) * depth + 10;
        const sp = 90 * depth;
        const x0 = random(`rx${i}`) * (W + 300) - 150;
        const y = ((random(`ry${i}`) * (H + 200) + t * sp) % (H + 200)) - 100;
        const x = x0 - (y / H) * 120;
        return <line key={i} x1={x} y1={y} x2={x - len * 0.12} y2={y + len} stroke="#bcd4ff" strokeWidth={1 + depth * 2.2}
          strokeLinecap="round" opacity={0.18 + depth * 0.4} />;
      })}
    </svg>
  );
};

// ---------------------------------------------------------------- embers / sparks rising

// ---------------------------------------------------------------- shake
const HITS: [number, number][] = [[144, 8], [199, 22], [354, 6], [443, 26], [487, 10], [498, 10], [509, 10], [520, 10], [576, 34], [620, 30]];
const shakeAt = (f: number) => {
  let a = 0;
  for (const [at, amp] of HITS) if (f >= at && f < at + 14) a = Math.max(a, amp * (1 - (f - at) / 14));
  return { x: (random(`kx${f}`) - 0.5) * 2 * a, y: (random(`ky${f}`) - 0.5) * 2 * a };
};
// anime impact frames: 2 frames of inverted high-contrast plate
const IMPACT = [199, 443, 487, 498, 509, 520, 576, 620];
const isImpact = (f: number) => IMPACT.some((a) => f === a || f === a + 1);
const IMPACT_RED = [498, 520];

// ---------------------------------------------------------------- sound (music: NCS "Montagem Toma", cut-to-fit only)
const SFX: { f: number; file: string; v: number }[] = [
  { f: 133, file: "whoosh.wav", v: 0.45 }, { f: 144, file: "zap.wav", v: 0.4 }, { f: 199, file: "shatter.wav", v: 0.5 },
  { f: 199, file: "impact.wav", v: 0.55 }, { f: 223, file: "rumble.wav", v: 0.35 }, { f: 354, file: "sting.wav", v: 0.3 },
  { f: 266, file: "crack.wav", v: 0.35 }, { f: 310, file: "crack.wav", v: 0.4 },
  { f: 443, file: "clash.wav", v: 0.55 }, { f: 487, file: "thud.wav", v: 0.4 }, { f: 498, file: "thud.wav", v: 0.4 },
  { f: 509, file: "thud.wav", v: 0.4 }, { f: 520, file: "thud.wav", v: 0.4 }, { f: 532, file: "portal.wav", v: 0.3 },
  { f: 576, file: "impact.wav", v: 0.7 }, { f: 620, file: "clash.wav", v: 0.6 }, { f: 665, file: "wave.wav", v: 0.4 },
];

export const DuelShort: React.FC = () => {
  const f = useCurrentFrame();
  const sh = shakeAt(f);
  const hit = project(f, HIT);
  const crater = project(f, CRATER);
  const impact = isImpact(f);
  const gap = interpolate(f, [548, 556, 574, 576], [0, 0.88, 0.92, 0], clamp);
  const whiteout = interpolate(f, [665, 700, 708, 719], [0, 0.85, 1, 0], clamp);
  return (
    <AbsoluteFill style={{ background: "#05040b", overflow: "hidden" }}>
      <AbsoluteFill style={{ transform: `translate(${sh.x}px, ${sh.y}px) scale(1.04)` }}>
        <Plate f={f} />

        {/* ACT I: hot open */}
        {f < 223 && <Embers f={f} color="#ff4a2a" n={40} from={0} />}
        {f >= 133 && f < 177 && (
          <>
            <Slash p={interpolate(f, [140, 150], [0, 1], clamp)} cx={W / 2} cy={H * 0.48} size={interpolate(f, [140, 176], [260, 620], clamp)}
              rot={-18} fade={interpolate(f, [140, 142, 170, 176], [0, 1, 1, 0], clamp)} />
            {f >= 141 && f < 152 && <SpeedLines f={f} cx={W / 2} cy={H * 0.48} color="#ffe6e6" opacity={0.55} />}
          </>
        )}
        {f >= 177 && f < 223 && (
          <>
            <Slash p={1} cx={W / 2} cy={H * 0.45} size={interpolate(f, [177, 199], [180, 520], clamp)} rot={-14}
              fade={interpolate(f, [177, 180, 198, 201], [0, 1, 1, 0], clamp)} />
            <Rings f={f} at={192} cx={W / 2} cy={H * 0.45} color="#5ab4ff" n={6} speed={26} />
            <Shards f={f} at={199} cx={W / 2} cy={H * 0.45} color="#ff3346" />
          </>
        )}

        {/* ACT II: breakdown, stillness field */}
        {f >= 223 && f < 393 && <Rings f={f} at={225} cx={W / 2} cy={H * 0.42} color="#7cc4ff" n={3} speed={8} />}
        {f >= 223 && f < 393 && (
          <AbsoluteFill style={{ mixBlendMode: "screen", opacity: 0.35 }}>
            {new Array(7).fill(0).map((_, i) => (
              <div key={i} style={{ position: "absolute", width: 700, height: 420, borderRadius: "50%",
                left: ((random(`mx${i}`) * 1400 + (f - 223) * (1.2 + random(`mv${i}`))) % 1600) - 500, top: 200 + random(`my${i}`) * 1400,
                background: "radial-gradient(ellipse, rgba(140,170,255,0.55), transparent 70%)", filter: "blur(30px)" }} />
            ))}
          </AbsoluteFill>
        )}
        {[266, 288, 310, 332].map((a) => f >= a && f < a + 5 && (
          <AbsoluteFill key={a} style={{ background: "linear-gradient(180deg, rgba(190,210,255,0.9), rgba(120,150,255,0.15) 60%, transparent)",
            mixBlendMode: "screen", opacity: (1 - (f - a) / 5) * (a % 44 === 2 ? 0.7 : 0.4) }} />
        ))}
        {f >= 354 && f < 380 && (
          <div style={{ position: "absolute", left: -200, right: -200, top: H * 0.43 - 6, height: 12, mixBlendMode: "screen",
            background: "linear-gradient(90deg, transparent, #9fd8ff 35%, #fff 50%, #9fd8ff 65%, transparent)",
            opacity: interpolate(f, [354, 357, 380], [0, 1, 0], clamp), filter: "blur(3px)", boxShadow: "0 0 40px 10px #5ab4ff" }} />
        )}

        {/* ACT III: build */}
        {f >= 393 && f < 443 && (
          <>
            <Aura f={f} side="L" color="#2f7dff" strength={interpolate(f, [393, 425, 442], [0, 0.7, 0.85], clamp)} />
            <Aura f={f} side="R" color="#ff2238" strength={interpolate(f, [393, 425, 442], [0, 0.7, 0.85], clamp)} />
          </>
        )}
        {f >= 443 && f < 487 && (
          <>
            <Rings f={f} at={443} cx={hit.x} cy={hit.y} color="#ffffff" n={4} speed={40} />
            <Shards f={f} at={443} cx={hit.x} cy={hit.y} color="#b9c7ff" />
            {f < 455 && <SpeedLines f={f} cx={hit.x} cy={hit.y} />}
          </>
        )}
        {f >= 487 && f < 532 && (
          <SpeedLines f={f} cx={W / 2} cy={H * 0.45} color={Math.floor((f - 487) / 11) % 2 ? "#ff5a6a" : "#7cc0ff"} opacity={0.7} />
        )}

        {/* ACT IV: drop */}
        {f >= 576 && f < 620 && (
          <>
            <Orb x={interpolate(f, [576, 600], [W / 2, crater.x], clamp)} y={interpolate(f, [576, 600], [H * 0.62, crater.y], clamp)}
              r={interpolate(f, [576, 619], [180, 90], clamp)} color="#9a4bff" />
            <Orb x={crater.x} y={crater.y - 40} r={interpolate(f, [576, 619], [60, 140], clamp)} color="#ff2236" core="#ffd0d0" />
            {f < 590 && <SpeedLines f={f} cx={W / 2} cy={H * 0.55} color="#e6d6ff" />}
          </>
        )}
        {f >= 620 && f < 665 && (
          <>
            <Orb x={hit.x} y={hit.y} r={interpolate(f, [620, 664], [120, 420], clamp)} color="#c9a0ff" />
            <Rings f={f} at={620} cx={hit.x} cy={hit.y} color="#ffffff" n={6} speed={46} />
            <Shards f={f} at={620} cx={hit.x} cy={hit.y} color="#e8d8ff" />
            {f < 632 && <SpeedLines f={f} cx={hit.x} cy={hit.y} />}
          </>
        )}
        {f >= 576 && f < 600 && (
          <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
            {new Array(14).fill(0).map((_, i) => {
              const a = random(`fd${i}`) * Math.PI * 2;
              const age = f - 576;
              const d = age * (40 + random(`fv${i}`) * 50);
              const sz = (60 + random(`fs${i}`) * 140) * (1 + age / 12);
              const x = W / 2 + Math.cos(a) * d;
              const y = H * 0.55 + Math.sin(a) * d;
              return <polygon key={i} points={`0,${-sz} ${sz * 0.7},${sz * 0.3} ${-sz * 0.2},${sz * 0.8} ${-sz * 0.8},${-sz * 0.1}`}
                transform={`translate(${x} ${y}) rotate(${age * 25 * (i % 2 ? 1 : -1)})`} fill="#1a1022" stroke="#c89cff" strokeWidth={4}
                style={{ filter: "blur(1.5px)" }} />;
            })}
          </svg>
        )}
        {f >= 576 && f < 700 && <Embers f={f} color="#c58cff" n={50} from={576} />}

        <Rain f={f} />
      </AbsoluteFill>

      {/* grade: vignette, gap darkness, white-out */}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 45%, transparent 45%, rgba(4,2,12,0.75) 100%)" }} />
      <AbsoluteFill style={{ background: "#020106", opacity: gap }} />
      <AbsoluteFill style={{ background: "#fff8ff", opacity: whiteout }} />
      {f >= 532 && f < 576 && (() => {
        const a = (f - 532) / 5;
        const R = interpolate(f, [532, 575], [140, 70], clamp);
        return (
          <AbsoluteFill style={{ transform: `translate(${sh.x}px, ${sh.y}px)` }}>
            <Orb x={W / 2 + Math.cos(a) * R} y={H * 0.5 + Math.sin(a) * R * 0.4} r={interpolate(f, [532, 575], [60, 85], clamp)} color="#3a8bff" />
            <Orb x={W / 2 - Math.cos(a) * R} y={H * 0.5 - Math.sin(a) * R * 0.4} r={interpolate(f, [532, 575], [60, 85], clamp)} color="#ff2a3a" />
          </AbsoluteFill>
        );
      })()}
      <AbsoluteFill style={{ transform: `translate(${sh.x}px, ${sh.y}px)`, filter: f >= 548 && f < 576 ? `brightness(${interpolate(f, [548, 575], [1, 0.25], clamp)})` : undefined }}><CharacterLayer /></AbsoluteFill>
      {(pulse(f, 199, 3) > 0 || pulse(f, 576, 3) > 0) && !impact && <AbsoluteFill style={{ background: "#fff", opacity: 0.7 }} />}
      {impact && (
        <AbsoluteFill style={{ background: IMPACT_RED.includes(f) || IMPACT_RED.includes(f - 1) ? "#12000a" : "#000" }}>
          <SpeedLines f={f + 7} cx={hit.x > 0 && hit.x < W ? hit.x : W / 2} cy={hit.y > 0 && hit.y < H ? hit.y : H * 0.45} color="#fff" inner={120} n={140} />
          <div style={{ position: "absolute", left: (hit.x > 0 && hit.x < W ? hit.x : W / 2) - 150, top: (hit.y > 0 && hit.y < H ? hit.y : H * 0.45) - 150,
            width: 300, height: 300, borderRadius: "50%", background: "#fff", boxShadow: "0 0 0 18px #000, 0 0 0 26px #fff" }} />
        </AbsoluteFill>
      )}
      {STAGING.some((st) => f >= st.from && f <= st.to) && <StandInTag />}

      <Audio src={staticFile("music/montagem_toma_cue.wav")} volume={0.8} />
      {SFX.map((s, i) => (
        <Sequence key={i} from={s.f} layout="none">
          <Audio src={staticFile(`sfx/${s.file}`)} volume={s.v} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
