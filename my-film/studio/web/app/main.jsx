import { createRoot } from "react-dom/client";
import { Component, useEffect, useRef, useState } from "react";
import { Popover } from "radix-ui";
import { ChartColumn, CircleHelp, CirclePlus, Clapperboard, Clock, Dumbbell, GraduationCap, House, Lightbulb, Maximize2, MessageCircle, PanelLeft, RefreshCw, Settings as Gear, SquarePlay, TriangleAlert, Users, WifiOff, X } from "lucide-react";
import "./app.css"; import "./ui.css"; import "./pages.css"; import "./studio.css"; import "./timeline.css"; import "./chat.css";
import { Bar, Btn, Empty, Icon, Tip, Tips, useSmall } from "./ui.jsx";
import { Ctx, api, forget, heard, loadNames, synced, useApp, useData } from "./kit.jsx";
import { Live } from "./live.jsx"; import { Chat, Talk } from "./chat.jsx";
import { Home } from "./pages/home.jsx"; import { Create, KINDS } from "./pages/create.jsx"; import { Videos } from "./pages/library.jsx"; import { Video } from "./pages/video.jsx"; import { Numbers } from "./pages/numbers.jsx"; import { YtVideo } from "./pages/youtube.jsx"; import { Learn, later } from "./pages/learn.jsx"; import { SettingsPage } from "./pages/settings.jsx"; import { Team } from "./pages/team.jsx";
import { Manager } from "./manage.jsx"; import { useKeep } from "./pages/parts.jsx"; import { RECIPES } from "../lib/recipes.mjs"; import { Bell, Find, News, Search, useNews } from "./news.jsx";

const clock = (t) => new Date(t).toLocaleTimeString([], new Date(t).toDateString() === new Date().toDateString() ? { hour: "2-digit", minute: "2-digit" } : { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" });
/** how much of the page the phone's keyboard covers, as --kb. While it is open the bar at the bottom is away and the field that is written in stays in sight */
function useKeyboard() {
  useEffect(() => {
    const v = window.visualViewport, R = document.documentElement; if (!v) return; let t;
    const see = () => { const e = document.activeElement; if (!e?.matches?.("input,textarea,[contenteditable=true]")) return; const b = e.getBoundingClientRect(), top = v.offsetTop + 70, end = v.offsetTop + v.height - 16; if (b.height < end - top ? b.bottom > end || b.top < top : b.top > end - 80 || b.bottom < top) e.scrollIntoView({ block: "center", behavior: "smooth" }); };
    const f = () => { const h = v.scale > 1.05 ? 0 : Math.max(0, Math.round(innerHeight - v.height - v.offsetTop)); R.style.setProperty("--kb", `${h}px`); R.toggleAttribute("data-kb", h > 80); clearTimeout(t); if (h > 80) t = setTimeout(see, 120); };
    v.addEventListener("resize", f); v.addEventListener("scroll", f); return () => { clearTimeout(t); v.removeEventListener("resize", f); v.removeEventListener("scroll", f); };
  }, []);
}
/** one fault in a page never takes the whole website away */
class Safe extends Component {
  state = { e: null };
  static getDerivedStateFromError(e) { return { e }; }
  render() { return this.state.e ? <div className="pg" role="alert"><Empty icon={TriangleAlert} title="This page had a problem"><p>Your videos and the production are not affected.</p><p className="u-small">{String(this.state.e.message || this.state.e)}</p><Btn kind="main" icon={RefreshCw} onClick={() => this.setState({ e: null })}>Show it again</Btn></Empty></div> : this.props.children; }
}
const NAV = [["home", "Home", House], ["create", "Create", CirclePlus], ["ideas", "Ideas", Lightbulb], ["live", "Live Studio", Clapperboard, "Live"], ["team", "AI Team", Users], ["videos", "My Videos", SquarePlay, "Videos"], ["numbers", "Analytics", ChartColumn], ["learn", "Learn", GraduationCap], ["training", "AI Training", Dumbbell, "Training"], ["settings", "Settings", Gear]];
/** on a phone: five at the bottom, the gear at the top; Ideas and Learn are opened from Home, Create and the search */
const BELOW = ["home", "create", "live", "videos", "numbers"];
const PART = { yt: "numbers", help: "settings", studio: "learn", rivals: "learn", refs: "learn", research: "ideas", updates: "settings", more: "settings" };
const PAGES = { team: Team, home: Home, create: Create, live: Live, claude: Chat, numbers: Numbers, yt: YtVideo, ideas: later("ideas", "Ideas", "Ideas"), rivals: later("rivals", "Rivals", "Channels we study"), refs: later("refs", "Refs", "Videos we learn from"), research: later("research", "Research_", "Research"), learn: Learn, studio: Learn, training: later("training", "Training", "AI Training"), updates: SettingsPage, help: SettingsPage, settings: SettingsPage, more: SettingsPage };
const read = () => { const [p, ...a] = location.hash.slice(2).split("/").map((x) => { try { return decodeURIComponent(x); } catch { return x; } }); return p === "learn" ? { p: "studio", a: a.length ? a : ["knowledge"] } : { p: p || "home", a }; };

function App() {
  useKeyboard(); const [at, setAt] = useState(read), [inn, setIn] = useState(null), [toast, setToast] = useState(null), [on, setOn] = useState(true), [pc, setPc] = useState(null), [chat, setChat] = useState(false), [slim, setSlim] = useKeep("menu", false), small = useSmall(), timer = useRef(), was = useRef(at);
  const go = (...a) => { location.hash = "/" + a.map(encodeURIComponent).join("/"); };
  const say = (t, bad, act) => { clearTimeout(timer.current); setToast({ t, bad, act }); timer.current = setTimeout(() => setToast(null), bad || act ? 9000 : 4000); };
  // signed in, signed out, or the computer is off: three different things
  const begin = () => api("home").then(() => loadNames()).then(() => setIn(true)).catch(() => setIn((x) => (x === false ? false : synced() ? (setOn(false), true) : "off")));
  useEffect(() => {
    const move = () => { const n = read(), o = was.current; was.current = n; setAt(n); if (n.p !== o.p || n.a[0] !== o.a[0]) scrollTo(0, 0); }, out = () => { forget(); setIn(false); };
    const down = () => document.documentElement.toggleAttribute("data-down", scrollY > 6); addEventListener("scroll", down, { passive: true }); addEventListener("hashchange", move); addEventListener("signout", out); begin();
    return () => { removeEventListener("scroll", down); removeEventListener("hashchange", move); removeEventListener("signout", out); };
  }, []);
  useEffect(() => { if (inn !== "off") return; const t = setInterval(begin, 4000); return () => clearInterval(t); }, [inn]);
  useEffect(() => {
    if (inn !== true) return; let ws, stop = false, n = 0, t, quiet, away = 0, old = false; const mine = document.documentElement.dataset.v;
    // a newer website is there: load it, but never while something is being written, chosen or played. It is tried again until it fits
    const busy = () => [...document.querySelectorAll("textarea,input:not([type=checkbox]):not([type=range]):not([type=time])")].some((x) => x === document.activeElement || (x.tagName === "TEXTAREA" && x.value.trim() && /* a text that is saved comes back by itself */ !x.hasAttribute("data-saved"))) || [...document.querySelectorAll("video,audio")].some((x) => !x.paused && !x.muted) || !!document.querySelector(".u-dlg,.u-sheet,.pr-full"), renew = () => old && !busy() && location.reload(), seen = (v) => { if (v && mine && v !== mine) { old = true; renew(); } }, timer = setInterval(renew, 3000), moved = () => setTimeout(renew, 50); addEventListener("hashchange", moved);
    const open = () => {
      ws = new WebSocket(`${location.protocol === "https:" ? "wss" : "ws"}://${location.host}/live`); window.live = ws;
      ws.onopen = () => { n = 0; clearTimeout(quiet); quiet = 0; setOn(true); loadNames(); heard({ type: "again" }); };
      ws.onmessage = (e) => {
        const m = JSON.parse(e.data);
        if (m.type === "hello") { seen(m.data.page); m.data.machine && setPc(m.data.machine); }
        if (m.type === "page") seen(m.data.v);
        if (m.type === "machine") setPc(m.data); heard(m);
      };
      ws.onclose = () => { /* a restart of the website takes a second: only a longer silence is called offline */ quiet ||= setTimeout(() => setOn(false), 3500); if (!stop) t = setTimeout(open, Math.min(8000, 600 * 2 ** n++)); };
    };
    open(); // a phone that was away often keeps a dead connection: after a while away a new one is made, and every page asks again
    const again = () => { clearTimeout(t); ws.onclose = null; try { ws.close(); } catch { /* it is gone already */ } n = 0; open(); }, v = () => { if (document.visibilityState !== "visible") return (away = Date.now()); if (ws.readyState > 1 || (away && Date.now() - away > 15e3)) again(); away = 0; }, net = () => again();
    document.addEventListener("visibilitychange", v); addEventListener("online", net); return () => { stop = true; clearTimeout(t); clearTimeout(quiet); removeEventListener("online", net); clearInterval(timer); removeEventListener("hashchange", moved); ws.close(); document.removeEventListener("visibilitychange", v); };
  }, [inn]);
  useEffect(() => { if (!chat) return; const k = (e) => e.key === "Escape" && !e.defaultPrevented && !document.querySelector(".u-menu,.u-dlg,.u-sheet") && setChat(false); addEventListener("keydown", k); return () => removeEventListener("keydown", k); }, [chat]);
  if (inn === null) return <div className="pg-start" role="status" aria-label="StudioCraft is starting"><Brand /></div>;
  if (inn === "off") return <div className="pg-start"><Empty icon={WifiOff} title="Your computer does not answer"><p>StudioCraft runs on your computer. Check that it is on and that this device uses the same Wi-Fi. This page keeps trying by itself.</p><Btn kind="main" icon={RefreshCw} do={begin}>Try now</Btn></Empty></div>;
  if (!inn) return <Enter done={() => loadNames().then(() => setIn(true))} />;
  const V = at.p === "videos" ? (at.a[0] ? Video : Videos) : PAGES[at.p] || Home, own = ["videos", "yt"].includes(at.p) || (at.p === "create" && at.a[0] && !KINDS.includes(at.a[0])), key = own ? at.p + (at.a[0] || "") : V === SettingsPage ? "settings" : at.p === "create" && at.a[0] === "approve" ? "approve" : at.p;
  const live = at.p === "live", full = at.p === "claude", rail = !small && (slim || live), here = PART[at.p] || at.p;
  return <Ctx.Provider value={{ go, say, on, pc, at }}><Tips>
    <div className={`pg-shell${rail ? " rail" : ""}${live ? " on-live" : ""}${on ? "" : " off_"}`}>
      {small && <div className="pg-sat" aria-hidden="true" />}
      <div className="pg-nav" role="navigation" aria-label="Pages">
        <div className="top_"><Brand rail={rail} />{!live && <Btn kind="quiet" size="s" className="fold" icon={PanelLeft} tip={rail ? "Show the menu" : "Make the menu small"} onClick={() => setSlim(!slim)} />}</div>
        {NAV.filter(([k]) => !small || BELOW.includes(k)).map(([k, n, I, s]) => <Tip key={k} t={rail ? n : null} side="right"><button className="it" aria-current={here === k && (small || at.p !== "help") ? "page" : undefined} aria-label={n} onClick={() => go(k)}><Icon i={I} /><span>{small ? s || n : n}</span></button></Tip>)}
        {!small && <Tip t={rail ? "Help" : null} side="right"><button className="it" aria-current={at.p === "help" ? "page" : undefined} aria-label="Help" onClick={() => go("help")}><Icon i={CircleHelp} /><span>Help</span></button></Tip>}
        {!small && <Extra rail={rail} chat={!live && !full ? () => setChat(true) : null} />}
        <Computer on={on} pc={pc} rail={rail} />
      </div>
      <main className={live ? "pg-main live_" : full ? "pg-main full" : "pg-main"}>
        {!on && <div className="pg-off" role="status"><Icon i={WifiOff} /><span>Offline.{synced() ? ` Last synced ${clock(synced())}.` : " The computer does not answer."}</span></div>}
        {on && <Limit />}
        <Safe key={key}><V a={at.a} /></Safe>
      </main>
      {small && (live || full || chat) && <Extra small hide />}
      {!live && !full && (chat
        ? <aside className="pg-drawer" role="dialog" aria-label="Claude"><header><h2 className="u-h2 u-grow">Claude</h2><Btn kind="quiet" icon={Maximize2} tip="Open the full page" onClick={() => { setChat(false); go("claude"); }} /><Btn kind="quiet" icon={X} tip="Close" keys="Esc" onClick={() => setChat(false)} /></header><Talk mini /></aside>
        : small && <Extra small chat={() => setChat(true)} />)}
    </div><Manager /></Tips>
    {toast && <div className={`pg-toast${toast.bad ? " bad" : ""}`} role={toast.bad ? "alert" : "status"}><span>{toast.t}</span>{toast.act && <Btn size="s" onClick={() => { toast.act.do(); setToast(null); }}>{toast.act.t}</Btn>}<button aria-label="Close" onClick={() => setToast(null)}><Icon i={X} /></button></div>}
  </Ctx.Provider>;
}
/** search, the bell and Claude: in the menu on a computer, at the top on a phone */
const JUMP = [...NAV.map(([k, t, i]) => ({ t, i, s: "Page", go: [k] })), { t: "Claude", i: MessageCircle, s: "Page", go: ["claude"] }, ...RECIPES.map((r) => ({ t: r.name, i: CirclePlus, s: "Create", go: r.k === "auto" ? ["create"] : ["create", r.k] })), { t: "Research: far above usual", i: Lightbulb, s: "Ideas", go: ["research"] }, { t: "Research: look up words, tags and hashtags", i: Lightbulb, s: "Ideas", go: ["research", "words"] }, { t: "Research: sources", i: Lightbulb, s: "Ideas", go: ["research", "sources"] }, { t: "Channels we study", i: GraduationCap, s: "Learn", go: ["rivals"] }, { t: "Videos we learn from", i: GraduationCap, s: "Learn", go: ["refs"] }, ...[["devices", "Phone and devices"], ["youtube", "YouTube connection"], ["autopilot", "Autopilot"], ["chatgpt", "ChatGPT connection"]].map(([k, t]) => ({ t, i: Gear, s: "Settings", go: ["settings", k] })), { t: "Skills and AI programs", i: GraduationCap, s: "Learn", go: ["studio", "skills"] }, { t: "History", i: Gear, s: "Settings", go: ["updates"] }, { t: "How to use it", i: Gear, s: "Settings", go: ["help"] }];
function Extra({ rail, small, chat, hide }) {
  const { go } = useApp(), N = useNews(), [find, set] = useState(false), n = N.D?.fresh || 0;
  useEffect(() => { const k = (e) => { if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") { e.preventDefault(); set(true); } }; addEventListener("keydown", k); return () => removeEventListener("keydown", k); }, []);
  const one = (I, name, p, more) => <button key={name} className={small ? "ib" : "it"} aria-label={more ? `${name}, ${more} new` : name} title={rail ? name : undefined} {...p}><Icon i={I} />{!small && <span>{name}</span>}{more > 0 && <i className="nw-n">{more > 9 ? "9+" : more}</i>}</button>;
  if (hide) return null;
  return <><div className={small ? "nw-top" : "nw-side"}>{one(Search, "Search", { onClick: () => set(true) })}<News N={N}>{(p) => one(Bell, "Updates", p, n)}</News>{chat && one(MessageCircle, "Claude", { onClick: chat })}{small && one(Gear, "Settings", { onClick: () => go("settings") })}</div>{find && <Find pages={JUMP} close={() => set(false)} />}</>;
}
/** the Claude plan is used up: everything waits, and says until when */
function Limit() {
  const [d] = useData("limit", ["limit", "again"]), { say } = useApp(), [, tick] = useState(0); useEffect(() => { if (!d?.until) return; const t = setTimeout(() => tick((n) => n + 1), Math.max(500, d.until - Date.now() + 500)); return () => clearTimeout(t); }, [d?.until]);
  if (!d?.until || d.until <= Date.now()) return null;
  return <div className="pg-lim" role="status"><Icon i={Clock} /><span>Claude has reached its limit. Everything is kept and goes on by itself at {new Date(d.until).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })}.</span><Btn size="s" do={() => api("limitnow", {}).then(() => say("Claude tries again now"))}>Try now</Btn></div>;
}
const Brand = ({ rail }) => <div className="pg-brand"><svg viewBox="0 0 24 24" aria-hidden="true"><rect width="24" height="24" rx="6" fill="#ffb830" /><path d="M8.2 6.4l9 5.6-9 5.6z" fill="#1a1200" /></svg>{!rail && <b>StudioCraft</b>}</div>;
const Meter = ({ n, p, v }) => <div className="pg-meter"><span>{n}</span><b className="u-num">{p == null ? "Not known" : v || `${Math.round(p)}%`}</b><Bar thin p={p || 0} label={n} /></div>;
/** one quiet line; the details open when it is pressed */
function Computer({ on, pc, rail }) {
  const line = <button className="pg-pc" aria-label={on ? "Computer is on. Show details" : "Computer does not answer"}><i className={`u-dot ${on ? "ok" : "bad"}`} />{!rail && <span>{on ? "Computer is on" : "No answer"}</span>}</button>;
  return <Popover.Root><Popover.Trigger asChild>{line}</Popover.Trigger><Popover.Portal><Popover.Content className="pg-pop" side="top" align="start" sideOffset={8} collisionPadding={12}><h3 className="u-h3">{on ? pc?.name || "Your computer" : "Your computer does not answer"}</h3>{pc ? <><Meter n="Processor" p={pc.cpu} /><Meter n="Graphics card" p={pc.gpu} /><Meter n="Memory" p={(100 * pc.ram[0]) / pc.ram[1]} v={`${pc.ram[0]} of ${pc.ram[1]} GB`} /><p className="u-small u-2">Free space: C {pc.disk?.C} GB, D {pc.disk?.D} GB</p></> : <p className="u-small u-2">Nothing measured yet.</p>}</Popover.Content></Popover.Portal></Popover.Root>;
}
function Enter({ done }) {
  const [c, set] = useState(""), [e, err] = useState(""), [busy, wait] = useState(false), here = /^(127\.|localhost)/.test(location.hostname);
  const send = (x) => { x.preventDefault(); wait(true); err(""); api("enter", { code: c }).then(done).catch((y) => err(y.message)).finally(() => wait(false)); };
  return <div className="pg-start"><form className="pg-enter" onSubmit={send}><Brand />
    {here ? <><p className="u-2">You are on the computer that runs StudioCraft.</p><Btn kind="main" size="l" onClick={() => location.reload()}>Open on this PC</Btn><div className="or">or use a code</div></> : <p className="u-2">On the computer, open Settings, choose Phone and devices, and press Add a phone. Type the code you see there.</p>}
    <input className="u-in" value={c} onChange={(x) => set(x.target.value.toUpperCase())} autoComplete="one-time-code" autoCapitalize="characters" spellCheck="false" placeholder="ABCD-EFGH" aria-label="Code" aria-invalid={!!e} />
    {e && <p className="u-bad u-small" role="alert">{e}</p>}<Btn kind={here ? undefined : "main"} size="l" type="submit" disabled={busy || c.replace(/\W/g, "").length < 8}>{busy ? "Checking" : "Enter"}</Btn>
  </form></div>;
}
createRoot(document.getElementById("app")).render(<App />);
