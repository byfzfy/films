import React from "react";
import { AbsoluteFill, getStaticFiles, interpolate } from "remotion";
import { StickData, StickFilm, StickProps } from "../../stick/StickFilm";
import { CapLine, fontFamily } from "../../studio/Captions";
import { useTick } from "../../studio/tick";
import film from "./film.json";
/** Your Best Friend Just Cut Your Rope. Pictures: studio/blender/friend2.
 *  29 spoken words, nothing else is written: no names, no labels. Nothing here may point at the light in the fog, the hook, the snow or the crack before the landing. */
const D = film as unknown as StickData;
const at = (k: string) => { const s = D.shots.find((q) => q.k === k); if (!s) throw new Error(`friend2: scene ${k} is missing in film.json`); return s.f; };
const line = (id: string): CapLine => { const l = D.lines.find((q) => q.id === id); if (!l) throw new Error(`friend2: line ${id} is missing in film.json`); return l; };

const CREAM = "#fffaf0", YEL = "#ffe14a", RED = "#ff7a68";
/** One piece of text = what one reads in one look. n words; y = its middle; x = its middle; from/to = other first or last tick than the voice gives; stack = one word under the other */
type Piece = { n: number; y: number; x?: number; size?: number; from?: number; to?: number; stack?: boolean };
type Cap = { a: number; b: number; x: number; y: number; size: number; col: string; stack: boolean; w: { t: string; f: number; key: boolean }[] };
const caps = (id: string, keys: string[], pieces: Piece[], col = CREAM): Cap[] => {
  const l = line(id), W = l.words.map(([t, s]) => ({ t: t.replace(/[.,]$/, "").toUpperCase(), f: l.f + Math.round(s * 30), key: keys.includes(t.toLowerCase().replace(/[^a-z']/g, "")) }));
  if (pieces.reduce((a, p) => a + p.n, 0) !== W.length) throw new Error(`friend2: line ${id} has ${W.length} words now, change its pieces`);
  let i = 0;
  return pieces.map((p, j) => { const w = W.slice(i, i + p.n), next = W[i + p.n], q = pieces[j + 1]; i += p.n; return { a: p.from ?? w[0].f, b: Math.min(q?.from ?? next?.f ?? 1e9, p.to ?? l.f + l.n), x: p.x ?? 505, y: p.y, size: p.size ?? 104, col, stack: !!p.stack, w }; });
};
/** Every line stands in the free part of its own picture: never on a face, a hand, the blade, Gold or the light, never in the lowest 22 % or the right 12 %.
 *  y 1080 = the empty wall between the blade and Gold; it is free in open, he AND snap, so the words do not jump at the cut from he to snap. */
const WALL = 1080;
const CAPS: Cap[] = [
  ...caps("s1", ["cut"], [{ n: 3, y: WALL, from: 0, size: 122 }, { n: 2, y: WALL, size: 150 }, { n: 2, y: WALL, size: 134, to: line("s1").f + 58 }]),            // there from picture 0, without a pop
  ...caps("s2", [], [{ n: 2, y: 515, x: 800, size: 146, stack: true, to: at("wide") + 42 }], RED),                                         // Red screams: his colour, in the sky over his head
  ...caps("s3", ["look"], [{ n: 3, y: WALL, size: 122 }, { n: 3, y: WALL, size: 122, to: at("snap") + 1 }]),                                                 // gone with the cut: the picture after it belongs to the blade alone
  ...caps("s4", ["word"], [{ n: 2, y: 400, x: 735, size: 112 }, { n: 3, y: 400, x: 722, size: 96, to: line("s4").f + 52 }]),                 // right of Blue, who climbs down on the left, over Gold's head
  ...caps("s5", ["light"], [{ n: 3, y: 400, size: 122 }, { n: 2, y: 400, size: 146 }, { n: 4, y: 690, size: 108, from: at("hook"), to: at("hand") }]),  // waits 4 ticks for the cut; then on Blue's chest, so that face, hook and lamp stay free
];
const cl = (x: number) => Math.max(0, Math.min(1, x));

/** same look as the shared captions (src/studio/Captions.tsx), only with place and pieces chosen by hand */
const Words: React.FC = () => {
  const f = useTick(), c = CAPS.find((q) => f >= q.a - 1 && f < q.b - 1); if (!c) return null;
  const u = c.a <= 0 ? 1 : cl((f - c.a + 1) / 4), t = u - 1, pop = 0.86 + 0.14 * (t * t * (2.7 * t + 1.7) + 1), out = cl((c.b - 1 - f) / 2), fs = c.size, rows = c.stack ? c.w.length : 1;
  return (
    <div style={{ position: "absolute", left: c.x - 445, width: 890, top: c.y - fs * 0.55 * rows, textAlign: "center", fontFamily, fontSize: fs, lineHeight: c.stack ? 1 : 1.1, whiteSpace: "nowrap", transform: `scale(${pop})`, opacity: Math.min(u * 2, 0.4 + out) }}>
      {c.w.map((w, i) => {
        const on = f >= w.f - 1 && (i + 1 >= c.w.length || f < c.w[i + 1].f - 1), k = on ? cl((f - w.f + 2) / 3) : 0;
        const s = <span key={i} style={{ display: "inline-block", margin: `0 ${fs * 0.1}px`, color: w.key ? YEL : c.col, WebkitTextStroke: `${fs * 0.17}px #17121f`, paintOrder: "stroke fill", transform: `translateY(${-6 * k}px) scale(${1 + 0.07 * k})`, filter: "drop-shadow(0 6px 0 rgba(12,8,20,.55))" }}>{w.t}</span>;
        return c.stack ? <div key={i}>{s}</div> : s;
      })}
    </div>
  );
};

/** Only two effects on top of the pictures, both at the rim. Snow, dust, splinters and the lamp are real things in the 3D pictures.
 *  1 Held breath: from "He won't even look" the picture closes in on rope and Gold, and is open again at once when the last strand bursts on the drop. Its middle lies low, so that the light in the fog is not hidden.
 *  2 The click of the lamp on the empty hook: a little warmth from below (the night above stays blue), gone before the last picture, because that one has to be as cold as the first. No flash. */
const Rim: React.FC = () => {
  const f = useTick(), c = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const, he = at("he"), drop = at("snap") + 34, click = at("hook") + 17;
  const dark = f < drop ? interpolate(f, [he, drop], [0, 0.62], c) : 0.62 * Math.exp(-(f - drop) / 2), warm = interpolate(f, [click - 1, click + 6, at("hand"), D.total - 20], [0, 0.26, 0.16, 0], c);
  return <>
    {dark > 0.01 && f > he && <AbsoluteFill style={{ opacity: dark, background: "radial-gradient(92% 70% at 50% 56%, rgba(5,4,14,0) 44%, rgba(5,4,14,.12) 58%, rgba(5,4,14,.45) 78%, rgba(5,4,14,.92) 100%)" }} />}
    {warm > 0.01 && <AbsoluteFill style={{ opacity: warm, mixBlendMode: "screen", background: "radial-gradient(115% 80% at 50% 22%, rgba(255,150,60,0) 52%, rgba(255,150,60,1) 100%)" }} />}
  </>;
};

export const FRIEND2_FRAMES = D.total;
export const Friend2Short: React.FC<StickProps> = ({ sound = true, captions = true, plate, ...p }) => {
  // Before the first render there is no video and no mix yet: then the text is shown on a plain ground, so that it can be checked. A render always names its plate and is not touched by this.
  const have = React.useMemo(() => new Set(plate ? [] : getStaticFiles().map((q) => q.name.replace(/\\/g, "/"))), [plate]), bare = !plate && !have.has("life/friend2.mp4"), mix = !!plate || have.has("audio/friend2-mix.wav");
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0814" }}>
      {bare ? <AbsoluteFill style={{ backgroundColor: "#2b3360" }} /> : <StickFilm film={D} name="friend2" {...p} plate={plate} captions={false} sound={sound && mix} />}
      <Rim />
      {captions && <Words />}
    </AbsoluteFill>
  );
};
