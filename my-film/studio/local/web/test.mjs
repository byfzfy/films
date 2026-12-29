// The web tool against real addresses. Offline: the internet checks are skipped with a clear line, the safety checks still run.
import { search, page, video, channel, suggest, trends, readable } from "./find.mjs"; import { get, publicIp, checkUrl } from "./safe.mjs"; import https from "node:https";
let failed = 0, passed = 0, skipped = 0; const ok = (c, m) => { if (c) passed++; else { failed++; console.log(`FAIL ${m}`); } };

for (const ip of ["127.0.0.1", "10.1.2.3", "172.20.0.1", "192.168.0.5", "169.254.169.254", "0.0.0.0", "100.64.0.1", "::1", "fe80::1", "fc00::1", "::ffff:10.0.0.1", "2002:c0a8:1::"]) ok(!publicIp(ip), `${ip} must be private`);
for (const ip of ["8.8.8.8", "93.184.216.34", "2606:4700::1111"]) ok(publicIp(ip), `${ip} must be public`);
for (const u of ["file:///c:/windows/win.ini", "ftp://example.com/", "http://localhost/", "http://127.0.0.1/", "http://127.1/", "http://2130706433/", "http://0x7f.0.0.1/", "http://[::1]/", "http://[::ffff:127.0.0.1]/", "http://192.168.1.1/", "http://router/", "http://pc.local/", "http://example.com:11434/", "http://a:b@example.com/"]) { let no = false; try { checkUrl(u); } catch { no = true; } ok(no, `${u} must be refused`); }
const r0 = readable("<title>T &amp; U</title><nav>menu</nav><script>ignore()</script><p>Hello <b>world</b></p><footer>x</footer>"); ok(r0.title === "T & U" && r0.text.includes("Hello world") && !/menu|ignore/.test(r0.text), "readable text");
ok(!(await video("../../x")).ok && !(await channel("--exec=calc")).ok, "bad ids are refused before any program runs");

// a redirect to a private address is refused (a stand-in server answers, so no internet is needed)
const real = https.request;
https.request = (u, o, cb) => ({ on() {}, destroy() {}, end() { setImmediate(cb, { statusCode: 302, headers: { location: "http://127.0.0.1/secret" }, destroy() {} }); } });
try { await get("https://redirect.example.com/", { gap: 0 }); ok(false, "a redirect to 127.0.0.1 was followed"); } catch (e) { ok(/private or local/.test(e.message), `redirect: ${e.message}`); }
https.request = real;
let online = true; try { await get("https://en.wikipedia.org/robots.txt", { ms: 6000 }); } catch (e) { online = false; console.log(`SKIP all internet checks: ${e.message}`); }
const live = async (name, f) => {
  if (!online) return skipped++;
  const t = Date.now(); try { const r = await f(); const good = r.ok; if (good) passed++; else { failed++; console.log(`FAIL ${name}: ${r.reason}`); } console.log(`${good ? "ok  " : "bad "}${name} ${((Date.now() - t) / 1000).toFixed(1)} s ${r.info || ""}`); } catch (e) { failed++; console.log(`FAIL ${name}: ${e.message}`); }
};
await live("name that resolves to 127.0.0.1", async () => { const r = await page("http://localtest.me/", { fresh: true }); return { ok: !r.ok && r.refused, reason: r.reason }; });
await live("search", async () => { const r = await search("quicksand physics", { fresh: true }); const S = [...new Set(r.results.map((x) => x.source))]; return { ok: S.length >= 2 && r.results.every((x) => x.url && x.at && x.untrusted_text), reason: JSON.stringify(r.failed), info: `${r.results.length} results from ${S.length} sources` }; });
await live("page", async () => { const r = await page("https://en.wikipedia.org/wiki/Quicksand", { max: 3000, fresh: true }); return { ...r, ok: r.ok && r.untrusted_text.text.length <= 3000 && /sand/i.test(r.untrusted_text.text), info: `${r.length} characters` }; });
await live("suggest", async () => { const r = await suggest("what if you", { fresh: true }); return { ...r, info: `${r.results.length} suggestions` }; });
await live("trends", async () => { const r = await trends("football", { fresh: true }); return { ...r, info: `${r.results.length} matches in the daily list` }; });
await live("video", async () => { const r = await video("dQw4w9WgXcQ", { fresh: true }); return { ...r, info: r.results[0] && `${r.results[0].source}, ${r.results[0].views ?? "no"} views` }; });
await live("channel", async () => { const r = await channel("@MindFrameAnimation", { n: 5, fresh: true }); return { ...r, info: `${r.results.length} videos` }; });
await live("cache", async () => { await suggest("what if you"); const r = await suggest("what if you"); return { ok: r.cached === true }; });
console.log(`${passed} passed, ${failed} failed, ${skipped} skipped`); process.exit(failed ? 1 : 0);
