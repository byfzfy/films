# StudioCraft: the local AI agents (28 December 2026)

Several local agents now work on the Short `auto12284` at the same time, with no Claude in it. Three Claude workers were started by a misunderstanding. They were stopped and never touched the video.

## Faster

- Three local writers pitch the story at the same time, and three local animators will draw the scenes together. The Live page still says "1 agent", because it counts steps, not writers.
- The graphics card (RTX 5060, 8 GB) is the limit. Three agents together are only about 30 % faster than one (40 instead of 31 tokens a second), and more would add almost nothing.
- Fixes should also be quicker, because the local AI now rewrites only the part that is wrong instead of everything.

## Better quality

- **Story:** three versions compete, a judge who does not know who wrote them picks the best, and only that one gets written out. The writers also learn from the scripts of our own finished Shorts.
- **Faces:** the figures now have eyes and brows that show fear, anger, effort and more, like in our best Short. The local AI did not have that before. There is no mouth.
- **Places:** a program builds the walls, stairs and gaps exactly, so people really hang, climb and jump.
- **Checking:** the local AI looks at its own pictures and repairs what is wrong.

## Honest limit

It will not be exactly like Opus 5.6. The local model that fits on this PC (Qwen 3.6 35B-A3B) is a lot smaller. These checks are there to close the gap. Afterwards the result is compared with the Short that Claude made (`auto1228`), with an honest answer about how close it is.

## What is not proven yet

- The new pitches, the three animators and the shorter fixes passed a test without the real model or are running for the first time. No finished video has come out of them yet.
- The local AI has only been set up for Stickman films so far. Normal and Roblox Style are not proven with it.

## What comes next

The story comes first, then the scenes, then sound, checks and the preview. The video waits for Gabri's yes on the website. Nothing is uploaded. The PC has to stay on, and the outside AIs stay switched off until this Short is done.
