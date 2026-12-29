// Pipeline demo: any character pack + Blender plate + exported camera + beat map + shared VFX.
// Swap `PACK_ID` for an artist-supplied pack and nothing else changes.
import React from "react";
import { AbsoluteFill, Img, Sequence, staticFile, useCurrentFrame, random } from "remotion";
import { Audio } from "@remotion/media";
import { CharacterRig, Key } from "../character/CharacterRig";
import { usePack } from "../character/pack";
import { makeSync, BeatMap } from "../sync";
import { cam2d, makeCamera, CamData } from "../camera3d";
import { Rings, Slash, SpeedLines, Embers } from "../vfx";
import camData from "../../films/gojo-sukuna/camera.json";
import beatmap from "../../films/gojo-sukuna/beatmap.json";

export const DEMO_FRAMES = 192;
const PACK_ID = "test-a";
const PLATE_FRAME = 20; // a held establishing plate from the duel set
const sync = makeSync(beatmap as BeatMap, 24);
const camera = makeCamera(camData as unknown as CamData);
const STAND: [number, number, number] = [0.7, 0.6, 0]; // world point on the street where the character stands

// performance, cued on the music grid (bar = 4 beats)
const B = sync.beatFrame;
const TRACK: Key[] = [
  { at: 0, pose: "idle", expr: "calm", look: [-0.6, 0] },
  { at: B(3), pose: "idle", expr: "neutral", look: [0.8, 0.1] },
  { at: B(4), pose: "guard", expr: "fierce", look: [-1, 0] },
  { at: B(7), pose: "windup", expr: "fierce", look: [-1, 0.2] },
  { at: B(8), pose: "strike", expr: "shout", look: [-1, 0] },
  { at: B(9), pose: "recoil", expr: "shock", look: [0.4, -0.4] },
  { at: B(11), pose: "point", expr: "smile", look: [-1, 0] },
  { at: B(14), pose: "idle", expr: "calm", look: [0, 0] },
];
const STRIKE = B(8);

export const PipelineDemo: React.FC = () => {
  const f = useCurrentFrame();
  const pack = usePack(PACK_ID);
  const p = camera.project(PLATE_FRAME, STAND);
  const h = 1.75 * p.pxPerM * 1.06; // canvas height covers ~1.75 m of character
  const c = cam2d([{ at: 0, zoom: 1, x: 0, y: 0 }, { at: STRIKE - 4, zoom: 1.12, x: 40, y: -60 }, { at: STRIKE + 30, zoom: 1.04, x: 0, y: -20 }, { at: DEMO_FRAMES, zoom: 1.0, x: 0, y: 0 }], f);
  const hit = Math.max(0, 1 - Math.abs(f - STRIKE) / 10) * (f >= STRIKE ? 1 : 0);
  const shake = { x: (random(`sx${f}`) - 0.5) * 30 * hit, y: (random(`sy${f}`) - 0.5) * 30 * hit };
  const impact = f === STRIKE || f === STRIKE + 1;
  const beat = sync.beatPulse(f, 5);
  const plate = staticFile(`duel/env/${String(PLATE_FRAME).padStart(4, "0")}.png`);
  return (
    <AbsoluteFill style={{ background: "#05040a", overflow: "hidden" }}>
      <AbsoluteFill style={{ transform: `translate(${c.x + shake.x}px, ${c.y + shake.y}px) scale(${c.zoom + beat * 0.006})` }}>
        <Img src={plate} style={{ width: 1080, height: 1920, objectFit: "cover", filter: "saturate(0.85) brightness(0.92)" }} />
        {/* contact shadow on the ground under the feet */}
        <div style={{ position: "absolute", left: p.x - h * 0.16, top: p.y - h * 0.012, width: h * 0.32, height: h * 0.03, borderRadius: "50%", background: "radial-gradient(rgba(0,0,0,0.6), rgba(0,0,0,0))" }} />
        {pack && <CharacterRig pack={pack} track={TRACK} height={h} x={p.x} y={p.y} tint="rgba(120,90,200,0.10)" velocity={f >= STRIKE && f < STRIKE + 8 ? -6 : 0} />}
        {f >= STRIKE - 1 && f < STRIKE + 12 && (
          <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, overflow: "visible" }}>
            <Slash p={(f - STRIKE + 1) / 8} cx={p.x - h * 0.22} cy={p.y - h * 0.55} size={h * 0.5} rot={-20} fade={1 - (f - STRIKE) / 12} />
          </svg>
        )}
        <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, overflow: "visible" }}>
          <Rings f={f} at={STRIKE} cx={p.x - h * 0.25} cy={p.y - h * 0.5} color="#9fd2f2" n={3} />
          <Embers f={f} color="#ffb86b" n={18} from={0} />
        </svg>
      </AbsoluteFill>
      {f >= STRIKE && f < STRIKE + 8 && (
        <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}><SpeedLines f={f} cx={p.x} cy={p.y - h * 0.5} color="#fff" opacity={0.7} /></svg>
      )}
      {impact && <AbsoluteFill style={{ background: f === STRIKE ? "#fff" : "#000", mixBlendMode: f === STRIKE ? "screen" : "multiply", opacity: 0.8 }} />}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(0,0,0,0.55) 100%)" }} />
      <div style={{ position: "absolute", top: 70, left: 0, right: 0, textAlign: "center", font: "600 26px monospace", color: "rgba(255,255,255,0.8)", letterSpacing: 2 }}>
        PIPELINE TEST MODEL · NOT A CAST MEMBER
      </div>
      <Sequence layout="none"><Audio src={staticFile("music/montagem_toma_cue.wav")} volume={0.7} /></Sequence>
    </AbsoluteFill>
  );
};
