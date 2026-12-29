// Presses the real Download button in a real browser and compares the fingerprint of what arrives with the current version. node test/versions-press.mjs <port> <video> <folder for the pictures> [part of the expected sha]
import fs from "node:fs"; import { createHash } from "node:crypto"; import * as P from "file:///D:/studio/tools/playwright/node_modules/playwright-core/index.mjs";
const [, , port, id, out, want] = process.argv, B = `http://127.0.0.1:${port}`, sha = (f) => createHash("sha256").update(fs.readFileSync(f)).digest("hex"); fs.mkdirSync(out, { recursive: true });
const b = await P.chromium.launch({ channel: "chrome", headless: true }), S = [["desktop", { viewport: { width: 1440, height: 900 } }], ["phone", { ...P.devices["iPhone 13"], defaultBrowserType: undefined }]]; let bad = 0; const say = (ok, t) => { if (!ok) bad++; console.log(ok ? "ok  " : "FAIL", t); };
for (const [n, o] of S) {
  const c = await b.newContext({ ...o, acceptDownloads: true }), p = await c.newPage(), E = []; p.on("pageerror", (e) => E.push(e.message)); p.on("console", (m) => m.type() === "error" && E.push(m.text()));
  await p.goto(`${B}/#/videos/${id}`); await p.locator(".vs-save").waitFor({ timeout: 20000 }); const line = await p.locator(".vs-save small").innerText(); console.log("    ", n, "says:", line);
  const get = async (label) => { const [d] = await Promise.all([p.waitForEvent("download", { timeout: 60000 }), label()]), f = `${out}/${n}-${d.suggestedFilename()}`; await d.saveAs(f); return { name: d.suggestedFilename(), sha: sha(f), f }; };
  const r = await get(() => p.locator(".vs-save button").click()); say(!want || r.sha.startsWith(want), `${n}: Download gave "${r.name}" ${r.sha}`);
  say((await p.locator(".pg-watch video").first().getAttribute("src")).includes("/m/ver/") || n === "phone", `${n}: the player shows ${decodeURIComponent(await p.locator(".pg-watch video").first().getAttribute("src"))}`); await p.screenshot({ path: `${out}/${n}-video.png` });
  await p.reload(); await p.locator(".vs-save").waitFor(); const r2 = await get(() => p.locator(".vs-save button").click()); say(r2.sha === r.sha, `${n}: the same after a refresh`);
  await p.goto(`${B}/#/videos/${id}/compare`); await p.locator(".vs-list").waitFor(); await p.waitForTimeout(500); await p.screenshot({ path: `${out}/${n}-versions.png`, fullPage: true });
  await p.goto(`${B}/#/videos/${id}/publish`); await p.locator(".pg-pub").waitFor(); await p.waitForTimeout(800); console.log("    ", n, "upload page:", (await p.locator(".pg-pub aside").innerText()).split("\n")[1]); await p.screenshot({ path: `${out}/${n}-upload.png`, fullPage: true });
  await p.goto(`${B}/#/live/${id.replace(/-(final|deliver)$/, "")}`); await p.locator(".st-head").waitFor({ timeout: 20000 }); await p.waitForTimeout(1500); await p.screenshot({ path: `${out}/${n}-live.png` });
  if (n === "desktop") { const l = p.locator(".st-out button", { hasText: "Download" }); if (await l.count()) { const r3 = await get(() => l.click()); say(r3.sha === r.sha, `${n}: Live Studio's Download gave the same file, "${r3.name}"`); } else say(false, "no Download in Live Studio"); }
  const wide = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth); say(wide <= 0, `${n}: nothing sticks out`); say(!E.length, `${n}: no errors ${E.slice(0, 3).join(" | ")}`); await c.close();
}
await b.close(); process.exitCode = bad ? 1 : 0;
