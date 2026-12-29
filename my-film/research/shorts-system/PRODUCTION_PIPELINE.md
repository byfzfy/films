# Production pipeline (Windows, RTX 5060 8 GB, 32 GB RAM; measured 2026-12-19)
| Stage | Tool | Command / file | Output |
|---|---|---|---|
| Research | yt-dlp, ffmpeg, librosa, faster-whisper, rea-video | `.claude/skills/video-research/collect.py`, `D:/studio/venvs/{audio,reavideo}` | `research/shorts-system/` |
| Music | director MP3 + ffmpeg + librosa | cut `-ss 66.5 -t 60`; `beatmap.json` | `public/music/gate_favela_cut.wav`, `MUSIC_LICENSE.md` |
| Voice | Kokoro (offline) + ffmpeg loudnorm + faster-whisper | `tools/piper/venv/Scripts/python scripts/make-gate-voice.py`; `scripts/gate_words.py` | `public/voice/gate-*.wav`, `src/films/gate/words.json` |
| Assets | Blender 5.2.3 headless | `blender -b --factory-startup -P studio/blender/gate/build_char.py -- D:/studio/blender/gate` | `public/models/{ember,echo}.glb` |
| World + camera + VFX | Three.js/R3F in Remotion | `src/films/gate/{timeline.ts,Scene.tsx,GateShort.tsx}`, `src/three/*` | composition `Gate-Short` |
| Stills | `npx remotion still Gate-Short out/x.png --frame=N --gl=angle` | contact sheets with ffmpeg hstack/vstack | QC |
| Render | `npx remotion render Gate-Short D:/studio/renders/gate_raw.mp4 --gl=angle --concurrency=2 --crf=16` | | raw MP4 |
| Master | ffmpeg two-pass loudnorm -14 LUFS, TP -1.5 | `scripts/gate_master.sh` | FINAL_SHORT.mp4 |
| Deliver | 5 files | `out/gate-deliver/` | MP4, thumbnail, title, tags, description |

## Benchmarks (measured)
- Still incl. bundle start-up: `--gl=angle` 36 s, `swangle` 89 s.
- 40 frames 1080x1920 incl. start-up: concurrency 1 = 28 s, 2 = 18 s, 3 = 15 s.
- Full-render time and RAM for the 1800-frame Short: see PRODUCTION_STATE.md (filled after the render).
## Rules
One render at a time, concurrency 2 default; heavy outputs in `D:/studio`; python via `python -X utf8 -I` (insert script dir in `sys.path` when importing siblings); never publish.
