// Full-body standing turnaround pose (3/4 facing screen-left) for the design sheet.
// Local space 300 x 1000; ~7.5 heads tall. The head is the same rigged AnimeHead (bust=false).
import React from "react";
import { AnimeHead, CharDef, Expr } from "./AnimeHead";

const INK_W = 4;

const KaiBody: React.FC<{ e: Expr }> = ({ e }) => {
  const ink = "#1b1526";
  const flap = Math.sin(e.sway * 0.8) * 6; // coat hem secondary motion
  return (
    <g stroke={ink} strokeWidth={INK_W} strokeLinejoin="round" strokeLinecap="round">
      {/* legs: slim charcoal trousers, tall boots */}
      <path d="M 118 600 L 104 930 L 140 932 L 152 610 Z" fill="#1f2230" />
      <path d="M 160 600 L 176 930 L 214 928 L 196 600 Z" fill="#2a2e3e" />
      <path d="M 100 860 L 98 960 Q 96 984 70 986 L 140 988 L 142 862 Z" fill="#14161f" />
      <path d="M 174 860 L 178 962 Q 178 986 150 988 L 222 988 L 214 860 Z" fill="#1a1d28" />
      <path d="M 104 880 L 140 882 M 176 880 L 214 878" stroke="#7cc3cf" strokeWidth={2} />
      {/* long coat, open front, hem flaps */}
      <path d={`M 92 222 C 70 300, 66 420, 64 540 L ${52 + flap} 780 L 140 760 L 150 300 Z`} fill="#262b3a" />
      <path d={`M 208 222 C 236 300, 240 420, 238 540 L ${252 + flap} 790 L 168 770 L 156 300 Z`} fill="#2f3547" />
      <path d={`M 150 300 L 140 760 L 168 770 L 156 300 Z`} fill="#c9d4e6" />
      <path d="M 128 230 L 150 330 L 176 230" fill="#3b4258" />
      <path d="M 124 216 C 128 200, 172 200, 178 216 L 180 238 C 160 228, 140 228, 122 240 Z" fill="#2f3547" />
      <path d={`M 238 540 L ${252 + flap} 790`} stroke="#7cc3cf" strokeWidth={2.5} />
      {/* belt */}
      <path d="M 66 500 L 238 506 L 238 524 L 66 518 Z" fill="#14161f" />
      {/* far arm (mostly hidden) */}
      <path d="M 94 236 C 74 300, 68 380, 74 470 L 92 472 C 92 390, 98 320, 110 260 Z" fill="#20242f" />
      {/* near arm: sleeve to the elbow, bandaged forearm with teal sigils */}
      <path d="M 206 230 C 236 260, 246 330, 244 400 L 214 404 C 214 340, 206 290, 192 250 Z" fill="#2f3547" />
      <path d="M 214 400 L 244 398 L 246 528 L 220 532 Z" fill="#efe6dc" />
      {[0, 1, 2, 3, 4, 5].map((i) => (
        <path key={i} d={`M 214 ${414 + i * 20} L 246 ${404 + i * 20}`} strokeWidth={2} />
      ))}
      <circle cx={231} cy={452} r={5} fill="#7ff6ff" stroke="none" opacity={0.6 + 0.4 * Math.sin(e.sway * 2)} />
      <circle cx={232} cy={492} r={4} fill="#7ff6ff" stroke="none" opacity={0.6 + 0.4 * Math.cos(e.sway * 2)} />
      <path d="M 220 530 C 214 560, 226 580, 240 576 C 252 572, 254 548, 246 528 Z" fill="#f8e2d4" />
    </g>
  );
};

const RenjiBody: React.FC<{ e: Expr }> = ({ e }) => {
  const ink = "#1d1018";
  const flap = Math.sin(e.sway * 0.8 + 1) * 7;
  return (
    <g stroke={ink} strokeWidth={INK_W} strokeLinejoin="round" strokeLinecap="round">
      {/* brush-staff behind the near arm */}
      <path d="M 262 120 L 270 980" stroke={ink} strokeWidth={14} />
      <path d="M 262 120 L 270 980" stroke="#5a3a24" strokeWidth={8} />
      <path d="M 252 70 C 240 100, 252 130, 262 132 C 274 130, 282 100, 270 70 C 266 40, 262 30, 260 20 C 256 40, 254 56, 252 70 Z" fill="#b3152a" />
      <path d="M 254 128 L 272 128 L 272 146 L 254 146 Z" fill="#d9a441" />
      {/* wide black hakama-style trousers, foot wraps */}
      <path d={`M 96 560 C 70 700, 56 820, ${48 + flap * 0.5} 940 L 146 944 L 152 600 Z`} fill="#17141c" />
      <path d={`M 152 600 L 160 944 L ${246 + flap * 0.5} 940 C 236 820, 222 700, 206 560 Z`} fill="#221d2a" />
      <path d="M 72 940 L 66 980 L 140 984 L 142 942 Z" fill="#efe6dc" />
      <path d="M 166 942 L 164 984 L 240 980 L 236 940 Z" fill="#efe6dc" />
      <path d="M 80 954 L 138 958 M 172 956 L 232 952" strokeWidth={2} />
      {/* black under-suit torso */}
      <path d="M 96 220 C 84 320, 88 450, 96 570 L 206 570 C 214 450, 214 320, 204 220 Z" fill="#17141c" />
      <path d="M 124 206 L 128 230 L 176 230 L 180 206 Z" fill="#221d2a" />
      {/* gold rope across the chest */}
      <path d="M 92 470 C 140 420, 180 340, 206 250" stroke="#d9a441" strokeWidth={9} fill="none" />
      {/* sash */}
      <path d="M 92 520 L 210 512 L 212 548 L 92 556 Z" fill="#b3152a" />
      {/* far arm: bare, wrapped forearm */}
      <path d="M 96 232 C 74 290, 70 370, 76 452 L 96 454 C 96 380, 102 310, 112 262 Z" fill="#f3d6c4" />
      <path d="M 74 380 L 98 376 L 96 454 L 76 452 Z" fill="#17141c" />
      {/* one-sleeved crimson haori over the near shoulder, hem flaps */}
      <path d={`M 168 214 C 230 230, 254 300, 256 380 L 250 ${640 + flap} L 174 620 C 180 480, 176 330, 168 214 Z`} fill="#b3152a" />
      <path d={`M 168 214 C 176 330, 180 480, 174 620 L 188 622 C 194 480, 190 330, 184 216 Z`} fill="#f4ece6" />
      <path d={`M 214 300 Q 236 420, 240 ${600 + flap}`} strokeWidth={2} fill="none" opacity={0.7} />
      {/* near hand gripping the staff */}
      <path d="M 250 470 C 256 450, 282 452, 286 474 C 288 494, 268 506, 254 498 Z" fill="#f3d6c4" />
    </g>
  );
};

export const CastBody: React.FC<{ c: CharDef; e: Expr; inst: string; silhouette?: boolean }> = ({ c, e, inst, silhouette }) => (
  <g filter={silhouette ? `url(#sil)` : undefined}>
    {c.id === "kai" ? <KaiBody e={e} /> : <RenjiBody e={e} />}
    <AnimeHead c={c} e={e} inst={inst} bust={false} size={230} x={150 - 0.23 * 470} y={210 - 0.23 * 820} />
  </g>
);
