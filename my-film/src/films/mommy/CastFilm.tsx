import React from "react";
import { AbsoluteFill, staticFile, useVideoConfig } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/google-fonts/Baloo2";
import { chunksOf, CapLine } from "../../studio/Captions";
import { useTick } from "../../studio/tick";
import { Plate } from "../../studio/Plate";

/** Mommy Shorts: Blender pictures, captions in the speaker's own colour, the mixed sound. Every episode uses this one component. */
const { fontFamily } = loadFont("normal", { weights: ["800"], subsets: ["latin"] });
export type CastData = { total: number; shots: { k: string; f: number; d: number }[]; lines: (CapLine & { who: string })[] };
const INK: Record<string, string> = { tater: "#ffd45e", mommy: "#ffc2dc", crumb: "#a8f0cf" };
const cl = (x: number) => Math.max(0, Math.min(1, x));

const CastCaptions: React.FC<{ film: CastData; low: Record<string, number>; big: string[] }> = ({ film, low, big }) => {
  const f = useTick(), { width, height } = useVideoConfig(), wide = width > height;   // a long video is 1920x1080: its captions stand low in the middle
  const l = film.lines.find((q, i) => f >= q.f - 1 && f < Math.min(q.f + q.n + 7, (film.lines[i + 1]?.f ?? 1e9) - 1));
  if (!l) return null;
  const C = chunksOf([l], 4, 19), c = C.find((q) => f >= q.a - 1 && f < q.b - 1);
  if (!c) return null;
  // a caption never hangs over into a picture that no longer belongs to it
  const last = c.w[c.w.length - 1][1], cut = film.shots.find((q) => q.f > last + 4 && q.f < c.b)?.f;
  if (cut !== undefined && f >= cut) return null;
  const u = cl((f - c.a + 1) / 4), t = u - 1, loud = big.includes(l.id), pop = 0.9 + 0.1 * (t * t * (2.7 * t + 1.7) + 1), out = cl((c.b - 1 - f) / 2);
  const n = c.w.reduce((q, [w]) => q + w.length + 1, 0), fs = Math.min(wide ? (loud ? 120 : 78) : loud ? 150 : 96, (wide ? 2600 : 1500) / Math.max(n, 9)), shot = [...film.shots].reverse().find((s) => s.f <= f);
  return (
    <div style={{ position: "absolute", left: wide ? 160 : 80, width: wide ? 1600 : 870, top: (shot && low[shot.k]) || (wide ? 900 : 1330), textAlign: "center", fontFamily, fontWeight: 800, fontSize: fs, lineHeight: 1.08, transform: `scale(${pop})`, opacity: Math.min(u * 2, 0.4 + out), whiteSpace: "nowrap" }}>
      {c.w.map(([w, s], i) => {
        const k = f >= s - 1 ? cl((f - s + 2) / 3) : 0;
        return <span key={i} style={{ display: "inline-block", margin: `0 ${fs * 0.12}px`, color: INK[l.who] ?? "#fffaf0", opacity: 0.55 + 0.45 * k, WebkitTextStroke: `${fs * 0.17}px #1a1220`, paintOrder: "stroke fill", transform: `translateY(${-5 * k}px)`, filter: "drop-shadow(0 5px 0 rgba(12,8,20,.5))" }}>{w}</span>;
      })}
    </div>
  );
};

export const CastFilm: React.FC<{ film: CastData; name: string; low?: Record<string, number>; big?: string[]; sound?: boolean; captions?: boolean; plate?: "frames" | "video" | "media" }> = ({ film, name, low = {}, big = [], sound = true, captions = true, plate }) => (
  <AbsoluteFill style={{ backgroundColor: "#0b0814" }}>
    <Plate kind={plate} src={`life/${name}.mp4`} />
    <AbsoluteFill style={{ background: "radial-gradient(120% 80% at 50% 46%, rgba(0,0,0,0) 62%, rgba(8,4,20,.32) 100%)" }} />
    {captions && <CastCaptions film={film} low={low} big={big} />}
    {sound && <Audio src={staticFile(`audio/${name}-mix.wav`)} />}
  </AbsoluteFill>
);
