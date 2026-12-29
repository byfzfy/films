import React from "react";
import { AbsoluteFill, getStaticFiles, interpolate } from "remotion";
import { StickData, StickFilm, StickProps } from "../../stick/StickFilm";
import { CapLine, fontFamily } from "../../studio/Captions";
import { useTick } from "../../studio/tick";
import film from "./film.json";
/** Everyone Picked Him Last. Until Today. Pictures: studio/blender/auto12252.
 *  30 spoken words, nothing else is written here: PICK 1, CHAMPIONSHIP, the score and the clock are real things inside the 3D court, and PLAN.md asks for no labels. */
const D = film as unknown as StickData;
const at = (k: string) => { const s = D.shots.find((q) => q.k === k); if (!s) throw new Error(`auto12252: scene ${k} is missing in film.json`); return s.f; };
const line = (id: string): CapLine => { const l = D.lines.find((q) => q.id === id); if (!l) throw new Error(`auto12252: line ${id} is missing in film.json`); return l; };

const CREAM = "#fffaf0", YEL = "#ffe14a", VIOLET = "#d3b4ff", GOLD = "#ffb52e";
/** One piece of text = what one reads in one look. n words; y = its middle; x = its middle; to = the last tick (the next piece ends it sooner) */
type Piece = { n: number; y: number; x?: number; size?: number; to?: number };
type Cap = { a: number; b: number; x: number; y: number; size: number; col: string; w: { t: string; f: number; key: boolean }[] };
const caps = (id: string, keys: string[], pieces: Piece[], col = CREAM): Cap[] => {
  const l = line(id), W = l.words.map(([t, s]) => ({ t: t.replace(/[.,]$/, "").toUpperCase(), f: l.f + Math.round(s * 30), key: keys.includes(t.toLowerCase().replace(/[^a-z']/g, "")) }));
  if (pieces.reduce((a, p) => a + p.n, 0) !== W.length) throw new Error(`auto12252: line ${id} has ${W.length} words now, change its pieces`);
  let i = 0;
  return pieces.map((p) => { const w = W.slice(i, i + p.n), next = W[i + p.n]; i += p.n; return { a: w[0].f, b: Math.min(next?.f ?? 1e9, p.to ?? l.f + l.n), x: p.x ?? 505, y: p.y, size: p.size ?? 104, col, w }; });
};
/** Every line stands in the free part of its own picture: never on the ball, a hand, the golden band or the eyes, never in the lowest 22 % or the right 12 %.
 *  Yellow = key word. Violet = Purple speaks; that matters at "Wait", where he is not in the picture. */
const CAPS: Cap[] = [
  ...caps("s1", ["worse", "last"], [{ n: 3, y: 205 }, { n: 2, y: 205 }, { n: 2, y: 205 }, { n: 1, y: 205, size: 124, to: line("s1").f + 70 }]),   // over the heads: low down the ball flies through the words
  ...caps("s2", ["without"], [{ n: 3, y: 330 }, { n: 2, y: 330, to: at("fetch") }]),
  ...caps("s3", [], [{ n: 1, y: 420, size: 140, to: at("pick") }], VIOLET),
  ...caps("s4", ["him"], [{ n: 1, y: 640, x: 370, size: 176, to: at("behind") }], VIOLET),                                                        // between the pointing hand and Gold
  ...caps("s5", ["again"], [{ n: 1, y: 290, size: 164, to: at("catch") - 12 }], VIOLET),                                                           // gone well before the drop
  ...caps("s6", ["anybody", "me"], [{ n: 2, y: 462 }, { n: 2, y: 452, to: at("down") }, { n: 2, y: 790, to: at("down") + 24 }], GOLD),                             // under the score, over the heads. "Why me?" is heard over Purple's face: gold, because Gold asks it, and under his chin, so that brow and eye stay free
  ...caps("s7", ["team"], [{ n: 4, y: 285, size: 98, to: at("team") + 30 }], GOLD),
  ...caps("s8", ["first"], [{ n: 3, y: 190 }, { n: 1, y: 190, size: 130, to: at("know") }], VIOLET),                                                // low down it would hide the band he is talking about
];
const cl = (x: number) => Math.max(0, Math.min(1, x));

/** same look as the shared captions (src/studio/Captions.tsx), only with place and pieces chosen by hand */
const Words: React.FC = () => {
  const f = useTick(), c = CAPS.find((q) => f >= q.a - 1 && f < q.b - 1); if (!c) return null;
  const u = cl((f - c.a + 1) / 4), t = u - 1, pop = 0.86 + 0.14 * (t * t * (2.7 * t + 1.7) + 1), out = cl((c.b - 1 - f) / 2), fs = c.size;
  return (
    <div style={{ position: "absolute", left: c.x - 445, width: 890, top: c.y - fs * 0.55, textAlign: "center", fontFamily, fontSize: fs, lineHeight: 1.1, whiteSpace: "nowrap", transform: `scale(${pop})`, opacity: Math.min(u * 2, 0.4 + out) }}>
      {c.w.map((w, i) => {
        const on = f >= w.f - 1 && (i + 1 >= c.w.length || f < c.w[i + 1].f - 1), k = on ? cl((f - w.f + 2) / 3) : 0;
        return <span key={i} style={{ display: "inline-block", margin: `0 ${fs * 0.1}px`, color: w.key ? YEL : c.col, WebkitTextStroke: `${fs * 0.17}px #17121f`, paintOrder: "stroke fill", transform: `translateY(${-6 * k}px) scale(${1 + 0.07 * k})`, filter: "drop-shadow(0 6px 0 rgba(12,8,20,.55))" }}>{w.t}</span>;
      })}
    </div>
  );
};

/** The only effects on top of the pictures, all at the rim, so that ball and figures stay free. The auras, rings, sparks and puddles are real things in the 3D pictures.
 *  Held breath 1: the missed ball hangs in the air and the crowd is dull; Blue's clap opens the picture again.
 *  Held breath 2: from Purple's two taps to the drop, where it is open at once and a little gold stays for a third of a second. No flash. */
const Rim: React.FC = () => {
  const f = useTick(), c = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const, hang = at("hang"), clap = at("rebound"), taps = at("taps2"), again = at("again"), drop = at("catch");
  const dark = f < clap ? interpolate(f, [hang, hang + 24], [0, 0.5], c) : f < drop ? interpolate(f, [taps, again, drop], [0, 0.3, 0.6], c) : 0, gold = f >= drop ? 0.32 * Math.exp(-(f - drop) / 4.5) : 0;
  return <>
    {dark > 0 && <AbsoluteFill style={{ opacity: dark, background: "radial-gradient(95% 62% at 50% 46%, rgba(5,4,14,0) 40%, rgba(5,4,14,.10) 54%, rgba(5,4,14,.42) 74%, rgba(5,4,14,.92) 100%)" }} />}
    {gold > 0.01 && <AbsoluteFill style={{ opacity: gold, mixBlendMode: "screen", background: "radial-gradient(105% 70% at 50% 52%, rgba(255,170,50,0) 52%, rgba(255,170,50,1) 100%)" }} />}
  </>;
};

export const AUTO12252_FRAMES = D.total;
export const Auto12252Short: React.FC<StickProps> = ({ sound = true, captions = true, plate, ...p }) => {
  // Before the first render there is no video and no mix yet: then the text is shown on a plain ground, so that it can be checked. A render always names its plate and is not touched by this.
  const have = React.useMemo(() => new Set(plate ? [] : getStaticFiles().map((q) => q.name.replace(/\\/g, "/"))), [plate]), bare = !plate && !have.has("life/auto12252.mp4"), mix = !!plate || have.has("audio/auto12252-mix.wav");
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0814" }}>
      {bare ? <AbsoluteFill style={{ backgroundColor: "#2b3360" }} /> : <StickFilm film={D} name="auto12252" {...p} plate={plate} captions={false} sound={sound && mix} />}
      <Rim />
      {captions && <Words />}
    </AbsoluteFill>
  );
};
