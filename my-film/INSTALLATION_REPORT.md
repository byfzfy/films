# Installation Report (2026-12-13)

Everything below was installed or found **and then tested on this PC**. The "Test" column says what was actually run.

## Hardware
Ryzen 7 5700X (8C/16T) · RTX 5060 8 GB (Blackwell sm_120) · 32 GB RAM · C: 104 GB free · D: 81 GB free.

## Tools

| Tool | Where | Test | Result |
|---|---|---|---|
| Node 24.14.1 + Remotion | project | Studio on :3000; renders of AGAIN and Stayed-C | OK |
| FFmpeg / FFprobe | `D:\studio\tools\ffmpeg\bin` (9.1, reinstalled 2026-12-22 with winget Gyan.FFmpeg) | loudnorm two-pass, ebur128, xstack | OK |
| Blender 5.2.3 LTS RC | Downloads (portable) | headless EEVEE cube (13 s); 3 prototypes × 540 frames (about 3–4 min each at 720p) | OK |
| Python 3.11 venv `D:/studio/venvs/audio` | torch 2.11 cu128, librosa, scipy, opencv, faster-whisper, pyloudnorm, psutil, scenedetect | CUDA matmul on sm_120; Whisper CPU int8 | OK (Whisper on CPU: cublas64_12 missing for CUDA) |
| Venv `D:/studio/venvs/tts` | chatterbox-tts 0.1.7 (MIT) on torch 2.11 cu128 | 24 audition takes plus scene takes; 3.7–3.8 GB VRAM peak | OK (pip warns about the torch 2.6 pin; generation verified) |
| Kokoro-onnx 0.6.1 (Apache-2.0) | `tools/piper/venv`, model in `tools/kokoro` | 36 audition takes; identity reference clips | OK |
| Gemini (Antigravity CLI `agy`) | `%LOCALAPPDATA%\agy\bin\agy.exe` | audio canary (words and tone correct), video, image reviews | OK for perception; timestamps unreliable |
| Codex CLI 0.172.0 | PATH | version check only | found; not used in this pass |
| Obsidian MCP | MCP tools | see PRODUCTION_STATE.md | — |

## Rejected / not installed
- **F5-TTS:** weights are cc-by-nc-4.0, so rejected (non-commercial).
- **Gemini CLI personal sign-in:** retired by Google. Use agy instead.
- No paid APIs were activated. No admin rights were used.

## Known quirks
- agy headless reads only files under its cwd, so the wrapper runs it from the file's folder.
- Long checklist prompts make it ask for a "command" permission, which is auto-denied. Keep prompts short.
- Blender 5 compositor: the tree is a node group. Glare options are input sockets. A broken tree gives black frames, so `add_glare` removes itself on failure.
- Robocopy exit code 1 means success.
