# Knowledge base of the local studio
What the studio knows, findable by a small model, without any AI service.

```
node studio/local/know/build.mjs [--full] [--no-vec]     renew the index (only changed sources)
node studio/local/know/find.mjs "<question>" [--step idea|story|plan|scenes|sound|edit|pack|fix] [--kind skill|lesson|scene|plan|script]
                                             [--style stick|normal|blocky] [--film x] [--n 6] [--max 6000] [--words]
node studio/local/know/test.mjs          20 questions, speed, fallback, card checks (a few seconds)
node studio/local/know/cards_check.mjs   cards: at most 700 words, every rule has a source that exists
```
- Index: `C:/Users/gabri/studio-cache/know/know.db` (SQLite FTS5 plus vectors from `nomic-embed-text`, on the CPU). `STUDIO_KNOW` moves it.
- Sources: skills, CLAUDE.md, studio/knowledge, engine READMEs and docstrings, lessons, film plans, storyboards, moments, sound lists, scripts, hooks, stored web research, and single scenes cut from `studio/blender/*/shots.py` (`parse_shots.py`, reads the code, never runs it).
- `zz*` test folders, templates, blocky test films and `auto1228` (was in production) are left out. Run build again after it is finished and remove it from `SKIP` in `build.mjs`.
- `kind skill` also holds the director's rules and engine notes.
- Words that name a picture (close, wide, night, low angle, push, hold ...) lift the scenes that show it.
- Ranking: word and meaning ranks are added, then a small factor: director rules and viewer-proven lessons up, untested lessons, "Older" skills and old rules down, scenes of films with good viewer numbers up (from 1,000 views: views, average viewed, stayed) and scenes with `cinema.py` moves above the older camera form; the own reviewer's score is shown but changes nothing, because it judged a preview. Every scene says what was measured, or that nothing was.
- The JSON list of the command line is `[{source,title,text,score}]`; "word search only" goes to stderr and to `note` of `find()`.
- `skillcards/`: 14 short cards, one per production step, written by hand from the sources named behind each rule. They do not renew themselves: when a rule changes, edit the card.

## Web research (`studio/local/web/find.mjs`)
```
search "<words>" | page <url> [--max 8000] | video <id|url> | channel <UC..|@name> | suggest "<words>" | trends "<words>" [--geo US]     (--fresh: no cache)
node studio/local/web/test.mjs
```
Sources: Wikipedia, DuckDuckGo instant answers, YouTube (yt-dlp, oEmbed, public feed), Google News feed, OpenAlex, the YouTube suggestion box, the Google Trends daily list. No keys. Text from the web is only in `untrusted_text`. Refused: local and private addresses (checked again at connect time and on every redirect), other schemes and ports, files that are not text. One request per host every 1.5 s, answers kept 6 h in `C:/Users/gabri/studio-cache/web/`. A 403, 429 or captcha is reported, not got around.
