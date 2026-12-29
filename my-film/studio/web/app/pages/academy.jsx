// Studio Academy: what Claude reads before it works. Skills, lessons, the AI programs on this computer, and the files behind them.
import { useEffect, useState } from "react";
import { RefreshCw } from "lucide-react";
import { api, useApp, useData, useLive } from "../kit.jsx";
import { Btn, Dialog, Section, Status, Tabs } from "../ui.jsx";
import { Knowledge, Skills } from "./lessons.jsx";
import { Loading, Note, Table } from "./parts.jsx"; import { Mastery } from "./mastery.jsx";

export function Academy() {
  const { at, go } = useApp(), tab = at.p === "studio" ? at.a[0] || "skills" : "skills"; if (tab === "file") return <File key={at.a[1]} path={at.a[1]} />;
  return <><Tabs label="Studio Academy" now={["models", "knowledge", "mastery"].includes(tab) ? tab : "skills"} go={(k) => go("studio", k)} list={[["knowledge", "What we learned"], ["mastery", "YouTube Shorts Mastery"], ["skills", "Skills"], ["models", "AI programs"]]} />{tab === "models" ? <Models /> : tab === "mastery" ? <Mastery /> : tab === "knowledge" ? <Knowledge /> : <Skills />}</>;
}
function Models() {
  const [M, load, e] = useData("models"); if (!M) return <Loading e={e} again={load} />;
  return <div className="pg-stack pg-cards"><p className="pg-sub">The programs on this computer that make voices and check videos. Speed and memory are only shown when they were really measured.</p><Table head={[["Program"], ["What it does"], ["Disk", 1], ["Video memory", 1], ["State"]]}>{M.map((m) => <tr key={m.id}><td className="nm"><b>{m.id}</b><small>{m.licence}</small></td><td className="ab">{m.for}<small>{[m.speed, m.verdict].filter(Boolean).join(". ")}</small></td><td className="num" data-l="Disk">{m.gb != null ? `${m.gb} GB` : m.installed ? "Not known" : <span className="u-2">{m.download} GB to download</span>}</td><td className="num" data-l="Video memory">{m.vram != null ? <>{m.peak || m.vram} GB<small>{m.peak || m.measured ? "measured" : "estimate"}</small></> : <span className="u-3">No data</span>}</td><td>{m.running ? <Status s="live">Running</Status> : m.installed ? <Status s="ok">Installed</Status> : <Status>Not installed</Status>}{m.last && <small>Used {String(m.last).slice(0, 10)}</small>}</td></tr>)}</Table></div>;
}
/** any studio file: read it, change it, look at older versions */
function File({ path }) {
  const [F, load, e] = useData(`file?path=${encodeURIComponent(path)}`), [t, set] = useState(null), [stale, setStale] = useState(false), [old, setOld] = useState(null); useEffect(() => set(null), [F?.hash]);
  useLive((m) => { if (m.type === "event" && m.data.path === path) t == null ? load() : setStale(true); }); if (!F) return <Loading e={e} again={load} />;
  const back = (h) => api("restore", { path, hash: h }).then(() => { setOld(null); load(); });
  return <div className="pg-stack"><div className="pg-bar"><code className="u-grow">{path}</code><Btn kind="main" disabled={t == null || t === F.text} do={() => api("save", { path, text: t, base: F.hash }).then(() => { setStale(false); load(); })} ok="Saved. The old version is kept.">Save</Btn></div>
    {stale && <Note>This file was changed somewhere else while you were writing. Saving will be refused so nothing gets lost. Copy your text first. <Btn size="s" icon={RefreshCw} onClick={() => { set(null); setStale(false); load(); }}>Load the new version</Btn></Note>}
    <textarea className="u-ta pg-code_" aria-label="File" spellCheck="false" value={t ?? F.text} onChange={(x) => set(x.target.value)} />
    <Section title="Older versions" end={F.versions.length}><ul className="pg-rows in">{F.versions.map((v) => <li key={v.id}><span className="u-grow"><b>{new Date(v.at).toLocaleString()}</b><small>{v.source}</small></span>{v.hash === F.hash ? <Status s="ok">In use</Status> : <Btn size="s" onClick={() => api(`version?hash=${v.hash}`).then((x) => setOld({ ...v, text: x.text }))}>Look</Btn>}</li>)}</ul></Section>
    {old && <Dialog wide title={`Version of ${new Date(old.at).toLocaleString()}`} close={() => setOld(null)} foot={<><Btn onClick={() => setOld(null)}>Close</Btn><Btn kind="main" do={() => back(old.hash)} ok="Went back to this version">Go back to this version</Btn></>}><pre className="pg-log">{old.text}</pre></Dialog>}</div>;
}
