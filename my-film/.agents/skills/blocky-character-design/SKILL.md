---
name: blocky-character-design
description: "Use when a film has animation: blocky / Roblox Style and people are designed or chosen: the classic blocky body with our own painted clothes, chunky hair and drawn faces, the look dictionary, telling a cast apart on a phone, showing a rule on the body, one hero across films, sheets to check them, and what is never taken from Roblox or another creator."
---

# Designing block people

## Purpose
People that look clearly like Roblox at the first glance, and that a viewer still tells apart in half a second. The body is the known one. Clothes, hair, face and story are ours.

## When to use
Before `CAST` in `world.py` is written, and when a cast looks alike. How the body bends: `blocky-rigging`. Faces: `blocky-facial-expressions`. General design rules: `character-design`.

## Techniques
**The look (decision of the director, 2026-12-23).** `BODY = "classic"` is the default of every new film; you do not have to write it. `BODY = "toon"` in `shots.py` is the older body with the big head; only the old test films use it. One film has one kind of people.

| Part | How it is |
|---|---|
| Body | wide box torso, thick box arms and legs, small round head straight on the torso, no neck |
| Hands | the end of the arm, a block. Nothing on it can spread or grip |
| Face | a flat drawing on the front of the head: black oval eyes, thin brows, one mouth. Nothing sticks out |
| Clothes | painted on the boxes, with collar, pocket, folds, cuffs and shoe soles |
| Hair and hats | chunky smooth blocks, real 3D. Also real: beard, glasses, headset, backpack, cape |

**The look dictionary** (`people.py`, `DEFAULT` holds what you leave out)

| Key | Values |
|---|---|
| `hair` | bald buzz crop swoop spikes messy curls bob long ponytail braids buns flat side grey mohawk |
| `hat` | cap beanie band crown helmet chef |
| `wear` | hoodie stripe stripes jacket suit emblem number apron coat vest scarf backpack cape badge belt skirt shorts "short sleeves" "stripe sleeves" cuffs watch beard glasses headset pocket overalls suspenders |
| `build` | big slim old |
| colours | `skin hairc top trim pants shoe sole`, and for single things `jacket coat apron tie scarf backpack cape skirt belt glove hatc hatt browc` |
| extras | `emblem` = star bolt heart (any other word draws a diamond), `boots`, `cheeks`, `eye` (size of the eyes), `head` (size of the head) |

What is different from the old body:
- `build` does little here: `big` is wider, `slim` narrower, `old` leans forward. adult, teen, kid and small change nothing.
- **A child is small through `SIZE`** in `shots.py`. On the stills of the test film Pip (.78) next to Bo (1.0) reads at once as the smaller one. A key `head` (for example 1.1) makes the head larger; nobody looked at that yet.
- The eyes are always black: `eyes` has no effect, and "earrings" are not drawn.
- `number` draws a 7 on chest and back, always a 7, and makes short sleeves. Another figure has to be made first.
- A cap, beanie, helmet or chef hat makes the hair under it short, except long, bob, braids and ponytail.
- Brows have the colour of the hair. A bald person has none unless you give `browc`.

**Order of decisions**
1. **Hair or hat first.** All bodies have the same outline, so the head is what separates people. Two people never share a hair shape.
2. **Then the big surface.** Torso and arms are the largest area of the picture: one clear colour, and one large pattern (stripe, open jacket, overalls). Small details vanish.
3. **One colour each.** The hero gets the colour that is missing in the place and in everybody else, in every scene.
4. **Light against dark**: hair and skin against the wall of the main place.
5. **One thing with a story.** A watch, a scarf that is too long. It is used in the plot, otherwise leave it out.

**A rule on the body.** The best block films we looked at show who has which rule on the body itself. Ways that exist: `trim` with "stripe sleeves", `top`, `hatc`, `skin` as a sick or glowing tone, `emblem`. Clothes are painted once per person. For a change in the middle of a scene cut to a second person entry with the other look.

**A cast**
- Short: hero, one who matters, one who pays, if needed one against. Long: up to seven faces.
- Background people may be plain. Everybody with a line needs own hair, clothes and a feeling.
- A person who returns in another film keeps look, size and seed: `CAST = dict(Name=(dict(...), 11))`. Copy the entry.

**Never**
- the Roblox logo; clothes, hair, faces or items of its catalogue; the HD faces of the rig pack;
- the rig file (`D:/studio/assets/starter-rigs/`) copied into a film, the project, a delivery or an upload. Its makers allow use in videos and forbid sharing;
- the outfit, colours and hair of another creator's hero; brand clothes. Changing one detail is not enough.

## How we do it
```python
CAST = dict(
    You=(dict(skin="#c98f64", hair="messy", hairc="#2a1c1a", top="#f2a93b", trim="#2f6f8f", wear=["stripe sleeves"]), 31),
    Mum=(dict(skin="#c08258", hair="buns", hairc="#2a1c1a", top="#6d8fb0", wear=["apron"]), 12))
# in shots.py: SIZE = dict(You=.78, Mum=1.0)
```
```
blender -b --factory-startup -P studio/blender/blocky/sheets.py -- <out.jpg> characters <film>
blender -b --factory-startup -P studio/blender/blocky/sheets.py -- <out.jpg> outfits <film>
blender -b --factory-startup -P studio/blender/blocky/sheets.py -- <out.json> check <film>
```

## Examples from our films
- `studio/blender/blockyclassic/`, a short test film with the classic body: Bo (black curls, yellow shirt with a red stripe, size 1.0) and Pip (orange ponytail, pink hoodie, purple trousers, .78). Seen on its stills of 2026-12-23 in `C:/Users/gabri/studio-cache/classic/t1/`: told apart at once, also small. Not a story and not published.
- New and old body in one picture: `C:/Users/gabri/studio-cache/classic/proof3.jpg` (upper row new).
- All clothes, hair and hats on this body: `C:/Users/gabri/studio-cache/classic/s_outfits.jpg`. From the front crop, ponytail and braids look nearly the same; curls, spikes, buns, bob, mohawk and every hat are different at once.
- On the pose sheets beside it six people stay apart by hair and shirt alone: brown swoop with blue shirt, black curls with yellow and red, orange ponytail with pink hoodie, blond long hair with violet, black spikes with a red jacket, bald with white beard and grey suit.
- Made up, lamp story: the mother wears an apron and knits a scarf; the hero wears it at the end. The liar next door is the best dressed, in a suit.

## Common mistakes
- Five people with `hoodie`, five colours. In grey they are one person.
- `build="kid"` and a size of 1.0: that is a grown person.
- A hat over the hair that made somebody recognisable.
- `big` for bad, `small` for good, glasses for clever. Give the villain a kind face and the test gets interesting.
- Many small details on the shirt.
- A cape, long hair or a backpack in a seated scene, unchecked: they can go through the chair.

## Quality checks
1. `check` names words it does not know. Since 2026-12-23 it knows pocket, overalls, suspenders, `head`, `boots`, `cheeks` and `emblem`, and it measures on the classic body: hand too short, hand in head or chest, hand under the ground, feet.
2. Shrink the sheet to 200 pixels, then turn it grey: name everybody.
3. One still in the real place and light. Warm light moves every colour towards orange.
4. Ask two questions. "What does this look like?" should be answered with Roblox. "Are the clothes, hair, colours and the story ours?" must be yes.

## Sources
- Body, painting, hair, faces: `studio/blender/blocky/classic.py`; words and old body: `studio/blender/blocky/people.py`; sheets: `studio/blender/blocky/sheets.py`
- The look the director wants: `research/roblox-style/GUIDE-KREELUX.md`; decision: top of `research/roblox-style/PROGRESS.md`
- Licences: `studio/blender/blocky/assets/CREDITS.md`
- Rule on the body: `research/roblox-style/COMPETITORS.md`, section 4

## Proven
- **Nothing with viewers: no Roblox Style film has been published** (2026-12-23).
- Seen on our own test stills only: the classic body is drawn with clothes, hair and faces from every side, and two people stay apart.

## Experimental
- Order of decisions, size of a cast and the size for children are working rules.

## Lessons learned
None from a film yet. New ones: `node studio/web/cli.mjs learn blocky "<rule>" --evidence "<proof>" --film <film>`.
