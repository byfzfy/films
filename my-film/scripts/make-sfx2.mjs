// Second batch of sound effects (fantasy / battle / totem), synthesised from scratch with maths.
// Run with:  node scripts/make-sfx2.mjs   (writes WAV files into public/sfx/)
import {
  SR, TAU, createNoise, make, mix, place, fade, fit, loopify, lowpass, highpass, biquad, svf, delayTaps, reverb, bitcrush,
  sweep, osc, saw, tri, sqr, smooth, createWriter,
} from "./audio-lib.mjs";

const { write } = createWriter("sfx");
const noise = createNoise(20260515);
const r01 = () => (noise() + 1) / 2;
const exp = Math.exp;

// Bell / chime partial stack at frequency f (inharmonic, glassy). decay in 1/s.
const bell = (f, dur, decay = 3, vel = 1, parts = [[1, 1], [2.0, 0.5], [2.76, 0.4], [5.4, 0.16], [8.93, 0.07]]) =>
  make(dur, (t) => {
    let s = 0;
    for (const [r, a] of parts) s += a * Math.sin(TAU * f * r * t) * exp(-t * decay * (0.6 + r * 0.4));
    return s * vel * Math.min(1, t / 0.002);
  });
// Soft pluck (sine + 2nd harmonic)
const pl = (f, dur, decay = 9, vel = 1) =>
  make(dur, (t) => vel * Math.min(1, t / 0.003) * exp(-t * decay) * (Math.sin(TAU * f * t) + 0.3 * Math.sin(TAU * f * 2 * t)));
const noiseBuf = (dur, g = 1) => make(dur, () => noise() * g);

// 1. forge-hum: ancient deep resonant hum (gold + purple), shimmering partials rise slowly.
{
  const D = 4;
  const hum = make(D, (t) => {
    const u = t / D;
    // purple: dark low drone (55 + a slightly detuned minor 3rd above)
    let s = 0;
    for (const [f, g] of [[55, 1], [55.4, 0.8], [110, 0.55], [164.8, 0.3], [65.4, 0.35]]) s += g * Math.sin(TAU * f * t + 0.3 * Math.sin(TAU * 0.6 * t));
    s *= 0.55 * (0.82 + 0.18 * Math.sin(TAU * 0.9 * t));
    // gold: bright major-triad shimmer that rises in level and pitch
    const rise = 1 + 0.06 * u;
    for (const [f, g, tr] of [[440, 1, 5.3], [554.4, 0.8, 6.7], [659.3, 0.75, 4.1], [880, 0.5, 7.9], [1318.5, 0.3, 9.1]]) {
      s += 0.16 * g * u * u * Math.sin(TAU * f * rise * t) * (0.55 + 0.45 * Math.sin(TAU * tr * t));
    }
    return s;
  });
  const air = svf(noiseBuf(D, 0.05), (t) => 900 + 2600 * (t / D), 2, "bp").map((x, i) => x * (i / SR / D) ** 1.5);
  const sig = fade(mix(hum, air), 0.5, 0.9);
  write("forge-hum.wav", sig, { peak: 0.8 });
}

// 2. forge-form: rising charging whine -> metallic crystalline chime burst (weapon materialising).
{
  const D = 3;
  const HIT = 2.2;
  let p1 = 0;
  const whine = make(HIT, (t) => {
    const u = t / HIT;
    const f = 180 * exp(u * Math.log(16)) * (1 + 0.012 * Math.sin(TAU * 11 * t));
    p1 += f / SR;
    return (Math.sin(TAU * p1) + 0.35 * Math.sin(TAU * p1 * 2.0) + 0.15 * saw(p1 * 0.5)) * u ** 2.2 * (t > HIT - 0.03 ? 0 : 1);
  });
  const charge = svf(noiseBuf(HIT, 0.5), (t) => 400 * exp((t / HIT) * Math.log(18)), 2.4, "bp").map((x, i) => x * (i / SR / HIT) ** 2.4 * 0.5);
  const sub = sweep(HIT, (t) => 60 + 40 * (t / HIT), (t) => (t / HIT) ** 2 * 0.35);
  // the burst: crystalline inharmonic bells + metallic clang + short bright noise transient
  const burst = new Float32Array(Math.round(D * SR));
  const crystal = [[1, 1], [2.32, 0.7], [3.87, 0.5], [5.12, 0.4], [7.41, 0.25], [9.6, 0.12]];
  for (const [f, g, d] of [[1320, 1, 0], [1760, 0.8, 0.025], [2349, 0.6, 0.05], [3136, 0.4, 0.08]]) {
    place(burst, bell(f, 1.2, 4.0, g, crystal), HIT + d);
  }
  place(burst, svf(noiseBuf(0.25, 1), 5200, 1.2, "bp").map((x, i) => x * exp(-i / SR * 30)), HIT, 0.6);
  place(burst, sweep(0.4, (t) => 140 - 70 * t, (t) => exp(-t * 9) * 0.7), HIT);
  const sig = mix(whine, charge, sub, burst);
  write("forge-form.wav", fade(fit(sig, D), 0.005, 0.4), { peak: 0.85 });
}

// 3. zap: electric lightning crackle (bright gated noise + fast downward sweeps)
{
  const D = 0.9;
  // gated bright noise (random on/off every ~10 ms)
  let gate = 1;
  const crack = highpass(make(D, (t, i) => {
    if (i % 441 === 0) gate = r01() > 0.45 ? 1 : 0.1;
    return noise() * gate * exp(-t * 4.5);
  }), 1800);
  const sweeps = new Float32Array(Math.round(D * SR));
  for (const [t0, f0, g] of [[0, 5200, 0.9], [0.1, 4200, 0.6], [0.26, 3800, 0.5], [0.45, 3000, 0.35]]) {
    const s = osc(0.07, (t) => f0 * exp(-t * 28) + 220, (t) => exp(-t * 28) * g, (p) => 0.6 * saw(p) + 0.4 * sqr(p));
    place(sweeps, s, t0);
  }
  const buzz = make(D, (t) => (saw(100 * t) * 0.4 + saw(103 * t) * 0.3) * exp(-t * 5) * (t < 0.002 ? 0 : 1));
  const sig = mix(crack, sweeps, lowpass(buzz, 1800).map((x) => x * 0.8));
  write("zap.wav", fade(sig, 0.001, 0.12));
}

// 4. wave: magical energy wave sweeping outward (layered whoosh + airy shimmer chimes)
{
  const D = 1.3;
  const whoosh = svf(noiseBuf(D, 1), (t) => 250 + 3200 * smooth(t / 0.9), 1.3, "bp").map((x, i) => {
    const t = i / SR;
    return x * Math.min(1, t / 0.08) * exp(-Math.max(0, t - 0.25) * 3.5);
  });
  const body = sweep(D, (t) => 200 * exp(-t * 1.2) + 60, (t) => Math.min(1, t / 0.05) * exp(-t * 4) * 0.5);
  const air = highpass(noiseBuf(D, 0.5), 4500).map((x, i) => x * exp(-i / SR * 4) * Math.min(1, i / SR / 0.1));
  const chimes = new Float32Array(Math.round(D * SR));
  [1318.5, 1568, 1975.5, 2637, 3136, 3951].forEach((f, i) => place(chimes, bell(f, 0.7, 6, 0.35 - i * 0.03), 0.08 + i * 0.085));
  const sig = mix(whoosh.map((x) => x * 1.2), body, air.map((x) => x * 0.4), chimes);
  write("wave.wav", fade(sig, 0.003, 0.2));
}

// 5. barrier: protective shield pop-up, bright glassy chord with a quick swell
{
  const D = 1.0;
  const chord = make(D, (t) => {
    const a = Math.min(1, t / 0.04) * exp(-t * 3.8);
    let s = 0;
    for (const [f, g] of [[1046.5, 1], [1318.5, 0.85], [1568, 0.8], [2093, 0.6], [2637, 0.35]]) {
      s += g * (Math.sin(TAU * f * t) + 0.25 * Math.sin(TAU * f * 2.76 * t) * exp(-t * 14));
    }
    return s * a * (0.8 + 0.2 * Math.sin(TAU * 7 * t));
  });
  const up = sweep(0.12, (t) => 350 + 900 * smooth(t / 0.1), (t) => Math.min(1, t / 0.01) * exp(-t * 18) * 0.6);
  const pop = sweep(0.2, (t) => 520 * exp(-t * 14) + 140, (t) => exp(-t * 18) * 0.7);
  const click = highpass(noiseBuf(0.06, 0.8), 5000).map((x, i) => x * exp(-i / SR * 120));
  const sig = mix(chord, up, pop, click);
  write("barrier.wav", fade(sig, 0.002, 0.25));
}

// 6. dash: fast supernatural dash, quick whoosh with a pitch sweep
{
  const D = 0.5;
  const w = svf(noiseBuf(D, 1), (t) => 7000 * exp(-t * 7) + 500, 1.6, "bp").map((x, i) => {
    const t = i / SR;
    return x * Math.min(1, t / 0.012) * exp(-t * 7);
  });
  const tone = sweep(D, (t) => 1900 * exp(-t * 9) + 260, (t) => Math.min(1, t / 0.01) * exp(-t * 9) * 0.45);
  const spark = bell(3520, 0.3, 14, 0.12);
  const sig = mix(w.map((x) => x * 1.1), tone, spark);
  write("dash.wav", fade(sig, 0.002, 0.08));
}

// 7. elytra: wind rushing + soft cloth flutter, loopable-ish
{
  const D = 2.5;
  const XF = 0.2;
  const L = D + XF;
  const wind = svf(noiseBuf(L, 1), (t) => 800 + 450 * Math.sin(TAU * (t / D)) + 200 * Math.sin(TAU * 2 * (t / D)), 1.1, "bp").map(
    (x, i) => x * (0.6 + 0.4 * Math.sin(TAU * (i / SR / D) + 1)),
  );
  const hi = highpass(noiseBuf(L, 0.35), 3200).map((x, i) => x * (0.5 + 0.5 * Math.sin(TAU * 2 * (i / SR / D))));
  // flapping flutter: 14 soft flaps over 2.5 s (5.6 Hz, whole number per loop) as lowpassed noise bursts
  const flut = lowpass(make(L, (t) => noise() * (0.5 + 0.5 * Math.sin(TAU * (14 * t / D) - 1.2)) ** 3), 650);
  const sig = mix(wind.map((x) => x * 0.8), hi, flut.map((x) => x * 1.7));
  write("elytra.wav", fade(loopify(sig, XF), 0.01, 0.01), { peak: 0.75 });
}

// 8. march: heavy marching boots + low war drum on the beats, ~100 BPM (0.6 s per beat)
{
  const D = 3;
  const beat = 0.6;
  const track = new Float32Array(Math.round((D + 0.6) * SR));
  for (let b = 0; b * beat < D; b++) {
    const t0 = b * beat;
    const accent = b % 2 === 0 ? 1 : 0.75;
    // boot: low thud + gritty leather/stone slap + tiny buckle clink
    const boot = mix(
      sweep(0.22, (t) => 62 + 70 * exp(-t * 30), (t) => exp(-t * 16) * 0.9),
      lowpass(noiseBuf(0.18, 1), 900).map((x, i) => x * exp(-i / SR * 42)),
      highpass(noiseBuf(0.05, 0.4), 3000).map((x, i) => x * exp(-i / SR * 110)),
    );
    place(track, boot, t0 + noise() * 0.004, 0.8 * accent);
    // second foot of the pair, slightly lighter, on the off-beat
    place(track, boot, t0 + beat / 2 + noise() * 0.005, 0.38);
    // war drum on every beat (deep, with skin slap), heavier on 1 and 3
    const drum = mix(
      sweep(0.5, (t) => 50 + 70 * exp(-t * 22), (t) => exp(-t * 6.5) * 1.0),
      svf(noiseBuf(0.1, 1), 450, 1.2, "bp").map((x, i) => x * exp(-i / SR * 55) * 0.55),
    );
    place(track, drum, t0, b % 2 === 0 ? 1.0 : 0.65);
  }
  write("march.wav", fade(fit(track, D), 0.002, 0.15));
}

// 9. rumble: low earth rumble with rock grind
{
  const D = 4;
  const low = lowpass(lowpass(noiseBuf(D, 1), 130), 130).map((x, i) => x * 4 * (0.65 + 0.35 * Math.sin(TAU * 1.7 * (i / SR) + 2 * Math.sin(TAU * 0.4 * (i / SR)))));
  const sub = make(D, (t) => Math.sin(TAU * (38 + 4 * Math.sin(TAU * 0.5 * t)) * t) * 0.5);
  const grind = svf(noiseBuf(D, 1), (t) => 260 + 140 * Math.sin(TAU * 0.8 * t), 2.2, "bp").map((x, i) => x * 0.35 * (0.5 + 0.5 * Math.sin(TAU * 3.1 * (i / SR) + 1)));
  const rocks = new Float32Array(Math.round(D * SR));
  for (let k = 0; k < 26; k++) {
    const t0 = r01() * (D - 0.3);
    const f = 300 + r01() * 1200;
    place(rocks, svf(noiseBuf(0.1, 1), f, 3, "bp").map((x, i) => x * exp(-i / SR * (40 + r01() * 30))), t0, 0.25 + 0.4 * r01());
  }
  const env = (t) => Math.min(1, t / 0.5) * Math.min(1, (D - t) / 1.0) * (0.8 + 0.2 * Math.sin(TAU * 0.6 * t));
  const sig = mix(low, sub, grind, rocks).map((x, i) => x * env(i / SR));
  write("rumble.wav", sig, { peak: 0.85 });
}

// 10. portal: eerie swirling portal, detuned wavering tones, whooshing noise, slow rise
{
  const D = 2.5;
  const ph = [0, 0, 0, 0];
  const tones = make(D, (t) => {
    const u = t / D;
    const rise = 1 + 0.5 * u * u;
    let s = 0;
    [[220, 1], [220 * 1.012, 0.9], [329.6 * 0.99, 0.6], [440 * 1.007, 0.35]].forEach(([f, g], j) => {
      const vib = 0.012 * Math.sin(TAU * (3.2 + j * 1.3) * t) + 0.02 * Math.sin(TAU * 0.7 * t + j);
      ph[j] += (f * rise * (1 + vib)) / SR;
      s += g * (Math.sin(TAU * ph[j]) + 0.25 * Math.sin(TAU * ph[j] * 2));
    });
    return s * 0.2 * Math.min(1, t / 0.3) * Math.min(1, (D - t) / 0.5);
  });
  const swirl = svf(noiseBuf(D, 1), (t) => 600 + 500 * Math.sin(TAU * 1.3 * t) + 900 * (t / D), 2.3, "bp").map((x, i) => {
    const t = i / SR;
    return x * 0.6 * (0.4 + 0.6 * (t / D)) * (0.7 + 0.3 * Math.sin(TAU * 2.6 * t)) * Math.min(1, (D - t) / 0.4);
  });
  const shimmer = make(D, (t) => 0.05 * Math.sin(TAU * (1760 + 40 * Math.sin(TAU * 4 * t)) * t) * (t / D) * (0.5 + 0.5 * Math.sin(TAU * 6 * t)) * Math.min(1, (D - t) / 0.4));
  const sig = mix(tones, swirl, shimmer, sweep(D, (t) => 70 + 25 * (t / D), (t) => 0.3 * Math.min(1, t / 0.5) * Math.min(1, (D - t) / 0.5)));
  write("portal.wav", fade(sig, 0.05, 0.1));
}

// 11. crack: sky/glass crack with a sharp transient
{
  const D = 0.5;
  const snap = highpass(noiseBuf(0.03, 1), 2500).map((x, i) => x * exp(-i / SR * 230));
  const zip = osc(0.06, (t) => 7000 * exp(-t * 40) + 600, (t) => exp(-t * 55), (p) => 0.7 * saw(p) + 0.3 * sqr(p));
  const tink = new Float32Array(Math.round(D * SR));
  for (const [f, t0, g, d] of [[2200, 0.0, 0.35, 16], [3100, 0.01, 0.3, 20], [4700, 0.02, 0.2, 25], [5900, 0.04, 0.18, 30]]) {
    place(tink, make(0.3, (t) => Math.sin(TAU * f * t) * exp(-t * d)), t0, g);
  }
  const branches = new Float32Array(Math.round(D * SR));
  for (const t0 of [0.035, 0.075, 0.13]) place(branches, highpass(noiseBuf(0.02, 1), 3500).map((x, i) => x * exp(-i / SR * 280)), t0, 0.5);
  const thump = sweep(0.2, (t) => 130 * exp(-t * 18) + 45, (t) => exp(-t * 20) * 0.7);
  const sig = mix(snap.map((x) => x * 1.2), zip, tink, branches, thump);
  write("crack.wav", sig);
}

// 12. restore: reality-restoring warm rising chime cascade with soft pad
{
  const D = 3;
  const track = new Float32Array(Math.round(D * SR));
  const notes = [392, 493.9, 587.3, 784, 987.8, 1174.7, 1568, 1975.5, 2349.3];
  notes.forEach((f, i) => {
    const t0 = 0.12 + i * 0.19 * (1 - i * 0.025);
    place(track, bell(f, 1.6, 2.6, 0.55, [[1, 1], [2.0, 0.28], [3.0, 0.12], [4.2, 0.05]]), t0);
  });
  // soft warm pad swelling under the cascade (G major add9)
  const padv = make(D, (t) => {
    let s = 0;
    for (const f of [98, 196, 246.9, 293.7, 392, 493.9]) for (const d of [-0.003, 0.003]) s += Math.sin(TAU * f * (1 + d) * t) / 12;
    const a = smooth(t / 1.4) * Math.min(1, (D - t) / 1.0);
    return s * a * 1.4;
  });
  const sparkle = bell(3136, 1.2, 3.5, 0.28);
  place(track, sparkle, 1.9);
  place(track, bell(3951, 1.0, 4, 0.2), 2.05);
  const sig = delayTaps(mix(track, padv), [[0.31, 0.3, 4000], [0.62, 0.15, 3000]]);
  write("restore.wav", fade(fit(sig, D), 0.01, 0.6));
}

// 13. grow: quick cheerful sprouting, rising bubbly plucks
{
  const D = 1.2;
  const track = new Float32Array(Math.round(D * SR));
  [523.3, 587.3, 659.3, 784, 880, 1046.5].forEach((f, i) => {
    const t0 = 0.05 + i * 0.1 - (i > 3 ? 0.02 : 0);
    // bubbly: each note starts slightly low and pops up
    place(track, osc(0.28, (t) => f * (0.8 + 0.2 * (1 - exp(-t * 60))), (t) => Math.min(1, t / 0.003) * exp(-t * 11) * 0.8, (p) => Math.sin(TAU * p) + 0.3 * Math.sin(TAU * p * 2)), t0);
  });
  place(track, sweep(0.2, (t) => 260 + 700 * (t / 0.2), (t) => exp(-t * 9) * 0.35), 0);
  place(track, bell(2093, 0.6, 5, 0.3), 0.62);
  write("grow.wav", fade(track, 0.002, 0.2));
}

// 14. cheer: crowd cheer, bandpassed noise swells + many layered shouty rising blips (soft)
{
  const D = 2.5;
  const swellEnv = (t) => Math.min(1, t / 0.45) ** 1.3 * exp(-Math.max(0, t - 0.7) * 1.5);
  const roar = mix(
    svf(noiseBuf(D, 1), (t) => 650 + 150 * Math.sin(TAU * 0.7 * t), 1.6, "bp"),
    svf(noiseBuf(D, 1), (t) => 1400 + 300 * Math.sin(TAU * 0.9 * t + 1), 1.8, "bp").map((x) => x * 0.6),
    highpass(noiseBuf(D, 0.18), 3500),
  ).map((x, i) => x * swellEnv(i / SR) * 0.9);
  const track = new Float32Array(Math.round(D * SR));
  const vows = [[800, 1200], [500, 1800], [450, 900], [350, 2200]];
  for (let k = 0; k < 28; k++) {
    const t0 = 0.05 + r01() ** 1.3 * 1.5;
    const f0 = 230 + r01() * 280;
    const dur = 0.22 + r01() * 0.3;
    const [f1, f2] = vows[Math.floor(r01() * vows.length)];
    let ph = 0;
    const raw = make(dur, (t) => {
      ph += (f0 * (1 + 0.28 * smooth(t / dur)) * (1 + 0.012 * Math.sin(TAU * 6 * t))) / SR;
      return saw(ph);
    });
    const voice = mix(biquad(raw, "bp", f1, 3.5), biquad(raw, "bp", f2, 4).map((x) => x * 0.6)).map((x, i, a) => {
      const t = i / SR;
      return x * Math.min(1, t / 0.03) * Math.min(1, (dur - t) / 0.1) * 0.5;
    });
    place(track, voice, t0, 0.5 + 0.5 * r01());
  }
  const sig = mix(roar, track.map((x, i) => x * swellEnv(i / SR) * 1.1 + x * 0.3));
  write("cheer.wav", fade(sig, 0.05, 0.6), { peak: 0.7 });
}

// 15. totem-pop: the climactic pop. Bright rising shimmer, a huge soft boom, a cascade of golden bells, a ring-out whoosh.
{
  const D = 3.5;
  const HIT = 0.95;
  const N = Math.round((D + 0.6) * SR);
  const track = new Float32Array(N);
  // (a) rising shimmer: stacked glissando sines + tremolo + airy highs, building to the hit
  const shim = make(HIT, (t) => {
    const u = t / HIT;
    const g = exp(u * Math.log(7)); // 1 -> 7
    let s = 0;
    for (const [f, a, tr] of [[392, 1, 9], [588, 0.8, 11], [784, 0.7, 7], [1176, 0.45, 13]]) {
      s += a * Math.sin(TAU * f * (g - 1) * HIT / Math.log(7) + 0) * (0.6 + 0.4 * Math.sin(TAU * tr * t));
    }
    return s * u ** 2.2 * 0.5 * (t > HIT - 0.035 ? Math.max(0, (HIT - t) / 0.035) : 1);
  });
  const airy = svf(noiseBuf(HIT, 1), (t) => 1200 + 5000 * (t / HIT) ** 1.5, 2.2, "bp").map((x, i) => x * (i / SR / HIT) ** 2.4 * 0.35 * (i / SR > HIT - 0.035 ? 0 : 1));
  place(track, shim, 0);
  place(track, airy, 0);
  // (b) huge soft boom: low sine drop, soft noise swoosh, gentle attack so it is big but not harsh
  const boom = mix(
    sweep(1.8, (t) => 38 + 70 * exp(-t * 7), (t) => Math.min(1, t / 0.012) * exp(-t * 2.6) * 1.0),
    sweep(1.2, (t) => 76 + 90 * exp(-t * 9), (t) => Math.min(1, t / 0.01) * exp(-t * 4) * 0.5),
    lowpass(noiseBuf(0.9, 1), 220).map((x, i) => x * Math.min(1, i / SR / 0.01) * exp(-i / SR * 5) * 1.2),
  );
  place(track, boom, HIT, 0.95);
  // (c) cascade of golden bells: descending G pentatonic from the sparkling top, then a bright rising tail
  const notes = [3136, 2637, 2349, 1975.5, 1568, 1318.5, 1174.7, 987.8, 784, 659.3, 587.3, 493.9, 392];
  const gold = [[1, 1], [2.0, 0.55], [2.76, 0.32], [4.07, 0.14], [5.4, 0.1]];
  notes.forEach((f, i) => place(track, bell(f, 2.2, 1.9, 0.5 * (1 - i * 0.03), gold), HIT + 0.02 + i * 0.075));
  [1568, 1975.5, 2349.3, 3136].forEach((f, i) => place(track, bell(f, 2.0, 2.1, 0.38, gold), HIT + 1.0 + i * 0.12));
  // sustained bright G major chord bloom
  const bloom = make(D - HIT + 0.6, (t) => {
    let s = 0;
    for (const f of [392, 493.9, 587.3, 784, 987.8, 1174.7]) s += Math.sin(TAU * f * t) / 6 + 0.2 * Math.sin(TAU * f * 2 * t) / 6;
    return s * Math.min(1, t / 0.08) * exp(-t * 1.5) * 0.7;
  });
  place(track, bloom, HIT, 1);
  // (d) whooshing ring-out: a band of noise sweeping outward and up
  const ring = svf(noiseBuf(2.2, 1), (t) => 500 + 4500 * smooth(t / 1.6), 1.2, "bp").map((x, i) => x * Math.min(1, i / SR / 0.03) * exp(-i / SR * 2.2));
  place(track, ring, HIT, 0.75);
  place(track, highpass(noiseBuf(0.4, 1), 5000).map((x, i) => x * exp(-i / SR * 11)), HIT, 0.25);
  const sig = reverb(track, 0.22, 1.6, 0.8, 4500);
  write("totem-pop.wav", fade(fit(sig, D), 0.004, 0.9), { peak: 0.9 });
}

// 16. totem-break: glassy breaking apart into sparkles, fading to nothing
{
  const D = 2;
  const track = new Float32Array(Math.round(D * SR));
  place(track, highpass(noiseBuf(0.25, 1), 3000).map((x, i) => x * exp(-i / SR * 30)), 0, 0.55);
  place(track, bell(2093, 0.6, 7, 0.4, [[1, 1], [2.32, 0.6], [3.87, 0.4]]), 0);
  for (let k = 0; k < 46; k++) {
    const t0 = 0.01 + r01() ** 1.8 * 1.7; // dense at first, sparse later
    const f = 2200 + r01() * 5200;
    const d = 18 + r01() * 40;
    const lvl = 0.35 * (1 - t0 / D) ** 1.6 + 0.03;
    place(track, make(0.35, (t) => Math.sin(TAU * f * t) * exp(-t * d) * Math.min(1, t / 0.001)), t0, lvl);
  }
  const sig = delayTaps(track, [[0.12, 0.3, 6000], [0.27, 0.15, 5000]]);
  write("totem-break.wav", fade(fit(sig, D), 0.002, 1.0));
}

// 17. null-pulse: dark pulsing throb of the Totem of NULL, with a glitchy edge
{
  const D = 1.5;
  const pulses = [0, 0.38, 0.75, 1.13];
  const track = new Float32Array(Math.round(D * SR));
  pulses.forEach((t0, k) => {
    const g = k % 2 === 0 ? 1 : 0.7;
    const th = mix(
      sweep(0.34, (t) => 46 + 80 * exp(-t * 22), (t) => Math.min(1, t / 0.01) * exp(-t * 7) * 0.9),
      lowpass(make(0.34, (t) => (saw(48 * t) + saw(50.3 * t)) * exp(-t * 9) * 0.4), 260),
    );
    place(track, th, t0, g);
  });
  // glitchy edge: crushed noise/square stutters
  const glitch = new Float32Array(Math.round(D * SR));
  for (let k = 0; k < 10; k++) {
    const t0 = pulses[k % 4] + 0.01 + r01() * 0.12;
    const f = 90 + r01() * 600;
    const src = make(0.04, (t) => (r01() > 0.5 ? 0.6 : -0.6) * 0.3 + (Math.sin(TAU * f * t) > 0 ? 0.5 : -0.5));
    place(glitch, bitcrush(src, 4 + Math.floor(r01() * 8), 3), t0, 0.28);
    place(glitch, bitcrush(src, 4 + Math.floor(r01() * 8), 3), t0 + 0.045, 0.22);
  }
  const hiss = lowpass(noiseBuf(D, 0.02), 1500).map((x, i) => x * (0.5 + 0.5 * Math.sin(TAU * 2.6 * (i / SR))));
  const sig = mix(track, glitch, hiss);
  write("null-pulse.wav", fade(sig, 0.005, 0.15));
}

// 18. bread: soft friendly handoff, tiny warm double pluck
{
  const D = 0.4;
  const track = new Float32Array(Math.round(D * SR));
  place(track, pl(392, 0.3, 14, 0.8), 0);
  place(track, pl(523.3, 0.3, 12, 0.7), 0.1);
  write("bread.wav", fade(lowpass(track, 3200), 0.002, 0.08), { peak: 0.7 });
}

// 19. clash: two magical energies colliding, noisy sizzle + dissonant beating tones + low boom
{
  const D = 1.4;
  const HIT = 0.22;
  const track = new Float32Array(Math.round(D * SR));
  // approach: two energies sweeping toward each other
  place(track, sweep(HIT, (t) => 220 + 700 * (t / HIT) ** 2, (t) => (t / HIT) * 0.5), 0);
  place(track, sweep(HIT, (t) => 1600 - 900 * (t / HIT) ** 2, (t) => (t / HIT) * 0.45), 0);
  place(track, svf(noiseBuf(HIT, 1), (t) => 600 + 4000 * (t / HIT), 2, "bp").map((x, i) => x * (i / SR / HIT) * 0.5), 0);
  // collision
  const sizzle = highpass(noiseBuf(D - HIT, 1), 2200).map((x, i) => x * exp(-i / SR * 3.2) * (0.6 + 0.4 * (r01() > 0.5 ? 1 : 0.3)));
  const beat = make(D - HIT, (t) => {
    let s = 0;
    for (const [f, g] of [[440, 1], [452, 0.9], [659, 0.6], [679, 0.55], [233, 0.7], [240, 0.6]]) s += g * Math.sin(TAU * f * t);
    return s * 0.16 * exp(-t * 2.6) * Math.min(1, t / 0.004);
  });
  const boom = mix(sweep(0.9, (t) => 130 * exp(-t * 6) + 38, (t) => Math.min(1, t / 0.004) * exp(-t * 4.2) * 1.1), lowpass(noiseBuf(0.5, 1), 500).map((x, i) => x * exp(-i / SR * 12)));
  place(track, sizzle, HIT, 0.5);
  place(track, beat, HIT);
  place(track, boom, HIT);
  place(track, highpass(noiseBuf(0.05, 1), 3000).map((x, i) => x * exp(-i / SR * 90)), HIT, 0.7);
  write("clash.wav", fade(track, 0.002, 0.3));
}

// 20. bubble: a corruption bubble forming around someone, watery low glug + dark swell
{
  const D = 1.0;
  const track = new Float32Array(Math.round(D * SR));
  [[0, 130, 300], [0.15, 110, 260], [0.31, 150, 340], [0.47, 90, 210]].forEach(([t0, f0, f1], k) => {
    place(track, osc(0.2, (t) => f0 + (f1 - f0) * smooth(t / 0.12), (t) => Math.min(1, t / 0.006) * exp(-t * 16) * 0.9, (p) => Math.sin(TAU * p) + 0.25 * Math.sin(TAU * p * 2)), t0, 1 - k * 0.1);
  });
  // dark swell
  const swell = lowpass(make(D, (t) => (saw(55 * t) * 0.6 + saw(55.8 * t) * 0.5 + Math.sin(TAU * 82.4 * t) * 0.4)), 380).map((x, i) => {
    const t = i / SR;
    return x * smooth(t / 0.7) * Math.min(1, (D - t) / 0.3) * 0.7;
  });
  const water = svf(noiseBuf(D, 1), (t) => 300 + 700 * (0.5 + 0.5 * Math.sin(TAU * 7 * t)), 3, "bp").map((x, i) => x * 0.25 * exp(-i / SR * 3) * (0.5 + 0.5 * Math.sin(TAU * 11 * (i / SR))));
  write("bubble.wav", fade(mix(track, swell, water), 0.004, 0.2));
}

// 21. car-pass: a car roaring past left to right of the mic (engine hum with doppler drop + tyre hiss)
{
  const D = 2.2;
  const pass = 1.1; // closest point
  const eng = osc(D, (t) => 70 * (t < pass ? 1.18 : 0.85) * (1 + 0.04 * Math.sin(TAU * 9 * t)), (t) => Math.exp(-Math.abs(t - pass) * 2.4), (p) => 0.6 * saw(p) + 0.4 * sqr(p, 0.3));
  const engF = lowpass(eng, 900);
  const hiss = svf(noiseBuf(D, 1), () => 2400, 0.8, "bp").map((x, i) => x * 0.35 * Math.exp(-Math.abs(i / SR - pass) * 3));
  write("car-pass.wav", fade(mix(engF, hiss), 0.05, 0.3));
}

// 22. screech: tyres skidding (narrow-band noise with a falling squeal)
{
  const D = 1.1;
  const sq = osc(D, (t) => 1900 - 500 * t + 60 * Math.sin(TAU * 31 * t), (t) => Math.min(1, t / 0.03) * Math.min(1, (D - t) / 0.25), (p) => tri(p));
  const n = svf(noiseBuf(D, 1), (t) => 2600 - 600 * t, 6, "bp");
  write("screech.wav", fade(mix(sq.map((x) => x * 0.35), n.map((x) => x * 0.6)), 0.01, 0.2));
}

// 23. horn: two-tone car horn blast
{
  const D = 0.7;
  const h = make(D, (t) => (sqr(400 * t, 0.5) * 0.5 + sqr(500 * t, 0.5) * 0.5) * Math.min(1, t / 0.01) * Math.min(1, (D - t) / 0.05));
  write("horn.wav", lowpass(h, 2200).map((x) => x * 0.6));
}

// 24. birds: dawn chirps (short rising/falling sine whistles scattered over 3 s)
{
  const D = 3;
  const track = new Float32Array(Math.round(D * SR));
  for (let k = 0; k < 14; k++) {
    const t0 = r01() * (D - 0.3);
    const f0 = 2600 + r01() * 1600;
    const up = r01() > 0.5;
    const len = 0.06 + r01() * 0.08;
    place(track, osc(len, (t) => f0 * (up ? 1 + 0.5 * (t / len) : 1.4 - 0.5 * (t / len)), (t) => Math.sin(Math.PI * t / len) * 0.4, (p) => Math.sin(TAU * p)), t0, 0.5 + r01() * 0.5);
  }
  write("birds.wav", reverb(track, 0.25, 1.2));
}
