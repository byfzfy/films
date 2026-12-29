// Two ORIGINAL characters for the duel Short (designed 2026-12-13; awaiting the director's approval).
// Deliberately distinct from any franchise: no blindfold, no white spiky hair, no face markings, no extra eyes.
import { CharDef, Expr, Lock, lockPath } from "./AnimeHead";

const L = (x: number, y: number, ang: number, len: number, w: number, bend: number, layer: Lock["layer"]): Lock => ({ x, y, ang, len, w, bend, layer });

// KAI: tide sorcerer. Dark teal-black hair, long asymmetric fringe, a small braid behind the ear,
// charcoal mandarin-collar long coat, bandaged right forearm with glowing sigils (not visible in the bust).
export const KAI: CharDef = {
  id: "kai",
  ink: "#1b1526",
  skin: ["#f8e2d4", "#e2b2a4", "#f08f8f"],
  hair: ["#21414d", "#0f222b", "#7cc3cf"],
  iris: ["#0f4c58", "#7fe3e6", "#7ff6ff"],
  cap: "M 356 372 C 330 236, 430 128, 548 128 C 668 128, 734 226, 708 372 C 668 322, 606 298, 528 298 C 462 298, 402 322, 356 372 Z",
  locks: [
    L(600, 180, 40, 230, 120, 34, "back"), L(660, 250, 62, 260, 110, 30, "back"), L(540, 170, 20, 200, 120, 22, "back"),
    L(420, 200, 150, 150, 110, -22, "back"), L(690, 330, 72, 280, 96, 22, "back"), L(380, 300, 120, 250, 90, -10, "back"),
    L(655, 255, 94, 320, 64, 16, "side"), L(690, 285, 80, 270, 54, 22, "side"), L(372, 270, 104, 300, 58, -16, "side"),
    L(624, 214, 86, 180, 54, 10, "front"), L(582, 196, 100, 250, 60, -10, "front"), L(540, 186, 116, 320, 74, -30, "front"),
    L(498, 192, 110, 300, 64, -22, "front"), L(456, 206, 124, 270, 62, -26, "front"), L(416, 230, 118, 230, 52, -18, "front"),
  ],
  back: (e: Expr) => (
    <g>
      {new Array(7).fill(0).map((_, i) => (
        <ellipse key={i} cx={672 + i * 5 + Math.sin(e.sway + i * 0.5) * 3} cy={520 + i * 34} rx={26 - i * 1.6} ry={22}
          fill={i % 2 ? "#0f222b" : "#21414d"} stroke="#1b1526" strokeWidth={4} />
      ))}
      <path d="M 690 760 L 706 800 L 678 798 Z" fill="#7cc3cf" stroke="#1b1526" strokeWidth={3} />
    </g>
  ),
  extra: () => <path d="M 682 548 Q 690 572, 680 590 Q 670 572, 682 548 Z" fill="#5fd8e0" stroke="#1b1526" strokeWidth={3} />,
  costume: () => (
    <g stroke="#1b1526" strokeWidth={6} strokeLinejoin="round">
      <path d="M 180 1000 C 220 900, 330 860, 450 850 L 680 850 C 800 860, 900 910, 930 1000 Z" fill="#262b3a" />
      <path d="M 520 1000 C 560 930, 600 900, 640 880 L 700 1000 Z" fill="#1a1e2a" stroke="none" />
      {/* stiff mandarin collar, open at the front, pale lining */}
      <path d="M 420 880 C 420 820, 440 780, 470 760 L 480 860 Z" fill="#c9d4e6" />
      <path d="M 432 900 C 426 820, 446 770, 478 752 L 490 870 C 470 880, 450 892, 432 900 Z" fill="#2f3547" />
      <path d="M 700 900 C 712 820, 690 760, 650 740 L 642 860 C 664 872, 684 886, 700 900 Z" fill="#2f3547" />
      <path d="M 646 744 C 676 760, 694 800, 696 850" fill="none" stroke="#7cc3cf" strokeWidth={4} />
      <path d="M 300 960 Q 330 930, 360 935 M 780 950 Q 800 920, 840 930" fill="none" strokeWidth={3} opacity={0.7} />
    </g>
  ),
};

// RENJI: ink-blade sorcerer. Wine-red hair in a high ponytail with two long side bangs, gold eyes,
// thin scar across the nose bridge, black high-neck under-suit, one-sleeved crimson haori, brush-staff weapon.
export const RENJI: CharDef = {
  id: "renji",
  ink: "#1d1018",
  skin: ["#f3d6c4", "#d79e8c", "#e97c7c"],
  hair: ["#7d1a2b", "#3f0a15", "#e0566a"],
  iris: ["#6a3a06", "#ffd66a", "#ffcf4a"],
  cap: "M 360 360 C 344 232, 440 136, 556 136 C 664 136, 724 214, 712 350 C 672 300, 610 286, 540 290 C 470 292, 410 312, 360 360 Z",
  locks: [
    L(470, 190, 160, 110, 120, -20, "back"), L(670, 240, 50, 150, 110, 20, "back"),
    L(372, 300, 96, 360, 60, -6, "side"), L(664, 300, 88, 300, 58, 10, "side"),
    L(404, 248, 100, 420, 66, -24, "front"), L(430, 236, 92, 330, 50, -12, "front"),
    L(500, 200, 128, 140, 52, -10, "front"), L(560, 196, 112, 150, 54, -8, "front"), L(612, 210, 78, 130, 50, 8, "front"),
  ],
  back: (e: Expr) => {
    const s = e.sway;
    const tail: Lock[] = [
      { x: 600, y: 150, ang: 28 + Math.sin(s) * 5, len: 420, w: 130, bend: 70, layer: "back" },
      { x: 620, y: 160, ang: 44 + Math.sin(s + 0.5) * 6, len: 470, w: 110, bend: 60, layer: "back" },
      { x: 610, y: 150, ang: 60 + Math.sin(s + 1) * 7, len: 430, w: 90, bend: 40, layer: "back" },
      { x: 630, y: 165, ang: 18 + Math.sin(s + 1.4) * 6, len: 360, w: 80, bend: 70, layer: "back" },
    ];
    return (
      <g>
        {tail.map((l, i) => (
          <g key={i}>
            <path d={lockPath(l, 0)} fill={i % 2 ? "#3f0a15" : "#7d1a2b"} stroke="#1d1018" strokeWidth={4} />
            <path d={lockPath({ ...l, w: l.w * 0.4, len: l.len * 0.95 }, 0)} fill="#e0566a" opacity={0.25} />
          </g>
        ))}
        {/* hair tie: gold cord */}
        <ellipse cx={606} cy={158} rx={30} ry={20} fill="#d9a441" stroke="#1d1018" strokeWidth={4} />
      </g>
    );
  },
  extra: () => (
    <g>
      {/* thin pale scar over the nose bridge */}
      <path d="M 424 548 L 506 530" stroke="#1d1018" strokeWidth={7} strokeLinecap="round" />
      <path d="M 426 547 L 504 531" stroke="#f7e6dc" strokeWidth={3.5} strokeLinecap="round" />
    </g>
  ),
  costume: () => (
    <g stroke="#1d1018" strokeWidth={6} strokeLinejoin="round">
      {/* black high-neck under-suit */}
      <path d="M 200 1000 C 240 910, 340 870, 450 862 L 680 862 C 790 870, 880 910, 910 1000 Z" fill="#17141c" />
      <path d="M 452 880 C 446 820, 450 780, 466 740 C 520 770, 600 770, 646 720 C 656 780, 662 830, 664 880 Z" fill="#221d2a" />
      <path d="M 470 760 C 530 790, 610 780, 648 740" fill="none" strokeWidth={3} opacity={0.8} />
      {/* one-sleeved crimson haori over the near shoulder, white inner edge */}
      <path d="M 600 880 C 700 860, 820 880, 920 1000 L 610 1000 C 620 960, 612 920, 600 880 Z" fill="#b3152a" />
      <path d="M 600 880 C 612 920, 620 960, 610 1000 L 640 1000 C 650 960, 640 916, 626 878 Z" fill="#f4ece6" />
      <path d="M 700 900 Q 760 930, 800 990" fill="none" strokeWidth={3} opacity={0.6} />
      {/* rope cord across the chest */}
      <path d="M 300 990 C 420 930, 520 905, 610 900" fill="none" stroke="#d9a441" strokeWidth={10} />
      <path d="M 300 990 C 420 930, 520 905, 610 900" fill="none" stroke="#1d1018" strokeWidth={2} strokeDasharray="10 14" />
    </g>
  ),
};
