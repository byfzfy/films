---
name: shorts-thumbnail
description: "Older skill, use youtube-thumbnail-system instead. Use to produce the 1280x720 thumbnail of a finished Short from real frames: three candidates, phone-size check, one delivered; huge outlined Bangers word + lit character."
---

> **Replaced by `youtube-thumbnail-system`** (2026-12-23). Kept for its details and for old films. Where the two disagree, the new one is right.

# Thumbnail

> **Studio system since 2026-12-22 (CLAUDE.md section 21).** Five concepts in `src/films/<film>/thumbs.json`, tall and wide, rendered with `studio/editor/covers.sh`. Component: `src/studio/Thumb.tsx`.
Pick 3 frames (hero + shadow lit by the lantern; the reversal burst; the sunrise), render stills at 1080x1920, crop/compose to 1280x720 PNG < 2 MB with 1-3 giant words (stroke 12 px `#0d0a16`, cream fill, keyword yellow). Downscale to 160 px width to check readability; keep the face/glow in the upper-left third. Follow `youtube-thumbnail-system` for scoring. Deliver only the best as THUMBNAIL.png.
