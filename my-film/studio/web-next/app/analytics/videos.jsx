// The videos: Content (every video, sorted as you like), Shorts, Long videos, Engagement and Compare. Shorts and long videos are never mixed in one average.
import { useMemo, useState } from "react";
import { ArrowDown, ArrowUp, Check, Plus, Trophy, X } from "lucide-react";
import { ago, mmss, useApp } from "../kit.jsx";
import { Btn, Dialog, Empty, Icon, SearchBox, Section, Seg, Select, useSmall } from "../ui.jsx";
import { Panel, date, useKeep } from "../pages/parts.jsx";
import { Cards, Got, Num, State, Upto, Pick, Unknown, ask, say, split, useAn } from "./data.jsx";
import { BAD, CAT, ChartCard, GOOD, Race, Shares, Whole } from "./charts.jsx";

import { Keeps } from "./video.jsx";

const COLS = [["views", "Views"], ["hour", "Last hour"], ["perDay", "Views a day"], ["minutes", "Watch time"], ["avg_pct", "Watched"], ["stayed", "Stayed"], ["likes", "Likes"], ["comments", "Comments"], ["shares", "Shares"], ["subs", "Subscribers"], ["per1000", "Subs per 1,000"]], LONGER = { avg_pct: "Average percentage watched", stayed: "Stayed to watch", per1000: "Subscribers per 1,000 views", hour: "Views in the last hour" };
const nameOf = (k) => LONGER[k] || COLS.find(([x]) => x === k)?.[1] || k;
const by = (k, up) => (a, b) => { const x = k === "published" ? a.published : a[k]?.v, y = k === "published" ? b.published : b[k]?.v; if (x == null || y == null) return (x == null) - (y == null) || b.published - a.published; return up ? x - y : y - x; };
export const Thumb = ({ v }) => <span className={`an-th${v.short ? " short" : ""}`}><img alt="" loading="lazy" decoding="async" src={v.thumb} />{v.seconds > 0 && <i className="u-num">{mmss(v.seconds)}</i>}</span>;
/** a table on the computer, cards on the phone. Every number can be pressed */
export function Rows({ rows, search, kind }) {
  const { go } = useApp(), small = useSmall(), [o, set] = useKeep("an-sort", { k: "published", up: false }), [t, setT] = useState(""), [n, more] = useState(20), [what, setW] = useState("all"), L = useMemo(() => rows.filter((r) => (what === "all" || (what === "short") === !!r.short) && r.title.toLowerCase().includes(t.toLowerCase())).sort(by(o.k, o.up)), [rows, what, t, o.k, o.up]);
  const flip = (k) => set({ k, up: o.k === k ? !o.up : false }), Arrow = o.up ? ArrowUp : ArrowDown, th = (k, w, num) => <th key={k} className={num ? "num" : ""} aria-sort={o.k === k ? (o.up ? "ascending" : "descending") : "none"}><button onClick={() => flip(k)} title={LONGER[k]}>{w}{o.k === k && <Icon i={Arrow} />}</button></th>;
  const sub = (v) => `${v.published ? ago(v.published) : "Date not known"}${kind ? "" : v.short ? ", Short" : ", long"}`;
  return <><div className="pg-bar an-tools">{search && <SearchBox value={t} go={setT} label="Search by title" />}{!kind && <Seg label="Kind" now={what} go={setW} list={[["all", "All"], ["short", "Shorts"], ["long", "Long videos"]]} />}{small && <><Select label="Sort by" value={o.k} go={(k) => set({ k, up: false })} list={[["published", "Newest first"], ...COLS.map(([k]) => [k, nameOf(k)])]} /><Btn icon={Arrow} tip={o.up ? "Smallest first" : "Biggest first"} onClick={() => set({ ...o, up: !o.up })} /></>}</div>
    {!L.length ? <p className="pg-none">{t ? "No video has that title." : "No video here for this time."}</p> : small ? <ul className="an-vcards">{L.slice(0, n).map((v) => { const top = [...new Set([o.k === "published" ? "views" : o.k, "views", "minutes", "avg_pct", "likes", "subs"])].slice(0, 4); return <li key={v.id}><button className="open" onClick={() => go("yt", v.id)}><Thumb v={v} /><span><b>{v.title}</b><small>{sub(v)}</small></span></button><dl>{top.map((k) => <div key={k}><dt>{nameOf(k).replace("Average percentage watched", "Watched")}</dt><dd><Num f={v[k]} k={k} name={nameOf(k)} strong={k === top[0]} /><Upto f={v[k]} k={k} /></dd></div>)}</dl></li>; })}</ul>
      : <div className="pg-table an-table" tabIndex="0" role="region" aria-label="Table of videos"><table><thead><tr>{th("published", "Video")}{COLS.map(([k, w]) => th(k, w, 1))}</tr></thead><tbody>{L.slice(0, n).map((v) => <tr key={v.id}><td><button className="open" onClick={() => go("yt", v.id)}><Thumb v={v} /><span><b>{v.title}</b><small>{sub(v)}</small></span></button></td>{COLS.map(([k]) => <td key={k} className="num"><Num f={v[k]} k={k} name={nameOf(k)} /><Upto f={v[k]} k={k} /></td>)}</tr>)}</tbody></table></div>}
    {L.length > n && <div><Btn onClick={() => more(n + 40)}>Show more, {L.length - n} left</Btn></div>}</>;
}
export function Content({ q }) {
  const A = useAn(`an-content?${q}`), { go } = useApp();
  return <Got q={A}>{(d) => { const M = new Map(d.rows.map((r) => [r.id, r])), B = Object.entries(d.best || {}).filter(([, b]) => b?.id); return <>{B.length > 0 && <Panel t="The best ones"><ul className="an-best">{B.map(([n, b]) => <li key={n}><button onClick={() => go("yt", b.id)}>{M.get(b.id) ? <Thumb v={M.get(b.id)} /> : <Icon i={Trophy} />}<span><small className="k">{n}</small><b>{M.get(b.id)?.title || b.title || "Open the video"}</b><small>{b.why}</small></span></button></li>)}</ul></Panel>}<Panel t="Every video"><Rows rows={d.rows} search /></Panel></>; }}</Got>;
}

/** what a viewer did with a video, against its views. Our own sum of YouTube's numbers, only when all of them are known */
const act = (r) => { const L = [r.likes, r.comments, r.views]; if (L.some((x) => x?.v == null) || r.views.v < 100) return null; return { v: (1000 * (r.likes.v + r.comments.v + (r.shares?.v || 0))) / r.views.v, kind: r.shares?.v == null ? "preliminary" : "exact", source: "YouTube counters", at: r.views.at, state: r.views.state, why: `Our own sum: ${r.likes.v} likes, ${r.comments.v} comments and ${r.shares?.v ?? "an unknown number of"} shares for ${r.views.v.toLocaleString()} views` }; };
const RANK = [["keep", "Retention", (r) => r.avg_pct, "avg_pct", "Average percentage watched. Above 100% means people watched it again."], ["act", "Engagement", act, "per1000", "Likes, comments and shares per 1,000 views. Videos under 100 views are left out."], ["subs", "Subscribers", (r) => r.per1000, "per1000", "New subscribers per 1,000 views."], ["views", "Views", (r) => r.views, "views", "Views in the chosen time."]];
export function Ranking({ rows, first = "keep", t }) {
  const { go } = useApp(), [k, set] = useState(first), [, name, f, unit, why] = RANK.find((x) => x[0] === k), L = rows.map((r) => ({ r, f: f(r) })).filter((x) => x.f?.v != null).sort((a, b) => b.f.v - a.f.v).slice(0, 8), top = L[0]?.f.v || 1;
  return <Panel t={t} sub={why} end={<Pick label="Rank by" now={k} go={set} list={RANK.map(([x, n]) => [x, n])} />}>{L.length ? <ol className="an-rank">{L.map(({ r, f: g }, i) => <li key={r.id}><span className="i u-num">{i + 1}</span><button className="open" onClick={() => go("yt", r.id)}><Thumb v={r} /><b>{r.title}</b></button><span className="t"><i style={{ width: `${Math.max(1, (100 * g.v) / top)}%` }} /></span><Num f={g} k={unit} name={`${name}, ${r.title}`} strong /></li>)}</ol> : <p className="pg-none">No video has this number for this time yet.</p>}</Panel>;
}
/** the one bar the director asked for: green stayed, red swiped away. The words and shares stand on it, so nobody needs the colours */
export function Stay({ s, t = "Stayed or swiped away" }) {
  const a = s?.stayed, b = s?.swiped; return <Panel t={t} sub="Of everyone who saw a Short in the feed, how many stayed to watch.">{a?.v == null ? <p className="pg-none">No data. {a?.why ? `${a.why}.` : "Only YouTube Studio shows it, and it was not read yet."}</p> : <><Whole label="Stayed or swiped away" L={[{ n: "Stayed to watch", v: a.v, t: say(a, "stayed"), c: GOOD }, { n: "Swiped away", v: b?.v ?? 100 - a.v, t: b?.v != null ? say(b, "swiped") : "The rest", c: BAD }]} /><div className="u-row u-wrap"><State f={a} /><Btn size="s" kind="quiet" onClick={ask(a, "stayed", "Stayed to watch")}>Where this comes from</Btn></div></>}</Panel>;
}
export function Kind({ q, w, kind }) {
  const short = kind === "shorts", A = useAn(`an-${short ? "shorts" : "long"}?${q}`);
  return <Got q={A}>{(d) => { const S = split(d.cards, short ? ["views", "engaged", "avg_pct", "subs"] : ["views", "minutes", "avg_s", "first30"]), top = S.top; return <><Cards big L={top} w={w.k} />
    {short && <Stay s={d.stay} />}<Ranking t={short ? "Which Shorts do best" : "Which long videos do best"} rows={d.rows} />
    <Shares t="Where the viewers came from" sub="Since these videos were published, not only in the chosen time" L={d.sources || []} />
    {(S.more.length > 0 || S.none.length > 0) && <Section title="More numbers" end={S.more.length || ""} open={!short}><div className="pg-stack an-in"><Cards L={S.more} w={w.k} /><Unknown L={S.none} /></div></Section>}
    <Panel t={short ? "Every Short" : "Every long video"}><Rows rows={d.rows} kind={kind} search /></Panel>
    {!short && <p className="pg-src">Only long videos and live streams add qualified watch hours. The watch time here is all watch time, not the qualified hours.</p>}</>; }}</Got>;
}

/** choose videos from a list with pictures. max 1: the window closes after the choice */
export function Choose({ rows, now, go, close, max = 1 }) {
  const [t, set] = useState(""), [mine, setMine] = useState(now), L = [...rows].sort((a, b) => b.published - a.published).filter((r) => r.title.toLowerCase().includes(t.toLowerCase()));
  const press = (id) => { if (max === 1) { go([id]); return close(); } setMine(mine.includes(id) ? mine.filter((x) => x !== id) : mine.length < max ? [...mine, id] : mine); };
  return <Dialog wide title={max === 1 ? "Choose a video" : `Choose 2 to ${max} videos`} close={close} foot={max > 1 && <><span className="u-2 u-grow">{mine.length} chosen</span><Btn onClick={close}>Cancel</Btn><Btn kind="main" disabled={mine.length < 2} onClick={() => { go(mine); close(); }}>Compare</Btn></>}><SearchBox value={t} go={set} label="Search by title" /><ul className="an-pick">{L.slice(0, 60).map((r) => <li key={r.id}><button aria-pressed={mine.includes(r.id)} disabled={max > 1 && mine.length >= max && !mine.includes(r.id)} onClick={() => press(r.id)}><Thumb v={r} /><span><b>{r.title}</b><small>{date(r.published)}, {r.short ? "Short" : "long video"}</small></span>{mine.includes(r.id) && <Icon i={Check} />}</button></li>)}</ul></Dialog>;
}
export function Engagement({ q, w }) {
  const O = useAn(`an-overview?${q}`), A = useAn(`an-content?${q}`), [id, set] = useState(null), [open, setOpen] = useState(false);
  return <Got q={A}>{(d) => { const S = split(O.d?.cards, ["likes", "comments", "shares", "avg_s"]), has = (r) => r.avg_pct?.v != null && r.minutes?.v != null /* YouTube reports it, so it has a curve too */, first = [...d.rows].sort((a, b) => has(b) - has(a) || b.published - a.published)[0], v = d.rows.find((r) => r.id === id) || first; return <>{O.d ? <Cards big L={S.top} w={w.k} /> : <div className="u-skel" style={{ height: 112 }} />}
    {v ? <><div className="an-which"><Thumb v={v} /><div className="u-grow"><small className="u-2">Where do viewers leave?</small><b>{v.title}</b></div><Btn onClick={() => setOpen(true)}>Other video</Btn></div><Keeps key={v.id} id={v.id} /></> : <p className="pg-none">No video in this time.</p>}
    <Ranking t="Which videos make people react" rows={d.rows} first="act" />{open && <Choose rows={d.rows} now={[v.id]} go={([x]) => set(x)} close={() => setOpen(false)} />}</>; }}</Got>;
}

export function Compare() {
  const A = useAn("an-content?range=all"), [ids, set] = useKeep("an-compare", []), [open, setOpen] = useState(false);
  return <Got q={A} rows={2}>{(d) => { const has = new Set(d.rows.map((r) => r.id)), L = [...d.rows].sort((a, b) => b.published - a.published), kind = L[0]?.short, auto = L.filter((r) => r.short === kind && r.age > 6 * 36e5).slice(0, 2).map((r) => r.id), I = ids.filter((x) => has.has(x)).slice(0, 4), use = I.length >= 2 ? I : auto; return <><div className="pg-bar"><p className="pg-sub u-grow">The same age for every video: views 24 hours after publishing against views 24 hours after publishing.</p><Btn kind="main" icon={Plus} onClick={() => setOpen(true)}>Choose videos</Btn></div>
    {use.length < 2 ? <Empty title="Two videos are needed"><p>Choose 2 to 4 videos to compare.</p></Empty> : <Side key={use.join()} ids={use} rows={d.rows} drop={use.length > 2 ? (x) => set(use.filter((y) => y !== x)) : null} />}{open && <Choose rows={d.rows} now={use} max={4} go={set} close={() => setOpen(false)} />}</>; }}</Got>;
}
function Side({ ids, rows, drop }) {
  const A = useAn(`an-compare?ids=${ids.join(",")}`), { go } = useApp(), R = new Map(rows.map((r) => [r.id, r]));
  return <Got q={A} rows={2}>{(d) => { const V = d.videos, K = [...new Map(V.flatMap((v) => v.cards.map((c) => [c.k, c.name])))]; return <><ul className="an-vs">{V.map((v, i) => <li key={v.id}><button className="open" onClick={() => go("yt", v.id)}><Thumb v={{ ...R.get(v.id), ...v }} /><span><b><i style={{ background: CAT[i] }}>{"ABCD"[i]}</i>{v.title}</b><small>{R.get(v.id) ? `Published ${ago(R.get(v.id).published)}` : ""}</small></span></button>{drop && <Btn kind="quiet" icon={X} tip={`Take ${"ABCD"[i]} out`} onClick={() => drop(v.id)} />}</li>)}</ul>
    {!d.at?.length ? <Panel t="Views at the same age"><p className="pg-none">These videos have no moment that was read for all of them. We read the counters once an hour, and only since the video is known here.</p></Panel> : <ChartCard t="Views at the same age" h={280} legend={V.map((v, i) => [CAT[i], `${"ABCD"[i]}  ${v.title.length > 34 ? `${v.title.slice(0, 33)}…` : v.title}`, "line"])} head={[["Age"], ...V.map((_, i) => ["ABCD"[i], 1])]} rows={() => d.at.map((h) => <tr key={h}><td>{h < 48 ? `${h} hours` : `${Math.round(h / 24)} days`}</td>{V.map((v) => <td key={v.id} className="num">{v.points.find((p) => p.h === h)?.views?.toLocaleString() ?? "No data"}</td>)}</tr>)} note={`Only ages that every one of these videos has reached and that we really read: ${d.at.map((h) => (h < 48 ? `${h} h` : `${Math.round(h / 24)} d`)).join(", ")}. The lines between the dots are only drawn.`}>{(h) => <Race at={d.at} V={V} height={h} />}</ChartCard>}
    <Panel t="All in all" sub="Up to now, so an older video had more time."><div className="pg-table an-vst"><table><thead><tr><th>Number</th>{V.map((_, i) => <th key={i} className="num"><i style={{ background: CAT[i] }}>{"ABCD"[i]}</i></th>)}</tr></thead><tbody>{K.map(([k, n]) => <tr key={k}><td>{n}</td>{V.map((v, i) => { const c = v.cards.find((x) => x.k === k); return <td key={v.id} className="num"><Num f={c?.now} k={k} name={`${n}, ${"ABCD"[i]}`} /><Upto f={c?.now} k={k} /></td>; })}</tr>)}</tbody></table></div></Panel></>; }}</Got>;
}

