// A project whose files all belong to other videos can still leave the list (2026-12-25: "it has no files of its own", and it stayed forever).
//   node --no-warnings studio/web-next/test/offlist.mjs      own data folder; no real file is moved: the test stops when the plan holds even one
import fs from "node:fs"; const D = "C:/Users/gabri/studio-cache/offlisttest"; fs.rmSync(D, { recursive: true, force: true }); for (const x of ["", "/jobs", "/projects", "/cache"]) fs.mkdirSync(D + x, { recursive: true });
Object.assign(process.env, { STUDIO_WEB_DATA: D, STUDIO_CACHE: `${D}/cache`, STUDIO_TRASH_C: `${D}/tc`, STUDIO_TRASH_D: `${D}/td`, STUDIO_TRASH_ONLY: "1", STUDIO_QUIET: "1" }); let bad = 0; const ok = (t, c, x = "") => { if (!c) bad++; console.log(c ? "ok  " : "FAIL", t, c ? "" : JSON.stringify(x)); };
const P = await import("../lib/projects.mjs"), SH = await import("../lib/shelf.mjs"), k = "auto12232", there = () => fs.existsSync(`src/films/${k}/script.json`) && fs.existsSync(`studio/blender/${k}/shots.py`);
try {
  const p = await P.plan(k); ok("all its files belong to others too", p.items.length === 0 && p.stays.length > 0, p.items); if (p.items.length) throw new Error("stop"); ok("the files are there", there());
  const r = await P.many({ ks: [k], do: "trash", stamps: { [k]: p.stamp }, confirm: true }); ok("the button works", r.list[0].ok, r); ok("it waits in the archive", SH.shelf(k) === "archived", SH.shelf(k)); ok("no file was touched", there()); ok("the Trash stays empty", P.bin().list.length === 0);
  await P.press({ k, do: "unarchive" }); ok("and it can come back", SH.shelf(k) !== "archived", SH.shelf(k));
} catch (e) { bad++; console.log("FAIL", e.message); } console.log(bad ? `${bad} FAILED` : "all good"); process.exit(bad ? 1 : 0);
