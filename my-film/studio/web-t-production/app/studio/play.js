// Where the video is, for everybody who shows or moves it (the picture, the timeline, the chat). Not in React state, so sixty updates a second cost nothing.
// t is in ticks (1/30 s) of the edited video. The view that shows the picture hangs its controls in `ctl`.
import { useEffect, useRef, useState } from "react";
const saved = (() => { try { return JSON.parse(localStorage.getItem("st-play")) || {}; } catch { return {}; } })();
export const play = {
  t: 0, playing: false, rate: 1, volume: saved.volume ?? 1, muted: !!saved.muted, sel: null, clip: null, range: null, held: 0, ctl: null, /* the live view goes along with the work until the person picks a scene there */ follow: true, ears: new Set(),
  tell(x) { Object.assign(this, x); this.ears.forEach((f) => f(this)); },
  on(f) { this.ears.add(f); f(this); return () => this.ears.delete(f); },
  set(t) { t = Math.max(0, Math.round(t)); this.ctl?.seek(t); this.tell({ t }); },
  play(e) { this.ctl?.play(e); }, pause() { this.ctl?.pause(); }, toggle(e) { this.playing ? this.pause() : this.play(e); },
  step(n) { this.pause(); this.set(this.t + n); },
  setRate(r) { this.ctl?.rate?.(r); this.tell({ rate: r }); },
  setVolume(v, muted = v === 0) { this.ctl?.volume?.(muted ? 0 : v); this.tell({ volume: v, muted }); try { localStorage.setItem("st-play", JSON.stringify({ volume: v, muted })); } catch { /* private window */ } },
  /** the part of the video that is selected for a change: [from, to] in ticks, or null */
  setRange(r) { this.tell({ range: r }); },
  /** chooses a scene (and a clip of the timeline). With t the video goes there too */
  pick(k, { clip = null, t } = {}) { this.held = Date.now(); this.tell({ sel: k, clip }); if (t != null) this.set(t); },
  /** a view takes over the controls; returns how to let go */
  attach(ctl) { this.ctl = ctl; ctl.rate?.(this.rate); ctl.volume?.(this.muted ? 0 : this.volume); return () => { if (this.ctl === ctl) this.ctl = null; this.tell({ playing: false }); }; },
  reset() { this.tell({ t: 0, playing: false, sel: null, clip: null, range: null, follow: true }); },
};
/** one value of the player as React state: usePlay((p) => p.sel) */
export function usePlay(f) { const [v, set] = useState(() => f(play)); useEffect(() => play.on((p) => set(f(p))), []); return v; }
/** a new file never stops or moves what is playing: the value from before stays until the person pauses. `key` says if it is another one, `scope` (the film) lets it through at once */
export function useHeld(v, key, scope) { const [h, set] = useState({ v, key, scope }), now = useRef(); now.current = { v, key, scope }; useEffect(() => { if (h.key === key && h.scope === scope) return; const go = () => set({ ...now.current, cover: h.scope === scope ? grab(720) : null }); if (!play.playing || h.scope !== scope) return go(); return play.on((p) => !p.playing && go()); }, [key, scope, h.key]); return h.scope === scope ? { ...(h.key === key ? v : h.v), cover: h.cover } : v; }
export const sec = (t) => { t = Math.max(0, t); return `${Math.floor(t / 1800)}:${String(Math.floor((t / 30) % 60)).padStart(2, "0")}.${Math.floor((t / 3) % 10)}`; };
/** the picture that is on the screen now, small, as a data URL (null when nothing is shown) */
export function grab(w = 160) { const box = document.querySelector(".st-fit"); if (!box) return null; const r = box.getBoundingClientRect(), E = document.elementsFromPoint(r.left + r.width / 2, r.top + r.height / 3), e = E.find((x) => /^(VIDEO|IMG)$/.test(x.tagName) && box.contains(x) && (x.videoWidth || x.naturalWidth)); if (!e) return null; try { const W = e.videoWidth || e.naturalWidth, H = e.videoHeight || e.naturalHeight, c = document.createElement("canvas"); c.width = w; c.height = Math.round((w * H) / W); c.getContext("2d").drawImage(e, 0, 0, c.width, c.height); return c.toDataURL("image/jpeg", 0.75); } catch { return null; } }
