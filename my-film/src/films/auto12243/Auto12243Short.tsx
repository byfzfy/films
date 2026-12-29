import React from "react";
import { AbsoluteFill, getStaticFiles, interpolate } from "remotion";
import { StickData, StickFilm, StickProps } from "../../stick/StickFilm";
import { CapLine, chunksOf, fontFamily } from "../../studio/Captions";
import { useTick } from "../../studio/tick";
import film from "./film.json";

/** Everyone Left Him Behind... Except His Rival. Pictures: studio/blender/auto12243.
 *  17 spoken words, nothing else is written: no title, no names, no score (PLAN.md asks for none). Dust, trail and sparks are real things in the 3D pictures. */
const D = film as unknown as StickData;
const at = (k: string) => { const s = D.shots.find((q) => q.k === k); if (!s) throw new Error(`auto12243: scene ${k} is missing in film.json`); return s.f; };
const line = (id: string): CapLine => { const l = D.lines.find((q) => q.id === id); if (!l) throw new Error(`auto12243: line ${id} is missing in film.json`); return l; };
/** a line cut into the pieces one reads in one look, e.g. [3, 3, 1, 3] words. Every piece stands until the next begins */
const pieces = (l: CapLine, sizes: number[]): CapLine[] => {
  if (sizes.reduce((a, b) => a + b, 0) !== l.words.length) throw new Error(`auto12243: line ${l.id} has ${l.words.length} words now, change its pieces`);
  let i = 0;
  return sizes.map((n) => { const w = l.words.slice(i, i + n), next = l.words[i + n]; i += n; return { ...l, words: w, n: next ? Math.round(next[1] * 30) - 8 : l.n }; });
};
/** "your best friend / has to choose / you... / or first place": the pause after "you" stays a pause. 17 letters fit in one row */
const CAPS = chunksOf([...pieces(line("s1"), [3, 3, 1, 3]), line("s2"), line("s3")], 4, 17);   // 4 words, so that "it's just a race" stands whole
const KEYS = new Set(["friend", "choose", "first", "place", "won", "race"]);
/** below the faces and the hands, above the lowest 22 % (1498) */
const Y = 1440, SIZE = 104;
const cl = (x: number) => Math.max(0, Math.min(1, x));

/** same look as the shared captions (src/studio/Captions.tsx), only with the pieces chosen by hand */
const Words: React.FC = () => {
  const f = useTick(), c = CAPS.find((q) => f >= q.a - 1 && f < q.b - 1); if (!c) return null;
  const u = cl((f - c.a + 1) / 4), t = u - 1, pop = 0.86 + 0.14 * (t * t * (2.7 * t + 1.7) + 1), out = cl((c.b - 1 - f) / 2), n = c.w.reduce((q, [w]) => q + w.length + 1, 0), fs = Math.min(SIZE, 1660 / Math.max(n, 9));
  return (
    <div style={{ position: "absolute", left: 70, width: 870, top: Y - fs * 0.6, textAlign: "center", fontFamily, fontSize: fs, lineHeight: 1.1, whiteSpace: "nowrap", transform: `scale(${pop})`, opacity: Math.min(u * 2, 0.4 + out) }}>
      {c.w.map(([w, s], i) => {
        const on = f >= s - 1 && (i + 1 >= c.w.length || f < c.w[i + 1][1] - 1), k = on ? cl((f - s + 2) / 3) : 0;
        return <span key={i} style={{ display: "inline-block", margin: `0 ${fs * 0.1}px`, color: KEYS.has(w.toLowerCase().replace(/[^a-z']/g, "")) ? "#ffe14a" : "#fffaf0", WebkitTextStroke: `${fs * 0.17}px #17121f`, paintOrder: "stroke fill", transform: `translateY(${-6 * k}px) scale(${1 + 0.07 * k})`, filter: "drop-shadow(0 6px 0 rgba(12,8,20,.55))" }}>{w.replace(/[.,]$/, "").toUpperCase()}</span>;
      })}
    </div>
  );
};

/** The only effects on top of the pictures, all at the rim, so that no figure is covered.
 *  Held breath: the edges close in while Purple decides, and once more until the weight hangs on the closed hand.
 *  On the drop they are open at once and a little violet stays for a third of a second. When Gold takes the hand, the same in gold, weaker. No flash. */
const Rim: React.FC = () => {
  const f = useTick(), c = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const, drop = at("turn"), reach = at("reach"), weight = at("catch") + 11, taken = at("offer") + 22;   // the song is quiet from 10.5 s to the drop (15.0 s); the weight comes one beat after the hand closes, the hand is taken two beats into "offer"
  const dark = f < drop ? interpolate(f, [at("back"), at("price"), drop], [0, 0.3, 0.6], c) : f < weight ? interpolate(f, [reach, weight], [0, 0.5], c) : 0;
  const glow = (t: number, a: number) => (f >= t ? a * Math.exp(-(f - t) / 4.5) : 0), violet = glow(drop, 0.42), gold = glow(taken, 0.24);
  return <>
    {dark > 0 && <AbsoluteFill style={{ opacity: dark, background: "radial-gradient(95% 62% at 50% 46%, rgba(5,4,14,0) 40%, rgba(5,4,14,.10) 54%, rgba(5,4,14,.42) 74%, rgba(5,4,14,.92) 100%)" }} />}
    {violet > 0.01 && <AbsoluteFill style={{ opacity: violet, mixBlendMode: "screen", background: "radial-gradient(105% 70% at 50% 52%, rgba(150,80,255,0) 52%, rgba(150,80,255,1) 100%)" }} />}
    {gold > 0.01 && <AbsoluteFill style={{ opacity: gold, mixBlendMode: "screen", background: "radial-gradient(105% 70% at 50% 52%, rgba(255,170,50,0) 52%, rgba(255,170,50,1) 100%)" }} />}
  </>;
};

export const AUTO12243_FRAMES = D.total;
export const Auto12243Short: React.FC<StickProps> = ({ sound = true, captions = true, plate, ...p }) => {
  // Before the first render there is no video and no mix yet: then the text is shown on a plain ground, so that it can be checked. A render always names its plate and is not touched by this.
  const have = React.useMemo(() => new Set(plate ? [] : getStaticFiles().map((q) => q.name.replace(/\\/g, "/"))), [plate]), bare = !plate && !have.has("life/auto12243.mp4"), mix = !!plate || have.has("audio/auto12243-mix.wav");
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0814" }}>
      {bare ? <AbsoluteFill style={{ backgroundColor: "#8a4a5a" }} /> : <StickFilm film={D} name="auto12243" {...p} plate={plate} captions={false} sound={sound && mix} />}
      <Rim />
      {captions && <Words />}
    </AbsoluteFill>
  );
};
