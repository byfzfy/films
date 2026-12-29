# QC rubric anchors (1-10)

Score 1-3 = broken / amateur, 4 = clearly flawed, 6 = acceptable web cartoon, 8 = professional indie short (the bar), 10 = studio feature quality.

| category | 4 looks like | 6 looks like | 8 looks like |
|---|---|---|---|
| character_design | generic or unreadable silhouette, artifacts (e.g. leg-gap shape) | readable, consistent palette, little appeal | instantly readable silhouette, clear shape language, appealing, original |
| consistency | proportions/colours change between shots | minor drift in details | on-model in every shot, props and costumes continuous |
| environment | flat or empty backdrop | layered but generic | 3+ depth layers, tells place/time/mood, motivated set dressing |
| animation | floaty, linear, sliding feet, frozen stretches | readable poses, some easing, occasional slide | clear key poses, easing, arcs, overlap, foot-lock, moving holds |
| faces | static faces, no blinks | blinks and basic expressions | expressions change with thought, eye darts, listeners react |
| body_language | stiff, twins, gestures unrelated to lines | gestures match lines broadly | weight shifts, contrapposto, gestures land on stressed words |
| camera | locked static or random moves | motivated framing, few moves | lens choice and moves serve emotion; eased, no jitter |
| cinematography | flat compositions, broken 180 rule | thirds and coverage OK | strong composition, depth, eyelines, continuity, varied sizes |
| lighting | flat, unmotivated, grey | key direction consistent | motivated practicals, ratio fits mood, rim separation, warm/cool contrast |
| vfx | missing or distracting, unsynced | present, synced, generic | serves beats, timed (flash/hit-stop/decay), integrated with lighting |
| story | confusing, no turn | clear beginning/middle/end | hook in 3 s, escalation, turn and button; every scene has a purpose |
| emotion | viewer feels nothing | intended emotion recognisable | audience feels the beat; contrast and build across scenes |
| voice_naturalness | robotic, wrong stress, artifacts | natural most of the time | believable throughout, consistent identity per character |
| voice_acting | flat, all lines same intensity | emotions mostly right | emotional arc, subtext, contrast, right stress words |
| lip_sync | mouths flap randomly | rough sync, missed closures | mouths lead audio 1-2 f, M/B/P closures hit, rest on pauses |
| sfx | missing or late sounds | key actions covered | every action synced on frame, layered hits, ambience continuous |
| music | absent or fighting dialogue | fits mood, generic loop | spotted to beats, motifs, hits on frames, ducked under lines |
| mix | dialogue masked, clipping, level jumps | intelligible, minor jumps | -14..-16 LUFS, <= -1 dBTP, dialogue clear, panned, smooth transitions |
| editing | jump cuts, dead air, random length | functional cuts | cuts on action/looks, J/L cuts, rhythm varies with intensity |
| technical_reliability | wrong res/fps, black/frozen glitches | spec OK, minor glitches | 1920x1080 30 fps H.264 48 kHz, no unintended black/frozen/duplicate frames |

Evidence per category: animation/faces/lip_sync/body_language need sequential frame strips at 3+ timestamps;
mix/sfx/music need audio_report JSON + a listening note; technical_reliability needs video_report JSON.
