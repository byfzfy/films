# Sound effects library

Files: `D:/studio/assets/sfx/<source>/`. Licences: `manifest.json` (one entry per file). Tool: `sfx.py`.
State on 2026-12-22: 453 sounds (200 rubberduck (CC0), 175 Kenney (CC0), 57 YouTube Audio Library, 13 Pixabay, 8 TinyWorlds (CC0)). They were chosen by title, category and length; nobody has listened to the whole library. The CC0 sounds came from six packs on OpenGameArt (`add_pack.py` holds the picking rules).

## Use

```
PY=D:/studio/venvs/tts/Scripts/python
$PY studio/sound/sfx.py search "heavy metal gate slam" -n 5 --max-dur 4 --category impact
$PY studio/sound/sfx.py index     # after adding files
$PY studio/sound/sfx.py check     # licence entry and hash for every file; exit code 1 on a problem
```

- The score is CLAP cosine similarity (model `laion/clap-htsat-unfused`, Apache-2.0, on the CPU). A first result always exists, even when nothing fits, and a wrong sound can score 0.45. Read the title and category, and listen before using it.
- Files over 10 s are scored in 10 s windows; "best near" is the start of the best one.
- `onset` is where the level first reaches 10% of its loudest moment: use it to line the sound up with a frame.
- Levels vary a lot: from -4 LUFS (gate, clips) to -62 LUFS (Outside Night). Search prints the level: raise quiet ones in ffmpeg on a copy, and listen for noise.
- Four files are only 24 kHz, so they have no content above 12 kHz: gate, church bell, magic charge-up, stone steps.
- Copy a sound into `public/sfx/` to use it in a film. Leave the originals unchanged.

## What is in it

| Category | Sounds | Examples |
|---|---|---|
| `impact` | 78 | Impact Punch Heavy, Impact Soft Heavy (Kenney), Sub Drop, Cinematic Impact Boom, Reverberating Slam, Crash Impact Sweetener, Big Explosion Distant, Big Explosion Cut Of |
| `metal` | 71 | Impact Metal, Plate, Tin (Kenney), Chain On Metal Post, Gate-Heavy-OpenClose-WAV, Chain Jingle, Metal Door, Metal Box Falling over Rocks, metal drop, Dumps |
| `footsteps` | 54 | Footstep Concrete, Grass, Snow, Carpet, Wood (Kenney), Stone Steps, Footsteps concrete, Footsteps grit, Running On Concrete, Footstep, Footstep Plain, Footstep Wet, Footstep W |
| `glass` | 42 | Impact Glass (Kenney), Dishes, Glass, Glass B, Glass Break, Glass Fall, Glass Hit |
| `wood` | 40 | Impact Wood, Plank (Kenney), Wooden Box Open, Wooden, Wood, Wood Knock, Wood Break, Wood Fall, Wood Hit |
| `debris` | 29 | Falling Pebbles, Rocks and Boulders, Rocks On Concrete Series, Rock Hits Metal Debris, Rock Scraping On Boulder, Stones, |
| `door` | 24 | Heavy Door Close, Creak, Door Close, Door Open, Door, Door Shut, Door Opening, Key Open, Door B |
| `creature` | 18 | Monster Growl, Monster Alien Growl Calm, Monster Alien Growl Tense, Monster Alien Roar Aggressive, Howl, Monster, Roar,  |
| `human` | 15 | Thudding Heartbeat, Dream Breath, Short Breath Series, Breath, Grunt, Hurt, Ooh |
| `cloth` | 14 | Wave Cape ( Cloth in Wind ), Sail Flapping Series, Sheet Woosh Thin, Belt Handle, Cloth Move, Cloth Belt, Leather Drop,  |
| `bell` | 12 | Impact Bell Heavy (Kenney), Creepy church bell, Medium Bell Ringing Near, Bell, Gong |
| `paper` | 12 | Book close, Page Flip, Book open, Book Place, Paper |
| `whoosh` | 8 | Heavy Whoosh, Rake Swing Whoosh Hall, Rake Swing Whoosh Close, Swoosh, Golf Swing Practice, Air |
| `general` | 7 | Phone Ringing, Keyboard Typing Fast Close, Hand Claps Medium, Glass Crunch, Coins Shuffling, Sports Car Tunnel Passing,  |
| `ambience` | 6 | Soft Wind, Outside Night, Afternoon Crickets Long, Crowd Talking, Voices Murmur, Small Outdoor Gathering |
| `weather` | 4 | Light Rain, Thunder Crack, Low Thunder Rolls, Thunder |
| `fire` | 3 | Crackling Fire, Gas Lamp Flickering, Fire |
| `tear` | 3 | Cotton Rip, Sheet Rip Thin Series, Paper Ripping |
| `ui` | 3 | Pop, Switch |
| `magic` | 2 | Magic Chargeup, Magic Chime |
| `riser` | 2 | Reverse Cymbal Riser, Suspense Builder |
| `clock` | 2 | Clock Ticking, Alarm Clock |
| `drone` | 2 | Ambient Hum Pitched, Forboding Resonance |
| `water` | 2 | Splash |

## Licences

| Source | Videos that earn money | Credit | Not allowed |
|---|---|---|---|
| YouTube Audio Library License | yes | no | sharing the file apart from a video |
| Pixabay Content License | yes | no (optional) | selling or sharing the file on its own, use as a trademark, misleading use |
| CC0 packs from OpenGameArt (Kenney, rubberduck, TinyWorlds) | yes | no (optional) | - |
| Freesound CC0 | yes | no | - |
| Freesound CC BY | yes | **yes**, in the video description | using it without credit |

Never use NC or Sampling+ sounds. YouTube tracks marked "Creative Commons" need credit: note it in the manifest.
Pixabay does not guarantee third-party rights. Some of its sounds carry a small badge beside the duration that looks like a Content ID marker (not confirmed): those were skipped.

## Add a sound

1. Read the licence on the sound's own page and download it with the page's button.
   Pixabay forbids bulk or systematic copying and automated extraction: take a few by hand, with the filter "Content type: Authentic only" (no AI sounds).
2. Put the file in `D:/studio/assets/sfx/<source>/` with a clear name. Skip files over 25 MB; keep the library under 600 MB.
3. Add an entry to `manifest.json` with the same fields as the others (`sha256sum <file>` gives the hash).
4. Run `check`, then `index`.

YouTube downloads need one real click per file on the page's Download button. A scripted click made Chrome hold back every later download in that tab.

## Search test (2026-12-22, when the library had 70 sounds, first result)

| Description | First result | Score | Judged by title |
|---|---|---|---|
| heavy metallic door closing | Heavy Door Close | 0.396 | good |
| magical energy charging | Forboding Resonance | 0.412 | poor, a drone; Magic Chargeup is second (0.363) |
| large shadow emerging | Suspense Builder | 0.593 | usable, a mood and not a literal match |
| character footsteps on stone | Footsteps concrete | 0.540 | close; Stone Steps is fourth (0.421) |
| soft nighttime wind | Low Thunder Rolls | 0.477 | poor; Soft Wind is not in the first four |
| dramatic cinematic impact | Cinematic Impact Boom 05 | 0.474 | good |
| magical transformation | Magic Chargeup | 0.217 | weak |
| suspenseful rising sound | Forboding Resonance | 0.530 | poor, a drone; Suspense Builder and Reverse Cymbal Riser are not in the first four |
| fabric movement | Sail Flapping Series | 0.323 | good |
| environmental debris | Rocks On Concrete Series | 0.406 | good |

Matching the levels before scoring was tried and gave no clear gain. For wind, risers and magic, use `--category ambience`, `riser` or `magic`.

## Still missing

- A real iron gate or portcullis slam. Substitutes: Dumpster Door Slam, Reverberating Slam, Heavy Door Close, Gate-Heavy-OpenClose (open and close, loud, 24 kHz).
- Running on stone (single steps on stone, wood, wet ground, gravel, leaves and mud are in `footsteps`).
- A lantern set down on stone (substitute: metal drop), a light caption swish (Golf Swing Practice), a market (Crowd Talking, Small Outdoor Gathering), a gasp (Short Breath Series), applause (Hand Claps Medium).
- A school bell: nothing.
- Only one whoosh is described as heavy (Heavy Whoosh 06).
