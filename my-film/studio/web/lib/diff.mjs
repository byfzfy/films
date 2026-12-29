// "o" is the old writing of the same words (a capital or a full stop), so the old text can be shown exactly as it was.
// Before and after, counted by code: which words stayed (=), are new (+), are gone (-) or became other words (~).
export const norm = (s) => String(s ?? "").toLowerCase().replace(/[‘’]/g, "'").replace(/[^\p{L}\p{N}' ]+/gu, " ").replace(/\s+/g, " ").trim();
const cut = (s) => String(s ?? "").match(/\S+\s*/g) || [], key = (w) => norm(w) || w.trim();
/** the longest common words of two texts */
function lcs(a, b) { const n = a.length, m = b.length, X = a.map(key), Y = b.map(key), H = Array.from({ length: n + 1 }, () => new Uint16Array(m + 1)); for (let i = n - 1; i >= 0; i--) for (let j = m - 1; j >= 0; j--) H[i][j] = X[i] === Y[j] ? H[i + 1][j + 1] + 1 : Math.max(H[i + 1][j], H[i][j + 1]); const out = []; let i = 0, j = 0; const add = (s, w) => { const l = out.at(-1); if (l?.s === s) l.w.push(w); else out.push({ s, w: [w] }); }; while (i < n || j < m) if (i < n && j < m && X[i] === Y[j]) { add("=", b[j]); (out.at(-1).o ||= []).push(a[i]); i++; j++; } else if (j >= m || (i < n && H[i + 1][j] >= H[i][j + 1])) add("-", a[i++]); else add("+", b[j++]); return out; }
/** parts for the page. Two or three words that happen to be the same between two changes would only make it hard to read */
export function parts(a, b) {
  if (!norm(a) && !norm(b)) return []; const R = lcs(cut(a), cut(b)), L = []; for (const [n, r] of R.entries()) { if (r.s === "=" && r.w.length < 3 && n && n < R.length - 1) L.push({ s: "-", w: r.o }, { s: "+", w: r.w }); else L.push(r); }
  const out = []; let del = [], add = []; const flush = () => { if (!del.length && !add.length) return; const d = del.join(""), p = add.join(""); if (d && p && norm(d) === norm(p)) out.push({ s: "=", t: p, ...(d !== p ? { o: d } : {}) }); else if (d && p && del.length <= 14 && add.length <= 14) out.push({ s: "~", t: p, was: d }); else { if (d) out.push({ s: "-", t: d }); if (p) out.push({ s: "+", t: p }); } del = []; add = []; };
  for (const r of L) { if (r.s === "-") del.push(...r.w); else if (r.s === "+") add.push(...r.w); else { flush(); const t = r.w.join(""), o = r.o.join(""); out.push({ s: "=", t, ...(o !== t ? { o } : {}) }); } } flush(); return out;
}
/** 0 = the same words, 1 = all different */
export function changedPart(a, b) { const x = cut(a), y = cut(b); if (!x.length && !y.length) return 0; const eq = lcs(x, y).filter((r) => r.s === "=").reduce((n, r) => n + r.w.length, 0); return 1 - (2 * eq) / (x.length + y.length); }
const kind = (a, b, p) => (p === 0 ? "same" : !norm(a) ? "added" : !norm(b) ? "removed" : "changed");
/** a text, a list of words, or the parts of a story */
export function fieldDiff(a, b) {
  if (Array.isArray(a) && !a.some((x) => x?.text != null) && !b.some?.((x) => x?.text != null)) { const A = new Set(a.map(norm)), B = new Set(b.map(norm)), all = [...b.map((t) => ({ s: A.has(norm(t)) ? "=" : "+", t })), ...a.filter((t) => !B.has(norm(t))).map((t) => ({ s: "-", t }))], n = all.filter((x) => x.s !== "=").length; return { state: !n ? "same" : !a.length ? "added" : !b.length ? "removed" : "changed", part: all.length ? n / all.length : 0, list: true, parts: all }; }
  if (Array.isArray(a)) {
    const T = (L) => L.map((s) => s.text).join(" "), p = changedPart(T(a), T(b)), near = b.map((y) => a.map((x) => 1 - changedPart(x.text, y.text))), W = Array.from({ length: a.length + 1 }, () => new Float64Array(b.length + 1)); for (let i = a.length - 1; i >= 0; i--) for (let j = b.length - 1; j >= 0; j--) W[i][j] = Math.max(W[i + 1][j], W[i][j + 1], near[j][i] >= 0.22 ? near[j][i] + W[i + 1][j + 1] : 0);
    const name = (s, n) => `${s.from == null ? `Part ${n + 1}` : `${s.from} to ${s.to} s`}${s.name ? `: ${s.name}` : ""}`, out = []; let i = 0, j = 0; while (i < a.length || j < b.length) { if (i < a.length && j < b.length && near[j][i] >= 0.22 && W[i][j] === near[j][i] + W[i + 1][j + 1]) { const c = 1 - near[j][i]; out.push({ name: name(b[j], j), state: c === 0 ? "same" : "changed", parts: parts(a[i].text, b[j].text) }); i++; j++; } else if (i < a.length && (j >= b.length || W[i][j] === W[i + 1][j])) { out.push({ name: name(a[i], i), state: "removed", parts: [{ s: "-", t: a[i].text }] }); i++; } else { out.push({ name: name(b[j], j), state: "added", parts: [{ s: "+", t: b[j].text }] }); j++; } }
    return { state: kind(T(a), T(b), p), part: p, parts: [], sections: out };
  }
  const p = changedPart(a, b); return { state: kind(a, b, p), part: p, parts: parts(a, b) };
}
