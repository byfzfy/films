// Scenes are written in the time of the film as it was made, the player counts in the video as it was cut on the timeline. Everything here takes the plan P of that cut; without a cut P is null and both times are the same.
// Scenes are found by their name in the plan, not by their old time: the first moment of a scene can be cut out, and then the nearest moment belongs to another scene.
import { useSyncExternalStore } from "react"; import { pieceAt } from "../../../../src/studio/EditPlan.ts"; import { map } from "../timeline/map.js";
export const cutOf = (film) => (map.plan?.changed && map.film === film ? map.plan : null);
export const useCut = (film) => useSyncExternalStore((f) => map.on(f), () => cutOf(film));
/** the scene that is seen at a moment of the video */
export const sceneAt = (S, t, P) => (P ? S?.find((x) => x.k === pieceAt(P, t)?.k) : S?.find((x) => t >= x.f && t < x.f + x.d)) || null;
/** neighbouring pieces of the same scene belong together: [{ k, a, b, L }] in the order they are seen */
export const runsOf = (P) => { const R = []; for (const p of P.pieces) { const r = R.at(-1); if (r?.k === p.k) { r.L.push(p); r.b = p.out + p.n; } else R.push({ k: p.k, a: p.out, b: p.out + p.n, L: [p] }); } return R; };
/** where a scene is seen: { a, b, n: ticks of it that are left, L: its pieces }. The place around t when the scene is there more than once, else its beginning. null = cut out */
export const spanOf = (x, P, t) => { if (!P) return { a: x.f, b: x.f + x.d, n: x.d, L: null }; const R = runsOf(P).filter((r) => r.k === x.k); if (!R.length) return null; const low = (r) => Math.min(...r.L.map((p) => p.from)), r = R.find((y) => t >= y.a && t < y.b) || R.reduce((a, b) => (low(b) < low(a) ? b : a)); return { a: r.a, b: r.b, L: r.L, n: R.reduce((s, y) => s + y.b - y.a, 0) }; };
/** the start of a scene in the video, undefined when it was cut out */
export const startOf = (x, P) => (x ? spanOf(x, P)?.a : undefined);
/** the film as it was made can be played up to `until`: how far is that in the cut video */
export const reach = (until, P) => { if (!P) return until; const p = P.pieces.find((y) => y.src + y.n > until); return p ? p.out + Math.max(0, until - p.src) : P.total; };
/** a finished video from before the cut (its length is that of the film as it was made) */
export const isOld = (v, made, P) => !!(P && v?.length && P.total !== made && Math.abs(v.length * 30 - made) < Math.abs(v.length * 30 - P.total));
