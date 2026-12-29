---
name: shorts-retention-strategy
description: "Use for every Short, Normal and Roblox Style, from choosing the idea to checking the finished video: the working order for keeping viewers, eight questions before production, and a review of the finished video with times. Built from the four videos of Logan Smith (read 2026-12-23) and our own numbers; opinions, his examples and our measurements are kept apart."
---

# Keeping viewers in a Short

## Purpose
Turn what Logan Smith teaches into steps and checks for our animated stories. The full list (47 lessons with timestamps, evidence, our numbers, an example and a check for each) is `studio/knowledge/shorts-mastery.json`. This page is the short way through it.

What we know about it: his advice is experience and examples. He shows no controlled test. Nothing here promises views.

## When to use
- Every Short, in both animation types. The story steps are the same; only the bodies and the world differ.
- After `viral-story-formula` (idea and eight beats) and together with `hook-lab` (five hooks). If they disagree, the director's rules in `CLAUDE.md` win, then those two skills, then this one.
- Again after an upload, when real numbers exist.

Lessons for one step (idea, story, storyboard, scenes, camera, edit, sound, captions, check, rivals, daily):
```
python -X utf8 -c "import json,sys; [print('-', l['name'] + ':', l['rule']) for l in json.load(open('studio/knowledge/shorts-mastery.json', encoding='utf8'))['lessons'] if sys.argv[1] in l['steps'] and l['status'] != 'not used']" storyboard
```

## The working order
1. **Idea.** Name the one event people will wait for. No event: name the one strong feeling. Write three different reasons why a stranger would watch, from the idea and first picture alone. Fewer than three: next idea.
2. **First frame.** The whole subject and the problem in one picture. No detail that could be anything, one thing to look at, no text needed.
3. **First second.** The event is already running and the voice already speaks. One thought, 9 words or fewer. It says the goal or the trouble and leaves the *how* open.
4. **Script.** First three sentences: start, road, answer. Then the beats. Let the plan fail and let the solution come out of the failure. Join with but, until, so. The turn comes about half way, 0:35 at the latest; the answer to the first question comes last.
5. **Storyboard.** Next to each scene: what is nearer, lost or known after it. Nothing: cut the scene. Plan more scenes than fit and keep the strongest.
6. **Scenes and camera.** Make the progress visible (floors, buttons, light, a thing that breaks). In quiet subjects put two sides next to each other. The camera moves only for a reason, written in `why=`.
7. **Edit.** No second without something new that matters. Choose the speed for the viewer and the feeling. A silence or one long look counts as something new when it is chosen.
8. **Sound.** Stories without music. Each part of the mood has its own place sound. Before the big moment a sound comes nearer, then silence, then the event. Few and soft effects. Battle Shorts: the drop of the supplied phonk on the win (`phonk-beat-sync`).
9. **Captions.** Same look in every video. They never give away the answer, never stand next to a second big text, and cover no face and no acting hand.
10. **Check.** The review of the finished video below. Fix, render the changed scenes, check again.

## The eight questions before production
Answer in writing, next to the hooks. One bad answer sends the idea or the script back.

| # | Question | Good enough when |
|---|---|---|
| 1 | Would someone understand the first frame immediately? | Seen for one second without sound, a stranger says who, where and what is wrong |
| 2 | Why would someone stop scrolling? | Three different real reasons |
| 3 | What question keeps them watching? | One sentence, with the second it opens and the second it is answered |
| 4 | Where might viewers lose interest? | Each second is marked where an answer is given, the subject is left or nothing moves on, and each mark has a change |
| 5 | Is every sentence necessary? | Left out, something is missing that the picture does not show |
| 6 | Does every scene advance the story? | After it something is nearer, lost or known |
| 7 | Is the payoff satisfying? | First sentence and last scene side by side: the promise is kept in full, once, at the end |
| 8 | Would someone want to rewatch? | One detail means something else the second time, and the last line runs into the first (our own rule, he does not teach it) |

## The review of the finished video
Work on the real file, never on the plan. Write down every weak place with its second.
```
python -X utf8 -I scripts/hook-check.py <video>
D:/studio/venvs/audio/Scripts/python -I studio/tools/retention.py <film> <video>
python -X utf8 studio/tools/cuts.py <film> --probe
D:/studio/venvs/audio/Scripts/python -I studio/editor/qc.py <film> <video>
node studio/tools/gemini_review.mjs video <video> --brief "Retell the story in two sentences. Where were you confused or bored?"
```
`retention.py` estimates from the file, it does not know viewers. `cuts.py` needs a `plan.json` in the film's folder (films made from `studio/blender/base/`, and Roblox Style films from Blender). Gemini's times can be off by 1 to 2.5 s.

1. **Opening:** frames at 0.0, 0.5, 1.0 and 2.0 s; the first one once without sound.
2. **Weak seconds and pauses:** each entry of `retention.py` is fixed or has a written reason.
3. **Confusing scenes:** a wrong retelling means the scene is wrong, not the listener.
4. **Answer too early:** search captions, voice, pictures and cover. First appearance in the last quarter.
5. **Off the subject:** a scene without the main person, thing or question goes out.
6. **Progress:** stop at 25, 50 and 75 %: can one see how far we are?
7. **Turn and payoff:** write both seconds down; compare first and last scene.
8. **Captions and sound:** readable on a phone, nothing covered, every word clear. Say who listened.
9. **Loop:** last 2 s and first 2 s one after the other. No goodbye, no closing question, no card.
10. **Fix and repeat** the check that found the problem. Then deliver.

**After the upload:** with real numbers (`studio/tools/learn.py`), stayed to watch judges the opening, average viewed the rest. Curve with a sudden fall: answer too early, or off the subject. Slow slide: hook, subject or missing reason to stay. Good percentages but few views: enough views to judge, good for its length, wide enough idea? Under about 1,000 views write "too early".

## Common mistakes
- Telling the reason for everything half way, because it is a good line.
- "You won't believe what happens" instead of the strange thing itself.
- Fast cuts in which nothing new happens.
- The promised duel ends in a draw, or it was a dream.
- Mixing the two numbers: his "retention" is average percentage viewed, most of ours is stayed to watch.
- Calling a lesson proven because a big Short does it too.

## Examples
Ours, made up for this page; none is filmed yet.
- **Normal, waited-for event:** a boy's reflection blinks one second late, and every morning the gap is longer. We wait for the morning it does not blink.
- **Normal, open question:** "You have to give your birthday back by midnight." To whom, why, and what happens to your age?
- **Roblox Style, visible progress:** with every lie a button falls off the blocky mayor's coat. Eight buttons, and everybody can count.
- **Roblox Style, first frame:** the blocky boy stands in socks on a wet road while his shoes walk home without him. Not a close view of a shoe.
- **Quiet subject, two sides:** two grandmothers knit for the same newborn; one scarf grows, the other gets shorter.
- **Sound that builds:** the ticking comes nearer with every floor of the lift. The doors open, half a second of nothing, then a hand takes his.

## Conflicts and our decision
| He says | We do |
|---|---|
| Music that climbs or carries the mood | No music in stories; place sound, a nearer sound, silence |
| Repeat a winner with tiny changes until it is used up | Same promise and build, but new story, place, problem and ending |
| Do what others in the niche do | Take the move, never story, characters or look |
| Comment from a second account; mistakes on purpose | Never: it deceives viewers |
| The hook has 5 seconds | Trouble in frame 0, said within 2 seconds |
| As fast as possible | No empty second, but chosen silence is allowed |
| Link another Short, one Short a day | Link a long video; long videos come first, no fixed number |
| Post at the best hour | Not used; the Studio panel in his own video doubts it |
| Good retention nearly guarantees success | We never promise that |

All 16 with reasons: `conflicts` in `studio/knowledge/shorts-mastery.json`.

## References
Logan Smith, https://www.youtube.com/@LoganEdwardSmith/videos (four videos in all, read whole on 2026-12-23)
- **How to completely take over your shorts niche**, `ABwt_wQKtvk`: rivals 1:32, joining two parts 2:12, viewer profile 3:40, one format 4:16, tests 5:07, constant look 7:45
- **How to make shorts that people literally can't stop watching**, `T5i1zrb9qLw`: awaited event 2:05, strong feeling 3:08, unclear first picture 4:05, three reasons 4:46, presentation as story 5:50, curves 8:42 to 10:23, staying in style 11:12
- **How to get retention SO HIGH your shorts always go viral**, `IPW-MF8Kp0I`: line from hook to payoff 1:41, hook 1:55, conflict 3:39, tension 4:46, keeping the promise 5:28, pace 6:34, sound per part 8:05, related video 10:43
- **How to make shorts that go viral every time**, `gEQ0BLyVJhY`: core audience 2:17, answer too early 3:37, hook, progression, climax 4:50 to 6:40, upload rhythm 8:34
- Not covered by him: frame 0 itself, swipe-away and stayed to watch as numbers, rehooking, loops, titles and covers, the best length.

## Verified results
Nothing measured yet: no Short has been made with this skill and then measured.
Hints from before (YouTube Studio, read 2026-12-21/22, 15 Shorts, stayed to watch): openings with named rivals 57.7 % on average (n=6), all others 47.3 % (n=9); action already running 53.9 % (n=10), waiting first 46.7 % (n=5). A question or stakes in text alone made no difference (51.4 %, n=11, against 51.6 %, n=4), and neither did small figures by themselves (50.1 %, n=4, against 52.0 %, n=11). The videos differed in many other ways too.

## Lessons learned
- 2026-12-23: skill written. Add here only what our own videos showed, with title, number, date and number of views, and change `ours` and `status` of the lesson in `studio/knowledge/shorts-mastery.json` at the same time.
