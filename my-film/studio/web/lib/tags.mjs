// The tags of an upload, for every style, Short or long. Pure: the server and the page use the same rules.
// Order of importance: the channel's default tags, then what the person typed, then what was found for this video. Only the last kind may be left out when space runs out, and the page says so.
// Google's documentation (read 2026-12-25): 500 characters in all, a tag with a space counts 2 more, and one for each comma. Tags over 100 characters, single letters and doubles are dropped without an error.
export const MAX = 500;
const tidy = (t) => String(t ?? "").replace(/\s+/g, " ").trim();
export const key = (t) => tidy(t).normalize("NFKC").toLowerCase();
export const size = (L) => L.reduce((n, t) => n + t.length + (/\s/.test(t) ? 2 : 0), 0) + Math.max(0, L.length - 1);
/** why YouTube would refuse or drop this tag, or "" */
export const wrong = (t) => (t.length > 100 ? "longer than 100 characters" : /[<>]/.test(t) ? "contains < or >" : /^[\u0000-\u00ff]$/.test(t) ? "only one letter" : "");
/** commas or lines; doubles go, the first spelling stays */
export const list = (x) => { const S = new Set(), out = []; for (const t of (Array.isArray(x) ? x : String(x ?? "").split(/[,\n]/)).map(tidy)) if (t && !S.has(key(t))) { S.add(key(t)); out.push(t); } return out; };
/** found for this video. Hashtags belong in the description, so a # never gets in here. "not researched" is a remark, not a tag */
export const found = (x) => list(list(x).filter((t) => !/^\(?not researched\b/i.test(t)).map((t) => t.replace(/^#+/, "")));
/** defaults: null means nobody knows them yet, which is not the same as none. former: tags that were defaults once. They stand in older upload texts, so they would come back as suggestions */
export function merge({ defaults, mine, tags, without, former }) {
  const once = new Set(list(former || []).map(key)), off = new Set(list(without || []).map(key)), D = list(defaults || []), had = new Set(), put = (L) => L.filter((t) => !off.has(key(t)) && !had.has(key(t)) && had.add(key(t))), own = put(D), typed = put(list(mine || [])), final = [...own, ...typed], left = [], suggested = [];
  for (const t of found(tags)) { if (had.has(key(t)) || off.has(key(t)) || D.some((d) => key(d) === key(t))) continue; const why = wrong(t) || (once.has(key(t)) ? "no longer a default" : "") || (size([...final, t]) > MAX ? "no room" : ""); if (why) left.push({ t, why }); else { had.add(key(t)); final.push(t); suggested.push(t); } }
  const all = [...D, ...list(mine || []), ...found(tags)], gone = list(without || []).filter((t) => all.some((a) => key(a) === key(t))), used = size(final);
  return { known: Array.isArray(defaults), defaults: own, mine: typed, suggested, left, gone, final, used, free: MAX - used, bad: [...own, ...typed].map((t) => [t, wrong(t)]).filter(([, w]) => w) };
}
/** what has to be put right before anything goes up. Never the tags that were left out: those are only shown */
export const problems = (m) => [...(m.known ? [] : ["Your default tags are not known yet. Enter them once, or say that you have none"]), ...(m.used > MAX ? [`Your default tags and your own tags are ${m.used} characters, YouTube allows ${MAX}`] : []), ...m.bad.map(([t, w]) => `YouTube would drop one of your tags: “${t.slice(0, 40)}” is ${w}`.replace("is contains", "contains"))];
/** the TAGS block of an upload text, with the default tags in front. Nothing else in the text changes */
export const intoText = (text, defaults, former) => (Array.isArray(defaults) && defaults.length ? text.replace(/^(=== TAGS[^=\r\n]*===\r?\n)([\s\S]*?)(?=\r?\n\s*=== |\r?\n#{10,}|\s*$(?![\s\S]))/m, (_, h, b) => h + merge({ defaults, former, tags: b }).final.join(", ") + (b.match(/\s*$/)[0] || "")) : text);
