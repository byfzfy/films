# Local senses: eyes and ears of the studio, no outside service

| File | Does |
|---|---|
| `ask.mjs` | stands in for agy.exe: `node studio/local/senses/ask.mjs [--add-dir D] -p "<prompt with file paths>"`. Exit 0 = answer on stdout, exit 2 = no answer (stderr says why, stdout empty) |
| `look.py` | measured facts of pictures and video (sequences), key pictures with times, text by Windows OCR. `--ask "..."` hands over to ask.mjs |
| `hear.py` | measured facts of sound: `python -I studio/local/senses/hear.py <file> --json [--script f] [--lang en\|es] [--events 1.2,3] [--tags]` |
| `vlm.mjs` | the one door to the vision model: llama-server :8791 if it runs with vision (no lock), else Ollama with the card lock, unloaded afterwards |
| `ocr.ps1` | Windows OCR (en-US) |
| `tests/run.py` | planted faults and false alarms (`--model` also asks the vision model); files go to `C:/Users/gabri/studio-cache/senses-tests` |
| `tests/model_only.mjs` | the vision model without measurements (`STUDIO_EYES` picks it) |
| `tests/contract.mjs` | the callers' questions, answers read with the callers' own regexes |

## What an answer is worth
- **measured**: black, frozen (1.2 s or more), pure magenta, flat picture, flicker, small text, cuts; clipping, silence, loudness, hum, words, language, script differences, pitch, pauses, voice over background, offset to given times, speaker count. Trust these.
- **model opinion** (qwen3.5:4b): descriptions, design and review notes, cover order. Weak: see RESULTS.md. It gives **no scores**: score places say "not measured". In take pairs only measured faults decide. In SCENE answers a model opinion never gets more than `sure 5`, so it can only become a "look"; measured faults get 9 or 10.
- **not measured**: how human a voice sounds, acting, emotion, whether music fits. Sound answers come from code, never from a language model, and say so in `how`.

## Models and licences
| Use | Model | Licence | Where |
|---|---|---|---|
| pictures | Ollama `qwen3.5:4b` (`STUDIO_EYES` changes it) | Apache-2.0 (model card huggingface.co/Qwen/Qwen3.5-4B, read 2026-12-28) | 3.1 GB on the card |
| words, language | faster-whisper `small` (multilingual, was already in the cache; `STUDIO_WHISPER=medium`) | MIT (card of Systran/faster-whisper-small, read 2026-12-28) | CPU |
| music and sound tags | `laion/clap-htsat-unfused` (already on D:) | Apache-2.0 (card read 2026-12-28) | CPU |
| speaker count | `Wespeaker/wespeaker-voxceleb-resnet34-LM` ONNX, 26 MB, `studio-models/wespeaker` | CC-BY-4.0 (credit Wespeaker), read on its page 2026-12-28 | CPU |

Downloaded for this: 26 MB.

## Time and memory (measured on this PC, 2026-12-28)
- One ask: sound receipt or tone 5 to 12 s; music 12 to 18 s; 2 voices compared 23 to 40 s; covers, design sheet 6 to 8 s; take pair 20 s; review sheet 36 to 47 s. The first vision question after a while adds about 20 s of model loading.
- Vision: 1.4 s per picture once loaded (first 7 to 25 s), 3.1 GB of graphics memory. `qwen3.5:9b`: 2.3 s per picture (first 10 to 145 s), about 6 GB, no better (see RESULTS.md), so it is not the default.
- Eight sound questions at once: 47 s, 6.5 GB of RAM.
- Sound and facts run on the CPU; no graphics memory.

## Settings
`STUDIO_ASK_SECONDS` own time limit (230) · `STUDIO_SCENE_SECONDS` model time for scene faults (200) · `STUDIO_EYES`, `STUDIO_EYES_MB` · `STUDIO_WHISPER` · `STUDIO_GPU_LOCK`.

Switching the studio tools over: `INTEGRATION.md`.
