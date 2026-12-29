/** Crowds: up to 600 people, each with real arms, legs and a face, drawn as copies of a few simple models (one draw call for every piece of a model). Everybody follows the same skeleton as the main cast and has an own rhythm, look, blink and step. */
import * as THREE from "three";
import { gait, plainPose, Pose, POSES } from "./act";
import { stuff } from "./kit";
import { mix, PI, rng, seedOf, ss, V3 } from "./math";
import { MOODS } from "./names";
import { Form, formOf } from "./form";
import { bodyParts, DEFAULT, Face, PARTS, solve } from "./people";
import type { Actor, CrowdSpec, Look } from "./plan";
import type { Place } from "./sets";

const FEELS: Record<(typeof MOODS)[number], string> = { calm: "neutral", happy: "happy", cheer: "grin", worried: "worried", panic: "scared", stunned: "shocked", angry: "angry" };
const SKIN = ["#f1c7a0", "#e3a878", "#c98a5a", "#9a6238", "#6b4228", "#f6d5b8"], HAIR = ["#2a1c16", "#5a3420", "#8a5a30", "#d8a850", "#1c1a22", "#a8442c", "#6a4a8c"], TOPS = ["#e2604c", "#3f8fd0", "#f0b83c", "#4fae7a", "#8a5ac0", "#f28cb0", "#f4f1ea", "#38c0c0", "#f08a3c", "#5a6ad8"], PANTS = ["#39405e", "#4a5a78", "#5a4638", "#2c3040", "#6a7488"], STYLES = ["swoop", "messy", "bob", "crop", "long", "curls", "ponytail", "side", "spikes", "buns", "buzz", "braids"];
const nope = new THREE.Matrix4().makeScale(0, 0, 0);
type One = { x: number; y: number; z: number; fa: number; k: number; ph: number; sp: number; act: string; v: number; blink: number };
type Model = { form: Form; who: One[]; parts: { mesh: THREE.InstancedMesh; part: string }[]; faces: THREE.InstancedMesh[] };

export const makeCrowd = (c: CrowdSpec, place: Place, shot: string, index: number): { root: THREE.Group; set: (sec: number, look: V3) => void } => {
  const seed = c.seed ?? seedOf(shot) + index * 77, R = rng(seed), pick = <T,>(a: readonly T[]) => a[Math.floor(R() * a.length)], root = new THREE.Group(), doing = c.do ?? (c.walk ? "walk" : "watch"), mood = (c.mood ?? "calm") as (typeof MOODS)[number], tops = c.colors ?? TOPS;
  // who stands where: free places of the set, or an area without two people in one spot
  const spots = c.place ? place.spots[c.place] ?? [] : [], who: One[] = [], order = spots.map((_, i) => i).sort(() => R() - 0.5), n = c.place ? Math.min(c.n, spots.length) : c.n;
  const acts = doing === "cheer" ? ["celebrate", "cheer", "clap", "cheer", "celebrate", "idle"] : doing === "watch" || doing === "stand" || doing === "walk" || doing === "run" ? ["idle"] : [doing];
  for (let i = 0; i < n; i++) {
    let x = 0, y = 0, z = 0, a = ((c.face ?? -90) * PI) / 180;
    if (c.place) { const s = spots[order[i]]; [x, y, z] = s; a = (s[3] * PI) / 180; }
    else { const [x0, y0, x1, y1] = c.area as [number, number, number, number]; for (let q = 0; q < 24; q++) { x = mix(x0, x1, R()); y = mix(y0, y1, R()); if (who.every((o) => Math.hypot(o.x - x, (o.y - y) * 1.4) > 0.62)) break; } if (c.at) a = Math.atan2(c.at[1] - y, c.at[0] - x); a += (R() - 0.5) * (c.walk ? 0 : 0.35); if (c.both && R() < 0.5) a += PI; z = place.ground(x, y); }
    who.push({ x, y, z, fa: a, k: (c.size ?? 0.94) * (0.93 + 0.14 * R()), ph: R() * 10, sp: 0.86 + 0.28 * R(), act: pick(acts), v: (c.walk ?? 0) * (0.86 + 0.28 * R()), blink: 2.2 + 2.4 * R() });
  }
  const nm = Math.max(1, Math.min(12, Math.ceil(n / 2))), base = plainPose("idle", FEELS[mood]), models: Model[] = [];
  for (let m = 0; m < nm; m++) {
    const top = tops[m % tops.length], look: Actor = { skin: SKIN[(m * 2 + Math.floor(R() * 2)) % SKIN.length], hair: STYLES[(m * 5 + Math.floor(R() * 3)) % STYLES.length], hairc: HAIR[(m * 3 + Math.floor(seed % 7)) % HAIR.length], eyes: pick(["#3b7dd8", "#5a3a22", "#3f8a5a", "#4a4a5a"]), top, trim: pick(["#f4f1ea", "#ffe14a", "#22283c"]), pants: pick(PANTS), wear: [[], ["stripe"], ["short sleeves"], ["hoodie"], ["short sleeves", "stripe"], ["shorts"]][Math.floor(R() * 6)], build: pick(["kid", "kid", "teen", "adult"]) }, K = { ...DEFAULT, ...look } as Look, P = bodyParts(look, 1), mine = who.filter((_, i) => i % nm === m); if (!mine.length) continue;
    const parts: Model["parts"] = [], add = (g: THREE.BufferGeometry, mat: THREE.Material, shadow = true) => { const q = new THREE.InstancedMesh(g, mat, mine.length); q.frustumCulled = false; q.castShadow = shadow; q.receiveShadow = true; q.instanceMatrix.setUsage(THREE.DynamicDrawUsage); root.add(q); return q; };
    for (const p of PARTS) for (const [k, g] of P[p].geometries()) parts.push({ part: p, mesh: add(g, stuff(k, true)) });
    // three faces: two mouths with open eyes, one with closed eyes
    const f = (o: Partial<Pose>) => add(new Face(1400).draw({ ...base, ...o }, K, 0).geo, stuff("face", true), false), wide = doing === "cheer" ? [0.45, 0.95] : [base.open, base.open];
    models.push({ form: formOf(K.build), who: mine, parts, faces: [f({ open: wide[0] }), f({ open: wide[1] }), f({ open: wide[0], lid: 1 })] });
  }
  const set = (sec: number, look: V3) => {
    for (const M of models) {
      M.who.forEach((o, i) => {
        const t = sec * o.sp + o.ph, p = plainPose(o.act === "walk" || !POSES.includes(o.act) ? "idle" : o.act, FEELS[mood]); let { x, y } = o, z = o.z; const fa = o.fa, br = Math.sin(t * 2.7);
        if (o.v) { // walking: come back at the other side of the area, which should lie outside the picture
          const L = 0.31 * (doing === "run" ? 1.7 : 1), gone = o.v * sec + o.ph * 3, [x0, y0, x1, y1] = c.area ?? [-6, -6, 6, 6], wr = (v: number, a: number, b: number) => a + ((((v - a) % (b - a)) + (b - a)) % (b - a)); x = wr(o.x + Math.cos(fa) * o.v * sec, x0, x1); y = Math.abs(Math.sin(fa)) > 0.2 ? wr(o.y + Math.sin(fa) * o.v * sec, y0, y1) : o.y; z = place.ground(x, y);
          const g = [0, 1].map((h) => gait(gone / o.k, L, h, doing === "run")); g.forEach((v, h) => { p.feet[h] = [v[0], (1 - 2 * h) * 0.1, v[1]]; p.toe[h] = v[2]; if (v[3]) p.hip[2] = Math.min(p.hip[2], 0.12 + Math.sqrt(Math.max(0.3, 0.802 ** 2 - v[0] ** 2))); }); const df = (g[1][0] - g[0][0]) * 0.5; p.tw = -0.5 * df; [0, 1].forEach((h) => { p.hands[h] = [0.05 + 0.9 * df * (1 - 2 * h), p.hands[h][1], 0.81 + 0.2 * Math.max(0, df * (1 - 2 * h))]; });
        } else {
          p.side += 0.03 * Math.sin(t * 1.7); p.lean += 0.015 * Math.sin(t * 2.3); p.hip[2] += 0.006 * br - 0.004;
          if (doing === "cheer") { const b = Math.abs(Math.sin(t * 5.2)), up = o.act === "clap" ? 0 : 1; z += up * 0.13 * b * o.k * (o.ph > 5 ? 1 : 0.35); p.hip[2] -= 0.05 * (1 - b); p.hands.forEach((h, j) => { if (o.act === "clap") h[1] = (1 - 2 * j) * (0.05 + 0.15 * Math.abs(Math.cos(t * 7))); else if (h[2] > 1.1) { h[2] += 0.1 * Math.sin(t * 5.2 + j); h[1] += 0.07 * Math.sin(t * 5.2 + 1); } }); p.nod -= 0.1; }
        }
        // the head looks at what matters
        const a = Math.atan2(look[1] - y, look[0] - x) - fa, d = Math.atan2(Math.sin(a), Math.cos(a)); p.yaw = o.v ? 0.2 * Math.sin(t * 0.7) : Math.max(-0.8, Math.min(0.8, d)) + 0.08 * Math.sin(t * 1.1); p.nod += 0.03 * Math.sin(t * 2.1);
        const Q = solve({ x, y, z, k: o.k, fa, p }, M.form, t); M.parts.forEach((q) => q.mesh.setMatrixAt(i, Q[q.part])); const shut = (((t / o.blink) % 1) + 1) % 1 < 0.15 / o.blink, m = shut ? 2 : Math.sin(t * 5.2) > 0 ? 1 : 0; M.faces.forEach((q, j) => q.setMatrixAt(i, j === m ? Q.head : nope));
      });
      M.parts.forEach((q) => (q.mesh.instanceMatrix.needsUpdate = true)); M.faces.forEach((q) => (q.instanceMatrix.needsUpdate = true));
    }
  };
  return { root, set };
};
export { ss };
