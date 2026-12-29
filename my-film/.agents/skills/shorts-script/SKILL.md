---
name: shorts-script
description: "Use to write the narration and beat sheet of a 45-60 s Short: paradox hook in the first sentence, pivot by 6 s, escalation, reversal on the music drop, punchline last word, loop or payoff; 170-215 words; one idea; Kokoro-friendly wording."
---
# Script skeleton (from Rick's Clip + Varkynyt evidence, inferred as causal)
- 0-3 s: paradox/accusation sentence + image already moving. Example: "Every flame casts a shadow. This boy climbed a thousand stairs to escape his."
- ~6 s: pivot line starting "You see," that reframes.
- Escalation with numbers that appear as an in-world counter (STEP 0464).
- Reversal at the music drop (35-45 s): the rule of the world flips (here: a shadow cannot exist without light).
- Last 10 s: payoff action then a quotable last line; end card repeats the first line so the Short loops.
- Word budget: ~190-215 wpm for Rick-style; our Kokoro `bm_george` at speed 1.07 gave 45 s of speech for 150 words with pauses for the drop.
- Write numbers as words when spoken ("four hundred"), Whisper will transcribe digits; captions come from Whisper word timings (`scripts/gate_words.py`).
- Run `hookscore.py` of yt-script and keep the first line <= 14 words.
