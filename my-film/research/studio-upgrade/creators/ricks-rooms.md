# How Ricks Clips builds its rooms, as a recipe for Blender

Written 2026-12-23 from local files (`D:/studio/research/videos/ricks`). Sheets: `D:/studio/research/rooms/*.png`.
**Seen** = in the frames. **Measured** = read from pixels or by feature tracking (one 11 px patch per colour, so ±10 per channel). **Guess** = my reading of how it was made; nobody outside knows. Sound: not heard here.
Take the craft, not the scenes: no bullseye rug with a sleeper and steel balls, no Menlo Park lab, no lift with sleep floors.

## What was looked at

| Video | Where |
|---|---|
| Brain (PL-Yro2meY4, 608x1080, 39.1 s) | one frame each second 0 to 38; 10 a second at 3.2 to 5.4 s and 11.2 to 13.4 s; 6 a second at 24 to 27.7 s; full stills at 1.5, 15.5, 21.5, 34.5 s |
| Bank tunnel (7dGWuCeZ8Ic) | a frame each 1.4 s; 6 a second at 2.2 to 5.9 s and 28.5 to 32.2 s; stills at 1, 4.6, 20.8, 47 s |
| Space toilet (NpRAk-5VKlo), Rails (7xS87iActkU), Night camp (R-mWVMM-LAs) | a frame each 1.5, 1.6 and 2.4 s |

## The main finding: only one of them is a "dark room"

The near-black look is the **brain** video. The bank, rail and camp videos are bright or coloured, with large areas of sky, warm wall or blue shadow. Middle brightness (0 to 255) of single frames, measured:

| Frame | Median | Darker than 26 | Brighter than 200 |
|---|---|---|---|
| Dark room, 1.5 s | 37 | 31 % | 3.8 % |
| X-ray, 15.5 s | 25 | 51 % | 1.0 % |
| Lab, 21.5 s | 36 | 37 % | 2.7 % |
| Lift with the lights out, 34.5 s | 24 | 58 % | 0.3 % |
| Vault, 20.8 s and 4.6 s | 135, 123 | 2 % | 1 to 3 % |
| Cell by day, 1 s | 134 | 1 % | 22.5 % |
| Cell block at night, 47 s | 42 | 11 % | 4.5 % |

So **"dark" means a median of 24 to 42, never a black picture**: about a third to a half is nearly black, and 1 to 4 % is really bright (bulb, plates, face). The night cell is dark but *blue*, not black: only 11 % is under 26. That is a good target for the automatic check.

## Room 1: the single-bulb room

**Layout (seen).** A box room, three planes only: back wall, wood floor, black ceiling. A round rug with rings in the middle, one chair on it, two stools at the sides (slightly cut by the frame edge in close shots), one framed oval picture at the right, one light switch at the left, a pale rail line across the wall about a third of the way down, panelling below it. Nothing else. About **8 objects**. The pattern of the rug does the work: it shows perspective, holds the light pool, and points at the character.

**Colours (measured at 1.5 s).**

| Part | Lit | Falling off | Dark |
|---|---|---|---|
| Wall (dull green-grey) | in cone `#474135` to `#594e39` | cone edge `#3e382e` | side `#07060b`, `#111111`; far right `#030308`, `#0b0d0d` |
| Panelling under the rail | `#22221d` | | |
| Rail line | `#1d1d1b` at the left | | |
| Wood floor | | `#1e130d` | `#120806` |
| Rug, light ring | `#b37f53`, `#a7744d` | `#805e42`, `#76563e` | |
| Rug, dark ring | `#453324` | | |
| Chair, lit front | `#d99b57` | stool top `#533317` | |
| Plate | `#e4e5da` | | |
| Air next to the bulb | `#f0eacc` | `#977e5d` | ceiling corner `#050409` |
| Face | `#f9e2cc` | `#e2cbb5` | edge `#d8b5a4` |
| Shirt | `#3b5788`, `#3c5b8d` | | |

Read it this way: darks lean blue-violet (`#050409`), lit parts lean orange. No pure black, no pure grey. The face is the brightest large area.

**Light (seen).**
- A bare bulb on a thin cord hangs **inside the picture**, near the top centre, behind and above the head. It is the reason for the light.
- Two different glows: a small soft halo round the bulb (about 1.5 bulb widths) and a **wide cone** opening downwards. The cone is weak: only about +50 brightness over the wall beside it, with soft edges. It is seen against the back wall, above the shoulders, and fades out before the floor.
- The floor pool is a separate thing: the rug is lit in a soft ellipse, brightest in front of the chair, dark at the back and at the front corners.
- The character is lit more than the room explains (guess: an own soft front light, or simply drawn bright). The rim of the face turns pinkish, not dark.
- The bulb drifts with parallax when the camera moves; it is a real thing in the 3D room.

**Shadows and contact (seen).** Soft dark area under the chair and stools, a longer soft shadow from the legs towards the camera, plates with a thin contact shadow. Shadows are never black: `#70462b` on the lit rug under the chair.

**Reflections (seen).** Only in small things: the steel balls mirror the rings of the rug and the bulb. The rug and wood are matt. One shiny prop is enough. In the bank video the painted cell floor has a wide soft shine from the lamp, in the last frames of the night block too.

**Texture (seen).** Wood boards have ink lines between them and light grain; the rug has faint fibre rings. The outlines of props are thin and dark (1 to 3 px at 608 wide), the outline of the character is far thicker (about 9 to 11 px). That difference is what makes the figure stand out.

**Air (seen).** A handful of tiny pale specks. No visible fog in the lower half.

**Lens.** A plate that is round looks 96 px wide and 62 px high: the camera sees that spot from about 40 degrees above; at 15.5 s about 34 degrees (measured from the ellipse). The wall meets the floor at 48 % of the height. *Estimate:* camera at the height of the sitting head or a little above, tilted down 10 to 15 degrees, a wide lens (vertical view about 55 to 65 degrees). Test against these two numbers in Blender rather than trusting the angles.

### Build it in Blender

1. Room 6 x 5 x 3.4 m, walls `#3a3f35`, floor boards `#3a2214`, ceiling almost black. World light `#08070d` at a very low strength, so nothing becomes pure black.
2. One pattern under the character: tiles, planks towards the camera, a painted court, a rug of our own design. It must have clear lines for perspective.
3. Bulb: small emissive ball, colour `#ffe9b0`, at 2.3 m, 0.4 m behind the character. Halo as a soft additive disc.
4. Spot light at the bulb, straight down, full angle 70 to 80 degrees, blend 0.8 to 1, colour about 3000 K. It makes the pool.
5. Cone: a real mesh cone with an additive gradient (strong at the bulb, zero at 70 % of the way down, soft at its edge), or a volume of low density. Aim for +40 to +60 brightness on the wall, no more.
6. Soft front light on the character only (light linking), warm, so the face lands near `#f9e2cc`. Weak violet-blue rim from behind.
7. AO or contact darkness under every object that touches the floor, tinted brown, not black.
8. Two objects cut by the frame edge at the front or side, darker than the middle.
9. Vignette: corners fall to `#03030a`, middle untouched.
10. Check: median 24 to 42; 30 to 55 % under 26; 1 to 4 % over 200; the face is the brightest large area.

## Room 2: the warm workshop (21 to 23 s)

Same light idea, different feeling: everything is pushed to orange-brown. Ceiling `#210d03`, shelves `#2d160b`, floor `#5c3a1c` lit and `#562c11` dark, face `#fdd694`. Depth comes from **rows running to one point**: ceiling beams, shelves full of small bottles, floor boards. Four or five tiny extra bulbs far back give distance. Detail is small and low in contrast, so it reads as "rich" without pulling the eye. Bands of shadow lie across the floor.

## Room 3: the prison cell, day and night (bank video)

**Day:** white block wall above, blue below, wine-red floor, one **hard bright beam** from a barred window: a straight, flat, almost white band with sharp edges, ending on the floor. The opposite of the soft bulb cone: bulb = soft, window = hard.
**Night (measured at 29.8 s):** same set, new light. Shadow is saturated blue-violet `#3a2f5d`, `#1a102f`; lit wall `#a6966a`, `#6d4523`; floor `#823a29` lit and `#40141a` dark. The light now comes **from below**, out of the glowing hole (`#fdfbbf`), with bed legs throwing long shadows. One set, two lights, two moods: this is the cheapest trick here and the one to use most.
**Night block (47 s):** deep blue everywhere, one warm lamp near the camera, a torch beam through the bars.

## Room 4: the lift (29 to 35 s)

Small box, symmetrical, red carpet to the camera, brass frame, a half-round dial above the door. The lit door is the screen for the idea: another floor slides past behind it. When the word "deep" falls, the room light goes out and everything turns blue (face `#3a4476`, carpet `#4a191f`, ceiling `#201a1f`). **Light changes on a word.**

## Diagrams and cutaways

1. **X-ray wipe (12.3 to 12.8 s).** The camera goes side-on, a thin bright cyan bar runs from head to feet in about 0.3 s, and behind it the body becomes flat blue: fill `#498db9`, line `#5d9ec9`, head `#73b3db`, brain `#ae828a` when asleep and brighter pink when awake. The room goes darker at the same time (wall `#09060a`) and only the rug keeps its light. One path is shown, from brain to hand; it glows yellow when the signal runs and is dull when it does not. No labels.
2. **The world becomes the graph (24 to 27.5 s).** A cut through water, with the character sinking in it. Depth is the scale: `#447d8a`, `#20617a`, `#214b70`, `#1b2d58`, `#091938`, `#010816` from top to bottom. Ruler at the left, four words in small capitals, a dashed band in violet for the zone that matters, a line graph that draws itself down in about 0.7 s. The camera pulls out to show the whole scale (about 1 s), then falls back in to the face.
3. **Earth cutaway (3 to 4 s and 48 s in the bank video).** The ground is cut flat like cake: street and sky in the upper third, then 4 or 5 layers, each with its own colour, ink border and pattern (gravel, dots, stones). The tunnel is lit by small lamps, the character tiny inside. It answers "where are we" in one picture.
4. **Heat colours on a real object (rails video, 32 to 38 s, and again near the end).** The rail itself turns violet, orange and yellow. No arrows needed.
5. **Impact as rings.** Thin white half circles grow from the point of the sound (17 s, 33 s).
6. **Pin board (28 to 29.5 s).** Loose ideas are cards, red thread joins them, one card gets bigger.

Rule behind all six: **the thing explained is changed in the scene; it is not covered by a chart.** Text is one to three words.

## Camera (measured by tracking, brain video)

| Moment | Move |
|---|---|
| Resting talk shots | never still: slow push of **+2 to +5 % a second**, up to +10 % when a thought builds, plus a turn of about 1 degree a second |
| 12.5 to 16 s, X-ray | +1 to +3 % a second, drifts right 0.9 % of the width a second: calm while something is explained |
| 9 to 10.5 s, 18 to 20 s | hard push, +22 to +27 % a second, 0.5 to 1 s, onto the face |
| 24 to 25 s | pull out to under half size in 1 s: shows the whole scale |
| 25.5 to 26 s, 30 to 31 s | fall in, +60 to +110 % a second |
| 37.5 to 38.5 s | pull back about 20 to 27 % a second to show the plates: the payoff |

Bank video: side drifts of 5 to 10 % of the width a second during talk, 27 % on a fast one.
View changes: mostly a **cross-blend of about 0.2 to 0.35 s** (seen at 3.9 to 4.1 s and in both bank strips, where both pictures are visible at once), not a clean cut and not a white flash. Between blends the camera keeps moving. Large turn at 18 s: about 14 degrees a second for half a second, for the shock.

## What to take, in order of value

1. One reason for the light, visible in the picture, and a check on the median brightness.
2. Character outline much thicker than the outlines of the room; face the brightest area.
3. One floor pattern with clear lines.
4. The same set lit twice (day and night, or before and after), with the change on a word.
5. X-ray wipe and "the world becomes the graph" for every idea we have to explain.
6. Always a slow push, hard push only on the word that matters, pull-out for the whole picture.
7. Darks tinted blue-violet, lights tinted orange.

## Limits

Small compressed files (608 px wide, one 360 px), so fine grain, real AO and exact fog cannot be proved. What software or lights they use is not known. The seconds listed above are the only ones looked at closely; the rest was seen as single frames.
