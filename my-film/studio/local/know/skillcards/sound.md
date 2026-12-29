# Card: sound

## Director rules
- Stories have NO music: only voice, sound effects and quiet background sound ("music": null in sound.json). [lesson:no-music-story] [CLAUDE.md §21]
- Phonk only in trait battles and lane Shorts, only the file the director supplied. [CLAUDE.md §21] [.claude/skills/phonk-beat-sync/SKILL.md]
- Exception for stick: a song the director uploaded (src/films/<film>/music.json). [.claude/skills/stickman-music/SKILL.md]
- Licensed recordings from studio/sound/ (manifest.json); never synthesise or download. Search with sfx.py. [CLAUDE.md §21]
- Few and soft. One or two sounds per scene: the story one, then the place one. [lesson:effects-few-soft] [.claude/skills/professional-sound-design/SKILL.md]

## Placing
- Every visible landing, joke or hit has its own sound on the same frame. Loudest moment on the contact picture, whoosh 0.1 to 0.2 s earlier. [lesson:impact-needs-sound] [.claude/skills/professional-sound-design/SKILL.md]
- A hit = click 0 to 30 ms, body 30 to 200 ms, tail to 800 ms: two recordings are usually enough. [.claude/skills/professional-sound-design/SKILL.md]
- The material must fit (bare foot on wood, sneaker on stone). A wrong sound is worse than silence. [.claude/skills/professional-sound-design/SKILL.md]
- 0.4 to 0.8 s of silence before the most important moment, background down too. [.claude/skills/professional-sound-design/SKILL.md]
- Background never stops completely; start the new place 0.2 s before the cut. Stop night sounds when the story says day. [.claude/skills/professional-sound-design/SKILL.md] [lesson:day-night-sound]
- Check a background recording for holes and levels before repeating it. [lesson:background-has-holes]
- Do not play a straining sound every two seconds; vary it. [lesson:strain-sound-rare]

## Mix
- Effects 9 dB down while somebody speaks. The voice leads. [lesson:effects-under-voice]
- Whole mix -14 LUFS, true peak -1 dBTP or lower. [.claude/skills/professional-sound-design/SKILL.md]
- After every mix read most_limiting_db; a very short click can push everything down (body-hit-05, cloth-move-01 need about -9 dB). [lesson:after-every-mix-look-at-most]

## Voice
- Our own narrator (studio/voice/narrate.py); record in one take; no pitch changes by computer. [lesson:own-narrator] [lesson:one-take] [.claude/skills/emotional-voice-direction/SKILL.md]
- Record the emotional last line on its own, softly. [lesson:last-line-alone]
- No ElevenLabs, no paid voices. [CLAUDE.md §9]

## Honesty
- Programs measure; this computer's text model hears nothing. Say who listened, or "nobody". [CLAUDE.md §21]
