# Scripted SMP editing lab

One human player. Design scenes around recorded gameplay, staged bots, separately recorded voices and intentional camera angles. Keep a clean master. No live server changes needed for this exercise.

## Reference assignment
These are study questions based on public listings. Log only what you can actually see and hear. A transcript alone cannot establish a cut or music cue.

- [Parrot • Nether vs Overworld](https://www.youtube.com/watch?v=y8ZDtmZK56M) — How does the viewer understand the size of a battle and where the hero is within it? Sketch the transition from a wide view to a personal objective.
- [Spoke • Prison simulation](https://www.youtube.com/watch?v=FEropZ_Tq7Y) — When do we learn the first rule? What visual proves the consequence? Try replacing exposition with one guard action.
- [Wemmbu • Escaping Prison](https://www.youtube.com/watch?v=JzOZVD8z7YM) — Pause before an escape attempt. What facts does the audience already know? Which fact is withheld?
- [FlameFrags • Escaping Terminus](https://www.youtube.com/watch?v=8t8YBu7bdT0) — Track the last ten seconds before a danger reveal. Which of dialogue, footsteps, score or silence leads the picture?

Study the opening minute, one reversal and one payoff per reference. Use [[Scene study]] for each. Derive original exercises. Keep external footage, dialogue and music out of the finished film.

## First original exercise — The missing footstep
0–5s. Inside a cell. A guard walks past. Three steps, then the lock clicks. Keep the score out.
5–12s. Repeat the patrol from the same angle. Cut to the player's hand on the third step. Narration: “Every night I had three seconds.”
12–18s. Two steps. Hold on the door for the missing third beat. The lock opens from the outside.
18–24s. Reverse angle. The hallway is empty. A footstep sounds behind the player. Cut before the turn.
Build A with no score and B with a low pulse that stops before the third step. Check on phone speakers. Can someone tell what changed without narration? Save the stronger version and why.

## Tools in my-film
- Remotion for frame-timed overlays, captions, maps and alternate cuts. FFmpeg for separate audio tracks, trims, mixing and exports. Use librosa for estimates of beats and onsets. Verify against the waveform.
- From the my-film directory, use the local checker on authorized recordings. Default window is 60 seconds. Change --start and --seconds for longer footage. --stream 0 means the first audio track. Review isolated mic and game tracks separately when available. Use a fresh output name each time.

~~~powershell
python minecraft-smp/tools/audio_review.py "recording.mp4" --stream 0 --start 0 --seconds 60 --speech --out "minecraft-smp/scene01.md"
~~~

The checker measures loudness and true peak, lists quiet gaps and strong spectral changes, and optionally estimates English speech with cached faster-whisper small.en. It produces text evidence, not human listening. Attack times include music and consonants. Do not label a peak as a footstep without checking. Compare captions to the actual script. Wall test measured -16.2 LUFS, and transcription still made mistakes. [YAMNet](https://www.tensorflow.org/tutorials/audio/transfer_learning_audio) is installed as an ONNX model in `tools/yamnet/` (`model.onnx`, `classes.csv`) and is used by `sound_events.py` for sound-event labels. Test game sounds against known clips first.

After each episode link the edit, reference notes, viewer drop-off timestamps if available and one change to test next. Keep project notes free of secrets.
