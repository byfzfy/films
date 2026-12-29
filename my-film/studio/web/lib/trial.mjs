// A change the director wants to try on ONE video before it becomes a rule. The list is studio/knowledge/tests.json; an entry with "trial" waits there until a video that fits begins, and then belongs to that video alone.
// trial: { styles: ["normal","blocky"], music: { file, name, licence, db }, narrator: "third" }
import fs from "node:fs"; import { ROOT, readJson, atomic, event } from "./core.mjs";
const LIST = process.env.STUDIO_TESTS || `${ROOT}/studio/knowledge/tests.json`, dir = (f) => `${ROOT}/src/films/${f}`, load = () => readJson(LIST, { tests: [] });
/** a trial with music waits until its song is really there */
const ready = (t) => t.state === "next" && t.trial && !t.film && (!("music" in t.trial) || (t.trial.music?.file && fs.existsSync(t.trial.music.file)));
/** a new video begins: does a trial wait for one like it? Returns what belongs into want.json */
export function claim(film, w) {
  if (w.series || w.track || w.song) return null; const J = load(), t = J.tests.find((x) => ready(x) && x.trial.styles.includes(w.animation)); if (!t) return null;
  t.film = film; atomic(LIST, `${JSON.stringify(J, null, 1)}\n`); event({ kind: "video", area: film, title: `This video is a test: ${t.title}` }); return { id: t.id, ...t.trial };
}
const of = (f) => readJson(`${dir(f)}/want.json`)?.trial || null;
/** for every instruction that otherwise says "no music" */
export const music = (f) => { const m = of(f)?.music; return m ? `MUSIC: this one video is a test the director wants: one calm song lies very quietly under the whole film. A program places it ("music" in sound.json), so leave "music": null and do not add, make or download any. Leave room for it: fewer background sounds, silence before the biggest moment. For this film this replaces every sentence that says stories have no music.` : ""; };
/** for the writer of the story */
export const voice = (f) => (of(f)?.narrator === "third" ? ` A TEST THE DIRECTOR WANTS IN THIS VIDEO: the story still talks to "you", but once or twice (never more, never in the first two sentences, never in the last one) the narrator steps back for one short sentence of at most nine words and comments on people in general in the third person ("Most people quit right here."). It must be true for the moment, make the viewer feel understood, and be no advice, no recap and no question. For this film this replaces the rule that everything is told in the second person.` : "");
/** after the sound step: the song goes under the film, the same way for every AI. Returns what is wrong, or null */
export function place(f) {
  const m = of(f)?.music; if (!m) return null; const p = `${dir(f)}/sound.json`, Q = readJson(p), F = readJson(`${dir(f)}/film.json`); if (!Q || !F?.shots?.length) return null; if (!fs.existsSync(m.file)) return `The song of the test is not there any more: ${m.file}`;
  const end = F.total / 30, first = F.shots[0].k, parts = []; for (let t = 0; t < end - 1 && parts.length < 60; t += (m.seconds || end) - 1) parts.push({ at: [first, +t.toFixed(3)], src: 0, db: m.db ?? -16, ...(t ? { x: .5 } : {}) });
  atomic(p, JSON.stringify({ ...Q, music: [{ name: "test", file: m.file, why: "The director's test of 2026-12-28: quiet background music under a story.", duck: 6, pocket: .6, in: 1.5, out: 1.8, parts }] }, null, 1)); return null;
}
