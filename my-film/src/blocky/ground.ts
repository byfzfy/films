/** How high the floor is at a place of a set, in metres. The sets and the feet use the same numbers. */
import { SETS } from "./names";
export const CURB = -1.3, ROAD = -0.13, STAGE = 5.2;
export const grounds: Record<(typeof SETS)[number], (x: number, y: number) => number> = { classroom: () => 0, street: (_x, y) => (y < CURB && y > -8.3 ? ROAD : 0), arena: (x, y) => (Math.hypot(x, y) < STAGE + 0.4 ? 0 : -0.48) };
/** places for a crowd in each set (sets.ts, spots) */
export const SPOTS: Record<(typeof SETS)[number], string[]> = { classroom: ["desks"], street: ["bench"], arena: ["stands"] };
export const groundOf = (set: string) => grounds[set as keyof typeof grounds] ?? (() => 0);
