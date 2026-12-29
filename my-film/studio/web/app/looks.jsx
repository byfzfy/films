// The three animation styles on screen: the badge, the filter and the choice with pictures. Names, words and pictures come from lib/styles.mjs, the table that also decides how a film is made.
import { Check } from "lucide-react"; import { api, useData } from "./kit.jsx"; import { Icon, Select, useSmall } from "./ui.jsx"; import { Note } from "./pages/parts.jsx";
import { KEYS, isStyle, kept, nameOf, style, typesOf } from "../lib/styles.mjs"; import "./css/looks.css";

const known = (k) => kept(k), short = (k) => nameOf(k).replace(" Style", "");
/** which style something has. Nothing is hidden: a style nobody knows is called unknown, it is never shown as Normal */
export const Look = ({ i, k = i?.animation }) => <span className={`im-badge ${known(k)}`}>{nameOf(known(k))}</span>;
export const has = (x, now, f = "animation") => now === "all" || known(x[f]) === now;
/** All, Normal, Stickman, Roblox Style. One row that also fits a small phone */
export const Looks = ({ now, go, n }) => { const small = useSmall(); return <div className="lk-seg"><div className="u-seg" role="group" aria-label="Animation style">{["all", ...KEYS].map((k) => <button key={k} type="button" aria-pressed={now === k} aria-label={k === "all" ? "Every style" : nameOf(k)} onClick={() => go(k)}>{k === "all" ? "All" : small ? short(k) : nameOf(k)}{n && !small && <small className="u-num">{n(k)}</small>}</button>)}</div></div>; };
export const LookSelect = ({ now, go, label = "Animation style", any = true }) => <Select label={label} value={now} go={go} list={[...(any ? [["all", "Every style"]] : []), ...KEYS.map((k) => [k, nameOf(k)])]} />;
/** can this style be made now? Until the computer has answered, nothing can be started */
export const useReady = (k) => { const [L] = useData("looks", ["again"]); return !!L?.[k]; };
/** three cards with a real picture. A style that is still being built stays visible and says so */
export function Animation({ now, set }) {
  const [L] = useData("looks", ["again"]), soon = L && !L[now];
  return <div className="cr-look"><span className="hd_" id="cr-look">Animation style</span><div role="radiogroup" aria-labelledby="cr-look">{KEYS.map((k) => { const s = style(k); return <button key={k} type="button" role="radio" aria-checked={now === k} onClick={() => set(k)}><img alt="" data-k={k} src={s.pic} width={320} height={180} loading="lazy" onError={(e) => (e.currentTarget.style.visibility = "hidden")} /><span><b>{s.name}{L && !L[k] && <em>Not ready yet</em>}</b><small>{s.line}</small></span>{now === k && <Icon i={Check} />}</button>; })}</div>
    {soon && <Note s="info">{nameOf(now)} is still being built. You can look at it here, but a video can only be started when its first test film went through every step. It is never made in another style instead.</Note>}</div>;
}
/** the kinds of video one style can make. For a Short only the ones that fit, for a long video too */
export const types = (k) => (isStyle(k) ? typesOf(k) : []);
/** one more new video like an old one: the same style, the same kind, a new idea. The computer refuses it while another one is being made */
export const again = (v) => api("generate", { like: v.id, kind: v.short ? "short" : "long" }).then((r) => r.film);
