import React from "react";
import { AbsoluteFill, staticFile, useVideoConfig } from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/google-fonts/Bangers";
import { Captions, CapLine } from "../studio/Captions";
import { useTick } from "../studio/tick";
import { Plate } from "../studio/Plate";

/** Stickman films: the Blender pictures plus everything that is written on them (shots.HUD, resolved to ticks by studio/blender/stick/engine.py). One component for all films of the style. */
const { fontFamily } = loadFont("normal", { weights: ["400"], subsets: ["latin"] });
type Tag = { k: string; f: number; n: string; p: ([number, number, number] | null)[]; name: string; col: string; area?: number[] };
type Item = { k: string; f0: number; f1: number; f?: number; who?: string; name?: string; col?: string; t?: string; hl?: string; label?: string; keys?: [number, number | string | boolean][]; n?: number; y?: number; size?: number; pos?: "left" | "right" | "center"; only?: string[]; unit?: string; from?: number; to?: number; shape?: "say" | "think"; col2?: string; up?: number };
export type StickData = { total: number; style: string; wide: boolean; shots: { k: string; f: number; d: number; hit?: number[]; lanes?: { area: number[]; who: string[]; label?: string }[] | null }[]; lines: CapLine[]; hud: Item[]; tags: Tag[]; [k: string]: unknown };
const INK = "#0d0a16", CREAM = "#fffaf0", YEL = "#ffe14a", RED = "#ff4a4a";
const cl = (x: number) => Math.max(0, Math.min(1, x));
/** overshoot: 0 -> 1 with a small bump, t in ticks since it began */
const pop = (t: number, d = 7) => { const u = cl(t / d) - 1; return u * u * (2.7 * u + 1.7) + 1; };
const stroke = (fs: number, col = INK): React.CSSProperties => ({ WebkitTextStroke: `${fs * 0.17}px ${col}`, paintOrder: "stroke fill", filter: `drop-shadow(0 ${fs * 0.05}px 0 rgba(8,6,16,.6))` });
const at = (keys: Item["keys"], f: number) => { let i = 0; (keys ?? []).forEach((k, j) => { if (k[0] <= f) i = j; }); return keys?.[i] ? { v: keys[i][1], since: i ? f - keys[i][0] : 99, prev: keys[Math.max(0, i - 1)][1] } : { v: 0, since: 99, prev: 0 }; };
const smooth = (keys: Item["keys"], f: number) => { const K = keys ?? []; if (!K.length) return 0; for (let i = 1; i < K.length; i++) if (f < K[i][0]) return f <= K[i - 1][0] ? Number(K[i - 1][1]) : Number(K[i - 1][1]) + (Number(K[i][1]) - Number(K[i - 1][1])) * ((f - K[i - 1][0]) / (K[i][0] - K[i - 1][0])); return Number(K[K.length - 1][1]); };
const live = (h: Item, f: number) => f >= h.f0 && f < h.f1;
/** nothing fades in on the very first picture: what is there at 0 is simply there */
const come = (h: Item, f: number, d = 7) => (h.f0 <= 0 ? 1 : pop(f - h.f0 + 1, d));

const Title: React.FC<{ h: Item; f: number; W: number; H: number; wide: boolean; film: { total: number } }> = ({ h, f, W, H, wide, film }) => {
  const words = (h.t ?? "").split(" "), hl = new Set((h.hl ?? "").toUpperCase().split(" ")), rows = (h.t ?? "").split("\n"), long = Math.max(...rows.map((r) => r.length)), room = wide ? W * 0.8 : W * 0.8, fs = h.size ?? Math.min(wide ? 118 : 132, (room / long) * 2.15), s = come(h, f), out = h.f1 < film.total && h.f1 - f < 5 ? cl((h.f1 - f) / 5) : 1;
  return (
    <div style={{ position: "absolute", left: wide ? 0 : W * 0.03, width: wide ? W : W * 0.85, top: H * (h.y ?? (wide ? 0.05 : 0.075)), textAlign: "center", fontFamily, fontSize: fs, lineHeight: 1.06, color: CREAM, transform: `scale(${0.7 + 0.3 * s})`, opacity: cl(s * 2) * out, whiteSpace: "pre-wrap", ...stroke(fs) }}>
      {words.map((w, i) => <React.Fragment key={i}>{i ? " " : ""}{w.split("\n").map((q, j) => <React.Fragment key={j}>{j ? "\n" : ""}<span style={{ color: hl.has(q.toUpperCase().replace(/[^A-Z0-9%]/g, "")) ? YEL : undefined }}>{q}</span></React.Fragment>)}</React.Fragment>)}
    </div>
  );
};

/** the score board: one card for every rival, the leader's card is lit */
const Scores: React.FC<{ hs: Item[]; outs: Item[]; f: number; W: number; H: number; wide: boolean }> = ({ hs, outs, f, W, H, wide }) => {
  if (!hs.length) return null;
  const n = hs.length, room = wide ? Math.min(W * 0.62, n * 330) : W * 0.84, gap = 14, w = (room - gap * (n - 1)) / n, left = wide ? (W - room) / 2 : W * 0.035, V = hs.map((h) => at(h.keys, f)), best = Math.max(...V.map((v) => Number(v.v))), h0 = wide ? 136 : 182;
  return (
    <div style={{ position: "absolute", left, top: H * (hs[0].y ?? (wide ? 0.035 : 0.17)), display: "flex", gap }}>
      {hs.map((h, i) => {
        const v = V[i], gone = outs.some((o) => o.who === h.who && f >= (o.f ?? 0)), up = v.since < 14 ? 1 - pop(v.since, 14) : 0, lead = Number(v.v) === best && best > 0 && !gone, ns = Math.min(wide ? 42 : 60, (w / Math.max((h.name ?? "").length, 5)) * 1.95), big = Math.min(wide ? 78 : 104, w * 0.62);
        return (
          <div key={i} style={{ position: "relative", width: w, height: h0, borderRadius: 18, background: gone ? "rgba(24,20,34,.82)" : "rgba(13,10,22,.80)", border: `5px solid ${gone ? "#4b4656" : h.col}`, boxShadow: lead ? `0 0 26px ${h.col}aa` : "none", textAlign: "center", fontFamily, transform: `scale(${come(h, f) * (1 + 0.10 * up)})`, overflow: "visible" }}>
            <div style={{ fontSize: ns, lineHeight: 1, marginTop: 10, color: gone ? "#8b8696" : h.col, whiteSpace: "nowrap" }}>{(h.name ?? "").toUpperCase()}</div>
            <div style={{ fontSize: big, lineHeight: 1, marginTop: wide ? 2 : 4, color: gone ? "#8b8696" : v.since < 10 ? YEL : CREAM, transform: `scale(${1 + 0.35 * up})`, ...stroke(big * 0.7) }}>{String(v.v)}{h.unit ?? ""}</div>
            {gone && <Cross s={cl((f - (outs.find((o) => o.who === h.who)?.f ?? 0)) / 6)} />}
          </div>
        );
      })}
    </div>
  );
};
const Cross: React.FC<{ s: number; w?: number }> = ({ s, w = 16 }) => <svg viewBox="0 0 100 100" preserveAspectRatio="none" style={{ position: "absolute", inset: -4, width: "calc(100% + 8px)", height: "calc(100% + 8px)", overflow: "visible" }}>{[["4", "10", 96, 90], ["96", "10", 4, 90]].map(([x, y, a, b], i) => { const u = cl(s * 2 - i); return u ? <g key={i} strokeLinecap="round" vectorEffect="non-scaling-stroke">{[[INK, w + 12], [RED, w]].map(([c, q], j) => <line key={j} x1={x as string} y1={y as string} x2={Number(x) + (Number(a) - Number(x)) * u} y2={Number(y) + (Number(b) - Number(y)) * u} stroke={c as string} strokeWidth={q as number} vectorEffect="non-scaling-stroke" />)}</g> : null; })}</svg>;

/** DAY 12, REP 40, 03:20: one number that counts */
const Count: React.FC<{ h: Item; f: number; W: number; H: number; wide: boolean }> = ({ h, f, W, H, wide }) => {
  const v = at(h.keys, f), up = v.since < 12 ? 1 - pop(v.since, 12) : 0, fs = h.size ?? (wide ? 92 : 112), pos = h.pos ?? "left", side: React.CSSProperties = pos === "left" ? { left: W * (wide ? 0.035 : 0.045) } : pos === "right" ? { right: W * (wide ? 0.035 : 0.13) } : { left: 0, width: wide ? W : W * 0.9, textAlign: "center" };
  return <div style={{ position: "absolute", top: H * (h.y ?? (wide ? 0.05 : 0.085)), ...side, fontFamily, fontSize: fs, lineHeight: 1, color: h.col ?? CREAM, transformOrigin: pos === "right" ? "right top" : pos === "left" ? "left top" : "center top", transform: `scale(${come(h, f) * (1 + 0.22 * up)})`, ...stroke(fs) }}><span style={{ color: CREAM }}>{h.label ? `${h.label} ` : ""}</span><span style={{ color: v.since < 12 ? YEL : undefined }}>{String(v.v)}{h.unit ?? ""}</span></div>;
};
const Timer: React.FC<{ h: Item; f: number; W: number; H: number; wide: boolean }> = ({ h, f, W, H, wide }) => {
  const a = h.from ?? 10, b = h.to ?? 0, v = a + (b - a) * cl((f - h.f0) / (h.f1 - h.f0)), q = b < a ? Math.ceil(v - 1e-6) : Math.floor(v), low = b < a && q <= 3, beat = low ? 1 - cl((Math.ceil(v) - v) * 4) : 0, fs = wide ? 96 : 118;
  return <div style={{ position: "absolute", top: H * (h.y ?? (wide ? 0.05 : 0.085)), left: 0, width: wide ? W : W * 0.92, textAlign: "center", fontFamily, fontSize: fs, lineHeight: 1, color: low ? RED : CREAM, transform: `scale(${come(h, f) * (1 + 0.16 * beat)})`, ...stroke(fs) }}>{h.label ? `${h.label} ` : ""}{q}{h.unit ?? ""}</div>;
};
const Bars: React.FC<{ hs: Item[]; f: number; W: number; H: number; wide: boolean }> = ({ hs, f, W, H, wide }) => hs.length ? (
  <div style={{ position: "absolute", left: W * (wide ? 0.035 : 0.045), top: H * (hs[0].y ?? (wide ? 0.17 : 0.17)), width: wide ? 460 : W * 0.55 }}>
    {hs.map((h, i) => { const v = cl(smooth(h.keys, f)), c = h.col ?? YEL, fs = wide ? 36 : 44; return (
      <div key={i} style={{ marginBottom: 16, transform: `scale(${come(h, f)})`, transformOrigin: "left center" }}>
        <div style={{ fontFamily, fontSize: fs, lineHeight: 1.1, color: CREAM, ...stroke(fs) }}>{(h.label ?? h.name ?? "").toUpperCase()}</div>
        <div style={{ position: "relative", height: wide ? 26 : 32, borderRadius: 16, border: `5px solid ${INK}`, background: "rgba(13,10,22,.75)", overflow: "hidden" }}><div style={{ position: "absolute", inset: 0, width: `${v * 100}%`, background: v < 0.2 ? RED : c, borderRadius: 11 }} /></div>
      </div>); })}
  </div>) : null;
/** hit or miss, one dot for every try */
const Dots: React.FC<{ hs: Item[]; f: number; W: number; H: number; wide: boolean }> = ({ hs, f, W, H, wide }) => hs.length ? (
  <div style={{ position: "absolute", left: W * (wide ? 0.035 : 0.045), top: H * (hs[0].y ?? (wide ? 0.17 : 0.17)) }}>
    {hs.map((h, i) => { const n = h.n ?? 5, r = wide ? 34 : 42, K = (h.keys ?? []).filter((k) => k[0] <= f); return (
      <div key={i} style={{ display: "flex", alignItems: "center", gap: 10, marginBottom: 12, transform: `scale(${come(h, f)})`, transformOrigin: "left center" }}>
        <div style={{ fontFamily, fontSize: r * 1.05, color: h.col ?? CREAM, width: r * 5.6, ...stroke(r) }}>{(h.name ?? "").toUpperCase()}</div>
        {Array.from({ length: n }, (_, j) => { const k = K[j], s = k ? pop(f - k[0] + 1, 9) : 1; return <div key={j} style={{ width: r, height: r, borderRadius: r, border: `5px solid ${INK}`, background: k ? (k[1] ? "#5dff7a" : RED) : "rgba(13,10,22,.65)", transform: `scale(${s})`, position: "relative" }} />; })}
      </div>); })}
  </div>) : null;

/** names and speech over the heads */
const Heads: React.FC<{ film: StickData; f: number; W: number; H: number; wide: boolean }> = ({ film, f, W, H, wide }) => {
  const s = [...film.shots].reverse().find((q) => q.f <= f) ?? film.shots[0], names = film.hud.filter((h) => h.k === "names" && live(h, f)), outs = film.hud.filter((h) => h.k === "out" && f >= (h.f ?? h.f0)), says = film.hud.filter((h) => (h.k === "say" || h.k === "think") && live(h, f));
  if (!names.length && !says.length && !outs.length) return null;
  const T = film.tags.filter((q) => q.k === s.k && q.f === s.f), g = f - s.f, i = Math.max(0, Math.floor(g)), fr = g - i;
  const P = T.map((q) => { const a = q.p[Math.min(i, q.p.length - 1)], b = q.p[Math.min(i + 1, q.p.length - 1)]; return a && b ? { q, x: (a[0] + (b[0] - a[0]) * fr) * W, y: (a[1] + (b[1] - a[1]) * fr) * H, r: a[2] * H } : null; }).filter((q): q is NonNullable<typeof q> => !!q && q.x > -20 && q.x < W + 20);
  const base = wide ? 46 : 56, placed: { x0: number; x1: number; y: number }[] = [];
  return (
    <>
      {P.sort((a, b) => a.y - b.y).map(({ q, x, y, r }) => {
        const h = names.find((o) => !o.only || o.only.includes(q.n)), gone = outs.find((o) => o.who === q.n), a = q.area ?? [0, 0, 1, 1]; if (!h && !gone) return null;
        const fs = Math.max(base * 0.62, Math.min(base, r * 1.1, (((a[2] - a[0]) * W * 0.94) / Math.max(q.name.length, 4)) * 2)), w = q.name.length * fs * 0.46, lo = a[0] * W + w / 2 + 10, hi = a[2] * W * (wide || a[2] < 1 ? 1 : 0.98) - w / 2 - 10, X = Math.max(lo, Math.min(hi, x));
        let Y = Math.max(a[1] * H + fs * 1.1, !wide && film.hud.some((o) => o.k === "score") ? H * 0.272 + fs * 1.05 : 0, y - 6 - r * Number(h?.up ?? 0)); for (const o of placed) if (X - w / 2 < o.x1 && X + w / 2 > o.x0 && Math.abs(Y - o.y) < fs) Y = o.y - fs * 1.02; placed.push({ x0: X - w / 2, x1: X + w / 2, y: Y });
        const at = gone && q.p[Math.max(0, Math.min(q.p.length - 1, Math.round((gone.f ?? 0) - s.f)))], side = !at || (at[0] - a[0]) / (a[2] - a[0]) < 0.62; // the side is chosen once, so the word never jumps over the person
        return <React.Fragment key={q.n}>
          {h && <div style={{ position: "absolute", left: X, top: Y, transform: `translate(-50%,-100%) scale(${come(h, f)})`, fontFamily, fontSize: fs, lineHeight: 1, color: gone ? "#9a95a6" : q.col === "#4b3f86" ? "#b79bff" : q.col, whiteSpace: "nowrap", ...stroke(fs) }}>{q.name.toUpperCase()}</div>}
          {gone && f - (gone.f ?? 0) < (gone.n ?? 45) && <div style={{ position: "absolute", left: side ? Math.min(Math.min(a[2] * W, W * 0.9) - base * 0.85, x + r * 1.35 + base * 0.75) : Math.max(a[0] * W + base * 0.85, x - r * 1.35 - base * 0.75), top: Math.max(y + r, H * 0.31), transform: `translate(-50%,-50%) rotate(-9deg) scale(${pop(f - (gone.f ?? 0) + 1, 6)})`, fontFamily, fontSize: base * 2.1, lineHeight: 1, color: RED, ...stroke(base * 2.1) }}>{gone.t ?? "OUT"}</div>}
        </React.Fragment>;
      })}
      {says.map((h, j) => {
        const p = P.find((q) => q.q.n === h.who); if (!p) return null;
        const fs = h.size ?? (wide ? 56 : 76), rows = (h.t ?? "").split("\n"), w = Math.max(...rows.map((q) => q.length)) * fs * 0.45 + fs * 1.1, hh = rows.length * fs * 1.05 + fs * 0.7, right = p.x < W * 0.56, low = H * (!wide && film.hud.some((q) => q.k === "score") ? 0.275 : 0.03), y0 = p.y - hh - p.r * 0.5 - (names.length ? fs : 0), side = p.r * (y0 < low ? 1.35 : 0.4), X = Math.max(12, Math.min((wide ? W : W * 0.92) - w - 12, right ? p.x + side : p.x - w - side)), Y = Math.max(low, y0), tx = p.x - X, sc = come(h, f);
        return <div key={j} style={{ position: "absolute", left: X, top: Y, width: w, height: hh, transform: `scale(${sc})`, transformOrigin: `${tx}px ${hh}px` }}>
          <svg width={w} height={hh + 60} style={{ position: "absolute", overflow: "visible" }}>
            {h.k === "say" ? <path d={`M ${cl(tx / w) * w * 0.6 + w * 0.12} ${hh - 6} L ${tx} ${hh + 44} L ${cl(tx / w) * w * 0.6 + w * 0.26} ${hh - 6} Z`} fill={CREAM} stroke={INK} strokeWidth={7} strokeLinejoin="round" /> : <>{[[0.35, 14, 13], [0.75, 36, 8]].map(([u, y, r], i2) => <circle key={i2} cx={w * 0.3 + (tx - w * 0.3) * u} cy={hh + y} r={r} fill={CREAM} stroke={INK} strokeWidth={6} />)}</>}
            <rect x={0} y={0} width={w} height={hh} rx={h.k === "say" ? 26 : hh / 2} fill={CREAM} stroke={INK} strokeWidth={7} />
            {h.k === "say" && <path d={`M ${cl(tx / w) * w * 0.6 + w * 0.12 + 5} ${hh - 6} L ${cl(tx / w) * w * 0.6 + w * 0.26 - 5} ${hh - 6}`} stroke={CREAM} strokeWidth={12} />}
          </svg>
          <div style={{ position: "absolute", width: w, top: fs * 0.32, textAlign: "center", fontFamily, fontSize: fs, lineHeight: 1.05, color: INK, whiteSpace: "pre" }}>{(h.t ?? "").toUpperCase()}</div>
        </div>;
      })}
    </>
  );
};
/** names of lanes, in the corner of their lane */
const Lanes: React.FC<{ film: StickData; f: number; W: number; H: number }> = ({ film, f, W, H }) => {
  const s = [...film.shots].reverse().find((q) => q.f <= f); if (!s?.lanes) return null;
  return <>{s.lanes.filter((l) => l.label).map((l, i) => { const t = film.tags.find((q) => q.n === l.who[0]), fs = 50; return <div key={i} style={{ position: "absolute", left: l.area[0] * W + 24, top: l.area[1] * H + 18, fontFamily, fontSize: fs, lineHeight: 1, color: t?.col ?? CREAM, ...stroke(fs) }}>{(l.label ?? "").toUpperCase()}</div>; })}</>;
};

export type StickProps = { sound?: boolean; captions?: boolean; fps?: number; plate?: "frames" | "video" | "media" };
export const StickFilm: React.FC<{ film: StickData; name: string; keys?: Record<string, string[]>; capY?: number; hud?: boolean } & StickProps> = ({ film, name, keys, capY, hud = true, sound = true, captions = true, plate }) => {
  const f = useTick(), { width: W, height: H } = useVideoConfig(), wide = W > H, is = (k: string) => film.hud.filter((h) => h.k === k && live(h, f)), p = { f, W, H, wide }, cuts = React.useMemo(() => film.shots.map((s) => s.f), [film]);
  return (
    <AbsoluteFill style={{ backgroundColor: "#0b0814" }}>
      <Plate kind={plate} src={`life/${name}.mp4`} />
      <AbsoluteFill style={{ background: wide ? "radial-gradient(115% 105% at 50% 46%, rgba(0,0,0,0) 58%, rgba(6,4,16,.50) 100%)" : "radial-gradient(125% 78% at 50% 44%, rgba(0,0,0,0) 58%, rgba(6,4,16,.50) 100%)" }} />
      {hud && <>
        <Heads film={film} {...p} />
        <Lanes film={film} {...p} />
        <Scores hs={is("score")} outs={film.hud.filter((h) => h.k === "out" && f >= (h.f ?? 0))} {...p} />
        <Bars hs={is("bar")} {...p} />
        <Dots hs={is("dots")} {...p} />
        {is("count").map((h, i) => <Count key={i} h={h} {...p} />)}
        {is("timer").map((h, i) => <Timer key={i} h={h} {...p} />)}
        {is("title").map((h, i) => <Title key={i} h={h} film={film} {...p} />)}
      </>}
      {captions && film.lines.length > 0 && <div style={{ position: "absolute", left: wide ? (W - 1040) / 2 : 0, top: 0, width: 1040, height: H }}><Captions lines={film.lines} y={capY ?? (wide ? 930 : 1370)} size={wide ? 84 : 104} cuts={cuts} keys={keys} /></div>}
      {sound && <Audio src={staticFile(`audio/${name}-mix.wav`)} />}
    </AbsoluteFill>
  );
};
