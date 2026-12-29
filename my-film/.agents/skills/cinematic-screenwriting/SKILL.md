---
name: cinematic-screenwriting
description: "Use when writing or revising a story, beat sheet, script, voiceover or dialogue for a studio film (2-3 min shorts or the longer showcase), including line lengths that TTS can perform and the lines.json format consumed by kokoro_cast.py and chatterbox_cast.py. Produces the beat sheet that must pass the story approval gate before any animation."
---

# Cinematic screenwriting

## Output files
- `studio/<film>/story.md` - logline, beat sheet, script.
- `studio/<film>/lines.json` - dialogue for TTS: `[{"id":"sc3-eggchan-07","who":"eggchan","text":"...","emotion":"fear"}]`
  (`who` must be a key in `VOICE_LIBRARY.json`: wemmbu, eggchan, halastair, spoke, null, clownpierce, narrator).

## Logline test
"When <inciting event>, <character> must <goal> or else <stakes>." If you cannot fill all four, the story is not ready.

## Beat sheet for a 2-3 minute short (30 fps, 3600-5400 frames)
| beat | % | ~seconds (of 150) | must contain |
|---|---|---|---|
| Hook | 0-2% | 0-3 | an image or line that raises a question |
| Setup / normal world | 2-15% | 3-22 | who, where, what they want |
| Inciting incident | 15% | ~22 | the thing that breaks normal |
| Rising complications | 15-60% | 22-90 | 2-3 escalating obstacles, each worse |
| Midpoint turn | 50% | ~75 | new information flips the goal |
| Low point | 70-75% | ~110 | the worst moment, stillest shot |
| Climax | 75-92% | 110-138 | the choice that shows character |
| Resolution + button | 92-100% | 138-150 | new normal + one last laugh/sting |

Each beat gets: objective, who wants what, what changes (value shift + / -).

## Script format (inside story.md)
```
SC3. INT. WORKSHOP - NIGHT                         [frames 1800-2700]
Lantern light. The egg on the table ticks.
EGGCHAN (whisper, fear)
  It's... moving.
WEMMBU (O.S.)
  Eggchan? You okay in there?
```

## Writing for synthetic voices (verified on 36 Kokoro takes, 30 PASS)
- 4-14 words per line. Longer lines flatten; split them.
- Kokoro has no emotion control: emotion comes from **pace and punctuation** - "..." = pause,
  "!" = energy, short sentences = urgency.
- After a name in an urgent line put an ellipsis: `Wemmbu... run!` Without it Whisper heard
  "Wemmbus run" and the take failed.
- Invented names must be in `VOICE_LIBRARY.json` pronunciation/hotwords or ASR checks fail.
- Avoid numbers and symbols in dialogue; write them as words.

## Dialogue craft
- Subtext: characters rarely say the feeling. "It's fine." over a shaking hand beats "I'm scared".
- Every line either reveals character, raises stakes or gets a laugh. Cut lines that do none.
- One idea per line; the reaction shot does the rest.
- Distinct voices: give each character a verbal habit (short / formal / jokes) consistent with the voice library notes.

## Fan-made rules
Wemmbu, Eggchan, Halastair, Spoke, Null and ClownPierce are real creators' personas: write
original stories, nothing defamatory, no impersonation of the real people, label the film fan-made.

## Story approval gate (blocking)
Deliver to the producer: logline, beat sheet table, full script, estimated runtime.
Do not start boards or animation until the producer says the story is approved; record the quote
and date in the decision record (`cinematic-reasoning`).

## Self-check before submitting
- [ ] Hook works with sound off (visual question) and with sound on.
- [ ] Every scene has a turn.
- [ ] Runtime estimate: words / 2.5 per second for dialogue + action time.
- [ ] lines.json validates (ids unique, `who` exists, no line over 14 words).
