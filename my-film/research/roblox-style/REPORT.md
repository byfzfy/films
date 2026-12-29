# Report: Roblox Style

Checked against the files on 2026-12-23, last look at 23:16. Nothing was uploaded, published or bought.

**In one line:** Roblox Style is open and draws real videos with sound and captions, but only two tests of 10 and 11 seconds prove it. No full video exists.

**Measured** = a program counted it. **Judged** = somebody looked. **Not checked** = nobody knows yet.

## Asked, state, proof

| Nr | Asked | State | Proof, and what is missing |
|---|---|---|---|
| 1 | Study both ZIP files | Done and tested | Notes in `PROGRESS.md` and `GUIDE-KREELUX.md` |
| 2, 3 | Choice on the Create page, Normal stays the default | Done and tested | Looked at on PC and in phone size |
| 4 | The choice controls the whole production | Partly | Tested with stand-in programs (238 good). Never with a real full video |
| 5 | Short and long, Normal and Roblox | Partly | Both Roblox shapes were rendered at 60 pictures a second. A run of all four was still going on at 23:16 |
| 6 | Competitors | Partly | 8 channels, 13 films, only single pictures, no sound (`COMPETITORS.md`) |
| 7, 8 | Stories and openings | Partly | Ten-beat story and others are in the skills. Not proven with viewers |
| 9 | Block people | Done and tested | `studio/blender/blocky/`, seen in real frames |
| 10 | Movement | Partly | Walking, lifting, giving, sitting work. Covering the face and lying down are weak |
| 11 | Places | Partly | Many finished places with pictures. Since 2026-12-24 also swimming, a walking crowd, a cut-open house, a map from above and a person who breaks into blocks (`blocky/more*.py`, 22 test scenes). Looked at in strips, not yet used in a real film |
| 12, 13 | Light and camera | Done and tested | Seen in both test films |
| 14 | Voice first, timed words | Done and tested | 6 of 6 caption words found by the check |
| 15 | Storyboard | Partly | Works inside the production steps. Not seen in a full Roblox video |
| 16, 18 | Safeguards and quality control | Partly | All checks good except "length", because they are short tests. A half-covered face is not always reported |
| 17 | Editing | Partly | Only seen in short tests |
| 19 | Use **both** engines | Partly | Blender is used. The Three.js engine works in tests, but has the old look and no sound, and makes no Roblox Style films |
| 20 | Roblox ideas every morning | Partly | Built. The first real run is 2026-12-24 at 4:00 |
| 21 | Free research, own tags | Partly | Built. Not proven with a finished Roblox video |
| 22 | 13 skills | Done and tested | All 13 exist. Two still name an old sky picture |
| 23 | Generate makes everything | Partly | **Never run in Roblox Style** |
| 24 | Badges and filters on the website | Done and tested | Tests good. Not on a real iPhone |

## 1. Everything implemented

- Block people with clothes, hair, 24 drawn faces and planted feet.
- Block places, 12 light moods, weather, water, fire and other effects.
- A Roblox Style card on the Create page, with badges and filters.
- 13 skills, and 7 more channels that are followed.

## 2. Parts taken from each ZIP

| Package | Used | Not used |
|---|---|---|
| Roblox Animation.zip (Three.js) | Ideas only. Its code has no licence text | Its code, and 18 sounds without a clear licence |
| Kreelux (Blender guide) | Story in ten beats, shot list, light rules, check lists, rig advice | 24 pictures a second and paid voices, because our rules differ |
| Roblox Starter Rigs (your own download) | The body shape | The pack's Roblox faces. We draw our own |

- **The ten free sounds of the first ZIP are allowed, but they are not used.** They are not in our sound library and in no film.
- The rig may be used in videos, also commercial ones, but never shared. It stays outside the project, in `D:/studio/assets/starter-rigs`.
- The skies in use were painted by our own program. One free cloud picture gave the shapes.

## 3. Skills created or improved

- 13 skills: story production, character design, rigging, animation, environments, cinematography, lighting, storytelling, facial expressions, rendering, competitor research, quality control, audience retention.
- Nothing in them is proven with viewers.
- To correct: `blocky-lighting` and `blocky-environments` say the warm look uses a downloaded sky. The engine uses our own `evening_gold`.

## 4. Website changes

- Choice of style under the format, badges, filters, and research for the chosen style.
- If the Roblox body file is missing, the style closes. It never changes to Normal in secret.
- **Fault found and repaired:** Generate for me lost the chosen style. auto12232 and auto12233 were started before the repair. Both are Normal, and nobody can say whether you picked another style.

## 5. Engine improvements

- Feet stand on the real floor height. Things stay in the hand. Riders move with their vehicle.
- Sitting down, a box on the lap and small things in one hand were repaired.
- New effects: water, wave, lava, fire, steam, lightning and more. They were checked in still pictures only.

## 6. Actual rendered examples

| Film | Size | Length | Watch |
|---|---|---|---|
| Street, two people | 1080x1920, 60 a second | 11.5 s | `out/roblox-style-test/WATCH_COPY.mp4` |
| Living room, three people | 1920x1080, 60 a second | 10.3 s | `out/roblox-style-test/WATCH_COPY_WIDE.mp4` |

- **Judged from frames:** clear, warm, easy to read as block people. Some lamps are cut off at the edge of the picture.
- The captions of the two films do not look the same.
- The engine changed after these two videos (18:25 to 18:35, and 22:28). They were not drawn again.

## 7. Performance measurements

| Film | Pictures | Drawing time | Pictures a second |
|---|---|---|---|
| Street, tall | 688 | 329 s (whole run 363 s) | 2.09 |
| Living room, wide | 616 | 403 s (whole run 434 s) | 1.53 |

- Two equal runs of an older test differed by 28 %. The reason is unknown.
- **Estimate:** 60 seconds of video need about 30 to 41 minutes of drawing. A crowd of 12 costs about 0.05 s more for a picture (measured once).

## 8. Verification results

- Size, 60 pictures a second and sound track: measured, correct.
- Loudness -14.0 and -13.8: measured, good.
- No doubled and no frozen pictures: measured.
- "Length" fails in both, because they are tests of about ten seconds.
- Website test of the styles: 238 good.

## 9. Remaining limitations

- No full video has been made through the new version yet, and none in Roblox Style.
- **The Roblox terms pages could not be read. The rules for monetised videos are unconfirmed.** Please clear this before you publish.
- Nobody heard any sound. It was only measured by software.
- No test on a real iPhone.
- Gemini has no credits, so nobody else judged the films.
- The middle of some long reference films was not seen.
- Weak: covering the face, lying poses, a phone shows its edge and not its screen, normal-size people do not fit the school chairs.

## Repaired on 2026-12-24

- The side from which a person is lit depended on the picture that was drawn first. In one walking scene the difference was 22 degrees. Now it is 0 in all 37 cases that were measured.
