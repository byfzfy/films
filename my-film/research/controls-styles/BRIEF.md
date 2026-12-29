# The director's request, word for word (2026-12-23)

Add complete video production management controls to StudioCraft.

Currently, paused videos only have a Resume button. I need to be able to cancel and delete projects directly from my phone.

1. PROJECT CONTROLS

Add a three-dot (⋯) menu beside every video on Home, Live Studio, My Videos and the production queue.

Include:

- Resume
- Pause
- Cancel production
- Restart production
- Rename
- Duplicate
- Archive
- Delete project

Show only actions relevant to the project's current state.

2. CANCEL PRODUCTION

When I select Cancel production:

- Stop all associated production tasks.
- Stop associated Claude subagents.
- Stop associated Blender and Remotion rendering.
- Release allocated resources.
- Remove the video from the active queue.
- Prevent automatic restarting.
- Preserve completed work for later recovery.

Ask for confirmation before cancelling.

3. DELETE PROJECT

Allow me to delete unwanted projects, including paused, cancelled, failed and completed projects.

Show a confirmation dialog displaying:

- Project name
- Files affected
- Storage space recoverable
- Whether a finished video exists

Provide options:

[ Move to Trash ]
[ Cancel ]

If production is running, offer Cancel and Move to Trash.

Only affect files belonging exclusively to that project.

Never delete shared assets, skills, knowledge, other projects or videos published on YouTube.

4. TRASH AND RECOVERY

Add a Trash section with:

- Restore project
- Permanently delete
- Empty trash
- Storage usage

Require explicit confirmation for permanent deletion.

5. MOBILE DESIGN

On iPhone, open the project actions in a clean bottom sheet with large touch-friendly buttons.

Use red for destructive actions.

Keep Resume and Pause easily accessible.

Also support swipe-left on project cards to reveal quick actions.

6. BULK MANAGEMENT

Allow selecting multiple projects to:

- Pause
- Cancel
- Archive
- Move to Trash

7. IMPORTANT

Implement real backend cancellation and project management, not just visual removal.

Ensure cancelled projects stay cancelled after refreshing or restarting StudioCraft.

Do not cancel or delete any of my existing projects during implementation. I will decide which ones to remove myself.

Implement and verify everything on desktop and mobile using disposable test projects. Improve the animation type selector in StudioCraft.

I want THREE independent animation styles:

1. NORMAL — Animated storytelling
2. STICKMAN — Classic Brickmind animations
3. ROBLOX STYLE — Blocky 3D animations

NORMAL
Use our existing drawn characters in 3D environments.

Primary creative reference:
https://www.youtube.com/@mikoif

Study Miko's storytelling, character movement, facial expressions, camera direction, environments, editing and animation quality.

Our current example is auto12232, The Rain Is Erasing Your Dad.

Improve this style with more natural movement, expressive acting, detailed environments and cinematic camera work.

STICKMAN
Bring back our original Brickmind animation style as a dedicated selectable option.

Study our existing projects:
- Discipline
- Boulder
- Flood
- Bridge
- Obsession
- Talent vs Discipline
- 10 Shots
- Sudden Death
- Only One challenges

Reuse our original character rigs and animation systems.

Support:
- Colored stick figures
- Glowing outlines
- Dark cinematic backgrounds
- Multiple competition lanes
- Personality labels
- Live scoreboards
- Progress counters
- Survival challenges
- Physics-based movement
- Dramatic impacts
- Supplied phonk synchronization
- Optional narration

Study Alan Becker for movement, Varkyn for challenges and Day One Films for competition storytelling.

Preserve the recognizable appearance of our older videos while improving animation quality.

ROBLOX STYLE
Keep the existing blocky 3D production pipeline independent.

CREATE PAGE

Video format:
[ Long video ] [ Short ]

Animation style:
[ Normal ] [ Stickman ] [ Roblox Style ]

[ Generate ]

Give each selection a real representative preview image from our productions.

Automatically adapt research, storytelling, characters, environments, camera work, editing, sound and rendering to the selected style.

Add all three styles to daily idea generation, analytics, project history and the reference library.

Keep the existing Trait Battles and Survival Challenges options.

Never silently substitute one animation style for another.

Verify that each selection produces the correct visual style throughout the entire production pipeline.

Preserve existing projects and do not cancel any current production.
