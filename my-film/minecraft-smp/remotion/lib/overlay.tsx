import { loadFont } from "@remotion/google-fonts/Bangers";
import { useMemo } from "react";
import * as THREE from "three";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { mulberry32 } from "../../../src/three/rng";
import { World } from "./world";
import { Voxels } from "./Voxels";
import type { BlockKind } from "./textures";

export const { fontFamily: BANGERS } = loadFont();
export const INK = "#0d0a16", CREAM = "#fffaf0", KEY = "#ffe14a";

/* ---------------- 2D overlays ---------------- */

export const Letterbox: React.FC<{ h?: number }> = ({ h = 60 }) => (
  <AbsoluteFill style={{ pointerEvents: "none" }}>
    <div style={{ position: "absolute", top: 0, left: 0, right: 0, height: h, background: "#000" }} />
    <div style={{ position: "absolute", bottom: 0, left: 0, right: 0, height: h, background: "#000" }} />
  </AbsoluteFill>
);

/** Word-timed captions (from tools/captions.py). Shows a rolling group of up to `group` words; keyword in yellow; pop on entry. */
export type Word = { text: string; from: number; to: number; key?: boolean };
export const Captions: React.FC<{ words: Word[]; offset?: number; group?: number; y?: number; size?: number }> = ({ words, offset = 0, group = 3, y = 0.8, size = 74 }) => {
  const f = useCurrentFrame() - offset;
  const { fps } = useVideoConfig();
  // last word lingers only 8 frames so back-to-back caption tracks never overlap
  const cur = words.findIndex((w, i) => f >= w.from && f < (words[i + 1]?.from ?? w.to + 8));
  if (cur < 0) return null;
  const start = cur - (cur % group);
  const shown = words.slice(start, Math.min(words.length, start + group)).filter((w) => w.from <= f);
  return (
    <AbsoluteFill style={{ justifyContent: "flex-start", alignItems: "center", top: `${y * 100}%` }}>
      <div style={{ display: "flex", gap: 18, fontFamily: BANGERS, fontSize: size, letterSpacing: 2 }}>
        {shown.map((w, i) => {
          const s = spring({ frame: f - w.from, fps, config: { damping: 12, stiffness: 220 } });
          return (
            <span key={i} style={{ color: w.key ? KEY : CREAM, transform: `scale(${0.6 + s * 0.4}) translateY(${(1 - s) * 18}px)`, display: "inline-block",
              WebkitTextStroke: `10px ${INK}`, paintOrder: "stroke fill", textShadow: `0 6px 0 ${INK}` }}>{w.text.toUpperCase()}</span>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

/** Short narrator/top text (studio rule: 8 words max), fade in/out. */
export const TopLine: React.FC<{ text: string; from: number; to: number; color?: string; size?: number; y?: number }> = ({ text, from, to, color = CREAM, size = 64, y = 90 }) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [from, from + 8, to - 8, to], [0, 1, 1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  if (o <= 0) return null;
  return (
    <AbsoluteFill style={{ alignItems: "center", top: y }}>
      <div style={{ fontFamily: BANGERS, fontSize: size, color, opacity: o, WebkitTextStroke: `9px ${INK}`, paintOrder: "stroke fill", textShadow: `0 5px 0 ${INK}`, letterSpacing: 2, transform: `translateY(${(1 - o) * 10}px)` }}>{text}</div>
    </AbsoluteFill>
  );
};

/** Transitions (2D layer on top). kind: flash | blockwipe | iris | whip. Centred on frame `at`, lasting `dur`. */
export const Transition: React.FC<{ kind: "flash" | "blockwipe" | "iris" | "whip"; at: number; dur?: number; color?: string }> = ({ kind, at, dur = 12, color = "#000" }) => {
  const f = useCurrentFrame();
  const k = (f - (at - dur / 2)) / dur; // 0..1 across the transition, 0.5 = the cut
  if (k < 0 || k > 1) return null;
  const peak = 1 - Math.abs(k - 0.5) * 2; // 0 -> 1 at cut -> 0
  if (kind === "flash") return <AbsoluteFill style={{ background: "#fff", opacity: Math.max(0, 1 - (f - at) / 4) * (f >= at ? 1 : 0) }} />;
  if (kind === "iris") {
    const r = (1 - peak) * 120;
    return <AbsoluteFill style={{ background: color, WebkitMaskImage: `radial-gradient(circle at 50% 50%, transparent ${r}%, black ${r + 0.5}%)`, maskImage: `radial-gradient(circle at 50% 50%, transparent ${r}%, black ${r + 0.5}%)` }} />;
  }
  if (kind === "whip") {
    return <AbsoluteFill style={{ backdropFilter: `blur(${peak * 40}px)`, background: `linear-gradient(90deg, rgba(255,255,255,${peak * 0.25}), transparent 40%, transparent 60%, rgba(255,255,255,${peak * 0.25}))` }} />;
  }
  // blockwipe: 16x9 grid of blocks fill diagonally, then empty
  const cells = [];
  for (let y = 0; y < 9; y++) for (let x = 0; x < 16; x++) {
    const d = (x + y) / 24;
    const on = k < 0.5 ? k * 2 > d : (k - 0.5) * 2 < d;
    if (on) cells.push(<div key={`${x}-${y}`} style={{ position: "absolute", left: `${x * 6.25}%`, top: `${y * 11.12}%`, width: "6.3%", height: "11.2%", background: color, boxShadow: "inset -6px -6px 0 rgba(255,255,255,0.06)" }} />);
  }
  return <AbsoluteFill>{cells}</AbsoluteFill>;
};

/* ---------------- 3D pieces (inside ThreeCanvas) ---------------- */

const FONT: Record<string, string[]> = {
  A: ["01110", "10001", "10001", "11111", "10001", "10001", "10001"], B: ["11110", "10001", "11110", "10001", "10001", "10001", "11110"],
  C: ["01111", "10000", "10000", "10000", "10000", "10000", "01111"], D: ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
  E: ["11111", "10000", "11110", "10000", "10000", "10000", "11111"], F: ["11111", "10000", "11110", "10000", "10000", "10000", "10000"],
  G: ["01111", "10000", "10000", "10111", "10001", "10001", "01111"], H: ["10001", "10001", "11111", "10001", "10001", "10001", "10001"],
  I: ["11111", "00100", "00100", "00100", "00100", "00100", "11111"], K: ["10001", "10010", "11100", "10010", "10001", "10001", "10001"],
  L: ["10000", "10000", "10000", "10000", "10000", "10000", "11111"], M: ["10001", "11011", "10101", "10001", "10001", "10001", "10001"],
  N: ["10001", "11001", "10101", "10011", "10001", "10001", "10001"], O: ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
  P: ["11110", "10001", "10001", "11110", "10000", "10000", "10000"], R: ["11110", "10001", "10001", "11110", "10010", "10001", "10001"],
  S: ["01111", "10000", "01110", "00001", "00001", "00001", "11110"], T: ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
  U: ["10001", "10001", "10001", "10001", "10001", "10001", "01110"], V: ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
  W: ["10001", "10001", "10001", "10101", "10101", "11011", "10001"], Y: ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
  " ": ["0", "0", "0", "0", "0", "0", "0"], "?": ["01110", "10001", "00010", "00100", "00100", "00000", "00100"], "!": ["1", "1", "1", "1", "1", "0", "1"],
};
/** Text built from blocks, centred at origin, facing +Z. Letters drop in one by one from `startFrame` (stagger frames each). */
export const VoxelTitle: React.FC<{ text: string; kind?: BlockKind; startFrame?: number; stagger?: number; position?: [number, number, number]; scale?: number }> = ({
  text, kind = "iron", startFrame = 0, stagger = 3, position = [0, 0, 0], scale = 1,
}) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const letters = useMemo(() => {
    let x = 0; const out: { w: World; x: number; i: number }[] = [];
    [...text.toUpperCase()].forEach((ch, i) => {
      const g = FONT[ch] ?? FONT["?"]; const w = new World();
      g.forEach((row, y) => [...row].forEach((c, cx) => { if (c === "1") w.set(cx, 6 - y, 0, kind); }));
      out.push({ w, x, i }); x += g[0].length + 1;
    });
    return { out, width: x - 1 };
  }, [text, kind]);
  return (
    <group position={position} scale={scale}>
      {letters.out.map(({ w, x, i }) => {
        const s = spring({ frame: f - startFrame - i * stagger, fps, config: { damping: 11, stiffness: 140 } });
        return (
          <group key={i} position={[x - letters.width / 2, (1 - s) * 9, 0]} scale={Math.max(0.0001, s)}>
            <Voxels world={w} seed={i + 3} />
          </group>
        );
      })}
    </group>
  );
};

/**
 * Animated 3D kingdom map: low voxel terrain tile, territory borders that draw on, pins that drop, a dashed route.
 * Use with an orbit or top-down push-in. `progress` 0..1 drives the reveal.
 */
export type Kingdom = { name: string; color: string; at: [number, number] };
export const KingdomMap: React.FC<{ kingdoms: Kingdom[]; progress: number; size?: number; seed?: number; route?: [number, number][] }> = ({ kingdoms, progress, size = 28, seed = 9, route = [] }) => {
  const world = useMemo(() => {
    const w = new World();
    w.terrain(-size / 2, -size / 2, size / 2, size / 2, 0, 3, seed, "grass", "dirt", "stone", 3);
    // a river through the middle
    for (let z = -size / 2; z <= size / 2; z++) { const x = Math.round(Math.sin(z * 0.25) * 3); for (let y = -3; y <= 4; y++) { w.set(x, y, z, null); w.set(x + 1, y, z, null); } w.set(x, -1, z, "water"); w.set(x + 1, -1, z, "water"); }
    return w;
  }, [size, seed]);
  const r = mulberry32(seed);
  return (
    <group>
      <Voxels world={world} seed={seed} castShadow={false} />
      {kingdoms.map((k, i) => {
        const p = Math.min(1, Math.max(0, progress * kingdoms.length - i));
        const ring = new THREE.RingGeometry(3.5, 3.9, 48, 1, 0, Math.PI * 2 * p);
        return (
          <group key={k.name} position={[k.at[0], 4.2, k.at[1]]}>
            <mesh rotation={[-Math.PI / 2, 0, r() * 6]} geometry={ring}><meshBasicMaterial color={k.color} toneMapped={false} transparent opacity={0.9} /></mesh>
            <mesh position={[0, 0.02, 0]} rotation={[-Math.PI / 2, 0, 0]}><circleGeometry args={[3.5, 48]} /><meshBasicMaterial color={k.color} transparent opacity={0.18 * p} depthWrite={false} /></mesh>
            {/* banner pin */}
            <group position={[0, (1 - Math.min(1, p * 1.4)) * 6, 0]} scale={p > 0 ? 1 : 0.0001}>
              <mesh position={[0, 1.2, 0]}><boxGeometry args={[0.15, 2.4, 0.15]} /><meshStandardMaterial color="#3a2a1a" /></mesh>
              <mesh position={[0.5, 2.0, 0]}><boxGeometry args={[0.9, 0.8, 0.08]} /><meshStandardMaterial color={k.color} emissive={k.color} emissiveIntensity={0.6} /></mesh>
            </group>
          </group>
        );
      })}
      {route.slice(1).map((b, i) => {
        const a = route[i]; const k = Math.min(1, Math.max(0, progress * route.length - i - 0.5));
        const dx = b[0] - a[0], dz = b[1] - a[1], len = Math.hypot(dx, dz) * k;
        return (
          <mesh key={i} position={[a[0] + dx * k / 2, 4.3, a[1] + dz * k / 2]} rotation={[0, -Math.atan2(dz, dx), 0]}>
            <boxGeometry args={[Math.max(0.001, len), 0.12, 0.22]} /><meshBasicMaterial color="#ff4040" toneMapped={false} />
          </mesh>
        );
      })}
    </group>
  );
};
