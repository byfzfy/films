// How fast a video is really being made. Every number is counted from the runs of the agents, the test pictures and the finished pictures; what was not measured is null.
import fs from "node:fs"; import { CACHE, q, get, readJson } from "./core.mjs"; import * as B from "./bench.mjs";
/** milliseconds in which at least one of the spans was open */
export const union = (S) => { let w = 0, e = 0; for (const [a, b] of [...S].sort((x, y) => x[0] - y[0])) { w += Math.max(0, b - Math.max(a, e)); e = Math.max(e, b); } return w; };
/** scenes: finished, scenes an hour, minutes for one, and how much of the agents' time was used. since: only what happened after this moment, to compare before and after a change */
export function scenes(f, { since = 0, now = Date.now() } = {}) {
  const S = get(`batches:${f}:scenes`, null); if (!S) return null; const end = S.closed || now, R = q("select unit,scenes,state,lane,started,ended,try from crew where film=? and part='scenes' and job is not null", f).map((r) => ({ ...r, a: Math.max(since, r.started), b: Math.min(end, r.ended || now) })).filter((r) => r.b > r.a); if (!R.length) return null;
  const wall = union(R.map((r) => [r.a, r.b])), work = R.reduce((a, r) => a + r.b - r.a, 0), done = R.filter((r) => r.state === "done" && r.ended >= since), n = done.reduce((a, r) => a + JSON.parse(r.scenes || "[]").length, 0), seats = Math.max(...R.map((r) => r.lane || 1)), again = R.filter((r) => r.state === "again").reduce((a, r) => a + r.b - r.a, 0), all = S.batches.reduce((a, b) => a + b.scenes.length, 0), gone = S.batches.filter((b) => b.state === "done").reduce((a, b) => a + b.scenes.length, 0);
  return { done: n, of: all, left: all - gone, wall, perHour: n >= 4 && wall > 6e5 ? +((n * 36e5) / wall).toFixed(1) : null, each: n ? Math.round(done.reduce((a, r) => a + r.b - r.a, 0) / n) : null, agents: +(work / wall).toFixed(1), seats, used: Math.min(100, Math.round((100 * work) / (wall * seats))), again: Math.round((100 * again) / work) };
}
/** time the scenes still need at the pace of this film. The last batches do not fill all agents, so the longest open one counts too */
export function left(f) { const s = scenes(f); return s?.perHour && s.left ? Math.max((s.left / s.perHour) * 36e5, s.each * Math.min(4, s.left)) : null; }
const last = (f, k) => { const x = readJson(`${CACHE}/${f}/last-${k}.json`); return x?.pictures > 100 && x.seconds?.blender ? { pictures: x.pictures, perSecond: +(x.pictures / x.seconds.blender).toFixed(2) } : null; };
export const speed = (f) => { const w = B.waits(60 * 60e3); return { scenes: scenes(f), tests: w.n ? w : null, places: B.PLACES, render: last(f, "production") }; };
