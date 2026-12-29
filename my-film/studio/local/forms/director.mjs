// The director of the local AI: plans several views inside one scene (28 Dec 2026). Before, every scene had one camera far away and nobody ever saw a face.
//   types(scenes, turn)          -> for every scene the kinds of its views: "near" and "far" take turns through the whole film
//   views(d, x, tools)           -> [{ t0, t1, kind, who | main, size, side, low, by, why }]
//   text(V, main, tools)         -> the camera as Python for the engine
const r2 = (v) => { const q = Math.round(v * 1000) / 1000; return Object.is(q, -0) ? 0 : q; }, clamp = (v, a, b) => Math.max(a, Math.min(b, v));
/** a new view about every two seconds, never under one second */
export function types(scenes, turn) {
  let last = "far"; const out = []; scenes.forEach((x, i) => { let n = clamp(Math.round(x.dur / 2.1), 1, 5); if (x.key === turn && x.dur >= 1.7) n = Math.max(2, n); if (x.dur < 2.3 && x.key !== turn) n = 1; const L = []; for (let k = 0; k < n; k++) { last = last === "far" ? "near" : "far"; L.push(last); } if (x.key === turn) { L[L.length - 1] = "face"; last = "near"; } if (i === scenes.length - 1) { L[L.length - 1] = "end"; } out.push(L); }); return out;
}
const QUIET = /^(breathe|calm|still|stand|fidget|loose|lookdown|lookup|look|hips|crossed|ready)/, BIGMOVE = /^(climb|walk|run|leap|jump|fall|trip|ko|hit|push|pull|kick|punch|getup|crawl|roll|slip|swing|carry|throw|lie)/, DOWN = /^(ko|lie|faint|sleep|wake|trip)/;
/** does something big stand between the camera and the head? */
export function hidden(blocks, cam, at) { const L = (blocks || []).filter((b) => b.shape !== "beam" && Math.min(b.wide, b.deep) > .3 && b.high > .5); for (let i = 1; i <= 40; i++) { const u = i / 40, p = [0, 1, 2].map((k) => at[k] + (cam[k] - at[k]) * u); if (Math.hypot(p[0] - at[0], p[1] - at[1]) < .28) continue; for (const b of L) if (Math.abs(p[0] - b.x) < b.wide / 2 + .3 && Math.abs(p[1] - b.y) < b.deep / 2 + .3 && p[2] > b.z - .05 && p[2] < b.z + b.high + .05) return true; } return false; }
const COVER = /headhold|facepalm|cower|shield|cover|scared|hide|cry|sob|wipe/;
/** in a near view nobody looks away from the viewers: he looks past the camera, on the side of the one he means. Returns where, or null when it is right already */
export function gaze(a, side, head, to, neck = 71) {
  const deg = (q) => ((q % 360) + 540) % 360 - 180, cam = side - 90, face = a.f, want = to ? Math.atan2(to[1] - head[1], to[0] - head[0]) * 180 / Math.PI : face, up = to ? Math.atan2(to[2] - head[2], Math.hypot(to[0] - head[0], to[1] - head[1])) : 0, g0 = deg(face + clamp(deg(want - face), -neck, neck)), off = deg(g0 - cam); if (Math.abs(off) <= 46 && Math.abs(up) < .42) return null;
  const g = Math.abs(off) <= 46 ? g0 : cam + Math.sign(off || 1) * 40, q = g * Math.PI / 180; return [r2(head[0] + 3 * Math.cos(q)), r2(head[1] + 3 * Math.sin(q)), r2(head[2] + clamp(Math.tan(clamp(up, -1.3, 1.3)), -.3, .3) * 3)];
}
export function views(d, x, { at0, FACES, SIZES, hang, aim }) {
  const T = x.types, n = T?.length || 1, D = x.dur, W = d.camera.on.filter((q) => q !== "point"), P = d.people; if (!P.length || !T) return null;
  /* when: at something that happens. Just before a movement begins, or just after a blow, on the face of whoever saw it */
  const E = [...P.flatMap((p) => p.moves.filter((m, i) => i && m.at > .6).map((m) => ({ t: m.at - .1, w: QUIET.test(m.do) ? .4 : 1, who: p.who }))), ...d.hits.map((h) => ({ t: h + .42, w: 1.4, react: 1 }))], cut = [0]; let views_ = [...T];
  for (let k = 1; k < n; k++) { const want = D * k / n, lo = cut.at(-1) + 1, hi = D - (n - k) * 1.0; if (lo > hi) { views_ = views_.slice(0, k); break; } const best = E.filter((q) => q.t >= lo && q.t <= hi && Math.abs(q.t - want) < .8).sort((a, b) => Math.abs(a.t - want) - a.w * .35 - (Math.abs(b.t - want) - b.w * .35))[0]; cut.push(r2(clamp(best ? best.t : want, lo, hi))); }
  if (T.at(-1) === "face" || T.at(-1) === "end") views_[views_.length - 1] = T.at(-1);
  const own = (d.views || []).filter((v) => P.some((p) => p.who === v.who)).sort((a, b) => a.at - b.at), out = [];
  /* the animator's own list comes first. The program only takes out what is too short or the same twice, and adds the wide view when nobody has seen the place yet */
  const L = []; for (const v of own) { const o = L.at(-1); if (D - v.at < .85) continue; if (!o) { if (v.at > 1.2) L.push({ at: 0, who: null }); L.push({ ...v, at: v.at > 1.2 ? v.at : 0 }); } else if (v.at - o.at >= .8 && !(v.who === o.who && v.size === o.size)) L.push({ ...v }); }
  const wish = L.length > 1 && L.every((v, i) => ((L[i + 1]?.at ?? D) - v.at) < 3.3); if (wish) { cut.length = 0; cut.push(...L.map((v) => r2(v.at))); views_ = L.map(() => "near"); if (T.includes("far")) { const i = L.findIndex((v) => v.size === "full" || !v.who); views_[i >= 0 ? i : Math.min(L.length - 1, Math.round(T.indexOf("far") / T.length * L.length))] = "far"; } if (T.at(-1) === "face" || T.at(-1) === "end") views_[views_.length - 1] = T.at(-1); } let before = x.prev?.who || null, side0 = null;
  for (let k = 0; k < views_.length; k++) {
    const t0 = cut[k], t1 = cut[k + 1] ?? D, mid = (t0 + t1) / 2, kind = views_[k];
    const S = P.map((p) => { const M = p.moves.filter((m) => m.at >= t0 - .25 && m.at < t1 - .2), a = at0(p, mid), b0 = at0(p, t0), b1 = at0(p, t1), way = Math.hypot(b1.x - b0.x, b1.y - b0.y), back = hang(a.where) || a.faces === "away", pick = wish ? (L[k].who === p.who ? L[k] : null) : own.find((v) => v.at >= t0 - .3 && v.at < t1 - .2 && v.who === p.who); let w = M.reduce((s, m) => s + (QUIET.test(m.do) ? .3 : 1), 0) + (a.feels && a.feels !== "neutral" ? .5 : 0) + (pick ? (wish ? 9 : 1.5) : 0); if (kind !== "far") w += (back ? -1.6 : .4) + (p.who === before ? -1.1 : 0) - (DOWN.test(a.do) ? .3 : 0); else w += way > .4 ? 1.2 : 0; return { p, a, w, way, back, pick }; }).sort((q, z) => z.w - q.w), s = S[0], A = P.map((p) => at0(p, mid)), h = (q) => x.ground?.(q.x, q.y) || 0;
    const near2 = P.length > 1 && A.every((q) => Math.hypot(q.x - A[0].x, q.y - A[0].y) < 1.9 && Math.abs(h(q) - h(A[0])) < .8), wideFirst = kind === "far" && !x.seenAll && !out.some((v) => v.main);
    if ((kind === "far" && (wideFirst || near2)) || (kind === "end" && near2)) { out.push({ t0, t1, kind, main: true, close: kind === "end" }); before = null; side0 = null; continue; }
    /* where: a little to the side of where he looks, so that eyes and mouth are seen */ const f = FACES[s.a.faces] ?? 0; let look = ((f + 90 + 540) % 360) - 180; if (s.back && kind !== "far") look = 100; /* on a wall the face shows from the side it climbs to */ let side = Math.abs(look) <= 60 ? (Math.abs(look) < 20 ? (k % 2 ? -24 : 24) : look * .62) : Math.abs(look) <= 120 ? Math.sign(look) * (s.back ? 64 : 47) : (d.camera.side >= 0 ? 38 : -38);
    let size = kind === "face" ? "close" : kind === "far" ? "full" : s.back || s.way > .5 || DOWN.test(s.a.do) || BIGMOVE.test(s.a.do) ? "medium" : "close"; if (s.pick && kind !== "face" && ["face", "close", "medium", "full"].includes(s.pick.size)) size = kind === "far" ? "full" : s.pick.size === "full" ? "medium" : s.pick.size; if (COVER.test(s.a.do) && /face|close/.test(size)) size = "medium";
    const up = h(s.a), low = up > 2 && kind !== "far" ? -.16 : DOWN.test(s.a.do) ? .42 : kind === "far" ? .12 : .02, dist = SIZES[size] * 45 / 36, head = [s.a.x, s.a.y, up + (DOWN.test(s.a.do) ? .4 : 1.5)], cam = (a) => [head[0] + Math.sin(a * Math.PI / 180) * dist, head[1] - Math.cos(a * Math.PI / 180) * dist, head[2] + low * dist / 2];
    if (side0 !== null && s.p.who === before && Math.abs(side - side0) < 28) side = side0 > 0 ? side0 - 42 : side0 + 42; const free = [side, side * .5, 0, -side * .5, -side].find((a) => !hidden(x.blocks, cam(a), head)); side = free ?? side; const g = s.back && kind === "far" ? null : gaze({ f }, side, head, aim?.(s.p, mid) || null);
    out.push({ t0, t1, kind, who: s.p.who, size, side: r2(side), low, floor: r2(up), gaze: g, by: kind === "face" ? .25 : kind === "far" ? 0 : .10, why: kind === "face" ? "the decision is read in the eyes" : kind === "far" ? "we see the whole movement of the body" : s.back ? "close to the effort of the hands and the back" : "the face shows what this does to them" }); before = s.p.who; side0 = side;
  }
  return out;
}
export function text(V, mainOf, py) {
  const one = (v) => (v.main ? mainOf(v) : `portrait(${py(v.who)}, ${py(v.why)}, size=${py(v.size)}, side=${v.side}, low=${v.low}, by=${v.by}, floor=${v.floor})`); if (V.length === 1) return one(V[0]);
  return `cuts([${V.map((v) => `(${r2(v.t0)}, ${one(v)})`).join(",\n                   ")}], "every view shows the next thing that matters")`;
}
