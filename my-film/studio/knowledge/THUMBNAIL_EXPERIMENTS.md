# Thumbnail experiments
YouTube mostly shows Shorts without the cover (feed), so covers matter on the channel page and in search. We have no click-rate data for our covers yet: "no data".
| Date | Video | Concepts | Chosen | Why | Result |
|---|---|---|---|---|---|
| 2026-12-22 | What If Shadows Could Fight? (v2) | night, ran away, who saved you, one lamp, fight; plus the old title cover as a baseline | **YOUR SHADOW RAN AWAY** | First in 4 of 4 blind rounds at phone size (270 px wide), Gemini. Average place: ran away 1.0, who saved you 2.25, old title cover 3.5, fight 4.5, night 4.75, one lamp 5.0 | no data (not posted) |

**What the reviewer said (4 rounds):** a big frightened face, fire against blue, and one event that is easy to see win. Backs turned to the viewer, dark shapes on a dark background and no human face lose, even with better lettering: three of our five new covers placed behind the old one.
**Rule for the next cover:** one face with a clear feeling, one impossible thing happening to them, warm against cold colours, two to four words that name the event.

**Tools:** `studio/covers/make.py <film> <outdir> [id]` (Blender picture, Bangers lettering, colour, shade, outline and shadow in PhotoCraft; saves PNG and layered PSD). `node studio/covers/rank.mjs <out.json> <rounds> <covers>` ranks them blind at phone size and reads the words back, which is also the spelling check.
