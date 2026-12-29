// Original "friendship theme" + battle and corruption beds, all synthesised from scratch (additive sines, envelopes, noise).
// Run with:  node scripts/make-music.mjs   (writes public/music/*.wav and public/music/durations.json)
import {
  SR, TAU, createNoise, make, mix, place, fit, fade, svf, biquad, lowpass, feedbackDelay, reverb, bitcrush, sliceSec,
  midi, smooth, createWriter,
} from "./audio-lib.mjs";

const { write, writeDurations } = createWriter("music");
const noise = createNoise(777001);
const r01 = () => (noise() + 1) / 2;

// ---------------------------------------------------------------- instruments
// Music box: bright sine partials with fast decays plus a tiny metallic tine. `sag` slowly detunes it downwards.
const musicBox = (f, ring = 2.6, vel = 1, sag = 0) =>
  make(ring, (t) => {
    const ph = f * (t - (sag * t * t) / 2);
    const a = Math.min(1, t / 0.002) * vel;
    const decayScale = 440 / Math.max(f, 200); // lower notes ring a bit longer
    const k = Math.min(1.4, Math.max(0.6, decayScale)) ;
    return (
      a * (Math.sin(TAU * ph) * Math.exp(-t * 2.8 * k) +
        0.32 * Math.sin(TAU * ph * 2) * Math.exp(-t * 5.5 * k) +
        0.12 * Math.sin(TAU * ph * 3) * Math.exp(-t * 8 * k) +
        0.09 * Math.sin(TAU * ph * 5.93) * Math.exp(-t * 24) +
        0.05 * Math.sin(TAU * ph * 8.11) * Math.exp(-t * 45))
    );
  });
// Soft pluck: triangle-ish additive, mellow.
const pluck = (f, ring = 1.6, vel = 1) =>
  make(ring, (t) => {
    const a = Math.min(1, t / 0.006) * vel * Math.exp(-t * 3.6);
    return a * (Math.sin(TAU * f * t) + 0.22 * Math.sin(TAU * f * 2 * t) * Math.exp(-t * 3) + 0.07 * Math.sin(TAU * f * 3 * t));
  });
// Warm pad: three slightly detuned voices with slow chorus, slow attack / release.
const pad = (f, dur, atk = 0.9, rel = 1.4, vel = 1, bright = 1) => {
  const total = dur + rel;
  return make(total, (t) => {
    const a = Math.min(1, t / atk) ** 1.5 * (t < dur ? 1 : Math.max(0, 1 - (t - dur) / rel) ** 1.5);
    let s = 0;
    for (const d of [-0.0035, 0, 0.0038]) {
      const lfo = 0.0009 * Math.sin(TAU * (0.23 + d * 40) * t);
      const ff = f * (1 + d + lfo);
      s += Math.sin(TAU * ff * t) + 0.3 * bright * Math.sin(TAU * ff * 2 * t + 0.4) + 0.1 * bright * Math.sin(TAU * ff * 3 * t);
    }
    return (s / 3) * a * vel;
  });
};
// Soft round bass.
const bass = (f, dur, vel = 1) =>
  make(dur + 0.3, (t) => {
    const a = Math.min(1, t / 0.012) * (t < dur ? 1 : Math.max(0, 1 - (t - dur) / 0.3)) * Math.exp(-t * 0.55);
    return vel * a * (Math.sin(TAU * f * t) + 0.28 * Math.sin(TAU * f * 2 * t) * Math.exp(-t * 2));
  });

// ---------------------------------------------------------------- the theme (G major, 4/4)
// [startBeat, midiNote, lengthBeats]
const MOTIF_A = [[0, 71, 1], [1, 74, 1], [2, 76, 1.5], [3.5, 74, 0.5], [4, 71, 1], [5, 69, 1], [6, 67, 2]];
const MOTIF_B = [[8, 69, 1], [9, 71, 1], [10, 74, 1.5], [11.5, 76, 0.5], [12, 79, 2], [14, 76, 1], [15, 74, 1]];
const THEME = [...MOTIF_A, ...MOTIF_B]; // 4 bars, ends on D (half cadence, wants to go home)
const shiftNotes = (notes, beats, semis = 0) => notes.map(([b, m, l]) => [b + beats, m + semis, l]);
const toMinor = (notes) => notes.map(([b, m, l]) => [b, m % 12 === 11 || m % 12 === 4 ? m - 1 : m, l]);

// chords: bass (root) + pad voicing (midi)
const CH = {
  G: { bass: 43, pad: [55, 59, 62] },
  Gadd9: { bass: 43, pad: [55, 59, 62, 69] },
  Cmaj9: { bass: 48, pad: [52, 55, 59, 62] },
  Am7: { bass: 45, pad: [52, 55, 60, 64] },
  D: { bass: 50, pad: [54, 57, 62] },
  Gm: { bass: 43, pad: [55, 58, 62] },
  Cm: { bass: 48, pad: [51, 55, 60] },
  Eb: { bass: 39, pad: [55, 58, 63] },
  // rich spread voicings for the swell
  Gr: { bass: 43, pad: [50, 55, 59, 62, 66, 71] },
  Cr: { bass: 48, pad: [55, 59, 62, 64, 67, 71] },
  Amr: { bass: 45, pad: [52, 55, 60, 64, 67, 71] },
  Dr: { bass: 50, pad: [54, 57, 62, 66, 69, 74] },
};

const linearBt = (bpm) => (b) => (b * 60) / bpm;
// Beat -> seconds with a ritardando from `fromBeat` (tempo bpm0 -> bpm1 over `len` beats).
const ritBt = (bpm0, fromBeat, bpm1, len) => {
  const step = 0.005;
  const table = [0];
  let b = fromBeat;
  let t = (fromBeat * 60) / bpm0;
  const pts = [[fromBeat, t]];
  while (b < fromBeat + len + 4) {
    const u = Math.min(1, (b - fromBeat) / len);
    const bpm = bpm0 + (bpm1 - bpm0) * u * u;
    t += (60 / bpm) * step;
    b += step;
    pts.push([b, t]);
  }
  return (beat) => {
    if (beat <= fromBeat) return (beat * 60) / bpm0;
    const i = Math.min(pts.length - 2, Math.round((beat - fromBeat) / step));
    const [b0, t0] = pts[i];
    return t0 + (beat - b0) * (60 / bpm1 + 0) * 0 + (pts[i + 1][1] - t0) * ((beat - b0) / step);
  };
};

const playMel = (track, notes, bt, inst, extra = {}) => {
  for (const [b, m, l] of notes) {
    const t0 = bt(b) + (extra.humanize ? noise() * extra.humanize : 0);
    place(track, inst(midi(m), bt(b + l) - bt(b), m), t0, extra.vel ?? 1);
  }
};
const playChords = (padTrack, bassTrack, plan, bt, o = {}) => {
  for (const [beat, len, name, flags = {}] of plan) {
    const ch = CH[name];
    const t0 = bt(beat);
    const dur = bt(beat + len) - t0;
    if (!flags.noPad) for (const m of ch.pad) place(padTrack, pad(midi(m), dur, o.atk ?? 0.9, o.rel ?? 1.4, (o.padVel ?? 1) * (flags.vel ?? 1), o.bright ?? 1), t0);
    if (!flags.noBass) {
      // soft bass on beat 1 and (optionally) beat 3
      place(bassTrack, bass(midi(ch.bass), Math.min(dur, bt(beat + 2) - t0), o.bassVel ?? 1), t0);
      if (o.bassBeat3 && len >= 4) place(bassTrack, bass(midi(ch.bass), bt(beat + 4) - bt(beat + 2), (o.bassVel ?? 1) * 0.7), bt(beat + 2));
    }
  }
};
const finish = (name, sig, seconds, fadeOutS, peak = 0.8) => {
  let out = fit(sig, seconds);
  out = fade(out, 0.02, fadeOutS);
  return write(name, out, { peak, trim: 0, edge: 0.003 });
};
const rampGain = (arr, fn) => arr.map((x, i) => x * fn(i / SR));

// ================================================================ theme-warm (16 s)
{
  const BPM = 90;
  const bt = linearBt(BPM);
  const N = Math.round(22 * SR);
  const mel = new Float32Array(N);
  const padT = new Float32Array(N);
  const bassT = new Float32Array(N);
  // 6 bars: theme (4 bars) then motif A again, resolving home.
  const melody = [...THEME, ...shiftNotes(MOTIF_A, 16)];
  playMel(mel, melody, bt, (f) => musicBox(f, 2.8, 0.9), { humanize: 0.006 });
  // a very quiet soft pluck doubling the high notes for warmth
  playMel(mel, shiftNotes(MOTIF_A, 16), bt, (f) => pluck(f * 0.5, 1.8, 0.35));
  playChords(padT, bassT, [
    [4, 4, "Cmaj9", { vel: 0.7, noBass: true }],
    [8, 4, "Am7", { vel: 0.8 }],
    [12, 4, "D", { vel: 0.8 }],
    [16, 4, "G", { vel: 0.9 }],
    [20, 4, "Gadd9", { vel: 1.0 }],
  ], bt, { padVel: 0.42, bassVel: 0.5, atk: 1.0, rel: 1.8 });
  place(padT, pad(midi(55), 3.5, 1.1, 1.8, 0.2), 0); // gentle first chord
  place(padT, pad(midi(62), 3.5, 1.1, 1.8, 0.14), 0);
  let sig = mix(mel, padT, bassT);
  sig = feedbackDelay(sig, (60 / BPM) * 0.75, 0.3, 0.22, 2.0, 3200);
  sig = reverb(sig, 0.22, 2.5);
  finish("theme-warm.wav", sig, 16, 2.2);
}

// ================================================================ theme-swell (18 s)
{
  const BPM = 90;
  const bt = linearBt(BPM);
  const N = Math.round(24 * SR);
  const mel = new Float32Array(N);
  const padT = new Float32Array(N);
  const bassT = new Float32Array(N);
  // melody one octave higher; bars 1-4 theme, bar 5 motif A (first half, doubled), bar 6 rising arpeggio run, then big final chord
  const up = (notes) => notes.map(([b, m, l]) => [b, m + 12, l]);
  playMel(mel, up(THEME), bt, (f) => musicBox(f, 2.8, 0.85));
  playMel(mel, up(THEME), bt, (f) => pluck(f, 1.8, 0.5)); // fuller: pluck layered on the box
  const a2 = shiftNotes(MOTIF_A, 16).filter((n) => n[0] < 20);
  playMel(mel, up(a2), bt, (f) => musicBox(f, 2.8, 1.0));
  playMel(mel, a2, bt, (f) => pluck(f, 2.0, 0.55)); // octave doubling an octave below
  playMel(mel, up(a2), bt, (f) => pluck(f, 2.0, 0.5));
  // bar 6: rising run G4 A4 B4 D5 E5 G5 B5 D6 (eighth notes)
  const run = [67, 69, 71, 74, 76, 79, 83, 86];
  run.forEach((m, i) => {
    const b = 20 + i * 0.5;
    const v = 0.7 + 0.04 * i;
    place(mel, musicBox(midi(m + 12), 2.2, v), bt(b));
    place(mel, pluck(midi(m + 12), 1.4, v * 0.6), bt(b));
  });
  // final bloom at beat 24 (16 s)
  const tF = bt(24);
  place(mel, musicBox(midi(91), 3.0, 1.0), tF);
  place(mel, musicBox(midi(86), 3.0, 0.8), tF + 0.04);
  place(mel, musicBox(midi(83), 3.0, 0.7), tF + 0.08);
  place(mel, pluck(midi(79), 3.0, 0.7), tF);
  playChords(padT, bassT, [
    [0, 4, "Gr"], [4, 4, "Cr"], [8, 4, "Amr"], [12, 4, "Dr"], [16, 4, "Gr"], [20, 4, "Dr"], [24, 3, "Gr", { vel: 1.3 }],
  ], bt, { padVel: 0.5, bassVel: 0.9, atk: 0.7, rel: 1.6, bassBeat3: true, bright: 1.3 });
  place(bassT, bass(midi(31), 3, 1.1), tF);
  // soft riser under bar 6: a rising sine + airy noise, very quiet, growing
  const riser = make(bt(24) - bt(20), (t, i, d) => {
    const u = t / d;
    return Math.sin(TAU * 180 * (Math.exp(u * Math.log(10)) - 1) / Math.log(10) * d) * u * u * 0.07;
  });
  place(mel, riser, bt(20));
  const air = svf(make(bt(24) - bt(20), (t, i, d) => noise() * (t / d) ** 2.2 * 0.06), (t) => 1500 + 4500 * (t / (bt(24) - bt(20))), 2, "bp");
  place(mel, air, bt(20));
  let sig = mix(mel, padT, bassT);
  // growing louder: 0.4 -> 1.0 over the first 16 s
  sig = rampGain(sig, (t) => 0.42 + 0.58 * smooth(t / 16.5));
  sig = feedbackDelay(sig, (60 / BPM) * 0.75, 0.32, 0.25, 2.0, 3400);
  sig = reverb(sig, 0.28, 2.8);
  finish("theme-swell.wav", sig, 18, 0.8);
}

// ================================================================ theme-end (40 s)
{
  const BPM = 90;
  // beats 0-32: steady 90 bpm (two passes of the theme); beats 32-40: ritardando (motif A slowing); then a long chord.
  const bt = ritBt(BPM, 32, 54, 8);
  const N = Math.round(46 * SR);
  const mel = new Float32Array(N);
  const padT = new Float32Array(N);
  const bassT = new Float32Array(N);
  // pass 1 (gentle, music box only), pass 2 (adds soft pluck echo an octave up), then slowing motif A
  playMel(mel, THEME, bt, (f) => musicBox(f, 2.8, 0.85), { humanize: 0.007 });
  playMel(mel, shiftNotes(THEME, 16), bt, (f) => musicBox(f, 2.8, 0.9), { humanize: 0.007 });
  playMel(mel, shiftNotes(THEME, 16).filter((n) => n[0] % 4 === 0 || n[1] > 75), bt, (f) => pluck(f * 2, 1.4, 0.22));
  playMel(mel, shiftNotes(MOTIF_A, 32), bt, (f) => musicBox(f, 3.8, 0.95), {});
  // final resting note (G4) rings very long
  place(mel, musicBox(midi(67), 6, 0.55, 0.0), bt(38) + 0.1);
  const plan = [
    [4, 4, "Cmaj9", { vel: 0.7, noBass: true }], [8, 4, "Am7", { vel: 0.8 }], [12, 4, "D", { vel: 0.8 }],
    [16, 4, "G", { vel: 0.9 }], [20, 4, "Cmaj9"], [24, 4, "Am7"], [28, 4, "D"],
    [32, 4, "G", { vel: 1.0 }], [36, 4, "Cmaj9", { vel: 1.0 }],
  ];
  playChords(padT, bassT, plan, bt, { padVel: 0.42, bassVel: 0.5, atk: 1.0, rel: 1.8 });
  place(padT, pad(midi(55), 3.5, 1.1, 1.8, 0.2), 0);
  place(padT, pad(midi(62), 3.5, 1.1, 1.8, 0.14), 0);
  // the long warm final chord: Gadd9 with a deep root, from beat 40 for ~12 s
  const tL = bt(40);
  const holdDur = 40 - tL;
  [43, 50, 55, 59, 62, 69, 74].forEach((m, i) => {
    place(padT, pad(midi(m), holdDur - 3, 2.2, 5.5, 0.34 * (m < 50 ? 1.1 : 1), 0.8), tL - 0.6 + i * 0.12);
  });
  place(bassT, bass(midi(31), 9, 0.7), tL);
  place(bassT, bass(midi(43), 6, 0.45), tL);
  // sparse, soft twinkles over the final chord (seeded)
  const twinkle = [79, 86, 83, 91, 74, 83, 79];
  twinkle.forEach((m, i) => place(mel, musicBox(midi(m), 3.5, 0.28 - i * 0.02), tL + 1.5 + i * 1.55 + noise() * 0.1));
  let sig = mix(mel, padT, bassT);
  sig = feedbackDelay(sig, (60 / 90) * 0.75, 0.3, 0.24, 2.5, 3000);
  sig = reverb(sig, 0.28, 3.0);
  finish("theme-end.wav", sig, 40, 6.5);
}

// ================================================================ theme-minor (10 s)
{
  const BPM = 64;
  const bt = linearBt(BPM);
  const N = Math.round(14 * SR);
  const mel = new Float32Array(N);
  const padT = new Float32Array(N);
  const bassT = new Float32Array(N);
  // motif A slowed, in G minor; the music box slowly detunes (sagging) like a winding-down mechanism
  const notes = toMinor(MOTIF_A);
  notes.forEach(([b, m, l], i) => {
    const sag = 0.0035 + 0.0012 * i;
    place(mel, musicBox(midi(m), 3.4, 0.75 - i * 0.02, sag), bt(b) + 0.2);
  });
  place(mel, pluck(midi(55), 6, 0.25), bt(6) + 0.2); // thin low G under the last note
  playChords(padT, bassT, [[0, 4, "Gm", { vel: 0.5, noBass: true }], [4, 4, "Cm", { vel: 0.55, noBass: true }]], bt, { padVel: 0.3, atk: 1.6, rel: 2.2, bright: 0.5 });
  place(padT, pad(midi(55), 5.2, 1.4, 2.4, 0.22, 0.4), bt(8) - 1);
  place(padT, pad(midi(58), 5.2, 1.4, 2.4, 0.16, 0.4), bt(8) - 1);
  place(bassT, bass(midi(31), 4, 0.4), bt(4));
  let sig = mix(mel, padT, bassT);
  sig = feedbackDelay(sig, (60 / BPM) * 1.5, 0.35, 0.28, 2.5, 2500);
  sig = reverb(sig, 0.32, 3.0, 0.86, 2800);
  finish("theme-minor.wav", sig, 10, 2.4, 0.75);
}

// ================================================================ battle (24 s)
{
  const BPM = 140;
  const step16 = 60 / BPM / 4;
  const D = 24;
  const N = Math.round(D * SR);
  const pulse = new Float32Array(N);
  // low pulsing bass ~55 Hz: 16th notes, accented pattern; after 20 s the pulse doubles (32nds) = tension
  const pat = [1, 0.4, 0.6, 0.4, 0.85, 0.4, 0.6, 0.45, 1, 0.4, 0.6, 0.4, 0.85, 0.5, 0.7, 0.55];
  let t = 0;
  let k = 0;
  while (t < D) {
    const fast = t > 19.5;
    const stp = fast ? step16 / 2 : step16;
    const a = (fast ? 0.7 + 0.3 * ((t - 19.5) / 4.5) : pat[k % 16]) * (0.75 + 0.25 * (t / D));
    const len = 0.16;
    let ph = 0;
    const b = make(len, (tt) => {
      ph += (55 * (1 + 1.4 * Math.exp(-tt * 45))) / SR;
      const s = Math.sin(TAU * ph) + 0.35 * Math.sin(TAU * ph * 2);
      return Math.tanh(s * 1.4) * Math.min(1, tt / 0.003) * Math.exp(-tt * (fast ? 26 : 17));
    });
    place(pulse, b, t, a);
    t += stp;
    k++;
  }
  // tense detuned drone: A1 pair detuned + tritone, filtered with a slow wobbling cutoff, swelling toward the end
  const droneRaw = make(D, (tt) => {
    let s = 0;
    for (const [f, g] of [[55, 1], [55.45, 0.9], [54.6, 0.7], [77.78, 0.55], [78.4, 0.4], [110.7, 0.3]]) {
      // saw via a few harmonics
      for (let h = 1; h <= 6; h++) s += (g / h) * Math.sin(TAU * f * h * tt + h * 0.7);
    }
    return s * 0.12;
  });
  const drone = svf(droneRaw, (tt) => 260 + 170 * Math.sin(TAU * tt / 6.5) + 120 * (tt / D), 1.6, "lp").map(
    (x, i) => x * (0.7 + 0.3 * Math.sin(TAU * (i / SR) * 0.5)) * (0.8 + 0.5 * (i / SR / D) ** 2),
  );
  // high tense whine: a semitone-apart pair (beating) with slow tremolo
  const whine = make(D, (tt) => {
    const a = 0.018 * (0.5 + 0.5 * Math.sin(TAU * tt * 0.37)) * (0.5 + tt / D);
    return a * (Math.sin(TAU * 880 * tt) + Math.sin(TAU * 932.3 * tt));
  });
  // metallic taps: inharmonic pings on off-beats (seeded pattern)
  const taps = new Float32Array(N);
  for (let s = 0; s < D / step16; s++) {
    if (s % 4 === 2 && r01() > 0.3) {
      const f = r01() > 0.5 ? 1180 : 1670;
      const ping = make(0.28, (tt) =>
        (Math.sin(TAU * f * tt) + 0.6 * Math.sin(TAU * f * 2.76 * tt) * Math.exp(-tt * 20) + 0.35 * Math.sin(TAU * f * 5.4 * tt) * Math.exp(-tt * 40)) *
        Math.exp(-tt * 22) * Math.min(1, tt / 0.001));
      place(taps, ping, s * step16 + (noise() * 0.004), 0.1 + 0.05 * r01());
    }
    if (s % 8 === 7) place(taps, make(0.03, (tt) => noise() * Math.exp(-tt * 150)), s * step16, 0.06);
  }
  // riser (last 6 s): filtered noise sweeping up + a rising tone
  const RS = 18;
  const rl = D - RS;
  const riser = svf(make(rl, (tt) => noise() * (tt / rl) ** 2 * 0.5), (tt) => 300 * Math.exp((tt / rl) * Math.log(24)), 3.2, "bp");
  // rising tone via phase accumulation
  let rph = 0;
  const tone = make(rl, (tt) => {
    const u = tt / rl;
    rph += (110 * Math.exp(u * Math.log(16))) / SR;
    return (Math.sin(TAU * rph) + 0.4 * Math.sin(TAU * rph * 2.01)) * u * u * 0.13;
  });
  const riserAll = new Float32Array(N);
  place(riserAll, riser, RS, 0.9);
  place(riserAll, tone, RS, 1);
  let sig = mix(pulse.map((x) => x * 1.0), drone, whine, taps, riserAll);
  sig = reverb(sig, 0.12, 1.2, 0.7, 2500);
  finish("battle.wav", sig, D, 0.02, 0.8);
}

// ================================================================ corrupt (20 s)
{
  const D = 20;
  const N = Math.round(D * SR);
  // dissonant low cluster: semitone/tritone neighbours that slowly glide against each other
  const voices = [
    { f: 55.0, rate: 0.071, depth: 0.5, g: 1.0, trend: 0 },
    { f: 58.27, rate: 0.053, depth: 0.7, g: 0.9, trend: -0.5 },
    { f: 65.41, rate: 0.043, depth: 0.6, g: 0.7, trend: 0.8 },
    { f: 77.78, rate: 0.037, depth: 0.9, g: 0.6, trend: -0.6 },
    { f: 82.41, rate: 0.061, depth: 0.5, g: 0.45, trend: 0.4 },
    { f: 116.5, rate: 0.083, depth: 0.8, g: 0.3, trend: 0.7 },
  ];
  const phs = voices.map(() => 0);
  const cluster = make(D, (t) => {
    let s = 0;
    voices.forEach((v, j) => {
      const semi = v.depth * Math.sin(TAU * v.rate * t + j) + (v.trend * t) / D * 1.5;
      const f = v.f * 2 ** (semi / 12);
      phs[j] += f / SR;
      for (let h = 1; h <= 5; h++) s += (v.g / h) * Math.sin(TAU * phs[j] * h);
    });
    return s * 0.12 * (0.75 + 0.25 * Math.sin(TAU * t * 0.11));
  });
  const bed = svf(cluster, (t) => 330 + 220 * Math.sin(TAU * t / 8) + 150 * (t / D), 1.4, "lp");
  // faint high dissonant whine (a minor 2nd apart) + a thin hiss
  const whine = make(D, (t) => 0.012 * (Math.sin(TAU * 1480 * t + 3 * Math.sin(TAU * 0.3 * t)) + Math.sin(TAU * 1568 * t)) * (0.4 + 0.6 * (t / D)));
  const hiss = lowpass(make(D, () => noise() * 0.01), 3000);
  let base = mix(bed, whine, hiss);
  // glitch stutters: grab a slice of the sound, repeat it a few times, bit-crush it, duck the bed under it
  const duck = new Float32Array(N).fill(1);
  const glitch = new Float32Array(N);
  let at = 1.0 + r01() * 0.6;
  while (at < D - 1.2) {
    const L = 0.035 + r01() * 0.09;
    const reps = 4 + Math.floor(r01() * 6);
    const src = sliceSec(base, at - 0.3, at - 0.3 + L).map((x) => Math.tanh(x * 14)); // drive for harmonics
    const hold = 6 + Math.floor(r01() * 16);
    const bits = 3 + Math.floor(r01() * 3);
    const crushed = bitcrush(src, hold, bits);
    const gateRep = r01() > 0.5 ? 1 : 0.5;
    for (let r = 0; r < reps; r++) place(glitch, crushed, at + r * L * (r01() > 0.8 ? 1.5 : 1), 0.5 * gateRep * (1 - r * 0.04));
    // duck
    const d0 = Math.round(at * SR);
    const d1 = Math.min(N, d0 + Math.round(reps * L * 1.1 * SR));
    for (let i = d0; i < d1; i++) duck[i] = 0.35;
    // data blips: little stepped square tones
    if (r01() > 0.45) {
      const steps = 3 + Math.floor(r01() * 4);
      for (let s = 0; s < steps; s++) {
        const f = 260 + r01() * 1900;
        const blip = bitcrush(make(0.03, (t) => (Math.sin(TAU * f * t) > 0 ? 1 : -1) * 0.5 * Math.exp(-t * 20)), 3, 4);
        place(glitch, blip, at + reps * L + s * 0.032, 0.16);
      }
    }
    at += 0.9 + r01() * 1.9;
  }
  const out = mix(base.map((x, i) => x * duck[i]), glitch);
  const sig = reverb(out, 0.1, 1.2, 0.7, 2200);
  finish("corrupt.wav", sig, D, 1.2, 0.8);
}

writeDurations();
