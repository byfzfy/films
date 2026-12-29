import React from "react";
import { AbsoluteFill, staticFile } from "remotion";
import { Audio } from "@remotion/media";
import { Captions, CapLine } from "../../studio/Captions";
import { Burst, Particles3D } from "../../studio/Particles3D";
import { useTick } from "../../studio/tick";
import { Plate } from "../../studio/Plate";
import film from "./film.json";
import cam from "./camera.json";

/** "The Rain Is Erasing Your Dad". Pictures: Blender (studio/blender/auto12232), rain, drops and washed-off colour are drawn there. Here: captions, a soft vignette and warm motes in the living room. Sound: studio/editor/mix.py. */
type Shot = { k: string; f: number; d: number; set: string; look: string };
type Film = { total: number; shots: Shot[]; lines: CapLine[] };
const F = film as unknown as Film;
export const AUTO12232_FRAMES = F.total;
const shotAt = (f: number) => [...F.shots].reverse().find((q) => q.f <= f) ?? F.shots[0];
const CUTS = F.shots.map((q) => q.f);
/** words spoken up to 4 ticks after a cut appear on the cut, and a line's last words leave before the next line, so no caption hangs over into the next scene */
const LINES: CapLine[] = F.lines.map((l, i) => {
  const next = F.lines[i + 1];
  const words = l.words.map(([w, s]): [string, number] => { const f = l.f + Math.round(s * 30), c = CUTS.find((q) => f > q && f <= q + 4); return [w, c === undefined ? s : (c - l.f) / 30]; });
  return { ...l, words, n: next ? Math.min(l.n, next.f - l.f - 10) : l.n };
});
/** the big face in "smile" fills the usual place and his mouth is the story there: captions go above his hair */
const capY = (f: number) => (shotAt(f).k === "smile" ? 290 : 1370);
const NONE: Burst[] = [];

/** one or two key words per line, yellow */
const KEYS: Record<string, string[]> = {
  s1: ["erasing", "dry"], s2: ["small"], s3: ["washes", "back"], s4: ["gone"], s5: ["ten"], s6: ["awning", "erases"], s7: ["closer", "quicker"],
  s8: ["barely"], s9: ["push", "sleeve"], s10: ["back", "smile"], s11: ["climb"], s12: ["wet", "fading"], s13: ["nothing", "one"], s14: ["never", "over"],
};

export const Auto12232Short: React.FC<{ sound?: boolean; captions?: boolean; fps?: number; plate?: "frames" | "video" | "media" }> = ({ sound = true, captions = true, plate }) => {
  const home = shotAt(useTick()).set === "home";
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0814" }}>
      <Plate kind={plate} src="life/auto12232.mp4" />
      <Particles3D cam={cam as number[][]} air={home ? "motes" : "none"} bursts={NONE} />
      <AbsoluteFill style={{ background: `radial-gradient(120% 78% at 50% 48%, rgba(0,0,0,0) 58%, rgba(8,4,20,${home ? 0.4 : 0.32}) 100%)` }} />
      {captions && <Captions lines={LINES} y={capY} cuts={CUTS} keys={KEYS} />}
      {sound && <Audio src={staticFile("audio/auto12232-mix.wav")} />}
    </AbsoluteFill>
  );
};
