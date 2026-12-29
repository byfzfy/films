# Measured 2026-12-28 on this PC
## Index
| | |
|---|---|
| entries | 3,205: scenes 924, skill and rule pieces 1,458, plan pieces 547 (114 of them stored web research), lessons 200, scripts and hooks 76 |
| scenes | stick 444, normal 381, blocky 77, mommy 22; from 18 films, 8 of them with any viewer number or own review; 380 are in the older camera form and are marked so |
| size | 22 MB |
| first build | 465 s (3,204 new vectors, CPU) |
| later build | 3 to 12 s |
| graphics memory of the embedding model | 0 (`num_gpu 0`) |

## Search: 20 questions (`questions.json`)
| | an accepted file in first 5 | the one best file in first 5 | accepted at place 1 | time in one process |
|---|---|---|---|---|
| words and meaning | 19/20 | 17/20 | 12/20 | middle 109 ms, slowest 234 ms |
| words only | 17/20 | 15/20 | 9/20 | middle 11 ms |

Command line: about 320 ms; 830 ms when the embedding model has to load first; 230 ms with Ollama off. `test.mjs --show` prints which file answered each question.
Read with care: questions and expected files were written by the same author who built the index. "Accepted" allows several files per question and is generous; "best" was added after the first run. No independent test. Strict misses with meaning search: hook-lab (opening), the hashtag lesson, stickman-animation (walking step time).
"Someone climbs, close camera, at night": **no scene in the index is all three at once.** The three answers are night scenes: one climb (wide), one uphill stride (medium close), one close-up without a climb.
Not tested: whether a 4B to 35B model does better work with these results. That is the lead's Short B.

## Web (`web/test.mjs`, 40 checks, 0 failed, about 16 s)
search 4.4 to 4.8 s (18 results from 4 sources), page 0.1 to 0.2 s, suggest 0.1 to 0.2 s, trends 1.5 s, video 3 to 4 s, channel 4 to 5 s. The redirect check uses a stand-in answer (public redirect services refused the test with 403). DuckDuckGo instant answers gave nothing for "quicksand physics": it answers only for known topics.

## Still not possible without a signed-in browser
| missing | best free replacement here | what it does not give |
|---|---|---|
| YouTube Studio Research (search volume, content gaps) | `suggest`, and the research and numbers already stored in studio.db | no volumes, no gaps |
| vidIQ (keyword scores, outliers, title scoring) | `search --only youtube`, `channel` (compare a video's views with the channel's others) | no scores; view history only from our own stored readings |
| TubeBuddy (outliers, next ideas) | the same | the same |
| Google Trends curves | daily list and suggestions | no curve for chosen words |
| a general web search engine | Wikipedia, news feed, OpenAlex, YouTube; `page` for a known address | ordinary websites are not found by words |
| pages that need scripts or a login, comments at scale | open in the director's browser | |

YouTube may rate limit yt-dlp after many calls (it did on 2026-12-22): keep lookups few; the 6 h cache helps.
