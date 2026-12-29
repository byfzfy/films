# Test results

Only tests that really ran. Date of all rows: 2026-12-28. Open rows are named as open.

## Programs
| Test | Result |
|---|---|
| studio/web/test/live.mjs | 29 of 29 |
| studio/web/test/providers.mjs (own model folder, own port) | all passed |
| studio/web/test/desktop.mjs, with a session that dies while it holds a job | all passed |
| crew, two, make, runs, again, research, refs, turns, restart, writer-backup | passed |
| studio/web/test/limit.mjs | 39 of 41; the two others compare the wording of model names, see KNOWN_ISSUES.md |

## Local AI, real runs on the website (all five outside AIs switched off there)
| What | Result |
|---|---|
| Button "Activate Local AI" | model loaded in 5 s, no old video was woken |
| Pause and Go on during a local step | the step stopped, graphics memory was free again, it went on afterwards |
| Stopping with a foreign process number in the state file | the foreign process was not touched |
| Idea, story, voice, song, arrange of auto12282 | worked; story, voice and plan needed a second try after repairs of the forms |
| Plan of auto12282 | passed every program check but was weak in content (paused, kept as evidence) |
| Stage kit: five scenes written by hand, drawn in Blender | people hang, slip, fall, climb over the edge, jump a gap, go up stairs; faults found in the first pictures were repaired and drawn again |
| Plan step with a fake model, up to the Blender test | runs |
| auto12284, same wish as auto1228 | in work |

## Phone view (375 x 812)
All 10 pages (Home, Create, Ideas, Live, AI Team, Videos, Analytics, Learn, Settings, Help): nothing wider than the screen. Weak: six small switches and buttons on AI Team are lower than 32 px.

## Open
- Provider change in the middle of a production, and handing back when an outside AI returns
- Local model dies during a step; the server restarts during a local step; memory runs out
- Comparison of the Claude-made and the local Short by an independent reviewer
- A long video, Normal and Roblox Style with the local AI only
