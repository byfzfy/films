// CHARACTER PACK FORMAT (v1): character artwork lives ONLY in public/characters/<id>/, described by character.json.
// Animation, environments, VFX and music never reference artwork files directly: they ask a pack for poses and
// expressions by name. Swapping a pack (e.g. art from an external artist) changes the look and nothing else.
//
// Art files: PNG (transparent), WebP or SVG, all drawn on ONE shared canvas (e.g. 1200x2400) so layers line up
// exactly as exported from Clip Studio Paint / Photoshop / Krita ("export layers to files", full canvas, no trim).
import { useEffect, useState } from "react";
import { continueRender, delayRender, staticFile } from "remotion";

export type Vec = [number, number];

/** Procedural motion applied to a layer around its pivot (hair, cloth, breathing). */
export type Channel = {
  rot?: number; // rotation amplitude, degrees
  sy?: number; // vertical scale amplitude (breathing), e.g. 0.01
  dx?: number; // horizontal drift amplitude, px
  freq?: number; // cycles per second (default 0.5)
  phase?: number; // radians
  drag?: number; // degrees of lag per px/frame of character movement (secondary motion)
};

export type Layer = {
  id: string;
  parent?: string; // transforms inherit from the parent layer (e.g. hair_front -> head -> neck -> torso)
  pivot?: Vec; // rotation/scale centre in canvas px
  src?: string; // single image
  variants?: Record<string, string>; // swappable drawings: eyes open/half/closed, mouth shapes, hands...
  frames?: string[]; // frame-by-frame drawings, chosen by the active pose's clock
  fps?: number; // drawing rate for `frames` (12 = animating on twos at 24 fps)
  loop?: boolean;
  channels?: Channel[];
  look?: Vec; // max offset in px for eye-look (pupils/iris layers)
  maskBy?: string; // id of a layer whose drawing clips this one (iris clipped by eye whites)
  hidden?: boolean; // used only as a mask
};

export type LayerXf = { rot?: number; x?: number; y?: number; sx?: number; sy?: number; variant?: string; hide?: boolean };

/** A pose is either a cut-out (puppet) pose = transforms per layer, or a full frame-by-frame sequence. */
export type Pose = {
  layers?: Record<string, LayerXf>;
  sequence?: { frames: string[]; fps: number; loop?: boolean }; // full-body drawn frames replace the puppet
  blend?: number; // frames to ease in from the previous pose (default 6)
};

export type Pack = {
  format: "anime-pack/1";
  id: string;
  name: string;
  status: "pipeline-test" | "proposal" | "approved";
  credit: { artist: string; licence: string; source?: string };
  canvas: Vec;
  anchor: Vec; // ground point (between the feet) in canvas px
  layers: Layer[]; // draw order: back to front
  expressions: Record<string, Record<string, string>>; // expression -> { layerId: variant }
  blink?: { layers: string[]; open: string; half: string; closed: string; every?: number }; // layers swap together
  poses: Record<string, Pose>;
};

export const packUrl = (id: string, file: string) => staticFile(`characters/${id}/${file}`);

/** Loads public/characters/<id>/character.json (render waits until it is ready). */
export const usePack = (id: string): Pack | null => {
  const [pack, setPack] = useState<Pack | null>(null);
  const [handle] = useState(() => delayRender(`character pack ${id}`));
  useEffect(() => {
    fetch(packUrl(id, "character.json"))
      .then((r) => r.json())
      .then(async (p: Pack) => {
        // decode every drawing up front so SVG <image> layers are ready on the first rendered frame
        const files = new Set<string>();
        for (const l of p.layers) {
          if (l.src) files.add(l.src);
          Object.values(l.variants ?? {}).forEach((v) => files.add(v));
          (l.frames ?? []).forEach((v) => files.add(v));
        }
        Object.values(p.poses).forEach((po) => po.sequence?.frames.forEach((v) => files.add(v)));
        await Promise.all([...files].map((file) => {
          const img = new Image();
          img.src = packUrl(id, file);
          return img.decode().catch(() => {
            throw new Error(`Character pack "${id}": missing or unreadable art file ${file}`);
          });
        }));
        setPack(p);
        continueRender(handle);
      })
      .catch((e) => {
        throw new Error(`Cannot load character pack "${id}": ${e}`);
      });
  }, [id, handle]);
  return pack;
};
