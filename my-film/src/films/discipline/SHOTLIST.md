# Discipline Adapts: shot list

Composition `Discipline-Adapts`: 1080x1920, **60 fps**, 3600 frames (60 s). The director's brief asked for 60 fps, so it overrides the 30 fps Shorts default.
Music: NCS "Montagem Toma" cue (see MUSIC_LICENSE.md). 130 BPM: beat = 27.69 frames, bar = 110.77 frames.
There is no voiceover, as the brief asks. The story reads with the sound off through the name tags, the ADAPTATION meter, the live scoreboard and 1 to 3 word captions.

Cast (stickmen, thick ink outline, glow in their own colour): Talent purple, Lust pink, Anger red, Ego gold (crown), Discipline icy blue (headband, the hero's item).

Course, left to right (world x): start S | gap with the big swing P1 | A | tilting board T1 | B | board T2 (rocks when stomped) | C (FINAL STAGE line, low swing P2) | tilting board T3 | ledge E | rotating drum with one green landing pad (reverses at bar 19) under the FINISH arch. The safety net and foam pit sit under everything.
Every obstacle is a pure function of the frame (`course.ts`). Character motion is in `actors.ts`, events in `timeline.ts`.

| Frames | Time | Shot | Action |
|---|---|---|---|
| 0-118 | 0-2.0 s | close, slow push | COLD OPEN. Discipline falls short of a landing and catches the edge with one hand: dangles, kicks, slips. |
| 118-222 | 2.0-3.7 s | freeze | Desaturated freeze, "ADAPTATION 0%" stamps in. |
| 222-500 | 3.7-8.3 s | wide start | Buzzer on bar 2. All five sprint to the line. Talent clears the swing on bar 3. Discipline goes too early and the swing hits him on bar 4 (443), knocking him back onto the start platform. "TOO EARLY!" Ego and Lust run past him. |
| 500-610 | 8.3-10.2 s | cut-in | Discipline sits dazed (stars), then his brows set. |
| 610-720 | 10.2-12 s | medium | He gets up and studies the swing. |
| 720-850 | 12-14.2 s | wide | "WATCH." Swing 1 (bar 7). |
| 850-940 | 14.2-15.7 s | close | His eyes track swing 2 (bar 8). "WATCH AGAIN." |
| 940-1080 | 15.7-18 s | wide | "WAIT..." He slips through right behind swing 3 (bar 9). "NOW." Lands on beat 38 (1052): meter **25%**. |
| 1080-1320 | 18-22 s | wide / close / wide | Lust walks the tilting board with heart eyes, reaches for the floating heart, steps off the end and drops into the net (1218, bar 11). "DISTRACTED." |
| 1320-1470 | 22-24.5 s | wide | Talent strolls the board, hands behind head. Anger jumps on and stomps (beat 52, 1440). The board catapults Talent into the net. "TALENT LAUNCHED!" |
| 1470-1560 | 24.5-26 s | close | Anger stomps on every beat, steaming. |
| 1560-1745 | 26-29 s | wide | Discipline walks the board. The big stomp (1689) nearly throws him: windmilling arms, one foot off. "WHOA!" |
| 1745-1815 | 29-30.3 s | cut-in, follows him | He plants both feet, bends his knees, arms out. "PLANT. BEND." |
| 1815-1994 | 30.3-33.2 s | wide, push | He rides the tilt: meter **60%** on bar 17 (1883). "RIDE IT." Anger's mega stomp throws Anger himself into the net. |
| 1994-2080 | 33.2-34.7 s | medium, spotlight | THE DROP (bar 18). Ego is 1ST and bows to the crowd, back to the course. "EGO LEADS." |
| 2080-2330 | 34.7-38.8 s | wide final stage | While Ego bows, the drum reverses (bar 19, "REVERSE!" sign, the hub arrow flips). Discipline stops at the FINAL STAGE line. "IT REVERSED!" |
| 2330-2440 | 38.8-40.7 s | close | Discipline tracks one full turn of the pad. "TRACK ONE TURN." |
| 2440-2590 | 40.7-43.2 s | drum close | The pad comes to the top on bar 23 (2547): green window arc and the dotted jump line. "THE WINDOW." |
| 2590-2760 | 43.2-46 s | wide | Ego jumps on the old timing and lands on the bare rim on beat 96 (2658). He is carried off into the net. "TOO SOON!" |
| 2760-3360 | 46-56 s | ONE WIDE, slow tracking pan | Discipline ducks the low swing at its bottom (bar 26, "DUCK."), rides tilting board T3 with bent knees ("RIDE."), waits half a beat at the edge ("WAIT..."), jumps ("JUMP!") and lands on the pad as it reaches the top on bar 29 (3212): meter **100%** at that frame. The drum halts, FINISH lights, confetti. |
| 3360-3460 | 56-57.7 s | close | Ego sits up in the net, jaw dropped. "HOW?!" |
| 3460-3600 | 57.7-60 s | medium | Discipline at the finish. "SAME COURSE. BETTER TIMING." |

Checks: `scratchpad check.ts` (bundled with esbuild) confirms that no racer overlaps a swing except Discipline's scripted hit at 443. QC stills: `node scripts/qc-stills.mjs Discipline-Adapts out/discipline-qc 0.4 <frames...>` plus `python scripts/qc-sheet.py`.
