# Shot plan: superhuman strength

Written 2026-12-22, before any animation. Story and voice are finished (`script.json`, `voice.json`, 45.5 s of speech). `studio/blender/strength/world.py` and `film.py` are written but were never run in Blender: expect small errors there and fix them.

## What to write
`studio/blender/strength/shots.py` with `poses()`, `SHOTS, GAP, HEAD, TAIL, HP, TEAR, EVENTS`, `sh()`, `ev()`, in the same way as `studio/blender/shadow/shots.py`. Then `src/films/strength/render.json` (model: `src/films/shadow2/render.json`; composition `Strength-Short`, plate `life/strength.mp4`, audio `public/audio/strength-mix.wav`, deliver `out/strength-final`).

Format: `sh(at, key, set, look, cam, act, **extra)`. `at` = 0 or (segment, word, offset). `cam` = [(0..1, position, target, lens, roll)]. `act` = {actor: [(t, pose, x, y, facing degrees[, transition])]}. Facing 0 = right, 180 = left, -90 = to the camera. Pose coordinates: x forward, y left. Y = you (scale .95), G = the little girl (.62).

Extra fields film.py understands: `car=dict(a, x, sh, sq)`, `grab={actor: (weight, "under" | "hood" | "bump" | "handle"[, hands])}`, `kit=dict(p, a, walk, k, look, tilt, on, in, shut)`, `jack=dict(x, y, h, on, pad, len)`, `arrows=[(name, length keys, start, (dx, dz), thickness)]`, `rings=[(t, "spine" | ("knee", i) | ("foot", i), size)]`, `sweat=(n, t0, t1)`, `puff`, `slide=1`, `shiver={n: amp}`, `lab=dict(a, pull, hot, sh)`, `hit, hitk, blur, noant, nogs, focus, fstop, stop, hand, raw`.

## Known error to fix first
In film.py `grip_at` / `frames` always give hand 0 the +y grip. For somebody facing 180 (left) the hands then cross. Swap the two grips when the actor faces left.

## Where things are
- The back wheel is at x = 2.35, so the front bumper is at x = 0. Camera mostly front-left, three-quarter view, 4.5 to 6 m away.
- Car held overhead: car angle about .80, hero x about .85, facing 0, grip "under" ends at about x .95 to 1.15, z 1.6 to 1.8.
- Standing under the bumper (s10, s11): facing 180, car angle .18 to .55, hip x about .9, grip "bump".
- Grabbing low: hero x about -.45, pose with hip .55 and lean .7.
- Pushing: hero x about -.55, grip "hood"; then the feet slide back into a belly flop (hip x about -1.0).
- After the car drops the hero is thrown back to x about -.6.
- Kitten size k .52 to .55 (the car leaves .22 m), at x about .42, y about 0, seen under the bumper.
- Jack handle end is .87 m behind and .74 m high at h = .6: right for the girl.

## 25 shots: when, name, picture
1. s1 start, `hold`: FIRST FRAME = the car overhead, trembling, the hero proud and shaking.
2. "lift", `flexface`: one-handed show-off, close.
3. s2 "only", `drop`: knees buckle, the car falls, hit at about .62 s.
4. "The", `noodle`: arms like noodles.
5. "completely", `normal`: the whole body, knees knocking.
6. s3, `kitten`: the kitten under the car.
7. "stuck", `looks`: the hero peeks under.
8. s4, `grab`.
9. "pull", `pull`.
10. s5, `lab`: the drawing of an arm, muscle, tendon, joint.
11. "joint", `joint`: close.
12. "elbow", `lab2`: a big arrow against a small arrow.
13. s6, `elbowlook`: a deadpan look at the elbow.
14. s7, `push`.
15. s8, `back`: two arrows of the same size.
16. "shoes", `slip`: the feet slide, faceplant.
17. s9, `soles`: arrow pointing down.
18. "Not", `flex`: flexes while sliding slowly away.
19. s10, `under`.
20. "stand", `stand`: MUSIC DROP.
21. s11, `spine`: rings run spine, knees, feet.
22. "two", `feet`: small feet, the kitten next to his shoe.
23. s12, `girl`: she walks up. "car", `jack`.
24. s13, `pump`: she pumps with one hand. "works", `free`: the kitten walks out.
25. s14, `end`: the kitten sits on his head. "superpowers", `loop`: he lifts again; the last picture is the first picture.

## Rules
No injuries, no wrong-way joints, no numbers for when something breaks, never say one part always fails first. No standing still and pointing, no frozen moments, no one-frame flips, nobody vanishing, nothing passing through anything. Everybody keeps moving. Strain = arrows, trembling, sweat, faces and comedy. Labels HAND, ELBOW, TENDON are added later in Remotion, in Bangers. Faces and text stay out of the bottom 22 % and the right 12 %.
