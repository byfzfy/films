# What each AI feature needs, and what does it without outside AI

State words: **shown** = ran with real input and the result was checked. **built** = the program is there, it was not proven in a production. **open** = missing. **no** = cannot be done on this PC today.

| Feature | Outside AI today | On this PC | State |
|---|---|---|---|
| Choosing who works, changing when one fails | provider manager | the same program, no AI needed | tests shown, a real change inside a production open |
| Starting and stopping local mode | - | button on AI Team, model server under the card lock | built, button not pressed for real |
| Idea with real sources | Claude | form `idea`, 35B model, own reading of public pages | partly shown: one idea written, the run was stopped before the end |
| Story and words | Claude | forms `story`, `edit` | built |
| Plan, scenes, movement, cameras | Claude | forms `plan`, `scenes`, `correct`, `fix` from a catalogue of poses, moves and places | built |
| New poses, new sets, new characters by hand-written code | Claude | free tool loop `work` | built, weak |
| Drawing and animation (Blender, Remotion) | none needed | the same engine | shown |
| Voice English | none needed | own voices, chosen by measurement when nobody listens | shown with outside listener, local choice built |
| Voice Spanish, character voices with a mood, recording again when words are wrong | none needed | `studio/local/voices/say.py` (Qwen3-TTS) | shown: 4 lines, 2 characters, no wrong word; not used in a film yet, nobody judged the acting |
| Copying a real person's voice | - | left out, it needs that person's written yes | no, on purpose |
| Sound effects, mix | Claude writes sound.json | form `sound`, same mixer | built |
| Hearing: words and times (English, Spanish), clipping, silence, loudness, pauses, pitch, speakers, sync | Gemini | `studio/local/senses/hear.py` | shown on test files |
| Hearing: emotion, acting, taste in music | Gemini, as an opinion | - | no |
| Seeing: faults that can be measured or read | Gemini | `look.py`, Windows text reading, small vision model | shown on test files |
| Seeing: is it beautiful, is it exciting | Claude, Gemini | - | no, the local model was right in 7 of 12 |
| Independent review and before/after | Claude | forms `critic`, `proof` | built, will be compared with the Claude review |
| Covers and upload text | Claude | form `pack`, same cover programs | built |
| Knowledge of the studio | files | search over skills, lessons and good films (`studio/local/know`) | built |
| Public research (search, pages, videos) | Claude | `studio/local/web`, real data with address and time | built |
| Pages behind the person's sign-in (YouTube Studio Research, vidIQ, TubeBuddy) | Claude with the person's Chrome | - | no |
| Technical check of the finished video | none needed | `studio/editor/qc.py` | shown |
| Uploading | the person's button | the person's button | unchanged on purpose |
| Repairing the studio's own code | Claude | free tool loop `work` | not shown, not promised |

This table is changed only after a real run.
