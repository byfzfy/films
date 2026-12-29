// Looks only: what would go to the Trash for every real project. Changes nothing (own empty database).  node test/plan-look.mjs [name ...]
import fs from "node:fs"; process.env.STUDIO_WEB_DATA = "D:/studio/web-data-look"; fs.mkdirSync(process.env.STUDIO_WEB_DATA, { recursive: true });
const P = await import("../lib/projects.mjs"), L = P.list(), W = process.argv.slice(2); console.log(L.length, "projects");
for (const p of L.filter((x) => !W.length || W.includes(x.k))) { const t = Date.now(); try { const r = await P.plan(p.k); console.log(`\n${p.k} [${p.state}] "${r.title.slice(0, 50)}" ${(r.bytes / 1e6).toFixed(0)} MB, ${r.files} files, ${Date.now() - t} ms, acts ${p.acts}`); for (const x of r.items) console.log("   +", x.path, (x.bytes / 1e6).toFixed(1)); for (const x of r.stays) console.log("   stays", x.path, "-", x.why); } catch (e) { console.log(`\n${p.k}: ${e.message}`); } }
process.exit(0);
