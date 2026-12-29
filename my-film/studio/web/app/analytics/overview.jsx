// Overview (a few big numbers, one graph, what changed), Realtime (asks again by itself) and AI Insights (what we learned, facts and guesses apart).
import { useState } from "react";
import { FlaskConical, GraduationCap, Lightbulb, Ruler, TrendingUp } from "lucide-react";
import { ago, useApp, useData } from "../kit.jsx";
import { Btn, Empty, Icon, Section, Select } from "../ui.jsx";
import { N, Panel, date } from "../pages/parts.jsx";
import { Cards, Change, Got, Num, State, Unknown, WhereHost, prior, say, split, useAn } from "./data.jsx";
import { ChartCard, GOLD, GREY, Time, gaps, timeRows } from "./charts.jsx";

const KIND = { avg_s: "line", avg_pct: "line", monthly: "line" }, NAMES = { views: "Views", engaged: "Engaged views", minutes: "Watch time", subs: "Subscribers gained", avg_s: "Average view duration" };
export function Overview({ q, w }) {
  const A = useAn(`an-overview?${q}`), { go } = useApp();
  return <Got q={A}>{(d) => { const S = split(d.cards, ["subs", "views", "minutes", "avg_s"]), g = d.graph, P = g?.points || [], B = g?.before || [], name = NAMES[g?.metric] || "Views";
    return <><Cards big L={S.top} w={w.k} />
      <ChartCard t={g?.metric === "minutes" ? "Watch time in hours" : name} h={280} legend={B.some((x) => x.v != null) ? [[GOLD, "This time"], [GREY, prior(w.k)[0].toUpperCase() + prior(w.k).slice(1), "line"]] : null} head={[["When"], [name, 1]]} rows={P.length ? timeRows(P, g.metric) : null} note={[P.some((x) => x.state === "live") && OWN, gaps(P)].filter(Boolean).join(" ")}>{(h) => <Time points={P} before={B} k={g?.metric} name={name} kind={KIND[g?.metric]} height={h} />}</ChartCard>
      <Changed cards={d.cards} w={w.k} />
      <Section title="Show more" end={S.more.length ? `${S.more.length} more numbers` : ""}><div className="pg-stack an-in"><Cards L={S.more} w={w.k} /><Unknown L={S.none} /></div></Section>
      <div className="u-row u-wrap"><Btn onClick={() => go("numbers", "money")}>Way to monetization</Btn><Btn onClick={() => go("numbers", "insights")}>What we learned</Btn></div></>; }}</Got>;
}
/** the biggest changes in plain words, and what the checks after every update noticed */
function Changed({ cards, w }) {
  const [y] = useData("yt", ["again"]), [all, set] = useState(false), L = (cards || []).filter((c) => c.change != null && c.before?.v != null && c.now?.v != null && Math.abs(c.change) >= 5).sort((a, b) => Math.abs(b.change) - Math.abs(a.change)).slice(0, 4), T = y?.channel?.notes || [], V = all ? T : T.slice(0, 3); if (!L.length && !T.length) return null;
  return <Panel t="What changed"><ul className="pg-list">{L.map((c) => <li key={c.k} className="an-chg"><span><b>{c.name}</b> {say(c.now, c.k)}</span><Change c={c} w={w} /></li>)}{V.map((n) => <li key={`n${n.id}`}><b>{n.title}</b><div>{n.detail}</div><small>{ago(n.at)}</small></li>)}</ul>{T.length > 3 && <div><Btn size="s" kind="quiet" onClick={() => set(!all)}>{all ? "Show less" : `Show all ${T.length}`}</Btn></div>}<p className="pg-src">Simple checks of the numbers. They do not know the reason.</p></Panel>;
}

const SORT = { hour: ["Last hour", "hour"], perHour: ["Views per hour", "perHour"], day: ["Last 24 hours", "day"], views: ["All views", "views"] };
const OWN = "Counted from our own reads of the public counters, not from YouTube's reports.";
export function Realtime() {
  const A = useAn("an-realtime", 45e3), { go } = useApp(), [by, set] = useState("hour"), [all, setAll] = useState(false);
  return <Got q={A}>{(d) => { const h = d.h48 || {}, m = d.m60 || {}, H = h.hours || [], M = m.points || [], tot = h.total?.v != null ? h.total : h.sofar, V = [...(d.videos || [])].sort((a, b) => (b[by] ?? -1) - (a[by] ?? -1)), span = h.total?.v != null || !h.sofar ? 48 : Math.max(1, Math.round((h.sofar.to - h.sofar.from) / 36e5)), n = (v, k) => (v == null ? <span className="u-2">No data</span> : k === "share" ? `${v}%` : N(v));
    return <><Cards big L={[{ k: "subs", name: "Subscribers", now: d.subs }, { k: "views", name: "Views in the last 60 minutes", now: m.total }, { k: "views", name: h.total?.v != null || !h.sofar ? "Views in the last 48 hours" : `Views in the last ${span} hours`, now: tot }].map((c, i) => ({ ...c, now: c.now || { v: null, why: "Not measured yet" }, k: i ? c.k : "subs" }))} />
      {h.total?.v == null && h.total?.why && <p className="pg-src">{h.total.why}.</p>}
      <div className="an-two wide_"><ChartCard t="Views each hour, 48 hours" h={230} head={[["Hour"], ["Views", 1]]} rows={timeRows(H, "views")} note={[OWN, gaps(H)].filter(Boolean).join(" ")}>{(x) => <Time points={H} k="views" name="Views" height={x} />}</ChartCard>
        <ChartCard t="Last 60 minutes" h={230} head={[["From"], ["Views", 1]]} rows={timeRows(M, "views")} note={[OWN, "Every column is five minutes.", gaps(M)].filter(Boolean).join(" ")}>{(x) => <Time points={M} k="views" name="Views" height={x} />}</ChartCard></div>
      {d.rising?.length > 0 && <Panel t="Growing fastest right now"><ul className="an-rise">{d.rising.slice(0, 5).map((v) => <li key={v.id}><button onClick={() => go("yt", v.id)}><img alt="" loading="lazy" src={v.thumb} /><span><b>{v.title}</b><small>{v.hour == null ? "No reading for the last hour" : `+${N(v.hour)} in the last hour`}{v.perHour != null ? `, ${N(v.perHour)} an hour before` : ""}</small></span><Icon i={TrendingUp} /></button></li>)}</ul></Panel>}
      <Panel t="What each video adds" sub={`Share is the part of all new views in the last ${span} hours.`} end={<Select label="Order" value={by} go={set} list={Object.entries(SORT).map(([k, [x]]) => [k, x])} />}><ul className="an-live">{(all ? V : V.slice(0, 8)).map((v) => <li key={v.id}><button onClick={() => go("yt", v.id)}><img alt="" loading="lazy" src={v.thumb} /><b>{v.title}</b><span className="v">{n(v[by])}<small>{SORT[by][0].toLowerCase()}</small></span><span className="s"><i style={{ width: `${Math.min(100, v.share || 0)}%` }} /></span><small className="p">{v.share == null ? "Share not known" : `${v.share}% of new views`}{by !== "views" ? `, ${N(v.views) ?? "no"} in all` : ""}</small></button></li>)}</ul>{V.length > 8 && <div><Btn size="s" kind="quiet" onClick={() => setAll(!all)}>{all ? "Show less" : `Show all ${V.length}`}</Btn></div>}</Panel>
      <p className="pg-src">This page asks again every 45 seconds while you look at it. YouTube updates its public counters in jumps, so a quiet minute is normal.</p></>; }}</Got>;
}

const sure = (x) => (x === "measured" ? <span className="an-tagged ok"><Icon i={Ruler} />Measured</span> : <span className="an-tagged"><Icon i={FlaskConical} />Possible reason</span>);
export { sure as Sure };
const plain = (n, i) => ({ k: n.k || "", name: n.name || `Number ${i + 1}` });
export function Insights() {
  const [at, set] = useState(""), A = useAn(`an-insights${at ? `?day=${at}` : ""}`), { go } = useApp();
  return <Got q={A} rows={2}>{(d) => { const r = d.report, O = d.older || [], pick = O.length > 0 && <Select label="Report of" value={at || "new"} go={(x) => set(x === "new" ? "" : x)} list={[["new", "Newest report"], ...O.map((x) => [x, date(`${x}T12:00`)])]} />;
    if (!r) return <><Empty icon={GraduationCap} title="No report yet"><p>{d.why ? `${d.why}.` : "The report is written every morning at 4:00."} It will say what our viewers did, what is only a guess, and what to try next.</p>{pick}</Empty></>;
    const many = (n) => `Counted on ${n} ${n === 1 ? "video" : "videos"}`, groups = (L) => [...new Set(L.map((f) => f.about || ""))].map((a) => [a, L.filter((f) => (f.about || "") === a)]), facts = (r.facts || []).filter((f) => f.sure === "measured"), guess = (r.facts || []).filter((f) => f.sure !== "measured"), Row = (f, i) => <li key={i}><p>{f.text}</p>{f.n > 0 && <p className={`base ${f.few ? "few" : ""}`}>{many(f.n)}{f.few ? ". Too few to be sure" : ""}</p>}{f.numbers?.length > 0 && <div className="nums">{f.numbers.map((n, i) => { const p = plain(n, i); return <Num key={i} f={n} {...p} />; })}</div>}</li>;
    return <><div className="pg-bar"><div className="u-grow"><h2 className="u-h2">{r.title || "What we learned from our audience"}</h2><p className="pg-sub">{r.day ? date(`${r.day}T12:00`) : ""}</p></div>{pick}</div>
      <Panel t="Measured" end={sure("measured")} sub="These come straight from the numbers. Press one to see its source.">{facts.length ? groups(facts).map(([a, L]) => <section className="an-about" key={a}>{a && <h3 className="u-h3">{a}</h3>}<ul className="an-facts">{L.map(Row)}</ul></section>) : <p className="pg-none">Nothing measured that day.</p>}</Panel>
      {guess.length > 0 && <Panel className="an-guess" t="Possible reasons" end={sure("guess")} sub="Claude's guesses. A hook test can show if one is right."><ul className="an-facts">{guess.map(Row)}</ul></Panel>}
      {r.said && !r.advice?.length && <p className="pg-none">{r.said}</p>}
      {r.advice?.length > 0 && <Panel t="For the next videos"><ul className="an-advice">{r.advice.map((a, i) => <li key={i}><Icon i={Lightbulb} /><div>{(a.for || a.kind) && <small className="who">{[{ short: "For Shorts", long: "For long videos", both: "For every video" }[a.for], a.kind === "test" ? "Only a test, too few videos" : ""].filter(Boolean).join(". ")}</small>}<b>{a.text}</b><p>{a.because ? `Because ${a.because.replace(/^because\s+/i, "")}` : ""}</p>{sure(a.sure)}</div></li>)}</ul></Panel>}
      {r.missing?.length > 0 && <Panel t="What we could not see"><ul className="an-miss">{r.missing.map((m, i) => <li key={i}>{typeof m === "string" ? m : <><b>{m.name || m.about}</b><p>{m.why || m.text}</p></>}</li>)}</ul></Panel>}
      <div className="u-row u-wrap"><Btn onClick={() => go("numbers", "tests")}>Test one of these</Btn><Btn kind="quiet" onClick={() => go("ideas")}>Today's ideas</Btn></div></>; }}</Got>;
}

/** the same figures on Home, small. Until the server knows them (or when it cannot give them) the older facts stay: children */
export function Glance({ children }) {
  const A = useAn("an-overview?range=28d"), d = A.d; if (!d) return A.e ? children : <div className="u-skel an-glance-wait" />;
  const by = new Map((d.cards || []).map((c) => [c.k, c])), L = [["subs", "Subscribers"], ["views", "Views, 28 days"], ["minutes", "Watch time, 28 days"], ["subs_net", "New subscribers"]].map(([k, n]) => [by.get(k), n]).filter(([c]) => c);
  return <><dl className="pg-facts two an-glance">{L.map(([c, n]) => <div className="pg-fact" key={c.k}><dt>{n}</dt><dd className={c.now?.v == null ? "none" : ""}><Num f={c.now} k={c.k} name={n} /></dd>{c.now?.v != null && <State f={c.now} />}</div>)}</dl><WhereHost /></>;
}
