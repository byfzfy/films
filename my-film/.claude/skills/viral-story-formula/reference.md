# Evidence and older details behind the story formula

Moved out of SKILL.md on 2026-12-23. Numbers are public YouTube numbers or our own Studio, with the date of reading.

## Where this comes from
Read or watched 2026-12-22. What creators say is their claim; what we saw ourselves is marked "observed".
- Observed, frame by frame plus transcript: three Zack D. Films Shorts, 38 to 59 s, 1.8M to 5.8M views within two days ("The Wrong Wallet", "Why Santa Stopped Eating Cookies", "What Happens When You Push A Long Pencil?"). No title on screen, 1 to 3 word captions, one centred subject, a new shot about every 1 to 2 s early on. Wallet is the only second-person story, and its last line is the twist. It is a very large channel, so its views do not prove the structure works for a small one.
- Remi, "How I Make People Watch My Shorts" (vXmPnwIoJa4): jump straight in instead of announcing, and too many moving things at once lost viewers.
- "how to get retention SO HIGH" (DHjR3HpA0PI): muted and sound-only tests, hook must set up the payoff, payoff in the last sentence, escalate, add emotion.
- "how to get swipe rate SO HIGH" (3ZGwY1YAa1U): cut dead time, do not give the best part away first.
- Think Media (XcTzxw9JAnM, first two thirds read): broad topics, a before and after.
- Tested for Creators (Hhx-O7f_N7A): idea test, spark, do not chase dead Shorts.

## Evidence
| Video | Views | What it does |
|---|---|---|
| Varkyn (66K subs) "Mentalities Stuck In Prison: Who Escapes First?" 35 s | 30.9M | 4 stacked lanes, one question on screen all 35 s, same trap, water rising, each mindset solves it differently, two characters transform, warm light when they escape |
| Varkyn "Stuck In A Corridor: The Shredder" 42 s | 4.3M | same layout, a growing danger from the left, exits at different times |
| Varkyn "Who Stops The Train?" 34 s (flop, 178K) | 178K | same lanes, but opens mid-chaos, then resets at 2.5 s, and the goal is hard to read |
| MindsetEvolving (28K subs) "Who did you guess to win?" 45 s | 14.9M | one unbroken climb, camera follows, question gone by 1.5 s, one rival drops out every 5 to 6 s, the winner turns back to help the last one |
| MindsetEvolving, five other Shorts | 15K to 63K | one hit does not lift the rest |
| Miko (116K subs) "What If You Wore 1,000-Pound Weights for 10 Years?" 14:52 | 8.4M in about 2 weeks | see Long videos |
| Ours: "Who Wins in 10 Shots?" 19 s | 1.6K | best "stayed to watch" (74.6%) and 112% watched: lanes + live score + question |

So the layout is not the secret. **The trap is.** Hits: you understand the danger in one second, it keeps getting worse, and every rival has a different plan.

## Older film kits (kept for repairs of old films only)
- Battle example: `studio/blender/freezer/lanes.py` + `src/films/freezer/`. One-arena Short: `studio/blender/friends/floor.py` exports `heads.json`, so name tags follow the heads.
- 3D story films before 2026-12-22: `studio/blender/toonrig.py`, `studio/blender/storykit.py`, `studio/blender/lies/`, voices `scripts/pick-voice.py`, timing `scripts/film-timeline.py`.
- Doodles over the picture: `src/films/lies/Doodles.tsx`.
- Child voices of older films: refs `life-kid.wav`, `life-mia.wav`, lifted to about 205 Hz (boy) or 290 Hz (small girl) with `scripts/kid-voices.py`.

## Traps already hit
- Blender drops shear when you set `matrix_world`. Use the `put()` parent-inverse trick for flat shadows.
- "Left" and "right" must match the viewer's left and right.
- One-word voice lines ("Ivy?") come out garbled. Use at least two or three words.
- A fade written as `(t - a) / 6 - cl(...)` never goes out. Clamp the first part too.
