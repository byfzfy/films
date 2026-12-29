// What the checks found, and what happened to it. The checks themselves are programs in studio/tools (inspect.mjs runs them); this file only reads their results.
// A result counts only while the scene is still the one that was checked: every file carries the fingerprint of the scene.
import * as SO from "./song.mjs"; import fs from "node:fs"; import { ROOT, CACHE, db, q, one, run, readJson, Bad } from "./core.mjs"; import * as N from "./scenes.mjs";
db.exec("create table if not exists fixes(film text, k text, sig text, no integer, say text, tries integer default 0, state text, why text, at integer, primary key(film,k,sig))");
const stat = (p) => { try { return fs.statSync(p); } catch { return null; } }, C = new Map(), dir = (f) => `${ROOT}/src/films/${f}`; export const audit = (f) => `${CACHE}/${f}/audit`;
export const read = (p) => { const s = stat(p); if (!s) return null; const c = C.get(p); if (c?.t === s.mtimeMs) return c.d; const d = readJson(p); if (C.size > 900) C.clear(); C.set(p, { t: s.mtimeMs, d }); return d; };
/** the newest fingerprint of every scene, from the plan that was made last */
export const looks = (f) => { const P = [read(`${CACHE}/${f}/plan.json`), read(`${CACHE}/${f}/draft-plan.json`)].filter(Boolean).sort((a, b) => b.started - a.started)[0]; return P ? Object.fromEntries(P.shots.map((s) => [s.k, s.look || s.key])) : {}; };
/** everything measured about one scene. null = not checked in its newest version */
export function scene(f, k, look) { const D = audit(f), a = read(`${D}/${k}.json`), l = read(`${D}/${k}.look.json`), g = read(`${D}/gemini.json`); return { move: a && a.fp === look ? a : null, look: l && l.fp === look ? l : null, seen: g && g.scenes?.[k] === look ? g : null }; }
export const film = (f) => { const D = audit(f), F = `${dir(f)}/film.json`, s = read(`${D}/sound.json`); return { look: read(`${D}/film.look.json`), sound: s, gemini: read(`${D}/gemini.json`), facts: read(`${D}/facts.json`), qc: read(`${dir(f)}/qc.json`), runs: [read(`${D}/_times.json`), read(`${D}/runs.json`), []].find(Array.isArray), film: read(F) }; };
/** the cuts between the scenes (studio/tools/cuts.py). Only new films have them. A cut counts while both of its scenes are still the ones that were measured */
const cutsTool = `${ROOT}/studio/tools/cuts.py`, isNew = (f) => (read(`${dir(f)}/want.json`)?.rules || 0) >= 2; function cuts(f, L) { const c = isNew(f) && read(`${audit(f)}/cuts.json`); if (!c) return []; const K = Object.keys(L), S = c.scenes || null, same = (k) => !k || !S || S[k] === L[k]; return (c.findings || []).filter((x) => { const i = K.indexOf(x.k); return i >= 0 && same(K[i - 1]) && same(x.k) && same(K[i + 1]); }); }
/** a fault of the limbs (studio/tools/joint_rules.py): elbow, knee, arm or foot. It is named one by one, like 10-back-left, and it holds the final video back */ export const tag = (x) => (x.joint ? [x.no, x.joint, x.who, x.side].filter(Boolean).join("-") : String(x.no)); const LIMB_ROUNDS = 2;
const key = (x) => `${x.no}|${x.by === "Gemini" ? x.kind : x.say.replace(/[\d.]+/g, "#").slice(0, 90)}`;
/** how often a video is corrected by itself. Gemini finds something new nearly every time it looks, so without an end this never stops (the umbrella video: five rounds). After the last round the rest is shown to the person, who decides */
export const ROUNDS = 3; export const rounds = (f) => { try { return one("select count(*) n from make_log where film=? and part='correct' and ok=1", f).n; } catch { return 0; /* nothing was made yet */ } }; export const enough = (f) => rounds(f) >= ROUNDS;
/** all findings of a film that belong to its newest version, each with what was tried */
export function findings(f) {
  const L = looks(f), A = film(f), O = [], end = enough(f), T = Object.fromEntries(q("select * from fixes where film=?", f).map((r) => [`${r.k}|${r.sig}`, r])), limbs = rounds(f) >= ROUNDS + LIMB_ROUNDS, put = (k, x) => { const s = key(x), r = T[`${k}|${s}`]; if (x.joint) { /* explained once counts only for the movement that was looked at: when the scene changes, somebody has to look again */ const e = T[`${k}|${s}@${L[k]}`]; O.push({ ...x, k, sig: s, by: x.by || "program", tries: r?.tries || 0, state: e?.state === "dismissed" ? "dismissed" : limbs && x.level === "problem" ? "left" : r?.tries ? "tried" : "open", why: e?.why || "" }); return; } O.push({ ...x, k, sig: s, by: x.by || "program", tries: r?.tries || 0, state: r?.state === "dismissed" ? "dismissed" : r?.tries >= 2 || (end && x.level === "problem") ? "left" : r?.tries ? "tried" : "open", why: r?.why || "" }); };
  for (const [k, look] of Object.entries(L)) { const s = scene(f, k, look); for (const x of [...(s.move?.findings || []), ...(s.look?.findings || [])]) put(k, x); for (const x of s.seen?.findings || []) if (x.k === k) put(k, x); if (A.look?.scenes?.[k] === look) for (const x of A.look.findings) if (x.k === k) put(k, x); }
  for (const x of A.sound?.findings || []) if (L[x.k]) put(x.k, x); for (const x of cuts(f, L)) put(x.k, x); for (const x of SO.remarks(f)) if (L[x.k]) put(x.k, x); return O;
}
export const problems = (f) => { const ok = new Set(N.approved(f)); return findings(f).filter((x) => x.level === "problem" && x.state !== "dismissed" && !ok.has(x.k)); };
export const open = (f) => problems(f).filter((x) => x.state !== "left");
/** limb faults that nobody repaired or explained. The final video is not drawn while one is here, also after the last round of corrections */
export const holding = (f) => problems(f).filter((x) => x.joint);
/** scenes whose arms and legs no program has measured in their newest version. Never called clean. Only for new films (rules 5): older ones were made before this check. Mommy Shorts have another engine that this check does not know */
export function unmeasured(f) { const w = read(`${dir(f)}/want.json`) || {}; if (!((w.rules || 0) >= 5) || w.series) return []; const ok = new Set(N.approved(f)); return Object.entries(looks(f)).filter(([k, l]) => !ok.has(k) && !scene(f, k, l).move?.joints?.watch).map(([k]) => k); }
/** the step that draws the final video asks this first */
export function movement(f) { const U = unmeasured(f), H = holding(f); if (U.length) throw new Bad(`The final video waits: the arms and legs of ${U.length} ${U.length === 1 ? "scene were" : "scenes were"} not measured in the newest version (${U.slice(0, 8).join(", ")}${U.length > 8 ? " and more" : ""}). Run the check of the scenes again: node studio/web/cli.mjs check ${f} --quick`); if (H.length) throw new Bad(`The final video waits: ${H.length} ${H.length === 1 ? "movement fault is" : "movement faults are"} neither repaired nor explained. ${H.slice(0, 6).map((x) => `Scene ${x.k}${x.t ? ` at ${x.t} s` : ""}: ${x.say.split(". Cure:")[0]}`).join("; ")}${H.length > 6 ? "; and more" : ""}. Repair the scene. When it looks right to you, approve the scene on the website, then this no longer holds it back.`); return true; }
/** counts a try for each problem that is handed to Claude now */
export const trying = (f, P) => P.forEach((x) => run("insert into fixes values(?,?,?,?,?,1,'tried','',?) on conflict do update set tries=tries+1, state='tried', at=excluded.at", f, x.k, x.sig, x.no, x.say, Date.now()));
export const settle = (f, P) => P.forEach((x) => run("update fixes set tries=max(tries,2) where film=? and k=? and sig=?", f, x.k, x.sig));
/** Claude or the person looked and it is not a fault */
export function dismiss(f, k, no, why, strict = false) {
  const all = findings(f).filter((x) => x.k === k), raw = String(no).trim(), by = /^\d+[pg]$/.test(raw) ? raw.at(-1) : "", n = by ? raw.slice(0, -1) : raw, P = all.filter((x) => (n.includes("-") ? tag(x) === n : x.no === +n && (!by || (by === "g") === (x.by === "Gemini")))); if (!P.length) throw new Bad("there is no such finding"); if (!why?.trim()) throw new Bad("say why it is not a fault"); const J = P.filter((x) => x.joint);
  if (strict && J.length) { if (!n.includes("-")) throw new Bad(`These are movement faults, each one is explained alone: ${J.map(tag).join(", ")}`); if (why.trim().length < 30 || !/\d/.test(why)) throw new Bad("Say at which second you looked and what the arm or leg does there, for example: at 1.2 s she throws the ball, the elbow turns with the throw"); }
  if (strict && !by && !n.includes("-") && P.some((x) => x.by === "Gemini") && P.some((x) => x.by !== "Gemini")) throw new Bad(`Number ${n} stands for two different findings here. ${n}p = what the program measured: ${P.find((x) => x.by !== "Gemini").say} ${n}g = what Gemini saw: ${P.find((x) => x.by === "Gemini").say} Mark only the one that is really not a fault.`);   // 2026-12-28: one explanation for a measured value also hid a real fault that Gemini had seen
  const L = looks(f); P.forEach((x) => run("insert into fixes values(?,?,?,?,?,0,'dismissed',?,?) on conflict do update set state='dismissed', why=excluded.why, at=excluded.at", f, k, x.joint ? `${x.sig}@${L[k]}` : x.sig, x.no, x.say, why.trim().slice(0, 400), Date.now())); return P.length;
}
export const reopen = (f, k, no) => run("delete from fixes where film=? and k=? and no=?", f, k, +no);
/** true when every scene was checked in the version it has now */
export function missingChecks(f) {
  const shots=Object.entries(looks(f)), skipReview=read(audit(f)+"/inspect.json")?.nogemini;
  if(!shots.length)return "No scene plan was saved.";
  const missing={movement:[],pictures:[],review:[]};
  for(const [k,fp] of shots){
    const s=scene(f,k,fp);
    if(!s.move)missing.movement.push(k);
    if(!s.look)missing.pictures.push(k);
    if(!s.seen&&!skipReview)missing.review.push(k);
  }
  return Object.entries(missing).filter(([,a])=>a.length).map(([name,a])=>name+" for "+a.join(", ")).join(" and ");
}
export function fresh(f, quick) { quick ||= !!read(`${audit(f)}/inspect.json`)?.nogemini; const L = Object.entries(looks(f)); if (!L.length) return false; return L.every(([k, l]) => { const s = scene(f, k, l); return s.move && s.look && (quick || s.seen); }); }
export const words = (L) => { const m = {}; for (const x of L) (m[x.k] ||= []).push(x); return Object.entries(m).map(([k, X]) => `Scene "${k}":\n${X.map((x) => `  - [${tag(x)}] ${x.t ? `at ${x.t} s: ` : ""}${x.say}${x.by === "Gemini" ? " (Gemini saw this twice)" : x.v !== "" && x.v != null ? ` (measured ${x.v}${x.lim !== "" && x.lim != null ? `, limit ${x.lim}` : ""})` : ""}${x.tries ? " THE LAST TRY DID NOT SOLVE THIS, use another way" : ""}${x.joint && x.level === "problem" ? " THIS HOLDS THE FINAL VIDEO BACK until it is repaired, or explained with notafault and the second you looked at" : ""}`).join("\n")}`).join("\n"); };
