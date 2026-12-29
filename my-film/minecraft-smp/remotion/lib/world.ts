import { mulberry32, noise1 } from "../../../src/three/rng";
import type { BlockKind } from "./textures";

/** A voxel world as a sparse map "x,y,z" -> kind. Builders are pure and deterministic (seeded). */
export class World {
  m = new Map<string, BlockKind>();
  set(x: number, y: number, z: number, k: BlockKind | null) {
    const key = `${x},${y},${z}`;
    if (k === null) this.m.delete(key);
    else this.m.set(key, k);
    return this;
  }
  get(x: number, y: number, z: number) { return this.m.get(`${x},${y},${z}`); }
  /** Filled box, inclusive corners. */
  box(x0: number, y0: number, z0: number, x1: number, y1: number, z1: number, k: BlockKind | null) {
    for (let x = Math.min(x0, x1); x <= Math.max(x0, x1); x++)
      for (let y = Math.min(y0, y1); y <= Math.max(y0, y1); y++)
        for (let z = Math.min(z0, z1); z <= Math.max(z0, z1); z++) this.set(x, y, z, k);
    return this;
  }
  /** Hollow room: walls, floor and optional ceiling. */
  room(x0: number, y0: number, z0: number, x1: number, y1: number, z1: number, wall: BlockKind, floor: BlockKind = wall, ceiling: BlockKind | null = wall) {
    this.box(x0, y0, z0, x1, y1, z1, wall);
    this.box(x0 + 1, y0 + 1, z0 + 1, x1 - 1, y1 - (ceiling ? 1 : 0), z1 - 1, null);
    this.box(x0, y0, z0, x1, y0, z1, floor);
    if (!ceiling) this.box(x0, y1, z0, x1, y1, z1, null);
    return this;
  }
  /** Replace a share of one kind with another, seeded (breaks the "wallpaper" look). */
  sprinkle(from: BlockKind, to: BlockKind, share: number, seed = 3) {
    const r = mulberry32(seed);
    for (const [k, v] of this.m) if (v === from && r() < share) this.m.set(k, to);
    return this;
  }
  /** Heightmap terrain from 2-octave value noise. */
  terrain(x0: number, z0: number, x1: number, z1: number, base: number, amp: number, seed = 7, top: BlockKind = "grass", fill: BlockKind = "dirt", deep: BlockKind = "stone", snowLine = 999) {
    for (let x = x0; x <= x1; x++)
      for (let z = z0; z <= z1; z++) {
        const n = noise1(x * 0.07 + noise1(z * 0.05, seed) * 3, seed + 1) * 0.6 + noise1(z * 0.09 + x * 0.02, seed + 2) * 0.4;
        const h = Math.round(base + n * amp);
        for (let y = base - 3; y <= h; y++) this.set(x, y, z, y === h ? (h >= snowLine ? "snow" : top) : y > h - 3 ? fill : deep);
      }
    return this;
  }
  /** Walk-surface height at (x, z): top of the highest solid block + 1 (search downward from yMax). */
  top(x: number, z: number, yMax = 40, yMin = -40) {
    for (let y = yMax; y >= yMin; y--) { const k = this.get(Math.floor(x), y, Math.floor(z)); if (k && k !== "water") return y + 1; }
    return 0;
  }
  /** Blocks with at least one open face (hidden blocks are skipped at render). */
  visible(): { x: number; y: number; z: number; k: BlockKind }[] {
    const out: { x: number; y: number; z: number; k: BlockKind }[] = [];
    const solid = (x: number, y: number, z: number) => {
      const k = this.get(x, y, z);
      return k !== undefined && k !== "bars" && k !== "glass" && k !== "leaves" && k !== "water" && k !== "lava";
    };
    for (const [key, k] of this.m) {
      const [x, y, z] = key.split(",").map(Number);
      if (solid(x + 1, y, z) && solid(x - 1, y, z) && solid(x, y + 1, z) && solid(x, y - 1, z) && solid(x, y, z + 1) && solid(x, y, z - 1)) continue;
      out.push({ x, y, z, k });
    }
    return out;
  }
}
