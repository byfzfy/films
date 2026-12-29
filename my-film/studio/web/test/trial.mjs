// The link from a wanted test to one video. Uses a list and a film folder of its own and removes both.
import fs from "node:fs"; import os from "node:os"; import path from "node:path";
const B = fs.mkdtempSync(path.join(os.tmpdir(), "trial-")), LIST = `${B}/tests.json`, song = `${B}/calm.flac`; process.env.STUDIO_TESTS = LIST; process.env.STUDIO_WEB_DATA = `${B}/data`; fs.mkdirSync(`${B}/data`);
const TL = await import("../lib/trial.mjs"), { ROOT } = await import("../lib/core.mjs"), F = "zztrialtest", D = `${ROOT}/src/films/${F}`; if (fs.existsSync(D)) throw new Error(`${D} exists already`);
let bad = 0; const ok = (t, x, more) => { console.log(x ? "ok  " : "FAIL", t, x ? "" : JSON.stringify(more)); if (!x) bad++; }, put = (p, v) => { fs.mkdirSync(path.dirname(p), { recursive: true }); fs.writeFileSync(p, JSON.stringify(v)); }, read = (p) => JSON.parse(fs.readFileSync(p, "utf8"));
const list = (music) => put(LIST, { tests: [{ id: "old", title: "x", state: "next" }, { id: "t1", title: "Quiet music", film: null, state: "next", trial: { styles: ["normal", "blocky"], music, narrator: "third" } }] });
try {
  list(null); ok("no song yet: the test waits, the video is made as always", TL.claim(F, { animation: "normal" }) === null && read(LIST).tests[1].film === null);
  list({ file: song, seconds: 12, db: -16 }); ok("the song file is missing: it still waits", TL.claim(F, { animation: "normal" }) === null); fs.writeFileSync(song, "x");
  ok("Stickman, series and videos with an own song are left alone", !TL.claim(F, { animation: "stick" }) && !TL.claim(F, { animation: "normal", series: "mommy" }) && !TL.claim(F, { animation: "normal", track: { id: 1 } }));
  const t = TL.claim(F, { animation: "normal" }); ok("the next story video takes it", t?.id === "t1" && read(LIST).tests[1].film === F, t); ok("only one video gets it", TL.claim("zzother", { animation: "blocky" }) === null);
  put(`${D}/want.json`, { animation: "normal", trial: t }); ok("the writer is told both changes", /third person/.test(TL.voice(F)) && /very quietly/.test(TL.music(F))); ok("another film hears nothing of it", TL.voice("auto1228") === "" && TL.music("auto1228") === "");
  put(`${D}/film.json`, { total: 900, shots: [{ k: "s1", f: 0, d: 900 }] }); put(`${D}/sound.json`, { music: null, sfx: [1] }); ok("the song is placed", TL.place(F) === null); const Q = read(`${D}/sound.json`), P = Q.music[0].parts;
  ok("a short song goes on until the end, the effects stay", P.map((p) => p.at[1]).join() === "0,11,22" && P.every((p) => p.db === -16 && p.at[0] === "s1") && Q.sfx.length === 1, P); fs.unlinkSync(song); ok("a song that disappears is named", /not there any more/.test(TL.place(F)));
} finally { fs.rmSync(D, { recursive: true, force: true }); try { fs.rmSync(B, { recursive: true, force: true }); } catch {} }
console.log(bad ? `${bad} FAILED` : "all good"); process.exit(bad ? 1 : 0);
