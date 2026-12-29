import React from "react";
import { AbsoluteFill } from "remotion";
import { loadFont } from "@remotion/google-fonts/Bangers";

/**
 * Hand-drawn 2D layer over the 3D picture: his lies and thoughts are drawings, big moments get comic lines.
 * Everything "boils" like pencil animation: the wobble changes 8 times a second. Lines draw themselves on.
 */
const { fontFamily } = loadFont();
const INK = "#17121f", PAPER = "#fffaf0", YEL = "#ffe14a", RED = "#ff5a4a", BLUE = "#4aa8ff";
const cl = (x: number) => Math.max(0, Math.min(1, x));
const out = (x: number) => 1 - (1 - cl(x)) ** 3;
const back = (x: number) => { const t = cl(x) - 1; return t * t * (2.6 * t + 1.6) + 1; };
/** a line that draws itself: k from 0 to 1 */
const D: React.FC<{ d: string; k: number; c?: string; w?: number; fill?: string }> = ({ d, k, c = INK, w = 9, fill = "none" }) => (
  <>
    {fill !== "none" && <path d={d} fill={fill} opacity={cl((k - 0.45) * 3)} />}
    <path d={d} pathLength={1} fill="none" stroke={c} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={1} strokeDashoffset={1 - cl(k)} opacity={k > 0.01 ? 1 : 0} />
  </>
);
const T: React.FC<{ x: number; y: number; s: number; k: number; c?: string; children: string; r?: number }> = ({ x, y, s, k, c = PAPER, children, r = 0 }) => (
  <text x={x} y={y} fontFamily={fontFamily} fontSize={s} fill={c} stroke={INK} strokeWidth={s * 0.2} paintOrder="stroke" textAnchor="middle" transform={`rotate(${r} ${x} ${y}) translate(${x} ${y}) scale(${Math.max(0.001, back(k))}) translate(${-x} ${-y})`} opacity={cl(k * 4)}>{children}</text>
);
/** thought bubble with a drawing inside; the tail dots lead to the head at (tx, ty) */
const Bubble: React.FC<{ x: number; y: number; r: number; tx: number; ty: number; t: number; dur: number; children: React.ReactNode }> = ({ x, y, r, tx, ty, t, dur, children }) => {
  const s = back(t / 9) * (1 - cl((t - dur + 6) / 6));
  if (t < 0 || t > dur || s <= 0) return null;
  const puffs = Array.from({ length: 11 }, (_, i) => { const a = (i / 11) * Math.PI * 2; return [x + Math.cos(a) * r * 1.12, y + Math.sin(a) * r * 0.8, r * 0.36]; });
  return (
    <g>
      {[0.2, 0.45].map((q, i) => <circle key={i} cx={tx + (x - tx) * q} cy={ty + (y - ty) * q} r={(12 + i * 12) * out((t + 4 - i * 2) / 6) * (s > 0.9 ? 1 : s)} fill={PAPER} stroke={INK} strokeWidth={8} />)}
      <g transform={`translate(${x} ${y}) scale(${s}) translate(${-x} ${-y})`}>
        {puffs.map(([a, b, q], i) => <circle key={i} cx={a} cy={b} r={q} fill={PAPER} stroke={INK} strokeWidth={9} />)}
        <ellipse cx={x} cy={y} rx={r * 1.2} ry={r * 0.9} fill={PAPER} />
        <g transform={`translate(${x} ${y}) scale(${r / 205})`}>{children}</g>
      </g>
    </g>
  );
};
/** comic focus lines from the edges toward (x, y) */
const Focus: React.FC<{ t: number; dur: number; x: number; y: number; c?: string; hole?: number }> = ({ t, dur, x, y, c = INK, hole = 560 }) => {
  if (t < 0 || t > dur) return null;
  const st = Math.floor(t / 2), o = 1 - cl((t - dur + 8) / 8);
  return (
    <g opacity={o}>
      {Array.from({ length: 46 }, (_, i) => {
        const n = Math.sin((i + 1) * 127.1 + st * 31.7) * 43758.5, q = n - Math.floor(n), a = (i / 46) * Math.PI * 2 + q * 0.1, w = 0.008 + q * 0.016, h = hole + q * 210;
        const p = (an: number, d: number) => `${x + Math.cos(an) * d * 1.35} ${y + Math.sin(an) * d}`;
        return <path key={i} d={`M ${p(a, h)} L ${p(a - w, 1700)} L ${p(a + w, 1700)} Z`} fill={c} />;
      })}
    </g>
  );
};

export type DoodleCues = Record<"uncle" | "pizza" | "carpet" | "map" | "lies" | "mom" | "years" | "gasp" | "slam" | "older" | "ask" | "heart" | "run", { a: number; d: number }>;
export const Doodles: React.FC<{ f: number; cues: DoodleCues }> = ({ f, cues }) => {
  const at = (k: keyof DoodleCues) => f - cues[k].a, live = (k: keyof DoodleCues) => at(k) >= 0 && at(k) < cues[k].d;
  if (!(Object.keys(cues) as (keyof DoodleCues)[]).some(live)) return null;
  const seed = Math.floor(f / 4) % 7, bob = Math.sin(f / 7);
  const u = at("uncle"), p = at("pizza"), c = at("carpet"), m = at("map"), l = at("lies"), o = at("older"), q = at("ask"), h = at("heart"), r = at("run");
  return (
    <AbsoluteFill>
      <svg width={1920} height={1080} viewBox="0 0 1920 1080">
        <defs><filter id="boil" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency={0.013} numOctaves={2} seed={seed + 1} /><feDisplacementMap in="SourceGraphic" scale={9} xChannelSelector="R" yChannelSelector="G" /></filter></defs>
        <Focus t={at("mom")} dur={cues.mom.d} x={1010} y={430} />
        <Focus t={at("years")} dur={cues.years.d} x={960} y={470} c="#ff8a2a" hole={600} />
        <Focus t={at("gasp")} dur={cues.gasp.d} x={960} y={430} />
        <Focus t={at("slam")} dur={cues.slam.d} x={1120} y={360} c="#ffffff" hole={480} />
        {live("run") && Array.from({ length: 13 }, (_, i) => { const y = 130 + i * 62, x = 1920 - ((r * (70 + (i % 4) * 22) + i * 487) % 2700); return <path key={i} d={`M ${x} ${y} l ${230 + (i % 3) * 110} 0`} stroke="#ffffff" strokeWidth={5 + (i % 3) * 3} strokeLinecap="round" opacity={0.6} />; })}
        <g filter="url(#boil)">
          {live("uncle") && (
            <Bubble x={985} y={196} r={142} tx={800} ty={372} t={u} dur={cues.uncle.d}>
              <g transform={`translate(0 ${bob * 10}) rotate(${bob * 6})`}>
                <D d="M -62 -40 A 62 58 0 1 1 62 -40 A 62 58 0 1 1 -62 -40 Z" k={(u - 6) / 9} fill="#ffffff" />
                <D d="M -40 -44 C -40 -78 40 -78 40 -44 C 40 -16 -40 -16 -40 -44 Z" k={(u - 9) / 8} fill={BLUE} />
                <D d="M -46 18 L -54 92 L 54 92 L 46 18 Z" k={(u - 10) / 9} fill="#ffffff" />
                <D d="M -50 34 L -108 8 M 50 34 L 104 -22 M -28 94 L -40 134 M 28 94 L 44 132" k={(u - 13) / 8} w={20} />
                <D d="M -18 50 L 18 50 M -18 66 L 8 66" k={(u - 16) / 6} c={RED} />
              </g>
              <D d="M 158 -92 l 12 26 l 28 4 l -20 20 l 6 28 l -26 -14 l -24 14 l 5 -28 l -20 -20 l 28 -4 Z" k={(u - 12) / 8} fill={YEL} w={6} />
              <D d="M -178 -76 A 30 30 0 1 1 -177 -76 M -226 -60 C -210 -34 -150 -72 -138 -98" k={(u - 13) / 9} fill="#ff9a5a" w={7} />
            </Bubble>
          )}
          {live("pizza") && (
            <Bubble x={1610} y={225} r={180} tx={1215} ty={225} t={p} dur={cues.pizza.d}>
              <g transform={`rotate(${bob * 7})`}>
                <D d="M -112 -62 C -60 -108 60 -108 112 -62 L 0 124 Z" k={(p - 6) / 10} fill="#ffd24a" />
                <D d="M -124 -56 C -66 -120 66 -120 124 -56" k={(p - 8) / 8} c="#c9783a" w={30} />
                {[[-40, -36], [38, -30], [0, 22], [2, -62]].map(([a, b], i) => <circle key={i} cx={a} cy={b} r={19 * out((p - 13 - i * 2) / 5)} fill={RED} stroke={INK} strokeWidth={6} />)}
                <D d="M -52 40 q 6 38 -4 62 M 56 34 q -4 40 6 58" k={(p - 16) / 8} c="#ffd24a" w={12} />
              </g>
              <D d="M 150 -70 l 24 -26 M 162 -36 l 38 -8 M -152 -70 l -24 -26 M -164 -36 l -38 -8" k={(p - 14) / 7} />
            </Bubble>
          )}
          {live("carpet") && (
            <Bubble x={1165} y={225} r={180} tx={850} ty={300} t={c} dur={cues.carpet.d}>
              <g transform={`translate(-54 ${20 + bob * 5})`}>
                <D d="M -112 -14 L 96 -14 L 128 62 L -128 62 Z" k={(c - 6) / 10} fill={RED} />
                <D d="M -84 4 L 80 4 L 98 44 L -100 44 Z" k={(c - 10) / 9} c={YEL} w={8} />
                <D d="M -128 62 l -4 20 M -88 62 l -2 20 M -48 62 l 0 20 M -8 62 l 0 20 M 32 62 l 2 20 M 72 62 l 3 20 M 112 62 l 6 20" k={(c - 14) / 8} w={7} />
              </g>
              <D d="M 116 -84 L 200 -98 L 214 -36 L 130 -22 Z" k={(c - 15) / 8} fill="#ffffff" w={7} />
              <T x={166} y={-44} s={42} k={(c - 20) / 6} c={RED}>$9</T>
            </Bubble>
          )}
          {live("map") && (
            <g transform="translate(1130 110) rotate(3)" opacity={1 - cl((m - cues.map.d + 5) / 5)}>
              <g transform={`scale(${Math.max(0.01, back(m / 8))})`}>
                <D d="M 0 0 L 640 -10 L 652 300 L -8 310 Z" k={1} fill={PAPER} />
                {Array.from({ length: 6 }, (_, i) => <D key={i} d={`M ${34 + i * 98} 58 l 70 -2 l 2 62 l -72 2 Z`} k={(m - 5 - i * 4) / 6} fill={["#ffb0a0", "#ffe08a", "#a8dcff", "#c0eeb0", "#e0c0ff", "#ffc890"][i]} w={7} />)}
                <D d="M 40 214 C 150 176 220 250 330 212 S 520 180 596 206" k={(m - 8) / 28} c={RED} w={12} />
                <D d="M 26 200 l 28 28 M 54 200 l -28 28" k={(m - 6) / 5} w={9} />
                <D d="M 596 168 l 0 62 M 596 170 l 40 15 l -40 17" k={(m - 32) / 7} c={BLUE} w={9} fill={BLUE} />
              </g>
            </g>
          )}
          {live("lies") && ([[330, 300, "I'M FINE", 8, -7], [1560, 250, "ON MY WAY", 26, 6], [420, 560, "I LOVE IT", 48, 5], [1500, 520, "I NEVER LIE", 70, -5], [300, 790, "I READ IT", 94, -4], [1540, 770, "BEST GIFT EVER", 116, 5]] as [number, number, string, number, number][]).map(([x, y, s, d, a], i) => {
            const t = l - d, w = s.length * 17 + 56;
            return t > 0 ? <g key={i} transform={`rotate(${a} ${x} ${y})`} opacity={0.92 * (1 - cl((l - cues.lies.d + 8) / 8))}><D d={`M ${x - w} ${y - 62} L ${x + w} ${y - 66} L ${x + w + 6} ${y + 42} L ${x + (x < 900 ? 60 : -20)} ${y + 44} L ${x + (x < 900 ? 120 : -84)} ${y + 92} L ${x + (x < 900 ? 10 : -66)} ${y + 46} L ${x - w - 4} ${y + 44} Z`} k={t / 12} c="#cbbdf5" w={7} /><T x={x} y={y + 16} s={70} k={(t - 6) / 7} c="#e6dcff">{s}</T></g> : null;
          })}
          {live("older") && (
            <g>
              <T x={800} y={318} s={120} k={(o - 14) / 8} c={YEL}>39</T><D d="M 724 282 C 706 276 694 284 676 280 M 696 260 L 674 280 L 698 300" k={(o - 18) / 8} c={YEL} w={10} />
              <T x={1420} y={140} s={112} k={(o - 34) / 8} c="#d9b8ff">38</T><D d="M 1420 160 C 1413 180 1417 196 1413 212 M 1392 194 L 1412 216 L 1434 196" k={(o - 38) / 8} c="#d9b8ff" w={10} />
            </g>
          )}
          {live("ask") && [[1270, 330, 0, 150], [1400, 220, 7, 190], [1530, 350, 13, 130]].map(([x, y, d, s], i) => <T key={i} x={x} y={y - out((q - d) / 24) * 16} s={s} k={(q - d) / 8} c={["#ffa8d4", YEL, "#ffa8d4"][i]} r={[-10, 6, 14][i]}>?</T>)}
          {live("heart") && [[960, 250, 0, 1], [1070, 170, 10, 0.55], [872, 176, 16, 0.45]].map(([x, y, d, s], i) => { const t = h - d; return t > 0 ? <g key={i} transform={`translate(${x} ${y - t * 0.7}) scale(${s * (1 + 0.05 * Math.sin(f / 4 + i))})`} opacity={1 - cl((h - cues.heart.d + 10) / 10)}><D d="M 0 56 C -96 -10 -64 -84 -4 -38 C 62 -84 94 -8 0 56 Z" k={t / 12} fill="#ff5a7a" w={11} /></g> : null; })}
        </g>
      </svg>
    </AbsoluteFill>
  );
};
