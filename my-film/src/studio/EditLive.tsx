import React from "react";
import { useVideoConfig } from "remotion";
import { EditFilm } from "./EditFilm";
import { Plan } from "./EditPlan";

/** The preview of the website, played through the edit. Wraps the film that studio/web/app/live-player.jsx starts: same controls, but the length, the pictures, the captions and the sound follow the timeline.
 *  The timeline says what changed with the window event "studio-edit" (detail = the answer of GET edit); at the start it is loaded once. */
type View = { film: string; changed: boolean; total: number; plan: Plan; sound: { url: string; ready: boolean } | null };
type FilmData = { total: number };
type Ctl = { show: (x: object) => void; end?: () => void; at: () => number; seek: (t: number) => void };
type Win = { addEventListener: (n: string, f: (e: { detail: View }) => void) => void; removeEventListener: (n: string, f: (e: { detail: View }) => void) => void };
declare const window: Win; declare const fetch: (u: string) => Promise<{ ok: boolean; json: () => Promise<View> }>;
type Any = React.FC<Record<string, unknown>>;
export const live = (start: (el: unknown, F: Any, film: FilmData, first: { film: string }, tell: unknown, o: unknown) => Ctl, Film: Any, film: FilmData, el: unknown, first: { film: string }, tell: unknown, o: unknown) => {
  let now: { plan: Plan | null; audio: string | null } = { plan: null, audio: null }; const ears = new Set<() => void>(), F = { ...film }, name = first.film;
  const Edited: Any = (p) => { const v = React.useSyncExternalStore((f) => { ears.add(f); return () => ears.delete(f); }, () => now), { fps } = useVideoConfig(); return <EditFilm Film={Film} plan={v.plan} audio={v.audio} ahead={fps} {...p} />; };
  const ctl = start(el, Edited, F, first, tell, o), take = (v: View) => { if (v?.film !== name) return; F.total = v.changed ? v.total : film.total; now = { plan: v.changed ? v.plan : null, audio: v.sound?.ready ? v.sound.url : null }; if (ctl.at() >= F.total) ctl.seek(F.total - 1); ears.forEach((f) => f()); ctl.show({}); };
  const hear = (e: { detail: View }) => take(e.detail); window.addEventListener("studio-edit", hear); fetch(`/api/edit?film=${encodeURIComponent(name)}`).then((r) => (r.ok ? r.json() : null)).then((v) => v && take(v)).catch(() => undefined);
  const end = ctl.end; ctl.end = () => { window.removeEventListener("studio-edit", hear); end?.(); }; return ctl;
};
