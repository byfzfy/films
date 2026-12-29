import { delayRender, continueRender } from "remotion";
import { useEffect, useState } from "react";

/**
 * Deterministic Rapier: simulate ONCE with a fixed step from frame 0, store every body pose per frame.
 * Each Remotion render tab re-runs the same bake (same seed, same dt) so frames match across workers.
 */
export type Bodyspec = { id: string; kind: "ball" | "box"; size: [number, number, number]; pos: [number, number, number]; vel?: [number, number, number]; fixed?: boolean; restitution?: number; friction?: number };
export type Baked = Record<string, { p: [number, number, number]; q: [number, number, number, number] }[]>;
export const bakePhysics = async (specs: Bodyspec[], frames: number, fps: number, gravity = -9.81): Promise<Baked> => {
  const R = (await import("@dimforge/rapier3d-compat")).default;
  await R.init();
  const world = new R.World({ x: 0, y: gravity, z: 0 });
  world.timestep = 1 / fps;
  const handles: Record<string, import("@dimforge/rapier3d-compat").RigidBody> = {};
  for (const s of specs) {
    const body = world.createRigidBody((s.fixed ? R.RigidBodyDesc.fixed() : R.RigidBodyDesc.dynamic()).setTranslation(...s.pos).setLinvel(...(s.vel ?? [0, 0, 0])));
    const col = s.kind === "ball" ? R.ColliderDesc.ball(s.size[0]) : R.ColliderDesc.cuboid(s.size[0] / 2, s.size[1] / 2, s.size[2] / 2);
    world.createCollider(col.setRestitution(s.restitution ?? 0.2).setFriction(s.friction ?? 0.8), body);
    handles[s.id] = body;
  }
  const out: Baked = Object.fromEntries(specs.map((s) => [s.id, []]));
  for (let f = 0; f < frames; f++) {
    for (const s of specs) { const b = handles[s.id]; const t = b.translation(), r = b.rotation(); out[s.id].push({ p: [t.x, t.y, t.z], q: [r.x, r.y, r.z, r.w] }); }
    world.step();
  }
  world.free();
  return out;
};
let cache = new Map<string, Baked>();
export const useBakedPhysics = (key: string, specs: Bodyspec[], frames: number, fps: number) => {
  const [data, setData] = useState<Baked | null>(cache.get(key) ?? null);
  useEffect(() => {
    if (data) return;
    const h = delayRender("rapier bake " + key);
    bakePhysics(specs, frames, fps).then((b) => { cache.set(key, b); setData(b); continueRender(h); }, (e) => { console.error(e); continueRender(h); });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [key]);
  return data;
};
