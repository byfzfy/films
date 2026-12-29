import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { Audio } from "@remotion/media";
import { CapLine, chunksOf, fontFamily } from "../../studio/Captions";
import { Air, Particles3D } from "../../studio/Particles3D";
import { useTick } from "../../studio/tick";
import { Plate } from "../../studio/Plate";
import film from "./film.json";
import cam from "./camera.json";

/** "What If You Fell Up One Second Longer Every Day?" Long video, 1920x1080. Pictures: Blender (studio/blender/fallup). Sound: studio/editor/mix.py. */
type Shot = { k: string; f: number; d: number; set: string; look: string; hit: number[] };
type Film = { total: number; shots: Shot[]; lines: CapLine[] };
const F = film as unknown as Film;
export const FALLUP_FRAMES = F.total;
const cl = (x: number) => Math.max(0, Math.min(1, x));
const shotAt = (f: number) => [...F.shots].reverse().find((q) => q.f <= f) ?? F.shots[0];
const bare = (w: string) => w.toLowerCase().replace(/[^a-z0-9'-]/g, "");
/** one or two words per line in yellow: the ones the story turns on */
const KEYS: Record<string, string[]> = {
  c1: ["sky", "slipping"], a1: ["one", "floor"], a2: ["ceiling"], a3b: ["up"], a4: ["mara"], b1: ["two", "three"], b2: ["sixteen", "sixty-four", "hundred"], b3: ["inside"],
  d1: ["late"], d2: ["nine", "opening"], d4b: ["inside"], e1a: ["red", "rope"], e1b: ["boiler"], e2: ["scared"], f1: ["soup", "bored"], g1: ["cracks", "stars"], g1b: ["shorter"], f2a: ["gloves"], f2c: ["june"],
  g2c: ["laundry"], g2d: ["alone"], h1: ["sixty", "knot"], h2: ["don't", "sky"], h3: ["snaps"], h4: ["slips"], h5: ["boilers"], i1: ["climb"], i2: ["no", "knot"], i3a: ["mara"], i3c: ["every"], j1b: ["scared"], j2: ["her"],
};
/** a person's own colour when somebody other than the storyteller speaks */
const WHO: Record<string, string> = { a3a: "#d8b8ff", a3c: "#d8b8ff", d4b: "#d8b8ff", e1b: "#d8b8ff", f2b: "#d8b8ff", g2c: "#d8b8ff", i3b: "#d8b8ff", i4a: "#d8b8ff", j1b: "#d8b8ff", a3b: "#a8dcff", g2a: "#a8dcff", j1a: "#a8dcff" };

/** wide captions: up to five words at the bottom, calm, so the picture stays the main thing */
const Subs: React.FC<{ t: number }> = ({ t }) => {
  const C = React.useMemo(() => F.lines.flatMap((l) => chunksOf([l], 5, 30).map((c) => ({ ...c, id: l.id }))), []);
  const c = C.find((q) => t >= q.a - 1 && t < q.b - 1);
  if (!c) return null;
  const u = cl((t - c.a + 1) / 4), out = cl((c.b - 1 - t) / 2), base = WHO[c.id] ?? "#fffaf0", fs = 70;
  return (
    <div style={{ position: "absolute", left: 0, width: "100%", top: 900, textAlign: "center", fontFamily, fontSize: fs, lineHeight: 1.1, whiteSpace: "nowrap", opacity: Math.min(u * 2, 0.4 + out), transform: `scale(${0.94 + 0.06 * (1 - (1 - u) ** 3)})` }}>
      {c.w.map(([w, s], i) => {
        const k = cl((t - s + 2) / 3) * (i + 1 >= c.w.length || t < c.w[i + 1][1] - 1 ? 1 : 0);
        return <span key={i} style={{ display: "inline-block", margin: `0 ${fs * 0.11}px`, color: (KEYS[c.id] ?? []).includes(bare(w)) ? "#ffe14a" : base, WebkitTextStroke: `${fs * 0.17}px #17121f`, paintOrder: "stroke fill", transform: `translateY(${-3 * k}px)`, filter: "drop-shadow(0 5px 0 rgba(12,8,20,.5))" }}>{w.replace(/[.,]$/, "").toUpperCase()}</span>;
      })}
    </div>
  );
};

/** check: a public image used instead of the plate, or "none" for a transparent overlay */
export const FallupFilm: React.FC<{ sound?: boolean; captions?: boolean; fps?: number; plate?: "frames" | "video" | "media"; check?: string }> = ({ sound = true, captions = true, plate, check }) => {
  const t = useTick(), s = shotAt(t), air: Air = s.set === "in" ? "dust" : "none";
  return (
    <AbsoluteFill style={{ backgroundColor: check === "none" ? undefined : "#07060e" }}>
      {check === "none" ? null : check ? <Img src={staticFile(check)} style={{ position: "absolute", inset: 0, width: "100%", height: "100%" }} /> : <Plate kind={plate} src="life/fallup.mp4" />}
      {check === "none" ? null : <Particles3D cam={cam as number[][]} air={air} bursts={[]} />}
      <AbsoluteFill style={{ background: "radial-gradient(95% 95% at 50% 46%, rgba(0,0,0,0) 62%, rgba(6,4,18,.38) 100%)" }} />
      {captions && <Subs t={t} />}
      {sound && <Audio src={staticFile("audio/fallup-mix.wav")} />}
    </AbsoluteFill>
  );
};
