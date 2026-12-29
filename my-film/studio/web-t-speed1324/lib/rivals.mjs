// The channels we study. One file is the source: studio/knowledge/competitors.json. Middle values and comparisons are worked out here from the raw rows, so no page and no note can say another number.
import { ROOT, readJson, Bad } from "./core.mjs"; import { KEYS, STYLES, styleOfChannel } from "./styles.mjs";
const FILE = `${ROOT}/studio/knowledge/competitors.json`, DAY = { h: 1 / 24, d: 1, w: 7, mo: 30, y: 365 };
/** "1.3M" -> 1300000. YouTube rounds, so this is a rounded number too */
export const views = (v) => { const m = String(v ?? "").replace(/,/g, "").match(/([\d.]+)\s*([KMB]?)/); return m ? Math.round(m[1] * ({ K: 1e3, M: 1e6, B: 1e9 }[m[2]] || 1)) : null; };
export const days = (a) => { const m = String(a ?? "").match(/^(\d+)(h|d|w|mo|y)$/); return m ? m[1] * DAY[m[2]] : null; };
export const middle = (L) => { if (!L.length) return null; const a = [...L].sort((x, y) => x - y), m = a.length >> 1; return a.length % 2 ? a[m] : Math.round((a[m - 1] + a[m]) / 2); };
export const YOUNG = 3, MIN = 6, LAST = 30;
/** the middle of the newest 30 videos of one kind that are at least three days old. Fewer than six: no comparison */
export function compare(rows) {
  const out = {}; for (const f of ["long", "short"]) { const L = rows.filter((r) => r.f === f).map((r) => ({ ...r, n: views(r.v), d: days(r.age) })); if (!L.length) continue; const old = L.filter((r) => r.n != null && r.d >= YOUNG).slice(0, LAST), m = old.length >= MIN ? middle(old.map((r) => r.n)) : null; out[f] = { n: old.length, middle: m, young: L.length - L.filter((r) => r.d >= YOUNG).length, low: old.length ? Math.min(...old.map((r) => r.n)) : null, high: old.length ? Math.max(...old.map((r) => r.n)) : null, rows: L.map((r) => ({ t: r.t, id: r.id, v: r.v, n: r.n, age: r.age, len: r.len, young: r.d < YOUNG, x: m && r.d >= YOUNG ? +(r.n / m).toFixed(r.n / m < 1 ? 2 : 1) : null })) }; }
  return out;
}
const file = () => { const J = readJson(FILE); if (!J?.channels) throw new Bad("The notes about other channels are missing or cannot be read (studio/knowledge/competitors.json)", 404); return J; };
const main = (c) => (c.long && (!c.short || c.long.n >= c.short.n) ? "long" : "short");
export function list() {
  const J = file(), C = J.channels.map((c) => { const k = compare(c.rows), f = main(k), b = k[f]; return { c, k, f, b }; });
  const out = C.flatMap(({ c, k }) => Object.entries(k).flatMap(([f, x]) => x.rows.filter((r) => r.x >= 3 && r.t).map((r) => ({ ...r, f, by: c.id, name: c.name, style: styleOfChannel(c.id, c.style), subs: c.subs, middle: x.middle })))).sort((a, b) => b.x - a.x);
  return { updated: J.updated, /* followed every morning at 4:00, but nobody wrote their numbers down here yet */ follow: STYLES.flatMap((s) => s.follow.filter((c) => !J.channels.some((x) => x.id === c.id)).map((c) => ({ id: c.id, name: c.name, handle: c.handle, style: s.key }))), channels: C.map(({ c, f, b }) => ({ id: c.id, name: c.name, group: c.group, line: c.line, style: styleOfChannel(c.id, c.style), subs: c.subs, videos: c.videos, kind: c.kind, read: c.read, main: f, n: b?.n ?? 0, middle: b?.middle ?? null, high: b?.high ?? null, low: b?.low ?? null, looked: c.looks.length })), /* the 24 strongest of each animation type, so block films do not push the others off the page */ breakouts: KEYS.flatMap((s) => out.filter((v) => v.style === s).slice(0, 24)).sort((a, b) => b.x - a.x), niches: J.niches, hooks: J.hooks.map((h) => ({ ...h, name: J.channels.find((c) => c.id === h.by)?.name || h.by })), gaps: J.gaps, recommend: J.recommend, sources: J.sources, history: J.history };
}
export function one(id) { const c = file().channels.find((x) => x.id === id); if (!c) throw new Bad("This channel is not in the notes", 404); const { rows, ...r } = c, k = compare(rows); return { ...r, style: styleOfChannel(c.id, c.style), main: main(k), formats: k, updated: file().updated }; }
