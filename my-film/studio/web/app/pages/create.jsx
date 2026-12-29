import {OfflineShort} from "../engine.jsx";
import {Engine,useEngine} from "../engine.jsx";
// Create: one big button that does everything, ten kinds of video below it, and the page where a finished preview gets its yes. The kinds come from lib/recipes.mjs, the same table Claude works with.
import { useEffect, useMemo, useState } from "react";
import { Check, ChevronRight, Lightbulb, GraduationCap, Paperclip, Pause, Play, RefreshCw, Sparkles, Square, WandSparkles, X } from "lucide-react";
import { api, dur, pick, useApp, useData } from "../kit.jsx";
import { Bar, Btn, Dialog, Empty, Icon, Section, Seg, Select, useSmall } from "../ui.jsx";
import { HOOK, HOOK_PARTS, JUDGED, RECIPES, STORY_CHECK, formatIn, mayMusic, moreOf, recipe } from "../../lib/recipes.mjs"; import { Animation, Look, types, useReady } from "../looks.jsx"; import { Arranged, Cues, Music, keptLook, useSong } from "../music.jsx";
import { PromptBox, usePrompt } from "../prompt.jsx"; import { Mommy, Tater } from "./mommy.jsx";
import { Loading, Note, Page, Panel } from "./parts.jsx";

export const KINDS = [...RECIPES.map((r) => r.k), "approve"];
const LONG = [120, 180, 240, 360, 480], SHORT = [20, 30, 45, 60, 90, 120, 150, 180], OPEN = "Let StudioCraft decide", GOAL = { long: "Long videos count toward the watch hours YouTube asks for.", short: "Shorts bring people in, but do not count toward those watch hours." };
const Pic = ({ v, wide }) => <img alt="" src={`/m/thumb/${v.id}?${v.stamp}`} width={wide ? 320 : 180} height={wide ? 180 : 320} loading="lazy" decoding="async" />;
/** the text says one format, the button another: said before the start, and one press puts it right. The button still decides */
function OtherFormat({ text, now, set }) { const w = useMemo(() => formatIn(text), [text]); if (!w || w === now) return null; const n = (k) => (k === "long" ? "a long video" : "a Short"); return <div className="cr-fmt" role="status"><p>Your text asks for <b>{n(w)}</b>, but <b>{now === "long" ? "Long video" : "Short"}</b> is chosen. It would be made as {n(now)}.</p><Btn onClick={() => set(w)}>Make it {n(w)}</Btn></div>; }
/** covers of our own finished videos of this kind */
const shown = (r, V) => (r.k === "previous" ? (V || []).filter((v) => v.thumb).slice(0, 3) : (r.cover || []).map((id) => V?.find((v) => v.id === id && v.thumb)).filter(Boolean));

export function Create({ a }) {
  const { go } = useApp(), [V] = useData("sources");
  if (a[0] === "approve" && a[1]) return <Approve key={a[1]} f={a[1]} />;
  if (a[0] === "mommy") return <Mommy show={a[1] === "story" ? "story" : "bunny"} />;
  const r = a[0] && a[0] !== "auto" ? recipe(a[0]) || recipe("custom") : null, idea = a[0] && !recipe(a[0]) ? a[0] : a[1] || "";
  if (r) return <Page t={r.name} sub={r.line} slim back={["Create", () => go("create")]}><Form key={r.k} r={r} idea={r.k === "previous" ? "" : idea} from={r.k === "previous" ? idea : ""} V={V} /></Page>;
  return <Page t="Create" slim className="cr"><Board /><Generate />
    <section><h2 className="pg-h">Or choose what to make</h2><div className="cr-kinds">{RECIPES.filter((x) => x.k !== "auto").map((x) => <Kind key={x.k} r={x} L={shown(x, V)} to={() => go("create", x.k)} />)}</div></section>
    <div className="cr-more"><button onClick={() => go("ideas")}><Icon i={Lightbulb} big /><span><b>Saved ideas</b><small>Everything that was thought of and not made yet</small></span><Icon i={ChevronRight} /></button><button onClick={() => go("learn")}><Icon i={GraduationCap} big /><span><b>What we learned</b><small>The lessons Claude reads before it works</small></span><Icon i={ChevronRight} /></button></div>
  </Page>;
}
const Kind = ({ r, L, to }) => <button className="cr-kind" onClick={to}><span className={`art${L[0] && !L[0].short ? " wide" : ""}`}>{L.length ? L.slice(0, L[0].short ? 3 : 1).map((v) => <Pic key={v.id} v={v} wide={!v.short} />) : r.k === "mommy" ? <Tater /> : <Icon i={WandSparkles} big />}</span><span className="tx"><b>{r.name}</b><small>{r.line}</small></span></button>;

// ---- one press
function Generate() {
  const model=useEngine();
  const { say, on } = useApp(), [R_] = useData("refs"), [B, load] = useData("making", ["make", "again"]), [kind, setKind] = useState("long"), wish = usePrompt("auto"), [more, setMore] = useState({}), [len, setLen] = useState(null), [look, setLook] = useState(() => keptLook("auto")), song = useSong("auto", look), [type, setType] = useState("any"), [ref, setRef] = useState("none"), can = useReady(look), T_ = types(look), t = T_.find((x) => x.k === type), busy = B?.find((x) => x.auto && x.state !== "ready" && !["paused", "failed", "stopped"].includes(x.state));
  const start = async () => { const note = wish.t, x = await api("generate", { engine:model.engine, kind, note, more, animation: look, type: t?.k, ref: ref === "none" ? undefined : ref, seconds: len || undefined, track: song.track, song: song.song }); wish.sent(note, x.film); song.clear(); say("StudioCraft is looking for the strongest idea"); await load(); scrollTo({ top: 0, behavior: "smooth" }); };
  return <section className="cr-auto" aria-label="Generate for me"><div className="hd"><span className="ic"><Icon i={Sparkles} big /></span><div><h2>Generate for me</h2><p>StudioCraft looks at what people watch and at our own numbers, picks the strongest new idea and makes the whole video. You decide at the end.</p></div></div>
    <Engine {...model} draft={wish}/>
    <div className="go fmt"><span className="hd_">Video format</span><Seg label="Video format" now={kind} go={(k) => { setKind(k); setLen(null); }} list={[["long", "Long video"], ["short", "Short"]]} /></div><Animation now={look} set={(k) => { setLook(k); setMore({}); if (!types(k).some((x) => x.k === type)) setType("any"); }} />{look === "stick" && <Music m={{ ...song, mute: more.voice === "No voice" }} seconds={len} long={kind === "long"} />}
    <div className="pr-f"><span className="hd_">Story idea or wish</span><PromptBox p={wish} name="wish" label="Story idea or wish" placeholder="For example: something with winter, or nothing scary. You can also paste a whole plan. Leave it empty and Claude chooses." /></div>
    <OtherFormat text={wish.t} now={kind} set={(k) => { setKind(k); setLen(null); }} />
    {kind==="short"&&<OfflineShort idea={wish.t}/>}
    <div className="go"><Btn kind="main" size="l" icon={Sparkles} disabled={!model.engine || !!busy || !B || !on || !can || !!song.why || wish.over > 0} do={start}>Generate for me</Btn></div>{song.why && !busy && <p className="u-small cr-why" role="status">{song.why}</p>}
    <p className="u-small u-2">{busy ? "One video is already being made for you. The next one can start when it is finished." : `${GOAL[kind]} Nothing is uploaded, and no paid service is used.`}</p>
    <Section title="More choices" end="Optional"><div className="cr-opts"><div className="u-field"><span>Content type</span><Select label="Content type" value={type} go={setType} list={[["any", OPEN], ...T_.map((x) => [x.k, x.name])]} /></div><Length long={kind === "long"} len={len} go={setLen} any /><More v={more} set={setMore} look={look} music={mayMusic(look, t?.k)} />{R_?.refs?.length > 0 && <div className="u-field"><span>Reference video</span><Select label="Reference video" value={ref} go={setRef} list={[["none", "None"], ...R_.refs.map((x) => [String(x.id), x.title.slice(0, 60)])]} /></div>}{t && <p className="wide u-small u-2">{t.name}: {t.line}.</p>}</div></Section></section>;
}
const Length = ({ long, len, go, any }) => <div className="u-field"><span>Length</span><Select label="Length" value={len || "any"} go={(x) => go(x === "any" ? null : +x)} list={[...(any ? [["any", OPEN]] : []), ...[...new Set([...(long ? LONG : SHORT), ...(len ? [len] : [])])].sort((a, b) => a - b).map((x) => [x, x % 60 || x < 60 ? `${x} seconds` : `${x / 60} ${x === 60 ? "minute" : "minutes"}`])]} /></div>;
/** what fits the style only. Music is a question only for battles and competitions, stories never have it */
const More = ({ v, set, look, music }) => moreOf(look).filter(([k]) => k !== "music" || look !== "stick").map(([k, n, L]) => k === "music" && !music ? <div className="u-field" key={k}><span>{n}</span><p className="u-small u-2 cr-nomu">Stories have no music, only the voice and sounds.</p></div> : <div className="u-field" key={k}><span>{n}</span><Select label={n} value={v[k] || "any"} go={(x) => set({ ...v, [k]: x === "any" ? undefined : x })} list={[["any", OPEN], ...L.map((x) => [x, x])]} /></div>);

// ---- what is being made now, in seven stages
const SAY = { running: "Working on it", waiting: "Waiting for its turn", pausing: "Pausing", stopping: "Stopping", paused: "Paused", failed: "Something went wrong", ready: "Ready for you" };
function Board() {
  const [B, load] = useData("making", ["make", "again", "renders", "jobs"]), on = !!B?.some((x) => x.state === "running"); useEffect(() => { /* workers inside one step come and go without a message */ if (!on) return; const i = setInterval(load, 5000); return () => clearInterval(i); }, [on, load]); if (!B?.length) return null;
  return <div className="cr-board">{B.map((x) => <Making key={x.film} x={x} load={load} />)}</div>;
}
export function Way({ stages }) {
  const now = stages.find((s) => s.state === "on") || stages.find((s) => s.state !== "done"), n = stages.filter((s) => s.state === "done").length;
  return <div className="cr-way"><div className="seg_" role="img" aria-label={`${n} of ${stages.length} stages are done${now ? `. Now: ${now.n}` : ""}`}>{stages.map((s) => <i key={s.n} data-s={s === now && s.state !== "done" ? "on" : s.state} />)}</div>
    <Section title={now ? now.n : "Every stage is done"} end={`${n} of ${stages.length} stages`}><ol>{stages.map((s) => <li key={s.n} data-s={s.state}><b>{s.n}</b><ul>{s.steps.map((x) => <li key={x.t} data-done={x.done || undefined}><i>{x.done && <Icon i={Check} />}</i><span>{x.t}{x.note && <small>{x.note}</small>}</span></li>)}</ul></li>)}</ol></Section></div>;
}
function Making({ x, load }) {
  const { go } = useApp(), act = (what) => () => api("make", { film: x.film, do: what }).then(load), busy = ["running", "waiting", "pausing", "stopping"].includes(x.state), left = x.state === "running" && x.left > 0 ? `${x.rough ? "about " : ""}${dur(x.left / 1000)} left` : "";
  return <section className={`cr-now${x.approve ? " yes" : ""}`} aria-label={x.title}><header><div className="u-grow"><p className="st_"><i className={`u-dot ${x.state === "failed" ? "bad" : x.state === "ready" ? "ok" : x.state === "running" ? "live" : ""}`} />{SAY[x.state] || x.state}{left && <span>{left}</span>}</p><h2>{x.title} {x.look && <Look k={x.look} />}</h2></div>{!x.approve && <b className="u-num">{Math.round(x.percent || 0)}%</b>}</header>
    <p className={x.state === "failed" ? "u-bad" : "u-2"}>{x.approve ? "The preview, the covers and the text are finished. Nothing goes on without your yes." : x.state === "failed" ? x.note || "It stopped by itself. Try again goes on from the last finished step." : x.waits || x.now || x.note || (x.state === "paused" ? "It goes on where it stopped." : "")}</p>
    {busy && x.agents?.length > 0 && <p className="u-2 u-num cr-who">{x.agents.length} {x.agents.length === 1 ? "agent" : "agents"} working: {[...new Set(x.agents)].map((a) => { const n = x.agents.filter((b) => b === a).length; return n > 1 ? `${a} (${n})` : a; }).join(", ")}</p>}
    <Way stages={x.stages} />
    <div className="acts">{x.approve ? <Btn kind="main" size="l" icon={Play} onClick={() => go("create", "approve", x.film)}>Watch it and decide</Btn> : <Btn icon={Play} onClick={() => go("live", x.film)}>Watch live</Btn>}{x.state === "failed" && <Btn kind="main" icon={RefreshCw} do={act("retry")}>Try again</Btn>}{x.state === "paused" && <Btn kind="main" icon={Play} do={act("resume")}>Go on</Btn>}{["running", "waiting"].includes(x.state) && <><Btn kind="quiet" icon={Pause} do={act("pause")}>Pause</Btn><Btn kind="quiet" icon={Square} do={act("stop")}>Stop</Btn></>}</div>
    {busy && <p className="cr-away">You can close your phone. The computer keeps working, as long as it stays on.</p>}</section>;
}

// ---- one kind of video
function Form({ r, idea, from, V }) {
  const model=useEngine();
  const { go, say, on } = useApp(), either = r.format === "either", text = usePrompt(`make-${r.k}`, idea), t = text.t, [long, setLong] = useState(r.format !== "short"), [len, setLen] = useState(r.format === "short" ? r.seconds : 240), [sub, setSub] = useState(r.choices?.[0][0]), [old, setOld] = useState(from), [more, setMore] = useState({}), [F, setF] = useState([]), [look, setLook] = useState(() => (r.k === "mommy" ? "normal" : keptLook(r.k))), song = useSong(r.k, look), can = useReady(look), prev = r.k === "previous", L = prev ? [] : shown(r, V), hint = r.ask;
  const start = async () => { const words = t, x = await api("create", { engine:model.engine, recipe: r.k, sub, from: prev ? old : undefined, idea: words, kind: long ? "long" : "short", seconds: len, more, animation: look, refs: F.map((f) => f.path), until: "approve", track: song.track, song: song.song }); text.sent(words, x.film); song.clear(); say("Claude starts on your video"); go("live", x.film); };
  const format = (l) => { setLong(l); setLen(l ? 240 : r.format !== "long" && r.seconds <= 60 ? r.seconds : 45); };
  const add = () => pick("image/*,.txt,.md,.pdf", (data, name) => api("attach", { name, data }).then((y) => setF((x) => [...x, { ...y, name }])).catch((x) => say(x.message, true)), "b64");
  return <div className="pg-make cr-form">
    <Engine {...model} draft={text}/>
    {r.choices && <div className="cr-subs" role="radiogroup" aria-label="Which kind">{r.choices.map(([k, n, line]) => <button key={k} role="radio" aria-checked={k === sub} onClick={() => setSub(k)}><b>{n}</b><small>{line}</small></button>)}</div>}
    {prev && <section><h2 className="pg-h">Which video?</h2>{!V ? <Loading rows={1} /> : <div className="cr-old" role="radiogroup" aria-label="Which video">{V.map((v) => <button key={v.id} role="radio" aria-checked={v.id === old} onClick={() => setOld(v.id)}><span className={v.short ? "" : "wide"}>{v.thumb && <Pic v={v} wide={!v.short} />}</span><small>{v.title}</small></button>)}</div>}</section>}
    <PromptBox p={text} name="idea" className="tall" label={prev ? "What should be different" : "Your idea"} placeholder={prev ? `What should be different? For example: ${hint}` : `For example: ${hint}`} foot={<>{F.map((f, i) => <span key={i} className="pg-file">{f.name}<button aria-label={`Remove ${f.name}`} onClick={() => setF(F.filter((_, j) => j !== i))}><Icon i={X} /></button></span>)}<Btn kind="quiet" size="s" icon={Paperclip} onClick={add}>Add a picture or text as an example</Btn></>} />
    <div className="opts">{either && <div className="u-field"><span>Format</span><Seg label="Format" now={long ? "l" : "s"} go={(k) => format(k === "l")} list={[["l", "Long video"], ["s", "Short"]]} /></div>}<Length long={long} len={len} go={setLen} /></div>{r.k !== "mommy" && <Animation now={look} set={(k) => { setLook(k); setMore({}); }} />}{look === "stick" && <Music m={{ ...song, mute: more.voice === "No voice" }} seconds={len} long={long} />}
    {!long&&!prev&&<OfflineShort idea={text.t}/>}
    <p className="u-small u-2">{GOAL[long ? "long" : "short"]}{look === "stick" ? "" : r.music === "phonk" ? " Music is only used when a track with clear rights is on the computer." : " No music: only the voice, sound effects and quiet background sound."}</p>
    <Section title="More choices" end="Optional"><div className="cr-opts"><More v={more} set={setMore} look={look} music={r.music === "phonk"} /></div></Section>
    {either && <OtherFormat text={t} now={long ? "long" : "short"} set={(k) => format(k === "long")} />}
    <div className="end"><Btn kind="main" size="l" disabled={!model.engine || !on || !can || !!song.why || text.over > 0 || (prev ? !old : !t.trim())} do={start}>Create the video</Btn>{song.why && <span className="u-small cr-why" role="status">{song.why}</span>}<span className="u-small u-2">You see the preview, the covers and the text before anything is finished.</span></div>
    {L.length > 0 && <section><h2 className="pg-h">Made by us before</h2><div className="cr-ex">{L.map((v) => <button key={v.id} onClick={() => go("videos", v.id)}><span className={v.short ? "" : "wide"}><Pic v={v} wide={!v.short} /></span><small>{v.title}</small></button>)}</div></section>}
  </div>;
}

/** the words this video was made from, whole */
function Asked({ f }) { const [d] = useData(`request?film=${f}`, []); return d?.text?.trim() ? <div className="pr-ask"><Section title="What you asked for" end={`${d.chars.toLocaleString("en")} ${d.chars === 1 ? "character" : "characters"}`}><p className="pr-asked" tabIndex={0}>{d.text}</p></Section></div> : null; }

// ---- the yes
const READ = (s) => (s.state === "today" ? "read today" : s.state === "saved" ? `saved numbers from ${s.date}` : "not read");
function Approve({ f }) {
  const { go, say, on } = useApp(), small = useSmall(), [A, load, e] = useData(`approval?film=${encodeURIComponent(f)}`, ["make", "again"]), [big, setBig] = useState(null), back = ["Create", () => go("create")];
  if (!A) return <Page t="Your video" back={back} wide><Loading e={e} again={load} /></Page>;
  const s = A.state, open = A.faults.filter((x) => x.state !== "fixed"), small_ = A.small || [], line = (x, i) => <li key={i}>{x.n > 0 && <b>Scene {x.n}: </b>}{x.say}</li>, H = A.hooks?.hooks || [], won = H.find((h) => h.id === A.hooks?.chosen), sum = (h) => Math.round((HOOK.reduce((n, [k]) => n + (+h.scores[k] || 0), 0) / HOOK.length) * 10) / 10;
  const yes = <Btn kind="main" size="l" icon={Check} disabled={!on || !s.approve} do={async () => { await api("make", { film: f, do: "finish" }); say("Finishing the video in full quality"); go("live", f); }}>Approve and finish</Btn>, change = <Btn size="l" onClick={() => go("live", f)}>Change something</Btn>;
  return <Page t={A.title || s.title} back={back} wide className="cr-ok" sub={[A.recipe, A.long ? "long video" : "Short"].filter(Boolean).join(", ")} actions={!small && s.approve ? <>{change}{yes}</> : null}>
    {!s.approve && <Note s="info">{s.until === "finish" ? (s.state === "done" ? "The video is finished. It is in My Videos." : "This video goes on by itself up to the finished file. It is not uploaded.") : "This video is not ready for your yes yet. You see what is already there."}</Note>}
    <div className={`cols${A.long ? " long" : ""}`}><div className="see">{A.preview ? <video key={A.preview} style={{ aspectRatio: A.long ? "16/9" : "9/16" }} src={`/m/whole/${f}?${A.preview}`} controls playsInline preload="metadata" /> : <Empty icon={Play} title="No preview yet"><p>It appears here as soon as the scenes are drawn.</p></Empty>}<p className="u-small u-2">This is the quick preview. After your yes every picture is drawn again in full quality.</p></div>
      <div className="say_">
        {A.unseen?.length > 0 && <Note s="warn">{A.unseen.join(" ")} Watch and listen yourself before you say yes.</Note>}
        {open.length > 0 ? <Panel t={`${open.length} ${open.length === 1 ? "thing" : "things"} to know`} sub="Still there after the corrections. Press Change something for the ones that bother you."><ul className="cr-dots">{open.map(line)}</ul></Panel> : <Note s="ok" icon={Check}>The checks of the pictures found no {small_.length ? "big " : ""}fault that is still open.{A.gemini ? " Gemini looked at the video too." : " Gemini did not look at this one."}</Note>}
        {small_.length > 0 && <Panel t={`${small_.length} smaller ${small_.length === 1 ? "remark" : "remarks"}`} sub="Gemini saw these. They were not corrected, and it is sometimes wrong. Look yourself."><ul className="cr-dots">{small_.map(line)}</ul></Panel>}
        {A.cues && <Panel t="Your songs"><Cues L={A.cues.list} /><p>A program laid each drop on its picture. {A.cues.heard}</p><p className="u-small u-2">{A.cues.rights}</p></Panel>}{A.song && <Panel t="Your song" sub={`${A.song.name}, ${A.song.sync}`}>{A.song.picked && <p>Claude picked this song: {A.song.picked}</p>}{A.song.check && <p>{A.song.check}</p>}{A.song.arranged && <Arranged a={{ ...A.song.arranged, heard: null }} />}<p>{A.song.heard}</p><p className="u-small u-2">{A.song.rights}</p></Panel>}
        <section><h2 className="pg-h">Covers</h2>{A.covers.length ? <div className={`cr-covers${A.long ? " wide" : ""}`}>{A.covers.map((c, i) => <button key={c} onClick={() => setBig(c)} aria-label={`Cover ${i + 1}, open it bigger`}><img src={`/m/cover/${f}/${encodeURIComponent(c)}`} alt="" loading="lazy" decoding="async" />{i === 0 && <em>Chosen</em>}</button>)}</div> : <p className="u-2">No covers yet.</p>}</section>
        <section><h2 className="pg-h">Text for YouTube</h2>{A.text ? <div className="cr-text"><p>{A.text}</p>{A.tags && <Section title="Tags"><p className="u-2">{A.tags}</p></Section>}{A.pinned && <Section title="Pinned comment"><p className="u-2">{A.pinned}</p></Section>}</div> : <p className="u-2">Not written yet.</p>}</section>
        {H.length > 0 && <Section title="The five openings" end={won ? `Chosen: ${sum(won)} of 10` : ""}><p className="u-small u-2">The scores are {JUDGED[0]}{JUDGED.slice(1)}. {A.hooks.why}</p><ul className="cr-hooks">{[...H].sort((a, b) => (b === won) - (a === won) || sum(b) - sum(a)).map((h) => <li key={h.id} data-on={h === won || undefined}><Section title={`“${h.line}”`} end={`${sum(h)}`}><dl>{HOOK_PARTS.filter(([k]) => h[k]).map(([k, n]) => <div key={k}><dt>{n}</dt><dd>{h[k]}</dd></div>)}</dl><div className="sc">{HOOK.map(([k, n]) => <div key={k}><span>{n}</span><Bar thin p={10 * h.scores[k]} label={n} /><b className="u-num">{h.scores[k]}</b></div>)}</div></Section></li>)}</ul></Section>}
        {A.check && <Section title="The story check" end="7 questions"><ul className="cr-dots">{STORY_CHECK.map(([k, n]) => <li key={k}><b>{n}.</b> {A.check[k].say}</li>)}</ul></Section>}
        {A.short && <Section title="How it keeps people watching" end={`${A.short.weak.length + A.short.found.length} places looked at`}><p className="u-small u-2">Claude's own judgement and measured pictures. No viewer has seen it yet.</p><h3 className="gr-h">Before it was made</h3><ul className="cr-dots">{A.short.before.map(([t, a]) => <li key={t}><b>{t}</b> {a?.say || "Not answered yet."}</li>)}</ul>{A.short.after.some(([, a]) => a) && <><h3 className="gr-h">In the finished preview</h3><ul className="cr-dots">{A.short.after.map(([t, a]) => <li key={t}><b>{t}.</b> {a ? `${a.ok ? "Yes" : "No"}. ${a.say}` : "Not looked at yet."}</li>)}</ul></>}{A.short.weak.length + A.short.found.length > 0 && <><h3 className="gr-h">Weak places</h3><ul className="cr-dots">{A.short.weak.map((x) => <li key={x.n}><b>{x.from} to {x.to} s:</b> {x.what}. {x.answer ? `${x.answer.state === "fixed" ? "Corrected" : "Left as it is"}: ${x.answer.why}` : "Not answered yet."}</li>)}{A.short.found.map((x, i) => <li key={`f${i}`}><b>{x.at} s:</b> {x.what}. {x.state === "fixed" ? "Corrected" : "Left as it is"}: {x.why}</li>)}</ul></>}</Section>}
        {A.idea && <Section title="Why this idea" end={`${A.idea.candidates.length} compared`}><p>{A.idea.choice.why}</p><ul className="cr-dots">{A.idea.sources.map((x) => <li key={x.k}><b>{x.n}:</b> {READ(x)}{x.what ? `. ${x.what}` : ""}</li>)}</ul></Section>}
      </div></div>
    <Asked f={f} />{s.approve && small && <div className="cr-foot">{change}{yes}</div>}
    {big && <Dialog wide title="Cover" close={() => setBig(null)}><img className="cr-big" src={`/m/cover/${f}/${encodeURIComponent(big)}`} alt="" /></Dialog>}
  </Page>;
}
