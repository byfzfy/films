// Everything that comes from the YouTube channel. A number that YouTube does not share is shown as "No data", never guessed.
import { memo, useEffect, useState } from "react";
import { ChartColumn, ExternalLink, Pencil, RefreshCw, SquarePlay as Yt, Table2, Unplug } from "lucide-react";
import { ago, api, dur, mmss, useApp, useData, useLive } from "../kit.jsx";
import { Bar, Btn, Dialog, Empty, Field, Section, Select } from "../ui.jsx";
import { Sources, WhereHost } from "../analytics/data.jsx";
import { One } from "../analytics/video.jsx";
import "../growth.css";
import { Fact, Facts, Loading, N, Note, Page, Panel, Plot, Table, date, day, useTick } from "./parts.jsx";

export const PERIODS = [["1h", "Last hour", 1 / 24], ["6h", "6 hours", 0.25], ["12h", "12 hours", 0.5], ["24h", "24 hours", 1], ["48h", "48 hours", 2], ["7d", "7 days", 7], ["28d", "28 days", 28], ["90d", "90 days", 90], ["365d", "365 days", 365], ["all", "Lifetime", 0], ["own", "Choose dates", -1]];
export const SRC = { SHORTS: "Shorts feed", YT_SEARCH: "YouTube search", SUBSCRIBER: "Home and subscriptions", YT_CHANNEL: "Channel pages", RELATED_VIDEO: "Suggested videos", EXT_URL: "Other websites", NO_LINK_OTHER: "Direct or unknown", YT_OTHER_PAGE: "Other YouTube pages", PLAYLIST: "Playlists", NOTIFICATION: "Notifications", SHORTS_CONTENT_LINKS: "Links in Shorts", END_SCREEN: "End screens", HASHTAGS: "Hashtag pages", SOUND_PAGE: "Sound pages", YT_PLAYLIST_PAGE: "Playlist pages", VIDEO_REMIXES: "Remixes", ADVERTISING: "Ads" };

/** one quiet line: when the numbers were read, when the next reading is, and a button */
export function SyncBar({ s: first }) {
  const [s, set] = useState(first), { go } = useApp(); useTick(); useEffect(() => set(first), [first]); useLive((m) => m.type === "sync" && set(m.data));
  if (!s.connected) return <Empty icon={Unplug} title="YouTube is not connected yet"><p>Once it is, every video and number appears here by itself and refreshes every hour.</p><Btn kind="main" onClick={() => go("settings", "youtube")}>Connect YouTube</Btn></Empty>;
  const L = s.last, left = Math.max(0, (s.next || 0) - Date.now()) / 1000, D = L?.parts?.days;
  return <><div className="pg-sync"><span className="u-grow"><i className={`u-dot ${s.busy ? "live" : L?.ok === false ? "bad" : "ok"}`} />{s.busy ? `${s.step || "Updating"}…` : <><span title={L?.at ? new Date(L.at).toLocaleString() : undefined}>{L?.at ? `Updated ${ago(L.at)}` : "Not updated yet"}</span><span className="u-2">{left > 0 ? `Next in ${mmss(left)}` : "Next one starts now"}</span></>}{s.latestDay && <span className="u-2" title="YouTube sends watch time only as a daily report, two to three days late">Views up to now, watch time up to {day(s.latestDay)}</span>}<span className="u-2 wide_">{s.quota.used} of {s.quota.of.toLocaleString()} free reads used today</span>{s.mock && <b className="u-warn">Test data, not YouTube</b>}</span><Btn size="s" icon={RefreshCw} disabled={s.busy} do={() => api("syncnow", {})}>{s.busy ? "Updating" : "Update now"}</Btn></div>
    {L?.ok === false && <Note s="bad">The last try did not work: {L.why}{L.retry ? " It tries again by itself." : ""}</Note>}{D?.ok === false && <Note>Daily reports could not be read: {D.why}</Note>}{D?.miss?.length > 0 && <Note>{D.miss.length} videos had no daily report this time. {D.miss[0]}</Note>}</>;
}

/** what a person reads in Studio, next to each other at the same age. Nothing in between is made up */
export function Readings({ s }) {
  const L = s.readings || [], NAME = { "24h": "24 hours", "48h": "48 hours", "7d": "7 days", "30d": "30 days", "first hours": "First hours" }, rows = [["Stayed to watch", (r) => r.stayed != null && `${r.stayed}%`], ["Swiped away", (r) => r.stayed != null && `${(100 - r.stayed).toFixed(1)}%`], ["Shown in feed", (r) => N(r.shown)], ["Average % viewed", (r) => r.viewed != null && `${r.viewed}%`], ["Average view", (r) => r.seconds != null && mmss(r.seconds)], ["Views", (r) => N(r.views)], ["Subscribers gained", (r) => N(r.subs)]];
  const other = L.filter((c) => !["24h", "48h", "7d", "30d"].includes(c.when)).at(-1), cols = [other, ...["24h", "48h", "7d", "30d"].map((k) => L.filter((r) => r.when === k).at(-1))].filter(Boolean), few = [...L].reverse().find((r) => r.shown != null);
  return <><div className="gr-steps">{s.follow.map((f) => <span key={f.k} className={["Due", "Late"].includes(f.state) ? "due" : ""}><b>{f.state}</b>{NAME[f.k]}{f.age != null ? `, read at ${f.age} h` : ""}</span>)}</div>
    {cols.length > 0 && <Table head={[["Read in YouTube Studio"], ...cols.map((c) => [NAME[c.when] || (c.date ? day(c.date) : "Other day"), 1])]}>{rows.filter(([, f]) => cols.some((c) => f(c))).map(([n, f]) => <tr key={n}><td>{n}</td>{cols.map((c) => <td key={c.when} className="num">{f(c) || <span className="u-2">No data</span>}</td>)}</tr>)}</Table>}
    {cols.length > 0 && rows.some(([, f]) => !cols.some((c) => f(c))) && <p className="pg-src gr-gap">No data: {rows.filter(([, f]) => !cols.some((c) => f(c))).map(([n]) => n.toLowerCase()).join(", ")}.</p>}
    <p className="pg-src">{few && few.shown < 1000 ? `Small sample: only ${N(few.shown)} people saw it in the feed, so these shares still jump around. ` : few || !cols.length ? "" : "Nobody noted how many people saw it in the feed, so nobody knows how sure these shares are. "}Stayed to watch is the share that did not swipe away in the first seconds. Average % viewed counts only those who stayed.</p></>;
}
const W = { views: "Views", engaged: "Engaged views", minutes: "Minutes watched", subs: "Subscribers gained" };
export function Graph({ id, since }) {
  const [p, setP] = useState("28d"), [own, setOwn] = useState({ a: new Date(Date.now() - 14 * 864e5).toISOString().slice(0, 10), b: new Date().toISOString().slice(0, 10) }), [w, setW] = useState("views"), [t0, setT] = useState(() => Date.now()), [table, setTable] = useState(false);
  const P = PERIODS.find((x) => x[0] === p), to = P[2] < 0 ? Date.parse(own.b + "T23:59:59") : t0, from = P[2] < 0 ? Date.parse(own.a) : P[2] ? to - P[2] * 864e5 : since || 0, short = to - from <= 2 * 864e5 + 1000;
  const [d, load, e] = useData(`series?id=${encodeURIComponent(id)}&from=${from}&to=${to}&what=${short ? "views" : w}`); useLive((m) => m.type === "sync" && !m.data.busy && setT(Date.now()));
  const reads = d?.kind === "reads";
  return <Panel className="pg-graph" t={short ? "Views" : W[w]} end={<div className="ctl">{!short && <Select label="What to show" value={w} go={setW} list={Object.entries(W)} />}<Select label="Period" value={p} go={(x) => { setP(x); setT(Date.now()); }} list={PERIODS.map(([k, n]) => [k, n])} /><Btn icon={table ? ChartColumn : Table2} tip={table ? "Show the chart" : "Show the numbers"} onClick={() => setTable(!table)} /></div>}>
    {p === "own" && <div className="u-row u-wrap dates"><label>From <input className="u-in" type="date" value={own.a} onChange={(x) => x.target.value && setOwn({ ...own, a: x.target.value })} /></label><label>to <input className="u-in" type="date" value={own.b} onChange={(x) => x.target.value && setOwn({ ...own, b: x.target.value })} /></label></div>}
    {!d ? (e ? <Loading e={e} again={load} /> : <div className="u-skel" style={{ height: 260 }} />) : d.points.length < 2 ? <p className="pg-none">{reads ? "No data yet: fewer than two reads in this period. A new point is added every hour." : "No data yet: YouTube has no daily report for this period. Its reports are two to three days behind."}</p>
      : table ? <Table max={320} head={[["When"], ...(reads ? [["Total views", 1]] : []), [reads ? "New views" : W[w], 1]]}>{[...d.points].reverse().map((q) => <tr key={q.t}><td>{q.day ? day(q.day) : new Date(q.t).toLocaleString()}</td>{reads && <td className="num">{N(q.total)}</td>}<td className="num">{q.add == null ? "No data" : N(q.add)}</td></tr>)}</Table> : <Plot d={d} name={reads ? "views" : W[w].toLowerCase()} />}
    {d && <p className="pg-src">{reads ? "Read by StudioCraft from the public counter, about once an hour." : `YouTube's official daily report, Pacific time${d.last ? `, up to ${day(d.last)}` : ""}.${d.live && d.last ? ` The days after ${day(d.last)} come from YouTube's live counters, read ${ago(d.live)}. YouTube's report corrects them a little later.` : ""}${w === "minutes" ? " All watch time, not only the hours that count toward the goal." : ""}`}</p>}
  </Panel>;
}

const Notes = ({ L }) => { const [all, set] = useState(false); return <Panel t="What we noticed"><ul className="pg-list">{(all ? L : L.slice(0, 4)).map((n) => <li key={n.id}><b>{n.title}</b><div>{n.detail}</div><small>{ago(n.at)}</small></li>)}{!L.length && <li className="u-2">Nothing yet. Checks run after every update.</li>}</ul>{L.length > 4 && <Btn size="s" kind="quiet" onClick={() => set(!all)}>{all ? "Show less" : `Show all ${L.length}`}</Btn>}<p className="pg-src">Simple checks of the numbers after every update. They do not know the reason.</p></Panel>; };

/** the two numbers of the Earn page, typed in by hand */
export function EarnDialog({ s, close }) {
  const { say } = useApp(), [h, setH] = useState(s?.hours ?? ""), [v, setV] = useState(s?.shorts ?? "");
  return <Dialog title="Numbers from the Earn page" close={close} foot={<><Btn onClick={close}>Cancel</Btn><Btn kind="main" disabled={h === "" || v === ""} do={() => api("goal", { hours: h, shorts: v }).then(() => { close(); say("Saved"); })}>Save</Btn></>}><div className="u-col"><p className="u-2">Open <a href="https://studio.youtube.com" target="_blank" rel="noreferrer">YouTube Studio</a>, choose Earn, and copy the two numbers. YouTube gives them to no program, and the page itself runs a few days behind.</p><Field name="Watch hours, last 365 days"><input className="u-in" inputMode="decimal" value={h} onChange={(e) => setH(e.target.value)} /></Field><Field name="Shorts views, last 90 days"><input className="u-in" inputMode="numeric" value={v} onChange={(e) => setV(e.target.value)} /></Field></div></Dialog>;
}
/** the main goal of the channel. The two numbers come from Studio's Earn page and nowhere else */
export function Goal({ g }) {
  const { say } = useApp(), [ed, setEd] = useState(false), s = g.studio, B = g.need || { hours: 4000, shorts: 1e7 }, pc = s?.hours == null ? 0 : (100 * s.hours) / B.hours;
  return <section className="pg-goal"><header><h2 className="u-h2 u-grow">Qualified watch hours</h2><Btn kind="quiet" size="s" icon={Pencil} tip="Type in new numbers" onClick={() => setEd(true)} /></header>
    <p className="num"><b>{s?.hours == null ? "No data" : Math.round(s.hours).toLocaleString()}</b> <span>of {B.hours.toLocaleString()} hours</span></p><Bar p={pc} label="Qualified watch hours" />
    <p className="u-small u-2">{s ? `${/chrome/i.test(s.how || "") ? "Read from" : "Copied by hand from"} YouTube Studio's Earn page, ${date(s.at)}.${s.asof ? ` YouTube counted up to ${date(/^\d{4}-\d\d-\d\d$/.test(s.asof) ? `${s.asof}T12:00` : s.asof)}.` : ""}${s.rounded ? " YouTube rounds the big number." : ""}` : "Not read yet."} It is read by itself once a day while Chrome is open. Only long videos and live streams count.</p><div className="gr-gap"><Btn size="s" icon={RefreshCw} do={() => api("earn", {}).then(() => say("Read from the Earn page"))}>Update from the Earn page</Btn></div>
    {B.next && <p className="u-small u-2">On 1 February 2027 ({B.next.days} days) YouTube doubles this to {B.next.hours.toLocaleString()} hours or {B.next.shorts / 1e6} million Shorts views. Only channels already accepted are clearly safe, and YouTube says its check usually takes about a month. The first step stays at 3,000 hours, but it does not pay for ads.</p>}
    <div className="or"><span>Or {B.shorts / 1e6} million qualified Shorts views in 90 days</span><b className="u-num">{s?.shorts == null ? "No data" : Math.round(s.shorts).toLocaleString()}</b></div>
    {ed && <EarnDialog s={s} close={() => setEd(false)} />}
  </section>;
}

const un = "Only inside YouTube Studio";
/** everything we know about one video on YouTube. The numbers come from Analytics (analytics/video.jsx); here is which video it is, and what only this website keeps: hand readings, similar videos, wishes in the comments. player: { clock, seek } of a page that already shows the film */
export const Perf = memo(function Perf({ id, bare, find, inside, player }) {
  const [d, load, e] = useData(`ytvideo?id=${encodeURIComponent(id)}`, ["sync", "again"]), { go } = useApp(); if (!d) return <Loading e={e} again={load} />;
  const v = d.video, s = d.status; if (!v) return s.connected ? <><SyncBar s={s} /><Empty icon={Yt} title="No video on YouTube is linked with this one"><p>Links are found by the upload, the pictures, or the title and length together. When it is there under another name, link it yourself.</p>{find}</Empty></> : <SyncBar s={s} />;
  const X = d.more, s1 = X?.short, peer = X?.yt?.peer, open = v.privacy === "public";
  return <div className="pg-stack"><Sources s={s} /><WhereHost />
    {!inside && <div className="pg-vid">{v.thumb && <img alt="" src={v.thumb} />}<div className="u-grow">{!bare && <b>{v.title}</b>}<p className="u-2">{open ? `Published ${date(v.published)}` : X?.yt?.where === "scheduled" ? `Goes public ${new Date(v.publish_at).toLocaleString()}` : v.privacy === "private" ? "Private, not public yet" : "Unlisted"}, {mmss(v.length)} long</p><div className="u-row u-wrap"><a className="u-btn s" href={`https://youtu.be/${v.id}`} target="_blank" rel="noreferrer"><ExternalLink className="u-ico" />Open on YouTube</a>{bare && v.local && <Btn size="s" onClick={() => go("videos", v.local)}>Open the project</Btn>}</div></div></div>}
    <One id={v.id} outer={player} />
    {s1 && <Section title="Read by hand in YouTube Studio" end={s1.readings?.length || ""}><div className="pg-stack an-in"><Readings s={s1} /><div><Btn size="s" onClick={() => go("numbers", "keep")}>Add numbers</Btn></div></div></Section>}
    <Section title="More about this video"><div className="pg-stack an-in"><Facts><Fact n="Against similar videos" v={peer ? `${peer.views >= peer.median ? "Above" : "Below"} the middle` : null} sub={peer ? `${N(peer.views)} views in the first ${peer.days} reported days. The middle of ${peer.n} other ${v.short ? "Shorts" : "long videos"}: ${N(peer.median)}${peer.few ? ". Too few to conclude" : ""}` : "Needs two daily reports and three similar videos"} /><Fact n="Comments asking for more" v={v.asks?.asks == null ? null : N(v.asks.asks)} sub={v.asks?.why || (v.asks ? `of the newest ${v.asks.read} read` : "not read yet")} />{v.short && s1?.stayed == null && <Fact n="Stayed to watch, by hand" v={null} sub={un} />}</Facts>
      <Panel t="Time to reach"><ul className="pg-list">{(open ? v.marks : []).filter((m, i) => m.at || v.now?.views >= m.n || i === 0 || v.marks[i - 1].at || v.now?.views >= v.marks[i - 1].n).map((m) => <li key={m.n} className="split"><span>{N(m.n)} views</span><span>{m.at ? <><b>{/only the day/.test(m.how) ? `about ${Math.max(1, Math.round((m.at - v.published) / 864e5))} d` : `about ${dur((m.at - v.published) / 1000)}`}</b><small>{m.how}{v.now?.views < m.n ? `. YouTube has since corrected the count to ${N(v.now.views)}` : ""}</small></> : <span className="u-2">{v.now?.views >= m.n ? "Time not known" : v.now?.views != null ? `Not yet, ${N(m.n - v.now.views)} to go` : "No data"}</span>}</span></li>)}{!open && <li className="u-2">Counting starts when it is public.</li>}</ul></Panel>
      <Graph id={v.id} since={v.published} />{v.notes.length > 0 && <Notes L={v.notes} />}</div></Section>
  </div>;
});
export const YtVideo = ({ a }) => { const { go } = useApp(), [d] = useData(`ytvideo?id=${encodeURIComponent(a[0])}`); return <Page t={d?.video?.title || "Video"} back={["Analytics", () => go("numbers", "content")]}><Perf id={a[0]} bare /></Page>; };
