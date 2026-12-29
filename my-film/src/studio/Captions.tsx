import React from "react";
import { useTick } from "./tick";
import { loadFont } from "@remotion/google-fonts/Bangers";

/** Reusable word-synced captions: 1 to 3 words at a time, the spoken word in yellow. Keeps clear of the bottom 22% and the right 12% (YouTube buttons). */
export const { fontFamily } = loadFont();
export type CapLine = { id: string; f: number; n: number; t: string; words: [string, number][] };
type Chunk = { a: number; b: number; w: [string, number][] };
export const chunksOf = (lines: CapLine[], maxWords = 3, maxChars = 15): Chunk[] =>
  lines.flatMap((l) => {
    const o: Chunk[] = [];
    l.words.forEach(([q, s], i) => {
      const f = l.f + Math.round(s * 30), c = o[o.length - 1], pq = i ? l.words[i - 1][0] : "";
      if (!c || c.w.length >= maxWords || /[.,!?]$/.test(pq) || c.w.reduce((n, x) => n + x[0].length + 1, 0) + q.length > maxChars) o.push({ a: f, b: 0, w: [[q, f]] });
      else c.w.push([q, f]);
    });
    return o.map((c, i) => ({ ...c, b: i + 1 < o.length ? o[i + 1].a : l.f + l.n + 8 }));
  });
const cl = (x: number) => Math.max(0, Math.min(1, x));
/** keys (optional): line id -> key words (lower case, no punctuation). With keys, only key words are yellow and the spoken word just pops; without keys, the spoken word is yellow (older films). */
const bare = (w: string) => w.toLowerCase().replace(/[^a-z0-9']/g, "");
export const Captions: React.FC<{ lines: CapLine[]; y?: number | ((f: number) => number); size?: number; cuts?: number[]; keys?: Record<string, string[]> }> = ({ lines, y = 1370, size = 104, cuts, keys }) => {
  const f = useTick();
  const C = React.useMemo(() => chunksOf(lines).map((c) => (/!$/.test(c.w[c.w.length - 1][0]) ? { ...c, b: Math.min(c.b, (cuts?.find((k) => k > c.a + 4) ?? 1e9) + 1) } : c)), [lines, cuts]);
  const K = React.useMemo(() => new Set(keys ? lines.flatMap((l) => l.words.filter(([w]) => (keys[l.id] ?? []).includes(bare(w))).map(([w, s]) => `${l.f + Math.round(s * 30)}|${w}`)) : []), [lines, keys]);
  const c = C.find((q) => f >= q.a - 1 && f < q.b - 1);
  if (!c) return null;
  const u = cl((f - c.a + 1) / 4), t = u - 1, pop = 0.86 + 0.14 * (t * t * (2.7 * t + 1.7) + 1), out = cl((c.b - 1 - f) / 2);
  const n = c.w.reduce((q, [w]) => q + w.length + 1, 0), fs = Math.min(size, 1560 / Math.max(n, 9));
  return (
    <div style={{ position: "absolute", left: 90, width: 860, top: (typeof y === "function" ? y(c.a) : y) - fs * 0.6, textAlign: "center", fontFamily, fontSize: fs, lineHeight: 1.1, transform: `scale(${pop})`, opacity: Math.min(u * 2, 0.4 + out), whiteSpace: "nowrap" }}>
      {c.w.map(([w, s], i) => {
        const on = f >= s - 1 && (i + 1 >= c.w.length || f < c.w[i + 1][1] - 1), k = on ? cl((f - s + 2) / 3) : 0;
        return <span key={i} style={{ display: "inline-block", margin: `0 ${fs * 0.1}px`, color: (keys ? K.has(`${s}|${w}`) : on) ? "#ffe14a" : "#fffaf0", WebkitTextStroke: `${fs * 0.17}px #17121f`, paintOrder: "stroke fill", transform: `translateY(${-6 * k}px) scale(${1 + 0.07 * k})`, filter: "drop-shadow(0 6px 0 rgba(12,8,20,.55))" }}>{w.replace(/[.,]$/, "").toUpperCase()}</span>;
      })}
    </div>
  );
};
