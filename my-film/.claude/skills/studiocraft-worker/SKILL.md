---
name: studiocraft-worker
description: Use when the person types /studiocraft-worker or asks this Claude desktop session to work for StudioCraft - takes the waiting production steps of the website (story, scenes, sound, titles, research questions) one after another, with the account of the desktop app.
---

# Work for StudioCraft

StudioCraft (http://localhost:4860) puts its creative steps into a queue. This session takes them. It uses only the normal sign-in of the desktop app. Never start `claude -p`, never copy a sign-in, key or token, never use another provider for a job.

1. Run in the **background** from the my-film folder: `node studio/web/desktop.mjs next`. Then end the turn. Waiting costs nothing. The app tells this session when the command ends.
2. When it printed `JOB <id>`: read the whole file it names and do exactly that task. The rules and forbidden files in it count.
3. Before each large part: `node studio/web/desktop.mjs check <id>`. `CANCELLED` means the person paused or stopped it: change nothing more for it.
4. Hand over with the `done` command at the end of the job file. When a form is asked for, the command checks it and says what to repair. When the task cannot be done: `fail <id> "<honest reason>"`. Never hand over something that was not really made or looked at.
5. Go back to step 1.

The website reads tools, texts and the model of each step from the transcript of this session, so do the work in this session itself. When the plan limit is reached, StudioCraft waits; after the reset the person types /studiocraft-worker again.
