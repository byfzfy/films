// Validates a character pack before use (artist delivery or in-house):
//   node scripts/check-character-pack.mjs <pack-id>        (pack lives in public/characters/<pack-id>/)
// Checks: manifest schema, every referenced file exists, image size == canvas (layers must share one canvas),
// parents exist and form no loops, masks exist, expressions/poses only name real layers and variants,
// and the credit/licence block is filled in. Exit code 1 on any error.
import fs from "node:fs";
import path from "node:path";

const id = process.argv[2];
if (!id) { console.error("usage: node scripts/check-character-pack.mjs <pack-id>"); process.exit(2); }
const dir = path.join("public", "characters", id);
const errors = [], warns = [];
let pack;
try { pack = JSON.parse(fs.readFileSync(path.join(dir, "character.json"), "utf8")); }
catch (e) { console.error(`cannot read ${dir}/character.json: ${e.message}`); process.exit(1); }

if (pack.format !== "anime-pack/1") errors.push(`format must be "anime-pack/1"`);
if (pack.id !== id) errors.push(`id "${pack.id}" must equal the folder name "${id}"`);
if (!pack.credit?.artist || !pack.credit?.licence) errors.push("credit.artist and credit.licence are required");
if (!["pipeline-test", "proposal", "approved"].includes(pack.status)) errors.push("status must be pipeline-test | proposal | approved");
const [CW, CH] = pack.canvas ?? [];
if (!CW || !CH) errors.push("canvas [w, h] required");

// image size readers (PNG, WebP VP8X, SVG width/height)
const sizeOf = (file) => {
  const b = fs.readFileSync(file);
  if (b.slice(1, 4).toString() === "PNG") return [b.readUInt32BE(16), b.readUInt32BE(20)];
  if (b.slice(0, 4).toString() === "RIFF" && b.slice(12, 16).toString() === "VP8X") return [1 + b.readUIntLE(24, 3), 1 + b.readUIntLE(27, 3)];
  const t = b.slice(0, 600).toString();
  const w = /<svg[^>]*\swidth="(\d+)/.exec(t), h = /<svg[^>]*\sheight="(\d+)/.exec(t);
  if (w && h) return [+w[1], +h[1]];
  return null;
};
const checkFile = (f, where) => {
  const p = path.join(dir, f);
  if (!fs.existsSync(p)) { errors.push(`${where}: missing file ${f}`); return; }
  const s = sizeOf(p);
  if (!s) warns.push(`${where}: cannot read size of ${f}`);
  else if (s[0] !== CW || s[1] !== CH) errors.push(`${where}: ${f} is ${s[0]}x${s[1]}, canvas is ${CW}x${CH} (export full canvas, no trimming)`);
};
const layers = new Map((pack.layers ?? []).map((l) => [l.id, l]));
for (const l of pack.layers ?? []) {
  if (l.src) checkFile(l.src, `layer ${l.id}`);
  for (const [v, f] of Object.entries(l.variants ?? {})) checkFile(f, `layer ${l.id} variant ${v}`);
  (l.frames ?? []).forEach((f, i) => checkFile(f, `layer ${l.id} frame ${i}`));
  if (l.parent && !layers.has(l.parent)) errors.push(`layer ${l.id}: parent ${l.parent} does not exist`);
  if (l.maskBy && !layers.has(l.maskBy)) errors.push(`layer ${l.id}: maskBy ${l.maskBy} does not exist`);
  let seen = new Set([l.id]), p = l.parent;
  while (p) { if (seen.has(p)) { errors.push(`layer ${l.id}: parent loop`); break; } seen.add(p); p = layers.get(p)?.parent; }
}
for (const [e, m] of Object.entries(pack.expressions ?? {}))
  for (const [lid, v] of Object.entries(m)) {
    const l = layers.get(lid);
    if (!l) errors.push(`expression ${e}: unknown layer ${lid}`);
    else if (!l.variants?.[v]) errors.push(`expression ${e}: layer ${lid} has no variant "${v}"`);
  }
if (!pack.expressions?.neutral) warns.push(`no "neutral" expression (used when a key gives none)`);
for (const [pn, po] of Object.entries(pack.poses ?? {})) {
  for (const [lid, xf] of Object.entries(po.layers ?? {})) {
    const l = layers.get(lid);
    if (!l) errors.push(`pose ${pn}: unknown layer ${lid}`);
    else if (xf.variant && !l.variants?.[xf.variant]) errors.push(`pose ${pn}: layer ${lid} has no variant "${xf.variant}"`);
  }
  (po.sequence?.frames ?? []).forEach((f, i) => checkFile(f, `pose ${pn} frame ${i}`));
}
for (const want of ["idle"]) if (!pack.poses?.[want]) warns.push(`no "${want}" pose`);
if (pack.blink) for (const lid of pack.blink.layers ?? []) {
  const l = layers.get(lid);
  for (const v of [pack.blink.open, pack.blink.half, pack.blink.closed]) if (!l?.variants?.[v]) errors.push(`blink: layer ${lid} lacks variant "${v}"`);
}
const nFiles = new Set([...(pack.layers ?? []).flatMap((l) => [l.src, ...Object.values(l.variants ?? {}), ...(l.frames ?? [])]).filter(Boolean)]).size;
console.log(`pack ${id} (${pack.name}, ${pack.status}): ${layers.size} layers, ${nFiles} drawings, ${Object.keys(pack.expressions ?? {}).length} expressions, ${Object.keys(pack.poses ?? {}).length} poses`);
warns.forEach((w) => console.log("  warn:", w));
errors.forEach((e) => console.log("  ERROR:", e));
console.log(errors.length ? `FAILED (${errors.length} errors)` : "OK");
process.exit(errors.length ? 1 : 0);
