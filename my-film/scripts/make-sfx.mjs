// Generates every sound effect from scratch with maths (oscillators, noise, envelopes).
// No samples, no downloads, no third-party audio: 100% original, safe to use on YouTube.
// Run with:  node scripts/make-sfx.mjs   (writes WAV files into public/sfx/)
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const SR = 44100;
const OUT = path.join(path.dirname(fileURLToPath(import.meta.url)), "..", "public", "sfx");
fs.mkdirSync(OUT, { recursive: true });

// Seeded noise so every run produces the exact same files.
let seed = 20240607;
const noise = () => {
  seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
  return (seed / 4294967296) * 2 - 1;
};

const TAU = Math.PI * 2;
const make = (dur, fn) => {
  const n = Math.floor(dur * SR);
  const a = new Float32Array(n);
  for (let i = 0; i < n; i++) a[i] = fn(i / SR, i, dur);
  return a;
};
const lowpass = (arr, cutoff) => {
  const a = 1 - Math.exp((-TAU * cutoff) / SR);
  let y = 0;
  return arr.map((x) => (y += a * (x - y)));
};
const mix = (...arrs) => {
  const n = Math.max(...arrs.map((a) => a.length));
  const out = new Float32Array(n);
  for (const a of arrs) for (let i = 0; i < a.length; i++) out[i] += a[i];
  return out;
};
const fade = (arr, inS, outS) =>
  arr.map((x, i) => {
    const t = i / SR;
    const d = arr.length / SR;
    return x * Math.min(1, t / Math.max(inS, 1e-4)) * Math.min(1, (d - t) / Math.max(outS, 1e-4));
  });

// Sine with a time-varying frequency (phase accumulation keeps it click-free).
const sweep = (dur, freqFn, ampFn) => {
  let phase = 0;
  return make(dur, (t) => {
    phase += (TAU * freqFn(t)) / SR;
    return Math.sin(phase) * ampFn(t);
  });
};

const write = (name, data, peak = 0.85) => {
  let max = 0;
  for (const v of data) max = Math.max(max, Math.abs(v));
  const g = max > 0 ? peak / max : 1;
  const buf = Buffer.alloc(44 + data.length * 2);
  buf.write("RIFF", 0);
  buf.writeUInt32LE(36 + data.length * 2, 4);
  buf.write("WAVEfmt ", 8);
  buf.writeUInt32LE(16, 16);
  buf.writeUInt16LE(1, 20);
  buf.writeUInt16LE(1, 22);
  buf.writeUInt32LE(SR, 24);
  buf.writeUInt32LE(SR * 2, 28);
  buf.writeUInt16LE(2, 32);
  buf.writeUInt16LE(16, 34);
  buf.write("data", 36);
  buf.writeUInt32LE(data.length * 2, 40);
  for (let i = 0; i < data.length; i++) {
    const v = Math.max(-1, Math.min(1, Math.tanh(data[i] * g * 1.1) / Math.tanh(1.1)));
    buf.writeInt16LE(Math.round(v * 32767), 44 + i * 2);
  }
  fs.writeFileSync(path.join(OUT, name), buf);
  console.log("wrote", name, (data.length / SR).toFixed(2) + "s");
};

// 1. Lamp click: tiny mechanical click, then a short electric buzz as the bulb warms up.
write(
  "lamp-click.wav",
  mix(
    make(0.35, (t) => noise() * Math.exp(-t * 400) * 0.9),
    make(0.35, (t) => Math.sin(TAU * 1800 * t) * Math.exp(-t * 90) * 0.5),
    make(0.35, (t) => (Math.sin(TAU * 100 * t) + 0.5 * Math.sin(TAU * 200 * t)) * 0.12 * Math.min(1, t * 20) * Math.exp(-t * 7)),
  ),
);

// 2. Pop: quick rising sine blip. Used for rep counts.
write("pop.wav", sweep(0.25, (t) => 380 + 700 * (1 - Math.exp(-t * 40)), (t) => Math.exp(-t * 26)));

// 3. Thud: low sine drop plus a soft noise slap. Used for landings.
write(
  "thud.wav",
  mix(
    sweep(0.45, (t) => 48 + 100 * Math.exp(-t * 20), (t) => Math.exp(-t * 9)),
    lowpass(make(0.45, (t) => noise() * Math.exp(-t * 35)), 500),
  ),
);

// 4. Ding: soft low bell (inharmonic partials). Used when the DAY counter changes.
write(
  "ding.wav",
  make(2.2, (t) => {
    const f = 330;
    return (
      (Math.sin(TAU * f * t) * 1 + Math.sin(TAU * f * 2.76 * t) * 0.35 + Math.sin(TAU * f * 5.4 * t) * 0.12) *
      Math.exp(-t * 2.6) *
      Math.min(1, t * 400)
    );
  }),
  0.6,
);

// 5. Whoosh: noise through a sweeping filter. Used when the shadow rises.
write(
  "whoosh.wav",
  (() => {
    const dur = 1.0;
    let y = 0;
    return make(dur, (t) => {
      const fc = 150 + 2600 * Math.sin((Math.PI * t) / dur) ** 2;
      const a = 1 - Math.exp((-TAU * fc) / SR);
      y += a * (noise() - y);
      return y * Math.sin((Math.PI * t) / dur) ** 1.5;
    });
  })(),
  0.8,
);

// 6. Shadow drone: low detuned harmonics with a slow wobble. The inner voice.
write(
  "drone.wav",
  fade(
    make(1.8, (t) => {
      let s = 0;
      for (let k = 1; k <= 6; k++) {
        s += Math.sin(TAU * 55 * k * t) / k;
        s += Math.sin(TAU * 55.7 * k * t + 1) / k;
      }
      return s * (0.75 + 0.25 * Math.sin(TAU * 5 * t));
    }),
    0.5,
    0.5,
  ),
  0.7,
);

// 7. Impact: deep boom, noise burst, and a sharp crack. Used for big hits.
write(
  "impact.wav",
  mix(
    sweep(1.4, (t) => 38 + 130 * Math.exp(-t * 16), (t) => Math.exp(-t * 4.5)),
    lowpass(make(1.4, (t) => noise() * Math.exp(-t * 16)), 2500).map((v) => v * 0.7),
    make(1.4, (t) => noise() * Math.exp(-t * 120) * 0.8),
  ),
  0.95,
);

// 8. Type tick: tiny keyboard-style click. One per letter on the title card.
write(
  "tick.wav",
  mix(
    make(0.12, (t) => noise() * Math.exp(-t * 300) * 0.8),
    make(0.12, (t) => Math.sin(TAU * 190 * t) * Math.exp(-t * 60) * 0.7),
  ),
  0.7,
);

// 9. Sting: slow low chord swell. Plays as the title card begins.
write(
  "sting.wav",
  make(3.6, (t) => {
    const env = Math.min(1, t / 0.7) * Math.exp(-Math.max(0, t - 0.7) * 0.85);
    let s = 0;
    for (const f of [55, 82.41, 110, 164.81]) {
      s += Math.sin(TAU * f * t) + 0.6 * Math.sin(TAU * (f + 0.4) * t);
    }
    return s * env;
  }),
  0.6,
);

// ---------- Sounds for the FOCUS film ----------

// 10. Swipe: quick filtered-noise flick (thumb on glass).
write(
  "swipe.wav",
  (() => {
    let y = 0;
    return make(0.2, (t) => {
      const fc = 500 + 3500 * (t / 0.2);
      y += (1 - Math.exp((-TAU * fc) / SR)) * (noise() - y);
      return y * Math.sin((Math.PI * t) / 0.2) ** 1.2;
    });
  })(),
  0.5,
);

// 11. Notification: two bright blips.
write(
  "notif.wav",
  make(0.5, (t) => {
    const blip = (t0, f) => (t >= t0 ? Math.sin(TAU * f * (t - t0)) * Math.exp(-(t - t0) * 22) + 0.3 * Math.sin(TAU * f * 2 * (t - t0)) * Math.exp(-(t - t0) * 30) : 0);
    return blip(0, 880) + blip(0.13, 1320);
  }),
  0.6,
);

// 12. Buzz: phone vibrating on wood.
write(
  "buzz.wav",
  lowpass(
    make(0.5, (t) => {
      const gate = Math.sin(TAU * 26 * t) > -0.2 ? 1 : 0;
      return (Math.sin(TAU * 150 * t) + 0.5 * Math.sin(TAU * 300 * t) + 0.25 * noise()) * gate * Math.min(1, t * 80) * Math.min(1, (0.5 - t) * 40);
    }),
    1200,
  ),
  0.7,
);

// 13. Beep: digital alarm.
write("beep.wav", make(0.16, (t) => (Math.sin(TAU * 1760 * t) + 0.35 * Math.sin(TAU * 5280 * t)) * Math.min(1, t * 400) * Math.min(1, (0.16 - t) * 400)), 0.55);

// 14. Step: soft footstep.
write(
  "step.wav",
  mix(
    sweep(0.16, (t) => 70 + 60 * Math.exp(-t * 40), (t) => Math.exp(-t * 28)),
    lowpass(make(0.16, (t) => noise() * Math.exp(-t * 60)), 700).map((v) => v * 0.7),
  ),
  0.6,
);

// 15. Heartbeat: two low thumps.
write(
  "heartbeat.wav",
  mix(
    sweep(0.7, (t) => 55 + 40 * Math.exp(-t * 30), (t) => Math.exp(-t * 14)),
    sweep(0.7, (t) => 50 + 35 * Math.exp(-Math.max(0, t - 0.2) * 30), (t) => (t >= 0.2 ? 0.8 * Math.exp(-(t - 0.2) * 14) : 0)),
  ),
  0.85,
);

// 16. Slide: wooden drawer sliding.
write(
  "slide.wav",
  mix(
    lowpass(make(0.55, (t) => noise() * Math.sin((Math.PI * t) / 0.55) ** 0.8), 900),
    make(0.55, (t) => Math.sin(TAU * (70 + 20 * t) * t) * 0.25 * Math.sin((Math.PI * t) / 0.55)),
  ),
  0.6,
);

// 17. Lock: two tiny metal clicks.
write(
  "lock.wav",
  make(0.3, (t) => {
    const click = (t0) => (t >= t0 ? (noise() * Math.exp(-(t - t0) * 500) + Math.sin(TAU * 2600 * (t - t0)) * Math.exp(-(t - t0) * 160)) * 0.8 : 0);
    return click(0) + click(0.08);
  }),
  0.65,
);

// 18. Tock: wooden clock tick.
write("tock.wav", mix(make(0.14, (t) => Math.sin(TAU * 720 * t) * Math.exp(-t * 55)), make(0.14, (t) => noise() * Math.exp(-t * 400) * 0.6)), 0.6);

// 19. Shatter: pile of tiny glass-like pings and noise.
write(
  "shatter.wav",
  (() => {
    const dur = 1.1;
    const pings = Array.from({ length: 40 }, () => ({ t0: Math.abs(noise()) * 0.5, f: 2500 + Math.abs(noise()) * 4500, a: 0.2 + Math.abs(noise()) * 0.4 }));
    return make(dur, (t) => {
      let s = noise() * Math.exp(-t * 14) * 0.5;
      for (const p of pings) if (t >= p.t0) s += Math.sin(TAU * p.f * (t - p.t0)) * Math.exp(-(t - p.t0) * 40) * p.a;
      return s;
    });
  })(),
  0.8,
);

// 20. Page: paper turning.
write(
  "page.wav",
  (() => {
    let y = 0;
    return make(0.35, (t) => {
      const fc = 3500 - 2600 * (t / 0.35);
      y += (1 - Math.exp((-TAU * fc) / SR)) * (noise() - y);
      return y * Math.sin((Math.PI * t) / 0.35) ** 2 * (0.7 + 0.3 * Math.sin(TAU * 40 * t));
    });
  })(),
  0.45,
);

// ---------- Sounds for the FAR film ----------

// 21. Glitch: bit-crushed noise that stutters (sample-and-hold) over a jumping square wave. The world breaking.
write(
  "glitch.wav",
  (() => {
    let hold = 0;
    return make(0.55, (t, i) => {
      const every = Math.floor(30 + 90 * Math.abs(Math.sin(t * 23)));
      if (i % every === 0) hold = noise();
      const f = 180 + 1400 * Math.abs(Math.sin(t * 31));
      const sq = Math.sin(TAU * f * t) > 0 ? 1 : -1;
      const gate = Math.sin(TAU * 17 * t) > -0.3 ? 1 : 0;
      return (hold * 0.6 + sq * 0.28) * gate * Math.exp(-t * 4) * Math.min(1, t * 600);
    });
  })(),
  0.7,
);
