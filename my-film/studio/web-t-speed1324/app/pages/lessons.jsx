// The two pages of the knowledge library: Skills (how Claude does each job) and What we learned (lessons with their evidence).
import { useState } from "react";
import { Check, FileText, FlaskConical, Hammer, Plus, Users } from "lucide-react";
import { ago, api, useApp, useData } from "../kit.jsx";
import { Btn, Dialog, Empty, Field, Icon, SearchBox, Section, Seg, Select, Switch, useSmall } from "../ui.jsx";
import { date, Loading, Page, Panel } from "./parts.jsx";
import { Look, Looks } from "../looks.jsx"; import { nameOf } from "../../lib/styles.mjs"; import "../css/learn.css";

export const nice = (n) => { const t = n.replace(/[-_]/g, " ").replace(/\b(yt|youtube)\b/i, "YouTube").replace(/\bvfx\b/i, "effects").replace(/\bthreejs\b/i, "Three.js").replace(/^rea video$/, "take a video apart").replace(/\bseo\b/i, "search texts").replace(/^ui figma/, "UI Figma"); return t[0].toUpperCase() + t.slice(1); };
const brief = (t) => { const x = t.replace(/^Older skill, use .*? instead\. /, "").replace(/^Use when a film has animation: [^:]+: (.)/, (_, c) => c.toUpperCase()).split(/(?<=[.:]) /)[0]; return x.length > 150 ? x.slice(0, 147).replace(/ \S*$/, "") + "…" : x; };
const LEVEL = { viewers: ["ok", "From viewer numbers", Users], checked: ["info", "Checked by us", Check], untested: ["warn", "Trying out", FlaskConical] };
const Level = ({ s }) => { const l = LEVEL[s]; return l ? <span className={`ln-lv ${l[0]}`}><Icon i={l[2]} />{l[1]}</span> : <span className="ln-lv">No lessons yet</span>; };
const has = (t, q) => q.toLowerCase().split(/\s+/).every((w) => t.toLowerCase().includes(w));
const many = (n, a, b = a + "s") => `${n} ${n === 1 ? a : b}`;

// ---- text from the skill files: headings, lists, tables, code, bold, links. No HTML is ever inserted
const where = (t, names) => { let last = null; return t.replace(/`(?:(?:studio\/blender|src\/films)\/(\w+)\/[\w.]+)?(?::\d+)?`(?: to `:\d+`)?(?: \(`(\w+)`\))?/g, (all, f, k) => { if (all === "``" || (!f && !/^`:\d/.test(all))) return all; last = f === "shadow" ? "shadow2" : f || last; const n = names[last]?.title || (last ? nice(last) : ""); return `${f ? `**${n}**` : "same film"}${k ? `, scene “${k}”` : ""}`; }).replace(/`(?:research|studio)\/[^`]*?([\w-]+)\.(?:md|json)`/g, (_, n) => `our notes “${n.replace(/^[\d-]+/, "").replace(/[-_]/g, " ").toLowerCase()}”`).replace(/`src\/films\/[^`]+`/g, "our film files"); };
const Line = ({ t }) => t.split(/(`[^`]+`|\*\*[^*]+\*\*|https?:\/\/[^\s)]+)/).map((x, i) => x.startsWith("`") && x.length > 2 ? <code key={i}>{x.slice(1, -1)}</code> : x.startsWith("**") && x.length > 4 ? <b key={i}>{x.slice(2, -2)}</b> : /^https?:/.test(x) ? <a key={i} href={x.replace(/[.,]$/, "")} target="_blank" rel="noreferrer">{new URL(x.replace(/[.,]$/, "")).hostname.replace("www.", "")}</a> : x);
const cells = (l) => l.trim().replace(/^\||\|$/g, "").split("|").map((x) => x.trim());
function Md({ t }) {
  const out = []; t.split(/(```[\s\S]*?(?:```|$))/).forEach((b, i) => {
    if (b.startsWith("```")) return out.push(<pre key={i} tabIndex="0">{b.replace(/^```\w*\n?/, "").replace(/\n?```$/, "")}</pre>);
    let g = null; const put = () => { if (!g) return; const k = out.length; if (g.k === "table") { const [h, ...r] = g.l.filter((l) => !/^\|[\s:|-]+$/.test(l.trim())).map(cells), H = h.some(Boolean); out.push(<div key={k} className="ln-table" tabIndex="0" role="region" aria-label="Table"><table>{H && <thead><tr>{h.map((c, j) => <th key={j}><Line t={c} /></th>)}</tr></thead>}<tbody>{r.map((c, j) => <tr key={j}>{c.map((x, m) => <td key={m} data-l={h[m] || undefined}><Line t={x} /></td>)}</tr>)}</tbody></table></div>); } else if (g.k === "p") out.push(<p key={k}><Line t={g.l.join(" ")} /></p>); else { const T = g.k; out.push(<T key={k}>{g.l.map((x, j) => <li key={j}><Line t={x} /></li>)}</T>); } g = null; };
    for (const l of b.split("\n")) { const s = l.trim(), h = s.match(/^#+ (.+)/), li = s.match(/^(?:[-*]|(\d+)\.) (.+)/), k = s.startsWith("|") ? "table" : li ? (li[1] ? "ol" : "ul") : "p"; if (!s) { put(); continue; } if (h) { put(); out.push(<h3 key={out.length}>{h[1]}</h3>); continue; } if (k === "p" && g && g.k !== "table" && /^\s{2,}/.test(l)) { g.l[g.l.length - 1] += ` ${s}`; continue; } if (g?.k !== k) { put(); g = { k, l: [] }; } g.l.push(li ? li[2] : s); } put();
  }); return <div className="ln-md">{out}</div>;
}

// ---- skills
const SHOW = [["all", "All"], ["proven", "Proven"], ["trying", "Trying out"], ["work", "Needs work"], ["off", "Off"]];
export function Skills() {
  const [S, load, e] = useData("skills", ["event", "again"]), [t, set] = useState(""), [k, setK] = useState("all"), [lk, setLk] = useState("all"), small = useSmall(); if (!S) return <Loading e={e} again={load} />;
  const now = S.filter((s) => !s.replaced), old = S.filter((s) => s.replaced), IS = { all: () => true, proven: (s) => ["viewers", "checked"].includes(s.state), trying: (s) => s.state === "untested" || s.learned?.untested > 0, work: (s) => s.weak > 0 || s.problem, off: (s) => !s.on };
  const own = (s, x = lk) => x === "all" || s.style === x, L = (t ? S : now).filter((s) => IS[k](s) && own(s) && has(`${nice(s.name)} ${s.name} ${s.say || ""} ${s.about} ${s.groupName}`, t)), G = [...new Set(L.map((s) => s.group))].sort((a, b) => ["story", "picture", "people", "sound", "edit", "check", "youtube", "tools"].indexOf(a) - ["story", "picture", "people", "sound", "edit", "check", "youtube", "tools"].indexOf(b));
  const list = SHOW.map(([i, n]) => [i, `${n} ${now.filter(IS[i]).length}`]);
  return <div className="pg-stack ln"><p className="pg-sub">A skill tells Claude how to do one job, like moving the camera or mixing sound. Claude opens the right one before each step.</p>
    <div className="ln-bar"><SearchBox value={t} go={set} label="Search skills" />{small ? <Select label="Show" value={k} go={setK} list={list} /> : <Seg label="Show" now={k} go={setK} list={list} />}</div><Looks now={lk} go={setLk} n={(x) => now.filter((s) => own(s, x)).length} />{lk !== "all" && <p className="pg-sub">These are only for {nameOf(lk)}. {now.filter((s) => !s.style && s.group !== "tools").length} more skills are for every style.</p>}
    {G.filter((g) => g !== "tools" || t || k !== "all" || lk !== "all").map((g) => <section key={g} className="ln-group"><h2 className="u-h2">{L.find((s) => s.group === g).groupName}</h2><div className="ln-cards">{L.filter((s) => s.group === g).map((s) => <Card key={s.where + s.id} s={s} />)}</div></section>)}
    {!L.length && <Empty title={lk !== "all" && !now.some((s) => own(s)) ? `No skill only for ${nameOf(lk)} yet` : "No skill matches"}><p>Try another word, or show all skills.</p></Empty>}
    {!t && k === "all" && lk === "all" && G.includes("tools") && <Section title="Guides for the programs" end={L.filter((s) => s.group === "tools").length}><p className="pg-sub ln-gap">Manuals for the programs Claude works with. They come from their makers or serve other projects.</p><div className="ln-cards">{L.filter((s) => s.group === "tools").map((s) => <Card key={s.where + s.id} s={s} />)}</div></Section>}
    {!t && k === "all" && lk === "all" && old.length > 0 && <Section title="Older skills" end={old.length}><p className="pg-sub ln-gap">Each of these was replaced by a better one. They are kept so nothing is lost.</p><div className="ln-cards">{old.map((s) => <Card key={s.id} s={s} />)}</div></Section>}</div>;
}
function Card({ s }) {
  const { go } = useApp();
  return <button className={`ln-card${s.replaced ? " old" : ""}`} onClick={() => go("learn", "skills", s.id)}><b>{nice(s.name)}{!s.on && <i>Off</i>}{s.style && <> <Look k={s.style} /></>}</b><span>{s.say || brief(s.about)}</span>
    <small>{s.problem ? <em className="u-bad">Has a problem</em> : s.replaced ? `Now: ${s.replaced.map(nice).join(", ")}` : <>{s.state && s.state !== "none" && <Level s={s.state} />}{s.films > 0 && <em>{many(s.films, "video")}</em>}<em>Changed {ago(s.updated)}</em></>}</small></button>;
}
const Films = ({ did, names }) => { const F = Object.entries(did || {}).filter(([, l]) => l.length), top = Math.max(1, ...F.flatMap(([, l]) => l.map((x) => x[1]))); return F.length > 0 && <Panel t="Used in our videos" sub="Counted from the finished scenes. Each number is how many scenes use it."><div className="ln-films">{F.map(([f, l]) => <div key={f}><h3>{names[f]?.title || nice(f)}</h3><ul>{l.slice().sort((a, b) => b[1] - a[1]).map(([n, c]) => <li key={n}><span>{n}</span><i><u style={{ width: `${(100 * c) / top}%` }} /></i><b className="u-num">{c}</b></li>)}</ul></div>)}</div></Panel>; };

/** one skill: what it does, when, how, what is proven, and where it was used */
export function SkillPage({ id }) {
  const { go, say } = useApp(), [P, load, e] = useData(`skillpage?id=${encodeURIComponent(id)}`, ["event"]), [c, setC] = useState(null), back = ["Skills", () => go("learn", "skills")];
  if (!P) return <Page t={nice(id)} wide back={back}><Loading e={e} again={load} /></Page>;
  const turn = () => api("toggle", { id: P.id, on: !P.on }).then(() => { load(); say(`${nice(P.name)} is ${P.on ? "off" : "on"}. Claude sees it in its next conversation.`); }).catch((x) => say(x.message, true)), N_ = P.names || {}, plain = (t) => where(t, N_);
  return <Page t={nice(P.name)} sub={P.say || brief(P.about)} wide className="ln" back={back} actions={P.can && <label className="ln-on"><span>{P.on ? "On" : "Off"}</span><Switch on={P.on} go={turn} label={`${nice(P.name)} on or off`} /></label>}>
    <div className="pg-stack">
      {P.replaced && <p className="ln-old">This is an older skill. Claude now uses {P.replaced.map((r, i) => <span key={r}>{i > 0 && " and "}<button onClick={() => go("learn", "skills", r)}>{nice(r)}</button></span>)}.</p>}
      <dl className="ln-facts"><div><dt>State</dt><dd>{P.state && P.state !== "none" ? <Level s={P.state} /> : "No lessons yet"}</dd></div><div><dt>Videos behind it</dt><dd>{P.films || "None yet"}</dd></div><div><dt>Lessons</dt><dd>{P.lessons.length || "None yet"}</dd></div><div><dt>Last changed</dt><dd>{ago(P.updated)}</dd></div></dl>
      {P.problem && <p className="u-bad">{P.problem}</p>}
      {(P.purpose || P.when) ? <Panel><div className="ln-two">{P.purpose && <div><h3>What it is for</h3><Md t={plain(P.purpose)} /></div>}{P.when && <div><h3>When Claude uses it</h3><Md t={plain(P.when)} /></div>}</div></Panel> : <Panel t="What it is for"><p>{P.about.replace(/^Older skill, use .*? instead\. /, "")}</p></Panel>}
      {P.techniques && <Panel t="How it works"><Md t={plain(P.techniques)} /></Panel>}
      {(P.proven || P.trying) && <div className="ln-two wide">{P.proven && <Panel t="Proven" className="ln-ok"><Md t={plain(P.proven)} /></Panel>}{P.trying && <Panel t="Still trying out" className="ln-try"><Md t={plain(P.trying)} /></Panel>}</div>}
      <Films did={P.did} names={N_} />
      {P.examples && <Panel t="Examples from our videos"><Md t={plain(P.examples)} /></Panel>}
      {P.lessons.length > 0 && <Panel t="Lessons behind it"><Lessons L={P.lessons} names={N_} /></Panel>}
      {P.mistakes && <Panel t="Common mistakes"><Md t={plain(P.mistakes)} /></Panel>}
      {P.sources.length > 0 && <Panel t="Where it comes from"><Md t={plain(P.sources.map((x) => `- ${x}`).join("\n"))} /></Panel>}
      <Section title="For Claude: code, checks and the file"><div className="ln-tech">{P.how && <><h3>Code</h3><Md t={P.how} /></>}{P.checks && <><h3>Checks</h3><Md t={P.checks} /></>}
        {c && <p className={c.problems.length ? "u-bad" : "u-ok"}>{c.problems.length ? c.problems.map((p) => `${p.file}: ${p.why}`).join("; ") : `${many(c.checked, "file")} in order.`} <span className="u-2">{c.note}</span></p>}
        <div className="u-row u-wrap"><Btn size="s" do={() => api("testskill", { id: P.id }).then(setC)}>Check the files</Btn><Btn size="s" icon={FileText} onClick={() => go("studio", "file", P.path)}>Open the file</Btn></div></div></Section>
    </div></Page>;
}

// ---- lessons
const Source = ({ t }) => /^https?:/.test(t) ? <Line t={t} /> : /\.(md|json|py|mjs)\b/.test(t) ? `Our own notes (${t.split("/").pop().replace(/\.\w+$/, "").replace(/[-_]/g, " ").toLowerCase()})` : t;
function Lessons({ L, names, topic }) {
  const { go } = useApp(); return <ul className="ln-list">{L.map((l) => <li key={l.id}><details><summary><span className="tx">{l.text}</span><span className="mt"><Level s={l.status} />{topic && <em>{topic[l.cat]}</em>}{l.mistake && <em>From a mistake</em>}{l.rule && <em>Fixed rule</em>}</span></summary>
    <dl>{l.evidence && <div><dt>How we know</dt><dd>{l.evidence}</dd></div>}{l.weak && <div><dt>What is missing</dt><dd>{l.weak}</dd></div>}{l.films?.length > 0 && <div><dt>Videos</dt><dd>{l.films.map((f) => names[f]?.title || nice(f)).join(", ")}</dd></div>}{l.source && <div><dt>Source</dt><dd><Source t={l.source} />{l.date && `, ${date(l.date)}`}</dd></div>}{l.skill?.length > 0 && <div><dt>Skills</dt><dd className="sk">{l.skill.map((s) => <button key={s} onClick={() => go("learn", "skills", s)}>{nice(s)}</button>)}</dd></div>}</dl></details></li>)}</ul>;
}
const KIND = [["all", "All"], ["viewers", "From viewer numbers"], ["checked", "Checked by us"], ["untested", "Trying out"], ["weak", "Needs work"]];
export function Knowledge() {
  const [K, load, e] = useData("learned", ["event"]), { go } = useApp(), small = useSmall(), [t, set] = useState(""), [c, setC] = useState("all"), [k, setK] = useState("all"), [lk, setLk] = useState("all"), [n, more] = useState(20), [add, setAdd] = useState(false); if (!K) return <Loading e={e} again={load} />;
  const T = Object.fromEntries(K.topics.map((x) => [x.id, x.name])), ok = (l, s = k) => s === "all" || (s === "weak" ? !!l.weak : l.status === s), hit = (l) => has(`${l.text} ${l.evidence} ${T[l.cat]}`, t), RANK = { viewers: 0, checked: 1, untested: 2 }, own = (l, x = lk) => x === "all" || l.styles?.includes(x), A = K.lessons.filter((l) => ok(l) && own(l) && hit(l)).sort((a, b) => RANK[a.status] - RANK[b.status]), L = A.filter((l) => c === "all" || l.cat === c), cnt = (id) => A.filter((l) => l.cat === id).length;
  const kinds = KIND.map(([i, x]) => [i, `${x} ${K.lessons.filter((l) => ok(l, i)).length}`]), turn = (f) => (v) => { f(v); more(20); }, topics = K.topics.filter((x) => cnt(x.id) || x.id === c), weak = K.lessons.filter((l) => l.weak);
  return <div className="pg-stack ln"><div className="ln-head"><p className="pg-sub u-grow">Before each step Claude reads the lessons that fit it. They are notes, not training: the AI itself does not change.</p><Btn kind="main" icon={Plus} onClick={() => setAdd(true)}>Add a lesson</Btn></div>
    <div className="ln-sum">{["viewers", "checked", "untested"].map((s) => { const [cl, name, I] = LEVEL[s]; return <button key={s} className={cl} aria-pressed={k === s} onClick={() => turn(setK)(k === s ? "all" : s)}><Icon i={I} /><b className="u-num">{K.lessons.filter((l) => l.status === s).length}</b><span>{name}</span></button>; })}<button className="work" aria-pressed={k === "weak"} onClick={() => turn(setK)(k === "weak" ? "all" : "weak")}><Icon i={Hammer} /><b className="u-num">{weak.length}</b><span>Needs work</span></button></div>
    <div className="ln-bar"><SearchBox value={t} go={turn(set)} label="Search lessons" />{small ? <Select label="Topic" value={c} go={turn(setC)} list={[["all", "All topics"], ...topics.map((x) => [x.id, `${x.name} (${cnt(x.id)})`])]} /> : <Select label="Show" value={k} go={turn(setK)} list={kinds} />}</div><Looks now={lk} go={turn(setLk)} n={(x) => K.lessons.filter((l) => own(l, x)).length} />{lk !== "all" && <p className="pg-sub">Lessons that were seen in a film made in {nameOf(lk)}. {K.lessons.filter((l) => !l.styles?.length).length} more have no film behind them and count for every style.</p>}
    <div className="ln-body">{!small && <nav aria-label="Topics"><button aria-current={c === "all" || undefined} onClick={() => turn(setC)("all")}>All topics<small>{A.length}</small></button>{topics.map((x) => <button key={x.id} aria-current={c === x.id || undefined} onClick={() => turn(setC)(x.id)}>{x.name}<small>{cnt(x.id)}</small></button>)}</nav>}
      <div className="ln-main">{k === "weak" && <p className="pg-sub">These lessons still miss something: a finished video, a number from viewers, or a second test.</p>}<Lessons L={L.slice(0, n)} names={K.names} topic={c === "all" ? T : null} />{L.length > n && <Btn className="ln-more" onClick={() => more(n + 30)}>Show {Math.min(30, L.length - n)} more</Btn>}{!L.length && <Empty title="No lesson matches"><p>Try another word or topic.</p></Empty>}</div></div>
    <section className="ln-group"><h2 className="u-h2">What our videos really used</h2><p className="pg-sub">Counted from the finished scenes of each video.</p><div className="ln-used">{K.films.map((f) => <div key={f.film}><h3>{K.names[f.film]?.title || f.title || nice(f.film)}</h3><p>{many(f.scenes, "scene")}, half of them shorter than {f.middle} s</p><ul>{f.tech.filter((x) => x.n > 0).sort((a, b) => b.n - a.n).slice(0, 7).map((x) => <li key={x.id}><span>{x.name}</span><b className="u-num">{x.n}</b></li>)}</ul></div>)}</div></section>
    <Section title="The notes behind it" end={K.files.length}><ul className="ln-files">{K.files.map((x) => <li key={x.id}><b>{x.name}</b><div>{x.files.map((f) => <button key={f.path} disabled={f.missing} onClick={() => go("studio", "file", f.path)}><Icon i={FileText} /><span>{f.name.replace(/^Skill: (.+)/, (_, s) => `Skill: ${nice(s)}`)}</span><small>{f.missing ? "Missing" : ago(f.at)}</small></button>)}</div></li>)}</ul></Section>
    {add && <Add K={K} first={c === "all" ? "mistakes" : c} close={() => setAdd(false)} done={load} />}</div>;
}
function Add({ K, first, close, done }) {
  const [c, sc] = useState(K.topics.some((x) => x.id === first) ? first : K.topics[0].id), [t, set] = useState(""), [v, setV] = useState(""), [f, setF] = useState("none"), { say } = useApp();
  return <Dialog title="Add a lesson" close={close} foot={<><Btn onClick={close}>Cancel</Btn><Btn kind="main" disabled={!t.trim()} do={async () => { await api("learn", { category: c, text: t.trim(), evidence: v.trim() || undefined, film: f === "none" ? undefined : f }); done(); say("Saved. Claude reads it before the next step it fits."); close(); }}>Save</Btn></>}><div className="ln-form">
    <Field name="What did we learn?"><textarea className="u-ta" rows="3" value={t} onChange={(x) => set(x.target.value)} placeholder="Say it as one thing to do or to avoid" /></Field>
    <Field name="How do we know?" hint="Optional. Without it the lesson starts as Trying out."><textarea className="u-ta" rows="2" value={v} onChange={(x) => setV(x.target.value)} placeholder="A number, a review, or what you saw" /></Field>
    <div className="ln-two"><Field name="Topic"><Select label="Topic" value={c} go={sc} list={K.topics.map((x) => [x.id, x.name])} /></Field><Field name="Video"><Select label="Video" value={f} go={setF} list={[["none", "No special video"], ...Object.entries(K.names).map(([i, x]) => [i, x.title || nice(i)])]} /></Field></div></div></Dialog>;
}
