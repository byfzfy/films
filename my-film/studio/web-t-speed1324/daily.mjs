// The research of every morning, as a program of its own. Windows starts it at 4:00 and looks again every hour; when today's round is done it ends at once.
// By hand: node studio/web/daily.mjs            Nothing here starts a video, uploads or spends credits.
import os from "node:os"; import fs from "node:fs"; process.on("warning", () => {}); try { os.setPriority(os.constants.priority.PRIORITY_BELOW_NORMAL); } catch { /* it works without */ }
const { DATA } = await import("./lib/core.mjs"), D = await import("./lib/daily.mjs"), by = process.argv.find((a) => a.startsWith("--by="))?.slice(5) || "timer", f = `${DATA}/daily.log`, log = (t) => { const l = `${new Date().toLocaleString("sv")}  ${t}\n`; fs.appendFileSync(f, l); process.stdout.write(l); };
try { if (fs.statSync(f).size > 5e5) fs.writeFileSync(f, fs.readFileSync(f, "utf8").slice(-1e5)); } catch { /* first time */ }
log(`started by ${by}`); let r; try { r = await D.round({ by, log }); } catch (e) { r = `failed: ${e.message}`; } log(`${D.dayOf()}: ${r}`); process.exit(r.startsWith("failed") ? 1 : 0);
