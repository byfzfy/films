// Generates the PIPELINE TEST MODEL character pack (public/characters/test-a/): layered SVG drawings on one
// shared 1000x2000 canvas + character.json. It is NOT a cast member: it exists to prove and tune the pipeline
// (layers, rig, expressions, blinks, eye-look, frame-by-frame cloth, pose library) until approved artwork arrives.
// Run: node scripts/make-test-pack.mjs
import fs from "node:fs";
import path from "node:path";

const OUT = path.join("public", "characters", "test-a");
fs.mkdirSync(OUT, { recursive: true });
const CW = 1000, CH = 2000;
const INK = "#2b2233";
const C = {
  skin: "#fbe3d5", skinS: "#eab7a6", skinD: "#d4968a", blush: "#f2958f", rim: "#fff4ea",
  hair: "#4e5a74", hairS: "#323a50", hairD: "#232838", hairH: "#a8b8d6",
  jacket: "#2d3348", jacketS: "#1d2131", jacketH: "#4b5572",
  shirt: "#eef0f6", shirtS: "#c3c8da",
  pants: "#3b3b46", pantsS: "#27272f",
  shoe: "#e9e7ee", shoeS: "#b9b6c6", sole: "#53505e",
  scarf: "#d9a441", scarfS: "#a8762a", scarfH: "#f3d27e",
  iris: "#3f6d9e", irisD: "#1d3150", irisL: "#9fd2f2",
};
const f1 = (n) => n.toFixed(1);
const P = (p) => `${f1(p[0])} ${f1(p[1])}`;
const add = (a, b, k = 1) => [a[0] + b[0] * k, a[1] + b[1] * k];
const lerp = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t];

const files = {};
const write = (name, body, defs = "") => {
  files[name] = true;
  fs.writeFileSync(path.join(OUT, name),
    `<svg xmlns="http://www.w3.org/2000/svg" width="${CW}" height="${CH}" viewBox="0 0 ${CW} ${CH}">` +
    `<defs>${defs}</defs><g stroke-linejoin="round" stroke-linecap="round">${body}</g></svg>`);
};
let uid = 0;
const id = (s) => `${s}${uid++}`;

// tapered capsule from a to b (widths wa, wb), with a bulge on one side (muscle / cloth volume)
const capsule = (a, b, wa, wb, bulge = 0) => {
  const dx = b[0] - a[0], dy = b[1] - a[1];
  const L = Math.hypot(dx, dy);
  const n = [-dy / L, dx / L];
  const m = lerp(a, b, 0.45);
  const wm = (wa + wb) / 2;
  const p1 = add(a, n, wa), p2 = add(b, n, wb), p3 = add(b, n, -wb), p4 = add(a, n, -wa);
  const c1 = add(m, n, wm + bulge), c2 = add(m, n, -(wm + bulge * 0.4));
  return `M ${P(p1)} Q ${P(c1)} ${P(p2)} A ${f1(wb)} ${f1(wb)} 0 0 1 ${P(p3)} Q ${P(c2)} ${P(p4)} A ${f1(wa)} ${f1(wa)} 0 0 1 ${P(p1)} Z`;
};
// cel-shaded limb: base fill, hard shadow on the side away from the top-left light, rim highlight strip, ink outline
const limb = (a, b, wa, wb, fill, shadow, rim, bulge = 0, extra = "") => {
  const d = capsule(a, b, wa, wb, bulge);
  const k = id("lc");
  const dx = b[0] - a[0], dy = b[1] - a[1];
  const L = Math.hypot(dx, dy);
  const n = [-dy / L, dx / L];
  const side = n[0] + n[1] > 0 ? 1 : -1; // shadow toward bottom-right
  const sh = capsule(add(a, n, side * wa * 0.75), add(b, n, side * wb * 0.75), wa * 0.8, wb * 0.8, bulge * 0.6);
  const hl = capsule(add(a, n, -side * wa * 0.62), add(b, n, -side * wb * 0.62), wa * 0.16, wb * 0.12, 0);
  return {
    defs: `<clipPath id="${k}"><path d="${d}"/></clipPath>`,
    body: `<path d="${d}" fill="${fill}"/><g clip-path="url(#${k})"><path d="${sh}" fill="${shadow}"/><path d="${hl}" fill="${rim}" opacity="0.55"/>${extra}</g>` +
      `<path d="${d}" fill="none" stroke="${INK}" stroke-width="6"/>`,
  };
};
const join = (...parts) => ({ defs: parts.map((p) => p.defs).join(""), body: parts.map((p) => p.body).join("") });

// ---------------------------------------------------------------- skeleton (canvas px)
const S = {
  neck: [500, 462], shL: [398, 512], shR: [596, 510],
  elL: [372, 720], elR: [626, 716], wrL: [366, 900], wrR: [636, 894],
  hip: [500, 960], hipL: [452, 972], hipR: [552, 970],
  knL: [436, 1360], knR: [566, 1356], anL: [430, 1770], anR: [578, 1766],
};

// ---------------------------------------------------------------- LEGS (back = screen-right, front = screen-left)
const legUpper = (hip, kn, front) => limb(hip, kn, 58, 44, front ? C.pants : C.pantsS, C.pantsS, C.jacketH, 10,
  `<path d="M ${P(lerp(hip, kn, 0.55))} q 20 26 4 60" fill="none" stroke="${INK}" stroke-width="3" opacity="0.6"/>`);
const legLower = (kn, an, front) => {
  const knee = `<circle cx="${f1(kn[0])}" cy="${f1(kn[1])}" r="41" fill="${front ? C.pants : C.pantsS}"/>`;
  const shin = limb(kn, an, 46, 32, front ? C.pants : C.pantsS, C.pantsS, C.jacketH, 6,
    `<path d="M ${P(add(an, [-40, -90]))} q 40 14 80 0" fill="none" stroke="${INK}" stroke-width="3" opacity="0.6"/>`);
  // sneaker drawn in the lower-leg layer so the foot follows the shin
  const t = an[0] - 78, by = an[1] + 168;
  const shoe = `<path d="M ${f1(an[0] - 46)} ${f1(an[1] + 30)} C ${f1(an[0] - 60)} ${f1(by - 70)}, ${f1(t)} ${f1(by - 60)}, ${f1(t - 6)} ${f1(by - 14)} L ${f1(t)} ${f1(by)} L ${f1(an[0] + 52)} ${f1(by)} C ${f1(an[0] + 60)} ${f1(by - 50)}, ${f1(an[0] + 52)} ${f1(an[1] + 40)}, ${f1(an[0] + 40)} ${f1(an[1] + 24)} Z" fill="${C.shoe}" stroke="${INK}" stroke-width="6"/>` +
    `<path d="M ${f1(t)} ${f1(by - 18)} L ${f1(an[0] + 54)} ${f1(by - 18)} L ${f1(an[0] + 52)} ${f1(by)} L ${f1(t)} ${f1(by)} Z" fill="${C.sole}" stroke="${INK}" stroke-width="4"/>` +
    `<path d="M ${f1(an[0] + 10)} ${f1(an[1] + 50)} C ${f1(an[0] + 40)} ${f1(by - 60)}, ${f1(an[0] + 50)} ${f1(by - 40)}, ${f1(an[0] + 50)} ${f1(by - 20)} L ${f1(an[0] + 20)} ${f1(by - 22)} Z" fill="${C.shoeS}"/>` +
    `<path d="M ${f1(an[0] - 30)} ${f1(an[1] + 60)} l 34 -8 M ${f1(an[0] - 34)} ${f1(an[1] + 84)} l 36 -8" stroke="${INK}" stroke-width="3"/>`;
  return { defs: shin.defs, body: knee + shin.body + shoe };
};
{
  const a = legUpper(S.hipR, S.knR, false); write("leg_back_upper.svg", a.body, a.defs);
  const b = legLower(S.knR, S.anR, false); write("leg_back_lower.svg", b.body, b.defs);
  const c = legUpper(S.hipL, S.knL, true); write("leg_front_upper.svg", c.body, c.defs);
  const d = legLower(S.knL, S.anL, true); write("leg_front_lower.svg", d.body, d.defs);
}

// ---------------------------------------------------------------- ARMS (jacket sleeves) + HANDS
const sleeveFolds = (a, b) => [0.35, 0.6, 0.82].map((t, i) => {
  const p = lerp(a, b, t);
  return `<path d="M ${P(add(p, [-26, -4 + i * 2]))} q 18 ${10 + i * 3} 40 ${-2 - i}" fill="none" stroke="${INK}" stroke-width="3" opacity="0.7"/>`;
}).join("");
const armUpper = (sh, el, front) => limb(sh, el, 46, 38, front ? C.jacket : C.jacketS, C.jacketS, C.jacketH, 8, sleeveFolds(sh, el));
const armLower = (el, wr, front) => {
  const l = limb(el, wr, 40, 32, front ? C.jacket : C.jacketS, C.jacketS, C.jacketH, 4, sleeveFolds(el, wr));
  const elbow = `<circle cx="${f1(el[0])}" cy="${f1(el[1])}" r="36" fill="${front ? C.jacket : C.jacketS}"/>`;
  // shirt cuff
  const cuff = `<path d="${capsule(add(wr, [0, -14]), add(wr, [0, 8]), 30, 30)}" fill="${C.shirt}" stroke="${INK}" stroke-width="4"/>`;
  return { defs: l.defs, body: elbow + l.body + cuff };
};
const hand = (wr, kind, front) => {
  const x = wr[0], y = wr[1] + 12;
  const sk = front ? C.skin : C.skinS;
  if (kind === "fist")
    return `<path d="M ${x - 30} ${y} C ${x - 40} ${y + 40}, ${x - 30} ${y + 74}, ${x} ${y + 76} C ${x + 34} ${y + 76}, ${x + 40} ${y + 40}, ${x + 30} ${y} Z" fill="${sk}" stroke="${INK}" stroke-width="6"/>` +
      `<path d="M ${x - 26} ${y + 30} q 12 6 22 0 q 12 6 22 0 M ${x - 24} ${y + 52} q 14 6 26 0 q 10 4 20 -2" fill="none" stroke="${INK}" stroke-width="3"/>` +
      `<path d="M ${x + 6} ${y + 76} C ${x + 30} ${y + 74}, ${x + 40} ${y + 40}, ${x + 30} ${y} L ${x + 14} ${y + 6} Z" fill="${C.skinS}"/>`;
  if (kind === "open")
    return `<path d="M ${x - 28} ${y} L ${x - 34} ${y + 52} L ${x - 50} ${y + 118} L ${x - 36} ${y + 122} L ${x - 20} ${y + 70} L ${x - 18} ${y + 132} L ${x - 2} ${y + 132} L ${x} ${y + 74} L ${x + 8} ${y + 128} L ${x + 24} ${y + 124} L ${x + 18} ${y + 66} L ${x + 34} ${y + 112} L ${x + 48} ${y + 104} L ${x + 30} ${y + 40} L ${x + 30} ${y} Z" fill="${sk}" stroke="${INK}" stroke-width="5"/>` +
      `<path d="M ${x + 6} ${y + 20} L ${x + 30} ${y + 40} L ${x + 30} ${y} Z" fill="${C.skinS}"/>`;
  // relaxed: slightly curled fingers
  return `<path d="M ${x - 28} ${y} C ${x - 40} ${y + 50}, ${x - 34} ${y + 96}, ${x - 8} ${y + 104} C ${x + 18} ${y + 110}, ${x + 34} ${y + 86}, ${x + 30} ${y + 50} L ${x + 30} ${y} Z" fill="${sk}" stroke="${INK}" stroke-width="6"/>` +
    `<path d="M ${x - 20} ${y + 64} q 6 22 2 34 M ${x - 2} ${y + 70} q 4 20 0 32 M ${x + 14} ${y + 66} q 4 16 0 28" fill="none" stroke="${INK}" stroke-width="3"/>` +
    `<path d="M ${x + 8} ${y + 100} C ${x + 26} ${y + 96}, ${x + 34} ${y + 80}, ${x + 30} ${y + 50} L ${x + 30} ${y} L ${x + 14} ${y + 10} Z" fill="${C.skinS}"/>`;
};
for (const [nm, sh, el, wr, front] of [["front", S.shL, S.elL, S.wrL, true], ["back", S.shR, S.elR, S.wrR, false]]) {
  const u = armUpper(sh, el, front); write(`arm_${nm}_upper.svg`, u.body, u.defs);
  const l = armLower(el, wr, front); write(`arm_${nm}_lower.svg`, l.body, l.defs);
  for (const k of ["relaxed", "fist", "open"]) write(`hand_${nm}_${k}.svg`, hand(wr, k, front));
}

// ---------------------------------------------------------------- TORSO (open jacket over shirt) + hips/belt
{
  const k = id("tc");
  const jacket = "M 400 492 C 372 560, 368 700, 384 840 C 392 900, 398 950, 404 990 L 600 990 C 606 950, 612 900, 618 840 C 632 700, 628 560, 598 490 C 560 470, 440 470, 400 492 Z";
  const shirt = "M 452 478 L 548 478 L 566 990 L 438 990 Z";
  const body =
    `<path d="M 420 940 L 584 940 L 592 1010 L 410 1010 Z" fill="${C.pants}" stroke="${INK}" stroke-width="6"/>` + // waist
    `<path d="M 414 952 L 588 952 L 590 980 L 412 980 Z" fill="#1b1a22" stroke="${INK}" stroke-width="3"/>` + // belt
    `<path d="${jacket}" fill="${C.jacket}"/>` +
    `<g clip-path="url(#${k})">` +
    `<path d="M 520 470 C 600 520, 640 700, 630 1000 L 700 1000 L 700 460 Z" fill="${C.jacketS}"/>` +
    `<path d="M 404 520 C 392 620, 392 760, 404 880" fill="none" stroke="${C.jacketH}" stroke-width="10" opacity="0.7"/>` +
    `<path d="${shirt}" fill="${C.shirt}"/>` +
    `<path d="M 512 478 L 548 478 L 566 990 L 520 990 C 528 800, 524 620, 512 478 Z" fill="${C.shirtS}"/>` +
    `<path d="M 470 600 q 30 12 64 4 M 466 760 q 34 14 74 2" fill="none" stroke="${INK}" stroke-width="3" opacity="0.5"/>` +
    // lapels
    `<path d="M 452 478 L 418 520 L 462 640 L 474 560 Z" fill="${C.jacketH}" stroke="${INK}" stroke-width="4"/>` +
    `<path d="M 548 478 L 584 520 L 538 640 L 526 560 Z" fill="${C.jacketS}" stroke="${INK}" stroke-width="4"/>` +
    // pockets, seam, buttons
    `<path d="M 410 820 L 452 822 M 552 822 L 596 820" stroke="${INK}" stroke-width="4"/>` +
    `<circle cx="452" cy="700" r="6" fill="${C.jacketH}" stroke="${INK}" stroke-width="3"/><circle cx="452" cy="800" r="6" fill="${C.jacketH}" stroke="${INK}" stroke-width="3"/>` +
    `<path d="M 386 600 q 30 40 18 110 M 612 640 q -24 40 -12 120" fill="none" stroke="${INK}" stroke-width="3" opacity="0.7"/>` +
    `</g>` +
    `<path d="${jacket}" fill="none" stroke="${INK}" stroke-width="7"/>`;
  write("torso.svg", body, `<clipPath id="${k}"><path d="${jacket}"/></clipPath>`);
}
// neck
write("neck.svg",
  `<path d="M 466 400 L 470 486 C 490 500, 516 500, 534 486 L 536 396 Z" fill="${C.skin}" stroke="${INK}" stroke-width="6"/>` +
  `<path d="M 470 420 C 500 470, 530 460, 536 420 L 536 470 C 512 484, 490 484, 470 474 Z" fill="${C.skinD}"/>`);

// ---------------------------------------------------------------- SCARF: wrap (rig) + tail (FRAME-BY-FRAME, 8 drawings)
write("scarf_wrap.svg",
  `<path d="M 432 456 C 452 498, 552 500, 572 452 C 586 470, 584 500, 572 516 C 540 546, 462 546, 428 514 C 418 496, 420 470, 432 456 Z" fill="${C.scarf}" stroke="${INK}" stroke-width="6"/>` +
  `<path d="M 520 494 C 548 500, 566 480, 572 452 C 586 470, 584 500, 572 516 C 556 530, 536 538, 512 540 Z" fill="${C.scarfS}"/>` +
  `<path d="M 440 470 q 60 30 124 -4" fill="none" stroke="${C.scarfH}" stroke-width="6" opacity="0.8"/>` +
  `<path d="M 452 510 q 50 18 104 0" fill="none" stroke="${INK}" stroke-width="3" opacity="0.6"/>`);
const tails = [];
for (let i = 0; i < 8; i++) {
  // each drawing is a distinct flutter phase (hand-keyed wave), animated on twos by the rig (fps 12)
  const ph = (i / 8) * Math.PI * 2;
  const pts = [];
  for (let s = 0; s <= 6; s++) {
    const u = s / 6;
    pts.push([560 + u * 230 + Math.sin(ph - u * 3.2) * 10 * u, 500 + u * 120 + Math.sin(ph - u * 4) * 46 * u]);
  }
  const w = (u) => 26 - u * 8;
  const top = pts.map((p, s) => [p[0], p[1] - w(s / 6)]);
  const bot = pts.map((p, s) => [p[0], p[1] + w(s / 6)]).reverse();
  const curve = (arr) => arr.map((p, s) => (s === 0 ? `M ${P(p)}` : `L ${P(p)}`)).join(" ");
  const end = pts[6];
  const d = `${curve(top)} L ${P([end[0] + 14, end[1] - 10])} L ${P([end[0] + 6, end[1] + 2])} L ${P([end[0] + 16, end[1] + 14])} ${curve(bot).replace("M", "L")} Z`;
  const shade = bot.map((p, s) => (s === 0 ? `M ${P(p)}` : `L ${P(p)}`)).join(" ") + " " + pts.slice().reverse().map((p) => `L ${P([p[0], p[1] + 6])}`).join(" ") + " Z";
  const name = `scarf_tail_${String(i).padStart(2, "0")}.svg`;
  write(name, `<path d="${d}" fill="${C.scarf}"/><path d="${shade}" fill="${C.scarfS}"/>` +
    `<path d="${top.map((p, s) => (s === 0 ? `M ${P([p[0], p[1] + 8])}` : `L ${P([p[0], p[1] + 8])}`)).join(" ")}" fill="none" stroke="${C.scarfH}" stroke-width="4" opacity="0.8"/>` +
    `<path d="${d}" fill="none" stroke="${INK}" stroke-width="6"/>`);
  tails.push(name);
}

// ---------------------------------------------------------------- HEAD: face base (ears, shading, nose, blush)
const FACE = "M 404 236 C 404 300, 412 352, 444 392 C 462 412, 478 420, 494 422 C 516 420, 538 406, 560 384 C 590 350, 598 300, 598 236 C 598 180, 556 150, 500 150 C 446 150, 404 180, 404 236 Z";
{
  const k = id("fc");
  write("head.svg",
    `<path d="M 398 280 C 372 270, 366 316, 386 340 C 396 352, 408 352, 414 346 Z" fill="${C.skin}" stroke="${INK}" stroke-width="5"/>` +
    `<path d="M 600 278 C 626 266, 634 312, 614 338 C 604 350, 592 350, 586 344 Z" fill="${C.skinS}" stroke="${INK}" stroke-width="5"/>` +
    `<path d="${FACE}" fill="${C.skin}"/>` +
    `<g clip-path="url(#${k})">` +
    `<path d="M 560 150 C 600 220, 604 330, 552 400 C 600 380, 640 300, 640 200 Z" fill="${C.skinS}"/>` + // far-side plane
    `<path d="M 380 140 L 620 140 L 620 246 C 560 268, 440 268, 380 246 Z" fill="${C.skinS}" opacity="0.9"/>` + // hair shadow band
    `<path d="M 414 250 C 410 300, 418 340, 440 372" fill="none" stroke="${C.rim}" stroke-width="7" opacity="0.8"/>` + // rim light
    `</g>` +
    `<ellipse cx="446" cy="350" rx="26" ry="10" fill="${C.blush}" opacity="0.4"/><ellipse cx="552" cy="350" rx="22" ry="9" fill="${C.blush}" opacity="0.35"/>` +
    `<path d="M 494 312 L 486 352 L 498 356" fill="none" stroke="${C.skinD}" stroke-width="5"/>` +
    `<path d="M 484 354 q 8 5 16 2" fill="none" stroke="${INK}" stroke-width="3"/>` +
    `<path d="${FACE}" fill="none" stroke="${INK}" stroke-width="7"/>`,
    `<clipPath id="${k}"><path d="${FACE}"/></clipPath>`);
}
// eyes: whites (also the mask for the iris), iris (eye-look), lids/lashes. Near eye = screen-left.
const EYES = [{ cx: 452, cy: 296, w: 70, h: 50, s: -1 }, { cx: 552, cy: 296, w: 64, h: 48, s: 1 }];
const almond = (e, open) => {
  const x0 = e.cx + (e.w / 2) * e.s * -1, x1 = e.cx + (e.w / 2) * e.s; // inner -> outer
  const top = e.cy - e.h * 0.55 * open + e.h * 0.06, bot = e.cy + e.h * 0.42;
  return `M ${f1(x0)} ${f1(e.cy + 4)} C ${f1(x0 + (x1 - x0) * 0.25)} ${f1(top - 6 * open)}, ${f1(x0 + (x1 - x0) * 0.72)} ${f1(top - 8 * open)}, ${f1(x1)} ${f1(e.cy - 4)} ` +
    `C ${f1(x0 + (x1 - x0) * 0.78)} ${f1(bot)}, ${f1(x0 + (x1 - x0) * 0.3)} ${f1(bot + 1)}, ${f1(x0)} ${f1(e.cy + 4)} Z`;
};
for (const [v, o] of [["open", 1], ["half", 0.42]]) {
  write(`eye_white_${v}.svg`, EYES.map((e, i) => `<clipPath id="ew${v}${i}"><path d="${almond(e, o)}"/></clipPath><path d="${almond(e, o)}" fill="#fbf8ff"/>` +
    `<path clip-path="url(#ew${v}${i})" d="M ${f1(e.cx - e.w)} ${f1(e.cy - e.h)} L ${f1(e.cx + e.w)} ${f1(e.cy - e.h)} L ${f1(e.cx + e.w)} ${f1(e.cy - e.h * 0.25 * o + 4)} Q ${f1(e.cx)} ${f1(e.cy - e.h * 0.05 + 6)} ${f1(e.cx - e.w)} ${f1(e.cy - e.h * 0.25 * o + 4)} Z" fill="#cfc6e6"/>`).join(""));
}
write("eye_white_closed.svg", "");
write("iris.svg", EYES.map((e, i) => {
  const g = `ig${i}`;
  const ix = e.cx - e.s * 2, iy = e.cy + 4;
  return `<defs><linearGradient id="${g}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${C.irisD}"/><stop offset="0.5" stop-color="${C.iris}"/><stop offset="1" stop-color="${C.irisL}"/></linearGradient></defs>` +
    `<ellipse cx="${ix}" cy="${iy}" rx="${e.w * 0.24}" ry="${e.h * 0.5}" fill="url(#${g})" stroke="${INK}" stroke-width="2.5"/>` +
    `<ellipse cx="${ix}" cy="${iy + 2}" rx="${e.w * 0.15}" ry="${e.h * 0.33}" fill="none" stroke="${C.irisL}" stroke-width="2" opacity="0.7"/>` +
    `<ellipse cx="${ix}" cy="${iy}" rx="${e.w * 0.09}" ry="${e.h * 0.22}" fill="${INK}"/>` +
    `<ellipse cx="${ix}" cy="${iy - e.h * 0.32}" rx="${e.w * 0.26}" ry="${e.h * 0.24}" fill="${INK}" opacity="0.35"/>` +
    `<ellipse cx="${ix - e.w * 0.08 * e.s * -1}" cy="${iy - e.h * 0.2}" rx="${e.w * 0.08}" ry="${e.h * 0.11}" fill="#fff"/>` +
    `<circle cx="${ix + e.w * 0.09 * -e.s * -1}" cy="${iy + e.h * 0.24}" r="${e.w * 0.03}" fill="#fff" opacity="0.9"/>`;
}).join(""));
const lids = (o) => EYES.map((e) => {
  const x0 = e.cx + (e.w / 2) * e.s * -1, x1 = e.cx + (e.w / 2) * e.s;
  const top = e.cy - e.h * 0.55 * o + e.h * 0.06;
  if (o === 0) {
    return `<path d="M ${f1(x0)} ${f1(e.cy + 6)} Q ${f1(e.cx)} ${f1(e.cy + 18)} ${f1(x1 + 6 * e.s)} ${f1(e.cy + 2)}" fill="none" stroke="${INK}" stroke-width="6"/>` +
      `<path d="M ${f1(x1)} ${f1(e.cy + 4)} l ${8 * e.s} 8 M ${f1(lerp([x0, 0], [x1, 0], 0.7)[0])} ${f1(e.cy + 12)} l ${4 * e.s} 9" stroke="${INK}" stroke-width="3"/>`;
  }
  const lash = `M ${f1(x0)} ${f1(e.cy + 4)} C ${f1(x0 + (x1 - x0) * 0.25)} ${f1(top - 6 * o)}, ${f1(x0 + (x1 - x0) * 0.72)} ${f1(top - 8 * o)}, ${f1(x1)} ${f1(e.cy - 4)} ` +
    `L ${f1(x1 + 14 * e.s)} ${f1(e.cy - 14 - 4 * o)} L ${f1(x1 + 2 * e.s)} ${f1(e.cy + 2)} ` +
    `C ${f1(x0 + (x1 - x0) * 0.72)} ${f1(top - 1)}, ${f1(x0 + (x1 - x0) * 0.25)} ${f1(top + 3)}, ${f1(x0 - 2 * e.s)} ${f1(e.cy + 8)} Z`;
  return `<path d="${lash}" fill="${INK}"/>` +
    (o > 0.6 ? `<path d="M ${f1(x0 + (x1 - x0) * 0.2)} ${f1(top - 12)} Q ${f1(x0 + (x1 - x0) * 0.6)} ${f1(top - 20)} ${f1(x1 - 4 * e.s)} ${f1(e.cy - 18)}" fill="none" stroke="${INK}" stroke-width="2.5" opacity="0.8"/>` : "") +
    `<path d="M ${f1(x0 + (x1 - x0) * 0.4)} ${f1(e.cy + e.h * 0.43)} Q ${f1(x0 + (x1 - x0) * 0.8)} ${f1(e.cy + e.h * 0.42)} ${f1(x1 - 2 * e.s)} ${f1(e.cy + 4)}" fill="none" stroke="${INK}" stroke-width="3"/>`;
}).join("");
write("lids_open.svg", lids(1)); write("lids_half.svg", lids(0.42)); write("lids_closed.svg", lids(0));
// brows (tapered, two per variant): b = -1 sad .. 1 angry, lift = surprised
const brow = (b, lift = 0) => {
  const L = [[408, 254 - lift], [452, 240 - b * 2 - lift], [486, 252 + b * 12 - lift]];
  const R = [[522, 252 + b * 12 - lift], [556, 240 - b * 2 - lift], [598, 252 - b * 4 - lift]];
  const shape = (p, th) => `M ${P(p[0])} Q ${P(p[1])} ${P(p[2])} L ${P([p[2][0], p[2][1] + th])} Q ${P([p[1][0], p[1][1] + th + 2])} ${P([p[0][0], p[0][1] + 3])} Z`;
  return `<path d="${shape(L, 9)}" fill="${INK}"/><path d="${shape(R, 8)}" fill="${INK}"/>`;
};
write("brows_neutral.svg", brow(0)); write("brows_angry.svg", brow(1.4)); write("brows_sad.svg", brow(-1.3)); write("brows_surprised.svg", brow(-0.4, 14));
// mouths
write("mouth_neutral.svg", `<path d="M 474 386 Q 494 392 516 384" fill="none" stroke="${INK}" stroke-width="4"/>`);
write("mouth_smile.svg", `<path d="M 468 380 Q 494 400 522 378" fill="none" stroke="${INK}" stroke-width="4"/><path d="M 466 378 l -4 -4 M 524 376 l 4 -4" stroke="${INK}" stroke-width="3"/>`);
write("mouth_open.svg", `<path d="M 470 380 Q 494 376 520 378 Q 516 418 494 420 Q 472 418 470 380 Z" fill="#6b1d2c" stroke="${INK}" stroke-width="4"/><path d="M 476 382 Q 494 380 514 381 L 512 389 Q 494 388 478 390 Z" fill="#fff"/><path d="M 480 408 Q 494 400 508 408 Q 494 416 480 408 Z" fill="#d45d6d"/>`);
write("mouth_grit.svg", `<path d="M 466 378 L 524 376 L 520 398 L 470 400 Z" fill="#fff" stroke="${INK}" stroke-width="4"/><path d="M 468 388 L 522 386 M 482 378 L 482 400 M 496 377 L 496 399 M 510 377 L 510 398" stroke="${INK}" stroke-width="2.5"/>`);
write("mouth_o.svg", `<ellipse cx="494" cy="390" rx="12" ry="14" fill="#6b1d2c" stroke="${INK}" stroke-width="4"/>`);

// ---------------------------------------------------------------- HAIR: back mass, side locks, fringe (clumps + strand lines)
const clump = (root, tip, w, bend, fill, shade, strands = 2) => {
  const dx = tip[0] - root[0], dy = tip[1] - root[1];
  const L = Math.hypot(dx, dy);
  const n = [-dy / L, dx / L];
  const mid = add(lerp(root, tip, 0.5), n, bend);
  const a = add(root, n, w / 2), b = add(root, n, -w / 2);
  const d = `M ${P(a)} Q ${P(add(mid, n, w * 0.35))} ${P(tip)} Q ${P(add(mid, n, -w * 0.25))} ${P(b)} Z`;
  const sh = `M ${P(add(root, n, -w * 0.05))} Q ${P(add(mid, n, -w * 0.05))} ${P(tip)} Q ${P(add(mid, n, -w * 0.25))} ${P(b)} Z`;
  let s = "";
  for (let i = 1; i <= strands; i++) {
    const t = i / (strands + 1);
    const r0 = lerp(a, b, t);
    s += `<path d="M ${P(lerp(r0, tip, 0.12))} Q ${P(add(lerp(r0, mid, 0.9), n, (0.5 - t) * w * 0.3))} ${P(lerp(r0, tip, 0.82))}" fill="none" stroke="${INK}" stroke-width="2" opacity="0.55"/>`;
  }
  return `<path d="${d}" fill="${fill}"/><path d="${sh}" fill="${shade}" opacity="0.9"/>${s}<path d="${d}" fill="none" stroke="${INK}" stroke-width="5"/>`;
};
write("hair_back.svg",
  `<path d="M 386 250 C 370 140, 450 96, 510 96 C 590 96, 640 150, 626 260 C 640 340, 630 420, 600 470 L 410 470 C 380 420, 372 330, 386 250 Z" fill="${C.hairS}" stroke="${INK}" stroke-width="6"/>` +
  clump([420, 360], [392, 488], 60, -10, C.hairS, C.hairD, 2) + clump([590, 360], [620, 486], 60, 10, C.hairS, C.hairD, 2) +
  clump([500, 380], [510, 500], 80, 4, C.hairS, C.hairD, 3));
write("hair_side.svg",
  clump([414, 230], [396, 404], 46, -14, C.hair, C.hairS, 2) + clump([592, 230], [612, 396], 44, 12, C.hair, C.hairS, 2) +
  clump([430, 240], [424, 360], 30, -6, C.hair, C.hairS, 1));
{
  const cap = "M 392 262 C 380 160, 440 110, 504 110 C 572 110, 628 156, 616 262 C 590 214, 548 196, 502 196 C 452 196, 414 214, 392 262 Z";
  const k = id("hc");
  const fringe = [
    [[420, 180], [408, 266], 70, -14], [[456, 170], [448, 262], 72, -8], [[494, 168], [484, 276], 70, -6],
    [[530, 170], [526, 268], 70, 8], [[566, 178], [578, 262], 66, 12], [[598, 196], [610, 258], 52, 12],
    [[476, 160], [512, 252], 46, 12], [[500, 190], [497, 312], 20, -3], [[540, 196], [548, 300], 16, 4],
  ].map(([r, t, w, b]) => clump(r, t, w, b, C.hair, C.hairS, 2)).join("");
  // angel ring highlight: broken tapered dashes, clipped to the cap
  let ring = "";
  for (let i = 0; i < 7; i++) {
    const a = Math.PI * (1.15 + (i / 6) * 0.7);
    const hx = 504 + Math.cos(a) * 92, hy = 196 + Math.sin(a) * 60;
    ring += `<path d="M ${f1(hx - 13)} ${f1(hy + 2)} Q ${f1(hx)} ${f1(hy - 7)} ${f1(hx + 13)} ${f1(hy + 2)} Q ${f1(hx)} ${f1(hy)} ${f1(hx - 13)} ${f1(hy + 2)} Z" fill="${C.hairH}"/>`;
  }
  write("hair_front.svg",
    `<path d="${cap}" fill="${C.hair}"/><g clip-path="url(#${k})"><path d="M 560 110 C 620 150, 630 230, 612 262 L 640 262 L 640 100 Z" fill="${C.hairS}"/>${ring}</g>` +
    `<path d="${cap}" fill="none" stroke="${INK}" stroke-width="6"/>` + fringe,
    `<clipPath id="${k}"><path d="${cap}"/></clipPath>`);
}

// ---------------------------------------------------------------- character.json
const V = (pre, names) => Object.fromEntries(names.map((n) => [n, `${pre}_${n}.svg`]));
const pack = {
  format: "anime-pack/1",
  id: "test-a",
  name: "PIPELINE TEST MODEL A",
  status: "pipeline-test",
  credit: { artist: "in-house (code-drawn placeholder)", licence: "studio-owned test asset; not a cast member" },
  canvas: [CW, CH],
  anchor: [504, 1950],
  layers: [
    { id: "hips", pivot: S.hip, channels: [{ sy: 0.004, freq: 0.3 }] },
    { id: "hair_back", parent: "head", pivot: [504, 200], src: "hair_back.svg", channels: [{ rot: 1.6, freq: 0.45, phase: 0.6, drag: 0.5 }] },
    { id: "scarf_tail", parent: "torso", pivot: [560, 500], frames: tails, fps: 12, channels: [{ rot: 3, freq: 0.6, drag: 1.2 }] },
    { id: "leg_back_upper", parent: "hips", pivot: S.hipR, src: "leg_back_upper.svg" },
    { id: "leg_back_lower", parent: "leg_back_upper", pivot: S.knR, src: "leg_back_lower.svg" },
    { id: "arm_back_upper", parent: "torso", pivot: S.shR, src: "arm_back_upper.svg", channels: [{ rot: 1.2, freq: 0.3, phase: 1 }] },
    { id: "arm_back_lower", parent: "arm_back_upper", pivot: S.elR, src: "arm_back_lower.svg" },
    { id: "hand_back", parent: "arm_back_lower", pivot: S.wrR, variants: V("hand_back", ["relaxed", "fist", "open"]) },
    { id: "leg_front_upper", parent: "hips", pivot: S.hipL, src: "leg_front_upper.svg" },
    { id: "leg_front_lower", parent: "leg_front_upper", pivot: S.knL, src: "leg_front_lower.svg" },
    { id: "torso", parent: "hips", pivot: [500, 960], src: "torso.svg", channels: [{ sy: 0.008, freq: 0.3 }] },
    { id: "neck", parent: "torso", pivot: [500, 480], src: "neck.svg" },
    { id: "scarf_wrap", parent: "torso", pivot: [500, 480], src: "scarf_wrap.svg" },
    { id: "head", parent: "neck", pivot: [500, 430], src: "head.svg", channels: [{ rot: 0.8, freq: 0.25 }] },
    { id: "eye_white", parent: "head", variants: V("eye_white", ["open", "half", "closed"]) },
    { id: "iris", parent: "head", src: "iris.svg", look: [12, 6], maskBy: "eye_white" },
    { id: "lids", parent: "head", variants: V("lids", ["open", "half", "closed"]) },
    { id: "brows", parent: "head", variants: V("brows", ["neutral", "angry", "sad", "surprised"]) },
    { id: "mouth", parent: "head", variants: V("mouth", ["neutral", "smile", "open", "grit", "o"]) },
    { id: "hair_side", parent: "head", pivot: [504, 230], src: "hair_side.svg", channels: [{ rot: 2.2, freq: 0.5, phase: 1.2, drag: 0.8 }] },
    { id: "hair_front", parent: "head", pivot: [504, 180], src: "hair_front.svg", channels: [{ rot: 1.4, freq: 0.5, phase: 0.3, drag: 0.6 }] },
    { id: "arm_front_upper", parent: "torso", pivot: S.shL, src: "arm_front_upper.svg", channels: [{ rot: -1.2, freq: 0.3 }] },
    { id: "arm_front_lower", parent: "arm_front_upper", pivot: S.elL, src: "arm_front_lower.svg" },
    { id: "hand_front", parent: "arm_front_lower", pivot: S.wrL, variants: V("hand_front", ["relaxed", "fist", "open"]) },
  ],
  expressions: {
    neutral: { brows: "neutral", mouth: "neutral", lids: "open", eye_white: "open" },
    calm: { brows: "neutral", mouth: "neutral", lids: "half", eye_white: "half" },
    fierce: { brows: "angry", mouth: "grit", lids: "half", eye_white: "half" },
    shout: { brows: "angry", mouth: "open", lids: "open", eye_white: "open" },
    smile: { brows: "sad", mouth: "smile", lids: "half", eye_white: "half" },
    shock: { brows: "surprised", mouth: "o", lids: "open", eye_white: "open" },
    eyes_closed: { brows: "neutral", mouth: "neutral", lids: "closed", eye_white: "closed" },
  },
  blink: { layers: ["lids", "eye_white"], open: "open", half: "half", closed: "closed", every: 3.2 },
  poses: {
    idle: { layers: { hand_front: { variant: "relaxed" }, hand_back: { variant: "relaxed" } } },
    guard: { blend: 5, layers: {
      hips: { y: 30 }, torso: { rot: -4 },
      arm_front_upper: { rot: 62 }, arm_front_lower: { rot: 96 }, hand_front: { variant: "fist" },
      arm_back_upper: { rot: -38 }, arm_back_lower: { rot: -100 }, hand_back: { variant: "fist" },
      leg_front_upper: { rot: 12 }, leg_front_lower: { rot: -10 }, leg_back_upper: { rot: -10 }, leg_back_lower: { rot: 10 },
    } },
    point: { blend: 4, layers: {
      torso: { rot: 3 }, head: { rot: -4 },
      arm_front_upper: { rot: 84 }, arm_front_lower: { rot: 6 }, hand_front: { variant: "open" },
      arm_back_upper: { rot: -8 }, arm_back_lower: { rot: -14 },
    } },
    windup: { blend: 6, layers: {
      hips: { y: 50, rot: 4 }, torso: { rot: 10 }, head: { rot: -8 },
      arm_front_upper: { rot: -40 }, arm_front_lower: { rot: -70 }, hand_front: { variant: "fist" },
      arm_back_upper: { rot: -60 }, arm_back_lower: { rot: -40 },
      leg_front_upper: { rot: 22 }, leg_front_lower: { rot: -24 }, leg_back_upper: { rot: -18 }, leg_back_lower: { rot: 16 },
    } },
    strike: { blend: 2, layers: {
      hips: { y: 40, x: -30, rot: -6 }, torso: { rot: -14 }, head: { rot: -6 },
      arm_front_upper: { rot: 100 }, arm_front_lower: { rot: 4 }, hand_front: { variant: "fist" },
      arm_back_upper: { rot: -30 }, arm_back_lower: { rot: -80 },
      leg_front_upper: { rot: 26 }, leg_front_lower: { rot: -6 }, leg_back_upper: { rot: -24 }, leg_back_lower: { rot: 8 },
    } },
    recoil: { blend: 3, layers: {
      hips: { x: 30, y: 10, rot: 6 }, torso: { rot: 12 }, head: { rot: 10 },
      arm_front_upper: { rot: 30 }, arm_front_lower: { rot: 40 }, hand_front: { variant: "open" },
      arm_back_upper: { rot: -20 }, arm_back_lower: { rot: -20 }, hand_back: { variant: "open" },
      leg_front_upper: { rot: -6 }, leg_back_upper: { rot: -14 }, leg_back_lower: { rot: 14 },
    } },
  },
};
fs.writeFileSync(path.join(OUT, "character.json"), JSON.stringify(pack, null, 1));
console.log(`test-a: ${Object.keys(files).length} drawings + character.json -> ${OUT}`);
