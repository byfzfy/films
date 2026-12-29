# Gemini video review 2026-12-14-04-03
Files: C:/Users/gabri/OneDrive/Escritorio/films/my-film/out/obsession_preview_v3.mp4

Reviewed [obsession_preview_v3.mp4](file:///C:/Users/gabri/OneDrive/Escritorio/films/my-film/out/obsession_preview_v3.mp4).

### Previous Review Verification
- **Correct DAYS LATER math:** **Partially fixed.** `Day 5 -> 15 DAYS LATER -> Day 20` (00:19–00:21) is accurate. However, `Day 59 -> 40 DAYS LATER -> Day 100` (00:29–00:31) visually reads off by 1, and `Day 183 -> 10 DAYS LATER -> Day 200` (00:38–00:40) visually reads off by 7 because the fast counter cuts before the viewer can register Day 60/190. Day 20→50 and Day 102→150 also jump 30–48 days with no card.
- **Opaque cards:** **Fixed.** Stat cards now have solid dark fills that block background stars and bricks (though placement still collides with towers/lampposts).
- **No grey figure:** **Fixed.** Motivation desaturates while walking off-screen at 00:22 and does not reappear by his dead tower.
- **Readable captions with backing:** **Not fixed.** Zero captions or speech lines have backing plates; white text collides directly with bright brick walls throughout.
- **Clear 7s in numbers:** **Fixed.** All `7` glyphs (`78`, `77`, `179`, `DAY 57`, `3,714`, `7,340`, `7,343`) are crisp and unmistakable.
- **Quieter music through collapse/blanket:** **Partially fixed (insufficient).** The lead synth briefly ducks/low-passes at 00:41–00:42, then heavy pounding bass and synths surge right back up from 00:43 to 00:50, crushing the emotional beat and fighting the voice line.
- **Shatter on the collapse:** **Audio only / Visually missing.** A glass-shatter SFX plays at 00:41, but there are zero visible shards, brick debris, cracks, dust, or impact shake on screen.
- **Discipline not standing on Obsession:** **Not fixed.** At 00:47–00:48, Discipline's legs still clip directly across Obsession's head, peaking in a bizarre floating splayed-leg pose right on top of his face at 00:48.
- **Camera tilting up to show the overtake:** **Fixed (with sync bug).** The camera tilts up cleanly at 00:52 to reveal both tops, but Discipline's tower is already taller at `7,333` vs `7,340`, and then freezes at `7,343`.
- **Lower ground line:** **Not fixed.** The grass line still sits ~24–25% up from the bottom, leaving nearly a quarter of the vertical frame as an empty brown dirt slab.

---

### Director Scores (1–10; 8 = Professional TV Quality)
- **Character design:** 4/10 — Generic neon-glow stick figures with uniform noodle limbs and no distinct silhouette or personality traits beyond color.
- **Character consistency:** 6/10 — Proportions and palettes hold across shots, though arms stretch inconsistently and clip through props/characters.
- **Environment:** 4/10 — Flat vector hills, perpetual starry night across multi-day spans, and a massive featureless brown dirt void filling the bottom quarter.
- **Animation quality:** 3/10 — Stiff procedural arm-flapping on frozen torsos/legs with zero weight, anticipation, brick-placing contact, or follow-through.
- **Facial expressions:** 4/10 — Basic brow/mouth swaps read clearly, but Obsession shows no progressive exhaustion (eye bags, twitch, strain) between Day 1 and Day 153 beyond one pasted sweat drop.
- **Body language:** 3/10 — Rigid A-poses, awkward arched-back "resting," plank-stiff collapse limbs, and a floating jumping-jack hover over Obsession's head kill physical acting.
- **Camera:** 5/10 — Good shot variety and a solid Day 201 tilt-up, undermined by dead lower-frame space, edge-clipped limbs, and static multi-second holds.
- **Lighting:** 5/10 — Nice brick glow and Day 201 sunrise, but "Everything else went dark" (00:26–00:29) still leaves the sky and blue tower brightly lit.
- **VFX:** 3/10 — Limited to outer glows and a sweat drop; the pivotal Day 200 collapse has zero shatter debris, dust cloud, crack lines, or screen shake.
- **Storytelling clarity:** 6/10 — The allegory reads easily, but broken math/logic (score rising while sleeping, frozen score while building, visual overtake before numeric overtake) breaks trust.
- **Emotional impact:** 4/10 — The blanket beat has heart on paper, but blasting music, plank-stiff collapse, clipping legs, and flat TTS delivery drain the payoff.
- **Editing:** 5/10 — Clean 60s macro arc and outro, dragged down by a 4-second dead freeze on the collapse, abrupt time jumps, and rushed day ticks before title cards.
- **Lip sync:** 1/10 — Non-functional: generic static O-mouth flashes out of sync at 00:16–00:22, and Discipline's mouth stays completely shut while speaking at 00:49–00:50.
- **Sound-picture sync:** 4/10 — Shatter SFX and overtake chime roughly hit cues, but bricks have no placement foley, glass SFX mismatches stone/body collapse, and loud music swamps dialogue.

---

### Concrete Defects & Fixes
- [approx 00:00] Day 1 opens with Obsession's counter already at `78` while his tower only shows ~15 bricks -> Start Day 1 near `0`–`1` (or clearly frame as late Day 1) and keep brick growth visibly synchronized to count ticks.
- [approx 00:00–00:51] Ground line sits ~24–25% from the bottom, creating a huge empty brown dirt void -> Drop the grass line to ~10–12% from the bottom (or add rich foreground/underground detail if reserving Shorts UI safe space) so characters and towers own the frame.
- [approx 00:00–00:09] Obsession's arm waves against the wall without holding a brick while bricks pop on independently, and all three builders have frozen torsos/legs -> Add a held brick in hand, slight torso lean/knee bend, and timed contact keyframes so each brick snaps in on hand contact.
- [approx 00:04–00:15] Days tick from Day 1 to Day 4 under an unchanging starry night sky -> Animate a subtle day/night sky cycle (dawn, dusk, night) so the passage of days reads visually rather than only via text.
- [approx 00:12, 00:24, 00:36] Discipline's right arm repeatedly clips directly through the lamppost head -> Reposition lampposts further left/right or constrain Discipline's build arm arc within clear horizontal bounds.
- [approx 00:13–00:15] Discipline's brick counter climbs (`166 -> 174 -> 182`) while he is resting and his tower is completely static; his slumped pose looks sick/nauseous rather than rested -> Freeze his counter during the rest beat and animate a relaxed sitting/stretching or sleeping pose with gentle breathing.
- [approx 00:16–00:19] Obsession's counter freezes at `362` for 4 full seconds while he is actively slapping bricks on Day 5 -> Keep his counter incrementing continuously during his rant so visuals match "never stopped."
- [approx 00:16–00:22] Lip sync uses a single static circle mouth out of time with speech, and TTS voice delivery is flat -> Map basic phoneme mouth shapes (`M/B/P`, `E/I`, `A`, `O/U`, rest) to audio amplitude/syllables and add vocal performance variation.
- [approx 00:21] "MEH... TOMORROW." caption has no backing and collides directly over Motivation's bright green brick wall -> Add a semi-opaque dark rounded pill/speech-bubble backing behind all captions and dialogue, placed clear of towers.
- [approx 00:22] Motivation's walk-off animation has kinked, tangled legs with no contact/passing stride -> Replace with a proper 4-pose slouching walk cycle (contact, down, passing, up) with trailing arms.
- [approx 00:22–00:23] Unannounced 30-day jump from Day 20 to Day 50 (and 48-day jump from Day 102 to Day 150 at 00:32–00:33) -> Either insert brief time-jump cards or use a fast visible day-ticker montage so time skips feel deliberate.
- [approx 00:26–00:29] "EVERYTHING ELSE WENT DARK." lacks backing (colliding with red bricks) and the blue tower/purple sky stay brightly lit -> Dim the sky, hills, lamppost, and Discipline's tower into deep silhouette/vignette as the line plays, and add a dark backing plate to the caption.
- [approx 00:29–00:31] Cuts from visible `DAY 59` to `40 DAYS LATER` to `DAY 100` (looks like 59+40=99) -> Hold cleanly on `DAY 60` for at least 0.3–0.4s before cutting to `40 DAYS LATER`.
- [approx 00:31–00:34] Obsession shows no progressive fatigue at Day 100–153 beyond one sweat drop, and his left arm stretches/clips into the red wall at 00:32 -> Add darkened under-eye bags, subtle body tremor, heavier slouch, dimming red glow, and clamp arm reach to the wall edge.
- [approx 00:35–00:37] Obsession's disembodied red arm pokes in and out of the far right frame edge during Discipline's shot -> Widen spacing between characters or adjust camera crop so off-screen builders don't bleed into the frame.
- [approx 00:36–00:38] "DISCIPLINE? SAME PACE. EVERY DAY." overlaps directly onto the bright blue brick tower -> Add a dark semi-opaque caption backing bar centered clear of the tower.
- [approx 00:38–00:40] Rapid day counter last reads `DAY 183` before cutting to `10 DAYS LATER` -> `DAY 200` (reads as broken math) -> Land and briefly hold on `DAY 190` before the `10 DAYS LATER` card (or change the card to match the exact last readable day).
- [approx 00:40–00:41] Collapse has zero visual shatter (only a floating brick disappears and a mismatched glass-break SFX plays), and Obsession falls into a rigid horizontal plank with four stiff parallel limbs -> Animate a staggered knee-buckle collapse into a crumpled heap, replace/layer glass SFX with a heavy body thud + falling brick shatter, and add visible brick shards, dust puff, and 3–4 frames of camera shake.
- [approx 00:40–00:45] `OBSESSION 7,340` stat card teleports over the lamppost pole and overlaps his head, while the shot holds completely frozen for 4+ seconds -> Anchor the card cleanly above his fallen body away from the lamppost, add subtle shallow breathing/fading glow/slow camera push-in, and trim the dead hold to ~2 seconds.
- [approx 00:43–00:50] Loud pounding bass and distorted synths surge back in immediately after the collapse and blast underneath the blanket scene and dialogue -> Strip the aggressive beat out completely at 00:41; hold near-silence with only soft ambient pad/piano (-18 to -24 dB below VO) until the sunrise swell at 00:51.
- [approx 00:47–00:48] Discipline walks directly over Obsession's head and hovers in a splayed jumping-jack pose on top of his face while a rigid blue capsule pops onto him -> Stop Discipline beside Obsession's shoulder/torso (clear of his head), animate him kneeling/leaning forward to drape a soft cloth blanket that settles with a slight fold, and remove the scratchy clatter audio artifact at 00:47–00:48.
- [approx 00:49–00:50] Discipline speaks "Rest. I'll keep building." with a completely closed, unmoving mouth, and the unbacked white text sits directly over the bright white-blue tower -> Animate lip sync on his face, place the caption inside a dark backing pill/bubble clear of the tower, and duck the music underneath his voice.
- [approx 00:51–00:52] Top captions/scores overlap both towers without backing, and at 00:52 Discipline's tower is ALREADY visually taller than Obsession's while his score is still behind (`7,333` vs `7,340`) -> Place the comparison scoreboard inside a clean dark header pill and delay the winning top brick placement until the exact frame the counter crosses `7,341` on Day 201.
- [approx 00:53–00:55] Discipline's score and tower freeze completely dead at `7,343` for 2+ seconds right after overtaking -> Keep bricks steadily stacking upward and the counter ticking past `7,343` through the fade-out to prove his pace never stops.
- [approx 00:58] Dark blue text "DISCIPLINE BURNS LONG." has low contrast against pure black -> Brighten the blue luminance (e.g., light sky/cyan-blue) to match the legibility of the white line above it.

