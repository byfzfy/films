# Training of the local agents (sections 16, 20, 22, 23, 28)
State: 28 December 2026. The program is built and tested with a FAKE model. No training has run with the real model yet. No agent has a skill, a test result or a benchmark. The first lesson is in the list and waits for the graphics card.

**Not built:** the comparison with Opus and the ten qualities of section 23.

## How it works
1. **Material**: YouTube link (public captions only), web page, PDF or text, sound, video (words plus 8 single pictures), own text, own mistakes from productions, or a skill of another agent.
2. **Techniques**: the local model writes at most 6, in own words, each with its place in the source. A program leaves out copied sentences (8 words in a row), commands, and begging for likes.
3. **Agents**: a program picks the two best fitting ones by topic, or the person chooses one.
4. **Exercises**: three new ones per technique. The first is for practice (up to 3 rounds with correction), two are for the exam. The agent never sees the exam before.
5. **Exam**: the same model does the same two exercises without and with the technique. First programs count faults, then a judge compares blind: 4 comparisons each, each work stands first equally often. The judge never hears the technique. Passed = not more faults and at least 6 of the 8 comparisons (equal counts half). A judge who only guesses would still reach that in about 14 of 100 exams, or 26 of 100 with the second try, before the old tests.
6. **Old tests**: two fixed exercises per agent. Not more faults, and at least half of 4 comparisons.
7. Passed: the skill is saved as a new version. Not passed: one more try with a better lesson and new exercises, then an honest "not learned".

Only skills from a real run that passed 5 and 6 are given to productions, and only to Shorts, because the exercises are short stories.

## The ten agents (studio/local/train/agents.json)
Idea researcher, Story writer, Animation director, Scene animator, Continuity checker, Sound designer, Caption and rhythm editor, Title and cover writer, Repair animator, Independent reviewer. Each has own steps, topics, criteria, tests, memory and skills. **All share one language model, and the judge is the same model in a separate conversation.** They are roles, not ten models.

## Memory (D:/studio/web-data/agents)
`<agent>/skills/<skill>/vN.json` (never changed), `active.json` (which version counts), `history.jsonl`, `events.jsonl` (productions), `base.json` (answers to the old tests), `shared.jsonl`, `runs/<id>.json` (every exercise, answer and vote). Going back to an older version or switching a skill off: website, or `run.mjs back <agent> <skill> [version]`. A fake model is refused in this folder.

## Commands
`node --no-warnings studio/local/train/run.mjs <link|file|"text"> [--agent id] [--queue]`, or `first`, `next`, `list`, `agents`, `memory <agent>`, `mistakes --agent <id>`, `teach <agent> <skill> --agent <other>`, `back ...`, `busy`.
It never starts beside a video, a render, another job or a loaded model. When one starts during a training, the training saves itself, gives the card back and waits. Nothing starts by itself afterwards: press Start on the page or run `next`.

## First lesson
The five principles as the person wrote them, as hypotheses, for 10 trainings (idea, story, director, packer). No transcript came with the mission. The public captions were readable without sign-in and were read on 28 December. Only own notes with times are stored (`first.json`), no transcript. The pictures were not looked at. Our fixed rules win: no closing question, no begging for likes.

## Tested with a fake model or invented data
- `studio/local/train/test.mjs`: 600 events written by four programs at once, versions and rollback, the model server of a video is never stopped, the whole cycle for eight agents, a technique that does not help, one that spoils the old tests, interruption and going on, blindness of the judge, the card gate.
- `studio/web/test/training-look.mjs`: orders over HTTP, upload in pieces, Start launches the real program as a job (without a model, so it only says that), page at 375 and 1280 px.

## Tested for real
- Public captions of one YouTube video were read once by the program. The card gate saw the running video and made the first lesson wait.

## Not tested for real
- Every step that needs the model: techniques, exercises, exam, judge. How long a training takes is not measured. With the fake model one training asked 27 questions; the first lesson has 10 trainings.
- Reading sound, video, PDF and web pages.
- Giving the card back to a video that starts during a real training.
- The buttons Remove, version and "Teach another agent" on the page (the functions behind version and rollback are tested).
- The page on the live website after sign-in.

## Limits to say openly
- Two exercises and eight comparisons are a hint, not proof. The same model judges its own work.
- Exercises are texts (pitch, script, shot list, acting, sound list, captions, titles, finding faults). No picture, sound or Blender scene is judged here.
- The comparison with Opus (section 23) and the ten qualities listed there are not built. The page says "not tested yet".
- Claude's own skills were not changed by the first lesson.
