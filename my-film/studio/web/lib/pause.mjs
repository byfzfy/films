// What happens when the Claude plan is used up. One switch for the whole studio: everything that needs Claude waits, keeps what it has, and goes on by itself.
// Nothing here ever chooses another model or pays for more. The moment the limit ends comes from Claude itself (rate_limit_event); when it is not known, the studio looks again after 15 minutes.
import { get, set, run, event, tell, Bad } from "./core.mjs";
const T = () => Date.now(), QUARTER = 15 * 60e3, clock = (t) => new Date(t).toLocaleTimeString("en-GB", { hour: "2-digit", minute: "2-digit" });
/** until when everything waits, or 0 */
export const hold = () => { const t = get("claudewait", 0); return t > T() && !other() ? t : 0; };
/** providers.mjs says whether another AI may go on meanwhile. Then nothing has to wait */ let other = () => false; export const others = (f) => { other = f; };
const WORDS = /usage limit|limit reached|rate.limit|hit your .*limit|out of (extra )?usage|resets? at|has reached its limit/i;
/** do these last words of a run that failed speak of the limit? */ export const words = (t) => WORDS.test(String(t || ""));
/** a run that was ended because it began to cost extra money */ export const over = (job) => !!job && !!get(`paid:${job}`, 0);
/** did this job end because of the limit? */ export const broke = (j, text) => !!j && (over(j.id) || (j.state !== "done" && j.state !== "stopped" && words(text)));
/** what a new wish is told: nothing is promised that is not kept */ const closed = (t) => `Claude has reached its limit. It works again at ${clock(t)}.`;
export const say = (t = hold()) => `Claude has reached its limit. Everything is kept and goes on by itself at ${clock(t)}.`;
export const error = (t = hold()) => new Bad(closed(t || T() + QUARTER), 409, { limit: t || T() + QUARTER });
export const isLimit = (e) => !!e?.extra?.limit;
/** before every start of Claude */ export const refuse = () => { const t = hold(); if (t) throw error(t); };
/** the newest word of Claude about the plan */
export function saw(x, at = T()) { if (!x?.resetsAt && !x?.unifiedWindows) return; const w = Object.entries(x.unifiedWindows || {}).map(([k, v]) => ({ k, used: v.utilization, until: v.resetsAt * 1000 })), P = get("plan", null); if (P && P.at > at) return; set("plan", { at, status: x.status, used: Math.max(0, ...w.map((y) => y.used || 0)), until: (x.resetsAt || 0) * 1000, windows: w }); }
/** the limit was reached. Said once, however many tasks run into it */
export function hit(why = "", from = 0) {
  const was = get("claudewait", 0); if (was > T()) return was; const P = get("plan", null), known = P?.status === "rejected" && P.at > (from || T() - QUARTER) && P.until > T() - 5e3, until = known ? Math.max(P.until + 2e3, T() + 5e3) : T() + QUARTER; set("claudewait", until); set("claudeheld", T());
  event({ source: "Claude", kind: "problem", area: "claude", title: other() ? "Claude has reached its limit, another AI goes on" : "Claude has reached its limit, everything waits", detail: `${known ? `It goes on by itself at ${clock(until)}.` : `The end of the limit is not known, so it tries again at ${clock(until)}.`} Nothing is lost. ${String(why).slice(0, 200)}`, ok: false });
  try { run("insert or ignore into news(at,film,kind,title,text,go,k) values(?,?,?,?,?,?,?)", T(), "", "bad", "Claude has reached its limit", `Everything is kept. It goes on by itself at ${clock(until)}.`, "home", `limit|${Math.round(until / 6e5)}`); } catch { /* the page says it anyway */ } tell("limit", { until }); return until;
}
/** the button "Try now" */ export function again() { set("claudewait", 0); look(); return { until: 0 }; }
const wake = new Set(); /** what has to be started again when the limit is over */ export function onWake(f) { wake.add(f); }
/** the website asks once a second. Another program (the morning research) may have met the limit: then the pages are told here */
let told = 0; export function look() { const now = hold(); if (now !== told) { told = now; if (now) tell("limit", { until: now }); } if (!get("claudeheld", 0) || hold()) return false; set("claudeheld", 0); event({ source: "Claude", kind: "job", area: "claude", title: "Claude works again, everything goes on" }); tell("limit", { until: 0 }); for (const f of wake) try { f(); } catch (e) { console.error("after the limit:", e.message); } return true; }
