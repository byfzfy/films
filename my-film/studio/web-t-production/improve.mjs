// Works on one improvement of an idea: node studio/web/improve.mjs <number>. Started by the website without a window; it goes on when the page or the website is closed.
process.on("warning", () => {}); import fs from "node:fs"; import { DATA } from "./lib/core.mjs"; import * as X from "./lib/sources.mjs"; import * as R from "./lib/research.mjs"; import { work } from "./lib/improve.mjs";
if (X.TEST && process.env.STUDIO_THINK) (await import(process.env.STUDIO_THINK)).default(R);
const log = (t) => { try { fs.appendFileSync(`${DATA}/improve.log`, `${new Date().toLocaleString("sv")} [${process.argv[2]}] ${t}\n`); } catch { /* the page shows it too */ } };
work(+process.argv[2], log).then(() => { log("finished"); process.exit(0); }, (e) => { log(`stopped: ${e.stack || e.message}`); process.exit(1); });
