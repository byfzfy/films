// Small parts that several pages share: page frame, loading, facts, rows, charts. Charts follow one rule set: one axis, one colour for one series, hover and arrow keys, and a table next to it.
import { useEffect, useLayoutEffect, useRef, useState } from "react";
import { ArrowLeft, RefreshCw, TriangleAlert } from "lucide-react";
import { mmss } from "../kit.jsx";
import { Btn, Dialog, Empty, Icon } from "../ui.jsx";

export const N = (x) => (x == null ? null : Math.round(x).toLocaleString());
export const day = (d) => new Date(d + "T12:00:00Z").toLocaleDateString(undefined, { day: "numeric", month: "short", timeZone: "UTC" });
export const date = (t) => new Date(t).toLocaleDateString(undefined, { day: "numeric", month: "short", year: "numeric" });
export const money = (x) => `$${(+x).toFixed(2)}`;

/** title, one line of help, buttons. back: [text, action] */
/** on a phone the first line stays at the top while the page scrolls: the title, or the way back with the title below it */
export const Page = ({ t, sub, back, wide, slim, actions, className = "", children }) => (
  <div className={`pg${wide ? " wide" : ""}${slim ? " slim_" : ""}${back ? " has-back" : ""} ${className}`}>
    {!back && <div className="pg-top" aria-hidden="true">{t}</div>}
    {back && <button className="pg-back" onClick={back[1]}><Icon i={ArrowLeft} />{back[0]}</button>}
    <header className="pg-head"><div className="u-grow"><h1 className="u-h1">{t}</h1>{sub && <p>{sub}</p>}</div>{actions && <div className="pg-acts">{actions}</div>}</header>
    {children}
  </div>
);
/** grey shapes while something loads; a clear message and a button when it did not work */
export const Loading = ({ e, again, rows = 3 }) => e
  ? <Empty icon={TriangleAlert} title="This could not be loaded"><p>{/fetch|network/i.test(e) ? "Your computer does not answer. Is it on, and on the same Wi-Fi?" : e}</p>{again && <Btn icon={RefreshCw} onClick={again}>Try again</Btn>}</Empty>
  : <div className="pg-wait" role="status" aria-label="Loading">{Array.from({ length: rows }, (_, i) => <div key={i} className="u-skel" style={{ height: i ? 88 : 180 }} />)}</div>;
export const Fact = ({ n, v, sub, big }) => <div className="pg-fact"><dt>{n}</dt><dd className={v == null ? "none" : big ? "big" : ""}>{v ?? "No data"}</dd>{sub && <small>{sub}</small>}</div>;
export const Facts = ({ children }) => <dl className="pg-facts">{children}</dl>;
export const Panel = ({ t, end, sub, children, className = "" }) => <section className={`u-panel pg-panel ${className}`}>{(t || end) && <header><h2 className="u-h2 u-grow">{t}</h2>{end}</header>}{sub && <p className="pg-sub">{sub}</p>}{children}</section>;
export const Note = ({ s = "warn", icon = TriangleAlert, children }) => <div className={`pg-note ${s}`} role="status"><Icon i={icon} /><div>{children}</div></div>;
/** one question before something that is hard to take back */
export const Ask = ({ t, yes, danger, icon, act, close, ok, children }) => <Dialog title={t} close={close} foot={<><Btn onClick={close}>Cancel</Btn><Btn kind={danger ? "danger" : "main"} icon={icon} ok={ok} do={async () => { await act(); close(); }}>{yes}</Btn></>}>{children}</Dialog>;
export function useKeep(k, first) { const [v, set] = useState(() => { try { return JSON.parse(localStorage.getItem(`pg-${k}`)) ?? first; } catch { return first; } }); return [v, (x) => { set(x); try { localStorage.setItem(`pg-${k}`, JSON.stringify(x)); } catch { /* private window */ } }]; }

// ---- charts
const BLUE = "#3987e5", BLUE2 = "#6aa8f0", GRID = "#292e39", TEXT = "#929aaa", SURFACE = "#14171e";
function useWidth(min = 240) { const box = useRef(), [w, set] = useState(640); useLayoutEffect(() => { if (!box.current) return; const f = () => box.current && set(Math.max(min, box.current.clientWidth)), o = new ResizeObserver(f); f(); o.observe(box.current); return () => o.disconnect(); }, []); return [box, w]; }
const short = (g) => (g >= 1e6 ? `${+(g / 1e6).toFixed(2)}M` : g >= 1e4 ? `${+(g / 1e3).toFixed(1)}K` : g.toLocaleString());
const Bubble = ({ x, W, children }) => <div className="pg-bubble" style={x > W / 2 ? { right: W - x + 12 } : { left: x + 12 }}>{children}</div>;
const steps = (h, set, n) => (e) => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (!d) return; e.preventDefault(); set(h == null ? (d > 0 ? 0 : n - 1) : Math.max(0, Math.min(n - 1, h + d))); };

/** numbers over time: columns for daily reports, a line for a counter that only grows */
export function Plot({ d, name }) {
  const [box, W] = useWidth(), [h, setH] = useState(null), H = W < 520 ? 200 : 260, P = d.points, reads = d.kind === "reads", val = (q) => (reads ? q.total : q.add);
  const lo = reads ? Math.min(...P.map(val)) : 0, hi = Math.max(...P.map(val)), raw = Math.max(1, hi - lo) / 4, mag = 10 ** Math.floor(Math.log10(raw)), st = Math.max(1, [1, 2, 2.5, 5, 10].map((m) => m * mag).find((m) => m >= raw));
  const y0 = Math.floor(lo / st) * st, y1 = Math.max(y0 + st, Math.ceil(hi / st) * st), L = 48, R = 8, T = 10, B = 26, t0 = P[0].t, t1 = P.at(-1).t, bars = !reads && P.length <= 92, bw = (W - L - R) / P.length;
  const x = (q, i) => (bars ? L + bw * (i + 0.5) : L + ((q.t - t0) / Math.max(1, t1 - t0)) * (W - L - R)), y = (v) => T + (1 - (v - y0) / (y1 - y0)) * (H - T - B), G = []; for (let g = y0; g <= y1 + 1e-6; g += st) G.push(g);
  const at = (e) => { const px = e.clientX - e.currentTarget.getBoundingClientRect().left; let b = 0; P.forEach((q, i) => Math.abs(x(q, i) - px) < Math.abs(x(P[b], b) - px) && (b = i)); setH(b); };
  const n = Math.min(P.length, W < 460 ? 3 : W < 800 ? 5 : 7), ticks = Array.from({ length: n }, (_, i) => Math.round((i * (P.length - 1)) / Math.max(1, n - 1))), lab = (q) => (q.day ? day(q.day) : new Date(q.t).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })), k = h == null ? null : P[Math.min(h, P.length - 1)], w = Math.max(1, Math.min(24, bw - 2));
  const col = (q, i) => { const a = y(q.add), z = y(0), r = Math.min(4, z - a, w / 2), l = x(q, i) - w / 2; return `M${l} ${z}V${a + r}q0 ${-r} ${r} ${-r}h${w - 2 * r}q${r} 0 ${r} ${r}V${z}z`; };
  return <div ref={box} className="pg-plot"><svg width={W} height={H} role="img" tabIndex="0" aria-label={`Chart of ${name}. Use the arrow keys to read it, or open the table.`} onPointerMove={at} onPointerDown={at} onPointerLeave={(e) => e.pointerType === "mouse" && setH(null)} onBlur={() => setH(null)} onKeyDown={steps(h, setH, P.length)}>
    {G.map((g) => <g key={g}><line x1={L} x2={W - R} y1={y(g)} y2={y(g)} stroke={GRID} /><text x={L - 8} y={y(g) + 4} fontSize="12" textAnchor="end" fill={TEXT}>{short(g)}</text></g>)}
    {ticks.map((i, j) => <text key={j} x={x(P[i], i)} y={H - 6} fontSize="12" textAnchor={j === 0 && !bars ? "start" : j === n - 1 ? "end" : "middle"} fill={TEXT}>{lab(P[i])}</text>)}
    {bars ? P.map((q, i) => q.add > 0 && <path key={i} d={col(q, i)} fill={i === h ? BLUE2 : BLUE} />) : <polyline points={P.map((q, i) => `${x(q, i)},${y(val(q))}`).join(" ")} fill="none" stroke={BLUE} strokeWidth="2" strokeLinejoin="round" strokeLinecap="round" />}
    {k && !bars && <><line x1={x(k, h)} x2={x(k, h)} y1={T} y2={H - B} stroke={TEXT} strokeOpacity=".5" /><circle cx={x(k, h)} cy={y(val(k))} r="5" fill={BLUE} stroke={SURFACE} strokeWidth="2" /></>}
  </svg>{k && <Bubble x={x(k, h)} W={W}><b>{N(val(k))}</b> {reads ? "views in total" : name}<small>{k.day ? day(k.day) : new Date(k.t).toLocaleString()}{reads && k.add != null ? `, +${N(k.add)} since the read before` : ""}</small></Bubble>}</div>;
}
export const near = (D, t) => D.reduce((a, p) => (Math.abs(p[0] - t) < Math.abs(a[0] - t) ? p : a));
/** who is still watching, over the length of one video. Hover to read it, press to jump there */
export function Curve({ D, L, now = 0, seek }) {
  const [box, W] = useWidth(), [h, setH] = useState(null), H = W < 520 ? 180 : 220, l = 44, r = 10, t = 10, b = 26, mx = Math.max(100, Math.ceil(Math.max(...D.map((d) => d[1])) / 20) * 20), x = (s) => l + (s / L) * (W - l - r), y = (v) => t + (1 - v / mx) * (H - t - b), pt = h == null ? near(D, now) : D[Math.min(h, D.length - 1)], every = (L > 300 ? 60 : L > 100 ? 30 : L > 40 ? 10 : 5) * (W < 460 ? 2 : 1);
  const at = (e) => { const q = e.currentTarget.getBoundingClientRect(); return Math.max(0, Math.min(L, ((e.clientX - q.left - l) / (W - l - r)) * L)); }, line = D.map((d) => `${x(d[0])},${y(d[1])}`).join(" ");
  return <div ref={box} className="pg-plot"><svg width={W} height={H} role="img" tabIndex="0" aria-label="Share of viewers still watching, over the length of the video. Use the arrow keys to read it." style={{ cursor: seek ? "pointer" : "crosshair" }} onPointerMove={(e) => setH(D.indexOf(near(D, at(e))))} onPointerLeave={() => setH(null)} onBlur={() => setH(null)} onKeyDown={steps(h, setH, D.length)} onClick={(e) => seek?.(at(e))}>
    {[0, 50, 100, ...(mx > 120 ? [mx] : [])].map((g) => <g key={g}><line x1={l} x2={W - r} y1={y(g)} y2={y(g)} stroke={GRID} /><text x={l - 8} y={y(g) + 4} textAnchor="end" fontSize="12" fill={TEXT}>{g}%</text></g>)}
    {Array.from({ length: Math.floor(L / every) + 1 }, (_, i) => <text key={i} x={x(i * every)} y={H - 6} textAnchor="middle" fontSize="12" fill={TEXT}>{mmss(i * every)}</text>)}
    <polygon points={`${x(D[0][0])},${y(0)} ${line} ${x(D.at(-1)[0])},${y(0)}`} fill={BLUE} fillOpacity=".1" /><polyline points={line} fill="none" stroke={BLUE} strokeWidth="2" strokeLinejoin="round" strokeLinecap="round" />
    <line x1={x(pt[0])} x2={x(pt[0])} y1={t} y2={H - b} stroke={TEXT} strokeOpacity=".6" /><circle cx={x(pt[0])} cy={y(pt[1])} r="5" fill={BLUE} stroke={SURFACE} strokeWidth="2" />
  </svg><Bubble x={x(pt[0])} W={W}><b>{pt[1]}%</b> still watching<small>at {mmss(pt[0])}</small></Bubble></div>;
}
/** bars that lie down, with the value behind each. mean: [value, name] draws a dashed line */
export const Bars = ({ L, max = 100, unit = "%", mean, go }) => <div className="pg-bars" style={mean ? { "--mean": mean[0] / max } : undefined}>
  {mean && <div className="mean"><span /><div><i>{mean[1]}</i></div><span /></div>}
  {L.map((v) => { const In = go && v.id ? "button" : "div"; return <In key={v.id || v.n} className="row_" title={v.tip} onClick={go && v.id ? () => go(v.id) : undefined}><span className="n">{v.n}</span><span className="t"><i style={{ width: `${(100 * v.v) / max}%` }} />{mean && <em />}</span><b className="u-num">{v.v}{unit}</b></In>; })}
</div>;
/** wraps wide tables so only the table scrolls, never the page */
export const Table = ({ head, children, max }) => <div className="pg-table" tabIndex="0" role="region" aria-label="Table" style={max ? { maxHeight: max } : undefined}><table><thead><tr>{head.map(([n, num], i) => <th key={i} className={num ? "num" : ""}>{n}</th>)}</tr></thead><tbody>{children}</tbody></table></div>;
/** a row of tabs that is wider than the phone: keeps the chosen one in sight */
export function useTabSeen(now) { useEffect(() => { const b = document.querySelector(".pg .u-tabs [aria-selected=true]"), r = b?.parentElement; if (r && r.scrollWidth > r.clientWidth) r.scrollLeft = b.offsetLeft - r.offsetLeft - (r.clientWidth - b.offsetWidth) / 2; }, [now]); }
/** draws the part again every ms, for clocks */
export function useTick(ms = 1000) { const [, t] = useState(0); useEffect(() => { const i = setInterval(() => t((x) => x + 1), ms); return () => clearInterval(i); }, [ms]); }
