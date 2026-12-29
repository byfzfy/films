// The bell: what happened while you were away. And search: jump to a page, a video or a question for Claude.
import { useEffect, useMemo, useRef, useState } from "react"; import { Popover } from "radix-ui";
import { Bell, CircleCheck, Clapperboard, CornerDownLeft, MessageCircle, Play, Search, SquarePlay, TriangleAlert, Upload } from "lucide-react";
import { ago, api, useApp, useData, useLive } from "./kit.jsx"; import { Btn, Dialog, Icon, Switch, useSmall } from "./ui.jsx"; import { useKeep } from "./pages/parts.jsx";
const LOOK = { ready: Play, done: CircleCheck, bad: TriangleAlert, up: Upload };
const can = () => typeof Notification !== "undefined" && window.isSecureContext;
export function useNews() {
  const [D, load, , set] = useData("news", ["again"]), [pc, setPc] = useKeep("news-pc", false), { say, go } = useApp(), open = (n) => { if (n.go) go(...n.go.split("/")); };
  useLive((m) => {
    if (m.type === "newsread") set((o) => o && { ...o, seen: m.data.seen, fresh: 0 });
    if (m.type !== "news") return; set((o) => o && (o.list.some((n) => n.id === m.data.id) ? o : { ...o, list: [m.data, ...o.list], fresh: o.fresh + 1 }));
    say(`${m.data.title}${m.data.text ? `: ${m.data.text.slice(0, 90)}` : ""}`, m.data.kind === "bad", m.data.go ? { t: "Open", do: () => open(m.data) } : null);
    if (pc && can() && Notification.permission === "granted" && document.hidden) { const n = new Notification(m.data.title, { body: m.data.text, tag: `studio-${m.data.id}` }); n.onclick = () => { focus(); open(m.data); n.close(); }; }
  });
  return { D, load, pc, setPc, open };
}
function Body({ N, close }) {
  const { D, pc, setPc, open } = N, { say } = useApp(), [seen] = useState(D?.seen ?? 0); useEffect(() => { if (D?.fresh) api("newsread", {}).catch(() => {}); }, [D?.fresh]);
  const turn = async (v) => { if (!v) return setPc(false); const p = Notification.permission === "granted" ? "granted" : await Notification.requestPermission(); if (p === "granted") setPc(true); else say("Your browser does not allow messages from this website. You can change that next to the address.", true); };
  return <><ul className="nw-list">{(D?.list || []).slice(0, 20).map((n) => <li key={n.id}><button onClick={() => { open(n); close(); }} className={n.id > seen ? "new" : ""}><Icon i={LOOK[n.kind] || Bell} className={n.kind === "bad" ? "bad" : ""} /><span><b>{n.title}</b>{n.text && <span className="tx">{n.text}</span>}<small>{ago(n.at)}</small></span></button></li>)}{!D?.list?.length && <li className="none">Nothing yet. You will read here when a preview is ready, a video is finished or something needs you.</li>}</ul>
    {can() && <label className="nw-pc"><span>Also show messages on this computer while the page is in the background</span><Switch on={pc && Notification.permission === "granted"} go={turn} label="Messages on this computer" /></label>}</>;
}
export function News({ N, children }) {
  const [on, set] = useState(false), small = useSmall();
  if (small) return <>{children({ onClick: () => set(true) })}{on && <Dialog title="Updates" close={() => set(false)}><Body N={N} close={() => set(false)} /></Dialog>}</>;
  return <Popover.Root open={on} onOpenChange={set}><Popover.Trigger asChild>{children({})}</Popover.Trigger><Popover.Portal><Popover.Content className="pg-pop nw-pop" side="right" align="end" sideOffset={8} collisionPadding={12}><h3 className="u-h3">Updates</h3><Body N={N} close={() => set(false)} /></Popover.Content></Popover.Portal></Popover.Root>;
}
const norm = (s) => s.toLowerCase().normalize("NFD").replace(/[^a-z0-9 ]+/g, " ");
export function Find({ pages, close }) {
  const { go } = useApp(), [V] = useData("videos"), [F] = useData("names"), [t, set] = useState(""), [i, si] = useState(0), box = useRef();
  const all = useMemo(() => [...pages, ...Object.entries(F || {}).map(([f, n]) => ({ t: n, s: "Live Studio", i: Clapperboard, go: ["live", f], w: f })), ...(V || []).filter((v) => !v.old).map((v) => ({ t: v.title, s: "Finished video", i: SquarePlay, go: ["videos", v.id] }))], [pages, F, V]);
  const W = norm(t).split(" ").filter(Boolean), hit = W.length ? all.filter((x) => { const h = norm(`${x.t} ${x.s} ${x.w || ""}`); return W.every((w) => h.includes(w)); }).slice(0, 9) : all.slice(0, 7), L = t.trim() ? [...hit, { t: `Ask Claude: ${t.trim()}`, s: "", i: MessageCircle, go: ["claude", "new", t.trim()] }] : hit;
  useEffect(() => si(0), [t]); useEffect(() => { box.current?.querySelector("[aria-selected=true]")?.scrollIntoView({ block: "nearest" }); }, [i]); const run = (x) => { if (!x) return; close(); go(...x.go); };
  return <Dialog title="Search" close={close}><div className="nw-find" onKeyDown={(e) => { if (e.key === "ArrowDown" || e.key === "ArrowUp") { e.preventDefault(); si((n) => (n + (e.key === "ArrowDown" ? 1 : -1) + L.length) % L.length); } else if (e.key === "Enter") { e.preventDefault(); run(L[i]); } }}>
    <div className="u-search"><Icon i={Search} /><input className="u-in" autoFocus type="search" value={t} onChange={(e) => set(e.target.value)} placeholder="A video, a page or a question" aria-label="Search the studio" role="combobox" aria-expanded="true" aria-controls="nw-hits" aria-activedescendant={`nw-${i}`} /></div>
    <ul id="nw-hits" role="listbox" ref={box}>{L.map((x, n) => <li key={`${x.go.join("/")}-${n}`} id={`nw-${n}`} role="option" aria-selected={n === i} onMouseMove={() => i !== n && si(n)} onClick={() => run(x)}><Icon i={x.i} /><span className="u-grow">{x.t}</span>{x.s && <small>{x.s}</small>}{n === i && <Icon i={CornerDownLeft} />}</li>)}</ul></div></Dialog>;
}
export { Bell, Search, MessageCircle };
