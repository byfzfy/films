import React from "react";
import { AbsoluteFill, getStaticFiles, interpolate } from "remotion";
import { StickData, StickFilm, StickProps } from "../../stick/StickFilm";
import { CapLine, Captions, chunksOf, fontFamily } from "../../studio/Captions";
import { useTick } from "../../studio/tick";
import film from "./film.json";

/** You Lost Your 100-Day Streak. Now What? Pictures: studio/blender/auto12242.
 *  The 100, the red 0 and every DAY number are real golden letters inside the 3D places (shots.py: count, day). They are never written a second time here. */
const D = film as unknown as StickData;
const at = (k: string) => { const s = D.shots.find((q) => q.k === k); if (!s) throw new Error(`auto12242: scene ${k} is missing in film.json`); return s.f; };
const line = (id: string): CapLine => { const l = D.lines.find((q) => q.id === id); if (!l) throw new Error(`auto12242: line ${id} is missing in film.json`); return l; };
/** these two begin after a pause: their first word fades in three ticks sooner, so it can be read at the moment the voice begins and not just after it */
const early = (l: CapLine): CapLine => ({ ...l, words: l.words.map(([w, s], i): [string, number] => [w, i ? s : s - 0.1]) });
/** a caption stays 8 ticks after its line. "you lost it" ends with its last word, a moment after the cut, so that it does not stand on Day 1 */
const S1 = line("s1"), NARRATOR: CapLine[] = [{ ...S1, n: Math.min(S1.n, at("d1run") + 7 - 8 - S1.f) }, early(line("s3")), line("s4")], WHISPER = chunksOf([early(line("s2"))]);
const KEYS: Record<string, string[]> = { s1: ["hundred", "lost"], s3: ["over"], s4: ["didn't"] };
/** The opening speaks low in the picture. The last line stands in the free sky: "your streak started over" right above the golden DAY 1, "you didn't" over his head, never over his running feet. */
const LOW = 1370, SKY = 312, capY = (f: number) => (f >= Math.min(at("day1"), line("s3").f - 6) ? SKY : LOW);
const cl = (x: number) => Math.max(0, Math.min(1, x));

/** the shadow's only sentence: violet, a little smaller, on the empty wall over its head. It comes softly and does not pop, because it is a whisper */
const Whisper: React.FC = () => {
  const f = useTick(), c = WHISPER.find((q) => f >= q.a - 1 && f < q.b - 1); if (!c) return null;
  const fs = 98, u = cl((f - c.a + 1) / 5), out = cl((c.b - 1 - f) / 3);
  return (
    <div style={{ position: "absolute", left: 90, width: 860, top: 250 - fs * 0.6, textAlign: "center", fontFamily, fontSize: fs, lineHeight: 1.1, whiteSpace: "nowrap", opacity: Math.min(u * 1.6, 1, 0.3 + out), transform: `translateY(${(1 - u) * 14}px)` }}>
      {c.w.map(([w, s], i) => <span key={i} style={{ display: "inline-block", margin: `0 ${fs * 0.1}px`, color: "#cbaaff", opacity: 0.45 + 0.55 * cl((f - s + 2) / 3), WebkitTextStroke: `${fs * 0.17}px #17121f`, paintOrder: "stroke fill", filter: "drop-shadow(0 6px 0 rgba(12,8,20,.55))" }}>{w.replace(/[.,]$/, "").toUpperCase()}</span>)}
    </div>
  );
};

/** the jump back in time in plain words, over the golden DAY 1 and over the first look at the hill */
const Ago: React.FC = () => {
  const f = useTick(), a = at("d1run") + 6, b = at("d1far") + 34; if (f < a || f >= b) return null;
  return <div style={{ position: "absolute", left: 60, width: 920, top: 184, textAlign: "center", fontFamily, fontSize: 92, lineHeight: 1.1, whiteSpace: "nowrap", color: "#fffaf0", opacity: Math.min(cl((f - a + 1) / 4), cl((b - f) / 5)), WebkitTextStroke: "16px #17121f", paintOrder: "stroke fill", filter: "drop-shadow(0 6px 0 rgba(12,8,20,.55))" }}>100 DAYS AGO</div>;
};

/** The only effect on top of the pictures: from the lifted head on the edges of the picture close in slowly, like a held breath. On the drop they are open again at once and a little gold stays at the rim for a third of a second. No flash. */
const Breath: React.FC = () => {
  const f = useTick(), drop = at("drop"), clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
  const dark = f < drop ? interpolate(f, [at("breath"), at("drop1"), drop], [0, 0.3, 0.6], clamp) : 0, gold = f >= drop ? 0.34 * Math.exp(-(f - drop) / 4.5) : 0;
  return <>
    {dark > 0 && <AbsoluteFill style={{ opacity: dark, background: "radial-gradient(95% 62% at 50% 50%, rgba(5,4,14,0) 48%, rgba(5,4,14,.92) 100%)" }} />}
    {gold > 0.01 && <AbsoluteFill style={{ opacity: gold, mixBlendMode: "screen", background: "radial-gradient(105% 70% at 50% 56%, rgba(255,170,50,0) 52%, rgba(255,170,50,1) 100%)" }} />}
  </>;
};

export const AUTO12242_FRAMES = D.total;
export const Auto12242Short: React.FC<StickProps> = ({ sound = true, captions = true, plate, ...p }) => {
  // Before the first render there is no video and no mix yet: then the text is shown on a dark ground, so that it can be checked. A render always names its plate and is not touched by this.
  const have = React.useMemo(() => new Set(plate ? [] : getStaticFiles().map((q) => q.name.replace(/\\/g, "/"))), [plate]), bare = !plate && !have.has("life/auto12242.mp4"), mix = !!plate || have.has("audio/auto12242-mix.wav");
  const cuts = React.useMemo(() => D.shots.map((s) => s.f), []);
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0814" }}>
      {bare ? <AbsoluteFill style={{ backgroundColor: "#2b3360" }} /> : <StickFilm film={D} name="auto12242" {...p} plate={plate} captions={false} sound={sound && mix} />}
      <Breath />
      {captions && <div style={{ position: "absolute", left: 0, top: 0, width: 1040, height: 1920 }}><Captions lines={NARRATOR} y={capY} size={104} cuts={cuts} keys={KEYS} /><Whisper /><Ago /></div>}
    </AbsoluteFill>
  );
};
