# Review History

Every review below has a saved report file. Gemini scores are one AI opinion (perception only); measured numbers come from our own tools.

| # | Date | What | Reviewer | Result | File |
|---|---|---|---|---|---|
| 1 | 2026-12-13 | AGAIN film (old baseline) | Gemini video | story 5, lip sync 1, animation 2 | studio/reviews/gemini-again-video-r1.md |
| 2 | 2026-12-13 | AGAIN video technical | video_report.py | 2 black dips, 4 frozen spans (86–94 s, 141–148 s) | (console, see PRODUCTION_STATE) |
| 3 | 2026-12-13 | Old exports loudness | ffmpeg ebur128 | all peaked above 0 dBTP, so the fix went into yt-export.mjs | PRODUCTION_STATE.md |
| 4 | 2026-12-13 | Voice audition, Kokoro (36 takes) | speech_check.py | 30 PASS; the failures were names | D:/studio/voice/audition |
| 5 | 2026-12-13 | Voice audition, Chatterbox (24 takes) | speech_check.py | 17 PASS | D:/studio/voice/audition_cb |
| 6 | 2026-12-13 | Blind engine test (X=Kokoro, Y=Chatterbox) | Gemini audio | naturalness 5.4 vs 6.8, so Chatterbox for acting | studio/reviews/ |
| 7 | 2026-12-13 | Scene mix r1 | audio_report + Gemini | -16.0 LUFS / -1.5 dBTP PASS; Gemini: voices 3/10, emotion 2/10, foley 2/10, "same voice" | studio/reviews/gemini-stayed-mix-r1.md |
| 8 | 2026-12-13 | Scene takes v2 (stronger emotion) | Gemini audio | best takes 7–8/10 naturalness, 7/10 emotion; still "not clearly different people" | studio/reviews/gemini-scene-takes-v2.md |
| 9 | 2026-12-13 | Eggchan voice v3 (bm_lewis + am_adam) | Gemini audio | **clearly different: yes**; 8/10 naturalness, 8/10 emotion | studio/reviews/gemini-eggchan-v3.md |
| 10 | 2026-12-13 | 3D prototypes A/B/D r1 (540 frames each) | video_report.py | no issues on any of them | D:/studio/renders/vrep_*.json |
| 11 | 2026-12-13 | Combined showcase r1 | video_report + audio_report + Gemini | -14.1 LUFS / -1.3 dBTP; frozen and silent only on the title and end cards (deliberate). Gemini overall: A 3, B 3, C 5, D 6. Strongest: D. C best lip sync (7) | studio/reviews/gemini-showcase-r1.md |
| 12 | 2026-12-13 | Fixes from #11 | (re-render) | D: fire flicker ±15%, exposure down, moon rim, sparks away from camera, wider shot 2, corner dots hidden. C: firelight on characters | showcase r2 |

## Lessons learned (feed into skills)
- Synthetic voices: identity comes from the Kokoro blend and acting comes from Chatterbox exaggeration. Two characters need **different timbre families** (British/deep versus American/light), not just different blends.
- Fire light in EEVEE: keep flicker under ±15%, or bloom clips skin to white.
- Gemini long checklists fail headless. Short perceptual prompts work.
- 2D viseme lip sync beat 3D RMS jaw flaps. Port visemes to 3D shape keys next.
