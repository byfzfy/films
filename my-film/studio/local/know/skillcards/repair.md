# Card: repair

## How to fix
- Fix the cause, not the report; then run the same check again on new pictures. [.claude/skills/visual-quality-control/SKILL.md]
- Change one thing per test. [.claude/skills/production-learning/SKILL.md]
- A changed scene: check it and both neighbours. [.claude/skills/scene-continuity/SKILL.md]
- Only changed scenes are drawn again; one Blender at a time. [CLAUDE.md §21] [studio/blender/stick/README.md]
- A corrected file must become the current version by itself. [lesson:a-corrected-file-must-become-the]
- Read the render log even when it ends without error. [lesson:read-render-log]

## Common faults and the fix
- Person flickers in front of and behind: run flip check, turn 3 to 6 degrees. [lesson:limb-flicker]
- Elbow flips or forearm stub (stick): set el in the pose. [lesson:stickman-give-every-pose-with-bent]
- Hands look like blades on thick stick arms: arm points take arm weights only. [lesson:stick-people-with-thick-arms-build]
- Held thing lags during a jolt: look at every tick. [lesson:when-a-hand-holds-something-that]
- Feet on stairs make extra steps (blocky): same feet value in all climb poses. [lesson:on-stairs-the-standing-foot-needs]
- Figure drops on knees between walks: 0.1 s pause or stick_mocap. [lesson:never-let-one-way-on-foot]
- Person behind a post or in a prop: move them. [lesson:prop-hides-person]
- Heads touch too early in a hug: start apart, close eyes before contact. [lesson:heads-touch]
- Eye has to search after a cut: run eyetrace.py and aim the camera again. [lesson:before-the-drawing-run-studio-tools]
- Low standing scene: set noant=1 when starting on the ground and stand up through a squat. [lesson:noant-ground]
- Sinking or floating: shadow exactly under the sole. [lesson:feet-on-ground]

## Weak opening
- Start already inside the trouble; one big subject; no flash or rewind. [lesson:first-move] [lesson:one-big-subject] [lesson:no-flash-rewind]

## After the film
- Write one lesson per thing learned with proof (file, number, date) with status viewers, checked or untested. Under 1,000 views it is only a hint. [.claude/skills/production-learning/SKILL.md]
- Never "always" after one video; keep the failed tries. [.claude/skills/production-learning/SKILL.md]
