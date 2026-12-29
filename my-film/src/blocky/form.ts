/** Body builds: size of the head, width, thickness of the limbs, how bent. Without any drawing, so the plan can use it too. */
const BUILD: Record<string, { head?: number; wide?: number; limb?: number; lean?: number }> = { adult: {}, teen: { head: 1.06 }, kid: { head: 1.22, wide: 0.95 }, small: { head: 1.42 }, big: { head: 0.94, wide: 1.28, limb: 1.25 }, slim: { wide: 0.86, limb: 0.88 }, old: { head: 1.04, wide: 1.05, lean: 0.1 } };
export type Form = { hs: number; wd: number; lb: number; lean: number; shy: number; lgy: number };
export const formOf = (build: string): Form => { const b = BUILD[build] ?? {}, wd = b.wide ?? 1, lb = b.limb ?? 1; return { hs: b.head ?? 1, wd, lb, lean: b.lean ?? 0, shy: 0.235 * wd + 0.15 * lb * 0.52, lgy: Math.max(0.098, 0.098 * wd) }; };
