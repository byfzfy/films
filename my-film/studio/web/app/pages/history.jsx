// Everything that changed in the studio, with a way back.
import { useEffect, useState } from "react";
import { ChevronRight, Undo2 } from "lucide-react";
import { ago, api, groups, useApp, useLive } from "../kit.jsx";
import { Btn, Empty, Icon, Select } from "../ui.jsx";
import { Loading } from "./parts.jsx";

const ALL = "all", KIND = [[ALL, "Everything"], ["problems", "Only problems"], ["skill", "Skills"], ["knowledge", "What we learned"], ["rendering", "Render engine"], ["render", "Finished renders"], ["claude", "Claude"], ["youtube", "YouTube"]];
export function History() {
  const [k, set] = useState(ALL), [L, sl] = useState(null), [e, err] = useState(null), [more, sm] = useState(true), [open, setOpen] = useState({}), url = (b) => `events?${k === "problems" ? "kind=problems" : k === ALL ? "" : `area=${k}`}${b ? `&before=${b}` : ""}`, get = () => { err(null); api(url()).then((x) => { sl(x); sm(x.length === 60); }).catch((x) => err(x.message)); };
  useEffect(() => { sl(null); get(); }, [k]);
  useLive((m) => { if (m.type === "event" && (k === ALL || m.data.area === k || (k === "problems" && !m.data.ok))) sl((x) => x && [{ ...m.data, ok: m.data.ok === false ? 0 : m.data.ok }, ...x.filter((q) => q.id !== m.data.id)]); });
  return <div className="pg-stack"><div className="pg-bar"><p className="pg-sub u-grow">Press Undo to put a file back to how it was before.</p><Select label="Show" value={k} go={set} list={KIND} /></div>
    {!L ? <Loading e={e} again={get} /> : !L.length ? <Empty title="Nothing here" /> : <ul className="pg-hist">{groups(L).map((g) => g.L.length === 1 ? <li key={g.e.id}><One e={g.e} t={g.t} /></li> : <li key={g.e.id}><button className="grp" aria-expanded={!!open[g.e.id]} onClick={() => setOpen({ ...open, [g.e.id]: !open[g.e.id] })}><Icon i={ChevronRight} /><b className="u-grow">{g.t}</b><small>{g.L.length} times, last {ago(g.e.at)}</small></button>{open[g.e.id] && <ul>{g.L.map((q) => <li key={q.id}><One e={q} t={q.path?.split("/").pop() || q.title} /></li>)}</ul>}</li>)}</ul>}
    {L?.length > 0 && more && <div><Btn do={() => api(url(L.at(-1).id)).then((x) => { sl([...L, ...x]); sm(x.length === 60); })}>Show older</Btn></div>}</div>;
}
function One({ e, t }) {
  const { go } = useApp(), name = e.path?.split("/").pop();
  return <div className="one"><div className="u-grow"><b className={e.ok ? "" : "u-bad"}>{t}</b><small>{new Date(e.at).toLocaleString([], { dateStyle: "medium", timeStyle: "short" })}{name && t !== name ? `, ${name}` : ""}{e.source !== "this PC" ? `, by ${e.source === "website" ? "you, here" : e.source}` : ""}{e.detail ? `. ${e.detail.slice(0, 400)}` : ""}</small></div>{e.before && <Btn size="s" icon={Undo2} do={() => api("restore", { path: e.path, hash: e.before })} ok="Went back. This is in the list too, so you can undo it.">Undo</Btn>}{e.path && <Btn size="s" kind="quiet" onClick={() => go("studio", "file", e.path)}>Look</Btn>}</div>;
}
