import React from "react";
import { AbsoluteFill, staticFile } from "remotion";
import { Audio } from "@remotion/media";
import { Captions, CapLine, fontFamily } from "../../studio/Captions";
import { Air, Burst, Particles3D } from "../../studio/Particles3D";
import { FxClip } from "../../studio/FxClip";
import { useTick } from "../../studio/tick";
import { Plate } from "../../studio/Plate";
import film from "./film.json";
import cam from "./camera.json";

/** "What If Shadows Could Fight?" version 2. Pictures: Blender (studio/blender/shadow). Sparks and dust: Three.js on the exported camera. Sound: one mix built from stems by studio/editor/mix.py. */
type Shot = { k: string; f: number; d: number; set: string; look: string; hit: number[] };
type Film = { total: number; shots: Shot[]; lines: CapLine[]; fx: { s: string; f: number; k: string; p?: [number, number, number] }[] };
const F = film as unknown as Film;
export const SHADOW2_FRAMES = F.total;
const KIND: Record<string, Burst["kind"]> = { snap: "snap", slam: "slam", catch: "catch", suck: "suck", rise: "rise", touch: "touch", lamp: "lamp", roar: "rise", hug: "touch" };
const BURSTS: Burst[] = F.fx.filter((e) => e.p && KIND[e.k]).map((e) => ({ f: e.f, p: e.p as [number, number, number], kind: KIND[e.k] }));
const cl = (x: number) => Math.max(0, Math.min(1, x));
const shotAt = (f: number) => [...F.shots].reverse().find((q) => q.f <= f) ?? F.shots[0];
const at = (k: string) => (F.shots.find((q) => q.k === k) as Shot).f;
/** captions never move: every shot is framed to keep that band free. One-word shouts end with their shot */
const CUTS = F.shots.map((q) => q.f);
/** shots that show the countdown */
const COUNT = ["clock", "rule", "gone", "left", "right", "down", "bell"];

export const Shadow2Short: React.FC<{ sound?: boolean; captions?: boolean; fps?: number; plate?: "frames" | "video" | "media" }> = ({ sound = true, captions = true, plate }) => {
  const f = useTick();
  const s = shotAt(f), night = s.look === "night" || s.look === "lamp", fire = s.set === "gate";
  const air: Air = fire ? "embers" : night ? "motes" : "dust";
  // sixty seconds until noon, run fast: one smooth count from 60 to NOON on the bell, no jumps
  const ring = at("bell") + 22, left = !COUNT.includes(s.k) ? -1 : f >= ring ? 0 : Math.max(1, Math.ceil(60 * (1 - cl((f - at("clock") - 6) / (ring - at("clock") - 6)))));
  const cd = left < 0 ? 0 : (s.k === "clock" ? cl((f - s.f - 3) / 6) : 1) * (s.k === "bell" ? 1 - cl((f - ring - 24) / 6) : 1), low = left <= 10 && left > 0;
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0814" }}>
      <Plate kind={plate} src="life/shadow2.mp4" />
      <Particles3D cam={cam as number[][]} air={air} bursts={BURSTS} />
      {/* bursts made in EffectCraft: studio/effectcraft/shadow2-bursts.jsx; they end with their shot */}
      <FxClip src="life/sh2-Rip.webm" at={at("rip") + 4} ticks={22} p={[-0.6, 0.05, 0.35]} cam={cam as number[][]} />
      <FxClip src="life/sh2-Catch.webm" at={at("caught")} ticks={42} p={[0.05, -0.15, 1.0]} cam={cam as number[][]} />
      <FxClip src="life/sh2-Catch.webm" at={at("punch") + 1} ticks={at("flung") - at("punch") - 1} p={[1.1, 2.4, 2.0]} cam={cam as number[][]} />
      <AbsoluteFill style={{ background: `radial-gradient(120% 78% at 50% 48%, rgba(0,0,0,0) 58%, rgba(8,4,20,${night || fire ? 0.5 : 0.3}) 100%)` }} />
      {cd > 0 && (
        <div style={{ position: "absolute", top: 210, left: 0, width: 1040, textAlign: "center", fontFamily, fontSize: 150, color: left === 0 ? "#ffe14a" : low ? "#ff5648" : "#fffaf0", WebkitTextStroke: "24px #17121f", paintOrder: "stroke fill", opacity: cd, transform: `scale(${0.9 + 0.1 * cd + (low ? 0.05 * Math.abs(Math.sin(f / 3)) : 0)})` }}>{left === 0 ? "NOON" : left === 60 ? "1:00" : `0:${String(left).padStart(2, "0")}`}</div>
      )}
      {captions && <Captions lines={F.lines} cuts={CUTS} />}
      {sound && <Audio src={staticFile("audio/shadow2-mix.wav")} />}
    </AbsoluteFill>
  );
};
