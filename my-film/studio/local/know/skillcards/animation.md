# Card: animation

## Always
- Poses far apart: before and after differ as black shapes (back, knees, hands). [.claude/skills/normal-cinematic-animation/SKILL.md]
- Order of a thought: eyes, brows, head, body, word. [.claude/skills/facial-animation/SKILL.md]
- Weight: tug, rest, harder tug, release. Grip 0.05 to 0.1 s before the thing moves. [lesson:tug-rest-tug] [.claude/skills/advanced-character-animation/SKILL.md]
- Transition 0.10 to 0.18 s is a snap, 0.25 to 0.35 s normal, 0.5 s and more heavy or sad. [.claude/skills/advanced-character-animation/SKILL.md]
- Jump: crouch 0.25 s, leave in 0.08 s, air time = 2*sqrt(2*height/9.8), toes first, squash. [.claude/skills/advanced-character-animation/SKILL.md]
- Fall: knees, hands, belly. [lesson:fall-knees-hands-belly]
- Punch: wind-up 0.3 s, fist on face 0.3 s, then wide with the loser flying 1.1 s. [lesson:punch-three]
- Let hands, hips, head overshoot and settle (off for held poses). [lesson:springs-settle]
- Start a strong movement in the first half second. [lesson:first-move]
- One person acts; the others stay alive (breath, a blink, one reaction about 0.2 s later). [.claude/skills/facial-animation/SKILL.md]

## From our films
- A climb is built in beats: the near shoe stands on the next step, the weight goes over it, the far heel comes up. [studio/blender/auto1225/shots.py]

## Check
- Look at pictures 3 frames apart before the full render; a still hides frozen or sliding people. [lesson:frozen-in-strip]
- Fix every motion audit warning that is not a fall. [CLAUDE.md §21]
- Do not point an arm or weapon straight at the camera. [lesson:arm-at-lens]

## stick
- Walk step 0.46 s, run step 0.31 s, sprint 0.20 s; punch wind-up 0.33, strike 0.05. Faster = longer steps. Rivals never move in step. [.claude/skills/stickman-animation/SKILL.md]
- Walking arms swing from the shoulder, in front AND behind, quiet elbow; use stick_mocap. Check walks from the front too. [lesson:a-walking-stick-figure-swings-each] [lesson:test-a-walk-in-pictures-from]
- Every bent-arm pose gives its elbow direction el (y plus = outwards, both arms). [lesson:stickman-give-every-pose-with-bent] [lesson:stickman-in-a-pose-el-gives]
- Leave 0.1 s pause between two ways on foot unless stick_mocap is on. [lesson:never-let-one-way-on-foot]
- Show getting up; never cut from lying to standing. [.claude/skills/stickman-animation/SKILL.md]

## blocky
- One clear action per scene. A key more than half a metre away makes planted steps; never slide a standing person. [.claude/skills/blocky-animation/SKILL.md]
- Gestures at chest height, no hand over the face. Sitting: both soles on the floor. [.claude/skills/blocky-animation/SKILL.md]
- Nothing changes on the cut picture: first change at 0.10 s or later. [.claude/skills/blocky-animation/SKILL.md]

## normal
- The listener stays still except breath, blink, one reaction. Change the face once. [.claude/skills/normal-cinematic-animation/SKILL.md]
- Hug on the ground: one kneels, the other runs in, both breathe. [lesson:hug-kneel-run]
- Turn a flickering person 3 to 6 degrees; keep a drawn head away from 59 degrees from the camera. [lesson:limb-flicker] [lesson:keep-a-drawn-head-away-from]
