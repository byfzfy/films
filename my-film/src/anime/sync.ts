// Phonk beat sync: every film reads its own beatmap.json (made by studio/tools/music/analyse.py from the
// licensed track) and cues animation to beats and bars instead of hard-coded frames.
export type BeatMap = { bpm: number; beat_s: number; drop_s?: number; drop_frame?: number; beats_s: number[]; bars_s: number[] };

export const makeSync = (map: BeatMap, fps: number) => {
  const beats = map.beats_s.map((s) => Math.round(s * fps));
  const bars = map.bars_s.map((s) => Math.round(s * fps));
  const lastBefore = (arr: number[], f: number) => {
    let r = -1;
    for (const b of arr) if (b <= f) r = b;
    return r;
  };
  return {
    beats,
    bars,
    drop: map.drop_frame ?? Math.round((map.drop_s ?? 0) * fps),
    beatFrame: (i: number) => beats[Math.max(0, Math.min(beats.length - 1, i))],
    barFrame: (i: number) => bars[Math.max(0, Math.min(bars.length - 1, i))],
    /** 1 on the beat, decaying to 0 over `len` frames: drives flashes, scale pops, shake. */
    beatPulse: (f: number, len = 6) => {
      const b = lastBefore(beats, f);
      return b < 0 || f - b >= len ? 0 : 1 - (f - b) / len;
    },
    barPulse: (f: number, len = 10) => {
      const b = lastBefore(bars, f);
      return b < 0 || f - b >= len ? 0 : 1 - (f - b) / len;
    },
    /** Snap any frame to the nearest beat (for cuts and hits). */
    snap: (f: number) => beats.reduce((a, b) => (Math.abs(b - f) < Math.abs(a - f) ? b : a), beats[0] ?? 0),
    beatIndex: (f: number) => Math.max(0, beats.filter((b) => b <= f).length - 1),
  };
};
