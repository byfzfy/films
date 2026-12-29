// How long a video may be, once for the whole website. A Short is a Short because it was chosen as one and stands upright, not because it is under a minute (director, 2026-12-23).
import fs from "node:fs"; import { ROOT, readJson, Bad } from "./core.mjs"; import { STYLES, KEYS, DEFAULT, style, kept, isStyle, oldStyle, noVoice } from "./styles.mjs"; import { fileURLToPath } from "node:url"; import path_ from "node:path";
/** the folder of this website. Its own programs are started from here, so a copy under test never runs the live ones */ export const HERE = path_.resolve(path_.dirname(fileURLToPath(import.meta.url)), "..").replaceAll("\\", "/");
export const MAX = { short: 180, long: 600 }; export { LIMIT } from "./recipes.mjs";
/** null when the length fits, otherwise the sentence for the person */
export const tooLong = (kind, s) => (!s ? null : s < 10 || s > MAX.long ? "The length must be between 10 seconds and 10 minutes" : kind !== "long" && s > MAX.short ? "A Short is three minutes at most" : null);
// ---- the animation styles, where files are needed (the plain data is in styles.mjs)
const said = (f) => [readJson(`${ROOT}/src/films/${f}/style.json`)?.style, readJson(`${ROOT}/src/films/${f}/want.json`)?.animation].filter((x) => x != null && x !== "");
/** the style that was chosen for a film, kept in its folder. Older films have none written there: the stick figure films are on a list, the others are Normal. For lists: a broken entry is "unknown", never another style */
export const styleOf = (f) => { if (!f) return DEFAULT; const S = [...new Set(said(f))]; return S.length > 1 ? "unknown" : S.length ? kept(S[0]) : oldStyle(f) || DEFAULT; };
/** the same for a finished video, also when its film folder is not known */ export const styleOfVideo = (id, film) => (film ? styleOf(film) : oldStyle(id) || DEFAULT);
/** the person chose a film without a voice (only Stickman has this choice) */ export const silent = (f) => noVoice(readJson(`${ROOT}/src/films/${f}/want.json`));
/** the style, or an error */ export const known = (k) => { try { return style(k); } catch (e) { throw new Bad(e.message); } };
/** a style can make a whole video. The file is written when a real test film went through every step. Without it, or without the Roblox body file, the style is closed: nothing else ever stands in for it */
export const styleReady = (k) => { const r = known(k).ready; if (!r) return true; const own = process.env[r.env]; return !!readJson(own || `${ROOT}/${r.file}`)?.ok && (!!own || !r.needs || fs.existsSync(r.needs)); };
export const blockyReady = () => styleReady("blocky"), looks = () => Object.fromEntries(KEYS.map((k) => [k, styleReady(k)]));
/** may a NEW Normal film start with the next engine (studio/blender/base-next)? Only the main session writes this file */
export const nextReady = () => { const n = style("normal").engine.next; return !!readJson(process.env.STUDIO_BASENEXT || `${ROOT}/${n.folder}/ready.json`)?.ok && fs.existsSync(`${ROOT}/${n.folder}/film.py`); };
/** the engine of a film: { folder, example, plan, ... }. A Normal film keeps for good what it began with: its film.py says which one it is; a film whose scenes were planned without one was planned for base/. Only a film with neither may start with the next engine */
export function engineFor(f, chosen = styleOf(f)) {
  const e = known(chosen).engine, n = e.next; if (!n) return e; const at = `${ROOT}/studio/blender/${f}`, src = `${ROOT}/src/films/${f}`; let t = null; try { t = fs.readFileSync(`${at}/film.py`, "utf8"); } catch { /* not begun */ }
  const next = t != null ? n.mark.test(t) : ![`${at}/shots.py`, `${at}/world.py`, `${src}/PLAN.md`, `${src}/storyboard.json`].some((p) => fs.existsSync(p)) && nextReady(); return next ? { ...e, ...n } : e;
}
export const closed = (k) => `${known(k).name} videos cannot be made yet: that part of the studio is still being built. The idea stays saved. Nothing was started, and it is never made in ${k === "normal" ? "another" : "the normal"} style instead.`;
/** which engine film.py really runs, read from its text */ export const engineIn = (t) => STYLES.filter((s) => s.engine.mark?.test(t)).map((s) => s.key);
/** the engine must be the one the person chose. Nothing changes silently from one style to another. null = right, or nothing written yet */
export function engineOf(chosen, text) {
  const s = known(chosen), has = engineIn(text), other = has.find((k) => k !== s.key); if (other) return `film.py uses ${known(other).engine.words}, but this film was chosen as ${s.name}`;
  return !s.engine.mark || has.includes(s.key) ? null : `this film was chosen as ${s.name}, but film.py does not use ${s.engine.folder}/engine.py. Put the three lines of ${s.engine.example}/film.py back`;
}
/** the same check from the files alone, before anything is drawn. A film from before the choice has nothing written down, so there is nothing to compare */
export function styleBad(f) { const S = [...new Set(said(f))]; if (!S.length) return null; if (S.length > 1) return `style.json and want.json of this film name two different styles (${S.join(" and ")})`; if (!isStyle(S[0])) return `the animation style "${S[0]}" of this film does not exist`; const at = readJson(`${ROOT}/src/films/${f}/render.json`)?.blender || `studio/blender/${f}/film.py`; let t; try { t = fs.readFileSync(`${ROOT}/${at}`, "utf8"); } catch { return null; } return engineOf(S[0], t); }
