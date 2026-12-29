# Changes outside studio/local/senses (the lead applies them)

Switch (set in the environment of the job when local mode is on; without it everything still goes to agy):

```
STUDIO_EAR=<full path of node.exe>          (process.execPath)
STUDIO_EAR_ARGS=["C:/Users/gabri/OneDrive/Escritorio/films/my-film/studio/local/senses/ask.mjs"]
```

music_listen.mjs already honours these two. The edits below make the other callers honour them and stop local answers from being labelled "Gemini".
All edits were applied to copies and passed a syntax check; listen, pair_review, rank, gemini_review, review_rounds, scene_review and music_listen were also run that way on test files (narrate.py was not run). Line numbers are of the files as they were on 2026-12-28. Old texts are exact substrings of the line.

## studio/tools/gemini_review.mjs
Line 14
- old: `` const AGY = `${process.env.LOCALAPPDATA}\\agy\\bin\\agy.exe` ``
- new: `` const AGY = process.env.STUDIO_EAR || `${process.env.LOCALAPPDATA}\\agy\\bin\\agy.exe`, PRE = process.env.STUDIO_EAR_ARGS ? JSON.parse(process.env.STUDIO_EAR_ARGS) : [], WHO = process.env.STUDIO_EAR ? "The local senses" : "Gemini" ``
Line 56
- old: `` spawnSync(AGY, ["-p", prompt], { windowsHide: true, cwd, ``
- new: `` spawnSync(AGY, [...PRE, "-p", prompt], { windowsHide: true, env: { ...process.env, ...(process.env.STUDIO_EAR ? { STUDIO_ASK_SECONDS: process.env.STUDIO_ASK_SECONDS || "560" } : {}) }, cwd, ``
Line 58
- old: `` spawnSync(AGY, ["-p", prompt +  ``
- new: `` spawnSync(AGY, [...PRE, "-p", prompt +  ``
Line 68
- old: `` `# Gemini ${mode} review ``
- new: `` `# ${WHO} ${mode} review ``

## studio/tools/listen.mjs
Line 5
- old: `` const AGY = `${process.env.LOCALAPPDATA}\\agy\\bin\\agy.exe` ``
- new: `` const AGY = process.env.STUDIO_EAR || `${process.env.LOCALAPPDATA}\\agy\\bin\\agy.exe`, PRE = process.env.STUDIO_EAR_ARGS ? JSON.parse(process.env.STUDIO_EAR_ARGS) : [], WHO = process.env.STUDIO_EAR ? "The local senses" : "Gemini" ``
Line 11
- old: `` spawnSync(AGY, ["--add-dir", dir, ``
- new: `` spawnSync(AGY, [...PRE, "--add-dir", dir, ``
Line 5
- old: `` doing("Gemini is listening to the voice" ``
- new: `` doing(`${WHO} at work on the voice` ``

## studio/tools/pair_review.mjs
Line 6
- old: `` const AGY = `${process.env.LOCALAPPDATA}\\agy\\bin\\agy.exe` ``
- new: `` const AGY = process.env.STUDIO_EAR || `${process.env.LOCALAPPDATA}\\agy\\bin\\agy.exe`, PRE = process.env.STUDIO_EAR_ARGS ? JSON.parse(process.env.STUDIO_EAR_ARGS) : [], WHO = process.env.STUDIO_EAR ? "The local senses" : "Gemini" ``
Line 13
- old: `` spawnSync(AGY, ["--add-dir", dir, ``
- new: `` spawnSync(AGY, [...PRE, "--add-dir", dir, ``

## studio/tools/audio_review.mjs
Line 23
- old: `` const AGY = `${process.env.LOCALAPPDATA}\\agy\\bin\\agy.exe` ``
- new: `` const AGY = process.env.STUDIO_EAR || `${process.env.LOCALAPPDATA}\\agy\\bin\\agy.exe`, PRE = process.env.STUDIO_EAR_ARGS ? JSON.parse(process.env.STUDIO_EAR_ARGS) : [], WHO = process.env.STUDIO_EAR ? "The local senses" : "Gemini" ``
Line 44
- old: `` spawnSync(AGY, [...(model ``
- new: `` spawnSync(AGY, [...PRE, ...(model ``

## studio/covers/rank.mjs
Line 3
- old: `` const AGY = `${process.env.LOCALAPPDATA}\\agy\\bin\\agy.exe` ``
- new: `` const AGY = process.env.STUDIO_EAR || `${process.env.LOCALAPPDATA}\\agy\\bin\\agy.exe`, PRE = process.env.STUDIO_EAR_ARGS ? JSON.parse(process.env.STUDIO_EAR_ARGS) : [], WHO = process.env.STUDIO_EAR ? "The local senses" : "Gemini" ``
Line 7
- old: `` spawn(AGY, ["--add-dir", dir, ``
- new: `` spawn(AGY, [...PRE, "--add-dir", dir, ``
Line 7
- old: `` 200000); ``
- new: `` (process.env.STUDIO_EAR ? 600000 : 200000)); ``
Line 7
- old: `` stdio: ["ignore", "pipe", "ignore"] }); ``
- new: `` stdio: ["ignore", "pipe", "ignore"], env: { ...process.env, STUDIO_ASK_SECONDS: process.env.STUDIO_ASK_SECONDS || (process.env.STUDIO_EAR ? "580" : "") } }); ``

## studio/tools/music_listen.mjs
Line 15
- old: `` doing("Gemini is listening to the music and the voice", film); ``
- new: `` const LOCAL = !!process.env.STUDIO_EAR, WHO = LOCAL ? "The local ears" : "Gemini"; doing(`${WHO}: checking the music and the voice`, film); ``
Line 23
- old: `` by: "Gemini (free login on this PC)" }; ``
- new: `` by: LOCAL ? "local measurements (hear.py), no listener" : "Gemini (free login on this PC)" }; ``
Line 34
- old: `` Gemini could not prove that it hears it ``
- new: `` ${WHO} could not prove that it hears it ``
Line 34
- old: `` end(2, "Nobody ``
- new: `` end(2, `Nobody ``
Line 34
- old: `` only the measured numbers count.") ``
- new: `` only the measured numbers count.`) ``
Line 53
- old: `` `Gemini really listened (proved ``
- new: `` `${LOCAL ? "Measured by the local ears, nobody listened" : "Gemini really listened"} (proved ``
Line 53
- old: `` One listener is an opinion, not a measurement.` ``
- new: `` ${LOCAL ? "Taste was not judged." : "One listener is an opinion, not a measurement."}` ``
Line 79
- old: `` Gemini could not prove that it hears them ``
- new: `` ${WHO} could not prove that it hears them ``
Line 79
- old: `` end(2, "Nobody ``
- new: `` end(2, `Nobody ``
Line 79
- old: `` only the measured numbers count.") ``
- new: `` only the measured numbers count.`) ``
Line 81
- old: `` `Gemini really listened to ${ ``
- new: `` `${LOCAL ? "Measured by the local ears, nobody listened:" : "Gemini really listened to"} ${ ``
Line 81
- old: `` One listener is an opinion, not a measurement.` ``
- new: `` ${LOCAL ? "Taste was not judged." : "One listener is an opinion, not a measurement."}` ``
Line 25
- old: `` const end = (code, say) => { res.say = say; ``
- new: `` const end = (code, say) => { if (LOCAL && res.heard) { res.measured = true; res.heard = false; /* the page then says "only measured": nobody listened */ } res.say = say; ``

## studio/tools/scene_review.mjs
Line 6
- old: `` doing("Gemini watches every scene", f) ``
- new: `` doing(process.env.STUDIO_EAR ? "The local eyes look at every scene" : "Gemini watches every scene", f) ``
Line 30
- old: `` by: "Gemini" })), ``
- new: `` by: process.env.STUDIO_EAR ? "local model" : "Gemini" })), ``
Line 30
- old: `` JSON.stringify({ sig, at: Date.now() / 1000, ``
- new: `` JSON.stringify({ sig, by: process.env.STUDIO_EAR ? "local senses" : "Gemini", at: Date.now() / 1000, ``

## studio/tools/review_rounds.mjs
Line 9
- old: `` doing("Gemini is reviewing the video", film) ``
- new: `` doing(process.env.STUDIO_EAR ? "The local eyes review the video" : "Gemini is reviewing the video", film) ``

## studio/voice/narrate.py
Line 41
- old: `` o = f"{B}/blind{p}.json"; run( ``
- new: `` o = f"{B}/blind{p}.json"
        if os.environ.get("STUDIO_EAR"): win.append(measured(f, p)); continue   # nobody can listen: the measured take, and the file says so
        run( ``

## Not edited, for the lead to decide
- studio/tools/inspect.mjs line 16 and review_rounds.mjs line 35: messages that say "Gemini" when no answer came. Harmless, but in local mode the words are wrong.
- studio/web/lib/jobs.mjs lines 16, 20, 22: job titles "Gemini reviews/watches ..." need the provider name in local mode.
- studio/tools/scene_review.mjs: two rounds run side by side and take the card one after the other. Each local round looks at scenes for about 200 s (STUDIO_SCENE_SECONDS) and lists the scenes it did not reach. A film of 50 scenes is not fully covered in one round.
- Contract for studio/local/agent.mjs: call ask.mjs only when the card is free or llama-server with vision runs on 8791. ask.mjs waits for the lock, so a caller that holds D:/studio/gpu.lock and calls ask.mjs without llama-server would wait until ask.mjs gives up.
- llama-server on 8791: ask.mjs uses it whenever it reports vision, and then takes no card lock (brain.mjs answers for the card). Seen on 2026-12-28 with Qwen3.6-35B loaded: two covers took 155 s instead of 8 s, and a question failed when the server went away mid-run (ask.mjs now looks for another backend and tries again). Callers with 200 to 240 s limits can be too short for that model.
- Eight sound questions at once (as music_listen sends them) finished in 47 s and used 6.5 GB of RAM: no queue needed on this PC.
