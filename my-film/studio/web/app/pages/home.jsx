// Home answers three questions: what is being made, what should I do next, how far are we.
import { useEffect, useState } from "react";
import { ChevronRight, CirclePlus, Pause, Play, Plus, RotateCcw, Square } from "lucide-react";
import { ago, api, dur, film as named, groups, useApp, useData, useLive } from "../kit.jsx";
import { Bar, Btn, Icon, Section, useSmall } from "../ui.jsx";
import { Card, Match, useCounts } from "./library.jsx";
import { Goal } from "./youtube.jsx"; import { Glance } from "../analytics/overview.jsx"; import { Today } from "./today.jsx"; import { Production } from "./production.jsx"; import { Strip } from "./improve.jsx";
import { Fact, Loading, N, Page } from "./parts.jsx"; import { isTest } from "../../lib/testfilms.mjs";
import { ProjectMenu, Swipe } from "../manage.jsx"; import { Look } from "../looks.jsx"; import "../growth.css"; import { TeamStrip } from "./team.jsx";

const STAGE = { starting: "Starting", "checking what changed": "Checking what changed", drawing: "Drawing the pictures", "captions and effects": "Adding captions and effects", "joining and sound": "Joining and adding sound", done: "Finished", stopped: "Stopped", failed: "Failed", pausing: "Pausing", paused: "Paused", cancelling: "Cancelling", cancelled: "Cancelled" };
/** one render: newest picture, progress, stop, details */
export function Render({ r, jobs = [] }) {
  const { go } = useApp(), [log, setLog] = useState(null), j = jobs.find((x) => x.kind === "render" && x.film === r.film && (r.running ? x.state === "running" : true)), made = r.ok && r.out?.includes("/studio-cache/");
  if (!r.running && r.ended && Date.now() - r.ended > 864e5) return null;
  return <section className="u-panel pg-render">
    {r.running && r.preview ? <img alt="Newest picture" src={`/m/live/${r.film}?${encodeURIComponent(r.preview)}`} /> : made ? <video src={`/m/render/${r.film}/${r.out.split("/").pop()}?${r.ended}`} controls playsInline preload="metadata" onError={(e) => (e.currentTarget.style.display = "none")} /> : null}
    <div className="u-grow"><h2 className="u-h2">{r.preset === "preview" ? "Quick test version" : "Full quality version"}</h2><p className={r.ok === false || (!r.running && !r.ok) ? "u-bad" : r.running ? "" : "u-ok"}>{STAGE[r.stage] || r.stage}</p>
      {r.running && r.percent != null && <><Bar p={r.percent} label="Progress" /><p className="u-small u-2 u-num">{r.percent}%{r.stage === "drawing" ? `, ${r.drawn} of ${r.draw} pictures` : `, ${r.composed} of ${r.compose} pictures`}{r.left != null && `, about ${dur(r.left)} left in this step`}</p></>}
      <p className="u-small u-2">Started {ago(r.started)} from {r.by}.{r.ended ? ` Took ${dur((r.ended - r.started) / 1000)}.` : ` Running for ${dur((Date.now() - r.started) / 1000)}.`}{r.shots?.length > 0 && ` Scenes: ${r.shots.slice(0, 8).join(", ")}${r.shots.length > 8 ? ` and ${r.shots.length - 8} more` : ""}.`}</p>
      <div className="u-row u-wrap"><Btn size="s" onClick={() => go("live", r.film)}>Watch live</Btn>{j && r.running && <Btn size="s" kind="danger" icon={Square} do={() => api("stop", { id: j.id })} ok="The render was stopped. Finished pictures are kept.">Stop</Btn>}{j && <Btn size="s" kind="quiet" onClick={() => (log ? setLog(null) : api(`log?id=${j.id}`).then((x) => setLog(x.text || "Nothing yet")))}>{log ? "Hide details" : "Details"}</Btn>}</div></div>
    {log && <pre className="pg-log">{log}</pre>}
  </section>;
}
export function Tasks({ T, film }) {
  const [t, set] = useState(""), [all, setAll] = useState(false), { say } = useApp(), L = T.filter((x) => (all || x.state !== "done") && (!film || x.film === film));
  return <div className="pg-tasks"><form className="u-row" onSubmit={(e) => { e.preventDefault(); if (t.trim()) api("task", { title: t, film }).then(() => set("")).catch((x) => say(x.message, true)); }}><input className="u-in u-grow" aria-label="New task" value={t} onChange={(e) => set(e.target.value)} placeholder="Write something to remember" /><Btn type="submit" icon={Plus} tip="Add" /></form>
    <ul>{L.map((x) => <li key={x.id}><label className="pg-check"><input type="checkbox" checked={x.state === "done"} onChange={() => api("task", { id: x.id, state: x.state === "done" ? "open" : "done" }).catch((e) => say(e.message, true))} /><span>{x.title}<small>{x.state === "doing" ? "In progress, " : ""}{x.source}, {ago(x.updated)}</small></span></label></li>)}{!L.length && <li className="u-2">Nothing to do right now.</li>}</ul>
    {T.some((x) => x.state === "done") && <Btn size="s" kind="quiet" onClick={() => setAll(!all)}>{all ? "Hide finished" : "Show finished"}</Btn>}</div>;
}
export const Events = ({ E }) => <ul className="pg-list">{groups(E).map((g) => <li key={g.e.id}><div className={g.e.ok ? "" : "u-bad"}>{g.t}{g.L.length > 1 && <span className="u-2"> ({g.L.length} times)</span>}</div><small>{ago(g.e.at)}{!g.e.ok && g.e.detail ? `. ${g.e.detail.slice(0, 220)}` : ""}</small></li>)}{!E.length && <li className="u-2">Nothing yet.</li>}</ul>;

const WORD = { waiting: "Next in line", running: "Working", pausing: "Pausing", stopping: "Stopping", paused: "Paused", stopped: "Stopped", failed: "Needs your attention", ready: "The preview is ready to watch", cancelled: "Cancelled" };
const title = (x) => (x.title !== x.film ? x.title.replace(/\s+\([^)]*\)$/, "") : named(x.film));
/** the video that is being made now, large, with its steps */
function Now({ x, act }) {
  const { go } = useApp(), [m] = useData(`make?film=${encodeURIComponent(x.film)}`, ["make", "renders"], [x.film]), on = ["running", "pausing", "stopping"].includes(x.state);
  return <Swipe k={x.film} className="mg-now"><section className="u-panel pg-now">
    <div className="pic">{x.pic ? <img src={`/m/live/${x.film}?${encodeURIComponent(x.pic)}`} alt="" onError={(e) => (e.currentTarget.hidden = true)} /> : m?.hasPreview ? <video src={`/m/render/${x.film}/${x.film}-preview.mp4#t=1.5`} muted playsInline preload="metadata" onError={(e) => (e.currentTarget.hidden = true)} aria-hidden="true" tabIndex="-1" /> : <span className="none">{on ? "The first picture is on its way" : "No picture yet"}</span>}<button aria-label={`Open ${title(x)} in Live Studio`} onClick={() => go("live", x.film)}>{x.state === "ready" && <Icon i={Play} big />}</button></div>
    <div className="txt"><p className={`sta ${x.state === "failed" ? "u-bad" : ""}`}><i className={`u-dot ${on ? "live" : x.state === "failed" ? "bad" : x.state === "ready" ? "ok" : ""}`} />{x.state === "running" ? x.now || "Working" : WORD[x.state]}</p>
      <h2>{title(x)} <Look k={x.look} /></h2>{x.state === "failed" && x.note && <p className="u-small u-2 pg-3l">{x.note}</p>}
      {on && <div className="pr"><Bar p={x.percent} label="Progress" /><span className="u-small u-2 u-num">{x.percent}%{x.left ? `, about ${dur(x.left / 1000)} left` : ""}</span></div>}
      {m?.steps?.length > 0 && <ol className="pg-steps">{m.steps.map((s) => <li key={s.k} className={s.done ? "done" : s.on ? "on" : ""}><i /><span>{s.name}</span></li>)}</ol>}
      <div className="u-row u-wrap"><Btn icon={x.state === "failed" ? RotateCcw : Play} {...(x.state === "failed" ? { do: act(x.film, "retry") } : x.state === "paused" ? { do: act(x.film, "resume") } : { onClick: () => go("live", x.film) })}>{x.state === "failed" ? "Try again" : x.state === "paused" ? "Resume" : x.state === "ready" ? "Watch the preview" : "Watch live"}</Btn>{x.state === "running" && !x.loose && <Btn icon={Pause} do={act(x.film, "pause")}>Pause</Btn>}{["failed", "paused"].includes(x.state) && <Btn onClick={() => go("live", x.film)}>Open</Btn>}<ProjectMenu k={x.film} /></div>
    </div>
  </section></Swipe>;
}
/** a render started outside the queue: shown as running, but the queue cannot pause it */
const drawn = (x, r) => ({ ...x, state: "running", now: STAGE[r.stage] || r.stage, percent: r.percent ?? 0, left: r.left ? r.left * 1000 : null, loose: true, pic: r.preview });
/** the one thing worth doing now. It has the only yellow button of the page */
function First({ d, x, act }) {
  const { go } = useApp(), g = d.growth, r = g?.toRead?.find((v) => !v.late), n = d.videos.filter((v) => v.status?.k === "match" && !v.old).length, WHEN = { "24h": "24 hours", "48h": "48 hours", "7d": "7 days", "30d": "30 days" }, best = g?.best?.[0];
  const [t, s, b, f] = x?.state === "failed" ? [`${title(x)} needs your attention`, x.note || "Something went wrong while making it.", "Try again", act(x.film, "retry")] : x?.state === "ready" ? [`${title(x)} is ready to watch`, "Look at the preview. Nothing goes on before you say so.", "Watch the preview", () => (x.approve ? go("create", "approve", x.film) : go("live", x.film))] : !d.connected ? ["Connect YouTube", "Once, and your numbers appear here by themselves.", "Connect YouTube", () => go("settings", "youtube")] : r ? [`Read the ${WHEN[r.when]} numbers`, `“${r.title}” Only YouTube Studio shows who stayed, and this moment passes.`, "Add numbers", () => go("numbers", "keep")] : n ? [`${n} ${n === 1 ? "video needs" : "videos need"} a match`, "Are they on YouTube under another title? Until you answer, they cannot be uploaded twice by mistake.", "Answer now", () => go("videos", "", "match")] : best ? [`Next idea: ${best.title}`, best.format === "long" ? "A long video. Only those add qualified watch hours." : "A Short, to find new viewers.", "See the idea", () => go("ideas", best.id)] : ["Create a video", "Choose a kind, and Claude starts on it.", "Create a video", () => go("create")];
  return <section className="u-panel gr-first"><div className="u-grow"><small>What to do next</small><h2 className="u-h2">{t}</h2><p>{s}</p></div><Btn kind="main" do={async () => f()}>{b}</Btn></section>;
}
const Next = ({ t, children, to }) => <button className="pg-go" onClick={to}><span><b>{t}</b><small>{children}</small></span><Icon i={ChevronRight} /></button>;

export function Home() {
  const [d, load, e, set] = useData("home", ["video", "event", "again", "projects", "sync", "youtube", "match"]), [Q, loadQ] = useData("queue", ["make", "projects", "again", "renders"]), { go } = useApp(), small = useSmall(), [find, setFind] = useState(null); useCounts(set, !!d?.connected);
  useLive((m) => { if (["renders", "jobs", "tasks"].includes(m.type)) set((x) => x && { ...x, [m.type]: m.data }); });
  useEffect(() => { const t = setInterval(loadQ, 5000); return () => clearInterval(t); }, []);
  if (!d) return <Page wide t="Home"><Loading e={e} again={load} /></Page>;
  const V = d.videos.filter((v) => !v.old), c = d.channel, m = c?.month, act = (f, what) => () => api("make", { film: f, do: what }).then(loadQ);
  const run = Object.fromEntries((d.renders || []).filter((r) => r.running).map((r) => [r.film, r])), seen = new Set((Q || []).map((x) => x.film)), queued = (Q || []).map((x) => (["running", "pausing", "stopping"].includes(x.state) ? x : run[x.film] ? drawn(x, run[x.film]) : x.changing ? { ...x, state: "running", now: "Claude is changing it", loose: true } : x)), all = [...queued, ...Object.values(run).filter((r) => !seen.has(r.film) && !(d.testing && isTest(r.film))).map((r) => drawn({ film: r.film, title: r.film }, r))];
  const W = all.filter((x) => !["idle", "done", "cancelled"].includes(x.state)), order = ["running", "pausing", "stopping", "failed", "ready", "paused", "waiting", "stopped"], L = [...W].sort((a, b) => order.indexOf(a.state) - order.indexOf(b.state)), first = L[0], open = V.filter((v) => v.status?.k === "match"), idle = all.filter((x) => x.state === "idle" && x.title !== x.film), todo = d.tasks.filter((t) => t.state !== "done"), T_ = d.testing ? [...new Set([...d.testing, ...Object.keys(run).filter(isTest)])] : [];
  return <Page t="Home" wide className="home_" actions={<Btn icon={CirclePlus} onClick={() => go("create")}>Create a video</Btn>}>
    <div className="pg-home"><div className="a">
      <TeamStrip />
      <First d={d} x={first && ["failed", "ready"].includes(first.state) ? first : null} act={act} />{small && c && <div className="u-panel pg-panel gr-hours"><Goal g={c.goals} /></div>}<Production />
      {first ? <Now key={first.film} x={first} act={act} /> : <section className="u-panel pg-empty"><h2 className="u-h2">Nothing is being made right now</h2><p className="u-2">Describe a video in one or two sentences and Claude starts on it.</p></section>}
      {L.length > 1 && <ul className="pg-rows">{L.slice(1).map((x) => <Swipe as="li" key={x.film} k={x.film}><button className="u-grow" onClick={() => go("live", x.film)}><b>{title(x)}</b><small className={x.state === "failed" ? "u-bad" : ""}>{all.some((y) => y !== x && title(y) === title(x)) ? `Version "${x.film}". ` : ""}{x.state === "running" ? x.now || WORD.running : WORD[x.state]}</small></button><span className="u-num u-2">{x.percent}%</span>{x.state === "paused" && <Btn size="s" do={act(x.film, "resume")}>Resume</Btn>}{x.state === "failed" && <Btn size="s" do={act(x.film, "retry")}>Try again</Btn>}<ProjectMenu k={x.film} /></Swipe>)}</ul>}
      <Strip /><Today />
      <section><h2 className="pg-h">Next steps</h2><div className="pg-goes">
        {T_.length > 0 && <Next t="The studio is testing itself" to={() => go("live", T_[0])}>{T_.length > 1 ? `${T_.length} tests use this computer right now` : "It uses this computer right now"}. Open it to watch or stop it</Next>}
        {idle.slice(0, 1).map((x) => <Next key={x.film} t={x.title.replace(/\s+/g, " ")} to={() => go("live", x.film)}>Started, nothing running right now. Open it</Next>)}
        {open.length > 0 && <Next t={`${open.length} ${open.length === 1 ? "video needs" : "videos need"} a match`} to={() => go("videos", "", "match")}>May be on YouTube under another title</Next>}{d.growth?.waiting > 0 && <Next t={`${d.growth.waiting} ${d.growth.waiting === 1 ? "reading" : "readings"} from YouTube Studio missing`} to={() => go("numbers", "keep")}>Who stayed and who swiped away</Next>}
        {!d.connected && <Next t="Connect YouTube" to={() => go("settings", "youtube")}>Once, and your numbers appear here</Next>}
        <Next t="Plan a long video" to={() => go("create", "custom")}>Only long videos and live streams add watch hours</Next>
      </div></section>
      <section><div className="pg-hr"><h2 className="pg-h">Latest videos</h2><Btn kind="quiet" size="s" onClick={() => go("videos")}>See all</Btn></div><div className="pg-grid five">{V.slice(0, 5).map((v) => <Card key={v.id} v={v} find={setFind} />)}</div></section>
    </div><aside className="b_">
      {!small && c && <Goal g={c.goals} />}
      {c && <Glance><dl className="pg-facts two"><Fact n="Subscribers" v={N(c.subs)} sub={m?.subs != null && `+${N(m.subs)} in 28 days`} /><Fact n="Stayed to watch" v={d.growth?.mean != null ? `${d.growth.mean}%` : null} sub={d.growth?.measured ? `average of ${d.growth.measured} Shorts` : null} /><Fact n="Views, Shorts and long together" v={N(c.now28?.views ?? m?.views)} sub={c.now28 ? "last 28 days, up to now" : m?.to && `28 days.${" "}` + `YouTube report to ${new Date(m.to + "T12:00Z").toLocaleDateString(undefined, { day: "numeric", month: "short" })}`} /></dl></Glance>}
      <Section title="To do list" end={todo.length || ""}><Tasks T={d.tasks} /></Section>
      <Section title="What changed lately"><Events E={d.events.slice(0, 8)} /></Section>
    </aside></div>{find && <Match v={find} close={() => setFind(null)} done={load} />}
  </Page>;
}
