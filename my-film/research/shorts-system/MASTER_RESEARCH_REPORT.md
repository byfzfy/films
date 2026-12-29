# MASTER RESEARCH REPORT: Rick's Clip, Day One Films, Varkynyt (collected 2026-12-19)
Free sources only: yt-dlp metadata and downloads, ffmpeg/librosa/faster-whisper analysis, rea-video (Apache-2.0), own viewing. No paid API, no vidIQ credits. Nothing was uploaded or changed on any channel.

## How the work was done
Six independent agents: for each channel one agent used a manual forensic protocol ("/reverse-video" does not exist on this PC, so this stands in for it) and one used rea-video. Per channel the intended set was 5 most recent + 5 most popular Shorts (deduplicated). Selection: `raw/selection_2026-12-19.json`.

| Channel | Intended | Decoded | Why short |
|---|---|---|---|
| Rick's Clip | 10 | 7 | 3 videos blocked by HTTP 403 (incl. the #1 at 36.7M) |
| Varkynyt | 10 | 10 | none |
| Day One Films | 10 | **1** | 9 blocked by 403; the Shorts tab lists only 3 Shorts |
Handle note: `@dayonefilmsofficia` returns 404; channel id UCUWG17RpxXBZ4avKIqPX6CQ was used.

## Headline findings (see CHANNEL_COMPARISON.md for detail)
1. **None of the three channels uses character-modelled 3D.** Rick's Clip = 2D doodle characters in a camera-moving 3D-style world; Varkynyt and Day One = flat 2D. The "3D look" that works is the **world, light and camera**, not the character mesh.
2. **The hook is frame 0**, always (image + voice/caption/counters together).
3. **Structure beats polish:** paradox -> pivot -> escalation -> late reversal -> payoff (Rick's); template + music-drop twist (Varkynyt); time-skips + loop (Day One).
4. **Length that hit:** Varkynyt's hits are 35-49 s; Rick's 60-65 s. Single idea each.
5. **Audio:** Rick's masters at -14 LUFS with a fast narrator; Varkynyt masters at ~-4 LUFS (clipped, +2 dBFS peaks): not to be imitated.
6. **Packaging:** curiosity-gap or accusation titles; serial templates; Varkynyt/Rick's use almost no description/tags.
7. **Cadence:** a daily batch of one template drove the biggest numbers; long gaps coincided with drops.

## Tool verdicts
- rea-video: good for stems, ASR, captions, cut and camera detection; **wrong on production-method labels** (called 2D "3D" or "code render", flat-colour content "live action"); needs human/vision review. 3-3.5 GB RAM, 3-7 min per video. Keep it as a scaffold, not as a judge.
- Manual protocol (ffmpeg + librosa + faster-whisper + eyes) found the real structure on all channels but is slower and depends on sample quality.

## Confidence and limits
- High: Varkynyt template and audio facts (10/10 decoded). Medium: Rick's Clip structure (7/10, #1 missing). Low: Day One production (1 video).
- No retention curves, CTR or impressions were available (only public view counts and replay heatmaps); all retention claims are inferred.
- Downloads were 608x1080 re-encodes; hex colours are estimated by eye.
- Two disagreements between agents are flagged in `RICKS_CLIP_ANALYSIS.md` (music bed, render engine).

## Decision for our system (research -> pipeline)
Use **Blender for character/prop/set assets (GLB)**, **Three.js (R3F) inside Remotion for the lit 3D world, camera-as-animator, physics and VFX**, and Remotion for timing, captions, audio and final mix. This matches the one thing all three channels share (camera/lighting/world as the production value) and the only thing the director forbids is stick figures, which we avoid by modelling real 3D toon characters. See PRODUCTION_PIPELINE.md and ANIMATION_MASTER_GUIDE.md.
