import React from "react";
import { AbsoluteFill, Sequence, interpolate, spring, staticFile, useCurrentFrame, Easing } from "remotion";
import { Audio } from "@remotion/media";
import { CHARS, CharId, INK, StickDefs } from "../wall/rig";
import { ToonDefs } from "../far/toon";
import { Act, Dust, INDOOR, Person, Scene, SetView, SpeedLines } from "../life/LifeFilm";
import { headTop } from "../life/folk";
import voice from "./voice.json";

/**
 * Story Short 1: "The baby who fell 412 times". A true beat of the long film "Born With Infinite Discipline",
 * retold in second person for 1080x1920. Ends when the story ends: no question, no end card. Opens on the falls and the running count.
 */
const W = 1080, H = 1920, G = 880, FS = 1.35;
const CREAM = "#fffaf0", YEL = "#ffe14a", PURPLE = "#b98cff";

type VoiceLine = { dur: number; text: string; words: [string, number][] };
const V = voice as unknown as Record<string, VoiceLine>;
type Tag = { x: number; age: string; text: string; color: string; low?: number };
type Shot = {
  v?: string; // voice line that starts with this shot
  at?: number; // or: cut to this shot when word n of the running line is spoken
  hold?: number; // frames for a shot without a voice
  tail?: number; // extra frames after the line
  s: string; a: Act[]; z: [number, number]; x?: [number, number]; floor?: number;
  glow?: number; tod?: string; speed?: boolean; flash?: boolean; tags?: Tag[];
  count?: [string, number, number]; board?: string;
  sfx?: [string, number, number?][];
};

const SHOTS: Shot[] = [
  { v: "n920", s: "home", a: [["you", "toddler", "fall", 930, 1, "shock"]], z: [2.5, 2.8], x: [930, 930], count: ["FALLS", 1, 412], sfx: [["fx/fall0.wav", 0.8, 2], ["fx/fall1.wav", 0.7, 22], ["fx/fall2.wav", 0.7, 42], ["fx/fall3.wav", 0.7, 62]] },
  { v: "n921", s: "home", a: [["twin", "toddler", "walk", 930, 1, "grin"]], z: [2.3, 2.5], x: [900, 990], tags: [{ x: 930, age: "toddler", text: "FALLS: 0", color: PURPLE }], sfx: [["fx/move0.wav", 0.5], ["fx/note2.wav", 0.4, 8]] },
  { v: "n922", s: "home", a: [["mom", "adult", "cheer", 820, 1, "grin"], ["dad", "adult", "cheer", 1100, -1, "grin"]], z: [1.45, 1.55], x: [960, 960], sfx: [["fx/crowd-small.wav", 0.8]] },
  { at: 2, s: "home", a: [["you", "toddler", "sit", 930, 1, "calm"]], z: [2.4, 2.8], x: [930, 930], sfx: [["fx/hit.wav", 0.4]] },
  { v: "n923", s: "home", a: [["you", "toddler", "stand", 930, 1, "grit"]], z: [2.5, 2.7], x: [930, 930] },
  { at: 4, tail: 10, s: "home", a: [["you", "toddler", "fall", 930, 1, "shock"]], z: [2.6, 2.7], x: [930, 930], count: ["FALLS", 1, 9], sfx: [["fx/fall4.wav", 0.8, 4]] },
  { v: "n924", s: "home", a: [["you", "toddler", "fall", 930, 1, "cry"]], z: [2.5, 2.6], x: [930, 930], count: ["FALLS", 10, 50], sfx: [["fx/fall5.wav", 0.6]] },
  { at: 2, s: "home", a: [["you", "toddler", "sit", 830, 1, "cry"], ["mom", "adult", "kneel", 1080, -1, "sad"]], z: [1.75, 1.85], x: [955, 955] },
  { at: 8, tail: 4, s: "home", a: [["you", "toddler", "stand", 830, 1, "grit"], ["mom", "adult", "kneel", 1080, -1, "shock"]], z: [1.9, 2.1], x: [900, 870], sfx: [["fx/move1.wav", 0.5]] },
  { v: "n925", s: "home", tod: "day", a: [["you", "toddler", "fall", 930, 1, "grit"]], z: [2.3, 2.4], x: [930, 930], board: "DAY 2", sfx: [["fx/fall0.wav", 0.6, 6]] },
  { at: 2, s: "home", tod: "night", a: [["you", "toddler", "fall", 890, 1, "tired"]], z: [2.5, 2.6], x: [890, 890], board: "DAY 3", sfx: [["fx/fall1.wav", 0.6, 4]] },
  { at: 4, tail: 4, s: "home", tod: "dawn", a: [["you", "toddler", "fall", 960, 1, "grit"]], z: [2.7, 2.9], x: [960, 960], board: "DAY 9", sfx: [["fx/fall2.wav", 0.6, 4]] },
  { v: "n926", tail: 6, s: "home", tod: "sunrise", a: [["you", "toddler", "stand", 930, 1, "focus"]], z: [2.3, 3.0], x: [930, 930], board: "DAY 11", sfx: [["fx/heart.wav", 0.7]] },
  { v: "n927", s: "home", tod: "sunrise", a: [["you", "toddler", "walk", 860, 1, "grin"], ["mom", "adult", "kneel", 1190, -1, "cry"]], z: [1.6, 1.8], x: [1000, 1000], count: ["STEPS", 1, 6], sfx: [["fx/note4.wav", 0.35]] },
  { at: 4, tail: 6, s: "home", tod: "sunrise", a: [["you", "toddler", "hug", 950, 1, "grin"], ["mom", "adult", "kneel", 1080, -1, "smile"]], z: [2.0, 2.2], x: [1015, 1015], sfx: [["fx/hit.wav", 0.4], ["fx/note7.wav", 0.4]] },
  { v: "n928", tail: 12, s: "home", tod: "sunrise", a: [["you", "toddler", "stand", 930, 1, "calm"]], z: [2.6, 2.3], x: [930, 930] },
  { v: "n929", s: "track", tod: "dawn", a: [["you", "kid", "run", 960, 1, "grit"]], z: [2.0, 2.1], sfx: [["fx/move2.wav", 0.5]] },
  { at: 3, s: "stadium", flash: true, a: [["you", "young", "crouch", 900, 1, "grit"]], z: [2.3, 2.5], x: [985, 995], floor: 1460, sfx: [["fx/hit.wav", 0.7]] },
  { at: 6, tail: 16, s: "stadium", speed: true, flash: true, a: [["you", "young", "run", 960, 1, "grit"]], z: [1.6, 2.1], x: [960, 975], sfx: [["fx/hit.wav", 0.8], ["fx/crowd.wav", 0.7, 16]] },
];

const LEAD = 3;
type Timed = Shot & { from: number; dur: number };
type Cap = { from: number; to: number; text: string; color?: string };
const sec = (id: string) => V[id].dur;
const wordAt = (id: string, i: number) => {
  // spoken time of word i of the written text (the transcript can have fewer words: "50" for "fifty")
  const n = V[id].text.split(" ").length, w = V[id].words;
  return w[Math.min(w.length - 1, Math.round((i / n) * w.length))][1];
};
const build = () => {
  const shots: Timed[] = [];
  const caps: Cap[] = [];
  const voices: { from: number; id: string; dur: number }[] = [];
  let f = 0;
  for (let i = 0; i < SHOTS.length; i++) {
    const s = SHOTS[i];
    if (s.hold) { shots.push({ ...s, from: f, dur: s.hold }); f += s.hold; continue; }
    const id = s.v!;
    const group = [s];
    while (SHOTS[i + 1]?.at !== undefined) group.push(SHOTS[++i]);
    const start = f + LEAD, len = Math.ceil(sec(id) * 30);
    const end = start + len + (group[group.length - 1].tail ?? 0);
    const cuts = group.map((g, j) => (j ? start + Math.floor(wordAt(id, g.at!) * 30) - 2 : f));
    group.forEach((g, j) => shots.push({ ...g, from: cuts[j], dur: (cuts[j + 1] ?? end) - cuts[j] }));
    voices.push({ from: start, id, dur: len });
    const words = V[id].text.split(" ");
    let k = 0;
    while (k < words.length) {
      let n = 1;
      while (n < 3 && k + n < words.length && !/[,.!?]$/.test(words[k + n - 1]) && words.slice(k, k + n + 1).join(" ").length <= 16) n++;
      const at = wordAt(id, k);
      caps.push({ from: start + Math.max(0, Math.floor(at * 30) - 1), to: end, text: words.slice(k, k + n).join(" ") });
      k += n;
    }
    f = end;
  }
  caps.forEach((c, i) => { if (i && c.from < caps[i - 1].from + 9) c.from = caps[i - 1].from + 9; }); // never flash a caption too fast to read
  caps.forEach((c, i) => { if (caps[i + 1]) c.to = Math.min(c.to, caps[i + 1].from); });
  return { shots, caps, voices, total: f };
};
const T = build();
export const FALLS = T;
export const FALLS_FRAMES = T.total;

const at = (pred: (s: Timed) => boolean) => T.shots.find(pred)!.from;
const HOPE = at((s) => s.v === "n926");
const RACE = at((s) => s.v === "n929");
type Bed = { from: number; to: number; file: string; vol: number };
const BEDS: Bed[] = [
  { from: 0, to: HOPE, file: "life/mus-struggle.wav", vol: 0.2 },
  { from: HOPE, to: RACE, file: "life/mus-wonder.wav", vol: 0.2 },
  { from: RACE, to: T.total, file: "life/mus-triumph.wav", vol: 0.15 },
  { from: 0, to: RACE, file: "life/amb-room-day.wav", vol: 0.05 },
  { from: RACE, to: T.total, file: "life/amb-stadium.wav", vol: 0.035 },
];
// one footstep per stride, on the same phase as the run cycle in folk.tsx
const STEPS = T.shots.flatMap((s) => {
  const j = s.a.findIndex((a) => a[2] === "run" || a[2] === "walk");
  if (j < 0) return [];
  const w = s.a[j][2] === "run" ? 0.42 : 0.2, seed = j * 1.7 + s.a[j][3] * 0.01, out: { from: number; file: string }[] = [];
  const ph = (f: number) => Math.floor((w * (f + j * 11) + seed) / Math.PI);
  for (let f = s.from + 1; f < s.from + s.dur; f++) if (ph(f) !== ph(f - 1)) out.push({ from: f, file: `life/${w > 0.3 ? "run" : "step"}${out.length % 4}.wav` });
  return out;
});

const talking = (f: number) => T.voices.some((v) => f > v.from - 2 && f < v.from + v.dur);
const FLOOR: Record<string, string> = { stadium: "#a8442e", track: "#a8442e", home: "#4a3020", bedroom: "#3a2a40", street: "#2a2838", void: "#07060e" };
const outline = (w: number): React.CSSProperties => ({ fontFamily: "Bangers", WebkitTextStroke: `${w}px ${INK}`, paintOrder: "stroke fill", textShadow: "0 9px 0 rgba(0,0,0,0.55)" });
const pop = (t: number, stiffness = 200) => spring({ frame: t, fps: 30, config: { damping: 12, stiffness } });

const ShotView: React.FC<{ s: Timed; t: number; g: number }> = ({ s, t, g }) => {
  const lin = Math.min(1, t / s.dur);
  const p = 0.35 * Easing.inOut(Easing.cubic)(lin) + 0.65 * lin;
  const punch = 0.1 * Math.exp(-t / 4); // every cut lands with a small push
  const z = s.z[0] + (s.z[1] - s.z[0]) * p + punch;
  const cx = s.x ? s.x[0] + (s.x[1] - s.x[0]) * p : 960;
  const fy = s.floor ?? 1340;
  const dx = Math.sin(g * 0.021) * 6 + Math.sin(g * 0.047) * 3, dy = Math.cos(g * 0.017) * 5;
  const hit = s.flash ? Math.max(0, 14 - t) : s.speed ? 1.4 : 0;
  const sx = hit * Math.sin(g * 2.9) * 1.5, sy = hit * Math.cos(g * 3.7);
  const zBg = Math.max((fy + 30) / G, 1 + (z - 1) * 0.72);
  const scroll = s.a.some((a) => a[2] === "run") ? t * (s.speed ? 34 : 24) : 0;
  const sc: Scene = { t: "", s: s.s, glow: s.glow, tod: s.tod };
  const px = (x: number) => W / 2 + (x - cx) * z + dx;
  return (
    <AbsoluteFill>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", transform: `translate(${sx}px, ${sy}px) scale(1.03)` }}>
        <ToonDefs />
        <defs>
          <StickDefs />
          {(Object.keys(CHARS) as CharId[]).map((id) => (
            <radialGradient key={id} id={`glow-${id}`}>
              <stop offset="0%" stopColor={CHARS[id].glow} stopOpacity={0.75} />
              <stop offset="45%" stopColor={CHARS[id].glow} stopOpacity={0.22} />
              <stop offset="100%" stopColor={CHARS[id].glow} stopOpacity={0} />
            </radialGradient>
          ))}
          <linearGradient id="falls-floor" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="#07060e" stopOpacity={0} />
            <stop offset="100%" stopColor="#07060e" stopOpacity={0.85} />
          </linearGradient>
        </defs>
        <rect width={W} height={H} fill={FLOOR[s.s]} />
        <g transform={`translate(${W / 2 - cx * zBg + dx * 0.5} ${fy - G * zBg + dy * 0.5}) scale(${zBg})`}>
          <SetView sc={sc} t={g} scroll={scroll} />
          {INDOOR.has(s.s) && <Dust t={g} seed={3} />}
        </g>
        {/* the set ends at world y 1080: carry its floor down to the bottom of the phone screen */}
        <rect x={-40} y={fy + (1080 - G) * zBg + dy * 0.5 - 3} width={W + 80} height={H} fill={FLOOR[s.s]} />
        <rect y={fy + 60} width={W} height={H - fy - 60} fill="url(#falls-floor)" />
        <g transform={`translate(${W / 2 - cx * z + dx} ${fy - G * z + dy}) scale(${z})`}>
          {s.a.map((a, i) => <Person key={i} act={a} t={g + i * 11} idx={i} set={s.s} />)}
        </g>
        {s.speed && <g transform="scale(1.1 1.75)"><SpeedLines t={g} /></g>}
        <rect width={W} height={H} fill="url(#vignette)" />
      </svg>
      {s.tags?.map((q, i) => (
        <div key={i} style={{ position: "absolute", left: px(q.x), top: fy - headTop(q.age) * FS * (q.low ?? 1) * z - 118, transform: `translateX(-50%) scale(${pop(t - 5 - i * 5)})`, whiteSpace: "nowrap", background: "#120e20", border: `6px solid ${q.color}`, borderRadius: 18, padding: "4px 24px", fontFamily: "Bangers", fontSize: 58, color: q.color, boxShadow: `0 0 34px ${q.color}88` }}>{q.text}</div>
      ))}
      {s.board && (
        <div style={{ position: "absolute", left: 0, right: 0, top: 230, display: "flex", justifyContent: "center", transform: `scale(${pop(t - 2)})` }}>
          <div style={{ background: "#0c0f28", border: `10px solid ${INK}`, outline: "4px solid #35407a", borderRadius: 22, padding: "16px 48px", fontFamily: "Bangers", fontSize: 128, lineHeight: 1, letterSpacing: 4, color: YEL, textShadow: `0 0 34px ${YEL}77` }}>{s.board}</div>
        </div>
      )}
      {s.count && (() => {
        const v = Math.round(s.count[1] + (s.count[2] - s.count[1]) * interpolate(t, [2, s.dur - 8], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }));
        return (
          <div style={{ position: "absolute", left: 0, right: 0, top: 210, textAlign: "center", transform: `scale(${1 + 0.04 * Math.sin(g * 0.9)})` }}>
            <div style={{ ...outline(12), fontSize: 66, color: YEL, letterSpacing: 4 }}>{s.count[0]}</div>
            <div style={{ ...outline(20), fontSize: 210, lineHeight: 0.95, color: CREAM }}>{v.toLocaleString("en-US")}</div>
          </div>
        );
      })()}
      {s.flash && t < 4 && g >= 4 && <AbsoluteFill style={{ background: "#fff", opacity: 0.85 * (1 - t / 4) }} />}
    </AbsoluteFill>
  );
};

const KEY = /^(fell|four|hundred|twelve|times|twin|first|try|cheered|three|fifty|falls|pushed|nine|eleven|step|six|arms|nobody|olympic|final|won)$/i;
const Caption: React.FC<{ c: Cap; t: number }> = ({ c, t }) => (
  <div style={{ position: "absolute", left: 40, right: 40, top: 1362, textAlign: "center", ...outline(18), fontSize: 122, lineHeight: 1, letterSpacing: 2, whiteSpace: "nowrap", transform: `scale(${0.72 + 0.28 * pop(t + 1, 320)})` }}>
    {c.text.split(" ").map((w, i) => <span key={i} style={{ color: c.color ?? (KEY.test(w.replace(/[^a-z]/gi, "")) ? YEL : CREAM) }}>{i ? " " : ""}{(/a\.m\.$/.test(w) ? w : w.replace(/[,.]$/, "")).toUpperCase()}</span>)}
  </div>
);

export const FallsShort: React.FC = () => {
  const g = useCurrentFrame();
  const s = T.shots.find((q) => g >= q.from && g < q.from + q.dur) ?? T.shots[T.shots.length - 1];
  const c = T.caps.find((q) => g >= q.from && g < q.to);
  return (
    <AbsoluteFill style={{ background: "#07060e" }}>
      <ShotView s={s} t={g - s.from} g={g} />
      {c && <Caption c={c} t={g - c.from} />}
      {BEDS.map((b, i) => (
        <Sequence key={`b${i}`} from={b.from} durationInFrames={b.to - b.from} layout="none">
          <Audio src={staticFile(b.file)} loop volume={(f) => b.vol * Math.max(0, Math.min(1, (f + 2) / 6, (b.to - b.from - f) / 14))} />
        </Sequence>
      ))}
      {T.voices.map((v) => <Sequence key={v.id} from={v.from} layout="none"><Audio src={staticFile(`voice/falls-${v.id}.wav`)} volume={0.95} /></Sequence>)}
      {T.shots.flatMap((q, i) => (q.sfx ?? []).map(([file, vol, off = 0], j) => <Sequence key={`x${i}-${j}`} from={q.from + off} layout="none"><Audio src={staticFile(file)} volume={(h) => vol * (talking(q.from + off + h) ? 0.42 : 0.75)} /></Sequence>))}
      {STEPS.map((q, i) => <Sequence key={`s${i}`} from={q.from} layout="none"><Audio src={staticFile(q.file)} volume={0.12} /></Sequence>)}
    </AbsoluteFill>
  );
};
