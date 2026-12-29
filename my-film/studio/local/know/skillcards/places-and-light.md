# Card: places and light

## Choose the place
- First look in the 18 finished rooms (studio/blender/rooms/README.md). Build a new one only when none fits. [CLAUDE.md §25] [studio/blender/rooms/README.md]
- Three questions: what happens here, who lives here, what must the story break, hide or reach? [.claude/skills/environment-design/SKILL.md]
- Three depths: something near at the edge, an empty stage 2 to 3 m deep for the people, a paler far layer. [.claude/skills/environment-design/SKILL.md]
- Fewer, bigger shapes: a phone shows four or five. Small things only where the camera goes near. [.claude/skills/environment-design/SKILL.md]
- Three traces of life that tell about the person and plant what comes later. [.claude/skills/environment-design/SKILL.md]
- One main colour per place. No post or lamp where heads will be. [.claude/skills/environment-design/SKILL.md]
- Look at one picture of every place before animating: the data check does not load world.py. [lesson:the-data-check-does-not-load]

## Light
- Every light has an owner in the place (lamp, window, fire, moon, screen). [lesson:light-has-owner]
- Main to soft light: friendly 2:1, tense 4:1, scary 8:1. [.claude/skills/cinematic-lighting/SKILL.md]
- One warm source in a cold place pulls the eye. Night is not black: blue-violet darks, keep floor detail, faces lightest. [.claude/skills/cinematic-lighting/SKILL.md]
- Dark person on dark ground: a bright line on the outer edge only, from the real source. [lesson:dark-rim]
- A soft dark contact spot exactly under every sole and prop. [lesson:feet-on-ground] [.claude/skills/cinematic-lighting/SKILL.md]
- Fire flickers under 15 %. A glowing bulb casts no shadow. [lesson:fire-under-15] [lesson:a-glowing-bulb-must-not-throw]
- Same place, same light, until the story changes it; a change of light is a story event. [.claude/skills/cinematic-lighting/SKILL.md]
- Measure dark scenes: light_check.py --dark (middle brightness 24 to 42 of 255). [.claude/skills/cinematic-lighting/SKILL.md]

## By style
- normal: 2D drawn people take the real light and shadow of the room. [lesson:the-drawn-people-must-take-the]
- stick: cool dark world, one warm light at the goal, 8 to 15 things that explain the place, something that moves by itself (rain, dust, embers). [.claude/skills/stickman-environments/SKILL.md]
- blocky: "gold" (warm evening) is the default look; rooms use room_day or room_evening; each person gets key, fill and rim light automatically. Darkness must stay readable on a phone. [.claude/skills/blocky-lighting/SKILL.md]
- Under water stand nearer to the camera than the light shaft (0.6 m), or the body looks see-through (stick). [lesson:under-water-a-person-must-stand]

## Never
- Never copy a room from another creator: take the idea of the light only. [.claude/skills/environment-design/SKILL.md]
