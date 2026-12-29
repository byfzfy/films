# Production State

Read this first when resuming. Updated: 2026-12-13.

## Directive
Master Directive V3, the "Cinematic AI Film Studio". It was pasted by the producer on 2026-12-13. Summary:
- Upgrade the pipeline: tools, 28 skills, and audio and video self-review.
- Build four style prototypes (A: 3D blocky, B: anime cel 3D, C: pro 2D, D: stylized 3D movie) of the same Wemmbu and Eggchan scene.
- Deliver one combined showcase video plus one HTML director report.
- **No full 10-minute film until the producer approves a style.**

## Hardware (measured 2026-12-13)
- CPU: AMD Ryzen 7 5700X, 8 cores / 16 threads.
- GPU: NVIDIA RTX 5060, 8 GB VRAM, driver 616.64, Blackwell sm_120. Needs PyTorch cu128.
- RAM: 32 GB.
- Disk: C: 104 GB free; D: 81 GB free. Heavy files go on `D:\studio`.

## Tools found
| Tool | Path / version | Status |
|---|---|---|
| Node | v24.14.1 | OK |
| Python | 3.11.0 (`python`) | OK |
| FFmpeg / FFprobe | `C:\Users\gabri\Downloads\new\ffmpeg\bin` | OK |
| Blender | 5.2.3 candidate, `C:\Users\gabri\Downloads\blender-5.2.3-candidate+...\blender.exe` | headless test pending |
| Blender MCP | `mcp__Blender__*` tools (deferred) | not tested |
| Kokoro TTS | `tools/piper/venv` (kokoro-onnx 0.6.1) + `tools/kokoro` | working, current voice engine |
| Gemini | Antigravity CLI `%LOCALAPPDATA%\agy\bin\agy.exe -p` (Gemini CLI personal sign-in retired) | images proven in another project; audio/video canary pending |
| Codex | codex-cli 0.172.0, ember-codex MCP (defaults to another project) | films project entry pending |
| Obsidian | obsidian MCP tools available | vault "Cinematic Film Studio" pending |

## Studio venv
`D:\studio\venvs\audio`, which holds torch cu128, librosa, scipy, opencv, faster-whisper, pyloudnorm, psutil and scenedetect. Install started 2026-12-13. Leave `tools/piper/venv` alone: Kokoro works there.

## Backup
`D:\studio\backups\my-film-2026-12-13`
- Holds 995+ files (1.03 GB). node_modules and venvs are not included.
- `EXPORTS.sha256` covers every export, and every checksum verified OK.
- Git is NOT usable. The repo root is `C:\`, with no commits. Never `git add`.

## Verified results
- **Audio mastering bug confirmed.** Old exports peaked above 0 dBTP:

  | Export | Loudness | True peak |
  |---|---|---|
  | wemmbu-youtube | -14.2 LUFS | +0.7 dBTP |
  | far-toon-youtube | -16.0 LUFS | +0.6 dBTP |
  | again-youtube | -12.6 LUFS | +0.8 dBTP |
  | rbd-10s | -11.1 LUFS | +0.5 dBTP |

  - Fixed in `scripts/yt-export.mjs`: two-pass linear loudnorm to -14 LUFS / -1.5 dBTP at 48 kHz, which prints before and after.
  - AGAIN re-exported: -14.1 LUFS, -1.1 dBTP.
- **AGAIN (2:30)**:
  - Re-rendered with the clothed `ToonFigure` rig (`src/components/ToonFigure.tsx`). Outfits: Ember in a hoodie, Pip in a raincoat, Echo hooded.
  - Preview sent to the producer.

## Next steps (exact)
See TASKS.md.

## Update 2026-12-13 (late): prototypes delivered
- 4 style prototypes of "The One Who Stayed" (18 s): `D:/studio/renders/stayed_{A,B,C,D}.mp4`.
- Combined showcase: `D:/studio/showcase/showcase_raw-youtube.mp4` (-14.1 LUFS / -1.3 dBTP). Rebuild with `bash D:/studio/showcase/build.sh`.
- Director report: `studio/reports/director-report.html` (rebuild with `studio/reports/build_report.py`).
- Voices: Wemmbu v2, Eggchan v3 (Gemini: clearly distinct, 8/10).
- New docs: INSTALLATION_REPORT, QUALITY_STANDARDS, CHARACTER_BIBLE, ASSET_MANIFEST, REVIEW_HISTORY. Obsidian: `Cinematic Film Studio/`.
- **WAITING: the producer picks a style.** Do not start the 10-minute film before that.

## PRODUCER DECISION (2026-12-18)
- Style chosen: **C (2D characters, Remotion) with 3D backgrounds** (Blender-rendered environments behind the 2D characters). The producer liked the sound.
- The producer said "stop": no further work until asked. Next time: plan the hybrid (3D background plates from Blender + 2D characters in Remotion) before the 10-minute film.
