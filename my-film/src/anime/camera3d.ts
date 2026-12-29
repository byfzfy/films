// 3D background integration: a Blender camera exported per frame (camera.json: camera-to-world matrix + lens)
// projects world points to screen, so 2D characters and VFX stand on the 3D set with correct position and scale.
export type V3 = [number, number, number];
export type CamFrame = { matrix: number[][]; lens: number; sensor_h: number };
export type CamData = { res: [number, number]; frames: CamFrame[] };

export const makeCamera = (cam: CamData) => {
  const [W, H] = cam.res;
  const n = cam.frames.length;
  return {
    W,
    H,
    /** screen x/y (px), depth (m), and px-per-metre at that depth (use it to size a character standing there) */
    project: (f: number, p: V3) => {
      const c = cam.frames[Math.min(n - 1, Math.max(0, Math.floor(f)))];
      const m = c.matrix;
      const d = [p[0] - m[0][3], p[1] - m[1][3], p[2] - m[2][3]];
      const xc = m[0][0] * d[0] + m[1][0] * d[1] + m[2][0] * d[2];
      const yc = m[0][1] * d[0] + m[1][1] * d[1] + m[2][1] * d[2];
      const zc = m[0][2] * d[0] + m[1][2] * d[1] + m[2][2] * d[2];
      const k = (c.lens / (c.sensor_h / 2)) * (H / 2);
      const depth = Math.max(-zc, 0.1);
      return { x: W / 2 + (xc / depth) * k, y: H / 2 - (yc / depth) * k, depth, pxPerM: k / depth, visible: -zc > 0.1 };
    },
  };
};

/** 2D camera on top of the plate (push-in, drift, shake), keyframed in frames. */
export type CamKey = { at: number; zoom: number; x: number; y: number };
export const cam2d = (keys: CamKey[], f: number) => {
  let a = keys[0];
  let b = keys[keys.length - 1];
  for (let i = 0; i < keys.length - 1; i++) if (f >= keys[i].at && f <= keys[i + 1].at) { a = keys[i]; b = keys[i + 1]; }
  const t = b.at === a.at ? 1 : Math.min(1, Math.max(0, (f - a.at) / (b.at - a.at)));
  const e = t * t * (3 - 2 * t);
  return { zoom: a.zoom + (b.zoom - a.zoom) * e, x: a.x + (b.x - a.x) * e, y: a.y + (b.y - a.y) * e };
};
