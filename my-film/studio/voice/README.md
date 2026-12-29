# Our narrator
An original designed voice (nobody real is copied): young, warm, energetic American English. Made by Qwen3-TTS VoiceDesign (Apache-2.0) on this PC, no internet, no cost.

| File | Job |
|---|---|
| `director.json` | who the narrator is, and how each mood sounds (speed, energy, pauses) |
| `narrate.py` | does everything: record, check, blind test, write the files |
| `gen_whole.py` | records the whole story in one take, so the voice stays one person |
| `gen_same.py` | long stories: more than 200 words are recorded in parts, every part from ONE reference recording (one take ends after 112 seconds). `narrate.py` does this by itself. `src/films/<film>/voice_ref.json` `{"film": "other film"}` takes the narrator of another film |
| `cut_whole.py` | checks words, cuts into lines, tightens pauses, writes `voice.json` |
| `gen_design.py`, `gen_cbx.py`, `assemble.py` | line-by-line recording with Qwen or Chatterbox |

**Replace one line:** `cut_whole.py <film> --final <take> s4=D:/path/other.wav`
**Keep every other line exactly as it is:** add `--only s4`. Test the new line first in context (the two lines before it + a pause + the new one), at equal loudness: `studio/tools/listen.mjs`.
**Faster or slower:** add `--speed 1.05` (pitch stays the same).
**Good to know:** about 4 minutes per one-minute take on the RTX 5060, 5.2 GB graphics memory. Close other heavy programs first.
