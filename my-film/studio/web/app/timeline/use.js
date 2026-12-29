// The edit of one film for the page: loads it, changes it at once on the screen and then on the server, and tells the preview.
import { useCallback, useEffect, useMemo, useRef, useState } from "react"; import { change, plan } from "../../../../src/studio/EditPlan.ts"; import { api, useApp, useLive } from "../kit.jsx"; import { map } from "./map.js";
const shout = (v) => dispatchEvent(new CustomEvent("studio-edit", { detail: v }));
/** the answer of the server with another edit put in, worked out here so nothing has to wait */
const withEdit = (v, edit) => { const P = plan(edit, v.made); return { ...v, edit, plan: P, changed: P.changed, total: P.total, sound: P.changed && JSON.stringify(P.sound) === JSON.stringify(v.plan.sound) ? v.sound : null }; };
export function useEdit(film, mark) {
  const say = useApp()?.say, [v, set] = useState(null), [none, setNone] = useState(null), [draft, setDraft] = useState(null), now = useRef(null), line = useRef(Promise.resolve()), waiting = useRef(0), here = useRef(film); here.current = film;
  const take = useCallback((x) => { if (x.film !== here.current) return; now.current = x; set(x); setDraft(null); map.set(x.film, x.plan); shout(x); }, []), load = useCallback(() => api(`edit?film=${encodeURIComponent(film)}`).then((x) => { if (film !== here.current || x.film !== film || waiting.current) return; setNone(null); take(x); }).catch((e) => { if (film !== here.current) return; now.current = null; set(null); map.set(film, null); setNone(e.message || "no edit"); }), [film, take]);
  useEffect(() => { now.current = null; waiting.current = 0; set(null); setDraft(null); setNone(null); return () => map.set(null, null); }, [film]); useEffect(() => { load(); }, [load, mark]); useLive((m) => { if ((m.type === "edit" && m.data?.film === film) || m.type === "again") load(); });
  /** changes the edit. Gives back false when it is not possible (and says why) */
  const act = useCallback((body) => {
    const c = now.current; if (!c || c.film !== film) return false; if (!["undo", "redo"].includes(body.do)) { let r; try { r = change(c.edit, c.made, body); } catch (e) { say?.(e.message, true); setDraft(null); return false; } if (JSON.stringify(r.edit) === JSON.stringify(c.edit)) { setDraft(null); return true; } take({ ...withEdit(c, r.edit), undo: r.what, redo: null }); }
    waiting.current++; line.current = line.current.then(() => api("edit", { film, ...body })).then((x) => { if (film === here.current && !(waiting.current = Math.max(0, waiting.current - 1))) take(x); }, (e) => { say?.(e.message, true); if (film === here.current) { waiting.current = Math.max(0, waiting.current - 1); load(); } }); return true;
  }, [film, say, take, load]);
  /** shows a change while the mouse is still down, without keeping it */
  const tryOut = useCallback((body, preview) => { const c = now.current; if (!c) return null; if (!body) { setDraft(null); if (preview) shout(c); return null; } try { const x = withEdit(c, change(c.edit, c.made, body).edit); setDraft(x); if (preview) shout(x); return x; } catch { return null; } }, []);
  return useMemo(() => ({ v: draft || v, kept: v, none, act, tryOut }), [v, draft, none, act, tryOut]);
}
export const keep = (k, d) => { try { const x = JSON.parse(localStorage.getItem(k)); return x ?? d; } catch { return d; } }, store = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* private window */ } };
