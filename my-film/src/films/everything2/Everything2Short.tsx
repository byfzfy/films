import React from "react";
import { AbsoluteFill, getStaticFiles, interpolate } from "remotion";
import { StickData, StickFilm, StickProps } from "../../stick/StickFilm";
import { CapLine, Captions, chunksOf, fontFamily } from "../../studio/Captions";
import { useTick } from "../../studio/tick";
import film from "./film.json";

/** What If Your Body Adapted to Everything That Hurt You? Long video, 1920x1080. Pictures: studio/blender/everything2.
 *  Both columns of the notebook, the names on it and GRANDPA on the phone are real things inside the 3D pictures. Nothing is written a second time here: no labels, no counter, no chapter cards (PLAN.md asks for none). */
const D = film as unknown as StickData;
const at = (k: string) => { const s = D.shots.find((q) => q.k === k); if (!s) throw new Error(`everything2: scene ${k} is missing in film.json`); return s.f; };
const sceneAt = (f: number) => [...D.shots].reverse().find((s) => s.f <= f)?.k ?? "";

/** In the scene "list" the page itself fills the picture and the voice reads it word by word: a caption would lie on the words. It comes back with "It's longer than the first." */
const LINES: CapLine[] = D.lines.filter((l) => l.id !== "s54").map((l) => {
  if (l.id !== "s33") return l;
  const i = l.words.findIndex(([w]) => w === "It's"); if (i < 0) throw new Error("everything2: s33 has other words now");
  return { ...l, words: l.words.slice(i) };
});
const JUNO = chunksOf(D.lines.filter((l) => l.id === "s54"));

/** the few words that turn yellow (lower case, no punctuation). The quietest lines have none on purpose */
const KEYS: Record<string, string[]> = {
  s1: ["under", "feel"], s2: ["fire", "crane", "where"], s3: ["wrong"], s4: ["cold"],
  s5: ["stove"], s7: ["breakfast"], s8: ["can't", "stove"], s9: ["once", "never"],
  s10: ["bees", "bed", "hedge"], s11: ["dodgeball"], s12: ["nerves", "muscle"], s13: ["late"], s14: ["mark", "didn't"],
  s15: ["hour"], s16: ["warm"], s17: ["feeling"], s18: ["perfect"], s19: ["white"], s20: ["every"],
  s21: ["goldfish"], s22: ["roof"], s23: ["crane", "sandwich"], s24: ["glove"], s25: ["stronger", "weaker"], s26: ["next"],
  s29: ["eggs"], s30: ["time"], s31: ["aches"], s32: ["second"], s33: ["longer"], s34: ["name"], s35: ["fine"], s37: ["gone"],
  s38: ["ice"], s39: ["red"], s40: ["opens"], s41: ["here"], s42: ["current"], s44: ["hurts"], s45: ["six", "hand"], s46: ["hurts"],
  s47: ["not", "go"], s48: ["cold", "strength"], s50: ["hand"], s51: ["shake"], s53: ["still"],
};

/** Captions stand low in the middle. In a few scenes the thing that matters stands low there, so the words go elsewhere:
 *  "hand" and "black": Juno's hand slides by at the bottom, the words stand on the empty ice between her and him. */
const LOW = 950, TOP = 122, PLACE: Record<string, number> = { hand: 510, black: 510, white: TOP, ache: TOP, twitch: TOP };
const capY = (f: number) => PLACE[sceneAt(f)] ?? LOW;
const cl = (x: number) => Math.max(0, Math.min(1, x));

/** the last word belongs to Juno: her sea green, softly, no pop */
const Good: React.FC = () => {
  const f = useTick(), c = JUNO.find((q) => f >= q.a - 1 && f < q.b + 20); if (!c) return null;
  const fs = 92, u = cl((f - c.a + 2) / 5), out = cl((c.b + 20 - f) / 8);
  return <div style={{ position: "absolute", left: 90, width: 860, top: LOW - fs * 0.6, textAlign: "center", fontFamily, fontSize: fs, lineHeight: 1.1, whiteSpace: "nowrap", color: "#6ff0c4", opacity: Math.min(u, out), WebkitTextStroke: `${fs * 0.17}px #17121f`, paintOrder: "stroke fill", filter: "drop-shadow(0 5px 0 rgba(12,8,20,.55))" }}>{c.w.map(([w]) => w.replace(/[.,]$/, "").toUpperCase()).join(" ")}</div>;
};

/** Only two effects on top of the pictures, both at the rim, no flash.
 *  1 Held breath: when nothing is left to do ("tiny", "silence") the edges close in slowly; they open again the moment the hand twitches.
 *  2 The cold comes back: pale blue frost light at the rim from "cold" through the four short memories, gone while they sink. */
const Rim: React.FC = () => {
  const f = useTick(), c = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const, tiny = at("tiny"), twitch = at("twitch"), cold = at("cold"), weak = at("weak");
  const dark = f < tiny ? 0 : f < twitch ? interpolate(f, [tiny, twitch], [0, 0.6], c) : 0.6 * Math.exp(-(f - twitch) / 5), frost = interpolate(f, [cold, cold + 14, weak, weak + 70], [0, 0.42, 0.34, 0], c);
  return <>
    {dark > 0.01 && <AbsoluteFill style={{ opacity: dark, background: "radial-gradient(72% 82% at 50% 50%, rgba(5,4,14,0) 42%, rgba(5,4,14,.92) 100%)" }} />}
    {frost > 0.01 && <AbsoluteFill style={{ opacity: frost, mixBlendMode: "screen", background: "radial-gradient(78% 84% at 50% 50%, rgba(170,215,255,0) 55%, rgba(170,215,255,1) 100%)" }} />}
  </>;
};

/** everything that lies on top of the pictures */
export const Over: React.FC<{ captions?: boolean }> = ({ captions = true }) => {
  const cuts = React.useMemo(() => D.shots.map((s) => s.f), []);
  return <><Rim />{captions && <div style={{ position: "absolute", left: 440, top: 0, width: 1040, height: 1080 }}><Captions lines={LINES} y={capY} size={80} cuts={cuts} keys={KEYS} /><Good /></div>}</>;
};

export const EVERYTHING2_FRAMES = D.total;
export const Everything2Short: React.FC<StickProps> = ({ sound = true, captions = true, plate, ...p }) => {
  // Before the first render there is no video and no mix yet: then the text is shown on a plain ground, so that it can be checked. A render always names its plate and is not touched by this.
  const have = React.useMemo(() => new Set(plate ? [] : getStaticFiles().map((q) => q.name.replace(/\\/g, "/"))), [plate]), bare = !plate && !have.has("life/everything2.mp4"), mix = !!plate || have.has("audio/everything2-mix.wav");
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0814" }}>
      {bare ? <AbsoluteFill style={{ backgroundColor: "#2b3360" }} /> : <StickFilm film={D} name="everything2" {...p} plate={plate} captions={false} sound={sound && mix} />}
      <Over captions={captions} />
    </AbsoluteFill>
  );
};
