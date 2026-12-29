import React from "react";
import { AbsoluteFill, getStaticFiles, interpolate } from "remotion";
import { StickData, StickFilm, StickProps } from "../../stick/StickFilm";
import { CapLine, Captions, chunksOf, fontFamily } from "../../studio/Captions";
import { useTick } from "../../studio/tick";
import film from "./film.json";

/** I Lost My 100-Day Streak. Did I Lose Everything? Long video, 1920x1080. Pictures: studio/blender/everything.
 *  The 100, the red 0, the growing numbers and DAY 1 are real things inside the 3D places. They are never written a second time here, and there are no name labels, no score and no counter (PLAN.md asks for none). */
const D = film as unknown as StickData;
const SHADOW = new Set(["s7", "s14", "s20", "s25", "s32", "s40", "s47", "s49", "s49c", "s49e"]); // script.json: "speaker": "shadow"
const NARRATOR = D.lines.filter((l) => !SHADOW.has(l.id)), WHISPER = chunksOf(D.lines.filter((l) => SHADOW.has(l.id)));
/** the few words that turn yellow (lower case, no punctuation). Quiet lines have none on purpose */
const KEYS: Record<string, string[]> = {
  s1: ["yesterday", "number", "couldn't"], s2: ["hundred", "alarm"], s3: ["trash", "smiling"], s4: ["seven", "months"], s5: ["starting", "lunch"], s6: ["eleven"],
  s8: ["hill"], s8b: ["one", "minute"], s9: ["streetlamp"], s10: ["tomorrow"], s11: ["thousand", "alarm"], s12: ["rule", "seven", "zero"],
  s13: ["two", "four"], s15: ["nine"], s16: ["pretend"], s17: ["lamp", "stop"], s18: ["lamp"], s18b: ["beside"],
  s19: ["free", "seat"], s21: ["laugh"], s22: ["work", "friends", "sleep", "run"], s23: ["walk"], s24: ["fiftyeight", "shoe"], s26: ["stops", "tape"], s27: ["gone", "back"], s28: ["zero"], s29: ["big"], s30: ["free"], s31: ["changed"],
  s33: ["hundred"], s34: ["sun"], s35: ["number"], s36: ["room"], s38: ["big", "bright"], s38b: ["guard"], s39: ["seven"],
  s41: ["nothing"], s42: ["trash"], s43: ["tape"], s44: ["ran"], s45: ["number"], s46: ["last", "time"], s48: ["dark", "sleep"],
  s49b: ["legs"], s49d: ["seat"], s50: ["tomorrow"], s50b: ["see"], s52: ["didn't"],
};
/** Captions stand low in the middle. Checked against pictures of all scenes: higher up they would lie on the man beside the lamp, on the bin and on the shoes.
 *  Four lines go to the top, because what matters stands low there: the umbrella over the shoe, the fallen clock, and the three backs at the end. */
const LOW = 950, TOP = 122, UP = D.lines.filter((l) => ["s25", "s39", "s51", "s52"].includes(l.id));
const capY = (f: number) => (UP.some((l) => f >= l.f - 2 && f <= l.f + l.n + 8) ? TOP : LOW);
const cl = (x: number) => Math.max(0, Math.min(1, x));

/** what the shadow says: violet, a little smaller, comes softly and does not pop, because it is a thought */
const Whisper: React.FC = () => {
  const f = useTick(), c = WHISPER.find((q) => f >= q.a - 1 && f < q.b - 1); if (!c) return null;
  const fs = 78, u = cl((f - c.a + 1) / 5), out = cl((c.b - 1 - f) / 3);
  return (
    <div style={{ position: "absolute", left: 90, width: 860, top: capY(c.a) - fs * 0.6, textAlign: "center", fontFamily, fontSize: fs, lineHeight: 1.1, whiteSpace: "nowrap", opacity: Math.min(u * 1.6, 1, 0.3 + out), transform: `translateY(${(1 - u) * 10}px)` }}>
      {c.w.map(([w, s], i) => <span key={i} style={{ display: "inline-block", margin: `0 ${fs * 0.1}px`, color: "#cbaaff", opacity: 0.5 + 0.5 * cl((f - s + 2) / 3), WebkitTextStroke: `${fs * 0.17}px #17121f`, paintOrder: "stroke fill", filter: "drop-shadow(0 5px 0 rgba(12,8,20,.55))" }}>{w.replace(/[.,]$/, "").toUpperCase()}</span>)}
    </div>
  );
};

/** The only effect on top of the pictures: under the porch the edges close in slowly, like a held breath. When the foot lands they are open again at once and a little gold stays at the rim for a moment. No flash. */
const Breath: React.FC = () => {
  const f = useTick(), [porch, drop, burst] = ["porch", "drop", "burst"].map((k) => D.shots.find((s) => s.k === k)?.f ?? -1);
  if (porch < 0 || drop <= porch || burst <= drop || f < porch || f > burst + 45) return null;
  const dark = f < burst ? interpolate(f, [porch, drop, burst], [0, 0.25, 0.55]) : 0, gold = f >= burst ? 0.3 * Math.exp(-(f - burst) / 6) : 0;
  return <>
    {dark > 0 && <AbsoluteFill style={{ opacity: dark, background: "radial-gradient(72% 80% at 50% 50%, rgba(5,4,14,0) 45%, rgba(5,4,14,.92) 100%)" }} />}
    {gold > 0.01 && <AbsoluteFill style={{ opacity: gold, mixBlendMode: "screen", background: "radial-gradient(80% 85% at 50% 55%, rgba(255,170,50,0) 55%, rgba(255,170,50,1) 100%)" }} />}
  </>;
};

export const EVERYTHING_FRAMES = D.total;
export const EverythingShort: React.FC<StickProps> = ({ sound = true, captions = true, plate, ...p }) => {
  // Before the first render there is no video and no mix: then the text is shown on a dark ground so that it can be checked. A render always names its plate and is not touched by this.
  const have = React.useMemo(() => new Set(plate ? [] : getStaticFiles().map((q) => q.name.replace(/\\/g, "/"))), [plate]), bare = !plate && !have.has("life/everything.mp4"), mix = !!plate || have.has("audio/everything-mix.wav");
  const cuts = React.useMemo(() => D.shots.map((s) => s.f), []);
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0814" }}>
      {bare ? <AbsoluteFill style={{ backgroundColor: "#2b3360" }} /> : <StickFilm film={D} name="everything" {...p} plate={plate} captions={false} sound={sound && mix} />}
      <Breath />
      {captions && <div style={{ position: "absolute", left: 440, top: 0, width: 1040, height: 1080 }}><Captions lines={NARRATOR as CapLine[]} y={capY} size={84} cuts={cuts} keys={KEYS} /><Whisper /></div>}
    </AbsoluteFill>
  );
};
