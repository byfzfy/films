# Plan: What If Your Body Adapted to Everything That Hurt You?

Read `storyboard.json` for every scene (first and last picture), this file for the rest. Places, things and extra fields: top of `studio/blender/everything2/world.py`. Common poses and helpers: `shots.py`. Nobody changes world.py, the times, the keys, the order or CAST.

## People (no faces: head, back and hands act)
| who | look | how he or she moves |
|---|---|---|
| **Y** You, 17 (12: `scale .84`, 14: `.92`) | amber, orange scarf, dark glove on the RIGHT hand, watch on the left wrist | the stronger he is, the less he moves: straight, slow, no wasted gesture. At the lake fast and useless. After the grip small, bent, shaking |
| **YK** You as a child (6: `scale .94`) | amber, big head, orange scarf, bare hands | quick, curious, always a bit off balance |
| **J** Juno, 17 | sea green, red bobble hat | quick, then stops dead to write; looks at people, not at things |
| **JK** Juno as a child | the same, small | shakes with laughter, stamps her feet |
| **G** Grandpa | slate blue, flat cap | bent back, slow careful hands, everything takes one breath longer |
| **A B C D** | dull colours | background, never the brightest thing |

Amber belongs only to him. **The hat is the only red thing in the film.**

## What stays the same
- **Right hand = scar hand** and it is on the camera side when he faces right. Child: bare. From `fire` on: glove, until `gloveoff`. After that bare to the end.
- Scar: a pale half ring across the right palm. Field `ache` makes it brighter. It never shines before `twitch` except weakly in `mark`, `hides`, `ache`.
- **Shore, past and light are left. Deep water, current and Juno are right.** Everything loose in the water drifts right.
- Notebook in Juno's left hand, pencil in her right. After `crack` it lies on the ice.
- Grandpa's cap: on his head until `twocups`, on the hook from `onecup` on.
- Hat: Juno wears it until `crack`; it floats in `slab` and `hatby`; she is without it from the first water picture to the end.
- The stove's light gets thinner with every feeling he loses (`fire` 1, .7, .4, 0) and comes back at the end.
- One picture that returns three times, camera never changed: **THE GRIP** (`edge`, `grip`, `again`), his arm from the left, hers from the right.
- Same camera: `twocups`/`onecup`; `cry`/`beg`/`f3` place; `stove`/`f1`; `snow`/`f2`; `leaves`/`f4`; `begs`/`gone`; `winter`/`rain`.

## Places and light
| place | light |
|---|---|
| lake | white, grey-blue evening; `six` a bright day; `backs`, `shakes` dusk with the first star |
| under | nearly black blue; columns of light under the holes on the left, dark on the right |
| kitchen | warm orange stove against a blue window. Morning, evening, night, cold sun, winter, spring |
| attic | blue night; daylight for the bed |
| garden | summer green, then flat white winter |
| gymhall | pale daylight, dull |
| fire, school, city, shopwin | the hero years: loud light (fire, storm, sun, screens), he stays calm in it |
| clinic, medals | cold, too tidy |
| yard | white and black, he is the only colour |
| porch | one street lamp, blue snow, grey morning |
| birch | white trunks, dusk |

## Camera
- Eye height of the person who feels: children 0.9 m, Y 1.4 m, on the ice 0.4 to 0.9 m.
- Side view is the normal case, he looks right. We go behind him only when he is alone with a thing (page, mirror, column).
- **Hold** when somebody hides something or a feeling is gone (cup, eggs, watch, name, empty, good). **Push** only when he understands. **From high above** only for alone (`where`, `tiny`) and for lying (`snow`, `backs`). **Orbit** twice: `dance` (happiest) and `dark` (loneliest).
- No white flash, no fade at the start. Dark is allowed, unreadable is not: the head must stand against something lighter.

## Movement
- Arms swing against the legs. Hands do not wave back and forth without a reason. Only `church` and `birch` use `stick_mocap`, all other scenes have `mocap=0`.
- Never walk straight into a run: 0.1 s pause between them (`runs`).
- Things leave a hand only when the body is already in the next pose.

## The three moments that get the most work
1. **`hand`**: her hand under the ice near us while he smashes the wrong place. It decides whether people stay.
2. **`gloveoff` to `grip`**: 26 seconds without a word. The hand leads, the body follows; brighter means nearer.
3. **`again`, then `sip` and `good`**: the grip from the other side, then two blankets, one cup, a burnt tongue, a real pause.
