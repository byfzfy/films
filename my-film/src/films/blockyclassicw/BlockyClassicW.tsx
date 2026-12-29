import React from "react";
import { AbsoluteFill, staticFile } from "remotion";
import { Audio } from "@remotion/media";
import { CapLine, Captions } from "../../studio/Captions";
import { Plate } from "../../studio/Plate";
import film from "./film.json";

/** Wide test of the classic body of the Roblox Style: takes a block film through every step (pictures, sound, captions). Never published. Pictures: studio/blender/blockyclassicw.
 * Wide captions as in src/blocky/Blocky.tsx: the shared captions are made for a picture 1080 wide, so they move 440 to the right and sit at 910. */
const F = film as unknown as { total: number; shots: { f: number }[]; lines: CapLine[] };
const CUTS = F.shots.slice(1).map((s) => s.f), KEYS = { p1: ["under"] };
export const BLOCKYCLASSICW_FRAMES = F.total;
export const BlockyClassicW: React.FC<{ sound?: boolean; captions?: boolean; fps?: number; plate?: "frames" | "video" | "media" }> = ({ sound = true, captions = true, plate }) => (
  <AbsoluteFill style={{ backgroundColor: "#0b0814" }}>
    <Plate kind={plate} src="life/blockyclassicw.mp4" />
    {captions && <div style={{ position: "absolute", inset: 0, transform: "translateX(440px)" }}><Captions lines={F.lines} cuts={CUTS} keys={KEYS} y={910} size={84} /></div>}
    {sound && <Audio src={staticFile("audio/blockyclassicw-mix.wav")} />}
  </AbsoluteFill>
);
