---
name: blocky-town-stories
description: "Use when a Roblox Style Short is an 'In this town...' story (story type town, one strange rule everybody in town lives with, told by a kid): the first sentence, story shape by seconds, jokes that prove the rule, twist out of the rule, last line that loops, the kid storyteller voice, pace, pictures, titles and tags, with the numbers from the Shorts we studied."
---

**How these films are made since 2026-12-26 (the director's wish):** places are built and every shot is filmed in Roblox Studio, props and people come from Blender, Claude does voice, captions, sounds and edit. Read `studio/roblox/README.md` before drawing anything; the Blender renderer is only for quick checks.


# "In this town" Shorts

## Purpose
Make original Shorts of the kind the director asked for on 26 December 2026. Learn how they work, never take a rule, person, line, joke or voice of another channel.

## When to use
Film with `animation: blocky` and story type `town`. Read `blocky-storytelling` too (rule you can see, one hole). Evidence: `research/roblox-town/` (`STUDY.md` first: numbers, strong against weak, 15 own ideas, title patterns; then `NOTES.md`, `VOICE.md`, `list.json`).

## Techniques

**0. Choose the rule before anything else. This is where most of the difference seems to be.** Good: about your own body or something you do every day (speak, frown, forget, sleep, step on the floor, say sorry). A child of 8 gets it after one sentence and thinks "what would I do?". It can be seen without sound. Weak in the list: counting, lending, a rare date, two rules at once, a rule that needs explaining. Example inside one channel: "forget everything at 12" 2.88M, "bridge once in 50 years" 163K (few pairs, older films had more time: a strong hint, not proof). Compare five rules before choosing; own ideas wait in `STUDY.md` section 19.

**1. The first sentence is the whole rule.** "In this town, ..." and at most 12 words, said in about 2.6 s, and the picture already shows the rule working. The rule is at work by second 2.5 (both 10.9M films do that). No greeting, no name, no "let me tell you". Strong first pictures: something huge beside something small, or the rule hitting somebody right now.

**2. Shape (35 to 59 s; the list has a median of 73 s, but length shows no link with views and our Shorts stay under 60 s)**

| Seconds | What |
|---|---|
| 0 to 3 | rule, said and shown |
| 3 to 12 | three quick proofs with other people, each a small joke, each a new place. One of them shows the way round the rule |
| 12 to 22 | the kid's own problem with the rule. Something is unfair or embarrassing |
| 22 to 35 | the kid does the wrong thing |
| 35 to 48 | the truth, out of the rule itself, planted in the proofs. The quiet moment |
| last 5 | the rule once more, now warm or funny. Stop on the joke, or let the last word run into the first sentence |

**3. The rule must be a thing.** It falls, grows, glows, sinks, gets heavy, changes colour. Sound off, stop anywhere: is the rule in the picture?

**4. Twist test.** Say the twist in one sentence that begins "Because the rule says...". If you cannot, it comes from outside: change it. Two builds that came back in the best-made ones: (1) the rule has small print, said early as a joke, and the small print solves it; (2) a throwaway joke from the first 12 seconds returns as the solution.

**5. One person with a secret.** Usually the grown-up who looks weakest under the rule is the one who understands it best.

**6. Words.** First person ("I", "my dad"), present or simple past, 6 to 10 words a sentence, 3.7 words a second over the whole Short (4 to 5 while talking). Dry humour: the kid never explains a joke and never says how it feels when the face shows it. No calls to subscribe.

**7. Voice.** Our own kid storytellers: write `src/films/<film>/voice_ref.json` = `{"series": "town", "teller": "boy", "speed": 1.1}` or `"girl"` BEFORE the voice is recorded. Boy: quick, crisp, jokes. Girl: drier, warmer, quiet secrets. One storyteller for a whole film. No music, quiet sounds only.

**8. Pictures.** A change every 1.0 to 1.4 s (cut, face, prop or camera), and one real pause before the turn. Do not spend work on even more cuts: no link with views. Names, ages or words written on people and things make the rule readable without sound. One sentence, one or two shots. Faces snap on the word. Props that show the rule stand big in front. Chest-up shots for jokes, wide shots for the rule. Simple movement is enough when it is clear: arms up, turn, hop, drop, push-in. Two or three places, used again in other light.

**9. Captions.** One to three words, middle of the picture, spoken word in yellow (the shared `Captions`).

**10. Title, tags, hashtags.** Title 45 to 55 characters, no hashtag in it, at most one emoji. Three patterns: "In This Town, <the rule>"; "In This Town, <the rule>... Except <one person>"; "In This Town, Never <everyday act>". It leaves one question open.
Tags: the default tags of the channel first, always and unchanged. Then as far as they fit: in this town, in this town story, blocky animation, animated story, story shorts, one strange rule, plot twist, funny story, family friendly, plus two words of the film's own rule. More than half of the Shorts (56 of 93) have no tags at all and the link with views is only 0.12: tags are free, they do not carry a film.
Hashtags at the end of the description: `#inthistown #robloxstory #roblox #animation`. "Roblox" only describes the look. Never write that Roblox made or supports it.

**11. Cover.** One face or one creature fills the middle, clear colour, something odd on or above the person.

**12. Collections.** Shorts bring no watch hours. After 10 to 12 of our own town stories they can become one long video (upright film in the middle, soft copy of it left and right, story after story, no intro, number and name of the story at the side). Only our own films. How long people watch such collections: no data.

## Never
- A rule that is in `list.json`. Search it first.
- Known memes, songs, game maps, catalogue clothes, real people.
- A sad ending without a warm last picture. A lesson said out loud.
- Fake "part 2" endings. A cliffhanger only when part 2 is really made.

## What is known and what is not
- Seen: 96 of 97 Shorts as picture strips, 26 December 2026 (1 left out on purpose, not for families). Medians: 73 s long, 3.6 words a second, first sentence done after 2.8 s (2.3 s in those with a million and more). The search list favours winners.
- Length, talking speed, first sentence and number of cuts show **no link with views** (0.03 to 0.06 on 70 to 74 Shorts that are at least 3 days old). One group of 17 seemed to say that fast cuts win; the whole list did not confirm it.
- **The idea seems to separate them** (judged, from a few pairs inside the same channels).
- Rich pictures are not needed (plain towns reached 9.8M), but the 11M one is also the prettiest.
- Nobody heard the reference voices; pitch and speed were measured.
- Nothing here is proven on our own channel yet.
- After our first three town Shorts: read "stayed to watch" in Studio and correct this skill with our own numbers.
