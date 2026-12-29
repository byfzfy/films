import React from "react";
import { AbsoluteFill, staticFile } from "remotion";
import { Audio } from "@remotion/media";
import { CapLine, Captions } from "../../studio/Captions";
import { Plate } from "../../studio/Plate";
import { useTick } from "../../studio/tick";
import film from "./film.json";

/** In This Town, Every Promise Turns Into A Rock. Pictures: studio/blender/promiserock. The words stand on the legs, never on a face and never on a rock that has writing. */
type D = { total: number; shots: { k: string; f: number; d: number }[]; lines: CapLine[] };
const F = film as unknown as D;
export const PROMISEROCK_FRAMES = F.total;
const KEYS: Record<string, string[]> = { s1: ["promise", "rock"], s2: ["keep"], s3: ["march"], s4: ["wheelbarrow"], s5: ["break", "dust"], s6: ["monday"], s7: ["fridge"], s8: ["late", "always"], s9: ["last", "grandmas"], s10: ["break"], s11: ["this"], s12: ["hammer"], s13: ["written"], s14: ["born"], s15: ["always"], s16: ["carry"], s17: ["pushed"], s18: ["always", "ow"] };
const at = (k: string) => F.shots.find((q) => q.k === k)?.f ?? -1;
/** the shared Captions keep the last word 8 ticks longer; when the next sentence comes sooner, that word hid its beginning ("The mayor does" was missing). So every line ends before the next one starts */
const LINES = F.lines.map((l, i) => ({ ...l, n: Math.min(l.n, (F.lines[i + 1]?.f ?? 1e9) - l.f - 8) }));
const SPOKEN = LINES.filter((l) => l.id !== "s15"), CUTS = F.shots.map((s) => s.f);
/** no word hangs over into a picture it does not belong to, and the rock says its own sentence (s15) */
const Words: React.FC = () => {
  const f = useTick(), cut = Math.max(...F.shots.filter((s) => s.f <= f).map((s) => s.f)), said = F.lines.flatMap((l) => l.words.map(([, s]) => l.f + s * 30));
  const last = Math.max(-1, ...said.filter((s) => s <= f));
  if (last < cut - 5 || (f >= at("words") && f < at("sees"))) return null;
  return <Captions lines={SPOKEN} size={122} y={(q) => (q >= at("help") ? 1290 : 1375)} keys={KEYS} cuts={CUTS} />;
};
export const PromiserockShort: React.FC<{ sound?: boolean; captions?: boolean; fps?: number; plate?: "frames" | "video" | "media"; src?: string }> = ({ sound = true, captions = true, plate, src = "life/promiserock.mp4" }) => (
  <AbsoluteFill style={{ backgroundColor: "#0b0814" }}>
    <Plate kind={plate} src={src} />
    <AbsoluteFill style={{ background: "radial-gradient(120% 80% at 50% 46%, rgba(0,0,0,0) 62%, rgba(8,4,20,.30) 100%)" }} />
    {captions && <Words />}
    {sound && <Audio src={staticFile("audio/promiserock-mix.wav")} />}
  </AbsoluteFill>
);
