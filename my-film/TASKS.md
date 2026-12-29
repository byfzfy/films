# Tasks (Master Directive V3)

Status: [x] done and verified, [~] partly done, [ ] not started. Never tick without evidence.

## Start sequence
- [x] 1. Inspect the existing project
- [x] 2. Back up to D:\studio\backups\my-film-2026-12-13 (sha256 verified)
- [x] 3. Detect hardware (PRODUCTION_STATE.md)
- [~] 4. Install and test tools (INSTALLATION_REPORT.md)
  - [x] Studio venv (torch cu128 on sm_120, librosa, opencv, faster-whisper)
  - [x] Blender 5.2.3 headless EEVEE: 3 × 540-frame prototypes rendered
  - [ ] Blender MCP connection test (needs the Blender GUI open with the add-on; not done)
  - [x] Chatterbox TTS (MIT): benchmarked, 3.8 GB VRAM, about 1.3x real time
  - [x] F5-TTS rejected (cc-by-nc weights)
- [x] 5. 28 skills in .claude/skills (check_skills.py: ALL CHECKS PASS; helper scripts each run once)
- [x] 6. cinematic-reasoning skill (part of the 28)
- [x] 7. Character voices for all 7 roles (VOICE_LIBRARY.json). Wemmbu v2 / Eggchan v3 confirmed distinct by Gemini
- [x] 8. Audio review A (audio_report.py), B (speech_check.py), C (Gemini canary + reviews)
- [x] 9. Video review tools (video_report.py)
- [x] 10. Render config: one Blender job at a time, Remotion --concurrency=2, 720p 3D drafts
- [~] 11. Gemini via agy: working. Codex: CLI found, no films project entry yet
- [x] 12. Obsidian notes in the "Cinematic Film Studio/" folder of the open vault (8 notes)
- [x] 13. Four style prototypes A/B/C/D, same scene (D:/studio/renders/stayed_*.mp4)
- [~] 14. Capability demos: walk, sit, faces, lip sync, night/fire lighting, sparks and mix are shown inside the scene. No separate run, day-light or big-VFX demos yet
- [x] 15. One combined showcase video (D:/studio/showcase/showcase_raw-youtube.mp4)
- [~] 16. Review and fix: r1 reviewed (video, audio, Gemini); r2 fixes rendered for C and D. r2 not yet re-reviewed by Gemini
- [x] 17. HTML director report (studio/reports/director-report.html)

## Waiting on the producer
- [ ] Pick a style (A/B/C/D or a mix). Only then plan the 10-minute film.

## Next after the style choice
- Port visemes to 3D mouth shapes (if a 3D style wins)
- Emotion-specific voice references (laugh, whisper, shout)
- Designs for Halastair, Spoke, Null and ClownPierce
- Codex films project entry; Blender MCP GUI test
