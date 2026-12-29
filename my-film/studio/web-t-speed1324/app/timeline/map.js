// Where a moment of the film as it was made is seen in the edited video, and back. Without an edit both are the same.
import { pieceAt, toFilm } from "../../../../src/studio/EditPlan.ts";
export const map = { film: null, plan: null, ears: new Set(), set(film, plan) { map.film = film; map.plan = plan; map.ears.forEach((f) => f()); }, on(f) { map.ears.add(f); return () => map.ears.delete(f); } };
/** time in the edited video -> time in the film as it was made (scenes, voice and captions are written in this time) */
export const inFilm = (t, film) => (map.plan && (!film || film === map.film) ? toFilm(map.plan, t) : t);
/** time in the film as it was made -> where it is seen now. A moment that was cut out gives the nearest one that is left */
export const inEdit = (f, film) => { const P = map.plan; if (!P || (film && film !== map.film)) return f; const p = P.pieces.find((x) => f >= x.src && f < x.src + x.n); if (p) return p.out + f - p.src; let b = null, d = 1e9; for (const x of P.pieces) for (const [y, o] of [[x.src, x.out], [x.src + x.n - 1, x.out + x.n - 1]]) if (Math.abs(y - f) < d) { d = Math.abs(y - f); b = o; } return b ?? 0; };
/** which clip of the timeline plays at a moment: { id, k, ... } */
export const clipAt = (t) => (map.plan ? pieceAt(map.plan, t) : null);
