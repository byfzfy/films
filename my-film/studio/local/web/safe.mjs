// The only door to the internet for the local studio: public http(s) addresses only, small, slow and honest.
import http from "node:http"; import https from "node:https"; import dns from "node:dns"; import net from "node:net"; import zlib from "node:zlib"; import fs from "node:fs"; import { createHash } from "node:crypto";

export const CACHE = process.env.STUDIO_WEB || "C:/Users/gabri/studio-cache/web";
export const UA = "Mozilla/5.0 (compatible; local-research/1.0)";
export class Refused extends Error {}

const BAD4 = new net.BlockList();
for (const [a, n] of [["0.0.0.0", 8], ["10.0.0.0", 8], ["100.64.0.0", 10], ["127.0.0.0", 8], ["169.254.0.0", 16], ["172.16.0.0", 12], ["192.0.0.0", 24], ["192.0.2.0", 24], ["192.88.99.0", 24], ["192.168.0.0", 16], ["198.18.0.0", 15], ["198.51.100.0", 24], ["203.0.113.0", 24], ["224.0.0.0", 3]]) BAD4.addSubnet(a, n, "ipv4");
const GLOBAL6 = new net.BlockList(); GLOBAL6.addSubnet("2000::", 3, "ipv6");
const SPECIAL6 = new net.BlockList(); for (const [a, n] of [["2001::", 23], ["2001:db8::", 32], ["2002::", 16], ["3fff::", 20]]) SPECIAL6.addSubnet(a, n, "ipv6");
/** IPv4: everything but the private and special blocks. IPv6: only ordinary global addresses (so ::1, fe80, fc00, ::ffff:x are all out) */
export function publicIp(ip) {
  const v = net.isIP(ip);
  return v === 4 ? !BAD4.check(ip, "ipv4") : v === 6 ? GLOBAL6.check(ip, "ipv6") && !SPECIAL6.check(ip, "ipv6") : false;
}
export function checkUrl(address) {
  let u; try { u = new URL(address); } catch { throw new Refused(`not a web address: ${String(address).slice(0, 100)}`); }
  if (u.protocol !== "http:" && u.protocol !== "https:") throw new Refused(`only http and https are read, not ${u.protocol}`);
  if (u.username || u.password) throw new Refused("an address with a user name or password is not read");
  if (u.port && !["80", "443"].includes(u.port)) throw new Refused(`only the normal web ports are read, not ${u.port}`);
  const h = u.hostname.replace(/^\[|\]$/g, "").replace(/\.$/, "").toLowerCase();
  if (/(^|\.)(localhost|local|internal|lan|home|arpa|test|invalid)$/.test(h) || (!net.isIP(h) && !h.includes("."))) throw new Refused(`${h} is a local name and is not read`);
  if (net.isIP(h) && !publicIp(h)) throw new Refused(`${h} is a private or local address and is not read`);
  return u;
}
// checked at connect time, so a name cannot answer with a public address first and a private one afterwards
const lookup = (host, opts, cb) => dns.lookup(host, { all: true }, (err, list) => {
  if (err) return cb(err);
  if (!list.length || list.some((a) => !publicIp(a.address))) return cb(new Refused(`${host} points to a private or local address and is not read`));
  return opts.all ? cb(null, list) : cb(null, list[0].address, list[0].family);
});

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const sha = (s) => createHash("sha1").update(s).digest("hex");
/** at least `gap` ms between two requests to one host, also across separate runs */
async function politely(host, gap = 1500) {
  fs.mkdirSync(`${CACHE}/rate`, { recursive: true }); const f = `${CACHE}/rate/${sha(host).slice(0, 12)}`;
  let last = 0; try { last = +fs.readFileSync(f, "utf8"); } catch { /* first visit */ }
  const wait = Math.min(gap, Math.max(0, last + gap - Date.now())); fs.writeFileSync(f, String(Date.now() + wait)); if (wait) await sleep(wait);
}
function once(u, max, ms) {
  return new Promise((done, fail) => {
    const req = (u.protocol === "https:" ? https : http).request(u, { lookup, agent: false, headers: { "user-agent": UA, "accept-language": "en-US,en;q=0.8", "accept-encoding": "gzip, br, deflate", accept: "text/html,application/json,application/xml,text/plain;q=0.9,*/*;q=0.5" } }, (res) => {
      if (res.statusCode >= 300 && res.statusCode < 400 && res.headers.location) { res.destroy(); return end(done, { status: res.statusCode, location: res.headers.location }); }
      const enc = res.headers["content-encoding"], z = enc === "gzip" ? zlib.createGunzip() : enc === "br" ? zlib.createBrotliDecompress() : enc === "deflate" ? zlib.createInflate() : null, s = z ? res.pipe(z) : res;
      const parts = []; let size = 0; const out = (cut) => end(done, { status: res.statusCode, type: res.headers["content-type"] || "", body: Buffer.concat(parts), cut });
      s.on("data", (c) => { parts.push(c); size += c.length; if (size >= max) { out(true); req.destroy(); } });
      s.on("end", () => out(false)); s.on("error", (e) => end(fail, e)); res.on("error", (e) => end(fail, e));
    });
    const t = setTimeout(() => req.destroy(new Error(`no complete answer within ${ms / 1000} s`)), ms); let over = false;
    const end = (fn, v) => { if (!over) { over = true; clearTimeout(t); fn(v); } };
    req.on("error", (e) => end(fail, e)); req.end();
  });
}
/** fetches one public address. Every redirect is checked again. A refusal by the site (403, 429, captcha) is reported, never worked around */
export async function get(address, { max = 2_000_000, ms = 15000, gap = 1500 } = {}) {
  let u = checkUrl(address);
  for (let hop = 0; hop < 6; hop++) {
    await politely(u.hostname, gap);
    let r; try { r = await once(u, max, ms); } catch (e) { if (e instanceof Refused) throw e; throw new Error(`${u.hostname} cannot be reached: ${e.code || e.message}`); }
    if (r.location) { u = checkUrl(new URL(r.location, u).href); continue; }
    if (r.status === 429) throw new Error(`${u.hostname} says we asked too often (429). Try again later`);
    if (r.status === 401 || r.status === 403) throw new Error(`${u.hostname} refuses programs here (${r.status}). Open it in a browser instead`);
    if (r.status >= 400) throw new Error(`${u.hostname} answered ${r.status}`);
    if (/\/(sorry|captcha|challenge)\b/i.test(u.pathname)) throw new Error(`${u.hostname} asks for a captcha. It is not got around`);
    const cs = /charset=([\w-]+)/i.exec(r.type)?.[1]; let text; try { text = new TextDecoder(cs || "utf-8").decode(r.body); } catch { text = r.body.toString("utf8"); }
    return { url: u.href, type: r.type, text, cut: r.cut };
  }
  throw new Error(`${u.hostname}: too many redirects`);
}

/** answers are kept 6 hours, failures 5 minutes */
export async function cached(key, make, fresh = false) {
  fs.mkdirSync(CACHE, { recursive: true }); const f = `${CACHE}/${sha(key)}.json`;
  if (!fresh) try { const c = JSON.parse(fs.readFileSync(f, "utf8")); if (Date.now() - c.saved < (c.value.ok === false ? 5 * 60e3 : 6 * 3600e3)) return { ...c.value, cached: true }; } catch { /* not kept */ }
  const value = await make(); fs.writeFileSync(f, JSON.stringify({ saved: Date.now(), value })); return value;
}
