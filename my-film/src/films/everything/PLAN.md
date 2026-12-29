> **Later wish of the director (2026-12-24, replaces "no music" for two moments):** "at some parts i want u to add  some music that i have uploaded before aura moment and motivation moment". Done on 2026-12-24: two songs from the director's own library lie in sound.json under "music", as a list of two moments: BLUFF from scene lampa to nobird (the drop is his step past the lamp in past1) and ETERNITY from porch to rise (drops on the first step in burst, on old and on swing). Everywhere else the film has no music. Nobody takes them out or changes them; when a scene of these moments changes its length, the drops have to stay on those pictures.

# PLAN: I Lost My 100-Day Streak. Did I Lose Everything?

Stickman, 1920x1080, 60 fps, about 550 s, no music. The film in one sentence: **a number moves in, grows until it fills his room, breaks, and he finds out that he is still the one who can run up the hill.**

Files: `storyboard.json` (what each scene shows, first and last picture), `studio/blender/everything/shots.py` (scenes), `world.py` (places, things, fields: its top lists everything), `REQUEST.md` (the director's text).
`base_world.py` and `ownfx.py` in the film folder are **our own copies** of the Short `auto12242`, made by `world.py` at first load. The Short itself was not changed.

**Fixed for every animator:** `world.py`, scene order, keys, start times, CAST, the shared poses and helpers, `LAMPCAM`. Inside a scene acting, camera and effects may become better. New poses get your own prefix. No scene uses something that another scene changes.

## Characters
- **YOU (Y)**: golden, orange scarf, small eyes, no mouth. Heavy and hunched at first, upright and light later. Doubt goes down into the neck, courage opens the chest. Never overacts.
- **DOUBT (S)**: dark violet, calm, polite, never touches him. Moves slowly and little. **Its size is how much he believes it**: 1.0 at the bus stop, small or away while he trains, 1.3 when it polishes the number, 1.45 to 1.78 at the zero, 1.3 / 1.15 / 1.1 when he starts again, .85 in the tunnel, .36 on the summit. It is always `S` with `scale`. Never a black body with a glowing line.
- **RUNNER (R)**: deep teal, long white braid, a little shorter, **taped shoes** from her first scene. Even steps, calm face. Never speaks.
- **DAY 1 (P)**: pale, see-through, new shoes, no belt. Only at the lamp in memory, both, swing.
- **FRIENDS**: F1 blue with cap (sofa left), F2 red with headband (left sofa arm), F3 green with headphones (sofa right). Middle seat is his. They are never angry.
- **Child**: small orange figure at the back window of the bus, in `child` and `oh` only.

## Places and light
| place | light |
|---|---|
| room | cold blue morning at the zero; rain-blue before dawn; warm gold from the number while it grows; grey after it breaks |
| kitchen | one warm lamp over the table; cold when only the phone lights him |
| busstop | wet dusk, lit shelter and bus; clear morning in toast, oh |
| road | rain, street lamps, wet reflections |
| hill | the broken lamp is the only landmark; rain, fog, wind, clear |
| stairs | one weak bulb; the door is the brightest thing |
| canal | frost, then fog; low sun behind the water |
| den | warmest place of the film |
| depot | cold work light, one turning yellow light |
| tunnel | cold tubes; the hill at the far end |
| summit | blue, sunrise, and grey when he has missed it |

## Camera
- He runs to the RIGHT, camera on the street side (y minus). Exceptions with a reason: child, tunnel (behind him), chase, ridge (in front), summit from behind.
- Standard: chest height, slightly from the side, figure 25 to 45 percent of the height. Low when something is bigger than he is; high only for bed, book, umbrella.
- Push in only when a decision is near; pull back only when something has become different. Never three push-ins in a row after your work: turn weak ones into `hold`.
- Orbit three times: polish (quarter), half (half), orbit (the big one). Rack: farhill, alarm, bench, thumb. Same picture on purpose: turn = newshoe = flash; `LAMPCAM` in lamp1, lampa to lampd, past1, memory, swing; bus1 = toast; edge = rise; sun = gone; w95 to w99; puddle = mem3.
- Match cuts: turn to newshoe, mwork to mfriends to msleep to mrun, thumb to press, foot to puddle. Slow motion only in again0, burst, orbit, both.

## What always stays the same
- Shoes in the **RIGHT** hand, phone in the **LEFT** hand. At the bin he looks LEFT, the bin is left of him.
- Shoes: new until day 58; used from lampd; **left one opens in `split`**, taped from `wind` until the end.
- Running belt from day 2; not on day 1 (wetrun to finger) and not on the way to work (toast).
- The number: small 1 beside the clock, 71 on the chair, 84 on the night table, 99 being polished, 100 fills the room, cracked and grey after the zero, red 0 in his hand, dark when the phone lies on its face. On the summit only "DAY 1" on the phone.
- Runner's seat is the left one, his is the right one.
- Colour: grey-warm before, blue and orange in training, more gold with the number, none at the drain, full gold in the comeback.

## The three moments that deserve the most work
1. **open to turn, and drain1 to tower**: the breaking number and the shadow that grows.
2. **burst to swing**: rain, the orbit, the tunnel, and both of them at the lamp.
3. **sun to gone, and rise to view**: the sunrise he misses, and the same sunrise when he looks.
