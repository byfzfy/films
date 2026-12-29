// Analytics: how a number is asked for, written and explained. A number is always a figure { v, kind, source, from, to, at, state, why, text } (research/speed-analytics/CONTRACT.md).
// Not known is never 0. "Read just now" and "counted up to December 21" are two different things and are always said apart.
import { useEffect, useRef, useState } from "react";
import { Popover } from "radix-ui";
import { ArrowDownRight, ArrowUpRight, RefreshCw } from "lucide-react";
import { ago, api, useApp, useData, useLive } from "../kit.jsx";
import { Btn, Dialog, Icon, Seg, Select, useSmall } from "../ui.jsx";
import { Loading, N, day, money, useKeep, useTick } from "../pages/parts.jsx";
import "../css/analytics.css";

// ---- time
export const RANGES = [["today", "Today"], ["yesterday", "Yesterday"], ["60m", "Last 60 minutes"], ["24h", "Last 24 hours"], ["48h", "Last 48 hours"], ["7d", "Last 7 days"], ["28d", "Last 28 days"], ["90d", "Last 90 days"], ["365d", "Last 365 days"], ["all", "Lifetime"], ["custom", "Choose dates"]];
const iso = (t) => new Date(t).toLocaleDateString("en-CA"), PRIOR = { today: "yesterday", yesterday: "the day before", "60m": "the hour before", "24h": "the 24 hours before", "48h": "the 48 hours before", "7d": "the 7 days before", "28d": "the 28 days before", "90d": "the 90 days before", "365d": "the 365 days before", custom: "the same number of days before" };
export const prior = (k) => PRIOR[k] || "the time before";
/** the chosen time stays for every tab, and on this device */
export function useWhen() {
  const [w, set] = useKeep("an-when", { k: "28d" }), ok = RANGES.some(([k]) => k === w?.k) ? w : { k: "28d" }, [a, b] = [ok.from, ok.to].sort();
  return [ok, set, ok.k === "custom" ? `range=custom&from=${a}&to=${b}` : `range=${ok.k}`];
}
export function When({ w, set }) {
  const today = iso(Date.now()), one = (k, n) => <label>{n}<input className="u-in" type="date" value={w[k] || ""} max={today} onChange={(e) => e.target.value && set({ ...w, [k]: e.target.value })} /></label>;
  return <div className="an-when"><Select label="Time" value={w.k} go={(k) => set(k === "custom" ? { k, from: w.from || iso(Date.now() - 14 * 864e5), to: w.to || today } : { ...w, k })} list={RANGES} />{w.k === "custom" && <div className="dates">{one("from", "From")}{one("to", "To")}</div>}</div>;
}

// ---- where the numbers come from: the newest reading of each source, from whatever page read it last
let F = {}; const hear = new Set(), told = (L) => { const n = { ...F }; let new_ = false; for (const f of L || []) if (f?.source && !(n[f.source]?.at > f.at)) { n[f.source] = f; new_ = true; } if (new_) { F = n; hear.forEach((f) => f(n)); } };
const useFresh = () => { const [f, set] = useState(F); useEffect(() => { hear.add(set); set(F); return () => hear.delete(set); }, []); return f; };
addEventListener("forget", () => { F = {}; });

/** asks for one answer. The old one stays (dimmed) until the new one is there, so nothing jumps. every: ask again by itself while the page is looked at */
export function useAn(name, every) {
  const [d, load, err] = useData(name, ["again"]), was = useRef(null), t = useRef(); if (d) was.current = d;
  useLive((m) => { if ((m.type === "sync" && !m.data?.busy) || m.type === "audience") { clearTimeout(t.current); t.current = setTimeout(load, 300); } });
  useEffect(() => () => clearTimeout(t.current), []); useEffect(() => { told(d?.fresh); }, [d]);
  useEffect(() => { if (!every) return; const i = setInterval(() => document.visibilityState === "visible" && load(), every); return () => clearInterval(i); }, [every, load]);
  return { d: d || (err ? null : was.current), load, e: d ? null : err, late: d ? err : null, old: !d && !err && !!was.current };
}
/** loading, a clear message, or the page. While other days are being fetched the old numbers are dimmed and say so to a screen reader */
export const Got = ({ q, rows, children }) => !q.d ? <Loading e={q.e === "not found" ? "This part of the website is not there yet. It comes with the next update." : q.e} again={q.load} rows={rows} />
  : <div className={`pg-stack an-got${q.old ? " old" : ""}`} aria-busy={q.old}>{q.late && <p className="pg-src" role="status">The newest numbers could not be loaded. These are the last ones that arrived.</p>}{children(q.d)}</div>;

// ---- how a number is written
const one = (x) => (+x).toLocaleString(undefined, { maximumFractionDigits: 1 }), secs = (s) => (s < 60 ? `${one(s)} s` : `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, "0")} min`);
export const hours = (m) => (m == null ? null : m > 0 && m < 1 ? "under 1 min" : Math.abs(m) < 60 ? `${Math.round(m)} min` : `${Math.abs(m) < 6e4 ? one(m / 60) : N(m / 60)} h`);
const PCT = ["avg_pct", "stayed", "swiped", "ctr", "first30", "newV", "casual", "regular", "pct"];
export const write = (v, k) => (v == null ? null : k === "minutes" ? hours(v) : k === "avg_s" || k === "seconds" ? secs(v) : PCT.includes(k) ? `${one(v)}%` : k === "revenue" ? money(v) : k === "subs_net" ? `${v > 0 ? "+" : ""}${N(v)}` : k === "per1000" ? one(v) : N(v));
/** YouTube's own words ("28.8K") when it rounds; a time is always written in hours */
export const say = (f, k) => (f?.v == null ? null : f.text && k !== "minutes" ? f.text : write(f.v, k));
/** an answer that was kept on this device may say "live" long after it was: that word is only used for the first 15 minutes */
export const stateOf = (f) => (f.v == null ? "none" : f.state === "live" && Date.now() - f.at > 9e5 ? "updated" : f.state || "updated");
const WORD = { live: "Live", updated: "Updated", processing: "Processing", delayed: "Delayed", none: "No data" };
const when = (x) => (typeof x === "number" ? new Date(x).toLocaleString([], { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" }) : day(x)), upto = (f) => (typeof f.to === "string" ? f.to : null);
export const label = (f) => { const s = stateOf(f); return s === "none" ? "No data" : s === "live" ? (f.at && Date.now() - f.at > 9e4 ? `Live, ${ago(f.at)}` : "Live") : upto(f) ? `${WORD[s]}, to ${day(upto(f))}` : `${WORD[s]} ${ago(f.at)}`; };
/** numbers that only YouTube Studio shows have their own newest day */ const STUDIO = ["stayed", "swiped", "impressions", "ctr", "unique"];
export const Upto = ({ f, k }) => (STUDIO.includes(k) && f?.v != null && upto(f) ? <small className="an-to">to {day(upto(f))}</small> : null);
export const State = ({ f }) => <span className={`an-state ${stateOf(f)}`}><i />{label(f)}</span>;

// ---- press any number to see where it comes from. One window for all of them, so a table with 200 numbers stays quick
let open_ = () => {}; const KIND = { exact: "Exact", rounded: "Rounded by YouTube", preliminary: "First count, it can still change", estimate: "An estimate" };
const SAYS = { live: () => "Counted right now", updated: (f) => (upto(f) ? `The newest day in it is ${day(upto(f))}` : "Read a little while ago"), processing: () => "YouTube is still counting these days", delayed: (f) => `YouTube is behind: the newest day it has reported${upto(f) ? ` is ${day(upto(f))}` : " is older than yesterday"}`, none: () => "Not known" };
export const ask = (f, k, name) => (e) => open_({ f, k, name, el: e.currentTarget });
function Where({ f, k }) {
  const s = stateOf(f), L = [["From", f.source || "Not known"], f.v != null && ["Covers", f.from && f.to ? (f.from === f.to ? when(f.from) : `${when(f.from)} to ${when(f.to)}`) : f.to ? `Up to ${when(f.to)}` : "Everything up to the reading"], f.v != null && ["Days", SAYS[s](f)], f.at && [f.v == null ? "Last looked" : "Read", `${ago(f.at)}, ${when(f.at)}`], f.v != null && f.kind && ["Exactness", KIND[f.kind] || f.kind]].filter(Boolean);
  return <div className="an-where"><p className="big">{say(f, k) ?? "No data"}</p>{f.why && <p className="why">{f.why}.</p>}<dl>{L.map(([a, b]) => <div key={a}><dt>{a}</dt><dd>{b}</dd></div>)}</dl>
    {f.also?.length > 0 && <div className="also"><h3>Other sources say</h3>{f.also.map((x, i) => <p key={i}><b>{say(x, k) ?? "No data"}</b> {x.source}{KIND[x.kind] ? `, ${KIND[x.kind][0].toLowerCase()}${KIND[x.kind].slice(1)}` : ""}{upto(x) ? `, to ${day(upto(x))}` : ""}, read {ago(x.at)}</p>)}</div>}</div>;
}
/** stands once on every page with numbers */
export function WhereHost() {
  const [o, set] = useState(null), small = useSmall(), shut = useRef({}), mine = useRef(); useEffect(() => { const f = mine.current = (x) => { if (shut.current.el === x.el && Date.now() - shut.current.t < 350) return; set(x); }; open_ = f; return () => { if (open_ === f) open_ = () => {}; }; }, []);
  const close = () => { shut.current = { el: o?.el, t: Date.now() }; set(null); }; if (!o) return null;
  if (small) return <Dialog sheet title={o.name || "Where this comes from"} close={close}><Where {...o} /></Dialog>;
  return <Popover.Root open onOpenChange={(x) => !x && close()}><Popover.Anchor virtualRef={{ current: o.el }} /><Popover.Portal><Popover.Content className="pg-pop an-pop" side="bottom" align="start" sideOffset={6} collisionPadding={12} aria-label={`Where ${o.name || "this number"} comes from`} onCloseAutoFocus={(e) => { e.preventDefault(); o.el?.focus?.({ preventScroll: true }); }}><h3 className="u-h3">{o.name}</h3><Where {...o} /></Popover.Content></Popover.Portal></Popover.Root>;
}
/** a number inside a sentence or a table */
export const Num = ({ f, k, name, strong }) => { const v = f && say(f, k); return <button type="button" className={`an-num${v == null ? " none" : ""}${strong ? " strong" : ""}`} onClick={ask(f || { v: null, why: "This was not in the answer" }, k, name)} aria-label={`${name}: ${v ?? "No data"}. Where it comes from`}>{v ?? "No data"}</button>; };
/** up or down against the time before. From almost nothing a percentage says nothing, so the old number is named instead */
export function Change({ c, w }) {
  const { now, before: b, change: x, k } = c; if (now?.v == null || b?.v == null) return null; const from = write(b.v, k); if (x == null || Math.abs(x) > 400 || b.v < 100) /* "up 68754%" says nothing: from a small number we write the number itself */ return <small className="an-ch">{from} in {prior(w)}</small>;
  if (Math.abs(x) < 0.5) return <small className="an-ch">The same as {prior(w)}</small>; const up = x > 0;
  return <small className="an-ch"><b className={up ? "u-ok" : "u-bad"}><Icon i={up ? ArrowUpRight : ArrowDownRight} />{up ? "Up" : "Down"} {Math.round(Math.abs(x))}%</b> from {prior(w)}</small>;
}
/** one number on its own: name, value, change, and how fresh it is. The whole card can be pressed */
export const Card = ({ c, w, big }) => { const f = c.now || {}, v = say(f, c.k); return <button type="button" className={`an-card${big ? " big" : ""}`} onClick={ask(f, c.k, c.name)}><span className="n">{c.name}</span><b className={v == null ? "none" : ""}>{v ?? "No data"}</b>{c.k === "subs_net" && f.why && v != null ? <small className="an-ch">{f.why}</small> : <Change c={c} w={w} />}{v == null ? <small className="an-ch">{f.why || "Not known"}</small> : <State f={f} />}</button>; };
export const Cards = ({ L, w, big }) => <div className={`an-cards${big ? " big" : ""}`}>{L.map((c) => <Card key={c.k} c={c} w={w} big={big} />)}</div>;
/** the numbers that nobody has for this time: one line for each reason, instead of a wall of empty cards */
export function Unknown({ L }) {
  if (!L.length) return null; const M = new Map(); for (const c of L) { const y = c.now?.why || c.why || "Not known"; M.set(y, [...(M.get(y) || []), c.name]); }
  return <ul className="an-unknown">{[...M].map(([y, n]) => <li key={y}><b>{n.join(", ")}</b><span>{y}.</span></li>)}</ul>;
}
export const split = (cards, first) => { const by = new Map((cards || []).map((c) => [c.k, c])), top = first.map((k) => by.get(k)).filter(Boolean), rest = (cards || []).filter((c) => !first.includes(c.k)); return { by, top, more: rest.filter((c) => c.now?.v != null), none: rest.filter((c) => c.now?.v == null) }; };

// ---- the head of the page: each source with its newest day, and the button
const ORDER = ["YouTube Studio", "YouTube reports", "YouTube counters", "Our own reads"], NAME = { "YouTube counters": "Live counters" };
export function Sources({ s, live, children }) {
  const L = useFresh(), { say: tell } = useApp(), [sync, setSync] = useState(null), [r, setR] = useState(null), sent = useRef(0); useTick(2e4); useLive((m) => m.type === "sync" && setSync(m.data));
  const busy = sync?.busy ?? s?.busy, at = L["YouTube counters"]?.at, count = () => { if (document.visibilityState !== "visible" || Date.now() - sent.current < 55e3) return; sent.current = Date.now(); api("an-refresh", { what: "counters" }).catch(() => {}); };
  // opening the page and staying on it reads the public counters again. YouTube Studio is only read when the button is pressed or the server decides it
  useEffect(() => { if (!at) return; const f = () => Date.now() - Math.max(at, sent.current) > (live ? 55e3 : 3e5) && count(); f(); const i = setInterval(f, 15e3); return () => clearInterval(i); }, [at, live]);
  const now = async () => { const x = await api("an-refresh", { what: "all" }); setR(x); if (!x.started?.length) tell(x.waiting?.[0]?.why || "Nothing to read right now"); };
  return <div className="an-fresh"><ul>{ORDER.filter((n) => L[n]).map((n) => { const f = L[n], st = stateOf({ ...f, v: 1 }), d = typeof f.to === "string" ? f.to : null; return <li key={n} title={f.why || undefined}><i className={`an-dot ${st}`} /><b>{NAME[n] || n}</b><span>{st === "live" ? "Live" : d ? <>Days up to <em>{day(d)}</em></> : f.at ? WORD[st] : "Not read yet"}</span>{f.at ? <small>read {ago(f.at)}</small> : null}</li>; })}{!Object.keys(L).length && <li><i className="an-dot" /><span>Reading…</span></li>}</ul>
    <div className="go"><Btn icon={RefreshCw} disabled={busy} do={now}>{busy ? "Reading" : "Refresh now"}</Btn>{children}</div>
    {(busy || r?.waiting?.length > 0) && <p className="pg-src" role="status">{busy ? `${sync?.step || s?.step || "Reading YouTube"}…` : r.waiting.map((x) => `${{ studio: "YouTube Studio", reports: "YouTube reports", counters: "Live counters" }[x.what] || x.what}: ${x.why}`).join(". ")}</p>}</div>;
}
/** a few choices next to each other; on a phone, where they would not all fit, as a list */
export const Pick = (p) => (useSmall() ? <Select label={p.label} value={p.now} go={p.go} list={p.list} /> : <Seg {...p} />);
export const useStable = (f) => { const r = useRef(f); r.current = f; const [g] = useState(() => (...a) => r.current?.(...a)); return g; };
