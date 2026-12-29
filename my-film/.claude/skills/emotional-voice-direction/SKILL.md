---
name: emotional-voice-direction
description: "Use when a line must be acted: our own narrator and character voices made on this PC (studio/voice/narrate.py, Qwen3-TTS), moods, stress, breath, pauses, two people talking, choosing takes by blind listening, keeping the same voice, and fixing one line. Older engines (Kokoro, Chatterbox) are in voice-generation."
---

# Directing the voice

## Purpose
One person who means what they say, the same person from the first word to the last.

## When to use
When the script is ready, when a line sounds flat or wrong, and when a character gets a voice.

## Techniques
1. **Say what the person wants,** not the feeling: "wants to sound as if nothing happened" plays better than "sad".
2. **One performance.** Record the whole story in one go; single lines glued together sound like different people.
3. **Mood per part** (`mood` in `script.json`), and a short note `act` for a special line.
4. **Curve.** Start at 6 of 10, one line at 10, the last line at 3. The quiet line after the loud one is the strong one.
5. **Stress one word per sentence.** Put it at the end of the sentence by writing it there.
6. **Punctuation leads:** full stop = thought is over, comma = breath, "..." = does not want to say it.
7. **Pauses:** 0.15 to 0.3 s after a number, 0.3 to 0.6 s before a truth. After the last line nothing.
8. **Breath** before a big line and after running; keep the ones the take gives you.
9. **Two people:** the answer comes 0.1 to 0.25 s after the question, faster in a fight. Clearly different pitch and speed.
10. **Children sound like children.** The voice must fit the age in the picture.
11. **Three words or more.** Single words come out garbled.

## How we do it
```
python -X utf8 studio/voice/narrate.py <film> 4                                                   # records 4 whole takes, checks every word, blind listening, writes voice.json
D:/studio/venvs/qwen/Scripts/python studio/voice/act_transfer.py <film> 3 f2b,i1a                  # better acting for single lines, same voice
D:/studio/venvs/audio/Scripts/python -X utf8 studio/voice/polish.py <film>                        # cuts slivers of words, adds the pauses from "beats"
```
The narrator and all moods are described in `studio/voice/director.json`; how to replace one line in `studio/voice/README.md`. Characters of a series have a permanent voice (`studio/series/mommy/voices.json`).

Backup engine Chatterbox (exaggeration / cfg / temperature): calm .45/.5/.75, sad .4/.35/.7, whisper .3/.35/.7, relief .55/.45/.8, happy .75/.45/.85, determined .65/.4/.8, fear .85/.35/.85, urgent .9/.3/.85, anger .95/.3/.85. Kokoro only changes speed: sad .88, whisper .85, calm 1, urgent 1.15.

## Examples from our films
- A small lie: `src/films/fallup/script.json`, line `f2b` "My hands are cold.", `act`: "Too quick, casual, a small lie."
- Longest pause on the truth: `j2` "The rope was never tied to the house." then 0.6 s, then "It was tied to her."
- Three-word answer: `h5` "Boilers don't slip."
- Last line alone and quiet: `src/films/shadow2/script.json`, `s13`.

## Common mistakes
- Every line at full feeling.
- Changing the pitch by computer to get another character or more feeling. Pitch is acting.
- Mastering that makes a good take thin: raw takes won our blind tests.
- Keeping a line because the program understood it. Understood is not the same as good.
- Imitating a real person's voice. Never.

## Quality checks
- Every word: the recorder checks itself and writes `voice_report.json`; the finished film is checked by `studio/editor/qc.py`.
- Blind listening, even number of rounds, order swapped: `node studio/tools/listen.mjs D:/studio/<film>/listen.json 4 a.wav b.wav`.
- Questions to a listener: who is speaking, what do they want, which word is most important?
- Always write who listened. Claude does not hear.

## Sources
- `studio/voice/README.md`, `studio/voice/director.json`
- Own listening tests with Gemini, 2026-12-22 (table in `studio/knowledge/AUDIO_EXPERIMENTS.md`)

## Proven
- Whole-story takes and our own narrator: 8.67, 9.0 and 9.0 of 10 in Gemini listening tests. Not yet judged by viewers.
- Acting moved from a designed take to the permanent voice for lines that were flat.

## Experimental
- The exact pause lengths, and "say what the person wants" compared with naming the feeling.
