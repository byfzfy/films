// Synthesised speech blips (retro pixel-game "Animal Crossing / Undertale" style). 100% maths, seeded noise.
// Run with:  node scripts/make-voice.mjs   (writes public/voice/*.wav and public/voice/durations.json)
import {
  SR, TAU, createNoise, strSeed, place, biquad, lowpass, delayTaps, bitcrush, tri, saw, sqr, createWriter,
} from "./audio-lib.mjs";

const { write, writeDurations } = createWriter(process.env.VOICE_DRY ? "voice-dry" : "voice");

// ---------- text -> syllables ----------
const VOWEL_FORMANTS = { a: [800, 1200], e: [500, 1800], i: [350, 2400], o: [500, 900], u: [350, 700] };
const FUNCTION_WORDS = new Set(["the", "is", "a", "it", "to", "of", "my", "was", "what", "that", "i", "me", "you", "in", "and"]);

const syllabify = (word) => {
  const w = word.toLowerCase().replace(/[^a-z]/g, "");
  if (!w) return [];
  const start = /^y[aeiou]/.test(w) ? 1 : 0; // leading y acts as a consonant (you, yours)
  const groups = [...w.slice(start).matchAll(/[aeiouy]+/g)].map((m) => ({ s: m[0], end: m.index + start + m[0].length }));
  if (groups.length > 1) {
    const last = groups[groups.length - 1];
    const prev = w[w.length - 2 - 0];
    if (last.s === "e" && last.end === w.length && !/[l]/.test(prev)) groups.pop(); // silent final e
    else if (last.s === "e" && last.end === w.length - 1 && w.endsWith("ed") && !/[td]/.test(w[last.end - 2])) groups.pop(); // -ed
  }
  if (groups.length === 0) return ["u"];
  return groups.map((g) => {
    const v = [...g.s].find((c) => "aeiou".includes(c));
    return v ?? "i";
  });
};

// ---------- voice definitions ----------
// osc(phaseCycles, t) -> sample.  taps: [[delay, gain, lowpass]]
const VOICES = {
  eggchan: {
    base: 520, varSemi: 2.4, blip: 0.066, gapSyl: 0.008, gapWord: 0.04, formantScale: 1.35, lp: 5200,
    osc: (p) => 0.55 * tri(p) + 0.32 * sqr(p, 0.25), formantMix: 1.4, vib: 0,
  },
  wemmbu: {
    base: 300, varSemi: 2.0, blip: 0.084, gapSyl: 0.012, gapWord: 0.055, formantScale: 1.0, lp: 1900,
    osc: (p) => 0.6 * sqr(p, 0.5) + 0.4 * tri(p), formantMix: 1.1, vib: 0.006,
  },
  halastair: {
    base: 105, varSemi: 1.6, blip: 0.16, gapSyl: 0.025, gapWord: 0.14, formantScale: 0.62, lp: 750,
    osc: (p) => 0.8 * saw(p) + 0.2 * tri(p), formantMix: 1.9, vib: 0.004,
    taps: [[0.27, 0.3, 1000], [0.53, 0.2, 800], [0.83, 0.12, 650], [1.15, 0.07, 550]],
  },
  clown: {
    base: 150, varSemi: 3.0, blip: 0.088, gapSyl: 0.015, gapWord: 0.07, formantScale: 0.85, lp: 2600,
    osc: (p) => 0.55 * saw(p) + 0.45 * sqr(p, 0.35), formantMix: 1.2, vib: 0.012, grit: 0.28,
    post: (arr) => bitcrush(arr, 5, 6),
  },
  narrator: {
    base: 185, varSemi: 1.7, blip: 0.082, gapSyl: 0.012, gapWord: 0.058, formantScale: 0.88, lp: 2300,
    osc: (p) => 0.5 * tri(p) + 0.35 * sqr(p, 0.5) + 0.15 * saw(p), formantMix: 1.3, vib: 0.006,
    taps: [[0.18, 0.16, 1800], [0.36, 0.09, 1400]],
  },
  echo: {
    base: 70, varSemi: 1.4, blip: 0.15, gapSyl: 0.03, gapWord: 0.16, formantScale: 0.55, lp: 600,
    // sub-octave body + detuned octave-up copy + slow tremolo = doubled / menacing
    osc: (p) => 0.7 * saw(p) + 0.45 * saw(p * 2.03) + 0.35 * tri(p * 0.5), formantMix: 1.6, vib: 0.01, trem: 2.6,
    taps: [[0.25, 0.32, 800], [0.5, 0.2, 650], [0.78, 0.12, 550]],
  },
};

// ---------- the speech engine ----------
const GAPS = { ",": 0.17, "...": 0.34, ".": 0.42, "?": 0.3, "!": 0.3 };

export const speak = (text, vp, opts = {}) => {
  const {
    id = text, speed = 1, pitch = 1, rise = 0, wobble = 0, taps = null, extraLp = 0, dur: durMul = 1, breath = 0,
    lastStretch = 1.5, excite = 0,
  } = opts;
  const noise = createNoise(strSeed(id));
  const r01 = () => (noise() + 1) / 2;

  // tokens -> syllables with prosody info
  const tokens = text.split(/\s+/).filter(Boolean);
  const sylls = [];
  tokens.forEach((tok, wi) => {
    const punct = tok.match(/(\.\.\.|[.,?!]+)$/)?.[0] ?? "";
    const kind = punct.includes("...") ? "..." : punct.slice(-1);
    const vowels = syllabify(tok);
    const bare = tok.toLowerCase().replace(/[^a-z]/g, "");
    vowels.forEach((v, si) => {
      sylls.push({
        v, wi, si, nSyl: vowels.length, kind: si === vowels.length - 1 ? kind : "",
        stress: vowels.length > 1 ? (si === 0 ? 1.6 : 0) : FUNCTION_WORDS.has(bare) ? -1 : 0.3,
      });
    });
  });
  // sentence ranges (end on . ? !)
  let sStart = 0;
  sylls.forEach((s, i) => {
    if (s.kind === "." || s.kind === "?" || s.kind === "!" || i === sylls.length - 1) {
      const n = i - sStart + 1;
      for (let k = sStart; k <= i; k++) {
        sylls[k].u = n > 1 ? (k - sStart) / (n - 1) : 0.5;
        sylls[k].sentEnd = s.kind || ".";
        sylls[k].sentFromEnd = i - k;
      }
      sStart = i + 1;
    }
  });

  // timeline
  const total = sylls.length;
  let t = 0.02;
  const events = [];
  sylls.forEach((s, i) => {
    const g = total > 1 ? i / (total - 1) : 0.5; // global position through the line
    let semis = (noise() * vp.varSemi) + s.stress * 1.2;
    let mult = 1 + 0.07 * (0.5 - s.u) * 2 * 0.9; // declination inside the sentence
    let glide = 1;
    const end = s.sentEnd;
    if (end === "?") {
      if (s.sentFromEnd === 1) { mult *= 1.06; glide = 1.08; }
      if (s.sentFromEnd === 0) { mult *= 1.16; glide = 1.4; }
    } else if (end === "!") {
      mult *= 1.1 + excite;
      if (s.sentFromEnd === 0) glide = 0.9;
    } else {
      if (s.sentFromEnd === 0) { mult *= 0.93; glide = 0.86; }
    }
    if (s.kind === "...") glide *= 0.97;
    const f = vp.base * pitch * 2 ** (semis / 12) * mult * (1 + rise * g);
    let d = (vp.blip * durMul) / speed;
    if (s.sentFromEnd === 0) d *= lastStretch; // phrase-final lengthening
    if (s.stress > 1) d *= 1.1;
    const amp = s.stress > 1 ? 1 : s.stress < 0 ? 0.72 : 0.88;
    events.push({ t, d, f, glide, v: s.v, amp, g });
    t += d;
    const lastInWord = s.si === s.nSyl - 1;
    t += (lastInWord ? vp.gapWord : vp.gapSyl) / speed;
    if (s.kind && GAPS[s.kind]) t += (GAPS[s.kind] * (vp.gapWord / 0.07 > 1.5 ? 1.3 : 1)) / speed;
  });
  const tail = 1.6;
  const out = new Float32Array(Math.round((t + tail) * SR));

  // render blips
  for (const e of events) {
    const n = Math.round(e.d * SR);
    const raw = new Float32Array(n);
    let ph = 0;
    for (let i = 0; i < n; i++) {
      const tl = i / SR;
      const tg = e.t + tl;
      const u = tl / e.d;
      let fr = e.f * (1 + (e.glide - 1) * u);
      if (vp.vib) fr *= 1 + vp.vib * Math.sin(TAU * 5.5 * tg);
      if (wobble) fr *= 1 + wobble * (Math.sin(TAU * 11 * tg) * 0.6 + jitter(noise, tg));
      ph += fr / SR;
      let s = vp.osc(ph, tg);
      if (vp.trem) s *= 1 - 0.35 * (0.5 + 0.5 * Math.sin(TAU * vp.trem * tg));
      raw[i] = s;
    }
    // vowel formant bumps (parallel resonators)
    const [f1, f2] = VOWEL_FORMANTS[e.v].map((x) => x * vp.formantScale);
    const b1 = biquad(raw, "bp", f1, 4);
    const b2 = biquad(raw, "bp", f2, 5);
    const lpd = biquad(raw, "lp", vp.lp, 0.8);
    const blip = new Float32Array(n);
    const atk = Math.round(0.005 * SR);
    const rel = Math.round(Math.min(0.016, e.d * 0.3) * SR);
    for (let i = 0; i < n; i++) {
      let s = lpd[i] * 0.55 + (b1[i] * 1.0 + b2[i] * 0.6) * vp.formantMix * 0.5;
      if (vp.grit) s += noise() * vp.grit * 0.5;
      if (breath) s += noise() * breath * (i / n);
      const u = i / n;
      let a = Math.min(1, i / atk) * (0.62 + 0.38 * Math.exp(-u * 3.5));
      if (n - 1 - i < rel) a *= (n - 1 - i) / rel;
      blip[i] = s * a * e.amp;
    }
    place(out, blip, e.t);
  }

  let res = biquad(out, "hp", 40, 0.7); // remove DC from asymmetric pulse waves
  if (vp.post) res = vp.post(res);
  if (extraLp) res = lowpass(res, extraLp);
  const allTaps = process.env.VOICE_DRY ? null : (taps ?? vp.taps);
  if (allTaps) res = delayTaps(res, allTaps);
  return res;
};

// smoothed random jitter (changes every ~25 ms)
const jitterState = new Map();
function jitter(noise, tg) {
  const k = Math.floor(tg / 0.025);
  const key = noise;
  let st = jitterState.get(key);
  if (!st) jitterState.set(key, (st = { k: -1, v: 0, prev: 0 }));
  if (k !== st.k) { st.prev = st.v; st.v = noise(); st.k = k; }
  return st.v * 0.5 + st.prev * 0.5;
}

// ---------- the 15 lines ----------
const LINES = [
  ["e-here", "eggchan", "Here. Take it.", { speed: 0.95 }],
  ["w-stayed", "wemmbu", "When everyone turned against me, you stayed.", {
    speed: 0.85, taps: [[0.21, 0.28, 2200], [0.43, 0.15, 1800]], extraLp: 4200,
  }],
  ["h-forge1", "halastair", "The Forge can become anything you want.", { speed: 1.6 }],
  ["h-desire", "halastair", "What is it that you truly desire?", { speed: 1.6 }],
  ["w-need", "wemmbu", "I need power to protect what's left.", { rise: 0.32, speed: 1.0, excite: 0.04 }],
  ["h-warning", "halastair", "Power is shaped by purpose. Never forget yours.", { speed: 1.6 }],
  ["c-who", "clown", "Who... is that?", { speed: 0.9 }],
  ["echo-cant", "echo", "You can't save them.", { speed: 0.95 }],
  ["e-wemmbu", "eggchan", "Wemmbu!", { pitch: 1.22, speed: 0.68, excite: 0.12, lastStretch: 1.7 }],
  ["w-nothim", "wemmbu", "Not him.", { pitch: 0.94, speed: 0.72, wobble: 0.035, breath: 0.12, lastStretch: 1.8 }],
  ["h-forge2", "halastair", "The Forge can become anything you want.", {
    extraLp: 520, speed: 1.4,
    taps: [[0.2, 0.55, 700], [0.41, 0.45, 600], [0.64, 0.36, 520], [0.9, 0.28, 450], [1.18, 0.2, 400], [1.5, 0.12, 380], [0.06, 0.3, 800]],
  }],
  ["e-go", "eggchan", "Go! I've got the bridge!", { pitch: 1.1, speed: 1.2, excite: 0.06 }],
  ["e-bread", "eggchan", "Bread?", { speed: 0.85, lastStretch: 3.4 }],
  ["w-became", "wemmbu", "I became powerful enough to save the Overworld.", { speed: 0.8, pitch: 0.96 }],
  ["w-reason", "wemmbu", "But Eggchan was my reason to save it.", { speed: 0.8 }],
];

// ---------- FAR: narrator + Echo ----------
LINES.push(
  ["far-n-0", "narrator", "March, two thousand eleven.", { speed: 0.9 }],
  ["far-n-1", "narrator", "One direction. No turning.", { speed: 0.95 }],
  ["far-n-2", "narrator", "One year. Still walking.", { speed: 0.95 }],
  ["far-n-3", "narrator", "One thousand days. No finish line.", { speed: 1.0 }],
  ["far-n-4", "narrator", "Strangers gave. He kept walking.", { speed: 1.0 }],
  ["far-n-5", "narrator", "One more block.", { speed: 0.85, lastStretch: 1.9 }],
  ["far-n-6", "narrator", "Ten years gone.", { speed: 0.8, lastStretch: 1.9 }],
  ["far-n-7", "narrator", "The world starts to break.", { speed: 0.9 }],
  ["far-n-8", "narrator", "The Far Lands.", { speed: 0.75, lastStretch: 2.0 }],
  ["far-n-9", "narrator", "March two thousand eleven, to October fourth, two thousand twenty five.", { speed: 1.25 }],
  ["far-n-10", "narrator", "Fourteen and a half years.", { speed: 0.95 }],
  ["far-n-11", "narrator", "Guinness world record.", { speed: 0.95 }],
  ["far-n-12", "narrator", "Raised for charity.", { speed: 0.9 }],
  ["far-n-13", "narrator", "True story. Kurt J Mac.", { speed: 1.0 }],
  ["far-e-turn", "echo", "Turn back.", { speed: 0.9 }],
  ["far-e-nobody", "echo", "Nobody is watching.", { speed: 0.9 }],
);

for (const [id, voice, text, opts] of LINES) {
  const data = speak(text, VOICES[voice], { id, ...opts });
  write(`${id}.wav`, data, { peak: 0.85, trim: 0.01, edge: 0.003 });
}
writeDurations();
