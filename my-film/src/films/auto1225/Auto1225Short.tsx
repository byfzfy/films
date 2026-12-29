import React from "react";
import { AbsoluteFill, getStaticFiles, interpolate, staticFile } from "remotion";
import { Audio } from "@remotion/media";
import { Captions, CapLine } from "../../studio/Captions";
import { Plate } from "../../studio/Plate";
import { useTick } from "../../studio/tick";
import film from "./film.json";

/** "The Water Climbs When You Climb". Pictures: Blender (studio/blender/auto1225); water, foam and drops are drawn there.
 *  Here: captions, a soft vignette and edges that close in while the water is high. No labels, no title, no music (PLAN.md). Sound: studio/editor/mix.py. */
type Shot = { k: string; f: number; d: number };
type Film = { total: number; shots: Shot[]; lines: CapLine[] };
const F = film as unknown as Film;
export const AUTO1225_FRAMES = F.total;
const at = (k: string) => { const s = F.shots.find((q) => q.k === k); if (!s) throw new Error(`auto1225: scene ${k} is missing in film.json`); return s.f; };
const shotAt = (f: number) => [...F.shots].reverse().find((q) => q.f <= f) ?? F.shots[0];
const CUTS = F.shots.map((q) => q.f);

/** the pieces one reads in one look, as numbers of words. A piece may have 15 letters at most, or the shared captions split it again */
const PIECES: Record<string, number[]> = {
  s1: [2, 2, 2, 2], s2: [2, 1, 2, 3, 3], s3: [3, 2, 2, 2], s4: [3, 3], s5: [2, 2, 2], s6: [2, 2, 1, 3, 1], s7: [3, 3, 2], s8: [3, 3, 1],
  s9: [3, 2, 1, 2, 2], s10: [2, 2, 3], s11: [3, 3, 2, 2], s12: [3, 1, 3], s13: [2, 1, 2, 2, 2, 1],
};
/** one or two key words per line, yellow. DOWN is yellow every time (s4, s5, s10, s12): it is the answer, standing there from the first third */
const KEYS: Record<string, string[]> = {
  s1: ["step", "water"], s2: ["trapped", "shut"], s3: ["bell"], s4: ["down"], s5: ["down"], s6: ["leaving", "faster"], s7: ["chest"], s8: ["shoulders"],
  s9: ["reaching", "pointing"], s10: ["down"], s11: ["bell", "turn"], s12: ["down", "water"], s13: ["help", "how"],
};
/** after the end of a sentence its words leave 20 ticks after the last one began, so that a pause is a pause and the picture is free */
const HOLD = 20;
const LINES: CapLine[] = F.lines.flatMap((l, li) => {
  const sizes = PIECES[l.id], next = F.lines[li + 1];
  if (!sizes || sizes.reduce((a, b) => a + b, 0) !== l.words.length) throw new Error(`auto1225: line ${l.id} has ${l.words.length} words now, change its pieces`);
  // a word spoken up to 4 ticks after a cut appears on the cut. The marks of speech are only for the reader of the script
  const W = l.words.map(([w, s]): [string, number] => { const f = l.f + Math.round(s * 30), c = CUTS.find((q) => f > q && f <= q + 4); return [w.replace(/"/g, ""), c === undefined ? s : (c - l.f) / 30]; });
  let i = 0;
  return sizes.map((n): CapLine => {
    const words = W.slice(i, i + n), then = W[i + n], last = words[n - 1]; i += n;
    const start = Math.round(last[1] * 30), stop = /[.!?]$/.test(last[0]);
    const end = then ? Math.min(Math.round(then[1] * 30), stop ? start + HOLD : 1e9) : Math.min(l.n + 8, next ? next.f - l.f - 2 : 1e9);
    return { ...l, words, n: end - 8 };   // the shared captions add 8 ticks again
  });
});
/** Usually on the water under the figures. In the free wall or sky where the feet (slip) or the little brother (choose) are down there */
const LOW = 1436, TOP = 236, HIGH = ["slip", "choose", "turnaway"];
const capY = (f: number) => (HIGH.includes(shotAt(f).k) ? TOP : LOW);

/** The only effect: a held breath. The edges close in with every step the water climbs on him and open again as soon as he points out the way */
const Breath: React.FC = () => {
  const f = useTick(), a = interpolate(f, [at("steptwo"), at("chest") + 12, at("last"), at("neck") + 10, at("back"), at("point"), at("know") + 20], [0, 0.3, 0.3, 0.62, 0.5, 0.3, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return a > 0.005 ? <AbsoluteFill style={{ opacity: a, background: "radial-gradient(95% 64% at 50% 44%, rgba(4,12,30,0) 44%, rgba(4,12,30,.4) 74%, rgba(4,12,30,.95) 100%)" }} /> : null;
};

export const Auto1225Short: React.FC<{ sound?: boolean; captions?: boolean; fps?: number; plate?: "frames" | "video" | "media" }> = ({ sound = true, captions = true, plate }) => {
  // Before the first render there is no video and no mix yet: then the text stands on a plain ground. A render always names its plate and is not touched by this.
  const have = React.useMemo(() => new Set(plate ? [] : getStaticFiles().map((q) => q.name.replace(/\\/g, "/"))), [plate]);
  const bare = !plate && !have.has("life/auto1225.mp4"), mix = !!plate || have.has("audio/auto1225-mix.wav");
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0814" }}>
      {bare ? <AbsoluteFill style={{ backgroundColor: "#8a6a5e" }} /> : <Plate kind={plate} src="life/auto1225.mp4" />}
      <AbsoluteFill style={{ background: "radial-gradient(120% 78% at 50% 48%, rgba(0,0,0,0) 60%, rgba(8,4,20,.3) 100%)" }} />
      <Breath />
      {captions && <Captions lines={LINES} y={capY} cuts={CUTS} keys={KEYS} />}
      {sound && mix && <Audio src={staticFile("audio/auto1225-mix.wav")} />}
    </AbsoluteFill>
  );
};
